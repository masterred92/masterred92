"""GRA-030: complete normal-form enumeration and truncated-bound lookahead."""
import csv, itertools as I, math
from collections import Counter
from functools import lru_cache

def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def masks(rows,k=5):
    return tuple(sum((r>>i&1)<<j for j,r in enumerate(rows)) for i in range(k))
def solve(rows,k=5):
    qs=masks(rows,k);n=len(rows)
    @lru_cache(None)
    def splits(s):
        return tuple({(min(a,s^a),max(a,s^a)) for q in qs if (a:=s&q) and a!=s})
    @lru_cache(None)
    def bound(s,h):
        if s.bit_count()<=1:return 0
        if not h:return (s.bit_count()-1).bit_length()
        return min(1+max(bound(a,h-1),bound(b,h-1)) for a,b in splits(s))
    @lru_cache(None)
    def depth(s,h):
        if s.bit_count()<=1:return (0,0)
        opts=[]
        for a,b in splits(s):
            x,y=depth(a,h),depth(b,h)
            balance=max(a.bit_count(),b.bit_count())
            # h=0 is ordinary balance; h>=1 uses a depth-h relaxed minimax bound.
            score=(balance,) if not h else (1+max(bound(a,h-1),bound(b,h-1)),balance)
            opts.append((score,1+max(x[0],y[0]),1+max(x[1],y[1])))
        m=min(o[0] for o in opts)
        return min(o[1] for o in opts if o[0]==m),max(o[2] for o in opts if o[0]==m)
    full=(1<<n)-1
    return bound(full,n),[depth(full,h) for h in range(5)]

# Canonical under object permutation, column permutation and independent complement.
# Choose one actual row as origin; lex smallest translated/permuted sorted rows.
PERMS=list(I.permutations(range(5)))
TRANS=[tuple(sum((r>>j&1)<<i for i,j in enumerate(p)) for r in range(32)) for p in PERMS]
@lru_cache(None)
def canonical(rows):
    return min(tuple(sorted(t[r^a] for r in rows)) for a in rows for t in TRANS)
def normal_forms():
    for extra in I.combinations(range(16),3):
        yield (0,1,2,4,8,*(16+r for r in extra))
def main():
    rows=[];groups={};hist=Counter();lh=Counter()
    for r in normal_forms():
        opt,depths=solve(r)
        hist[(opt,*depths[0])]+=1
        if depths[0][0]<=opt:continue
        key=canonical(r)
        groups[key]=groups.get(key,0)+1
        lh[tuple(d[1] for d in depths)]+=1
        rows.append(dict(rows=str(r),canonical=str(key),optimal=opt,
             **{f'lookahead_{h}_{t}':d[j] for h,d in enumerate(depths) for j,t in enumerate(('best','worst'))}))
    out=[]
    for key,count in sorted(groups.items()):
        opt,depths=solve(key)
        out.append(dict(canonical=str(key),normal_forms=count,optimal=opt,
             **{f'lookahead_{h}_{t}':d[j] for h,d in enumerate(depths) for j,t in enumerate(('best','worst'))}))
    save('classes',out);save('strict_forms',rows)
    save('normal_form_summary',[dict(optimal=o,greedy_best=b,greedy_worst=w,count=c) for (o,b,w),c in sorted(hist.items())])
    print('all',sum(hist.values()),'strict',len(rows),'classes',len(groups),'lookahead',lh)
    print(*out,sep='\n')
if __name__=='__main__':main()
