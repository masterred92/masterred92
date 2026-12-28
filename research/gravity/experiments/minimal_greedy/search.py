import sys,random,itertools as I
from pathlib import Path
base=Path(__file__).resolve().parent.parent
for folder in ('question_selection','gravity-question'):
 if (base/folder/'studies.py').exists():
  sys.path.insert(0,str(base/folder));break
from studies import distances,root_table
for n in (6,7,8):
 rng=random.Random(29300+n)
 for m in range(2,n//2+1):
  full=(1<<n)-1
  pool=sorted({min(q,full^q) for q in range(1,full) if min(q.bit_count(),(full^q).bit_count())<=m})
  found=None
  for j in range(12000):
   k=rng.randint(3,min(14,len(pool)))
   qs=tuple(sorted(rng.sample(pool,k)))
   if max(min(q.bit_count(),(full^q).bit_count()) for q in qs)!=m:continue
   d=distances(n,qs)
   if d and d[1]>d[0]:
    found=qs,d;break
  print(n,m,j+1,found,flush=True)
  if found:
   print(root_table(n,found[0]),flush=True)
