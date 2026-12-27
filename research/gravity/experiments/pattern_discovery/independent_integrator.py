"""GRA-013: change synthetic generator to RK4, retain unmodified discovery fitter.
This is independent numerical implementation, not independent real-world evidence.
"""
import csv
import numpy as np
import integral_recovery as b

def rk4_orbit(r,theta,p):
    x=np.array([r*np.cos(theta),r*np.sin(theta)])
    v=.97*np.sqrt(b.MU*r**(1-p))*np.array([-np.sin(theta),np.cos(theta)])
    state=np.concatenate((x,v))
    xs=[x.copy()];vs=[v.copy()]
    def rhs(z):
        pos=z[:2];radius=np.sqrt(np.dot(pos,pos))
        acc=-b.MU*pos/radius**(p+1)
        return np.concatenate((z[2:],acc))
    for _ in range(b.STEPS):
        k1=rhs(state)
        k2=rhs(state+b.DT*.5*k1)
        k3=rhs(state+b.DT*.5*k2)
        k4=rhs(state+b.DT*k3)
        state=state+b.DT*(k1+2*k2+2*k3+k4)/6
        xs.append(state[:2].copy());vs.append(state[2:].copy())
    return np.asarray(xs),np.asarray(vs)

def main():
    # Only substitution is numerical orbit generator; same fitter, same validation logic.
    original=b.orbit
    b.orbit=rk4_orbit
    try:
        rows=[r for p in (1.,2.,2.5,2.183) for noise in (0.,.01) for seed in range(600,605) for r in b.run(p,noise,seed)]
    finally:b.orbit=original
    with open("rk4_runs.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    summary=[]
    for p in (1.,2.,2.5,2.183):
        for noise in (0.,.01):
            for method in ("point","integral"):
                sub=[r for r in rows if r["true_p"]==p and r["noise"]==noise and r["method"]==method]
                summary.append(dict(true_p=p,noise=noise,method=method,runs=len(sub),
                    median_p=float(np.median([r["p"] for r in sub])),
                    median_test_nrmse=float(np.median([r["test_nrmse"] for r in sub]))))
    with open("rk4_summary.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
    for r in summary:print(r)
if __name__=="__main__":main()
