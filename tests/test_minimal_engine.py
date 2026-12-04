import unittest
from fractions import Fraction as F
from copy import deepcopy
from src.minimal_engine import *

class EngineTests(unittest.TestCase):
    def test_payoffs(self):
        for h,expected in [(3,[F(64,3),F(49,3),F(70,3),F(17)]),
                           (4,[F(256,9),F(196,9),F(310,9),F(26)])]:
            self.assertEqual([payoff(h,*s) for s in STATES],expected)
    def test_rules(self):
        for name,expected in [("AllC","0000"),("AllD","1111"),("TFT","0011"),
                              ("WSLS","0110"),("Grim-like","0111")]:
            self.assertEqual("".join(str(fixed(name,s[::-1])) for s in STATES),expected)
    def test_first_round_and_update(self):
        m=Match(Agent("Q-learning"),Agent("AllC"))
        m.step(3,42)
        self.assertEqual(m.focal.q,[[0.,0.]]*4)
        m.step(3,42)
        self.assertEqual(sum(map(sum,m.focal.counts)),1)
    def test_seed_and_branch(self):
        p=pretrain(3,"Q-learning",42)
        original=deepcopy(p)
        a,x=branch(p,4,42)
        b,y=branch(p,4,42)
        self.assertEqual((a,x),(b,y))
        self.assertEqual(p,original)
        self.assertNotEqual(draw(42,1,0,"tie"),draw(42,1,1,"tie"))
        self.assertNotEqual(draw(42,1,0,"tie"),draw(42,1,0,"explore"))
    def test_dbr(self):
        self.assertAlmostEqual(finite_dbr(3,"AllD",(0,0),1000),340.)
        self.assertAlmostEqual(finite_dbr(4,"AllD",(0,0),1000),520.)
        with self.assertRaises(ValueError):
            finite_dbr(3,"Q-learning",(0,0),10)
    def test_metrics(self):
        a=[(0,0,2.,2.)]*10000
        b=[(0,0,1.,1.)]*10000
        self.assertEqual(metrics(3,"Q-learning",(0,0),a,b)[1000],{"ERE":1000.})

    def test_phase1_csv(self):
        import csv
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]/"results"/"analytical"
        with (root/"dbr_values.csv").open(newline="") as f:
            values=list(csv.DictReader(f))
        with (root/"dbr_policies.csv").open(newline="") as f:
            policies=list(csv.DictReader(f))
        self.assertEqual(len(values),128)
        self.assertEqual(len(policies),32)
        lookup={(int(r["H"]),r["opponent_policy"],r["initial_state"]):r for r in values}
        self.assertEqual(len(lookup),128)
        self.assertEqual(len({(r["H"],r["opponent_policy"]) for r in policies}),32)
        for r in policies:
            h=int(r["H"]); op=r["opponent_policy"]
            labels=("CC","CD","DC","DD")
            exact=tuple(F(r["V_"+s+"_exact"]) for s in labels)
            v=infinite_dbr(h,op)
            for i,s in enumerate(labels):
                self.assertEqual(exact[i],F(lookup[h,op,s]["dbr_value_exact"]))
                self.assertAlmostEqual(v[i],float(exact[i]),places=8)
                b=opponent_action(op,STATES[i])
                scores=[payoff(h,a,b)+F(19,20)*exact[STATES.index((a,b))] for a in (0,1)]
                self.assertEqual(max(scores),exact[i])
                expected={x for x in r["opt_action_"+s] if x in "CD"}
                self.assertEqual(expected,{"CD"[a] for a in (0,1) if scores[a]==exact[i]})
                self.assertIn(r["representative_best_policy"][i],expected)
                self.assertEqual(expected,{x for x in lookup[h,op,s]["optimal_action_at_state"] if x in "CD"})
            from itertools import product
            optimal={"".join(p) for p in product("CD",repeat=4)
                     if all(payoff(h,"CD".index(p[i]),opponent_action(op,s))
                         +F(19,20)*exact[STATES.index(("CD".index(p[i]),opponent_action(op,s)))]==exact[i]
                         for i,s in enumerate(STATES))}
            import re
            self.assertEqual(optimal,set(re.findall(r"[CD]{4}",r["all_global_optimal_policies"])))
            previous=(0.,)*4
            for k in HORIZONS:
                w=finite_dbr_vector(h,op,k)
                bound=max(PAY[h,a,b] for a,b in STATES)*GAMMA**k/(1-GAMMA)
                for i in range(4):
                    self.assertGreaterEqual(w[i]+1e-8,previous[i])
                    self.assertGreaterEqual(float(exact[i])+1e-8,w[i])
                    self.assertLessEqual(float(exact[i])-w[i],bound+1e-8)
                previous=w
        print("DBR: 128 infinite values, 32 global policy profiles, 512 finite horizon bounds PASS")

if __name__=="__main__":
    unittest.main()
