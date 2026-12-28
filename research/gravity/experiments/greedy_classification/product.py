"""GRA-032: additive worst-case depths for independent query factors."""
from functools import lru_cache
from math import prod
from classify import masks,save
A=(0,1,2,4,8,17,18,20)
B=(0,1,2,4,8,17,18,28)
def factor_dp(factors):
    queries=tuple(masks(f) for f in factors)
    @lru_cache(None)
    def dp(states):
        sizes=[s.bit_count() for s in states]
        total=prod(sizes)
        if total==1:return 0,0,0
        options=[]
        for i,(s,qs) in enumerate(zip(states,queries)):
            for q in qs:
                a=s&q;b=s^a
                if not a or not b:continue
                x=dp(states[:i]+(a,)+states[i+1:])
                y=dp(states[:i]+(b,)+states[i+1:])
                score=max(a.bit_count(),b.bit_count())*(total//sizes[i])
                options.append((score,)+tuple(1+max(j,k) for j,k in zip(x,y)))
        m=min(r[0] for r in options)
        return min(r[1] for r in options),min(r[2] for r in options if r[0]==m),max(r[3] for r in options if r[0]==m)
    result=dp(tuple((1<<len(x))-1 for x in factors))
    return result,dp.cache_info().currsize
if __name__=='__main__':
    rows=[]
    for name,factors in [('A',(A,)),('B',(B,)),('AA',(A,A)),('AB',(A,B)),('BB',(B,B)),('AAB',(A,A,B))]:
        (o,g,w),states=factor_dp(factors)
        assert (o,g,w)==(4*len(factors),5*len(factors),5*len(factors))
        rows.append(dict(factors=name,objects=8**len(factors),queries=5*len(factors),optimal=o,best_greedy=g,worst_greedy=w,states=states))
    save('products',rows);print(rows)
