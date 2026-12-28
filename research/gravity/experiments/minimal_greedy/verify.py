"""GRA-029: independently check minimal strict greedy counterexample."""
import csv
from functools import lru_cache
N=8
QUERIES=(22,24,48,66,123)
TREE=(24,(22,4,3),(66,(22,1,6),(123,(48,5,0),(22,2,7))))
def path(h):
    node=TREE;steps=[]
    while isinstance(node,tuple):
        q,y,n=node
        assert q in QUERIES
        yes=bool(q&(1<<h));steps.append((q,yes));node=y if yes else n
    return node,steps
def check():
    full=(1<<N)-1
    assert len(set(tuple(q>>h&1 for q in QUERIES) for h in range(N)))==N
    assert max(min(q.bit_count(),(q^full).bit_count()) for q in QUERIES)==3
    assert [q for q in QUERIES if min(q.bit_count(),(q^full).bit_count())==3]==[22]
    big=full^22;assert big.bit_count()==5
    assert all((big&q).bit_count() in (0,1,4,5) for q in QUERIES)
    rows=[]
    for h in range(N):
        leaf,steps=path(h);assert leaf==h and len(steps)<=4
        rows.append(dict(object=h,**{'q_'+str(q):q>>h&1 for q in QUERIES},leaf=leaf,depth=len(steps),path=str(steps)))
    return rows

def independent_depths(qs=QUERIES,n=N):
    # Tuple/set solver, independent of mask recurrence used in the search.
    tests=[frozenset(i for i in range(n) if q>>i&1) for q in qs]
    @lru_cache(None)
    def recurse(S):
        if len(S)<=1:return 0,0,0
        splits=[(S&Q,S-Q) for Q in tests if S&Q and S-Q]
        if not splits:return float('inf'),float('inf'),float('inf')
        options=[]
        for a,b in splits:
            x,y=recurse(a),recurse(b)
            options.append((min(len(a),len(b)),)+tuple(1+max(i,j) for i,j in zip(x,y)))
        m=max(r[0] for r in options)
        return min(r[1] for r in options),min(r[2] for r in options if r[0]==m),max(r[3] for r in options if r[0]==m)
    return recurse(frozenset(range(n)))

if __name__=='__main__':
    rows=check();assert independent_depths()==(4,5,5)
    with open('witness.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print('Verified 8 objects, 5 questions, optimal depth 4, greedy 5.')
