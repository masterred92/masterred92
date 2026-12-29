from audit import *
def read(name):
    with (root/name).open() as f:return list(csv.DictReader(f))
r=read('results.csv')
assert len(r)==576 and len(plans)==182
assert all(len(v)==4 and all(i in b for i,b in zip(v,blocks)) for v in plans.values())
for e in (0,.05,.15):
    for t in (1,2):
        # Independent enumeration of all 12 flip bits at each possible true disagreement count
        for d in range(5):
            z=0
            for flips in itertools.product((0,1),repeat=12):
                a=sum((sum(flips[3*i:3*i+3])>=2)^(i<d) for i in range(4))
                k=sum(flips)
                if a>=t:z+=e**k*(1-e)**(12-k)
            assert abs(z-detect(d,e,t))<1e-10
for x in r:
    if x['group']=='single' and x['flip']=='0' and x['threshold']=='1':
        assert abs(float(x['rejection'])-1/30)<1e-9
for e,t in [(0,1),(.15,1),(.15,2),(.05,2),(0,2)]:
    sub=[x for x in r if x['group'].startswith('n') and float(x['flip'])==e and int(x['threshold'])==t]
    by={m:[x for x in sub if x['method']==m] for m in methods}
    print(e,t,'n',sum(int(x['n']) for x in by['first']))
    for m,xs in by.items():
        mean=sum(float(x['rejection'])*int(x['n']) for x in xs)/sum(int(x['n']) for x in xs)
        wins=sum(float(x['rejection'])==max(float(by[k][i]['rejection']) for k in methods) for i,x in enumerate(xs))
        print(m,round(mean*100,3),wins)
    for l,k in [('cover','popular'),('cover','random'),('double','popular')]:
        print(l,'>',k,sum(float(x['rejection'])>float(y['rejection']) for x,y in zip(by[l],by[k])))
