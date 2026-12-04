"""Phase 3 measurement primitives; no changes to baseline engine."""
from math import fsum, isclose, ceil, sqrt
from statistics import mean, stdev
from functools import lru_cache
from src.minimal_engine import STATES, PAY, GAMMA, fixed, finite_dbr_vector

def policy(agent):
    if agent.name!="Q-learning":
        return tuple(float(fixed(agent.name,s)) for s in STATES)
    return tuple(.5 if c==d else .975 if d>c else .025 for c,d in agent.q)

def greedy_set(row):
    return tuple(i for i,v in enumerate(row) if v==max(row))

def greedy_stability(old_q,new_q):
    if len(old_q)!=4 or len(new_q)!=4: raise ValueError("four states required")
    return sum(greedy_set(a)==greedy_set(b) for a,b in zip(old_q,new_q))/4

def distance(p,q):
    return fsum(abs(a-b) for a,b in zip(p,q))/4

def event(windows,reference):
    if reference<=0: return None,None
    streak=0
    for i,w in enumerate(windows,1):
        streak=streak+1 if abs(w-reference)<=.05*reference else 0
        if streak==3: return i*200,True
    return 10000,False

def survival(events):
    if not events or any(t is None for t,e in events): return None,None
    n=len(events); s=1.; area=0.; last=0; curve=[]
    for t in sorted({t for t,e in events}):
        area+=s*(t-last)
        d=sum(x==t and e for x,e in events)
        c=sum(x==t and not e for x,e in events)
        s*=1-d/n
        curve.append((t,s,n,d,c))
        n-=d+c; last=t
    return curve,area+s*(10000-last)

@lru_cache(maxsize=8192)
def frozen(h,p,q,state,k,discount=1.):
    v=(0.,)*4
    transitions=[]
    for i,s in enumerate(STATES):
        x,y=p[i],q[STATES.index(s[::-1])]
        transitions.append(((1-x)*(1-y),(1-x)*y,x*(1-y),x*y))
    rewards=tuple(fsum(w*PAY[h,a,b] for w,(a,b) in zip(row,STATES)) for row in transitions)
    for _ in range(k):
        v=tuple(r+discount*fsum(w*z for w,z in zip(row,v)) for r,row in zip(rewards,transitions))
    return v[STATES.index(state)]

def decomposition(origin,target,old,new,state,k):
    a=frozen(origin,*old,state,k); b=frozen(target,*old,state,k); c=frozen(target,*new,state,k)
    direct,adapt,total=b-a,c-b,c-a
    assert isclose(direct+adapt,total,abs_tol=1e-8,rel_tol=1e-12)
    return direct,adapt,total

@lru_cache(maxsize=None)
def benchmark(h,op,k):
    return finite_dbr_vector(h,op,k)

def tlr(h,op,state,rewards):
    if op=="Q-learning": return None
    return benchmark(h,op,len(rewards))[STATES.index(state)]-fsum(GAMMA**i*r for i,r in enumerate(rewards))

def ere(a,b):
    if len(a)!=len(b): raise ValueError("unpaired")
    return fsum(x-y for x,y in zip(a,b))

def contrasts(a):
    up=a["A1"]-a["A0"]; down=a["A2"]-a["A3"]
    return up,down,up-down

def holm(p):
    out=[None]*len(p); prev=0.
    for i,j in enumerate(sorted((j for j,x in enumerate(p) if x is not None),key=lambda j:p[j])):
        prev=max(prev,min(1.,(len(p)-i)*p[j])); out[j]=prev
    return out

def paired_stats(x,indices):
    from scipy.stats import t
    import numpy as np
    a=np.asarray(x,dtype=float); n=len(a); m=mean(x); sd=stdev(x); se=sd/sqrt(n)
    half=float(t.ppf(.975,n-1))*se
    p=float(2*t.sf(abs(m/se),n-1)) if se else None
    lo,hi=np.quantile(a[indices].mean(axis=1),[.025,.975])
    return dict(mean=m,sd=sd,se=se,lo=m-half,hi=m+half,p=p,bootstrap_lo=float(lo),bootstrap_hi=float(hi),required_n=ceil((1.96*sd/10)**2))
