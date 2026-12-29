"""Synthetic routing abstraction. No operational authority or real proposals."""
from itertools import product

def reference(flags):
    if any(flags[:2]):
        return 'blocked'
    return 'review' if any(flags[2:]) else 'eligible'

def route(flags, order, premature=False):
    checked = set()
    review = False
    for i in order:
        if review and i>=2:
            continue
        checked.add(i)
        if flags[i]:
            if i < 2:
                return 'blocked',len(checked)
            review = True
        if review and (premature or {0,1} <= checked):
            return 'review',len(checked)
    return 'eligible',len(checked)

if __name__ == '__main__':
    cases = list(product((False,True),repeat=6))
    for name,order,unsafe in [('blocks first',range(6),False),
                              ('reviews first',[2,3,4,5,0,1],False),
                              ('early review',[2,3,4,5,0,1],True)]:
        out = [route(f,order,unsafe) for f in cases]
        print(name,'errors',sum(s!=reference(f) for (s,_),f in zip(out,cases)),
              'checks',sum(n for _,n in out),'max',max(n for _,n in out))
