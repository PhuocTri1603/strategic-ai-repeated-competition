import unittest,tempfile
from src.metrics import *
from src.phase3_pipeline import Store
class TestMetrics(unittest.TestCase):
    def test_greedy_stability(self):
        old=[[1,0],[0,1],[0,0],[2,1]]
        new=[[10,0],[1,0],[2,2],[1,1]]
        self.assertEqual(greedy_stability(old,new),.5)
        self.assertEqual(greedy_stability(old,old),1.)
        self.assertEqual(greedy_set([0,0]),(0,1))
    def test_distance(self):
        self.assertAlmostEqual(distance((.025,)*4,(.975,)*4),.95)
    def test_event(self):
        self.assertEqual(event([10]*50,10),(600,True))
        self.assertEqual(event([0]*47+[10]*3,10),(10000,True))
        self.assertEqual(event([0]*50,10),(10000,False))
        self.assertEqual(event([0]*50,0),(None,None))
        self.assertEqual(survival([(600,True),(10000,False)])[1],5300)
    def test_ere(self):
        self.assertEqual(ere([2,3],[1,1]),3)
        self.assertEqual(contrasts(dict(A0=1,A1=3,A2=5,A3=2)),(2,3,-1))
    def test_tlr(self):
        self.assertAlmostEqual(tlr(3,"AllD",(1,1),[17]*100),0,places=8)
        self.assertIsNone(tlr(3,"Q-learning",(1,1),[17]))
    def test_decomposition(self):
        old=((0.,)*4,(0.,)*4);new=((1.,)*4,(0.,)*4)
        d,a,t=decomposition(3,4,old,new,(0,0),100)
        self.assertAlmostEqual(d,100*(256/9-64/3))
        self.assertAlmostEqual(a,600)
        self.assertAlmostEqual(t,d+a)
    def test_holm(self):
        self.assertEqual(holm([.01,.04,.03]),[.03,.06,.06])
    def test_reference_bootstrap(self):
        import numpy as np
        from src.phase3_pipeline import bootstrap_survival
        idx=np.array([[0,1],[1,0]])
        self.assertEqual(bootstrap_survival([[10]*50,[10]*50],[10,10],idx,idx),(600.,600.))
        self.assertEqual(bootstrap_survival([[0]*50,[0]*50],[10,10],idx,idx),(10000.,10000.))
    def test_expected_rows(self):
        from src.phase3_pipeline import expected_rows
        self.assertEqual(expected_rows("reference/H=3/x.csv.gz"),20000)
        self.assertEqual(expected_rows("post/x.csv.gz"),10000)
        with tempfile.TemporaryDirectory() as d:
            s=Store(d)
            with self.assertRaises(AssertionError):s.write("post/x.csv.gz",["id"],[(1,)],["id"])
    def test_store(self):
        with tempfile.TemporaryDirectory() as d:
            s=Store(d);s.write("x.csv.gz",["id","v"],[(1,2)],["id"])
            s=Store(d);s.write("x.csv.gz",["id","v"],[(1,2)],["id"])
            with self.assertRaises(AssertionError):s.write("bad.csv.gz",["id"],[(1,),(1,)],["id"])
            (s.root/"x.csv.gz").write_bytes(b"bad")
            with self.assertRaises(AssertionError):Store(d)
if __name__=="__main__":unittest.main()
