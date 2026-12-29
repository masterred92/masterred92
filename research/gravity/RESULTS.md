# Research log

## GRA-P1–P6 — Joint questions

[Pair tests](experiments/pair_tests/) give depth seven with one new binary question. [Overlapping tests](experiments/triple_tests/) give ten for triples with two additions. Repeating the pair mask fails. For k factors and r extra tests involving at most two factors each, minimum optimal depth is 4k−r through floor(2k/3) additions. Includes a separate six-flag routing control. Internal proofs and finite certificates, external review pending.

## GRA-001 — Graph invariant counterexample calibration

**Do vertex degrees and triangle count determine diameter?** No. On vertices 0–5, use each two-digit pair below as an undirected edge. Both graphs have degrees (1, 1, 2, 2, 3, 3) and zero triangles.

| Edges | Diameter |
| --- | ---: |
| 02, 03, 05, 12, 13, 14 | 4 |
| 01, 03, 05, 12, 14, 23 | 3 |

The [enumeration](experiments/gravity_graph_calibration.py) checks 32,768 labelled graphs, including 26,704 connected graphs in 94 degree-and-triangle groups. The 2,880 disagreements count graphs whose diameter differs from the first example in their group. That count depends on enumeration order. The two graphs alone refute the claim.

## What can observations establish?

| Study | Finding | Evidence |
| --- | --- | --- |
| [GRA-006–007 · Force recovery](experiments/force_recovery/) | The clean inverse-square fit recovered a median exponent of 1.999529. Adding a tangential force still gave 1.999554. The vector error exposed the omission. | [Synthetic runs](experiments/force_recovery/results_runs.csv) and an exploratory [window sweep](experiments/force_recovery/window_summary.csv). |
| [GRA-008–013 · Symbolic fits](experiments/pattern_discovery/) | The validation rule rejected all 30 noise controls but accepted all 30 nested-exponential cases that extrapolated poorly. | [Fresh-seed audit](experiments/pattern_discovery/audit_runs.csv). |
| [GRA-014–015 · Extrapolation](experiments/robustness/) | A nominal 90% interval covered 90.33% of observed labels in the original setting and 35.72% after the shift. | [Coverage](experiments/robustness/interval_summary.csv) and an [exact ambiguity construction](experiments/robustness/ambiguity.py). |
| [GRA-016–021 · Six comparisons](experiments/cross_disciplinary/) | All 192 forecasts inside the recurrence family succeeded. A deliberately placed regime change broke 128 of 192 forecasts. The study also covers graphs, dynamics, topology, symmetry and noisy queries. | [Sequence results](experiments/cross_disciplinary/sequence_summary.csv), including repeated prefixes. |

## When does a better question help?

**One result failed to repeat.** At 12 queries under a wrong noise assumption, adaptive selection scored 61.75% against 67% for random selection in [GRA-018](experiments/cross_disciplinary/active_summary.csv). With 600 paired seeds in [GRA-025](experiments/identification/calibration_summary.csv), the same ranking disappeared (66.83% versus 65%). Adaptive log loss remained worse. These runs cannot support a general claim that random selection wins under noise mismatch.

| Study | Finding | Scope |
| --- | --- | --- |
| [GRA-022–025 · Identification](experiments/identification/) | Identifying 21 graph classes took five adaptive questions in the worst case, versus nine fixed questions. | Exact for the stated library. Also tests intervention, redundancy and noise calibration. |
| [GRA-026–028 · Selection](experiments/question_selection/) | Extra calibration consumed measurements. Under drift, spending 44 of 160 measurements on calibration reduced accuracy from 82.31% to 57.19%. | [Equal-budget simulation](experiments/question_selection/budget_summary.csv). The separate parity example proves a group of individually uninformative questions can reveal a bit. |
| [GRA-029 · Smallest counterexample](experiments/minimal_greedy/) | Eight objects and five available tests suffice for the most balanced split to cost an extra question, even with optimal tie choices. | Minimality argument and [witness](experiments/minimal_greedy/witness.csv). |
| [GRA-030–032 · Classification](experiments/greedy_classification/) | Two minimal classes survive relabelling and test complementation. For k independent copies the optimal depth is 4k and greedy depth is 5k. | Proofs and [enumeration](experiments/greedy_classification/independent_summary.csv). The product argument restricts questions to one factor at a time. |

## What if the model is wrong?

These studies query resettable binary automata. A language describes observable answers. Several machines can produce the same language.

- [GRA-033–036](experiments/black_box_discovery/) found 1,054 languages among 5,898 machines with up to three states. Of 3,000 sampled four-state machines, 953 fell outside the model. Stopping at one candidate [accepted all 953](experiments/black_box_discovery/ood_summary.csv). Testing all words through length four accepted 86. Length five rejected all 953 under the four-state bound. [Noisy trials](experiments/black_box_discovery/noise_summary.csv) address a separate question.
- [GRA-037–040](experiments/question_discovery/) tested the cost of verifying a candidate. Extending the maximum input length from three to four [lowered the minimum cost](experiments/question_discovery/horizon.csv) for 24 of 26 candidates. Four of those improved again at length five.
- [GRA-041–043](experiments/unanimous_audits/) retained 7,415 of 36,000 draws after a clean screen. Covering new rivals beat repeatedly targeting the most common rivals with one required contradiction (69.80% versus 64.50%) and lost with two (37.03% versus 46.88%). These [rates](experiments/unanimous_audits/results.csv) condition on survivors, including possible repeats. For uniformly placed single exceptions, all four-question plans tied.

GRA-002–005 were proposal identifiers. The numbered studies above share data, assumptions or methods, so counting IDs overstates the number of independent tests.
