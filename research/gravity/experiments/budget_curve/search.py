from itertools import product
from functools import lru_cache
A=(0,1,2,4,8,17,18,20)
B=(*A[:-1],28)
triples=[(0xc89dc0648a3bfbdc,0x2ce74ce7aa072b27),(0x851b996fa4d217c1,0x9c2c1cd0d99fc8ad)]
full=(1<<4096)-1
def mask(f):
    return sum(1<<i for i,p in enumerate(product(range(8),repeat=4)) if f(p))
bits=[[mask(lambda p:t[p[j]]>>k&1) for k in range(5)] for j in range(4) for t in [A,B]]
def check(types,masks,center):
    tests=sum([bits[2*j+b] for j,b in enumerate(types)],[])
    for j,q in enumerate(masks):
        a,b=[(0,1),(1,2),(center,3)][j]
        tests.append(mask(lambda p:q>>(8*p[a]+p[b])&1))
    @lru_cache(None)
    def fits(s,h):
        n=s.bit_count()
        if n<=h+1:return True
        if n>2**h:return False
        cuts=[(min(k,n-k),a) for t in tests if (k:=(a:=s&t).bit_count()) and k<n]
        m=max(cuts)[0]
        return all(fits(x,h-1) for b,a in cuts if b==m for x in (a,s^a))
    return fits(full,13)
if __name__=='__main__':
    import sys
    center=int(sys.argv[1])
    for p,q in triples:
        for a in [39,43,46,51,54,58,71,77,78,85,86,92,99,101,102,113,114,116]:
            for b in range(8):
                for c in [a^255,39,43,46,51,54,58,71,77,78,85,86,92,99,101,102,113,114,116]:
                    if a==c:continue
                    r=a*0x0101010101010101^((a^c)<<(8*b))
                    if all(check(t,(p,q,r),center) for t in product(range(2),repeat=4)):
                        print(center,hex(p),hex(q),hex(r));sys.exit()
