# GRA-026–028: question selection, complementarity, and equal-budget calibration

Do balanced splits, individually informative questions or more calibration always help? These examples use Python 3.10 or later with the standard library.

    python studies.py
    python witness.py
    python -m unittest -v

The scripts recreate the [witness](compact_witness.csv), [budget summary](budget_summary.csv) and local budget_runs.csv.

## GRA-026 — Failure modes of balanced greedy identification

For n hidden objects, each binary question is a subset q of the objects, encoded by a bit mask. Object membership is its yes answer. Remove constant questions and identify a question with its complement; enumerate masks 1 through 2^(n-1)-1. A library is separating if every object has a distinct complete answer vector.

Exact dynamic programming computes three worst-case costs: unrestricted optimal depth O(S), best-tie greedy depth B(S), and worst-tie greedy depth W(S). For nonempty split A,B of S the child-cost expression is 1+max(child costs); unrestricted takes the minimum across splits, best greedy takes minimum among most balanced splits, worst greedy takes maximum among most balanced splits. Terminal singleton depth zero. Balance means minimizing max(|A|,|B|). Greedy is a uniform-object, noiseless, equal-cost model. No claims about general expected-cost optimality.

Exhaust all libraries for n=3,4,5; exhaust all libraries having at most four distinct questions for n=6; sample 1,600 seeded random libraries each for n=6..12, with variable query density, sizes from ceil(log2(n)) to min(18, 2^(n-1)-1), duplicates across libraries possible. 80,561 library records of which 54,391 separate. 1,150 separating records are tie-sensitive (best greedy matches optimum but worst greedy does not); 22 records have even their best greedy strictly worse than optimum (all occur in sampled n=9..12). Counts not uniform estimates of real-world error or global smallest counterexample. The exhaustive n=3..5 tests found no failures; for n=6 with <=4 queries 720 tie-sensitive records and no strict traps. The n>=7 results are sampled only.

### Compact strict counterexample with explicit proof

A nine-object random witness was reduced by searching subsets of its question library; one six-question subset is:
- q=2: {1}
- q=8: {3}
- q=61: {0,2,3,4,5}
- q=65: {0,6}
- q=160: {5,7}
- q=249: {0,3,4,5,6,7}

The unique most balanced root q=61 splits 5 versus 4. On its five-element yes branch, each available nonconstant question splits 1 versus 4; continued restriction of a singleton/complement-singleton test cannot eliminate more than one object on the larger branch. Four additional tests are necessary in the worst case. So every balanced greedy strategy requires at least five questions, and five suffice (the other branch has only four possibilities).

Yet the tree in witness.py begins with q=65 (2 versus 7) and guarantees identification with at most four questions. Its leaf labels and path lengths are independently checked directly over all nine objects without using the optimization solver. A binary tree of depth three cannot have nine leaves, so four is optimal. This establishes a strict 5-versus-4 counterexample within the stated question family. The subset reduction is local to the sampled witness; no global minimality or novelty is claimed. Generalized binary search is established research, including its suboptimality under arbitrary query geometries; see Nowak, https://arxiv.org/abs/0910.4397 and https://stacks.cdc.gov/view/cdc/213685/cdc_213685_DS1.pdf.

## GRA-027 — Complementary information can defeat myopic stopping

Take independent uniform bits X_1,...,X_n and action target Y=X_1 XOR ... XOR X_n. Only individual coordinate observations allowed. For any proper subset of coordinates, at least one unobserved fair bit remains; flipping that bit pairs equally probable completions with opposite target. Thus conditional target entropy remains exactly one bit, the mutual information with the target is zero, and optimal probability of a correct action remains 1/2. Observing all n bits determines Y exactly. Exact enumeration for lengths 2 through 12 and k=0..n (88 rows), using representative subsets of size k (symmetry makes other subsets equivalent).

Payoff 1 for correct action, zero otherwise; equal cost 1/(4n) per observation. Stopping now has expected payoff 1/2. Each proper nonempty prefix has strictly negative net improvement. Full observation gives 1-1/4=3/4, better than stopping by 1/4. Any limited lookahead k<n that compares acquiring at most k observations versus stopping will stop, despite the full bundle being worthwhile. Since no evidence changes action accuracy before all coordinates are observed, no partial stopping strategy can improve on full collection under these conditions. This is a known parity synergy construction, not new information theory. It illustrates why pure one-step value of information can miss discovery. Related nonmyopic value of information: https://erichorvitz.com/nonmyopevi.htm.

## GRA-028 — Equal-budget calibration

Follow up GRA-025 (which compared equal discovery-query counts but unequal total costs). 200 paired batch seeds, eight hidden targets per batch, four noise regimes, six policies => 4,800 batch records and 38,400 target-policy evaluations (dependent shared calibration and paired draws; not independent observations). Eight uniform hypotheses, 11 binary query options, 160 total measurements per batch for every policy. Noisy observations use independent per-query binary flips conditional on rates. Random-assumed, greedy information gain with assumed flip .1, greedy oracle-known actual rates (unattainable reference), and greedy rates estimated from 4, 8, or 12 known-answer trials per each of 11 queries. Calibration rates clipped Beta(1,1) posterior means as in prior study. Cost split: 0/160, 44/116, 88/72, 132/28 calibration/discovery. Distribute discovery tests as evenly as possible across eight targets. Rates remain stable except drift case where calibration occurs before reversal. Oracle and assumed policies use the same true rates for biased and drift cases, so their results duplicate in those two regimes.

| Actual regime | Assumed adaptive | 4 calibration trials/query | 8/query | 12/query | Oracle |
|---|---:|---:|---:|---:|---:|
| Matched | 99.75% | 98.69% | 92.56% | 66.13% | 99.75% |
| Biased bits | 82.31% | 83.75% | 77.56% | 47.06% | 98.94% |
| Heterogeneous | 86.38% | 83.81% | 80.31% | 59.69% | 98.25% |
| Drift | 82.31% | 57.19% | 44.13% | 27.88% | 98.94% |

With stable biased bits, 4 calibration trials/query improves log loss from .9659 to .6944 bits and accuracy modestly; heterogeneous accuracy worsens although log loss improves from .8099 to .6643. Heavy calibration consumes too much of the budget; stale calibration under drift causes serious degradation. No confidence intervals, no optimal allocation claimed, no physical sensor data. Assumed likelihood model is intentionally misspecified. Do not select a winning calibration budget from these outcomes and claim confirmation on the same data.

[GRA-029](../minimal_greedy/) proves a smaller strict counterexample than those found by sampling here.
