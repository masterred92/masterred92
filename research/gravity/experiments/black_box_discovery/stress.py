"""Out-of-class detection and observation noise; exact evaluator is separate."""
import random, collections, math
import numpy as np
from benchmark import *
def ood():
    ws=words(4);vs=words(5);cat=catalog(3,ws);sigs=sorted(cat);cols=mask_columns(sigs,ws)
    rng=random.Random(20261228);rows=[]
    for trial in range(3000):
        d=(tuple(rng.randrange(4) for _ in range(8)),rng.randrange(16))
        s=(1<<len(sigs))-1;queries=0
        while s.bit_count()>1:
            i=greedy(s,cols,ws);s=s&cols[i] if answer(d,ws[i]) else s&~cols[i];queries+=1
        full=cat.get(signature(d,ws))
        early=cat[sigs[s.bit_length()-1]] if s else None
        # Ground truth: equivalent iff one of the 3-state languages is equivalent.
        # Any equivalent language must match all <=4 words, so only full candidate matters.
        truth=full is not None and shortest(d,full) is None
        full5=full is not None and all(answer(d,w)==answer(full,w) for w in vs)
        assert full5==truth
        def verdict(c):
            return 'reject' if c is None else 'correct' if shortest(d,c) is None else 'false_accept'
        rows.append(dict(trial=trial,in_model=int(truth),early=verdict(early),full4=verdict(full),full5=verdict(full if full5 else None),early_queries=queries))
    write('ood_runs.csv',rows)
    summary=[]
    for status in [0,1]:
        for method in ['early','full4','full5']:
            subset=[r for r in rows if r['in_model']==status];counts=collections.Counter(r[method] for r in subset)
            summary.append(dict(in_model=status,method=method,runs=len(subset),correct=counts['correct'],reject=counts['reject'],false_accept=counts['false_accept']))
    write('ood_summary.csv',summary);print(summary)
def noise():
    ws=words(4);cat=catalog(3,ws);sigs=sorted(cat);cols=mask_columns(sigs,ws)
    rows=[]
    matrix=np.array([[(sig>>i)&1 for sig in sigs] for i in range(len(ws))],dtype=float)
    # Same targets and random variates across policies. Repeated observation of word allowed.
    # Equal total observation count, not equal symbol count. Matched vs mis-specified noise.
    for actual in [.05,.15]:
        for trial in range(300):
            rng=random.Random(80000+trial);target=rng.randrange(len(sigs));flips=[rng.random()<actual for _ in range(32)]
            for policy,assumed in [('random',actual),('adaptive',actual),('adaptive_mismatch',.01)]:
                rng2=random.Random(90000+trial);p=np.full(len(sigs),1/len(sigs));cost=0
                for step,flip in enumerate(flips,1):
                    if policy=='random':i=rng2.randrange(len(ws))
                    else:
                        # Mutual information max at predicted answer probability 1/2, symmetric BSC.
                        mass=matrix @ p
                        i=min(range(len(ws)),key=lambda k:(abs(mass[k]-.5),len(ws[k]),k))
                    y=((sigs[target]>>i)&1)^flip
                    p *= np.where(matrix[i]==y,1-assumed,assumed)
                    p /= p.sum();cost+=1+len(ws[i])
                    if step in (16,32):
                        best=int(np.argmax(p))
                        rows.append(dict(actual=actual,trial=trial,policy=policy,queries=step,cost=cost,correct=int(best==target),confidence=p[best],accepted=int(p[best]>=.95),logloss=-math.log(p[target])))
    write('noise_runs.csv',rows)
    summary=[]
    for key in sorted({(r['actual'],r['policy'],r['queries']) for r in rows}):
        a,p,k=key;rs=[r for r in rows if (r['actual'],r['policy'],r['queries'])==key];acc=[r for r in rs if r['accepted']]
        summary.append(dict(actual=a,policy=p,queries=k,runs=len(rs),accuracy=sum(r['correct'] for r in rs)/len(rs),accepted=len(acc),false_accept=sum(not r['correct'] for r in acc),mean_cost=sum(r['cost'] for r in rs)/len(rs),mean_logloss=sum(r['logloss'] for r in rs)/len(rs)))
    write('noise_summary.csv',summary);print(summary)
if __name__=='__main__':
    ood();noise()
