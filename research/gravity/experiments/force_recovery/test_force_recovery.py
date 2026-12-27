import unittest
import numpy as np
import force_recovery as b

class RecoveryTests(unittest.TestCase):
    def test_exact_power_recovery(self):
        r=np.geomspace(.5,4,50)
        x=np.column_stack([r,np.zeros_like(r)])
        for p in (-1., 1., 2., 2.5):
            a=-2.3*x/r[:,None]**(p+1)
            models,drop=b.fit_models(x,a)
            self.assertAlmostEqual(models["power"]["p"],p,places=10)
            self.assertAlmostEqual(models["power"]["mu"],2.3,places=10)
            self.assertEqual(drop,0)
    def test_exact_softening(self):
        r=np.geomspace(.5,4,50)
        x=np.column_stack([r,np.zeros_like(r)])
        models,_=b.fit_models(x,b.field(x,"softened"))
        self.assertAlmostEqual(models["softened"]["eps"],.65,places=10)
        self.assertAlmostEqual(models["softened"]["mu"],b.MU,places=10)
    def test_tangential_negative_control(self):
        x=np.array([[1.,0.],[0.,2.]])
        self.assertLess(b.tangential_fraction(x,b.field(x,"power_2")),1e-12)
        self.assertGreater(b.tangential_fraction(x,b.field(x,"noncentral")),0.15)
    def test_mu_scale_nonidentifiability(self):
        x=np.array([[1.,0.],[2.,1.]])
        r=np.linalg.norm(x,axis=1)[:,None]
        for c in (.25, 2., 10.):
            a1=-2.*3.*x/r**3
            a2=-(2.*c)*(3./c)*x/r**3
            np.testing.assert_allclose(a1,a2,rtol=1e-14)
    def test_split_initial_conditions(self):
        train=set(b.SPLITS["train"]); val=set(b.SPLITS["validation"]);test=set(b.SPLITS["test"])
        self.assertTrue(train.isdisjoint(val|test) and val.isdisjoint(test))
        self.assertGreater(min(test),max(train|val))
    def test_single_run(self):
        row=b.run_one("power_2",0,1)
        self.assertAlmostEqual(row["models"]["power"]["p"],2,delta=.005)
        self.assertLess(row["test_oracle_nrmse"]["power"],.005)
        self.assertFalse(row["central_warning"])

if __name__=="__main__": unittest.main()
