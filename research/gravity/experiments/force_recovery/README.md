# Force-law recovery: GRA-006 and GRA-007

**Status:** synthetic computational calibration, 2026-12-27. No observational data analyzed and no novel physics claimed. This is an original low-compute baseline, not a replication of the neural network in Lemos et al. and not unrestricted symbolic regression.

## Reproduce

Tested under Python 3.12.16 and NumPy 2.3.5. From this directory, using an environment with NumPy installed:

```sh
python -m unittest -v
python force_recovery.py --out results.json
python window_sweep.py
```

Six unit tests passed (exact power and softening recovery, tangential negative control, mass-scale degeneracy, split separation, end-to-end clean Newtonian recovery). The scripts generate full primary run JSON and sweep summary JSON; checked-in CSV outputs document this run. No extra project dependencies or external data needed.

## Design
- Six nondimensional synthetic position-dependent acceleration fields: power exponents 1, 2, 2.5, -1, a softened inverse-square field (epsilon 0.65), and an inverse-square radial field with an added tangential acceleration (25% of radial magnitude).
- Velocity Verlet with fixed dt 0.005, 600 steps; near-circular initial conditions. Independent initial radii for train (0.8, 1, 1.25, 1.5, 1.8), validation (0.9, 1.4, 1.65), test (2.2, 2.6, 3). Test radii here are initial conditions, not a guarantee that realized radial ranges are disjoint. Angle and noise generated with seeds 0–4.
- IID Gaussian measurement noise with absolute standard deviations 0, 0.001, 0.01 on each coordinate of position and velocity (nondimensional, not percentage noise).
- Estimator sees positions and velocities through centered finite-window acceleration estimates, uses known origin and radial direction. Truth accelerations are only for evaluating synthetic held-out test cases, never model fitting/selection.
- Candidate power p is inferred continuously by log regression of positive inward acceleration vs radius, then its scale is fitted by least squares in natural acceleration space. Nonpositive projections are tracked but excluded from log regression. Candidate softened family uses a fixed epsilon grid 0–1.2 by 0.01, including generator truth. Compare fixed inverse-square and constant inward magnitude baselines.
- Select power or softened family by minimum observed validation vector NRMSE, never by oracle test score. The fixed-reference baselines are not selectable.
- Test vector NRMSE = sqrt(sum squared vector residual / sum squared true acceleration). It is not a trajectory rollout validation. The validation noncentral warning triggers tangential residual fraction > 0.15; uncalibrated heuristic, not a statistical significance test.

## GRA-006 primary results
90 runs = six fields × three noise levels × five seeds. Representative medians:

| Generator | Noise SD | Recovered p (power candidate) | Selected model test NRMSE | Power selections / 5 | Central warnings / 5 |
|---|---:|---:|---:|---:|---:|
| inverse-distance | 0 | 0.999708 | 0.000069 | 5 | 0 |
| Newtonian | 0 | 1.999529 | 0.000155 | 5 | 0 |
| p=2.5 | 0 | 2.499312 | 0.000207 | 5 | 0 |
| harmonic | 0 | -1.000000 | 0.000181 | 5 | 0 |
| softened | 0 | 1.265160 | 0.000123 | 0 | 0 |
| noncentral | 0 | 1.999554 | 0.242536 | 5 | 5 |
| Newtonian | .001 | 2.000898 | 0.001017 | 2 | 0 |
| Newtonian | .01 | 2.147314 | 0.013126 | 0 | 5 |

In the softened clean case the softened fit recovers epsilon=0.65; a power exponent of ~1.265 is an approximation, not the true law. In the noncentral clean case the recovered radial exponent looks Newtonian although the full vector law is wrong; vector residual detects the omission. At noise .01, fixed Newtonian baseline has median test NRMSE .009554, better than the selected candidate's .013126. The flexible power candidate alone has median .143360. A correctly constrained baseline can beat discovery. The warning also falsely flags true central cases at larger noise.

## GRA-007 exploratory derivative-window sensitivity
120 runs (two fields × three noise levels × four windows × five seeds; 30 window=5 runs repeat conditions from GRA-006, so not 120 independent confirmations). Window is half-width in integration steps. Compare power-family predictions, not selected-family predictions:

| Window | Newton p (noise .01) | Newton test NRMSE | True central false warnings / 5 | Noncentral warnings / 5 (noise .01) |
|---:|---:|---:|---:|---:|
| 1 | 1.321422 | .906210 | 5 | 5 |
| 5 | 2.147314 | .143360 | 5 | 5 |
| 15 | 2.009466 | .017501 | 0 | 5 |
| 30 | 1.985909 | .009632 | 0 | 5 |

The wider window reduces derivative noise but increases finite-window bias in clean data: Newtonian power-model test NRMSE rises from .0000091 (window 1) to .005679 (window 30). We explored held-out metrics, so **this sweep cannot serve as confirmatory tuning**. Choose a window on training/validation only and evaluate new seeds/systems before claiming improvement generalizes. Central warning threshold requires calibration against noise distributions and independent data.

## Identifiability proof
For a test particle in a fixed Newtonian central field, a(x) = -G M x / |x|^3. If c>0, replacing G by cG and M by M/c leaves a(x) exactly unchanged at every nonzero x. For the same initial state the equation of motion is identical. Thus a trajectory alone in this model cannot separately identify G and M; it may identify their product (with adequate observations). A unit test checks this algebraic invariance numerically. This is not a novel mathematical result.

## R&D learning notes and prior art
- [Lemos et al. 2023](https://doi.org/10.1088/2632-2153/acfa63): graph-based rediscovery of Newtonian force from ephemerides. Our test is deliberately simpler: fixed central origin, synthetic trajectories, candidate families rather than graph network.
- [Schmidt & Lipson 2009](https://doi.org/10.1126/science.1165893): automated equation discovery from observations. Compare with unconstrained search after this baseline.
- [Brunton et al. 2016](https://doi.org/10.1073/pnas.1517384113): sparse recovery from candidate dynamics; supports comparison against candidate-library approaches.
- [Messenger & Bortz](https://arxiv.org/abs/2005.04339): weak formulations avoid reliance on pointwise derivative estimates. The window sweep here is elementary finite differences, **not** an implementation of Weak SINDy.
- [SRBench](https://arxiv.org/abs/2107.14351): recovery and predictive error should be compared separately against baselines.
- [PhySO](https://physo.readthedocs.io/en/stable/r_features.html): dimensional constraints can reduce candidate space but are assumptions. Our nondimensionalized benchmark does not test units-aware discovery.

## Limitations and next gate
Known origin, 2D synthetic fields, restricted candidate families, idealized IID measurement noise, fixed integration scheme, no full multi-body inference, no independent validation or observational replication. Candidate exponents are not arbitrary expressions; no PySR or neural networks were executed. The true softened parameter was on the candidate grid. NRMSE can look good for an approximate family; algebraic recovery and predictive error are separate. No calibrated confidence intervals or hypothesis tests. Work next on weak/integral estimators, blind additional force families, fresh seeds, coordinate and unit changes, trajectory rollout, and comparison with PySR/PySINDy. Only then attempt an explicitly qualified ephemeris benchmark.
