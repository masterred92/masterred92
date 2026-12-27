"""Exercise a fixed discovery grammar on separately defined synthetic fixtures."""
import csv
import json
from pathlib import Path
import numpy as np
from symbolic_search import discover,fit_affine,predict,nrmse

# Fixtures are visible to benchmark authors, but never passed as formulas to estimators.
FIXTURES={
 "affine":(lambda x,y:1.2+2.4*x-.7*y,{"1":1.2,"x^1":2.4,"y^1":-.7}),
 "inverse_square":(lambda x,y:.4+1.7/x**2,{"1":.4,"x^-2":1.7}),
 "coupled_polynomial":(lambda x,y:2*x*y+.5*y*y-1.2,{"1":-1.2,"x^1*y^1":2.,"y^2":.5}),
 "periodic":(lambda x,y:1.4*np.sin(x)-.75*np.cos(y),{"sin(x)":1.4,"cos(y)":-.75}),
 "exp_log":(lambda x,y:.6*np.exp(x)+2*np.log(y),{"exp(x)":.6,"log(y)":2.}),
 "ratio_root":(lambda x,y:x/y+.9*np.sqrt(y),{"x^1*y^-1":1.,"y^0.5":.9}),
 "outside_grammar":(lambda x,y:np.sin(2.7*x)+.5*np.cos(1.4*y),None),
 "noise_only":(None,None)
}
NOISE=(0.,.01,.05)
SEEDS=tuple(range(100,105))

def matches(model,truth,tol=.02):
    if truth is None:return None
    fitted={n:c for n,c in zip(model.names,model.coefficients) if abs(c)>tol}
    return set(fitted)==set(truth) and all(abs(fitted[k]-v)<=tol*max(1,abs(v)) for k,v in truth.items())

def run_case(name,noise,seed):
    f,truth=FIXTURES[name]
    rng=np.random.default_rng(seed)
    tr=rng.uniform(.4,1.8,(96,2));va=rng.uniform(.4,1.8,(96,2))
    it=rng.uniform(.4,1.8,(192,2));ex=rng.uniform(2.,3.,(192,2))
    get=lambda x:rng.normal(0,1,len(x)) if f is None else f(*x.T)
    ytr,yva,yit,yex=map(get,(tr,va,it,ex))
    sd=noise*max(np.std(ytr),1e-12)
    train=ytr+rng.normal(0,sd,len(ytr)); val=yva+rng.normal(0,sd,len(yva))
    model=discover(tr,train,va,val)
    affine=fit_affine(tr,train,va,val)
    return {"fixture":name,"noise":noise,"seed":seed,"expression":model.expression(),
            "terms":list(model.names),"coefficients":list(model.coefficients),
            "structure_coeff_match_2pct":matches(model,truth),
            "interpolation_nrmse":nrmse(predict(model,it),yit),
            "extrapolation_nrmse":nrmse(predict(model,ex),yex),
            "affine_extrapolation_nrmse":nrmse(predict(affine,ex),yex),
            "mean_extrapolation_nrmse":nrmse(np.full(len(yex),np.mean(train)),yex)}

def main():
    rows=[run_case(n,s,seed) for n in FIXTURES for s in NOISE for seed in SEEDS]
    summary=[]
    for n in FIXTURES:
        for s in NOISE:
            sub=[r for r in rows if r["fixture"]==n and r["noise"]==s]
            med=lambda k:float(np.median([r[k] for r in sub]))
            m=[r["structure_coeff_match_2pct"] for r in sub]
            summary.append(dict(fixture=n,noise=s,runs=len(sub),matches=sum(m) if m[0] is not None else None,
                interpolation_nrmse=med("interpolation_nrmse"),extrapolation_nrmse=med("extrapolation_nrmse"),
                affine_extrapolation_nrmse=med("affine_extrapolation_nrmse"),mean_extrapolation_nrmse=med("mean_extrapolation_nrmse")))
    Path("symbolic_results.json").write_text(json.dumps({"numpy":np.__version__,"runs":rows,"summary":summary},indent=2,allow_nan=False)+"\n")
    with open("symbolic_summary.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
    for r in summary:print(r)
if __name__=="__main__":main()
