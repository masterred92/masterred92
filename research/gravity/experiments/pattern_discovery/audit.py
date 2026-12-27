"""GRA-010: fresh-seed and out-of-family audit, fixed abstention diagnostic.
Threshold specified after initial pilot; audit fresh seeds, not independent authors.
"""
import csv
import json
from pathlib import Path
import numpy as np
import benchmark as b
from symbolic_search import discover,predict,nrmse,fit_affine

SEEDS=tuple(range(300,310))
EXTRA={
 "new_sparse":(lambda x,y:-.7*x**3+1.3/y+2.2,{"1":2.2,"x^3":-.7,"y^-1":1.3}),
 "new_mixed":(lambda x,y:.8*x*x*y-1.1/x+.6*np.sin(y),{"x^2*y^1":.8,"x^-1":-1.1,"sin(y)":.6}),
 "new_frequency":(lambda x,y:np.sin(3.3*x+0.4*y),None),
 "new_nested":(lambda x,y:np.exp(x*y/2),None)
}
def audit_case(name,fixture,noise,seed):
    f,truth=fixture;rng=np.random.default_rng(seed)
    tr=rng.uniform(.4,1.8,(96,2));va=rng.uniform(.4,1.8,(96,2));it=rng.uniform(.4,1.8,(192,2));ex=rng.uniform(2.,3.,(192,2))
    def get(x):return rng.normal(0,1,len(x)) if f is None else f(*x.T)
    ytr,yva,yit,yex=map(get,(tr,va,it,ex))
    scale=noise*max(np.std(ytr),1e-12)
    train=ytr+rng.normal(0,scale,len(ytr));val=yva+rng.normal(0,scale,len(yva))
    model=discover(tr,train,va,val);affine=fit_affine(tr,train,va,val)
    ve=nrmse(predict(model,va),val);meanve=nrmse(np.full(len(val),np.mean(train)),val)
    # Heuristic only, no statistical coverage claim. Fixed before fresh runs.
    accepted=ve<=.05 and ve<=.5*meanve
    return dict(fixture=name,noise=noise,seed=seed,match=b.matches(model,truth),accepted=accepted,
                validation_nrmse=ve,interpolation_nrmse=nrmse(predict(model,it),yit),
                extrapolation_nrmse=nrmse(predict(model,ex),yex),
                affine_extrapolation_nrmse=nrmse(predict(affine,ex),yex),expression=model.expression())
def main():
    fixtures={**b.FIXTURES,**EXTRA}
    rows=[audit_case(n,fixture,s,seed) for n,fixture in fixtures.items() for s in b.NOISE for seed in SEEDS]
    with open("audit_runs.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    summary=[]
    for n in fixtures:
        for s in b.NOISE:
            sub=[r for r in rows if r["fixture"]==n and r["noise"]==s]
            matches=[r["match"] for r in sub]
            accepted=[r for r in sub if r["accepted"]]
            summary.append(dict(fixture=n,noise=s,runs=len(sub),matches=None if matches[0] is None else sum(matches),
                accepted=len(accepted),median_validation_nrmse=float(np.median([r["validation_nrmse"] for r in sub])),
                median_extrapolation_nrmse=float(np.median([r["extrapolation_nrmse"] for r in sub])),
                accepted_extrapolation_median=None if not accepted else float(np.median([r["extrapolation_nrmse"] for r in accepted])),
                accepted_over_10pct_extrapolation=sum(r["extrapolation_nrmse"]>.10 for r in accepted)))
    with open("audit_summary.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
    for r in summary: print(r)
if __name__=="__main__":main()
