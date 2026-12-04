"""Technical-only Phase 3 pipeline. Raw shards are immutable and verified."""
import csv,gzip,io,json,hashlib,os,platform,time
from pathlib import Path
from math import fsum
from src.minimal_engine import *
from src.metrics import *
from src.metrics import policy
FIELDS="seed opponent origin_H current_H branch absolute_round post_round previous_state focal_action opponent_action focal_profit opponent_profit".split()

def expected_rows(name, n=10):
    if name.endswith(".checkpoints.csv.gz"): return 5
    if name.startswith("reference/"): return 20000
    if name.startswith(("pre/","post/")): return 10000
    return {"metrics.csv.gz":192*n,"contrasts.csv.gz":24*n,"references.csv.gz":12*n,"events.csv.gz":48*n,"statistics.csv.gz":66,"survival.csv.gz":48,"diagnostics.csv.gz":192*n,"secondary.csv.gz":2048}.get(name)

class Store:
    def __init__(self,root,seeds=range(1,11)):
        self.seeds=list(seeds)
        self.root=Path(root); self.root.mkdir(parents=True,exist_ok=True)
        self.path=self.root/"manifest.json"
        self.meta=json.loads(self.path.read_text()) if self.path.exists() else dict(schema=1,stage="pilot" if self.seeds[0]==1001 else "technical",source_commit=os.getenv("GITHUB_SHA","local"),spec_blob="6246251053008bc359f05f7734f45630d75e6c6b",python=platform.python_version(),platform=platform.platform(),seeds=self.seeds,namespaces=["baseline","S4","bootstrap"],parameters=dict(m=8,B=1,d=1,F=10,alpha=.1,gamma=.95,epsilon=.05),files={},complete=False)
        if self.meta["source_commit"]!=os.getenv("GITHUB_SHA","local"): raise ValueError("commit mismatch")
        assert self.meta["seeds"]==self.seeds
        for name,entry in self.meta["files"].items(): self.verify(name,entry)
    def save(self):
        tmp=self.path.with_suffix(".tmp");tmp.write_text(json.dumps(self.meta,indent=2));tmp.replace(self.path)
    def verify(self,name,entry):
        p=self.root/name
        assert p.stat().st_size==entry["bytes"]
        assert hashlib.sha256(p.read_bytes()).hexdigest()==entry["sha256"]
        with gzip.open(p,"rt",newline="") as f:
            rows=list(csv.DictReader(f))
        keys=[tuple(r[k] for k in entry["keys"]) for r in rows]
        assert len(rows)==entry["rows"]==len(set(keys))
        expected=expected_rows(name,len(self.seeds))
        if expected is not None: assert len(rows)==entry["expected_rows"]==expected
    def write(self,name,fields,rows,keys):
        p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True)
        tmp=p.with_suffix(".tmp");seen=set();n=0
        with tmp.open("wb") as raw,gzip.GzipFile(filename="",fileobj=raw,mode="wb",mtime=0) as gz,io.TextIOWrapper(gz,encoding="utf8",newline="") as f:
            w=csv.writer(f,lineterminator="\n");w.writerow(fields)
            for row in rows:
                key=tuple(row[fields.index(k)] for k in keys)
                assert key not in seen;seen.add(key);w.writerow(row);n+=1
        expected=expected_rows(name,len(self.seeds))
        if expected is not None: assert n==expected
        entry=dict(bytes=tmp.stat().st_size,sha256=hashlib.sha256(tmp.read_bytes()).hexdigest(),rows=n,expected_rows=n if expected is None else expected,keys=keys)
        if name in self.meta["files"]:
            assert entry==self.meta["files"][name];tmp.unlink()
        else:
            if p.exists():
                assert hashlib.sha256(p.read_bytes()).hexdigest()==entry["sha256"];tmp.unlink()
            else: tmp.replace(p)
            self.meta["files"][name]=entry;self.save()

def snap(m):
    return dict(state=m.state,t=m.t,focal_q=m.focal.q,opponent_q=m.opponent.q if m.opponent.name=="Q-learning" else None,focal_counts=m.focal.counts,opponent_counts=m.opponent.counts,focal_policy=policy(m.focal),opponent_policy=policy(m.opponent))

def trajectory(store,path,m,seed,op,origin,h,label,n):
    cp_path=path.replace(".csv.gz",".checkpoints.csv.gz")
    if path in store.meta["files"] and cp_path in store.meta["files"]:
        with gzip.open(store.root/path,"rt") as f:
            trace=[(int(r["focal_action"]),int(r["opponent_action"]),float(r["focal_profit"]),float(r["opponent_profit"])) for r in csv.DictReader(f)]
        with gzip.open(store.root/cp_path,"rt") as f:
            cp={int(r["k"]):json.loads(r["snapshot"]) for r in csv.DictReader(f)}
        if n==10000:
            end=cp[n];m.state=tuple(end["state"]);m.t=end["t"]
            m.focal.q=end["focal_q"];m.focal.counts=end["focal_counts"]
            if end["opponent_q"] is not None: m.opponent.q=end["opponent_q"]
            m.opponent.counts=end["opponent_counts"]
        store.recovered=getattr(store,'recovered',0)+1
        return trace,cp
    store.simulated=getattr(store,'simulated',0)+n
    rows=[]; trace=[]; checkpoints=[]; start=m.t
    checkpoints.append((0,json.dumps(snap(m))))
    for k in range(1,n+1):
        s=m.state;a,b,r,p=m.step(h,seed);trace.append((a,b,r,p))
        rows.append((seed,op,origin,h,label,m.t,m.t-10000 if m.t>10000 else None,"".join("CD"[x] for x in s) if s else "",a,b,r,p))
        if k in HORIZONS: checkpoints.append((k,json.dumps(snap(m))))
    store.write(path,FIELDS,rows,["absolute_round"])
    store.write(path.replace(".csv.gz",".checkpoints.csv.gz"),["k","snapshot"],checkpoints,["k"])
    return trace,dict((k,json.loads(v)) for k,v in checkpoints)

def bootstrap_survival(w, reference, idx, ref_idx):
    import numpy as np
    w=np.asarray(w); reference=np.asarray(reference)
    targets=reference[ref_idx].mean(axis=1)
    if np.any(targets<=0): return None,None
    means=[]
    for i in range(0,len(idx),100):
        t=targets[i:i+100,None,None]
        good=np.abs(w[None,:,:]-t)<=.05*t
        hit=good[:,:,:-2]&good[:,:,1:-1]&good[:,:,2:]
        times=np.where(hit.any(axis=2),(hit.argmax(axis=2)+3)*200,10000)
        means.extend(np.take_along_axis(times,idx[i:i+100],axis=1).mean(axis=1))
    return tuple(float(x) for x in np.quantile(means,[.025,.975]))

def run(root, recovery=False, pilot=False):
    seeds=list(range(1001,1101) if pilot else range(1,11)); n=len(seeds)
    import numpy as np
    start=time.monotonic();store=Store(root,seeds); original=dict(store.meta['files']); store.recovered=0; store.simulated=0; metrics_rows=[]; contrast_rows=[]; windows={}; refs={}; diagnostics=[]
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
    assert len(metrics_rows)==192*n and len(contrast_rows)==24*n and len(events)==48*n
    for name,entry in store.meta["files"].items():store.verify(name,entry)
    store.meta["complete"]=True;store.save()
    if recovery:
        assert store.simulated==0 and store.recovered==72*n and original==store.meta["files"]
    print(json.dumps(dict(simulated_rounds=store.simulated,recovered_trajectories=store.recovered,status="PASS",seconds=time.monotonic()-start,bytes=sum(p.stat().st_size for p in store.root.rglob("*") if p.is_file()),shards=len(store.meta["files"]),blocks=24*n,rounds=840000*n)))
if __name__=="__main__":
    import sys
    run(sys.argv[1], recovery='--recovery' in sys.argv[2:], pilot='--pilot' in sys.argv[2:])
