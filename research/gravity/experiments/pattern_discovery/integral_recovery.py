"""GRA-009: fit force exponent from velocity increments, not pointwise derivative.
Comparison uses identical held-out validation observable across window lengths.
Original numpy-only implementation; not Weak SINDy.
"""
import csv
from pathlib import Path
import json
import numpy as np
DT=.005; STEPS=600; STRIDE=10
WINDOWS=(2,5,15,30); EVAL_WINDOW=20
SEEDS=tuple(range(200,205)); NOISE=(0.,.001,.01)
# Candidate exponent grid: continuous law approximated by a discrete search.
GRID=np.linspace(-1.5,3.5,201)
SPLIT=((.85,1.15,1.45,1.75),(.95,1.3,1.6),(2.1,2.5,2.9))
MU=1.7

def field(x,p,mu=MU):
    r=np.linalg.norm(x,axis=-1,keepdims=True)
    return -mu*x/r**(p+1)

def orbit(r,theta,p):
    x=np.array([r*np.cos(theta),r*np.sin(theta)])
    v=.97*np.sqrt(MU*r**(1-p))*np.array([-np.sin(theta),np.cos(theta)])
    xs=[x.copy()];vs=[v.copy()]
    for _ in range(STEPS):
        a=field(x,p)
        xn=x+DT*v+.5*DT**2*a
        v=v+.5*DT*(a+field(xn,p));x=xn
        xs.append(x.copy());vs.append(v.copy())
    return np.array(xs),np.array(vs)

def make_split(radii,p,noise,rng):
    out=[]
    for r in radii:
        x,v=orbit(r,rng.uniform(0,2*np.pi),p)
        out.append((x+rng.normal(0,noise,x.shape),v+rng.normal(0,noise,v.shape),x))
    return out

def observations(data,w):
    # Starts/ends and centre times aligned for every choice of w.
    # All windows remain within trajectories.
    xs=[]; targets=[]; ix=np.arange(max(WINDOWS),STEPS-max(WINDOWS)+1,STRIDE)
    for x,v,_ in data:
        xs.append(x)
        targets.append((v[ix+w]-v[ix-w])/(2*w*DT))
    return np.asarray(xs),np.asarray(targets),ix

def features(data,w,method,grid=GRID):
    xs,target,ix=observations(data,w)
    # Shape (exponent, trajectory, timestep, vector coordinate).
    rad=np.linalg.norm(xs,axis=-1)
    values=-xs[None,:,:,:]/rad[None,:,:,None]**(grid[:,None,None,None]+1)
    if method=="point":
        z=values[:,:,ix,:]
    elif method=="integral":
        # trapezoid cumulative integral, divided by time interval (dt cancels).
        c=np.concatenate([np.zeros_like(values[:,:,:1,:]),np.cumsum((values[:,:,1:,:]+values[:,:,:-1,:])*.5,axis=2)],axis=2)
        z=(c[:,:,ix+w,:]-c[:,:,ix-w,:])/(2*w)
    else:raise ValueError(method)
    return z.reshape(len(grid),-1),target.ravel()

def fit(data,w,method):
    z,y=features(data,w,method)
    mus=np.maximum(0,(z@y)/np.maximum(np.sum(z*z,axis=1),1e-15))
    err=np.sum((mus[:,None]*z-y)**2,axis=1)
    i=np.argmin(err)
    return float(GRID[i]),float(mus[i])

def score_val(data,p,mu):
    z,y=features(data,EVAL_WINDOW,"integral",np.array([p]))
    return float(np.linalg.norm(mu*z[0]-y)/np.linalg.norm(y))

def score_test(data,p,mu,true_p):
    # true accelerations only used for synthetic test evaluation
    x=np.concatenate([row[0] for row in data]);truth=np.concatenate([row[2] for row in data])
    return float(np.linalg.norm(field(x,p,mu)-field(truth,true_p))/np.linalg.norm(field(truth,true_p)))

def run(p,noise,seed):
    rng=np.random.default_rng(seed)
    train,val,test=[make_split(rs,p,noise,rng) for rs in SPLIT]
    out=[]
    for method in ("point","integral"):
        candidates=[]
        for w in WINDOWS:
            exponent,mu=fit(train,w,method)
            candidates.append((score_val(val,exponent,mu),w,exponent,mu))
        validation,w,exponent,mu=min(candidates)
        out.append(dict(true_p=p,noise=noise,seed=seed,method=method,selected_window=w,p=exponent,mu=mu,
                        validation_nrmse=validation,test_nrmse=score_test(test,exponent,mu,p)))
    return out

def main():
    rows=[r for p in (1.,2.,2.5,-1.) for noise in NOISE for seed in SEEDS for r in run(p,noise,seed)]
    with open("integral_runs.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    summary=[]
    for p in (1.,2.,2.5,-1.):
        for noise in NOISE:
            for method in ("point","integral"):
                sub=[r for r in rows if r["true_p"]==p and r["noise"]==noise and r["method"]==method]
                summary.append(dict(true_p=p,noise=noise,method=method,runs=len(sub),
                    median_p=float(np.median([r["p"] for r in sub])),
                    median_window=float(np.median([r["selected_window"] for r in sub])),
                    median_test_nrmse=float(np.median([r["test_nrmse"] for r in sub]))))
    with open("integral_summary.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
    Path("integral_results.json").write_text(json.dumps({"numpy":np.__version__,"summary":summary,"runs":rows},indent=2)+"\n")
    for r in summary:print(r)
if __name__=="__main__":main()
