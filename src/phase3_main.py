"""Main orchestration only; imports frozen engine and metrics. No automatic execution."""
from src.phase3_pipeline import *
from src.phase3_pipeline import policy
import numpy as np
import sys
SEEDS=list(range(2001,4751))
def chunk(root, first, technical=False):
    assert first in (1,6) if technical else first in range(2001,4751,100)
    seeds=list(range(first,first+5)) if technical else list(range(first,min(first+100,4751)))
    n=len(seeds); store=Store(root,seeds); store.meta["stage"]="readiness" if technical else "main"; store.simulated=0; store.recovered=0
    metrics_rows=[]; contrast_rows=[]; windows={}; refs={}; diagnostics=[]
    for seed in seeds:
        for op in OPPONENTS:
            pre={}; ref={}
            for h in (3,4):
                m=Match(Agent("Q-learning"),Agent(op))
                trajectory(store,f"pre/H={h}/opponent={op}/seed={seed}.csv.gz",m,seed,op,h,h,"pre",10000);pre[h]=m
                m=Match(Agent("Q-learning"),Agent(op))
                t,_=trajectory(store,f"reference/H={h}/opponent={op}/seed={seed}.csv.gz",m,f"S4:{seed}",op,h,h,"S4",20000)
                refs[h,op,seed]=fsum(x[2] for x in t[-2000:])/2000
            e={}
            for a,(origin,h) in SCENARIOS.items():
                p=pre[origin];old=(policy(p.focal),policy(p.opponent)); traces={}
                for label in ("S1","S3"):
                    m=fork(p,label=="S3")
                    t,cp=trajectory(store,f"post/scenario={a}/opponent={op}/seed={seed}/branch={label}.csv.gz",m,seed,op,origin,h,label,10000)
                    traces[label]=t; rewards=[x[2] for x in t]
                    windows[a,op,seed,label]=[fsum(rewards[i:i+200])/200 for i in range(0,10000,200)]
                    for k in HORIZONS:
                        new=tuple(tuple(cp[k][x]) for x in ("focal_policy","opponent_policy"))
                        d,ad,total=decomposition(origin,h,old,new,p.state,k)
                        regret=tlr(h,op,p.state,rewards[:k]);assert regret is None or regret>=-1e-8
                        suitability=None if op=="Q-learning" else (benchmark(h,op,k)[STATES.index(p.state)]-frozen(h,*old,p.state,k,GAMMA))-(benchmark(origin,op,k)[STATES.index(p.state)]-frozen(origin,*old,p.state,k,GAMMA))
                        diagnostics.append((a,op,seed,label,k,*[abs(x-y) for x,y in zip(old[0],new[0])],greedy_stability(p.focal.q,cp[k]["focal_q"]),fsum(rewards[max(0,k-200):k])/min(k,200)))
                        profit=fsum(rewards[:k]);industry=fsum(x[2]+x[3] for x in t[:k])/(2*k)
                        metrics_rows.append((a,op,seed,label,k,profit,profit/(h*k),fsum(x[0] for x in t[:k])/k,(industry-PAY[h,1,1])/(PAY[h,0,0]-PAY[h,1,1]),distance(old[0],cp[0]["focal_policy"]),distance(old[0],new[0]),regret,d,ad,total,suitability))
                for k in HORIZONS:e[a,k]=ere([x[2] for x in traces["S1"][:k]],[x[2] for x in traces["S3"][:k]])
            for k in HORIZONS:
                vals={a:e[a,k] for a in SCENARIOS};u,d,z=contrasts(vals)
                contrast_rows.append((op,seed,k,*vals.values(),u,d,z,vals["A1"]-vals["A2"]))
    store.write("metrics.csv.gz","scenario opponent seed branch K profit per_cycle adoption RI M1_initial M1 TLR direct adaptation total suitability".split(),metrics_rows,["scenario","opponent","seed","branch","K"])
    cf="opponent seed K A0 A1 A2 A3 C_up C_down C_asym raw_direction".split()
    store.write("contrasts.csv.gz",cf,contrast_rows,["opponent","seed","K"])
    store.write("references.csv.gz",["H","opponent","seed","profit"],[(*k,v) for k,v in refs.items()],["H","opponent","seed"])

    store.write("diagnostics.csv.gz","scenario opponent seed branch K distance_CC distance_CD distance_DC distance_DD greedy_stability trailing_profit".split(),diagnostics,["scenario","opponent","seed","branch","K"])
    store.write("windows.csv.gz",["scenario","opponent","seed","branch","windows"],[(*k,json.dumps(v)) for k,v in windows.items()],["scenario","opponent","seed","branch"])
    assert len(windows)==48*n and len(store.meta["files"])==144*n+5
    for name,e in store.meta["files"].items(): store.verify(name,e)
    store.meta["complete"]=True;store.save()
    print(json.dumps(dict(seeds=seeds,simulated=store.simulated,recovered=store.recovered)))
def pool(root, chunks, technical=False):
    seeds=list(range(1,11)) if technical else SEEDS;n=len(seeds);store=Store(root,seeds);store.meta["stage"]="main-pooled"
    metrics_rows=[];contrast_rows=[];windows={};refs={};diagnostics=[]
    cf="opponent seed K A0 A1 A2 A3 C_up C_down C_asym raw_direction".split()
    mf="scenario opponent seed branch K profit per_cycle adoption RI M1_initial M1 TLR direct adaptation total suitability".split()
    seen=[]
    def read(p):
        with gzip.open(p,"rt") as f: return list(csv.DictReader(f))
    for p in sorted(map(Path,chunks)):
        m=json.loads((p/"manifest.json").read_text());assert m["complete"] and m["stage"]==("readiness" if technical else "main")
        assert m["source_commit"]==store.meta["source_commit"]
        seen.extend(m["seeds"])
        for name in ("metrics","contrasts","references","diagnostics","windows"):
            file=name+".csv.gz";assert hashlib.sha256((p/file).read_bytes()).hexdigest()==m["files"][file]["sha256"]
        for r in read(p/"metrics.csv.gz"): metrics_rows.append((r["scenario"],r["opponent"],int(r["seed"]),r["branch"],int(r["K"]),*[float(r[k]) if r[k] else None for k in mf[5:]]))
        for r in read(p/"contrasts.csv.gz"): contrast_rows.append((r["opponent"],int(r["seed"]),int(r["K"]),*[float(r[k]) for k in cf[3:]]))
        for r in read(p/"references.csv.gz"): refs[int(r["H"]),r["opponent"],int(r["seed"])]=float(r["profit"])
        for r in read(p/"windows.csv.gz"): windows[r["scenario"],r["opponent"],int(r["seed"]),r["branch"]]=json.loads(r["windows"])
        for r in read(p/"diagnostics.csv.gz"): diagnostics.append((r["scenario"],r["opponent"],int(r["seed"]),r["branch"],int(r["K"]),*[float(r[k]) for k in "distance_CC distance_CD distance_DC distance_DD greedy_stability trailing_profit".split()]))
    assert sorted(seen)==seeds
    metrics_rows.sort(key=lambda r:r[2]);contrast_rows.sort(key=lambda r:r[1])
    store.write("metrics.csv.gz",mf,metrics_rows,["scenario","opponent","seed","branch","K"])
    store.write("contrasts.csv.gz",cf,contrast_rows,["opponent","seed","K"])
    store.write("references.csv.gz",["H","opponent","seed","profit"],[(*k,v) for k,v in refs.items()],["H","opponent","seed"])
    events=[]
    for (a,op,seed,label),w in windows.items():
        h=SCENARIOS[a][1];ref=fsum(refs[h,op,r] for r in seeds)/n
        events.append((a,op,seed,label,*event(w,ref)))
    store.write("events.csv.gz",["scenario","opponent","seed","branch","time","event"],events,["scenario","opponent","seed","branch"])
    rng=np.random.default_rng(20261204);idx=rng.integers(0,n,(10000,n)); stats=[]
    for family,ks,cols in [("primary",[1000],["A1","A2"]),("secondary_control",[1000],["C_up","C_down"]),("secondary_direction",[1000],["C_asym"]),("exploratory",[100,5000,10000],["A1","A2"])]:
        group=[]
        for op in OPPONENTS:
            for k in ks:
                for col in cols:
                    x=[r[cf.index(col)] for r in contrast_rows if r[0]==op and r[2]==k]
                    group.append(dict(family=family,opponent=op,K=k,contrast=col,**paired_stats(x,idx)))
        for row,p in zip(group,holm([r["p"] for r in group])):row["holm_p"]=p
        stats.extend(group)
    for r in stats: r["required_n"]=ceil((1.96*r["sd"]/(10 if technical else 100))**2)
    store.write("statistics.csv.gz",list(stats[0]),[tuple(r.values()) for r in stats],["family","opponent","K","contrast"])
    surv=[]; ref_idx=np.random.default_rng(20261205).integers(0,n,(10000,n))
    for a in SCENARIOS:
        for op in OPPONENTS:
            for label in ("S1","S3"):
                es=[(r[4],r[5]) for r in events if r[0]==a and r[1]==op and r[3]==label]
                curve,rmst=survival(es)
                lo,hi=bootstrap_survival([windows[a,op,r,label] for r in seeds],[refs[SCENARIOS[a][1],op,r] for r in seeds],idx,ref_idx)
                surv.append((a,op,label,rmst,lo,hi,json.dumps(curve)))
    store.write("survival.csv.gz",["scenario","opponent","branch","RMST","lo","hi","curve"],surv,["scenario","opponent","branch"])
    store.write("diagnostics.csv.gz","scenario opponent seed branch K distance_CC distance_CD distance_DC distance_DD greedy_stability trailing_profit".split(),diagnostics,["scenario","opponent","seed","branch","K"])
    secondary=[]
    mf="scenario opponent seed branch K profit per_cycle adoption RI M1_initial M1 TLR direct adaptation total suitability".split()
    for a in SCENARIOS:
        for op in OPPONENTS:
            for k in HORIZONS:
                for label in ("S1","S3"):
                    rows=[r for r in metrics_rows if r[:2]==(a,op) and r[3:5]==(label,k)]
                    for j in range(5,len(mf)):
                        x=[r[j] for r in rows]
                        if any(v is None for v in x): continue
                        z=paired_stats(x,idx)
                        secondary.append((a,op,label,k,mf[j],z["mean"],z["bootstrap_lo"],z["bootstrap_hi"]))
    store.write("secondary.csv.gz","scenario opponent branch K metric mean lo hi".split(),secondary,["scenario","opponent","branch","K","metric"])

    for name,e in store.meta["files"].items():store.verify(name,e)
    store.meta["complete"]=True;store.save()
if __name__=="__main__":
    if sys.argv[1]=="technical-chunk": chunk(sys.argv[2],int(sys.argv[3]),True)
    elif sys.argv[1]=="technical-pool": pool(sys.argv[2],sys.argv[3:],True)
    elif sys.argv[1]=="chunk": chunk(sys.argv[2],int(sys.argv[3]))
    elif sys.argv[1]=="pool": pool(sys.argv[2],sys.argv[3:])
    else: raise ValueError("unknown mode")
