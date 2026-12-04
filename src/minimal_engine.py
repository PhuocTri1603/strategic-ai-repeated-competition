"""Frozen D1–D7 baseline; standard library only."""
from dataclasses import dataclass, field
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256

STATES = ((0,0),(0,1),(1,0),(1,1))
OPPONENTS = ("AllC","AllD","TFT","WSLS","Grim-like","Q-learning")
SCENARIOS = {"A0":(3,3),"A1":(3,4),"A2":(4,3),"A3":(4,4)}
HORIZONS = (100,1000,5000,10000)
GAMMA = .95

def payoff(h,a,b):
    if h not in (3,4) or a not in (0,1) or b not in (0,1):
        raise ValueError("outside baseline")
    q = Fraction(8+2*a-b,3)
    return h*q*q-10*a

PAY = {(h,a,b):float(payoff(h,a,b)) for h in (3,4) for a,b in STATES}

def draw(seed,t,player,purpose):
    raw = sha256(f"{seed}:{t}:{player}:{purpose}".encode()).digest()
    return (int.from_bytes(raw[:8],"big") >> 11)/2**53

def fixed(name,state):
    if state is None:
        return int(name=="AllD")
    a,b=state
    return {"AllC":0,"AllD":1,"TFT":b,"WSLS":int(a!=b),
            "Grim-like":int(state!=(0,0))}[name]

@dataclass
class Agent:
    name: str
    q: list = field(default_factory=lambda:[[0.,0.] for _ in STATES])
    counts: list = field(default_factory=lambda:[[0,0] for _ in STATES])

    def act(self,state,seed,t,player):
        if self.name!="Q-learning":
            return fixed(self.name,state)
        if state is None:
            return int(draw(seed,t,player,"initial")>=.5)
        v=self.q[STATES.index(state)]
        if draw(seed,t,player,"explore")<.05:
            return int(draw(seed,t,player,"explore-action")>=.5)
        if v[0]==v[1]:
            return int(draw(seed,t,player,"tie")>=.5)
        return int(v[1]>v[0])

    def update(self,state,a,reward,next_state):
        if self.name!="Q-learning" or state is None:
            return
        s=STATES.index(state)
        old=self.q[s][a]
        self.q[s][a]=old+.10*(reward+GAMMA*max(self.q[STATES.index(next_state)])-old)
        self.counts[s][a]+=1

@dataclass
class Match:
    focal: Agent
    opponent: Agent
    state: tuple = None
    t: int = 0

    def step(self,h,seed):
        self.t+=1
        s=self.state
        rev=None if s is None else s[::-1]
        a=self.focal.act(s,seed,self.t,0)
        b=self.opponent.act(rev,seed,self.t,1)
        r,p=PAY[h,a,b],PAY[h,b,a]
        self.focal.update(s,a,r,(a,b))
        self.opponent.update(rev,b,p,(b,a))
        self.state=(a,b)
        return (a,b,r,p)

def pretrain(h,opponent,seed,history=None):
    match=Match(Agent("Q-learning"),Agent(opponent))
    for _ in range(10000):
        row=match.step(h,seed)
        if history is not None:
            history.append(row)
    return match

def fork(pre,reset=False):
    match=deepcopy(pre)
    if reset:
        match.focal.q=[[0.,0.] for _ in STATES]
    return match

def branch(pre,h,seed,reset=False):
    match=fork(pre,reset)
    trace=[match.step(h,seed) for _ in range(10000)]
    return trace,match

def target_reference(h,opponent,seed):
    # Separate namespace, same training and evaluation budget.
    ref_seed=f"S4:{seed}"
    return branch(pretrain(h,opponent,ref_seed),h,ref_seed)

def opponent_action(opponent,s):
    if len(opponent)==4 and set(opponent)<=set("CD"):
        return int(opponent[STATES.index(s)]=="D")
    if opponent not in OPPONENTS or opponent=="Q-learning":
        raise ValueError("stationary opponent required")
    return fixed(opponent,s[::-1])

def bellman(h,opponent,v):
    return tuple(max(PAY[h,a,b]+GAMMA*v[STATES.index((a,b))]
                     for a in (0,1))
                 for s in STATES for b in (opponent_action(opponent,s),))

def finite_dbr_vector(h,opponent,k):
    if k<0:
        raise ValueError("negative horizon")
    v=(0.,)*4
    for _ in range(k):
        v=bellman(h,opponent,v)
    return v

def infinite_dbr(h,opponent):
    v=(0.,)*4
    for _ in range(10000):
        w=bellman(h,opponent,v)
        if max(abs(a-b) for a,b in zip(v,w))<1e-12:
            return w
        v=w
    raise RuntimeError("DBR did not converge")

def finite_dbr(h,opponent,state,k):
    return finite_dbr_vector(h,opponent,k)[STATES.index(state)]

def metrics(h,opponent,state,retain,reset):
    out={}
    for k in HORIZONS:
        row={"ERE":sum(x[2]-y[2] for x,y in zip(retain[:k],reset[:k]))}
        if opponent!="Q-learning":
            best=finite_dbr(h,opponent,state,k)
            for label,trace in (("S1",retain),("S3",reset)):
                row["TLR_"+label]=best-sum(GAMMA**i*x[2] for i,x in enumerate(trace[:k]))
        out[k]=row
    return out

def run_seed(seed,opponent):
    pre={h:pretrain(h,opponent,seed) for h in (3,4)}
    refs={h:target_reference(h,opponent,seed) for h in (3,4)}
    out={}
    for name,(origin,target) in SCENARIOS.items():
        p=pre[origin]
        retain,_=branch(p,target,seed)
        reset,_=branch(p,target,seed,True)
        out[name]=metrics(target,opponent,p.state,retain,reset)
    return out,refs
