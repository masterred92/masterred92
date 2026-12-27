"""GRA-006: synthetic force recovery benchmark, NumPy only.
No claims about measured gravity or novel laws. Nondimensional units.
Run: python force_recovery.py --out results.json
"""
import argparse
import json
from pathlib import Path
import numpy as np

DT = 0.005
STEPS = 600
STRIDE = 5
WINDOW = 5
MU = 1.7
# Disjoint entire trajectories; test radii exceed training range.
SPLITS = {"train": (0.8, 1.0, 1.25, 1.5, 1.8),
          "validation": (0.9, 1.4, 1.65),
          "test": (2.2, 2.6, 3.0)}
LAWS = ("power_1", "power_2", "power_2_5", "harmonic", "softened", "noncentral")
NOISE = (0.0, 0.001, 0.01)
SEEDS = tuple(range(5))

def field(x, law):
    r = np.linalg.norm(x, axis=-1, keepdims=True)
    if law == "softened":
        return -MU * x / (r*r + 0.65**2)**1.5
    p = {"power_1": 1, "power_2": 2, "power_2_5": 2.5,
         "harmonic": -1, "noncentral": 2}[law]
    radial = -MU * x / r**(p+1)
    if law == "noncentral":
        radial = radial + 0.25 * MU * np.stack([-x[...,1], x[...,0]],axis=-1) / r**(p+1)
    return radial

def trajectory(law, r0, angle):
    # Near-circular initial speed; implicit generator law not supplied to estimators.
    x = np.array([r0*np.cos(angle), r0*np.sin(angle)])
    tangent = np.array([-np.sin(angle), np.cos(angle)])
    ar = -np.dot(field(x,law),x/r0)
    v = 0.97*np.sqrt(ar*r0)*tangent
    xs,vs=[x.copy()],[v.copy()]
    for _ in range(STEPS):
        a = field(x,law)
        x1=x+DT*v+0.5*DT*DT*a
        v=v+0.5*DT*(a+field(x1,law))
        x=x1
        if np.linalg.norm(x)<0.05: raise ValueError("trajectory hit singularity")
        xs.append(x.copy());vs.append(v.copy())
    return np.asarray(xs),np.asarray(vs)

def dataset(law, radii, noise, rng, window=WINDOW):
    rows=[]
    for r0 in radii:
        x,v=trajectory(law,r0,rng.uniform(0,2*np.pi))
        xo=x+rng.normal(0,noise,x.shape)
        vo=v+rng.normal(0,noise,v.shape)
        ix=np.arange(window,len(x)-window,STRIDE)
        # Symmetric finite-window velocity derivative: no oracle acceleration in fit.
        measured=(vo[ix+window]-vo[ix-window])/(2*window*DT)
        rows.append((xo[ix], measured, field(x[ix],law)))
    return tuple(np.concatenate([row[i] for row in rows]) for i in range(3))

def radial_data(x,a):
    r=np.linalg.norm(x,axis=1)
    u=x/r[:,None]
    inward=-np.sum(a*u,axis=1)
    return r,u,inward

def scale_fit(z,y):
    return max(0.,float(np.dot(z,y)/np.dot(z,z)))

def fit_models(x,a):
    r,u,y=radial_data(x,a)
    keep=y>0
    if keep.sum()<2: raise ValueError("insufficient inward samples")
    slope,_=np.polyfit(np.log(r[keep]),np.log(y[keep]),1)
    exponent=float(-slope)
    # Recover scale in untransformed acceleration space, without using targets from generator.
    power={"family":"power","p":exponent,"mu":scale_fit(r**(-exponent),y)}
    fixed={"family":"power","p":2.0,"mu":scale_fit(r**(-2),y)}
    constant={"family":"power","p":0.0,"mu":scale_fit(np.ones_like(r),y)}
    # Restricted softening family, deliberately includes inverse square at epsilon=0.
    # Grid fixed before evaluating; correct softening need not be grid-exact.
    best=None
    for eps in np.linspace(0,1.2,121):
        z=r/(r*r+eps*eps)**1.5
        mu=scale_fit(z,y)
        loss=np.mean((mu*z-y)**2)
        if best is None or loss<best[0]:
            best=(loss,{"family":"softened","eps":float(eps),"mu":mu})
    return {"power":power,"softened":best[1],"fixed_inverse_square":fixed,"constant":constant}, float(1-keep.mean())

def predict(model,x):
    r=np.linalg.norm(x,axis=1)
    u=x/r[:,None]
    if model["family"]=="power": magnitude=model["mu"]*r**(-model["p"])
    else: magnitude=model["mu"]*r/(r*r+model["eps"]**2)**1.5
    return -magnitude[:,None]*u

def nrmse(pred,actual):
    return float(np.sqrt(np.sum((pred-actual)**2)/np.sum(actual**2)))

def tangential_fraction(x,a):
    _,u,y=radial_data(x,a)
    residual=a+y[:,None]*u
    return float(np.sqrt(np.sum(residual**2)/np.sum(a**2)))

def run_one(law,noise,seed):
    rng=np.random.default_rng(seed)
    train,valid,test=[dataset(law,rs,noise,rng) for rs in SPLITS.values()]
    models,dropped=fit_models(train[0],train[1])
    validation={k:nrmse(predict(m,valid[0]),valid[1]) for k,m in models.items()}
    # Select only discovery candidates by observed validation error. Fixed references are not candidates.
    chosen=min(("power","softened"),key=validation.get)
    test_scores={k:nrmse(predict(m,test[0]),test[2]) for k,m in models.items()}
    tang=tangential_fraction(valid[0],valid[1])
    return {"law":law,"noise":noise,"seed":seed,"models":models,"chosen":chosen,
            "validation_observed_nrmse":validation,"test_oracle_nrmse":test_scores,
            "nonpositive_fraction":dropped,"validation_tangential_fraction":tang,
            "central_warning":tang>0.15}

def summarize(records):
    out=[]
    for law in LAWS:
        for noise in NOISE:
            rows=[a for a in records if a["law"]==law and a["noise"]==noise]
            median=lambda x:float(np.median(x))
            out.append({"law":law,"noise":noise,"runs":len(rows),
              "median_p":median([a["models"]["power"]["p"] for a in rows]),
              "median_softening":median([a["models"]["softened"]["eps"] for a in rows]),
              "power_selected":sum(a["chosen"]=="power" for a in rows),
              "median_selected_test_nrmse":median([a["test_oracle_nrmse"][a["chosen"]] for a in rows]),
              "median_power_test_nrmse":median([a["test_oracle_nrmse"]["power"] for a in rows]),
              "median_fixed_test_nrmse":median([a["test_oracle_nrmse"]["fixed_inverse_square"] for a in rows]),
              "median_constant_test_nrmse":median([a["test_oracle_nrmse"]["constant"] for a in rows]),
              "median_tangential":median([a["validation_tangential_fraction"] for a in rows]),
              "central_warnings":sum(a["central_warning"] for a in rows),
              "median_dropped":median([a["nonpositive_fraction"] for a in rows])})
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=Path("results.json"))
    args=parser.parse_args()
    records=[run_one(law,noise,seed) for law in LAWS for noise in NOISE for seed in SEEDS]
    result={"schema_version":1,"numpy":np.__version__,"dt":DT,"steps":STEPS,"stride":STRIDE,
            "window":WINDOW,"mu_generator":MU,"initial_radii":SPLITS,"seeds":SEEDS,
            "noise_levels":NOISE,"warning_threshold":0.15,"summary":summarize(records),"runs":records}
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    for row in result["summary"]:
        print(row["law"],row["noise"],"p=%+.3f"%row["median_p"],"eps=%.2f"%row["median_softening"],
              "power choices",row["power_selected"],"heldout error=%.3f"%row["median_selected_test_nrmse"],
              "warnings",row["central_warnings"])
if __name__=="__main__": main()
