import unittest
from fractions import Fraction as F
import studies as s
import witness as w
class Controls(unittest.TestCase):
    def test_bit_queries(self):
        self.assertEqual(s.distances(4,(3,5)),(2,2,2))
    def test_unidentifiable(self):
        self.assertIsNone(s.distances(4,(3,)))
    def test_tie(self):
        self.assertEqual(s.distances(6,(1,6,10,20)),(3,3,4))
    def test_strict(self):
        self.assertEqual(s.distances(9,w.MASKS),(4,5,5))
    def test_certificate(self):
        rows=w.check();self.assertEqual(len(rows),9);self.assertEqual(max(x['depth'] for x in rows),4)
    def test_parity(self):
        rows=s.parity_audit()
        self.assertTrue(all(F(r['accuracy'])==(F(1) if r['n']==r['observed'] else F(1,2)) for r in rows))
    def test_budget(self):
        for n in (0,4,8,12):
            self.assertEqual(sum(s.budget_allocation(n))+11*n,160)
        self.assertEqual(s.budget_allocation(4),[15]*4+[14]*4)
    def test_information(self):
        self.assertAlmostEqual(s.gain([.125]*8,s.Q[0],.5),0)
        self.assertAlmostEqual(sum(s.update([.125]*8,s.Q[0],1,.1)),1)
if __name__=='__main__':unittest.main()
