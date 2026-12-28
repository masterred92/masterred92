import unittest,itertools as I,math
from fractions import Fraction as F
import studies as s
class TestIdentification(unittest.TestCase):
    def test_rank(self):
        self.assertEqual(s.rank([8,9,10,12]),4);self.assertEqual(s.rank([8,8,8]),1)
    def test_graphs(self):
        self.assertEqual(len(s.graphs5()),21)
        self.assertEqual(len(set(map(tuple,s.graphs5()))),21)
    def test_fixed_graph_independent(self):
        rows=s.threshold(s.graphs5());qs=s.masks(rows);n=len(rows)
        # Independent certificate: exhaustive combinations of separation bitsets.
        pairs=list(I.combinations(range(n),2));full=(1<<len(pairs))-1
        cv=[sum(1<<k for k,(i,j) in enumerate(pairs) if ((q>>i)^(q>>j))&1) for q in qs]
        def union(indices):
            a=0
            for i in indices:a|=cv[i]
            return a
        # If no size-eight subset works, no smaller subset works, by monotonicity.
        self.assertFalse(any(union(ix)==full for ix in I.combinations(range(len(qs)),8)))
        self.assertTrue(any(union(ix)==full for ix in I.combinations(range(len(qs)),9)))
    def test_decisions(self):
        q=s.masks([[a>=j for j in range(1,8)] for a in range(8)])
        self.assertEqual(s.exact_tree(8,q)[0],(3,24))
        self.assertEqual(s.fixed_min(8,q),7)
    def test_affine_forever(self):
        # Independent exact functional graph: follow state until repetition.
        unique=0
        for h in range(16):
            for state in range(8):
                x=state;seen=set();obs=[]
                while x not in seen:
                    seen.add(x);v=8|x;obs.append((v,s.parity(h&v)));x=((x<<1)&7)|obs[-1][1]
                n=sum(all(s.parity(g&v)==y for v,y in obs) for g in range(16))
                unique+=n==1
        self.assertEqual(unique,64)
    def test_code(self):
        self.assertEqual(s.distance(tuple(range(1,16))),8)
        self.assertEqual(s.error_exact([1,2,4,8],F(1,10)),1-F(9,10)**4)
        self.assertEqual(s.error_exact([1,2,4,8,1,2,4,8],F(1,10)),1-F(9,10)**4)
        self.assertEqual(s.error_exact([1,2,4,7,8,11,13],F(1,10)),F(1496944,10000000))
    def test_information(self):
        p=[.125]*8;self.assertAlmostEqual(s.gain(p,s.Q[0],.5),0)
        self.assertAlmostEqual(sum(s.update(p,s.Q[0],1,.1)),1)
if __name__=='__main__':unittest.main()
