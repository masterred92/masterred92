# GRA-014/015: robustness, uncertainty, and extrapolation ambiguity

Completed 2026-12-27. Synthetic exploratory stress test, not independent experimental physics or a novelty claim.

## Reproduce

Python 3 with NumPy 2.3.5. From this directory:

```sh
python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python domain_audit.py
python ambiguity.py
python -m unittest -v
```

The first script imports the unchanged sibling pattern_discovery engine and fixtures (verified against main at commit 872314b570b93c3a374107eda598b6088ade1b49). All 384 case records, gate totals, coverage totals and exact-arithmetic demonstration outputs are included. Five new unit tests passed; they cover helper behavior, not scientific validity. Results can differ slightly across numerical platforms.

## GRA-014: acceptance under domain shift

12 existing fixture families × 4 measurement regimes × 8 newly drawn seeds (700–707) = 384 paired cases, each with one original fit and four bootstrap refits (1,920 fits total). The noise conditions are clean, independent Gaussian noise (SD 5% of training target SD), input-dependent Gaussian noise, and systematic input-dependent measurement bias plus random noise. Seeds repeat between fixture/noise conditions; cases are not independent evidence.

Each case uses separate random draws of two covariates: train (96), validation (96), calibration (100), and interpolation test (192) on [0.4,1.8]^2; shifted validation (96) on [1.85,2.2]^2; extrapolation test (192) on [2.4,3]^2. The model is selected using the source-domain validation split only. No final test target is used for selecting models or gates. The known synthetic noiseless oracle is used for reporting final extrapolation NRMSE, with >0.10 counted as failure.

Four acceptance policies:
- Source-domain gate: validation NRMSE ≤ 0.05 and ≤ half the training-mean baseline error, inherited from earlier experiment.
- Shifted-label gate: source gate plus same criterion on the intermediate shifted validation labels.
- Bootstrap gate: source gate plus relative L2 norm of pointwise standard deviation of four resampled predictions ≤ 0.10. Uses unlabeled final-domain covariates (transductive); not a calibrated uncertainty estimate.
- Combined: both additional gates. All thresholds specified in code before this run; no claim of optimality.

| Gate | Accepted | Failed among accepted | Good accepted of 239 |
|---|---:|---:|---:|
| Source | 290 | 53 (18.28%) | 237 |
| Shifted labels | 235 | 14 (5.96%) | 221 |
| Bootstrap | 283 | 49 (17.31%) | 234 |
| Combined | 233 | 13 (5.58%) | 220 |

Combined gate reduced conditional failure fraction by 69.5% relatively, at the expense of rejecting more good cases. Shifted labels explain most of the benefit. All 13 combined accepted failures occurred in the systematic-bias regime (13/60 accepted). Bootstrap agreement alone is weak evidence; shared model or measurement bias can survive agreement.

### Prediction interval stress test

Compute the absolute residual order statistic at rank ceil((n+1)*0.9) on a separate observed-label calibration split. Each prediction interval is point prediction ± this scalar. Mean observed-label coverage across all cases: 90.33% in-domain versus 35.72% in final shifted domain. Coverage under systematic bias drops from 89.61% to 20.58%. These are descriptive outcomes, not oracle coverage, conditional coverage, or a guarantee under shift. The split conformal marginal guarantee requires exchangeability; it does not automatically apply across domains. Note that noise scale depends on training data, but the calibration and in-domain test random draws share the same conditional data-generating process.

Related published research: Ovadia et al., *Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift* (2019), https://arxiv.org/abs/1906.02530. This experiment is not a reproduction of their paper.

## GRA-015: exact underdetermination

For any finite set of observed distinct inputs x_i and unobserved t, adding

    delta * product_i ((x - x_i)/(t - x_i))

to an arbitrary fitted function leaves its values unchanged at every observed input and changes its value at t by exactly delta. The code verifies a rational example exactly. This is elementary polynomial interpolation, not a new theorem.

Even bounding discrepancies across an entire training interval need not constrain extrapolation: add epsilon*T_n((x-1.1)/0.7), where T_n is the Chebyshev polynomial. Its magnitude is at most epsilon on [0.4,1.8], since T_n(cos(theta))=cos(n*theta). At x=3, n=10, epsilon=0.001, the difference is approximately 7768.397. The CSV gives 30 exact-rational evaluations displayed as floating point.

These examples do not establish that such polynomial perturbations are physically plausible. They establish why extrapolation needs independently justified constraints on admissible models, not simply fit quality.

## Limitations and next steps

- New random samples but reused fixture families, one synthetic shift geometry and one bias model. No real gravitational observations or external replication.
- Shifted-label validation costs additional observations; it does not guarantee accuracy farther out. Four bootstrap fits are a limited diagnostic and use unlabeled final-domain inputs.
- Fixed thresholds and an oracle failure definition are experiment choices, not universal standards. Paired comparisons are descriptive.
- Next: independently specified fixture families, gradients of distribution shift, multiple independent instrument responses, physical constraints and negative controls. Register thresholds before running fresh tests; assess error versus abstention and measurement cost. Do not treat fitted equations as discovered laws.
