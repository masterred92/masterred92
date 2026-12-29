from itertools import product
from functools import lru_cache
from random import Random
A=(0,1,2,4,8,17,18,20)
B=(*A[:-1],28)
FULL=(1<<512)-1
def mask(f):
    return sum(1<<i for i,p in enumerate(product(range(8),repeat=3)) if f(*p))
bits=[[mask(lambda x,y,z:t[(x,y,z)[j]]>>k&1) for k in range(5)] for j in range(3) for t in [A,B]]
xy=[mask(lambda x,y,z:8*x+y==i) for i in range(64)]
yz=[mask(lambda x,y,z:8*y+z==i) for i in range(64)]
def expand(q,t):
    return sum(m for i,m in enumerate(t) if q>>i&1)
def score(kind):
    tests=sum([bits[2*j+b] for j,b in enumerate(kind)],[])
    @lru_cache(200000)
    def cost(s,h):
        n=s.bit_count()
        if n<=1:return 0
        if h==0:return n
        if n<=h+1:return 0
        cuts=[(min(k,n-k),a) for t in tests if (k:=(a:=s&t).bit_count()) and k<n]
        m=max(cuts)[0]
        return max(cost(a,h-1)+cost(s^a,h-1) for b,a in cuts if b==m)
    def calc(p,q):
        u=expand(p,xy)
        v=expand(q,yz)
        def unique(s,t):
            n=s.bit_count()
            return abs(n-2*(s&t).bit_count())<min(abs(n-2*(s&r).bit_count()) for r in tests)
        if not unique(FULL,u) or not unique(FULL,v):return 999
        total=0
        for a,b in [(u,v),(v,u)]:
            if abs(256-a.bit_count())>abs(256-b.bit_count()):continue
            if not unique(a,b) or not unique(FULL^a,b):return 999
        for s in (u&v,u&(FULL^v),v&(FULL^u),FULL^(u|v)):
            total+=cost(s,8)
        return total
    return calc
if __name__=='__main__':
    import sys
    rng=Random(36)
    f=score(tuple(map(int,sys.argv[1])))
    top=1000
    for restart in range(30):
        p,q=rng.getrandbits(64),rng.getrandbits(64)
        c=f(p,q)
        for i in range(1500):
            a,b=p,q
            for _ in range(rng.choice([1,1,1,2,3])):
                if rng.randrange(2):a^=1<<rng.randrange(64)
                else:b^=1<<rng.randrange(64)
            d=f(a,b)
            if d<=c or rng.random()<0.03:
                p,q,c=a,b,d
            if c<top:
                top=c
                print(restart,i,top,hex(p),hex(q),flush=True)
                if top==0:sys.exit()
