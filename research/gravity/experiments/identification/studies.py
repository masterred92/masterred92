"""GRA-022--025: finite identifiability and measurement reliability."""
import csv, itertools as I, math, random, statistics as S
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction

def write(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def masks(rows):
    n=len(rows);full=(1<<n)-1
    # remove equivalent and uninformative binary partitions
    return sorted({min(x,full^x) for x in (sum(int(row[j])<<i for i,row in enumerate(rows)) for j in range(len(rows[0]))) if x not in (0,full)})

def exact_tree(n,qs):
    @lru_cache(None)
    def opt(s):
        k=s.bit_count()
        if k<=1:return 0,0
        candidates=[]
        for q in qs:
            a=s&q;b=s^a
            if not a or not b:continue
            wa,ea=opt(a);wb,eb=opt(b)
            candidates.append((1+max(wa,wb),k+ea+eb))
        return (min(w for w,e in candidates),min(e for w,e in candidates)) if candidates else (math.inf,math.inf)
    @lru_cache(None)
    def greedy(s):
        k=s.bit_count()
        if k<=1:return 0,0
        a=min((s&q for q in qs if s&q and s&~q),key=lambda a:(abs(2*a.bit_count()-k),a),default=0)
        if not a:return math.inf,math.inf
        wa,ea=greedy(a);wb,eb=greedy(s^a)
        return 1+max(wa,wb),k+ea+eb
    s=(1<<n)-1
    return opt(s),greedy(s),opt.cache_info().currsize

def fixed_min(n,qs):
    pairs=list(I.combinations(range(n),2));full=(1<<len(pairs))-1
    cover=[sum(1<<k for k,(i,j) in enumerate(pairs) if ((q>>i)^(q>>j))&1) for q in qs]
    if not cover or __import__('functools').reduce(int.__or__,cover,0)!=full:return None
    # Branch on most constrained uncovered pair; deduplicate covers; optimal set cover.
    options=[[c for c in cover if c>>j&1] for j in range(len(pairs))]
    @lru_cache(None)
    def solve(left):
        if not left:return 0
        j=min((j for j in range(len(pairs)) if left>>j&1),key=lambda j:len(options[j]))
        return 1+min(solve(left&~c) for c in options[j])
    return solve(full)

def graphs5():
    # independent exact enumeration: each 5-vertex graph represented by min permuted mask.
    n=5;edges=list(I.combinations(range(n),2));idx={e:k for k,e in enumerate(edges)}
    perms=[tuple(idx[tuple(sorted((p[a],p[b])))] for a,b in edges) for p in I.permutations(range(n))]
    rows=[]
    for m in range(1<<len(edges)):
        bits=[k for k in range(len(edges)) if m>>k&1]
        if m!=min(sum(1<<p[k] for k in bits) for p in perms):continue
        e=[edges[k] for k in bits];adj=[set() for _ in range(n)]
        for a,b in e:adj[a].add(b);adj[b].add(a)
        seen={0};front=[0]
        while front:
            for j in adj[front.pop()]-seen:seen.add(j);front.append(j)
        if len(seen)!=n:continue
        d=sorted(map(len,adj));t=sum(len(adj[a]&adj[b]) for a,b in e)//3
        rows.append([len(e),t,*d])
    return rows

def threshold(rows):
    return [[r[j]>=v for j in range(len(r)) for v in sorted({x[j] for x in rows})[1:]] for r in rows]

def decisions():
    families={'bits16':[[h>>i&1 for i in range(4)] for h in range(16)],
      'threshold16':[[h>=i for i in range(1,16)] for h in range(16)],
      'singleton16':[[h==i for i in range(16)] for h in range(16)],
      'graph5_edge_triangle':threshold([r[:2] for r in graphs5()]),
      'graph5_full':threshold(graphs5())}
    out=[]
    for name,rows in families.items():
        # Distinct complete signatures define equivalence classes.
        classes=sorted(set(tuple(r) for r in rows));n=len(classes);qs=masks(classes)
        (w,e),(gw,ge),states=exact_tree(n,qs)
        # Expected cost among classes uniform (not original uniform graph prior when merged).
        out.append(dict(family=name,objects=len(rows),classes=n,queries=len(qs),
            lower_bound=math.ceil(math.log2(n)),optimal_worst=w,optimal_mean=e/n,
            greedy_worst=gw,greedy_mean=ge/n,fixed_min=fixed_min(n,qs),states=states))
    return out

def parity(x):return x.bit_count()&1
def rank(rows):
    basis={}
    for v in rows:
        while v:
            j=v.bit_length()-1
            if j in basis:v^=basis[j]
            else:basis[j]=v;break
    return len(basis)

def affine():
    # 16 maps x_next = c + a1*x1+a2*x2+a3*x3 mod 2.
    # State is three chronological bits, shift left and append prediction.
    out=[]
    for t in (1,2,3,4,8,16):
        passive=Counter();active=Counter()
        for h in range(16):
            for state in range(8):
                inputs=[];x=state
                for _ in range(t):
                    v=8|x;inputs.append(v);x=((x<<1)&7)|parity(h&v)
                r=rank(inputs);survivors=sum(all(parity(g&v)==parity(h&v) for v in inputs) for g in range(16))
                assert survivors==2**(4-r)
                passive[r]+=1
                plan=[8,9,10,12]+[8]*max(0,t-4)
                active[rank(plan[:t])]+=1
        for mode,hist in [('passive',passive),('intervention',active)]:
            out.append(dict(steps=t,mode=mode,cases=sum(hist.values()),unique=hist[4],rank_hist=str(sorted(hist.items())),mean_remaining=sum(c*2**(4-r) for r,c in hist.items())/sum(hist.values())))
    return out

# For linear codes with four message bits, evaluate distinct nonzero parity queries.
def codewords(qs):
    return [sum(parity(h&q)<<i for i,q in enumerate(qs)) for h in range(16)]
def distance(qs):
    return min(w.bit_count() for w in codewords(qs)[1:])
def error_exact(qs,p):
    words=codewords(qs);n=len(qs)
    # Uniform messages; optimal likelihood, including ties. Exact rational.
    hist=Counter(min((y^w).bit_count() for w in words) for y in range(1<<n))
    return 1-sum(Fraction(c,16)*p**d*(1-p)**(n-d) for d,c in hist.items())
def codes():
    out=[]
    for n in range(4,16):
        best=-1;nbest=0;winner=None
        for qs in I.combinations(range(1,16),n):
            d=distance(qs)
            if d>best:best=d;nbest=1;winner=qs
            elif d==best:nbest+=1
        repeat=tuple(1<<(i%4) for i in range(n))
        for method,qs in [('distinct_max_distance',winner),('repeat_bits',repeat)]:
            out.append(dict(n=n,method=method,queries=str(qs),distance=distance(qs),max_distance_ties=nbest if method=='distinct_max_distance' else '',
              error_p01=float(error_exact(qs,Fraction(1,10))),error_p02=float(error_exact(qs,Fraction(1,5)))))
    return out

# GRA-025: compare calibration costs separately from discovery budget.
Q=tuple(tuple(h>>i&1 for h in range(8)) for i in range(3))+tuple(tuple(int(h==i) for h in range(8)) for i in range(8))
def entropy(p):return -sum(v*math.log2(v) for v in p if v>0)
def gain(p,q,e):
    m=sum(w*(e+(1-2*e)*b) for w,b in zip(p,q));return entropy((m,1-m))-entropy((e,1-e))
def update(p,q,y,e):
    p=[w*((1-e) if b==y else e) for w,b in zip(p,q)];z=sum(p);return [w/z for w in p]

def calibrated():
    rows=[]
    for seed in range(600):
        rng=random.Random(seed+25000);truth=rng.randrange(8)
        draws=[[rng.random() for q in Q] for _ in range(24)]
        cal=[[rng.random() for _ in range(64)] for q in Q]
        randomq=[rng.randrange(len(Q)) for _ in draws]
        for mode in ('matched','biased_bits','reverse','heterogeneous'):
            actual={'matched':[.1]*11,'biased_bits':[.35]*3+[.1]*8,'reverse':[.1]*3+[.35]*8,
                'heterogeneous':[.05,.40,.25,.05,.10,.20,.35,.05,.40,.15,.25]}[mode]
            for policy,cal_n in [('random_assumed',0),('random_known',0),('adaptive_assumed',0),('adaptive_known',0),('adaptive_calibrated',4),('adaptive_calibrated',16),('adaptive_calibrated',64)]:
                if policy.endswith('known'):e=actual
                elif cal_n:
                    # Beta(1,1) posterior mean; rates clipped to model domain [0.01,0.49].
                    e=[min(.49,max(.01,(1+sum(u<p for u in us[:cal_n]))/(cal_n+2))) for p,us in zip(actual,cal)]
                else:e=[.1]*11
                p=[.125]*8
                for j,u in enumerate(draws):
                    i=randomq[j] if policy.startswith('random') else max(range(11),key=lambda i:gain(p,Q[i],e[i]))
                    y=Q[i][truth]^int(u[i]<actual[i]);p=update(p,Q[i],y,e[i])
                    if j+1 in (6,12,24):rows.append(dict(seed=seed,mode=mode,policy=policy,cal_per_query=cal_n,cal_cost=11*cal_n,steps=j+1,correct=max(range(8),key=p.__getitem__)==truth,confidence=max(p),logloss=-math.log2(p[truth])))
    groups=defaultdict(list)
    for r in rows:groups[tuple(r[k] for k in ('mode','policy','cal_per_query','cal_cost','steps'))].append(r)
    summary=[dict(zip(('mode','policy','cal_per_query','cal_cost','steps'),k),cases=len(v),accuracy=S.mean(r['correct'] for r in v),confidence=S.mean(r['confidence'] for r in v),logloss=S.mean(r['logloss'] for r in v)) for k,v in groups.items()]
    return rows,summary

def main():
    for name,fn in [('decisions',decisions),('affine',affine),('codes',codes)]:
        r=fn();write(name,r);print(name,len(r),flush=True)
    rows,summary=calibrated();write('calibration_runs',rows);write('calibration_summary',summary);print('calibration',len(rows),flush=True)
if __name__=='__main__':main()
