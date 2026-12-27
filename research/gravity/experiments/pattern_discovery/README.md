# Mathematical discovery and stress testing — 2026-12-27

Status: **synthetic calibration**, no new law claimed. 920 run records across six batches; not independent observational experiments. Previous exact graph enumeration reran with identical result; source files checked byte-for-byte against main. Six previous force-recovery tests and eight new discovery tests passed locally (Python 3.12.16, NumPy 2.3.5). No PySR/PySINDy installed or executed; custom NumPy-only methods are transparent baselines. Do not interpret this as independent replication by an outside team.

## Reproduce
From this directory, using Python with NumPy 2.3.5 installed:
```sh
python -m unittest -v
python benchmark.py
python integral_recovery.py
python audit.py
python previous_audit.py
python off_grid.py
python independent_integrator.py
```
Each script writes results to the current directory. previous_audit defaults to the sibling force_recovery directory; use --prior-dir to select another copy. Checked-in CSV summaries and selected per-run ledgers document the run. Primary symbolic benchmark generates full JSON. All seeds and evaluation logic are in the scripts.

## GRA-008 — Sparse symbolic search, 120 records
Fixed grammar: intercept, positive-domain x/y power features (-2,-1,-.5,.5,1,2,3), sin/cos/log/exp, and six cross-products. Fits linear coefficients by least squares, breadth-limited training-ranked beam expansion up to three non-intercept terms (width 12), selects retained candidate by validation NRMSE + fixed .0005 per term. Test never passed to search. Six in-grammar fixtures (affine, inverse-square, coupled polynomial, periodic, exponential/logarithmic, ratio/root), one off-grammar frequency fixture and noise-only control. Five seeds × three label-noise SD (0,.01,.05 times training-target SD); independent train/val and interpolation points in [.4,1.8]^2; extrapolation points [2,3]^2. Targets are known to fixture authors, not passed as formulas to fit; not independently blinded. Match means same significant term support and coefficients within 2% relative tolerance with absolute floor .02; this is a practical criterion, not symbolic proof.

Matches for the first six fixtures: 30/30 clean, 30/30 at .01 noise, 19/30 at .05 noise. Out-of-grammar frequency clean median interpolation NRMSE .1168 and extrapolation NRMSE 6.6567; noise-only extrapolation NRMSE ~1.018. Fixed affine and mean baselines provided. An approximate expression does not establish its correctness outside sampled domain.

## GRA-009 — Integral force recovery, 120 records
Compare centered difference with an integral-matching method on new synthetic trajectories, four central force powers × three absolute coordinate noise levels × five seeds × two methods. Shared p grid [-1.5,3.5] step .025; infer scale by nonnegative scalar least squares. For each window, fit on train. Compare candidates at a COMMON validation observable (window half-width 20); select window using only validation. Test uses separate larger initial radii, noisy observed coordinates, exact synthetic acceleration for scoring (not fitting). Initial radii are disjoint across splits but realized radial ranges not guaranteed disjoint. Noise 0,.001,.01 is absolute nondimensional SD, not relative label noise.

At .01 noise, Newton p median 2.0 for both, test NRMSE .009818 point vs .009816 integral. For p=2.5 point median 2.475 vs 2.5 integral, test NRMSE .028749 vs .011881 (~58.7% lower). Other cases show little improvement. The near-machine precision clean integral scores are expected because the generator is velocity Verlet, whose velocity updates use the same trapezoid relationship (an inverse-crime risk, not independent evidence). GRA-013 checks RK4 as an alternate numerical generator. This elementary trapezoidal method is not Weak SINDy.

## GRA-010 — Fresh-seed symbolic audit, 360 records
Original eight fixtures plus four added fixtures: two within the grammar, one new off-grammar frequency and one nested exp(x*y/2), three noise levels, ten new seeds (300–309). Post-pilot heuristic specified before fresh runs: accept only validation NRMSE <=.05 and <= half of mean baseline validation error. No validation threshold guarantees extrapolation. Out-of-support prediction error >.10 is a failure diagnostic, not a statistical significance test.

- In-grammar structure/coefficient recovery: 80/80 clean, 80/80 at .01 noise, 59/80 at .05 noise, total 219/240.
- Random noise: 0/30 accepted; new off-grammar frequency: 0/30 accepted.
- **277/360 accepted; 41/277 accepted had extrapolation NRMSE >.10 (14.8%).** This includes all 30 nested-exponential fixtures, 10 original out-of-grammar-frequency cases and one noisy in-grammar inverse-square run.
- For the nested exponential all 30 accepted even though median extrapolation errors are around .61. Some original off-grammar frequency predictions fail much more dramatically. This falsifies the idea that this validation gate provides reliable out-of-domain rejection. Do not discard or reinterpret these observations as discoveries.
- [Per-run audit](audit_runs.csv) includes formulas, matches, acceptance and scores.

## GRA-011 — Unchanged earlier force fitter, 180 fresh runs
Verified local original force_recovery.py exactly matches main; six previous force tests pass. Repeated all six force fields and three noise levels on ten fresh seeds (500–509). Clean Newton p median 1.999529; noisy (.01 SD) median 2.139862 and unconstrained power test NRMSE .137159. Central-force heuristic incorrectly warned in 10/10 high-noise Newton runs and correctly flagged 10/10 noncentral runs at each noise level. The earlier failure persists; no tuning or repair attempted to the old model in this audit.

## GRA-012 — Off-grid stress, 60 records
Three exponents 1.137,2.183,2.517 not in grid, clean and .01 noise, five fresh seeds 400–404, two methods. Clean medians 1.125,2.175,2.525 (quantization error .012,.008,.008). At .01 noise, both methods are similarly useful but integral is sometimes worse (p=1.137 and 2.183) and better for 2.517. Report precision limits; correct family need not mean exact parameters.

## GRA-013 — Alternate-integrator stress, 80 records
Change only synthetic generator to independently implemented RK4 instead of velocity Verlet; fit exactly as GRA-009, fresh seeds 600–604. Four powers (1,2,2.5,2.183), two noise levels, five seeds, two methods. Clean Newtonian integral test NRMSE .000005924 rather than machine precision. At .01 noise p=2.5 point error .023664 vs integral .012263; for off-grid 2.183 integral .013424 vs point .012027 (worse). Confirms some improvements survive changing numerical integrator but no universal advantage. Still the same synthetic force model classes; not real-world independent validation.

## Prior art and scientific lessons
- [Weak SINDy](https://arxiv.org/abs/2005.04339): integral/weak methods can help avoid noisy point derivatives; our trapezoidal baseline is distinct.
- [SINDy PNAS 2016](https://doi.org/10.1073/pnas.1517384113): sparse discovery from a candidate basis, not arbitrary inference.
- [PySR](https://arxiv.org/abs/2305.01582): broader evolutionary symbolic regression; not executed here (not installed).
- [SRBench](https://arxiv.org/abs/2107.14351): separate structure recovery from predictive error.
- [Rediscovering orbital mechanics](https://doi.org/10.1088/2632-2153/acfa63): structured networks and symbolic extraction; no direct reproduction of that study in this batch.
- Identifiability, coordinate transformations, units, validation under domain shifts, and controls matter. Tests verify rotation and inverse-square length scaling of the implemented field, not independent identification of invariance from observations.

## Decision
Continue validating rather than forcing finds. Require multi-domain holdout, noise/uncertainty calibration, stronger baseline comparisons, and new fixtures created independently of the search designer before any reliability claim. The abstention gate explicitly failed; do not use it as scientific certification. We have not yet implemented unrestricted symbolic regression, multi-body inference, unknown coordinate recovery, real ephemeris analysis or formal proof checking. No external data, sources or paid resources imported. No novel mathematical law or physical model claimed.
