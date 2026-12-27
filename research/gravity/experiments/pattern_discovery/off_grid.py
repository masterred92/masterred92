"""GRA-012: off-grid exponent stress test with fresh seeds, unchanged fitter."""
import csv
import numpy as np
import integral_recovery as b

def main():
    rows=[r for p in (1.137,2.183,2.517) for noise in (0.,.01) for seed in range(400,405) for r in b.run(p,noise,seed)]
    with open("off_grid_runs.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    summary=[]
    for p in (1.137,2.183,2.517):
        for noise in (0.,.01):
            for method in ("point","integral"):
                sub=[r for r in rows if r["true_p"]==p and r["noise"]==noise and r["method"]==method]
                summary.append(dict(true_p=p,noise=noise,method=method,runs=len(sub),
                    median_p=float(np.median([r["p"] for r in sub])),
                    median_abs_exponent_error=float(np.median([abs(r["p"]-p) for r in sub])),
                    median_test_nrmse=float(np.median([r["test_nrmse"] for r in sub]))))
    with open("off_grid_summary.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
    for r in summary:print(r)
if __name__=="__main__":main()
