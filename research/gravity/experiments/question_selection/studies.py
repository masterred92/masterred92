"""GRA-026--028: counterexamples, complementary questions, and budgeted reliability."""
import csv, itertools as I, math, random, statistics as S
from collections import defaultdict, Counter
from functools import lru_cache
from fractions import Fraction as F

def write(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def distances(n,qs):
    full=(1<<n)-1
    # Check all objects have different full answer signatures.
    if len({tuple(q>>i&1 for q in qs) for i in range(n)})!=n:return None
    @lru_cache(None)
    def dp(s):
        k=s.bit_count()
        if k<=1:return (0,0,0)
        splits={(min(a,s^a),max(a,s^a)) for q in qs if (a:=s&q) and a!=s}
        balance=min(max(a.bit_count(),b.bit_count()) for a,b in splits)
        options=[]
        for a,b in splits:
            x,y=dp(a),dp(b)
            options.append((1+max(x[0],y[0]),1+max(x[1],y[1]),1+max(x[2],y[2]),max(a.bit_count(),b.bit_count())))
        balanced=[o for o in options if o[3]==balance]
        return min(o[0] for o in options),min(o[1] for o in balanced),max(o[2] for o in balanced)
    return dp(full)

def root_table(n,qs):
    # Compute independent per-root optimal depths by recursively solving residual subproblems.
    @lru_cache(None)
    def opt(s):
        if s.bit_count()<=1:return 0
        return min(1+max(opt(a),opt(s^a)) for q in qs if (a:=s&q) and a!=s)
    full=(1<<n)-1
    return [(q,(q&full).bit_count(),(full^q).bit_count(),1+max(opt(q),opt(full^q))) for q in qs]
def greedy_audit():
    summaries=[];witnesses=[]
    def run(n,tag,libraries):
        hist=Counter();total=0;valid=0;first_tie=None;first_strict=None
        for qs in libraries:
            total+=1;d=distances(n,qs)
            if d is None:continue
            valid+=1;hist[d]+=1
            if d[2]>d[0] and first_tie is None:first_tie=(qs,d)
            if d[1]>d[0] and first_strict is None:first_strict=(qs,d)
        summaries.append(dict(n=n,design=tag,total=total,separating=valid,
          tie_sensitive=sum(v for (o,b,w),v in hist.items() if w>o and b==o),
          strict_greedy=sum(v for (o,b,w),v in hist.items() if b>o),
          max_worst_gap=max((w-o for o,b,w in hist),default=0),
          max_best_gap=max((b-o for o,b,w in hist),default=0)))
        for kind,example in [('any_greedy_failure',first_tie),('all_ties_fail',first_strict)]:
            if example:
                qs,(o,b,w)=example
                witnesses.append(dict(n=n,design=tag,kind=kind,masks=str(qs),opt=o,best_greedy=b,worst_greedy=w,root_table=str(root_table(n,qs))))
    for n in range(3,6):
        p=range(1,1<<(n-1))
        run(n,'all_libraries',(qs for k in range(len(p)+1) for qs in I.combinations(p,k)))
    n=6;p=range(1,1<<(n-1))
    run(n,'all_at_most_4_queries',(qs for k in range(5) for qs in I.combinations(p,k)))
    for n in range(6,13):
        rng=random.Random(26000+n);full=(1<<n)-1
        def sample():
            for j in range(1600):
                # Query density varies across libraries; complements merged.
                k=rng.randint(math.ceil(math.log2(n)),min(18,(1<<(n-1))-1));qs=set()
                while len(qs)<k:
                    p=rng.choice((.15,.25,.5,.5,.75,.85))
                    m=sum((rng.random()<p)<<i for i in range(n))
                    if m not in (0,full):qs.add(min(m,full^m))
                yield tuple(sorted(qs))
        run(n,'seeded_random',sample())
    return summaries,witnesses

# GRA-027: k-bit parity target, all underlying uniform independent bits.
# An answer to any proper subset of coordinates leaves target uniform.
def parity_audit():
    rows=[]
    for n in range(2,13):
        for k in range(n+1):
            counts=defaultdict(lambda:[0,0])
            for x in range(1<<n):counts[x&((1<<k)-1)][x.bit_count()&1]+=1
            success=F(sum(max(c) for c in counts.values()),1<<n)
            assert success==(F(1,2) if k<n else F(1))
            # Uniform per-question cost 1/(4*n), reward 1 if correct.
            cost=F(k,4*n)
            rows.append(dict(n=n,observed=k,accuracy=str(success),information_bits=int(k==n),
                net_value=str(success-cost),cost=str(cost)))
    return rows

# GRA-028: shared calibration under an identical total measurement budget.
Q=tuple(tuple(h>>i&1 for h in range(8)) for i in range(3))+tuple(tuple(int(h==i) for h in range(8)) for i in range(8))
def entropy(p):return -sum(v*math.log2(v) for v in p if v>0)
def gain(p,q,e):
    m=sum(w*(e+(1-2*e)*b) for w,b in zip(p,q));return entropy((m,1-m))-entropy((e,1-e))
def update(p,q,y,e):
    p=[w*((1-e) if b==y else e) for w,b in zip(p,q)];z=sum(p);return [w/z for w in p]
def budget_allocation(cal_n,targets=8,budget=160):
    leftover=budget-11*cal_n
    if leftover<0:raise ValueError('budget too small')
    return [leftover//targets+(i<leftover%targets) for i in range(targets)]
def budgeted():
    rows=[]
    # 200 batch seeds; 8 distinct targets share instrumental reliability.
    for seed in range(200):
        rng=random.Random(28000+seed)
        truths=[rng.randrange(8) for _ in range(8)]
        draws=[[[rng.random() for q in Q] for _ in range(20)] for h in truths]
        cal=[[rng.random() for _ in range(12)] for q in Q]
        randomq=[[rng.randrange(11) for _ in range(20)] for h in truths]
        for mode in ('matched','biased_bits','heterogeneous','drift'):
            rates={'matched':[.1]*11,'biased_bits':[.35]*3+[.1]*8,
              'heterogeneous':[.05,.40,.25,.05,.10,.20,.35,.05,.40,.15,.25],
              'drift':[.35]*3+[.1]*8}[mode]
            # In drift, calibration occurs before the flip-rate reversal.
            cal_rates=[.1]*3+[.35]*8 if mode=='drift' else rates
            for policy,c in [('random_assumed',0),('adaptive_assumed',0),('adaptive_known',0),
                              ('adaptive_calibrated',4),('adaptive_calibrated',8),('adaptive_calibrated',12)]:
                if policy=='adaptive_known':e=rates
                elif c:e=[min(.49,max(.01,(1+sum(u<a for u in us[:c]))/(c+2))) for a,us in zip(cal_rates,cal)]
                else:e=[.1]*11
                budgets=budget_allocation(c)
                assert sum(budgets)+11*c==160
                acc=[];loss=[]
                for t,truth in enumerate(truths):
                    p=[.125]*8
                    for j in range(budgets[t]):
                        i=randomq[t][j] if policy=='random_assumed' else max(range(11),key=lambda i:gain(p,Q[i],e[i]))
                        y=Q[i][truth]^int(draws[t][j][i]<rates[i]);p=update(p,Q[i],y,e[i])
                    acc.append(max(range(8),key=p.__getitem__)==truth);loss.append(-math.log2(p[truth]))
                rows.append(dict(seed=seed,mode=mode,policy=policy,cal_per_query=c,cal_cost=11*c,
                    discovery_cost=sum(budgets),total_cost=160,accuracy=S.mean(acc),logloss=S.mean(loss)))
    groups=defaultdict(list)
    for r in rows:groups[tuple(r[k] for k in ('mode','policy','cal_per_query','cal_cost','discovery_cost','total_cost'))].append(r)
    out=[dict(zip(('mode','policy','cal_per_query','cal_cost','discovery_cost','total_cost'),k),
        batches=len(v),targets=len(v)*8,accuracy=S.mean(r['accuracy'] for r in v),logloss=S.mean(r['logloss'] for r in v)) for k,v in groups.items()]
    return rows,out
def main():
    a,w=greedy_audit();write('greedy_summary',a);write('greedy_witnesses',w);print('greedy',len(a),len(w),flush=True)
    a=parity_audit();write('parity',a);print('parity',len(a),flush=True)
    r,a=budgeted();write('budget_runs',r);write('budget_summary',a);print('budget',len(r),flush=True)
if __name__=='__main__':main()
