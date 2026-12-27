"""GRA-014: frozen discovery engine, independent seed/domain stress tests.
No new model training algorithms. Compare acceptance diagnostics and
split-conformal-style residual intervals under explicit distribution shifts.
"""
import argparse
import csv
import math
import sys
from pathlib import Path
import numpy as np

SEEDS=tuple(range(700,708))
NOISE=("clean","iid","heteroskedastic","biased")
GATES=("in_domain","shifted_labels","bootstrap","combined")
BOOTSTRAPS=4
THRESHOLD=.05
DISAGREEMENT=.10
ALPHA=.10

def label(y,x,rng,scale,kind):
    if kind=="clean": return y.copy()
    if kind=="iid": return y+rng.normal(0,.05*scale,len(y))
    if kind=="heteroskedastic": return y+rng.normal(0,.05*scale*(.3+np.abs(x[:,0]-1)),len(y))
    if kind=="biased":
        # Same systematic instrumental response in all splits; independent random component.
        return y+.12*scale*(x[:,0]+x[:,1]-2.2)+rng.normal(0,.015*scale,len(y))
    raise ValueError(kind)

def quantile_abs_residual(residual,alpha=ALPHA):
    n=len(residual)
    k=math.ceil((n+1)*(1-alpha))
    return float(np.sort(np.abs(residual))[k-1]) if k<=n else float("inf")

def passes(err,meanerr):
    return bool(err<=THRESHOLD and err<=.5*meanerr)

def run_case(name,fixture,kind,seed):
    f,truth=fixture
    rng=np.random.default_rng(seed)
    # One source-domain split for fit, select, calibrate and evaluate, all independent draws.
    # Shifted validation domain uses labels; test lies beyond that interval.
    tr,va,cal,it,shift,ex=[rng.uniform(lo,hi,(n,2)) for lo,hi,n in [
        (.4,1.8,96),(.4,1.8,96),(.4,1.8,100),(.4,1.8,192),(1.85,2.2,96),(2.4,3.0,192)]]
    get=lambda x: rng.normal(0,1,len(x)) if f is None else f(*x.T)
    t,v,c,i,s,e=(get(x) for x in (tr,va,cal,it,shift,ex))
    scale=max(float(np.std(t)),1e-12)
    train,val,cal_o,it_o,shift_o,ex_o=[label(y,x,rng,scale,kind) for y,x in zip((t,v,c,i,s,e),(tr,va,cal,it,shift,ex))]
    model=discover(tr,train,va,val)
    pred_v=predict(model,va);pred_s=predict(model,shift);pred_e=predict(model,ex)
    mean=np.mean(train)
    v_err=nrmse(pred_v,val);s_err=nrmse(pred_s,shift_o)
    gate_in=passes(v_err,nrmse(np.full(len(val),mean),val))
    gate_shift=gate_in and passes(s_err,nrmse(np.full(len(shift_o),mean),shift_o))
    # Bootstrap gate sees *unlabeled shifted test covariates* only; cannot use test targets.
    # Four resampled fits: descriptive spread, not a probabilistic confidence interval.
    preds=[]
    for _ in range(BOOTSTRAPS):
        ix=rng.integers(0,len(tr),len(tr))
        m=discover(tr[ix],train[ix],va,val)
        preds.append(predict(m,ex))
    spread=float(np.linalg.norm(np.std(preds,axis=0))/max(np.linalg.norm(pred_e),1e-12))
    gate_boot=gate_in and spread<=DISAGREEMENT
    q=quantile_abs_residual(predict(model,cal)-cal_o)
    cov_i=float(np.mean(np.abs(predict(model,it)-it_o)<=q))
    cov_e=float(np.mean(np.abs(pred_e-ex_o)<=q))
    e_err=nrmse(pred_e,e)
    return dict(fixture=name,representable=truth is not None,noise=kind,seed=seed,
                expression=model.expression(),in_validation_nrmse=v_err,shift_validation_nrmse=s_err,
                test_oracle_nrmse=e_err,failed_extrapolation=e_err>.10,
                bootstrap_spread=spread,interval_halfwidth=q,
                in_observed_coverage=cov_i,shift_observed_coverage=cov_e,
                in_domain=gate_in,shifted_labels=gate_shift,bootstrap=gate_boot,combined=gate_shift and gate_boot)

def summarize(rows):
    out=[]
    for kind in (*NOISE,"all"):
        group=[r for r in rows if kind=="all" or r["noise"]==kind]
        for gate in GATES:
            selected=[r for r in group if r[gate]]
            failures=[r for r in selected if r["failed_extrapolation"]]
            good=[r for r in group if not r["failed_extrapolation"]]
            out.append(dict(noise=kind,gate=gate,cases=len(group),accepted=len(selected),bad_accepted=len(failures),
                 bad_among_accepted=len(failures)/len(selected) if selected else None,
                 good_accepted=sum(not r["failed_extrapolation"] for r in selected),good_cases=len(good)))
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--prior-dir",type=Path,default=Path(__file__).resolve().parent.parent/"pattern_discovery")
    args=parser.parse_args();sys.path.insert(0,str(args.prior_dir.resolve()))
    global discover,predict,nrmse
    from symbolic_search import discover,predict,nrmse
    from benchmark import FIXTURES
    from audit import EXTRA
    fixtures={**FIXTURES,**EXTRA}
    rows=[run_case(name,f,kind,seed) for name,f in fixtures.items() for kind in NOISE for seed in SEEDS]
    summary=summarize(rows)
    coverage=[]
    for kind in (*NOISE,"all"):
        sub=[r for r in rows if kind=="all" or r["noise"]==kind]
        for domain in ("in_observed","shift_observed"):
            coverage.append(dict(noise=kind,domain=domain,cases=len(sub),mean_coverage=float(np.mean([r[domain+"_coverage"] for r in sub]))))
    for name,items in (("domain_runs.csv",rows),("gate_summary.csv",summary),("interval_summary.csv",coverage)):
        with open(name,"w",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=list(items[0]));writer.writeheader();writer.writerows(items)
    for r in summary:print(r)
    for r in coverage:print(r)
if __name__=="__main__":main()
