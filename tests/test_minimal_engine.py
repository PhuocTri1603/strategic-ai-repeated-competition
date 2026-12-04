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

if __name__=="__main__":
    unittest.main()
