"""Matched audits after exact discovery. Python 3.12, standard library."""
import sys,random,csv,itertools,math
from pathlib import Path
from collections import Counter,defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'question_discovery'))
from study import words,catalog,sig,equivalent
root=Path(__file__).resolve().parent
W=words(6)
C=catalog(2,W)
P={h&127:h for h in C}
assert len(P)==len(C)==26
A=defaultdict(set)
known=catalog(3,W)
for x in known:
    if x&127 in P and x not in C:A[P[x&127]].add(x)
blocks=[list(range(2**k-1,2**(k+1)-1)) for k in range(3,7)]
def design(h,method):
    rivals=sorted(A[h]);left=rivals[:];chosen=[]
    if method=="double":
        # Improve the popular plan by coordinate ascent on two-hit coverage.
        chosen=design(h,"popular")
        def value(v):
            hits=[sum((h^x)>>i&1 for i in v) for x in rivals]
            return sum(d>=2 for d in hits),sum(d>=1 for d in hits),sum(hits)
        while True:
            old=value(chosen)
            for j,b in enumerate(blocks):
                chosen=max([chosen]+[chosen[:j]+[i]+chosen[j+1:] for i in b],key=value)
            if value(chosen)==old:return chosen
    for block in blocks:
        def score(i):
            disagreement=lambda xs:sum((x^h)>>i&1 for x in xs)
            if method=='first':return 0
            if method=='popular':return disagreement(rivals)
            if method=='rare':return -disagreement(rivals)
            if method=='cover':return disagreement(left)
            if method=='alternating':return sum(a!=b for a,b in zip(W[i],W[i][1:]))
            if method=='diverse':
                return min((sum(a!=b for a,b in zip(W[i],W[j])) for j in chosen),default=0)
            raise ValueError
        i=max(block,key=score);chosen.append(i)
        left=[x for x in left if not ((x^h)>>i&1)]
    return chosen
methods=['first','random','popular','cover','rare','alternating','diverse','double']
plans={(h,m):design(h,m) for h in C for m in methods if m!='random'}
def distribution(h,x,m):
    if m!='random':return {sum((x^h)>>i&1 for i in plans[h,m]):1.}
    dist={0:1.}
    for b in blocks:
        p=sum((x^h)>>i&1 for i in b)/len(b)
        dist={k:dist.get(k,0)*(1-p)+dist.get(k-1,0)*p for k in range(len(dist)+1)}
    return dist
def detect(d,e,threshold):
    # probability of threshold or more contradictory majority votes
    p=e*e*(3-2*e)
    probs=[1.]
    for i in range(4):
        a=1-p if i<d else p
        probs=[(probs[j] if j<len(probs) else 0)*(1-a)+(probs[j-1] if j else 0)*a for j in range(len(probs)+1)]
    return sum(probs[threshold:])
def sample(n,seed,size):
    rng=random.Random(seed);out=[];counts=Counter()
    for _ in range(size):
        d=tuple(rng.randrange(n) for _ in range(2*n)),rng.randrange(1<<n)
        x=sig(d,W);h=P.get(x&127)
        if h is None:counts['prefix_reject']+=1;continue
        if x==h and equivalent(d,C[h]):counts['in_class']+=1;continue
        if x in known and equivalent(d,known[x]):counts["proxy_match"]+=1;continue
        out.append((h,x))
    counts["proxy_match"]+=0
    return out,counts
def save(name,rows):
    with (root/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    data={'proxy':[(h,x) for h in C for x in A[h]],'valid':[(h,h) for h in C]}
    counts=[]
    for n in (4,5,6):
        for seed in (41111,41112,41113):
            group=f'n{n}_{seed}'
            data[group],cnt=sample(n,seed+100*n,4000)
            counts.append(dict(group=group,total=4000,**cnt,survivors=len(data[group]),invisible=sum(x==h for h,x in data[group])))
    # Exactly one exception on the query menu, every position equally represented.
    data['single']=[(h,h^(1<<i)) for h in C for b in blocks for i in b]
    rows=[]
    for group,pool in data.items():
        for m in methods:
            hist=Counter()
            for h,x in pool:hist.update(distribution(h,x,m))
            assert abs(sum(hist.values())-len(pool))<1e-7
            for e in (0,.05,.15):
                for t in (1,2):
                    rate=sum(hist[d]*detect(d,e,t) for d in range(5))/len(pool)
                    rows.append(dict(group=group,method=m,n=len(pool),flip=e,threshold=t,rejection=round(rate,10),**{'d'+str(k):hist[k] for k in range(5)}))
    save('results.csv',rows);save('pools.csv',counts)
    save('plans.csv',[dict(prefix=h&127,method=m,rivals=len(A[h]),queries=' '.join(W[i] for i in v)) for (h,m),v in plans.items()])
    for e,t in [(0,1),(.15,1),(.15,2)]:
        for m in methods:
            r=[z for z in rows if z['method']==m and z['flip']==e and z['threshold']==t]
            print(e,t,m,*[round(z['rejection'],4) for z in r])
if __name__=='__main__':main()
