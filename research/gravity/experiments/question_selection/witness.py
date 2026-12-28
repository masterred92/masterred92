"""A compact strict-greedy counterexample, with a solver-independent certificate."""
from studies import write
MASKS=(2,8,61,65,160,249)
N=9
# Node (mask, yes child, no child). Leaf is object index.
TREE=(65,(61,0,6),(249,(160,(61,5,7),(8,3,4)),(2,1,(61,2,8))))
def traverse(h,t):
    depth=0
    while isinstance(t,tuple):
        q,a,b=t;assert q in MASKS
        t=a if (q>>h)&1 else b;depth+=1
    return t,depth
def check():
    rows=[]
    for h in range(N):
        leaf,d=traverse(h,TREE)
        assert leaf==h and d<=4
        rows.append(dict(object=h,**{f'q_{q}':(q>>h)&1 for q in MASKS},leaf=leaf,depth=d))
    # Unique most balanced root is 61; its five yes objects can only split 1/4.
    assert max(MASKS,key=lambda q:min(q.bit_count(),N-q.bit_count()))==61
    assert sum(min(q.bit_count(),N-q.bit_count())==4 for q in MASKS)==1
    yes=61
    assert yes.bit_count()==5
    assert all((yes&q).bit_count() in (0,1,4,5) for q in MASKS)
    # Restriction to subsets keeps tests singleton or complement-singleton.
    # A worst-case path retaining all but one hypothesis takes four more questions.
    return rows
if __name__=='__main__':write('compact_witness',check())
