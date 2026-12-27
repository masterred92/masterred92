"""GRA-008: compact, transparent sparse symbolic-library regression.
Fits linear coefficients over a fixed grammar; does not perform unrestricted
symbolic search. Test targets are never given to fit or select.
"""
from dataclasses import dataclass
from itertools import combinations
import numpy as np

@dataclass(frozen=True)
class Model:
    names: tuple
    coefficients: tuple
    validation_score: float
    def expression(self):
        return " + ".join(f"{c:.8g}*{n}" for n,c in zip(self.names,self.coefficients))

def library(x):
    x=np.asarray(x,float)
    if x.ndim!=2 or x.shape[1]!=2 or np.any(x<=0):
        raise ValueError("expected strictly positive two-column data")
    a,b=x.T
    d={"1":np.ones(len(x))}
    for name,v in (("x",a),("y",b)):
        for p in (-2,-1,-.5,.5,1,2,3):
            d[f"{name}^{p:g}"]=v**p
        for label,fn in (("sin",np.sin),("cos",np.cos),("log",np.log),("exp",np.exp)):
            d[f"{label}({name})"]=fn(v)
    for i,j in ((1,1),(2,1),(1,2),(-1,1),(1,-1),(-1,-1)):
        d[f"x^{i}*y^{j}"]=a**i*b**j
    return d

def nrmse(pred,y):
    return float(np.linalg.norm(pred-y)/max(np.linalg.norm(y),1e-12))

def predict(model,x):
    terms=library(x)
    return sum(c*terms[n] for n,c in zip(model.names,model.coefficients))

def fit_affine(train_x,train_y,val_x,val_y):
    basis=("1","x^1","y^1")
    tr=library(train_x);va=library(val_x)
    a=np.column_stack([tr[n] for n in basis])
    c=np.linalg.lstsq(a,train_y,rcond=None)[0]
    return Model(basis,tuple(map(float,c)),nrmse(np.column_stack([va[n] for n in basis])@c,val_y))

def discover(train_x,train_y,val_x,val_y,max_terms=3,beam_width=12,penalty=.0005):
    """Search training-ranked supports, select via validation error + term penalty.
    Always includes intercept (possibly zero); penalty counts non-intercept terms.
    """
    tr=library(train_x);va=library(val_x)
    names=tuple(tr)
    T=np.column_stack([tr[n] for n in names])
    V=np.column_stack([va[n] for n in names])
    y=np.asarray(train_y);vy=np.asarray(val_y)
    scale=max(np.linalg.norm(y),1e-12)
    cache={}
    def fit(s):
        if s not in cache:
            idx=(0,)+s
            c=np.linalg.lstsq(T[:,idx],y,rcond=None)[0]
            train=float(np.linalg.norm(T[:,idx]@c-y)/scale)
            val=nrmse(V[:,idx]@c,vy)+penalty*len(s)
            cache[s]=(train,val,c)
        return cache[s]
    beam=[()]
    eligible=[()]
    fit(())
    for depth in range(1,max_terms+1):
        expanded={tuple(sorted(s+(j,))) for s in beam for j in range(1,len(names)) if j not in s}
        for s in expanded: fit(s)
        # Beam is ranked solely using train residual; then validation selects from retained models.
        beam=sorted(expanded,key=lambda s:(fit(s)[0],s))[:beam_width]
        eligible.extend(beam)
    chosen=min(eligible,key=lambda s:(fit(s)[1],len(s),s))
    _,val,c=fit(chosen)
    idx=(0,)+chosen
    return Model(tuple(names[j] for j in idx),tuple(map(float,c)),float(val))
