"""Exact branch recursion to test whether longer queries can reduce certification cost."""
from study import *
def solve(diffs,costs):
    ds=[]
    for d in sorted(set(diffs),key=lambda d:(d.bit_count(),d)):
        if not any(d&e==e for e in ds):ds.append(d)
    covers=[sum((1<<j) for j,d in enumerate(ds) if d>>i&1) for i in range(len(costs))]
    @cache
    def go(s):
        if not s:return (0,0)
        j=(s&-s).bit_length()-1
        options=[(i,c) for i,c in enumerate(costs) if ds[j]>>i&1]
        return min((c+val, m|(1<<i)) for i,c in options for val,m in [go(s&~covers[i])])
    cost,mask=go((1<<len(ds))-1)
    assert all(d&mask for d in diffs)
    return cost,mask,go.cache_info().currsize
def main():
    rows=[]
    for horizon in (3,4,5):
        M=Model(2,3,horizon)
        for h in M.ins:
            c,s,n=solve([h^x for x in M.sigs if h!=x],M.cost)
            rows.append(dict(horizon=horizon,signature_short=h&32767,cost=c,queries=s.bit_count(),words=' '.join(w or 'eps' for i,w in enumerate(M.ws) if s>>i&1),dp_states=n))
        print(horizon,sum(r['cost'] for r in rows if r['horizon']==horizon)/26,flush=True)
    write('horizon.csv',rows)
if __name__=='__main__':main()
