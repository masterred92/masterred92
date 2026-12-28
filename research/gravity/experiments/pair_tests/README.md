# GRA-P1–P3 | How much does one joint question buy?

28 December 2026. Internal mathematical arguments and finite certificates. No claim of novelty or independent external review.

## GRA-P1. Sharp depth with one extra binary test

Use the [GRA-030–032 model](../greedy_classification/). Identify an ordered pair of objects by adaptive, noiseless, unit-cost yes/no questions. The possible values of each object, indexed from 0 in the order shown, are

- A = (0,1,2,4,8,17,18,20)
- B = (0,1,2,4,8,17,18,28).

The ten original questions read one of five bits from one object. O is minimum worst-case depth. G and W are the minimum and maximum worst-case depths over policies that always maximise the smaller child size. For each of AA, AB, BA and BB, the original (O,G,W) is (8,10,10). We may design one additional binary question on the pair, available at any node. Its implementation cost is ignored.

**Result.** Seven is the lowest possible O with this allowance. One common test achieves O = G = W = 7. A single answer does not identify the pair. It changes which subsequent splits are useful.

**Lower bound (analytic proof).** A tree of depth six for 64 objects would have to split exactly in half at every node. Only the new question can split 32/32, and after it has been asked it is constant. In one child of size 32, a local bit must select 16 ones. Each low bit occurs at most twice per factor, so this could only happen for a low bit by taking two complete rows or columns. Such a 16-set cannot finish in four steps. Indeed, by local additivity it needs 1 + 4 steps (a two-object factor and a full factor).

It remains to consider a high bit. By symmetry take the first factor. Its 16 ones lie in three rows. To halve them, a low bit of the second factor can select at most six. A low bit of the first factor selects at most one of the three rows, so selecting eight would leave an entire row needing four steps with only three left. The other high bit could select eight in a three-by-three square, but there both high bits are fixed and each low bit selects at most three, ruling out the next 4/4 split. This exhausts the tests.

**Upper bound (finite certificate).** Ask the following question. Find the row and column groups containing the two indices, then return the table entry.

| First index / second index | 0,1,5 | 2,3,6 | 4,7 |
|---|---:|---:|---:|
| 0,1,5,6 | 1 | 0 | 0 |
| 2,4,7 | 1 | 1 | 0 |
| 3 | 0 | 1 | 1 |

Equivalently bit 8i+j of 0x6f23236fdc6f2323 encodes pair (i,j). The split is 35/29, beating the best local 24/40. For each surviving set S, take all nonconstant tests maximising the smaller child size. W(S) is zero on singletons and otherwise one plus the maximum W over both children of all those tests. This follows by induction since each child is smaller and any permitted continuation can be selected there. Both implementations certify W = 7. As O ≤ G ≤ W, the lower bound gives equality. The Python solver also minimises over all tests for O and over tied tests for G, taking the worse answer before minimisation.

## GRA-P2. Failures and minimum local alphabet

**Counterexamples.** For every pair type, XOR of membership in index set {0,2,4,6} on each side splits 32/32 but gives (7,9,9). XOR of membership in {0,1} gives (8,8,10). Thus perfect initial balance can be worse for greedy search, and a favourable tie policy can hide failure. An initial seeded search found a working AA mask at draw 1,082. A subsequent search over three groups per side gave the smaller table above. The mask is a fixed certificate, not an estimate of the probability of success.

**Finite exhaustive result.** For BB, each side must supply at least three distinct labels to a deterministic combiner to guarantee W ≤ 7, even if the other side is unrestricted. Hence three labels per side are necessary and sufficient for a common design. Labels are internal to the test. Only its one-bit result is revealed.

Proof of coverage. With two labels on the first side, a truth table has at most two distinct rows. One distinct row leaves the first factor untouched, giving W at least 5+3 by additivity. For exactly two, choose the nonempty row group excluding index zero (127 choices), its byte with high bit zero (128 choices after output complementation), and any different second byte (255 choices). These 4,145,280 cases per ordered type exhaust the class. Transpose for two columns. The C++ decision procedure tests both children of every greedy tie and fails early if the survivor count exceeds remaining leaf capacity.

| Type | Two distinct rows with W ≤ 7 | AND successes | XOR successes |
|---|---:|---:|---:|
| AA | 45 | 0 | 0 |
| AB | 0 | 0 | 0 |
| BA | 60 | 0 | 0 |
| BB | 0 | 0 | 0 |

The broader conjecture that every type requires three labels on each side therefore **fails**. AND checks all 254² nonconstant local predicate pairs. XOR checks 127² up to complements. These are overlapping controls, not additional independent samples. Python repeats XOR except the redundant transpose. The two-row enumeration has one implementation.

## GRA-P3. Exact number of additions needed to eliminate the greedy gap

**Corollary (conditional on the finite certificates).** For k ≥ 1 factors of either type, if each added binary test depends on at most two factors, the minimum number making W = O is ceil(k/2).

Fewer additions leave some factor untouched. Group all other factors together. By GRA-032, O and W add across this partition, so the untouched factor contributes one unavoidable unit of gap. Conversely, pair factors arbitrarily and add the table once per pair. If k is odd, add the unary membership test {0,1} on the remaining factor. Direct enumeration gives (4,4,4) for that singleton block in either type. Additivity over blocks gives depth 7 floor(k/2) + 4 (k mod 2). This minimises the number of additions for equality. We have not optimised depth among overlapping designs with larger budgets.

## Reproduce

Run here with Python 3.12 and a C++17 compiler supporting the population count builtin.

    python3 study.py --xor
    g++ -O3 -std=c++17 -Wall -Wextra audit.cpp -o audit
    ./audit

Compare with [Python output](results.txt) and [C++ output](audit.txt). Python reports baseline, table, balanced XOR and two-element XOR in that order. The set recursion checks the table separately from the mask solver. The seed reproduces the preliminary search. The compressed table is verified directly. All checks are internal.

## Context and priority

[Jain, Klauck and Santha](https://arxiv.org/abs/1004.0105) study direct sums in decision tree complexity. [Nowak](https://arxiv.org/abs/0910.4397) studies generalized binary search. Adding a joint test changes the allowed queries. Neither reference is offered as a proof of the table or evidence of novelty.

1. **Highest priority, high impact and tractability, exact baseline.** Resolved in [the triple study](../triple_tests/). For three factors with two overlapping pair tests, can W = O ≤ 10? Disjoint blocks give 11. A nine-step tree requires a balanced root. Search small label tables first, then seek a structural obstruction. Failure in a restricted class cannot rule out all tables.
2. **High impact, moderate tractability, limited evidence.** Charge extra for joint tests and reoptimise worst-case cost. The seven-step construction costs six plus the joint price, so its worst cost beats the old optimum only below price two. This does not characterise every strategy.
3. **Moderate impact, high tractability, single implementation.** Independently reproduce the two-row counts using a different representation and explain the AB/BA asymmetry by hand.
