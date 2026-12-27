import unittest
from fractions import Fraction as F
import numpy as np
from ambiguity import indistinguishable,chebyshev
from domain_audit import quantile_abs_residual,passes,label,summarize

class RobustnessTests(unittest.TestCase):
    def test_exact_ambiguity(self):
        xs=(F(1,4),F(1,2),F(3,4));t=F(5,4);delta=F(-7)
        self.assertTrue(all(indistinguishable(x,xs,t,delta)==0 for x in xs))
        self.assertEqual(indistinguishable(t,xs,t,delta),delta)
    def test_chebyshev_recurrence(self):
        for x in (F(-1),F(0),F(1),F(2)):
            self.assertEqual(chebyshev(2,x),2*x*x-1)
            self.assertEqual(chebyshev(3,x),4*x*x*x-3*x)
    def test_quantile_finite_sample(self):
        self.assertEqual(quantile_abs_residual(np.arange(1.,101.)),91.)
        self.assertEqual(quantile_abs_residual(np.array([1.]),.1),float("inf"))
    def test_gate(self):
        self.assertTrue(passes(.03,.07))
        self.assertFalse(passes(.03,.04))
        self.assertFalse(passes(.06,1.))
    def test_noise_modes(self):
        x=np.ones((20,2));ys=np.ones(20)
        np.testing.assert_array_equal(label(ys,x,np.random.default_rng(3),1.,"clean"),ys)
        for mode in ("iid","heteroskedastic","biased"):
            a=label(ys,x,np.random.default_rng(3),1.,mode)
            self.assertFalse(np.array_equal(a,ys))
            np.testing.assert_array_equal(a,label(ys,x,np.random.default_rng(3),1.,mode))
if __name__=="__main__":unittest.main()
