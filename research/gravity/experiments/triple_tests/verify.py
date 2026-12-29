"""Exhaust every reachable greedy tie using explicit sets of triples."""
from functools import cache
from itertools import product

A = (0,1,2,4,8,17,18,20)
B = (0,1,2,4,8,17,18,28)
universe = frozenset(product(range(8),repeat=3))
common = (0xc89dc0648a3bfbdc, 0x2ce74ce7aa072b27)
other = (0x851b996fa4d217c1, 0x9c2c1cd0d99fc8ad)
special = (0xc3c79197b928b25e, 0x25f95dc486cc5d6d)
pair = 0x6f23236fdc6f2323

def bounds(types, masks):
    tests = [frozenset(p for p in universe if rows[p[j]] & (1<<k))
             for j, rows in enumerate(types) for k in range(5)]
    tests.extend(frozenset(p for p in universe if q >> (8*p[j]+p[j+1]) & 1)
                 for j,q in enumerate(masks))

    @cache
    def walk(pool):
        if len(pool)==1:
            return 0,0
        size = min(max(len(pool & t),len(pool - t)) for t in tests)
        assert size < len(pool)
        candidates = []
        for t in tests:
            a,b = pool & t,pool - t
            if max(len(a),len(b)) == size:
                left,right = walk(a),walk(b)
                candidates.append(tuple(1+max(x,y) for x,y in zip(left,right)))
        return min(c[0] for c in candidates),max(c[1] for c in candidates)

    result = walk(universe)
    walk.cache_clear()
    return result

if __name__ == '__main__':
    print('Type | common | other | BBB-trained | repeated pair   (G,W)')
    for types in product((A,B),repeat=3):
        values = [bounds(types,m) for m in (common,other,special,(pair,pair))]
        print(''.join('A' if t==A else 'B' for t in types),*values)
        assert values[:2] == [(10,10)]*2
