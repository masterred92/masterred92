"""Exact finite counterexample search. Python standard library only."""
from collections import deque
from itertools import combinations

def experiment(n=6):
    edges = list(combinations(range(n), 2))
    triples = list(combinations(range(n), 3))
    seen = {}
    connected = collisions = 0
    witness = None
    for mask in range(1 << len(edges)):
        a = [set() for _ in range(n)]
        for k, (u, v) in enumerate(edges):
            if mask >> k & 1:
                a[u].add(v)
                a[v].add(u)
        ds = []
        for s in range(n):
            d = {s: 0}
            q = deque([s])
            while q:
                u = q.popleft()
                for v in a[u]:
                    if v not in d:
                        d[v] = d[u] + 1
                        q.append(v)
            if len(d) < n:
                break
            ds.append(max(d.values()))
        if len(ds) != n:
            continue
        connected += 1
        key = (tuple(sorted(map(len, a))),
               sum(v in a[u] and w in a[u] and w in a[v] for u,v,w in triples))
        diameter = max(ds)
        e = tuple((u,v) for u,v in edges if v in a[u])
        if key in seen and seen[key][0] != diameter:
            collisions += 1
            if witness is None:
                witness = (key, seen[key], (diameter,e))
        else:
            seen.setdefault(key, (diameter,e))
    return (1 << len(edges), connected, len(seen), collisions, witness)

if __name__ == '__main__':
    result = experiment()
    assert result[:4] == (32768, 26704, 94, 2880)
    assert result[4][1][0] != result[4][2][0]
    print(result)
