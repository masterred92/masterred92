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

## GRA-016 through GRA-021 — Cross-disciplinary calibration

- GRA-016: 582 exact sequence records, 620 candidate recurrences. 192/192 in-grammar forecasts correct; 192/192 random rejected; 128/192 regime-switch forecasts fail despite unanimous validation. Repeated prefixes and deliberately placed switch.
- GRA-017: 992 connected unlabeled graphs (orders 4–7), exact permutation orbit enumeration. Combined colour refinement and adjacency traces distinguish all tested representatives; known 16-vertex rook/Shrikhande pair refutes general uniqueness.
- GRA-018: 400 paired seeds, 9,600 checkpoints. At 12 queries, matched adaptive accuracy 96.75% vs random 85%; noise mismatch adaptive assumed 61.75% vs random assumed 67%; adaptive oracle-known 92.5% vs random oracle-known 74.5%.
- GRA-019: 576 logistic map cases. At r=4 median first separation >.01: 7,21,34 iterations for 1e-4,1e-8,1e-12 perturbations. Finite precision and fixed parameters.
- GRA-020: all 6,212 five-vertex labeled complexes of dimension at most two, GF(2) Betti numbers; 5,188 differ from own 1-skeleton. Euler check throughout.
- GRA-021: binary words of lengths 3–12, canonical rotation/reflection orbits cross-checked by Burnside counts; at length 12, 352 necklaces and 224 bracelets.
- Eight new control tests passed. Established math and bounded synthetic evidence; no new theorem or law asserted. [Methods, code, summaries and limitations](experiments/cross_disciplinary/).

## GRA-022 through GRA-025 — Identifiability and measurement design

- GRA-022: exact binary query complexity. Five-vertex connected graphs: 21 classes, five worst-case adaptive versus nine fixed queries from the specified invariant-threshold library. Independent exhaustive fixed-subset test.
- GRA-023: all 128 affine binary rule/state combinations; passive observation uniquely identifies 64 forever (finite-state complete orbit verified), four independent interventions identify 128. Rank-nullity and invariant span argument.
- GRA-024: exhaustive 32,192 distinct parity-query designs; exact uniform-message maximum likelihood error at two flip rates. At seven observations and p=.1, best-distance parity design 14.96944% error vs repeated bits 34.39%; not optimal over arbitrary cost/noise/query models.
- GRA-025: 50,400 checkpoint records, 600 paired seeds, four noise regimes and seven policies. Biased-bit at 12 discovery queries: adaptive assumed 66.83%, random assumed 65%, calibrated (176 additional known-answer tests) 89.5%, oracle 91.67%. Earlier accuracy reversal not replicated; worse adaptive log loss persists. Costs not equal, no dominance assertion.
- Seven new controls pass. [Methods, exact arguments, reproducible code and summaries](experiments/identification/). No new theorem or physical law claimed.

## GRA-026 through GRA-028 — Question selection and complementary information

- GRA-026: 80,561 query-library records, 54,391 separating. Exact worst-case depth; 1,150 tie-sensitive, 22 strictly greedy-suboptimal, all strict cases from sampled n=9–12. Compact nine-object six-question witness proves greedy 5 versus optimal 4 with independently checked explicit tree. No global minimality or novelty claim.
- GRA-027: exact parity synergy, n=2–12, 88 rows. Every proper coordinate subset has zero target information; full bundle gives 1 bit and net value 3/4 vs stopping 1/2 under declared costs. Establishes failure of truncated myopic stopping in this model; known construction.
- GRA-028: 4,800 batch records, 38,400 paired target evaluations; exact equal budget 160 measurements per eight-target batch. Biased stable adaptive assumed 82.31%, 44 calibration observations 83.75%; heterogeneous accuracy decreases, stale calibration under drift sharply degrades (57.19% at 44). Heavy calibration loses discovery budget. Synthetic and descriptive.
- Eight new controls pass. [Code, methods, proofs, summaries and limitations](experiments/question_selection/). No novel theorem or physical law claimed.

## GRA-029 — Minimal strict greedy counterexample

- Status: self-checked mathematical proof with independent exact certificate, external review and novelty screening pending.
- In noiseless separating binary test libraries with equal costs, worst-case identification, and optimal greedy tie-breaking, strict suboptimality first occurs at eight objects and requires at least five distinct tests at that order.
- General lemma proved: where all tests have smaller branch size at most two, an optimal greedy tree exists (promote first nonsingleton split past singleton chain, then induct).
- Targeted eight-object witness (masks 22,24,48,66,123) yields optimal depth 4 vs best/worst greedy 5. Explicit tree and independent set-based solver agree. Three passing new controls; 1,200 random sanity checks of lemma. The proof, not search, establishes lower bounds.
- Related literature on generalized binary search and splitting algorithms identifies suboptimality broadly; exact proposition originality not established. [Full proof, witness, reproducible search and references](experiments/minimal_greedy/).

## GRA-030 through GRA-032 — Classification, lookahead and composition

- GRA-030: elementary proof that all minimal 8-object/5-test strict traps fall into exactly two equivalence classes. Normal form 560 cases, 10 strict; independent C++ exhaustive search 2,629,575 normalized row sets, 400 traps (160/240). Exact analytic counts and explicit trees.
- GRA-031: truncated-depth lower bound B_h exact whenever B_h<=h+1; if O<=h+1, any bound-minimizing root and receding fixed-horizon policy are optimal. Both minimal traps need horizon 3 under specified immediate-balance tie rule; h=2 still fails.
- GRA-032: prove additive O/G/W depths for Cartesian products with factor-local queries. k copies of a minimal trap have 8^k objects, 5k queries, O=4k and G=W=5k; checked through 512 objects.
- Five controls pass. [Proofs, computational cross-check and limitations](experiments/greedy_classification/). Internal verification only; exact result novelty and external review pending.

## GRA-033 through GRA-036 — Black-box discovery and falsification

- GRA-033: all 5,898 labeled complete binary DFA implementations of order 1–3, 1,054 distinct languages, independent product-BFS equivalence check. Horizon four sufficient by partition refinement; explicit sharp witness; 580 distinct-language pairs indistinguishable through length three.
- GRA-034: 8,432 exact identification runs; balanced splitting mean 10.1025 queries, worst 11 (information lower bound ceil(log2 1054)=11); shortlex mean 17.9791. Cost-aware mean cost 31.3966 versus 34.8501 for greedy; worst queries rise to 12. Exact small minimax verified.
- GRA-035: 3,000 sampled four-state implementations, 953 genuinely out of model. Early singleton falsely accepts all 953; full horizon four accepts 86; horizon five accepts none, certifiable given four-state upper bound. Proof of forced acceptance for exclusive nontrivial splits and of finite-query impossibility over unrestricted regular languages.
- GRA-036: 1,800 noisy trajectories, 3,600 checkpoints. True .15 flip rate at 32 observations: matched adaptive 254/300 correct, random 149/300, mismatched .01 assumption 253/300; mismatched 24/271 accepted predictions incorrect vs matched 0/181. Synthetic, not population guarantees.
- Six new controls pass. [Proofs, code, summaries, limitations and prioritized next study](experiments/black_box_discovery/). Established finite-state theory and bounded computational evidence; no novel theorem or physical law claimed.

## GRA-037 through GRA-040 — Question discovery and falsification

- Minimum verification cost across 26 candidates drops from mean 27 to 25.31 when maximum input length increases from three to four. 24 improve. Extending to five helps four more relative to four. All 78 optima checked with a separate integer solver. Constant-language optimum proved for arbitrary state bounds.
- Exact small decision problem shows no advantage for joint selection. Across 166,050 larger policy evaluations, rankings depend on budget. At prior .5 and cap 48 joint information decides all 1,054 in-scope languages correctly but falsely accepts 77 of 791 larger outsider draws.
- [Study, proofs, sources, tables and reproduction](experiments/question_discovery/). Noiseless finite model. External replication and novelty assessment pending.

## GRA-041–043 — Testing unanimous predictions

Eight audit designs on 7,415 screened outsiders from 36,000 fresh draws. Greedy coverage beats repeated popularity in all nine clean batches at one required contradiction, loses in all nine at two. Two-hit local search leads all nine at threshold two for all three simulated noise levels. All methods tie for uniformly placed single exceptions. [Proofs, code and limitations](experiments/unanimous_audits/).

## Candidate studies — not verified novel opportunities

| ID | Question | Proposed test |
| --- | --- | --- |
| GRA-002 | When can a finite sequence support a reliable recurrence prediction? | Fit on a prefix; hold out a suffix; test distractor families and complexity penalties. |
| GRA-003 | Which graph invariants distinguish structures, and which collapse them? | Enumerate finite cases; search collisions; compare stronger invariants and prior art. |
| GRA-004 | Which transformations preserve a candidate pattern? | Specify the mapping, theoretical invariant, and exact or numerical error tolerance. |
| GRA-005 | Can the same mathematical model predict multiple independently sampled domains? | Use separate train/test domains, matched baselines, uncertainty, and negative controls. |

All candidates require literature screening before any novelty claim.
