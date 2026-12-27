"""GRA-007: exploratory derivative-window sensitivity; not confirmatory tuning."""
import json
import numpy as np
import force_recovery as b

def experiment():
    out=[]
    for law in ("power_2","noncentral"):
        for noise in (0.,.001,.01):
            for window in (1,5,15,30):
                rows=[]
                for seed in b.SEEDS:
                    rng=np.random.default_rng(seed)
                    train,val,test=[b.dataset(law,rs,noise,rng,window) for rs in b.SPLITS.values()]
                    models,_=b.fit_models(train[0],train[1])
                    p=models["power"]["p"]
                    error=b.nrmse(b.predict(models["power"],test[0]),test[2])
                    tang=b.tangential_fraction(val[0],val[1])
                    rows.append((p,error,tang))
                a=np.asarray(rows)
                out.append({"law":law,"noise":noise,"window":window,"runs":len(rows),
                            "median_p":float(np.median(a[:,0])),
                            "median_test_oracle_nrmse":float(np.median(a[:,1])),
                            "median_tangential":float(np.median(a[:,2])),
                            "central_warnings":int(np.sum(a[:,2]>.15))})
    return out

if __name__=="__main__":
    rows=experiment()
    with open("window_results.json","w") as f: json.dump(rows,f,indent=2,allow_nan=False);f.write("\n")
    for x in rows: print(x)
