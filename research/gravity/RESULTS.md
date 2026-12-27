# Research log

## GRA-001 — Graph invariant counterexample calibration

- Date: 2026-12-27.
- Status: computationally verified finite enumeration; universal claim refuted; novelty not claimed.
- Question: Do the sorted degree multiset and triangle count determine the diameter of every connected finite simple undirected graph?
- Method: exhaustive enumeration of labeled graphs on six vertices; exact integer and graph traversal calculations.
- Reproduction: `python3 research/gravity/experiments/gravity_graph_calibration.py`.
- Tested: 32,768 labeled graphs, 26,704 connected; 94 invariant groups; 2,880 connected graphs had a diameter different from their group's first encountered representative. This last count is order-dependent and not an isomorphism count.
- Witness A: edges 02,03,05,12,13,14 (diameter 4).
- Witness B: edges 01,03,05,12,14,23 (diameter 3).
- Both degree multisets: (1,1,2,2,3,3); both triangle counts: 0.
- Interpretation: the exact witness disproves the stated universal claim. It demonstrates why candidate pattern detectors need counterexample testing. It is not a claim that the counterexample has never been published before.
- Limitations: no external replication yet; fixed graph order; no inference about all graph sizes from enumeration counts.

## GRA-006 — Synthetic force-law recovery

- Status: 90 bounded computational runs; six force fields, three absolute noise levels, five seeds. Six unit tests pass.
- Clean Newtonian power exponent median 1.999529; alternative exponent and harmonic models recovered. Softened model recognized in clean data; tangential negative control demonstrates why scalar patterns do not establish a full vector law.
- At noise 0.01, Newtonian power exponent drifts to 2.147314 and the central-force warning falsely fires in 5/5 runs. Fixed inverse-square baseline can outperform flexible candidates.
- [Methods, results, reproduction and source code](experiments/force_recovery/). Synthetic benchmark only; no novel physical law asserted.

## GRA-007 — Derivative-window sensitivity

- Status: 120 exploratory run conditions (30 repeat GRA-006 settings). Sweep of four windows shows a bias/noise tradeoff.
- At noise 0.01, Newtonian power-family median test NRMSE decreases from 0.143360 at window 5 to 0.009632 at window 30, with 0/5 rather than 5/5 false central-force warnings. Noncentral control flagged in 5/5 at both windows.
- Window chosen by viewing exploratory held-out scores would leak evaluation information; repeat on fresh data with validation-only tuning before confirmation.
- [Details and checked results](experiments/force_recovery/).

## GRA-008 through GRA-013 — Discovery methods and validation batch

- 920 run records across six studies; paired methods and shared synthetic families, not independent scientific evidence.
- GRA-008: 120 symbolic-library runs; in-grammar matches 30/30 clean, 30/30 at .01 noise and 19/30 at .05 noise. Outside-grammar and random baselines included.
- GRA-009: 120 integral vs point runs, same validation observable and separate held-out trajectories. Improvement varies by force law; velocity Verlet generation matches trapezoidal velocity updates, so machine-precision clean results risk inverse crime.
- GRA-010: 360 fresh-seed symbolic audit runs; 219/240 in-grammar matches; abstention accepts 277, of whom 41 have extrapolation NRMSE >.10. All 30 noise-only tests rejected, but all 30 nested-exponential fixtures accepted falsely as reliable extrapolations. A failed safety/quality gate, not a discovery.
- GRA-011: 180 fresh-seed reruns of unchanged previous force estimator. At .01 noise Newton p median 2.139862; false noncentral warning 10/10, replicating earlier failure.
- GRA-012: 60 off-grid tests; quantization and noise limit exact exponent estimates. Integral method not always better.
- GRA-013: 80 alternate-RK4-generator tests. Integral improvement for p=2.5 survives generator change; other cases have mixed results. Not independent physical observation.
- Previous graph count reran unchanged; 14 total unit tests across prior force and new discovery test suites passed.
- [Detailed methodology, source code, results and limitations](experiments/pattern_discovery/). No novel law asserted. Prioritize validation under domain shift and independent fixtures before additional discovery claims.

## GRA-014 — Robustness under domain shift

- Status: 384 paired cases; 1,920 fits including bootstrap resamples; 12 prior synthetic fixtures, eight fresh seeds, four measurement regimes.
- Source-domain gate: 53/290 accepted failures (18.28%); shifted-label gate: 14/235 (5.96%); bootstrap: 49/283 (17.31%); combined: 13/233 (5.58%). Combined retains 220/239 good cases versus 237/239 for source gate.
- All 13 failures accepted by combined gate involve systematic measurement bias; shifted validation labels explain most improvement. Bootstrap uses unlabeled target-domain covariates.
- Nominal 90% residual interval covers 90.33% of observed labels in-domain and 35.72% under shift. Coverage is not guaranteed beyond an exchangeable calibration domain.
- [Reproduction, full CSVs and limitations](experiments/robustness/).

## GRA-015 — Finite observation ambiguity

- Status: exact rational verification of known polynomial interpolation construction; Chebyshev perturbations bounded by 0.001 on [0.4,1.8] can differ by ~7768.397 at x=3 for degree 10.
- Implication: fit quality alone does not prove unique extrapolation without independently justified constraints. Not a novel theorem; large perturbations need not be physically admissible.
- Five new unit tests passed across GRA-014/015. No new mathematical or physical law claimed.
- [Proof construction and code](experiments/robustness/).

## Candidate studies — not verified novel opportunities

| ID | Question | Proposed test |
| --- | --- | --- |
| GRA-002 | When can a finite sequence support a reliable recurrence prediction? | Fit on a prefix; hold out a suffix; test distractor families and complexity penalties. |
| GRA-003 | Which graph invariants distinguish structures, and which collapse them? | Enumerate finite cases; search collisions; compare stronger invariants and prior art. |
| GRA-004 | Which transformations preserve a candidate pattern? | Specify the mapping, theoretical invariant, and exact or numerical error tolerance. |
| GRA-005 | Can the same mathematical model predict multiple independently sampled domains? | Use separate train/test domains, matched baselines, uncertainty, and negative controls. |

All candidates require literature screening before any novelty claim.
