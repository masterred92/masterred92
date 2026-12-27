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

## Candidate studies — not verified novel opportunities

| ID | Question | Proposed test |
| --- | --- | --- |
| GRA-002 | When can a finite sequence support a reliable recurrence prediction? | Fit on a prefix; hold out a suffix; test distractor families and complexity penalties. |
| GRA-003 | Which graph invariants distinguish structures, and which collapse them? | Enumerate finite cases; search collisions; compare stronger invariants and prior art. |
| GRA-004 | Which transformations preserve a candidate pattern? | Specify the mapping, theoretical invariant, and exact or numerical error tolerance. |
| GRA-005 | Can the same mathematical model predict multiple independently sampled domains? | Use separate train/test domains, matched baselines, uncertainty, and negative controls. |

All candidates require literature screening before any novelty claim.
