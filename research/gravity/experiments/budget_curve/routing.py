"""Exact six-flag routing under specified synthetic distributions."""
from itertools import product, permutations
from functools import cache
from math import prod
from fractions import Fraction

# cash shortfall, invalid evidence, sensitive, irreversible, risk, objections
COST = (9,12,1,4,7,3)
F = list(product((0,1),repeat=6))
Y = ['block' if any(x[:2]) else 'review' if any(x[2:]) else 'eligible' for x in F]
SCENARIOS = {
 'uniform': [(50,)*6],
 'aligned': [(90,5,95,60,70,30),(5,90,5,10,10,5)],
 'reversed': [(90,5,5,10,10,5),(5,90,95,60,70,30)],
 'rare': [(3,8,30,10,15,5),(12,20,70,40,50,20)]
}

def weights(rows):
    return [sum(prod(p if bit else 100-p for p,bit in zip(row,x)) for row in rows) for x in F]

def optimise(w,mode='free',order=None):
    # Exact weighted sum. Positive support forces correct status on every row.
    @cache
    def dp(ids,avail):
        if len({Y[i] for i in ids})==1:
            return 0,Y[ids[0]]
        candidates=avail
        if mode=='block' and min(avail)<2:
            candidates=[j for j in avail if j<2]
        if order is not None:
            candidates=[min(avail,key=order.index)]
        options=[]
        for j in candidates:
            rem=tuple(k for k in avail if k!=j)
            kids=[dp(tuple(i for i in ids if F[i][j]==v),rem) for v in (0,1)]
            options.append((COST[j]*sum(w[i] for i in ids)+sum(c for c,_ in kids),
                            (j,kids[0][1],kids[1][1])))
        return min(options)
    return dp(tuple(range(64)),tuple(range(6)))

def evaluate(tree,w):
    total=0
    for x,y,p in zip(F,Y,w):
        node=tree
        while isinstance(node,tuple):
            j=node[0]
            total+=p*COST[j]
            node=node[1+x[j]]
        assert node==y
    return Fraction(total,sum(w))

if __name__=='__main__':
    scenarios={k:weights(v) for k,v in SCENARIOS.items()}
    trained=optimise(scenarios['aligned'])[1]
    print('scenario | free root | free | block-first | static | aligned policy | full')
    for name,w in scenarios.items():
        best,t=optimise(w)
        restricted,u=optimise(w,'block')
        fixed,v=min(optimise(w,order=o) for o in permutations(range(6)))
        assert best<=restricted and best<=fixed
        for cost,tree in [(best,t),(restricted,u),(fixed,v)]:
            assert evaluate(tree,w)==Fraction(cost,sum(w))
        print(name,t[0],*(f'{float(evaluate(tree,w)):.6f}' for tree in (t,u,v,trained)),sum(COST))
    a,b=scenarios['aligned'],scenarios['reversed']
    mixed=[x+y for x,y in zip(a,b)]
    _,robust=optimise(mixed)
    print('mixture policy',robust,'aligned',evaluate(robust,a),'reversed',evaluate(robust,b))
    assert evaluate(robust,a)==evaluate(robust,b)==evaluate(robust,mixed)
