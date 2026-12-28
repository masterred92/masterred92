"""Exact bounded DFA discovery; standard library only. Run from any directory."""
import csv, itertools, random, collections, functools, pathlib
OUT=pathlib.Path(__file__).parent
def words(k):
    return [''.join(w) for i in range(k+1) for w in itertools.product('01',repeat=i)]
def answer(dfa,w):
    t,f=dfa;s=0
    for a in w:s=t[2*s+int(a)]
    return (f>>s)&1
def signature(dfa,ws):
    return sum(answer(dfa,w)<<i for i,w in enumerate(ws))
def enumerate_dfas(n):
    for t in itertools.product(range(n),repeat=2*n):
        for f in range(1<<n):yield t,f
def catalog(n,ws):
    out={}
    for k in range(1,n+1):
        for d in enumerate_dfas(k):out.setdefault(signature(d,ws),d)
    return out
def shortest(a,b):
    """Independent product BFS equivalence and shortest separating input."""
    t,f=a;u,g=b;q=collections.deque([(0,0,'')]);seen={(0,0)}
    while q:
        x,y,w=q.popleft()
        if ((f>>x)^(g>>y))&1:return w
        for i in range(2):
            p=(t[2*x+i],u[2*y+i])
            if p not in seen:seen.add(p);q.append((*p,w+str(i)))
    return None
def write(name,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def mask_columns(sigs,ws):
    return [sum(((x>>i)&1)<<j for j,x in enumerate(sigs)) for i in range(len(ws))]
def greedy(s,cols,ws,weighted=False):
    n=s.bit_count()
    def score(i):
        a=(s&cols[i]).bit_count()
        # expected number of excluded hypotheses per query, uniform current posterior
        return (2*a*(n-a)/(1+len(ws[i]) if weighted else 1),-len(ws[i]),-i)
    return max(range(len(ws)),key=score)
def run_policy(sigs,ws,targets,policy,seed=0):
    cols=mask_columns(sigs,ws); full=(1<<len(sigs))-1;rows=[]
    rng=random.Random(seed)
    for target in targets:
        order=list(range(len(ws)))
        if policy=='random':rng.shuffle(order)
        s=full;queries=cost=0
        for step in range(len(ws)):
            if s.bit_count()==1:break
            i=greedy(s,cols,ws,policy=='weighted') if policy in ('greedy','weighted') else order[step]
            assert ((s>>target)&1)
            s=s&cols[i] if (sigs[target]>>i)&1 else s&~cols[i]
            queries+=1;cost+=1+len(ws[i])
        assert s==1<<target
        rows.append(dict(target=target,policy=policy,seed=seed,queries=queries,cost=cost))
    return rows
def exact_small(sigs,ws):
    cols=mask_columns(sigs,ws)
    @functools.cache
    def opt(s,weighted):
        if s.bit_count()<=1:return 0
        return min((1+len(ws[i]) if weighted else 1)+max(opt(a,weighted),opt(s^a,weighted)) for i,c in enumerate(cols) if (a:=s&c) and a!=s)
    return [opt((1<<len(sigs))-1,k) for k in [False,True]]
def main():
    ws=words(4);cat=catalog(3,ws);sigs=sorted(cat);small=catalog(2,ws)
    count=[];witness=[];previous=0
    for k in range(5):
        mask=(1<<len(words(k)))-1
        groups=collections.Counter(s&mask for s in sigs)
        collisions=sum(v*(v-1)//2 for v in groups.values())
        count.append(dict(max_length=k,distinct_signatures=len(groups),ambiguous_pairs=collisions,unique_languages=sum(v==1 for v in groups.values())))
        if collisions:
            seen={}
            for s in sigs:
                p=s&mask
                if p in seen:
                    a,b=cat[seen[p]],cat[s];z=shortest(a,b)
                    assert z is not None and len(z)>k
                    witness.append(dict(max_length=k,dfa_a=repr(a),dfa_b=repr(b),shortest_word=z))
                    break
                seen[p]=s
    write('prefix.csv',count);write('witnesses.csv',witness)
    # All languages, fixed shared enumeration; random 5 independent permutations per target.
    rows=[]
    for policy in ['shortlex','greedy','weighted','random']:
        for seed in range(5 if policy=='random' else 1):
            rows+=run_policy(sigs,ws,range(len(sigs)),policy,seed)
    write('runs.csv',rows)
    summary=[]
    for policy in ['shortlex','greedy','weighted','random']:
        r=[x for x in rows if x['policy']==policy]
        summary.append(dict(policy=policy,runs=len(r),mean_queries=sum(x['queries'] for x in r)/len(r),max_queries=max(x['queries'] for x in r),mean_cost=sum(x['cost'] for x in r)/len(r),max_cost=max(x['cost'] for x in r)))
    write('summary.csv',summary)
    # Pairwise independently distinguish every representative, including max witness.
    # Also check every raw <=3-state automaton versus its signature representative.
    for n in range(1,4):
        for d in enumerate_dfas(n):assert shortest(d,cat[signature(d,ws)]) is None
    print('catalog',len(small),len(cat),'raw',sum(n**(2*n)*2**n for n in range(1,4)))
    w2=words(2);s2=sorted(catalog(2,w2))
    print('exact <=2 optimal query/cost',exact_small(s2,w2))
    print(count);print(summary)
if __name__=='__main__':main()
