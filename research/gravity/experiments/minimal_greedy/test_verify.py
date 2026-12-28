import unittest,itertools as I,random
import verify as v
class Tests(unittest.TestCase):
    def test_witness(self):
        self.assertEqual(max(r['depth'] for r in v.check()),4)
        self.assertEqual(v.independent_depths(),(4,5,5))
    def test_smaller_query_sets(self):
        # Only tests proper subsets of this witness; general lower bound is in proof.
        for k in range(1,5):
            for qs in I.combinations(v.QUERIES,k):
                a,b,c=v.independent_depths(qs)
                self.assertFalse(b>a)
    def test_minorities_2(self):
        # Bounded random sanity check of general lemma; proof is independent.
        rng=random.Random(29001)
        for n in range(3,11):
            qs=[sum(1<<i for i in s) for k in (1,2) for s in I.combinations(range(n),k)]
            for _ in range(150):
                a,b,_=v.independent_depths(rng.sample(qs,rng.randint(1,min(len(qs),12))),n)
                self.assertEqual(a,b)
if __name__=='__main__':unittest.main()
