# GRA-P4–P6 | Overlapping tests and a routing example

28 December 2026. The P series follows [the pair study](../pair_tests/) and avoids a numbering collision with the separate black-box study. Internal verification only. Priority in the literature is unknown.

## P4. Two overlapping questions attain depth ten

Use the same A and B rows, local bit tests and equal-cost noiseless model as P1. All 512 ordered triples are possible. O minimises worst-case identification depth. G and W are best and worst depths under greedy ties, where greedy maximises the smaller branch size.

**Result.** For each of the eight ordered factor types, two extra binary questions suffice for O = G = W = 10. Even unrestricted placement of two additional questions cannot achieve nine. The previous disjoint pair and singleton construction gave 11.

### Analytic lower bound

The relevant established concept is [Littlestone dimension](https://web.math.princeton.edu/~nalon/PDFS/JACMjoint1.pdf), the greatest depth of a complete binary question tree in which every answer path is feasible. Treat objects as functions on questions. This measures the feasibility of all paths, whereas identification requires singletons at leaves.

For a nonempty local survivor set S let d(S) be this dimension for its local bits. It is zero for singletons and otherwise one plus the maximum over splitting bits of the minimum child dimension. This follows by attaching complete subtrees. Each eight-object factor has d at most two because a complete depth-three tree would require a 4/4 split and no bit has four ones.

For k factors with r extra fixed binary tests, follow one path in any proposed complete tree. Track the product of the local survivors **ignoring** joint answers. On a local test follow the child with smaller local dimension. On an extra test follow either child and mark it used. The potential sum of local dimensions plus unused extra tests begins at most 2k+r and decreases by at least one per step. Both choices are feasible at every internal node by completeness. No previously answered test can split again. Thus complete depth is at most 2k+r, regardless of correlations induced by the extra answers.

Identifying all 8^k possibilities in 3k steps would require a complete depth-3k tree by leaf counting. Hence for r < k the depth is at least 3k+1. This yields ten for k=3, r=2 and independently recovers seven for k=2, r=1.

### Finite upper certificate

For indices i,j,l from 0 to 7 in the published row order, read bit 8i+j of 0xc89dc0648a3bfbdc and bit 8j+l of 0x2ce74ce7aa072b27, counting from the least significant bit. Both questions are available at every node. Each selects 33 of 64 local pairs. Both tie at the root.

[verify.py](verify.py) explicitly constructs sets of triples. For every greedy split, take one plus the worse child depth. Minimise over ties for G and maximise for W, recursing until singletons. Induction on survivor count certifies these extrema. All eight cases give W = 10, so the analytic lower bound forces equality. A second mask pair also works.

**Refutations.** Repeating the P1 question on both adjacent pairs gives W = 12 on all eight types. Another design found on BBB gives W = 10 only when the centre is B, otherwise 12. Successful designs need not transfer.

## P5. Sharp budget range for arbitrary numbers of factors

**Corollary, using the finite certificates.** With k factors and a budget of r additional fixed binary tests each involving at most two factors, the smallest attainable O is 4k−r for 0 ≤ r ≤ floor(2k/3). Throughout ceil(k/2) ≤ r ≤ floor(2k/3), the same designs attain G = W = O.

Proof. Form components by connecting factors that share a test. Charge unary tests to their component and omit constants. For a component of n vertices with m extra tests, m ≥ n−1 by connectivity. If m = n−1 the P4 bound gives depth ≥ 3n+1 = 4n−m. Otherwise leaf counting gives depth ≥ 3n ≥ 4n−m. Sum using [GRA-032 additivity](../greedy_classification/) across independent components. For the upper bound when 2r ≤ k, use r disjoint P1 pairs and leave the remaining factors alone. Otherwise use 2r−k triples and 2k−3r pairs. These counts are nonnegative and use exactly k factors and r tests. The pair and triple depths are seven and ten under every tie policy. At 2r = k there are no untouched factors. Below half coverage, P3 rules out equality of W and O.

## P6. Decision routing versus full identification

A governance-inspired abstraction uses six Boolean flags. Cash shortfall or invalid evidence blocks a proposal. Otherwise sensitivity, irreversibility, excess risk or unresolved objections require review. Otherwise the proposal is eligible for consideration. Other checks are assumed satisfied. This is a synthetic status-only exercise with no approvals or policy changes.

Across all 64 equally weighted assignments, checking blockers first took 126 checks versus 216 for checking review flags first and then verifying blockers. Both stop a flag group at its first positive. Both reproduce the full status on every case, and both need six checks in the worst case. Returning review immediately on a review flag misclassified 45 blocked cases. The routing example uses separate Boolean tests, not the P4 joint masks.

**Optimality under this distribution.** Every correct policy needs one blocker check and a second if the first is negative. Under independent fair flags that averages 1.5. On the quarter of cases with no blockers, review checks cost at least 1 + 1/2 + 1/4 + 1/8 in expectation by independence until the first positive. The resulting lower bound is 126/64 and is attained. A full record of all triggered reasons requires all six checks in this model. No operational savings or empirical frequencies are inferred.

## Reproduction

Run with Python 3.12, standard library only.

    python verify.py > observed.txt
    python routing.py >> observed.txt
    diff -u results.txt observed.txt
    python search.py 000
    python search.py 101
    python search.py 111

The optional seeded heuristic targets AAA, BAB and BBB separately. It restricts attention to designs where joint tests beat local ones at the first two levels. Its loss counts unresolved objects after ten questions under adverse ties, with a penalty for failing the filter. The set verifier has no such restriction. [Expected output](results.txt) contains the exact checks. See [search.py](search.py) for the mutation schedule.

## Four factors and unequal costs

The [budget checks](../budget_curve/checks.txt) settle the four-factor example. With three extra pair tests, both the star and the path achieve worst-case greedy depth 13 for all 16 ordered A/B combinations, including the least favourable tie choices. The lower bound in P5 gives 4 × 4 − 3 = 13. This is a finite check for the specific [test masks](../budget_curve/verify.py).

The separate [routing comparison](../budget_curve/routing.txt) assigns unequal costs to the six flags. A policy optimised for the aligned scenario costs 13.59 on average there and 21.62 under reversed correlations. Checking blockers first costs 15.98 in both. These are exact expectations under specified synthetic distributions, rounded here to two decimals.

Run these commands from this directory to compare both outputs with the saved records.

    cd ../budget_curve
    python verify.py > observed.txt
    diff -u checks.txt observed.txt
    python routing.py > observed-routing.txt
    diff -u routing.txt observed-routing.txt
