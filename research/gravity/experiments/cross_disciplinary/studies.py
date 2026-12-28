"""GRA-016--021: bounded cross-disciplinary calibration. Standard library only."""
import csv, itertools as I, math, random, statistics as S
from collections import Counter, defaultdict
from pathlib import Path

def write(name, rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

# GRA-016: bounded integer affine recurrence search, exact.
RULES=sorted([(k,c,a) for k in range(1,4) for c in range(-2,3)
              for a in I.product(range(-2,3),repeat=k) if a[-1]!=0],
             key=lambda r:(r[0],abs(r[1])+sum(map(abs,r[2])),r))
def step(r,x):
    k,c,a=r;return c+sum(ai*x[-i-1] for i,ai in enumerate(a))
def fits(r,x):
    return all(step(r,x[:i])==x[i] for i in range(r[0],len(x)))
def forecast(r,x,n):
    x=list(x);start=len(x)
    for _ in range(n):x.append(step(r,x))
    return tuple(x[start:])
def sequences():
    rows=[]
    for seed in range(64):
        rng=random.Random(seed+1600)
        r=rng.choice(RULES)
        x=[rng.randint(-3,3) for _ in range(r[0])]
        x+=list(forecast(r,x,32-len(x)))
        datasets={'in_grammar':x,'quadratic':[i*i for i in range(32)],
          'factorial':[math.factorial(i) for i in range(32)],
          'random':[rng.randint(-4,4) for _ in range(32)],
          'regime_switch':x[:18]+[x[i]+(i-17)**2 for i in range(18,32)]}
        for name,x in datasets.items():
            if name in ('quadratic','factorial') and seed:continue
            for n in (6,10,14):
                train=x[:n];val=x[n:n+4];test=tuple(x[n+4:n+12])
                candidates=[r for r in RULES if fits(r,train)]
                passed=[r for r in candidates if forecast(r,train,4)==tuple(val)]
                preds={forecast(r,train+val,8) for r in passed}
                rows.append(dict(family=name,seed=seed,prefix=n,train_matches=len(candidates),
                    val_matches=len(passed),distinct_predictions=len(preds),
                    accepted=bool(passed),correct=bool(passed) and forecast(passed[0],train+val,8)==test,
                    unanimous=len(preds)==1,unanimous_correct=len(preds)==1 and test in preds))
    return rows

# GRA-017: exact orbit enumeration under permutations, degree/triangle, colour refinement and walk traces.
def graph_reps(n):
    edges=list(I.combinations(range(n),2));idx={e:i for i,e in enumerate(edges)}
    maps=[tuple(1<<idx[tuple(sorted((p[a],p[b])))] for a,b in edges) for p in I.permutations(range(n))]
    remaining=set(range(1<<len(edges)))
    for m in range(1<<len(edges)):
        if m not in remaining:continue
        bits=[i for i in range(len(edges)) if m>>i&1]
        orbit={sum(mp[i] for i in bits) for mp in maps}
        remaining.difference_update(orbit)
        yield m,tuple(edges[i] for i in bits),len(orbit)
def graph_features(n,edges):
    adj=[set() for _ in range(n)]
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    deg=tuple(sorted(map(len,adj)))
    tri=sum(len(adj[a]&adj[b]) for a,b in edges)//3
    # Structural colour tuples operate in a common namespace between graphs.
    col=[(0,)]*n
    for _ in range(n):
        col=[(col[i],tuple(sorted(col[j] for j in adj[i]))) for i in range(n)]
    wl=tuple(sorted(col))
    A=[[int(j in adj[i]) for j in range(n)] for i in range(n)]
    P=[row[:] for row in A];traces=[]
    for _ in range(2,n+1):
        P=[[sum(P[i][k]*A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        traces.append(sum(P[i][i] for i in range(n)))
    seen={0};front=[0]
    while front:
        for j in adj[front.pop()]-seen:seen.add(j);front.append(j)
    return len(seen)==n,deg,tri,wl,tuple(traces)
def graphs():
    rows=[];witness=[]
    for n in (4,5,6,7):
        feats=[]
        for m,e,orbit in graph_reps(n):
            con,d,t,w,s=graph_features(n,e)
            if con:feats.append((m,e,orbit,(d,t),w,s))
        for name,key in [('degree_triangle',lambda z:z[3]),('colour_refinement',lambda z:z[4]),('walk_traces',lambda z:z[5]),('combined',lambda z:(z[4],z[5]))]:
            buckets=defaultdict(list)
            for z in feats:buckets[key(z)].append(z)
            collisions=[v for v in buckets.values() if len(v)>1]
            rows.append(dict(n=n,invariant=name,connected_unlabeled=len(feats),
                connected_labeled=sum(z[2] for z in feats),classes=len(buckets),
                ambiguous_graphs=sum(map(len,collisions)),collision_pairs=sum(len(v)*(len(v)-1)//2 for v in collisions)))
            if collisions:
                a,b=collisions[0][:2]
                witness.append(dict(n=n,invariant=name,edges_a=str(a[1]),edges_b=str(b[1]),mask_a=a[0],mask_b=b[0]))
    return rows,witness

def regular_counterexample():
    # Rook graph and Shrikhande graph on Z_4 x Z_4.
    v=list(I.product(range(4),repeat=2))
    def make(kind):
        es=[]
        for a,b in I.combinations(range(16),2):
            x,y=v[a];u,w=v[b];d=((u-x)%4,(w-y)%4)
            if (x==u or y==w) if kind=="rook" else (d in ((1,0),(3,0),(0,1),(0,3),(1,1),(3,3))):
                es.append((a,b))
        adj=[set() for _ in v]
        for a,b in es:adj[a].add(b);adj[b].add(a)
        common={len(adj[a]&adj[b]) for a,b in I.combinations(range(16),2)}
        k4=sum(all(b in adj[a] for a,b in I.combinations(c,2)) for c in I.combinations(range(16),4))
        A=[[int(j in adj[i]) for j in range(16)] for i in range(16)]
        P=[row[:] for row in A];tr=[]
        for k in range(2,17):
            P=[[sum(P[i][l]*A[l][j] for l in range(16)) for j in range(16)] for i in range(16)]
            tr.append(sum(P[i][i] for i in range(16)))
        return dict(graph=kind,degree_set=str(sorted(set(map(len,adj)))),common_neighbours=str(sorted(common)),k4=k4,walk_traces=str(tr),edges=str(es))
    return [make(k) for k in ("rook","shrikhande")]

# GRA-018: active Bayesian measurement choice, binary symmetric channels.
QUERIES=tuple(tuple((h>>bit)&1 for h in range(8)) for bit in range(3))+tuple(tuple(int(h==a) for h in range(8)) for a in range(8))
def entropy(p):
    return -sum(x*math.log2(x) for x in p if x>0)
def binary_entropy(p):return entropy([p,1-p])
def gain(p,q,e):
    m=sum(w*(e+(1-2*e)*b) for w,b in zip(p,q))
    return binary_entropy(m)-binary_entropy(e)
def update(p,q,y,e):
    p=[w*((1-e) if b==y else e) for w,b in zip(p,q)]
    z=sum(p);return [w/z for w in p]
def active():
    rows=[]
    for seed in range(400):
        rng=random.Random(1800+seed);truth=rng.randrange(8)
        draws=[[rng.random() for q in QUERIES] for _ in range(12)]
        randomqs=[rng.randrange(len(QUERIES)) for _ in draws]
        for mode in ('matched','mismatch'):
            actual=[.1]*len(QUERIES) if mode=='matched' else [.35]*3+[.1]*8
            for policy in ('random_assumed','random_known','adaptive_assumed','adaptive_known'):
                p=[1/8]*8; assumed=actual if policy.endswith('known') else [.1]*len(QUERIES)
                for j,u in enumerate(draws):
                    i=randomqs[j] if policy.startswith('random') else max(range(len(QUERIES)),key=lambda i:gain(p,QUERIES[i],assumed[i]))
                    y=QUERIES[i][truth] ^ int(u[i]<actual[i]);p=update(p,QUERIES[i],y,assumed[i])
                    if j+1 in (3,6,12):
                        rows.append(dict(seed=seed,mode=mode,policy=policy,steps=j+1,truth=truth,
                          correct=max(range(8),key=p.__getitem__)==truth,confidence=max(p),
                          logloss=-math.log2(p[truth]),entropy=entropy(p)))
    return rows

# GRA-019: finite-time sensitivity, fixed logistic parameters.
def chaos():
    rows=[]
    for r in (2.8,3.2,4.0):
        for epsilon in (1e-4,1e-8,1e-12):
            for seed in range(64):
                x=random.Random(1900+seed).uniform(.1,.9);y=x+epsilon
                first=None;logs=[]
                for t in range(1,501):
                    d=abs(r*(1-2*x))
                    if t>100:logs.append(math.log(d) if d else -math.inf)
                    x=r*x*(1-x);y=r*y*(1-y)
                    if first is None and abs(x-y)>.01:first=t
                rows.append(dict(r=r,epsilon=epsilon,seed=seed,horizon=first if first is not None else '',lyapunov=S.mean(logs)))
    return rows

# GRA-020: GF(2) boundary rank, all five-vertex complexes of dimension <=2, vertices fixed.
def rank2(cols):
    basis={}
    for v in cols:
        while v:
            i=v.bit_length()-1
            if i in basis:v^=basis[i]
            else:basis[i]=v;break
    return len(basis)
def betti(n,edges,triangles):
    idx={e:i for i,e in enumerate(edges)}
    a=rank2([(1<<i)|(1<<j) for i,j in edges])
    b=rank2([sum(1<<idx[e] for e in I.combinations(t,2)) for t in triangles])
    return n-a,len(edges)-a-b,len(triangles)-b
def topology():
    n=5;edges=list(I.combinations(range(n),2));all_t=list(I.combinations(range(n),3))
    total=changed=0;hist=Counter();euler=Counter();witness=[]
    for m in range(1<<len(edges)):
        e=tuple(x for i,x in enumerate(edges) if m>>i&1);es=set(e)
        possible=[t for t in all_t if set(I.combinations(t,2))<=es]
        bare=betti(n,e,[])
        for j in range(1<<len(possible)):
            ts=tuple(t for i,t in enumerate(possible) if j>>i&1)
            b=betti(n,e,ts); total+=1
            assert b[0]-b[1]+b[2]==n-len(e)+len(ts)
            assert min(b)>=0
            changed+=b!=bare;hist[b]+=1;euler[n-len(e)+len(ts)]+=1
    return [dict(b0=b[0],b1=b[1],b2=b[2],complexes=k) for b,k in sorted(hist.items())],dict(complexes=total,changed_vs_graph=changed)

# GRA-021: cyclic/dihedral binary orbits via independent enumeration and Burnside fixed-point counts.
def rotate(s,k):return s[k:]+s[:k]
def symmetry():
    rows=[]
    for n in range(3,13):
        words=[''.join(s) for s in I.product('01',repeat=n)]
        cyc=set();dih=set();fixc=fixd=0
        for s in words:
            a=[rotate(s,k) for k in range(n)];b=[rotate(s[::-1],k) for k in range(n)]
            cyc.add(min(a));dih.add(min(a+b));fixc+=a.count(s);fixd+=b.count(s)
        assert len(cyc)*n==fixc and len(dih)*2*n==fixc+fixd
        rows.append(dict(n=n,strings=len(words),necklaces=len(cyc),bracelets=len(dih),fixed_rotation_sum=fixc,fixed_reflection_sum=fixd))
    return rows

def main():
    for name,fn in [('sequences',sequences),('active',active),('chaos',chaos),('symmetry',symmetry)]:
        rows=fn();write(name,rows);print(name,len(rows),flush=True)
    rows,w=graphs();write('graphs',rows);write('graph_witnesses',w);print('graphs',rows,flush=True)
    write('regular_counterexample',regular_counterexample());rows,summary=topology();write('topology',rows);write('topology_summary',[summary]);print('topology',summary,flush=True)
if __name__=='__main__':main()
