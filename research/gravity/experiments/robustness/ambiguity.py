"""GRA-015: exact finite-observation ambiguity and bounded-domain extrapolation.
Known elementary mathematics; software demonstration, not a novel theorem.
"""
from fractions import Fraction as F
import csv
import math

def indistinguishable(x, xs, t, delta):
    """Returns polynomial perturbation zero at xs and equal to delta at t."""
    if t in xs: raise ValueError("target must be unobserved")
    result=delta
    for xi in xs: result *= (x-xi)/(t-xi)
    return result

def chebyshev(n,x):
    if n<0:raise ValueError("negative order")
    if n==0:return F(1)
    a,b=F(1),x
    for k in range(1,n): a,b=b,2*x*b-a
    return b

def main():
    # Exact arithmetic; arbitrary desired difference at unobserved t.
    xs=tuple(F(i,7) for i in range(8));t=F(3,2);delta=F(10)
    assert all(indistinguishable(x,xs,t,delta)==0 for x in xs)
    assert indistinguishable(t,xs,t,delta)==delta
    rows=[]
    # On x in [.4,1.8], z=(x-1.1)/.7 is in [-1,1], hence |T_n(z)|<=1.
    for n in (2,4,6,8,10):
        for eps in (F(1,1000),F(1,100)):
            for x in (F(11,5),F(27,10),F(3)):
                z=(x-F(11,10))/F(7,10)
                d=eps*chebyshev(n,z)
                rows.append(dict(degree=n,in_domain_max_difference=float(eps),
                                 x=float(x),outside_difference=float(d),
                                 amplification=float(abs(d)/eps)))
    with open("ambiguity.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    for r in rows:print(r)
if __name__=="__main__":main()
