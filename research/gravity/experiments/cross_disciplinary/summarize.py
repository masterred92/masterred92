import csv, statistics as S
from collections import defaultdict
from studies import write

def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def group(name,keys):
    g=defaultdict(list)
    for r in read(name):g[tuple(r[k] for k in keys)].append(r)
    return g
def summarize():
    rows=[]
    for (family,prefix),v in group('sequences',['family','prefix']).items():
        counts={k:sum(r[k]=='True' for r in v) for k in ['accepted','correct','unanimous','unanimous_correct']}
        rows.append(dict(family=family,prefix=prefix,cases=len(v),**counts))
    write('sequence_summary',rows)
    rows=[]
    for (mode,policy,steps),v in group('active',['mode','policy','steps']).items():
        rows.append(dict(mode=mode,policy=policy,steps=steps,cases=len(v),accuracy=S.mean(r['correct']=='True' for r in v),confidence=S.mean(float(r['confidence']) for r in v),logloss=S.mean(float(r['logloss']) for r in v),entropy=S.mean(float(r['entropy']) for r in v)))
    write('active_summary',rows)
    rows=[]
    for (r,eps),v in group('chaos',['r','epsilon']).items():
        times=[int(x['horizon']) for x in v if x['horizon']]
        rows.append(dict(r=r,epsilon=eps,cases=len(v),crossed=len(times),median_horizon=S.median(times) if times else '',mean_lyapunov=S.mean(float(x['lyapunov']) for x in v)))
    write('chaos_summary',rows)
if __name__=='__main__':summarize()
