import unittest,itertools as I,math
import studies as s
class Controls(unittest.TestCase):
    def test_recurrence(self):
        r=(2,0,(1,1));self.assertEqual(s.forecast(r,[0,1],5),(1,2,3,5,8));self.assertTrue(s.fits(r,[0,1,1,2,3,5]))
    def test_false_recurrence(self):
        self.assertFalse(s.fits((1,1,(1,)),[0,1,3]))
    def test_graph_orbits(self):
        z=list(s.graph_reps(4));self.assertEqual(len(z),11);self.assertEqual(sum(x[2] for x in z),64)
    def test_graph_relabel(self):
        a=((0,1),(1,2),(2,3),(3,0),(0,2));b=tuple(tuple(sorted((3-i,3-j))) for i,j in a)
        self.assertEqual(s.graph_features(4,a),s.graph_features(4,b))
    def test_regular_counterexample(self):
        a,b=s.regular_counterexample();self.assertEqual(a['degree_set'],b['degree_set']);self.assertEqual(a['walk_traces'],b['walk_traces']);self.assertEqual((a['k4'],b['k4']),(8,0))
    def test_information(self):
        p=[.125]*8;self.assertAlmostEqual(s.gain(p,s.QUERIES[0],.1),1-s.binary_entropy(.1));self.assertAlmostEqual(s.gain(p,s.QUERIES[0],.5),0)
        u=s.update(p,s.QUERIES[0],1,.1);self.assertAlmostEqual(sum(u),1);self.assertAlmostEqual(sum(u[1::2]),.9)
    def test_topology(self):
        es=tuple(I.combinations(range(3),2));self.assertEqual(s.betti(3,es,[]),(1,1,0));self.assertEqual(s.betti(3,es,[(0,1,2)]),(1,0,0))
        self.assertEqual(s.betti(4,tuple(I.combinations(range(4),2)),tuple(I.combinations(range(4),3))),(1,0,1))
    def test_symmetry(self):
        a=s.symmetry();self.assertEqual((a[0]['necklaces'],a[0]['bracelets']),(4,4));self.assertEqual((a[-1]['necklaces'],a[-1]['bracelets']),(352,224))
if __name__=='__main__':unittest.main()
