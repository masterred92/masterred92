"""GRA-037–040. Reproducible finite-class question design, standard library."""
from collections import Counter
from functools import cache
from itertools import combinations, product
import csv, math, random
from pathlib import Path

ROOT=Path(__file__).parent
def words(k):
    return [''.join(x) for i in range(k+1) for x in product('01',repeat=i)]
def accept(d,w):
    t,f=d;s=0
    for a in w:s=t[2*s+int(a)]
    return (f>>s)&1
def sig(d,ws):
    return sum(accept(d,w)<<i for i,w in enumerate(ws))
def catalog(n,ws):
    out={}
    for k in range(1,n+1):
        for t in product(range(k),repeat=2*k):
            for f in range(1<<k):
                d=t,f
                out.setdefault(sig(d,ws),d)
    return out
def equivalent(a,b):
    t,f=a;u,g=b;stack=[(0,0)];seen=set()
    while stack:
        i,j=stack.pop()
        if (i,j) in seen:continue
        seen.add((i,j))
        if ((f>>i)^(g>>j))&1:return False
        stack.extend((t[2*i+k],u[2*j+k]) for k in (0,1))
    return True
def write(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

class Model:
    def __init__(self,n,m,h):
        self.ws=words(h);self.cost=[1+len(w) for w in self.ws]
        self.candidates=catalog(n,self.ws);self.audit=catalog(m,self.ws)
        # At h=3 multiple outsider languages can share one signature.
        self.ins=sorted(self.candidates);self.outs=sorted(set(self.audit)-set(self.ins))
        self.sigs=self.ins+self.outs;self.n=len(self.ins);self.m=len(self.outs)
        self.im=(1<<self.n)-1;self.om=((1<<len(self.sigs))-1)^self.im;self.full=self.im|self.om
        self.cols=[sum(((s>>i)&1)<<j for j,s in enumerate(self.sigs)) for i in range(len(self.ws))]
    def counts(self,s):
        return (s&self.im).bit_count(),(s&self.om).bit_count()
    def decision(self,s):
        a,b=self.counts(s)
        if a==0:return -1 # reject, including empty version space
        if a==1 and b==0:return (s&self.im).bit_length()-1
        return -2 # abstain
    def mass(self,s,prior):
        a,b=self.counts(s)
        return a*prior/self.n+b*(1-prior)/self.m
    def edge(self,s,prior):
        a,b=self.counts(s);p=prior/self.n;q=(1-prior)/self.m
        return a*(a-1)*p*p/2+a*b*p*q
    def label_entropy(self,s,prior):
        a,b=self.counts(s);p=prior/self.n;q=(1-prior)/self.m
        z=a*p+b*q
        if not z:return 0
        x=p/z;y=b*q/z
        return -(a*x*math.log2(x) if a else 0)-(y*math.log2(y) if y else 0)
    @cache
    def pick(self,s,available,policy,prior):
        a,b=self.counts(s)
        def score(i):
            l=s&self.cols[i];r=s^l;c=self.cost[i]
            if policy in ('sequential','naive'):
                return -i
            if policy=='two_stage' or policy=='early':
                if a>1:
                    x=(l&self.im).bit_count()
                    return x*(a-x)/c
                # Only one candidate: greedy elimination of audit rivals.
                k=(s&self.im).bit_length()-1
                alt=r if self.sigs[k]>>i&1 else l
                return (alt&self.om).bit_count()/c
            if policy=='joint_edge':
                z=self.mass(s,prior)
                return (self.edge(s,prior)-(self.mass(l,prior)*self.edge(l,prior)+self.mass(r,prior)*self.edge(r,prior))/z)/c
            if policy=='joint_info':
                z=self.mass(s,prior)
                return (self.label_entropy(s,prior)-(self.mass(l,prior)*self.label_entropy(l,prior)+self.mass(r,prior)*self.label_entropy(r,prior))/z)/c
            if policy=='full_info':
                p=self.mass(l,prior)/self.mass(s,prior)
                return (-(p*math.log2(p)+(1-p)*math.log2(1-p)) if 0<p<1 else 0)/c
            raise ValueError(policy)
        # Filter queries that do not split the *audit* version space. Outside-class
        # detection here is against that stated class, not an unrestricted guarantee.
        if policy=='early':
            available=[i for i in available if 0<(s&self.im&self.cols[i]).bit_count()<a]
        else:
            available=[i for i in available if (s&self.cols[i]) not in (0,s)]
        if not available:return None
        return max(available,key=lambda i:(round(score(i),14),-self.cost[i],-i))
    def run(self,target,budget,policy,prior):
        s=self.full;used=0;spent=0;num=0
        while True:
            a,b=self.counts(s)
            if policy=='early' and a==1:return (s&self.im).bit_length()-1,spent,num
            d=self.decision(s)
            if d!=-2:return d,spent,num
            choices=tuple(i for i,c in enumerate(self.cost) if c<=budget-spent and not used>>i&1)
            i=self.pick(s,choices,policy,prior)
            if i is None:return -2,spent,num
            used|=1<<i;spent+=self.cost[i];num+=1
            s=s&self.cols[i] if target>>i&1 else s&~self.cols[i]

def certificate_study():
    """Exact weighted hitting set on all <=3 rival languages, 15 words."""
    M=Model(2,3,3);rows=[]
    subsets=sorted(range(1<<len(M.ws)),key=lambda s:(sum(c for i,c in enumerate(M.cost) if s>>i&1),s.bit_count(),s))
    for j,h in enumerate(M.ins):
        diffs=[h^x for x in M.sigs if x!=h]
        # Superset disagreement sets redundant; preserve minimal ones.
        ds=[]
        for d in sorted(set(diffs),key=int.bit_count):
            if not any(d&e==e for e in ds):ds.append(d)
        mask=next(s for s in subsets if all(s&d for d in ds))
        countmask=min((s for s in subsets if all(s&d for d in ds)),key=lambda s:s.bit_count())
        # Deterministic greedy weighted set cover, over all rivals (not reduced).
        rem=diffs[:];g=0
        while rem:
            i=max(range(len(M.ws)),key=lambda i:(sum(d>>i&1 for d in rem)/M.cost[i],-M.cost[i],-i))
            g|=1<<i;rem=[d for d in rem if not d>>i&1]
        cost=lambda s:sum(c for i,c in enumerate(M.cost) if s>>i&1)
        rows.append(dict(signature=h,optimal_cost=cost(mask),optimal_count=countmask.bit_count(),weighted_count=mask.bit_count(),greedy_cost=cost(g),greedy_count=g.bit_count(),optimal_words=' '.join(M.ws[i] or 'eps' for i in range(len(M.ws)) if mask>>i&1),greedy_words=' '.join(M.ws[i] or 'eps' for i in range(len(M.ws)) if g>>i&1),minimal_disagreement_sets=len(ds)))
    write('certificates.csv',rows)
    print('certificates',len(rows),'greedy misses',sum(x['greedy_cost']>x['optimal_cost'] for x in rows),'cost means',sum(x['optimal_cost'] for x in rows)/len(rows),sum(x['greedy_cost'] for x in rows)/len(rows))

def exact_study():
    """Optimal expected 0-1 loss with bounded budget on <=1 vs <=2 states."""
    M=Model(1,2,2);rows=[]
    for prior in [.1,.5,.9]:
        @cache
        def dp(s,b):
            a,z=M.counts(s);p=prior/M.n;q=(1-prior)/M.m
            # unnormalized Bayes risk if forced to choose a label immediately
            risk=M.mass(s,prior)-max(p if a else 0,z*q)
            for i,c in enumerate(M.cost):
                l=s&M.cols[i]
                if c<=b and l not in (0,s):risk=min(risk,dp(l,b-c)+dp(s^l,b-c))
            return risk
        @cache
        def cert(s,b):
            # max probability mass certified under same zero-error condition;
            # empty/rejected all-OOD branch is treated as pure.
            if M.decision(s)!=-2:return M.mass(s,prior)
            best=0.
            for i,c in enumerate(M.cost):
                l=s&M.cols[i]
                if c<=b and l not in (0,s):
                    best=max(best,cert(l,b-c)+cert(s^l,b-c))
            return best
        @cache
        def worst(s):
            if M.decision(s)!=-2:return 0
            return min(c+max(worst(l),worst(s^l)) for i,c in enumerate(M.cost) if (l:=s&M.cols[i]) not in (0,s))
        for budget in range(sum(M.cost)+1):
            row=dict(prior=prior,budget=budget,bayes_accuracy=1-dp(M.full,budget),optimal_coverage=cert(M.full,budget),worst_cost=worst(M.full))
            for pol in ['sequential','two_stage','joint_edge','joint_info','full_info']:
                cv=0.
                for j,h in enumerate(M.sigs):
                    d,_,_=M.run(h,budget,pol,prior)
                    if d!=-2:
                        assert d==(j if j<M.n else -1)
                        cv+=prior/M.n if j<M.n else (1-prior)/M.m
                assert cv<=row['optimal_coverage']+1e-10
                row[pol]=cv
            rows.append(row)
    write('exact_frontier.csv',rows)
    print('exact worst cost',rows[0]['worst_cost'])

def large_study():
    M=Model(2,3,4)
    # Two pools drawn consecutively from one seeded generator (raw labeled DFAs,
    # sampled with replacement; filter using exact equivalence to <=2 class).
    pools={'in':[(j,h) for j,h in enumerate(M.ins)],
           'audit_out':[(-1,h) for h in M.outs]}
    rng=random.Random(372026)
    for n in [4,5]:
        pool=[]
        for _ in range(600):
            d=(tuple(rng.randrange(n) for _ in range(2*n)),rng.randrange(1<<n))
            h=sig(d,M.ws);c=M.candidates.get(h)
            if c is None or not equivalent(d,c):pool.append((-1,h))
        pools['heldout_'+str(n)]=pool
    rows=[]
    for prior in [.1,.5,.9]:
      for budget in [12,20,32,48,64]:
        for pol in ['early','sequential','two_stage','joint_edge','joint_info','full_info']:
          for group,pool in pools.items():
            cnt=Counter();cost=0;nq=0
            for truth,h in pool:
                d,spent,num=M.run(h,budget,pol,prior)
                assert spent<=budget
                cnt['abstain' if d==-2 else 'correct_accept' if d==truth and truth>=0 else 'correct_reject' if d==truth else 'false_reject' if d==-1 else 'false_accept']+=1
                cost+=spent;nq+=num
            rows.append(dict(prior=prior,budget=budget,policy=pol,group=group,n=len(pool),**{k:cnt[k] for k in ['correct_accept','correct_reject','false_accept','false_reject','abstain']},mean_cost=cost/len(pool),mean_queries=nq/len(pool)))
    write('large_summary.csv',rows)
    print('pools',[(k,len(v)) for k,v in pools.items()],'evaluations',sum(r['n'] for r in rows))
if __name__=='__main__':
    certificate_study();exact_study();large_study()
