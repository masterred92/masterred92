"""Cross-check all 78 optima using HiGHS and full rival lists."""
from study import *
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint

def read(name):
    with (ROOT/name).open() as f:return list(csv.DictReader(f))

def main():
    records=read('horizon.csv')
    base={int(r['signature']):int(r['optimal_cost']) for r in read('certificates.csv')}
    assert len(base)==26 and len(records)==78
    for k in (3,4,5):
        M=Model(2,3,k)
        rows={int(r['signature_short']):r for r in records if int(r['horizon'])==k}
        assert set(rows)==set(base)
        for h in M.ins:
            r=rows[h&32767]
            chosen=[M.ws.index('' if w=='eps' else w) for w in r['words'].split()]
            expected=int(r['cost'])
            assert sum(M.cost[i] for i in chosen)==expected
            if k==3:assert expected==base[h]
            A=np.array([[(x^h)>>i&1 for i in range(len(M.ws))] for x in M.sigs if x!=h])
            assert np.all(A[:,chosen].sum(axis=1)>=1)
            res=milp(M.cost,integrality=np.ones(len(M.ws)),bounds=Bounds(0,1),
                     constraints=LinearConstraint(A,1,np.inf),options={'mip_rel_gap':0})
            assert res.success and abs(res.fun-expected)<1e-6
        print('Verified 26 certificates at horizon',k,flush=True)
    rows=read('large_summary.csv')
    assert len(rows)==360 and sum(int(r['n']) for r in rows)==166050
    for r in rows:
        assert sum(int(r[z]) for z in ('correct_accept','correct_reject','false_accept','false_reject','abstain'))==int(r['n'])
        if r['policy']!='early' and r['group'] in ('in','audit_out'):
            assert int(r['false_accept'])==int(r['false_reject'])==0
    print('All checks passed')
if __name__=='__main__':main()
