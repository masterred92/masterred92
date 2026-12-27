"""GRA-011: fresh-seed audit of prior force-recovery benchmark, unchanged estimator."""
import argparse
import csv
from pathlib import Path
import sys
import numpy as np

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--prior-dir",type=Path,default=Path(__file__).resolve().parent.parent/"force_recovery")
    args=parser.parse_args()
    sys.path.insert(0,str(args.prior_dir.resolve()))
    import force_recovery as b
    rows=[b.run_one(law,noise,seed) for law in b.LAWS for noise in b.NOISE for seed in range(500,510)]
    summary=b.summarize(rows)
    with open("prior_audit_summary.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
    for r in summary: print(r)
if __name__=="__main__":main()
