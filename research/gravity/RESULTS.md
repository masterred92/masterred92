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

## Candidate studies — not verified novel opportunities

| ID | Question | Proposed test |
| --- | --- | --- |
| GRA-002 | When can a finite sequence support a reliable recurrence prediction? | Fit on a prefix; hold out a suffix; test distractor families and complexity penalties. |
| GRA-003 | Which graph invariants distinguish structures, and which collapse them? | Enumerate finite cases; search collisions; compare stronger invariants and prior art. |
| GRA-004 | Which transformations preserve a candidate pattern? | Specify the mapping, theoretical invariant, and exact or numerical error tolerance. |
| GRA-005 | Can the same mathematical model predict multiple independently sampled domains? | Use separate train/test domains, matched baselines, uncertainty, and negative controls. |

All candidates require literature screening before any novelty claim.
