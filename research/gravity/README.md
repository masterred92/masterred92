# Gravity

**Which questions distinguish competing explanations, and when can all the surviving explanations be wrong?**

Consider eight objects and five available yes/no tests. The most balanced first test splits the objects into groups of three and five. On the five-object branch every remaining test can isolate only one object. That makes five questions in the worst case. A less balanced first test guarantees an answer in four.

## Joint questions and greedy search

- [Pairs (P1–P3)](experiments/pair_tests/) and [triples (P4–P6)](experiments/triple_tests/) give sharp depth bounds, reproducible counterexamples and a synthetic governance routing exercise.

## Start here

Run the [eight-object example and proof](experiments/minimal_greedy/) from the repository root with Python 3.12. The verifier checks the proposed tree on every object.

~~~sh
cd research/gravity/experiments/minimal_greedy
python3 verify.py
~~~

The argument concerns equal-cost tests, exact answers and worst-case depth. For a separate example using only graph traversal, run [the six-vertex counterexample](experiments/gravity_graph_calibration.py).

## Explore the results

- [Question selection](experiments/greedy_classification/) classifies the smallest examples and checks what changes when the search looks ahead.
- [Synthetic gravity](experiments/force_recovery/) shows how an apparently correct radial exponent can hide a missing force component.
- [Testing a model](experiments/black_box_discovery/) shows why finding a single matching candidate can give false confidence. [Follow-up audits](experiments/unanimous_audits/) test how to challenge it.

The [results index](RESULTS.md) links every study, including failed replications. Proofs here are mathematical arguments with computational checks. The simulations use known generators. Neither a new law of gravity nor historical priority for a theorem has been established.

[Mathematical field map](Gravity-Pattern-Research.md) · [Gravity literature and tools](RND-SURVEY.md) · [MIT licence for original work](LICENSE)

AI assisted with the writing and code. Independent checks are welcome. To challenge a result, open an issue with the study ID and a counterexample, reproduction command or earlier reference.
