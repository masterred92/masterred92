"""Independent of the heuristic. Exact greedy depths for fixed libraries."""
from functools import cache
from itertools import product

A=(0,1,2,4,8,17,18,20)
B=(*A[:-1],28)
P=0x6f23236fdc6f2323
L=0x27272e2727272e27
BAD=0x272727272727272e
T=(0xc89dc0648a3bfbdc,0x2ce74ce7aa072b27)

@cache
def test(n,i,j,q):
    return sum(1<<k for k,p in enumerate(product(range(8),repeat=n))
               if (q>>(8*p[i]+p[j] if i!=j else p[i]))&1)

def verify(types,edges):
    n=len(types)
    tests=[test(n,i,i,sum(1<<a for a,v in enumerate(t) if v>>b&1))
           for i,t in enumerate(types) for b in range(5)]
    tests.extend(test(n,i,j,q) for i,j,q in edges)

    @cache
    def walk(s):
        m=s.bit_count()
        if m==1:
            return 0,0
        scores=[(abs(m-2*(a:=s&t).bit_count()),a) for t in tests]
        best=min(scores)[0]
        assert best<m
        values=[tuple(1+max(u,v) for u,v in zip(walk(a),walk(s^a)))
                for score,a in scores if score==best]
        return min(x for x,y in values),max(y for x,y in values)
    result=walk((1<<(8**n))-1)
    walk.cache_clear()
    return result

def leaf_check():
    # State is the pair of possible leaf sets for old bit 0 or 1.
    # If a local bit splits every set equally, either answer leaves equal counts.
    for t in A,B:
        masks=[sum(1<<i for i,x in enumerate(t) if x>>b&1) for b in range(5)]
        @cache
        def visit(groups):
            n=groups[0].bit_count()
            assert all(g.bit_count()==n for g in groups)
            if n==1:
                return
            balanced=False
            for m in masks:
                counts=[2*(g&m).bit_count()-n for g in groups]
                assert min(counts)*max(counts)>=0
                if all(c==0 for c in counts):
                    balanced=True
                    for side in (m,255^m):
                        visit(tuple(g&side for g in groups))
            assert balanced
            if len(groups)>1:
                for g in groups:
                    visit((g,))
        for inv in (0,255):
            visit((39^inv,46^inv))
        print('leaf states',t[-1],visit.cache_info().currsize)

if __name__=='__main__':
    leaf_check()
    cases=[
      ('single',1,[],5),
      ('unary',1,[(0,0,39)],3),
      ('pair',2,[(0,1,P)],7),
      ('cycle',2,[(0,1,L),(1,0,L)],6),
      ('bad cycle',2,[(0,1,BAD),(1,0,BAD)],8),
      ('triangle',3,[(0,1,L),(1,2,L),(2,0,L)],9),
      ('square',4,[(0,1,L),(1,2,L),(2,3,L),(3,0,L)],12),
      ('star',4,[(0,1,P),(0,2,L),(0,3,L)],13),
      ('path',4,[(0,1,P),(0,2,L),(1,3,L)],13),
      ('triple plus leaf',4,[(0,1,T[0]),(1,2,T[1]),(1,3,L)],13)]
    for name,n,edges,target in cases:
        values=[verify(t,edges) for t in product((A,B),repeat=n)]
        print(name,len(values),sorted(set(values)),flush=True)
        assert all(w==target for g,w in values)
