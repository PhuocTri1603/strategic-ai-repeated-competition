from fractions import Fraction as Q
from itertools import product

G = Q(19,20)
POLICIES = list(product(range(2), repeat=4))

def value(s, nxt, rewards):
    seen, path = {}, []
    while s not in seen:
        seen[s] = len(path)
        path.append(s)
        s = nxt[s]
    k = seen[s]
    prefix = sum(G**j * rewards[x] for j,x in enumerate(path[:k]))
    cycle = path[k:]
    return prefix + G**k * sum(G**j * rewards[x] for j,x in enumerate(cycle))/(1-G**len(cycle))

def audit(h):
    R,T,P,S = Q(64*h,9),Q(100*h,9)-10,Q(81*h,9)-10,Q(49*h,9)
    assert T>R>P>S
    rewards = [(R,R),(S,T),(T,S),(P,P)]
    equilibria=[]
    checks=0
    for p1,p2 in product(POLICIES,repeat=2):
        nxt=[2*a+b for a,b in zip(p1,p2)]
        margins=[]
        for i in range(2):
            u=[rewards[x][i] for x in nxt]
            v=[value(s,nxt,u) for s in range(4)]
            for s,x in enumerate(nxt):
                alt=x^(2 if i==0 else 1)
                margins.append(v[s]-rewards[alt][i]-G*v[alt])
                checks+=1
        if min(margins)>=0:
            equilibria.append((p1,p2))
            print('equilibrium',p1,p2,'minimum margin',min(margins))
    print('H',h,'pairs',256,'checks',checks,'equilibria',len(equilibria))
    print('T,R,P,S',*[str(x) for x in (T,R,P,S)])
    print('gamma WSLS, Grim', (T-R)/(R-P),(T-R)/(T-P))
    return equilibria

if __name__=='__main__':
    a,b=audit(3),audit(4)
    all_d=(1,1,1,1); wsls=(0,1,1,0); grim=(0,1,1,1)
    assert set(a)=={(all_d,all_d),(wsls,wsls),(grim,grim)}
    assert set(b)=={(all_d,all_d),(grim,grim)}
    print('H thresholds',float(90*(1+G)/(36+17*G)),float(90/(36-19*G)))
    print('Strict PD H bounds: (2.812500, 5.294118)')
