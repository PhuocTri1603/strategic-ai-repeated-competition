"""Ten technical seeds only; no pilot or inference."""
import json
from src.minimal_engine import OPPONENTS,run_seed,HORIZONS
def main():
    count=0
    for seed in range(1,11):
        for opponent in OPPONENTS:
            out,refs=run_seed(seed,opponent)
            assert len(out)==4 and len(refs)==2
            for scenario,rows in out.items():
                assert tuple(rows)==HORIZONS
                assert all(("TLR_S1" in row)==(opponent!="Q-learning") for row in rows.values())
                count+=1
    print(json.dumps({"technical_seeds":10,"scenario_opponent_seed_blocks":count,"status":"PASS"}))
if __name__=="__main__":
    main()
