from functools import lru_cache
from itertools import product
A=(0,1,2,4,8,17,18,20)
B=(*A[:-1],28)
FULL=(1<<64)-1

def library(x,y):
    return [sum(1<<i for i,p in enumerate(product(x,y)) if p[j]>>k&1)
            for j in range(2) for k in range(5)]

def solver(tests):
    @lru_cache(None)
    def solve(s):
        n=s.bit_count()
        if n<2: return (0,0,0)
        cuts=[(min(a.bit_count(),n-a.bit_count()),a) for t in tests if (a:=s&t) and a!=s]
        m=max(cuts)[0]
        options=[]
        for b,a in cuts:
            left,right=solve(a),solve(s^a)
            options.append((b,tuple(1+max(u,v) for u,v in zip(left,right))))
        return (min(d[0] for b,d in options),min(d[1] for b,d in options if b==m),
                max(d[2] for b,d in options if b==m))
    return solve

def cross(a,b):
    return (a*0x0101010101010101) ^ sum(255<<(8*i) for i in range(8) if b>>i&1)


Q=0x6f23236fdc6f2323

def within(s,t,tests):
    """Is every greedy tree at most t deep? Short circuit on a bad path."""
    n=s.bit_count()
    if n<=1: return True
    if n>2**t: return False
    cuts=[(min(k,n-k),a) for v in tests if (k:=(a:=v&s).bit_count()) and k<n]
    m=max(cuts)[0]
    return all(within(c,t-1,tests) for b,a in cuts if b==m for c in (a,s^a))

def audit(x,y):
    # Independent set implementation, literal rows, no bit-mask recursion.
    pairs=list(product(x,y))
    questions=[{p for p in pairs if p[j] & (1<<k)}
               for j in range(2) for k in range(5)]
    questions.append({p for i,p in enumerate(pairs) if Q>>i&1})
    def walk(pool):
        if len(pool)==1: return 0
        splits=[(pool&q,pool-q) for q in questions]
        largest=min(max(map(len,z)) for z in splits)
        return 1+max(walk(c) for z in splits if max(map(len,z))==largest for c in z)
    return walk(set(pairs))

def discover():
    import random
    rng=random.Random(33)
    tests=library(A,A)
    for j in range(100000):
        q=sum(1<<i for i in rng.sample(range(64),rng.randrange(25,33)))
        if within(FULL,7,tests+[q]):
            return j+1,hex(q)

if __name__=='__main__':
    import sys
    print("Initial AA discovery before compression",discover())
    for (u,x),(v,y) in product([('A',A),('B',B)],repeat=2):
        tests=library(x,y)
        values=[solver(tests+extra)(FULL) for extra in
                ([],[Q],[cross(85,85)],[cross(3,3)])]
        print(u+v,values,'set audit',audit(x,y))
        assert values[:2]==[(8,10,10),(7,7,7)] and audit(x,y)==7
        assert solver([t&255 for t in tests[5:]]+[3])(255)==(4,4,4)
        if '--xor' in sys.argv and u+v!='BA':
            hits=sum(within(FULL,7,tests+[cross(a,b)])
                     for a,b in product(range(1,128),repeat=2))
            print(u+v,'XOR successes',hits,'of',127**2)
