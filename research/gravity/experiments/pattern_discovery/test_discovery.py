import unittest
import numpy as np
import symbolic_search as s
import benchmark as b
import integral_recovery as ir

class DiscoveryTests(unittest.TestCase):
    def test_exact_coupled(self):
        row=b.run_case("coupled_polynomial",0.,100)
        self.assertTrue(row["structure_coeff_match_2pct"])
        self.assertLess(row["extrapolation_nrmse"],1e-10)
    def test_unknown_frequency_not_forced(self):
        row=b.run_case("outside_grammar",0.,100)
        self.assertIsNone(row["structure_coeff_match_2pct"])
        self.assertGreater(row["extrapolation_nrmse"],.1)
    def test_invalid_domain(self):
        with self.assertRaises(ValueError):s.library(np.array([[0.,1.]]))
    def test_deterministic(self):
        a=b.run_case("inverse_square",.01,101)
        self.assertEqual(a,b.run_case("inverse_square",.01,101))
    def test_vector_rotation(self):
        x=np.array([[1.,2.],[3.,-1.]])
        angle=.7
        R=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
        np.testing.assert_allclose(ir.field(x@R.T,2),ir.field(x,2)@R.T,rtol=1e-13)
    def test_length_scaling(self):
        x=np.array([[1.,2.],[3.,-1.]])
        np.testing.assert_allclose(ir.field(3*x,2),ir.field(x,2)/9,rtol=1e-13)
    def test_velocity_verlet_integral(self):
        x,v=ir.orbit(1.3,.1,2.)
        z,y=ir.features([(x,v,x)],5,"integral",np.array([2.]))
        np.testing.assert_allclose(ir.MU*z[0],y,rtol=1e-10,atol=1e-12)
    def test_offgrid_exponent(self):
        p=2.183; rng=np.random.default_rng(400)
        data=ir.make_split((.85,1.15,1.45,1.75),p,0.,rng)
        inferred,_=ir.fit(data,5,"integral")
        self.assertLess(abs(inferred-p),.025)
if __name__=="__main__":unittest.main()
