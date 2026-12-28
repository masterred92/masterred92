import csv,unittest,math
from collections import Counter
import classify as c
A=(0,1,2,4,8,17,18,20)
B=(0,1,2,4,8,17,18,28)
class Tests(unittest.TestCase):
 def test_normal(self):
  r=[x for x in c.normal_forms() if (z:=c.solve(x))[1][0][0]>z[0]]
  self.assertEqual(len(r),10);self.assertEqual(Counter(map(c.canonical,r)),{A:4,B:6})
 def test_lookahead(self):
  for r in (A,B):self.assertEqual(c.solve(r),(4,[(5,5),(5,5),(5,5),(4,4),(4,4)]))
 def test_canonical(self):
  for r in (A,B):
   self.assertEqual(c.canonical(tuple(sorted(c.TRANS[73][x^11] for x in r))),r)
  self.assertNotEqual(c.canonical(A),c.canonical(B))
 def test_independent(self):
  with open('independent_summary.csv') as f:s=next(csv.DictReader(f))
  self.assertEqual(int(s['checked']),math.comb(31,7));self.assertEqual(int(s['strict']),400)
  with open('independent_witnesses.csv') as f:r=[tuple(map(int,x.values())) for x in csv.DictReader(f)]
  self.assertEqual(Counter(map(c.canonical,r)),{A:160,B:240})
 def test_product(self):
  from product import factor_dp
  self.assertEqual(factor_dp((A,B))[0],(8,10,10))
if __name__=='__main__':unittest.main()
