# Gravity: the mathematics of patterns

**Mission:** Master patterns using mathematics. The ultimate objective is mathematical discovery, not merely mathematical literacy.

Gravity is a public, early-stage research and learning project exploring mathematical patterns: recurrence, symmetry, invariance, growth, geometry, connectivity, stochastic dependence, information, dynamics and emergence. We aim to find transferable mathematical structures, identify where analogies fail, and investigate potentially overlooked connections.

## Start here
- [Research charter and classification map](Gravity-Pattern-Research.md) — all 63 top-level MSC2020 subject areas, a pattern ontology, foundational approaches, and a discovery workflow.
- [Graph calibration experiment](experiments/gravity_graph_calibration.py) — a dependency-free exact search for counterexamples.
- [R&D survey](RND-SURVEY.md) — existing gravity research, mathematical equation discovery, observational datasets, limitations and proposed replication gates.
- [Force-law recovery benchmark](experiments/force_recovery/) — recover unknown exponents from synthetic trajectories, compare force families, and quantify noise sensitivity.
- [Mathematical discovery and validation batch](experiments/pattern_discovery/) — sparse symbolic recovery, integral dynamics, fresh-seed countertests and alternate-integrator validation (920 run records).
- [Robustness and extrapolation ambiguity](experiments/robustness/) — 384 paired stress-test cases, prediction-interval failures under domain shift, and exact interpolation counterexamples.
- [Cross-disciplinary discovery calibration](experiments/cross_disciplinary/) — recurrence, exact graph invariants, active experiment selection, chaos, homology and group actions (GRA-016–021).
- [Identifiability and measurement design](experiments/identification/) — exact query complexity, passive ambiguity, parity coding and measurement calibration (GRA-022–025).
- [Question selection and complementary information](experiments/question_selection/) — exact greedy counterexamples, parity synergy and equal-budget calibration (GRA-026–028).
- [Minimal strict greedy trap](experiments/minimal_greedy/) — proof and verified eight-object, five-question counterexample (GRA-029); originality unestablished.
- [Complete minimal greedy classification](experiments/greedy_classification/) — two equivalence classes, exact lookahead certificate and additive product gaps (GRA-030–032); novelty unestablished.
- [Black-box discovery benchmark](experiments/black_box_discovery/) — exhaustive finite-state identification, sharp audit horizon, open-world false acceptance and noisy inference (GRA-033–036).
- [The mathematics of discovery](experiments/question_discovery/) — which questions verify an explanation most cheaply? Exact audits, longer-input counterexamples and failures under model shift (GRA-037–040).
- [Testing unanimous predictions](experiments/unanimous_audits/) — eight matched audit designs and a threshold-dependent reversal (GRA-041–043).
- [Research log](RESULTS.md) — reproducible results, evidence status and candidate work.
- [License](LICENSE) — applies only to original code and documentation in this Gravity directory; referenced works retain their own terms.

## Reproduce the first experiment

Python 3 (standard library only). From the root of this repository:

```sh
python3 research/gravity/experiments/gravity_graph_calibration.py
```

The script enumerates all 32,768 labeled six-vertex simple undirected graphs and checks a specific invariant-based hypothesis on connected graphs. Expected summary: 26,704 connected graphs, 94 invariant groups and 2,880 discrepancies with first group representatives. See the research log for the exact interpretation.

## Evidence standards

Distinguish established results, bounded computational evidence, conjectures, empirical findings, refutations, and unscreened opportunities. A finite search is not a universal proof; an exact counterexample can refute a universal claim. No original mathematical discovery is claimed in this initial version.

## Contributing

Propose a precisely stated problem with sources, assumptions, baseline, falsification criteria and a reproducible method. Report failures as well as successes. If suggesting a novel result, provide prior-art checks and a proof or appropriately qualified empirical evidence. Open an issue or pull request in the profile repository, with `Gravity` in the title.

AI-assisted drafts and code require the same review and verification as human-authored material.
