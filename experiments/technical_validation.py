"""Ten technical seeds only; no pilot or inference."""
import json
import pickle
from src.minimal_engine import OPPONENTS,run_seed,HORIZONS,pretrain,fork,draw

def main():
    count=0
    histories=0
    for seed in range(1,11):
        for opponent in OPPONENTS:
            for h in (3,4):
                a=[]; b=[]
                p=pretrain(h,opponent,seed,a)
                q=pretrain(h,opponent,seed,b)
                assert len(a)==len(b)==10000
                assert pickle.dumps(a)==pickle.dumps(b)
                assert pickle.dumps(p)==pickle.dumps(q)
                s1=fork(p); s3=fork(p,True)
                assert pickle.dumps(s1)==pickle.dumps(p)
                assert s3.focal.q==[[0.,0.]]*4
                s3.focal.q=p.focal.q
                assert pickle.dumps(s3)==pickle.dumps(p)
                assert p.t==10000
                assert draw(seed,10001,0,"tie")!=draw(f"S4:{seed}",10001,0,"tie")
                histories+=1
            out,refs=run_seed(seed,opponent)
            assert len(out)==4 and len(refs)==2
            for scenario,rows in out.items():
                assert tuple(rows)==HORIZONS
                assert all(("TLR_S1" in row)==(opponent!="Q-learning") for row in rows.values())
                count+=1
    print(json.dumps({"technical_seeds":10,"scenario_opponent_seed_blocks":count,
        "bitwise_pretraining_replays":histories,"S4":"independent regime-native reference; separate seed namespace; not matched-history","S2":"deferred","status":"PASS"}))
if __name__=="__main__":
    main()
