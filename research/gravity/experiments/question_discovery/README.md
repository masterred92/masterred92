# The mathematics of discovery | Which questions can verify an explanation?

[Previous black-box study](../black_box_discovery/) found a structural failure. A procedure asking only questions that split its remaining hypotheses must always end with a candidate, even if every original hypothesis was wrong. This batch studies how much it costs to check that candidate and how to allocate a limited budget. All examples use synthetic, noiseless, resettable binary finite automata (DFAs), with a final yes/no answer per word. Cost is one reset plus one unit per input symbol. We identify observable languages. Internal implementations may be indistinguishable.

## GRA-037 | The cheapest conclusive audit

For each of the 26 languages realizable with at most two states, check a proposed language against every different language realizable with at most three states. For each rival form the set of allowed inputs on which it disagrees with the proposed language. An audit succeeds exactly when it contains at least one element of every disagreement set. Necessity follows because an unhit rival survives every answer. Sufficiency follows because every rival is contradicted. This is weighted hitting set. Even an adaptive zero-error verifier must meet this lower bound on the path where the proposal is true, since that path itself forms a certificate. Different paths may reject earlier.

With words up to length three there are 15 possible questions. Exhaustive search over 32,768 subsets per proposal finds mean optimal cost 27. Greedy elimination of the most remaining rival signatures per unit cost costs 30.46 on average and misses the optimum in 20 of 26 cases. Different outsiders that give identical answers at this horizon are counted once. Greedy depends on that weighting. See [certificates](certificates.csv).

## GRA-038 | Can longer questions help once all pairs are distinguishable?

**Refuted conjecture.** The maximum shortest distinguishing length needed for proposal-versus-rival comparisons suffices for minimum total verification cost.

By partition refinement on a disjoint union, inequivalent n- and m-state machines have a distinguishing word of length at most n+m-2. Initially acceptance gives two blocks. At each step, refine by both successor blocks, yielding agreement through one more symbol by induction. A stationary partition never refines again and at most n+m blocks are possible. Thus three symbols suffice for every 2-versus-3 comparison. This does not require all three-state rivals to differ from one another by then.

| Max input length | Mean minimum cost | Improved over previous horizon |
|---|---:|---:|
| 3 | 27.000 | — |
| 4 | 25.308 | 24/26 |
| 5 | 25.154 | 4/26 |

A concrete witness is the language accepting only the empty word. At length limit three the minimum is 33 for 11 questions. At limit four the nine words eps, 0, 1, 00, 11, 000, 011, 0101, 1010 cost 29 and exclude every rival. Here eps denotes the empty input. A longer question can contradict several rivals that previously needed separate tests.

**Computational certificate.** Remove redundant supersets of disagreement sets. For any remaining set D, branch on each of its words w, pay its cost and recurse on all sets not containing w. The empty family costs zero. Every feasible solution takes at least one such branch and each branch gives a feasible extension, proving the recurrence by induction. The [78 optima and witnesses](horizon.csv) were cross-checked using a separate binary integer linear program with unreduced constraints, plus exhaustive subsets at length three. Both algorithms share the signature generator. These finite results leave open the effect of length six and beyond.

### A boundary case with a proof for all state bounds

For either constant language over an alphabet of size q >= 1, with rivals of at most m >= 1 states and cost 1 + length, the exact minimum over unrestricted words is

    sum over k = 0,...,m-1 of (k+1) q^k.

Proof for the empty language. Every word of length k <= m-2 is mandatory because the language accepting that word alone has a k+2 state machine (matching chain and dead state). For each word u of length m-1, a rival accepts exactly the strings ending in u. It needs at most m states. Track the length of the longest prefix of u that is a suffix of the input so far, updating after each letter by taking the longest matching suffix of the stored prefix followed by that letter. Any new nonempty match comes from a previous match one symbol shorter, so this update is sufficient. Accept at length m-1. These suffix languages are disjoint and require at least q^(m-1) additional queries costing at least m each. For m=1 the only suffix is empty, matching every word. Conversely any nonempty rival has an accepting path of length at most m-1 by deleting cycles from a shortest path. Asking all words through m-1 therefore attains the lower bound. Complementing acceptance proves the other case. For q=2 and m=3 the minimum is 17, explaining both exceptions in the table. This is a self-contained argument with no priority claim.

## GRA-039 | Exact small decision problem

Distinguish the two constant languages from a single reject label containing the other 24 languages of at most two states. We allow words through length two. On surviving set S with budget b, maximize certified probability mass by taking the full mass at pure leaves, otherwise taking the maximum of zero and the sum of both child values for each affordable split, subtracting the test cost from each child's budget. For forced classification minimize error mass instead, allowing immediate prediction of the largest label mass. For worst-case cost minimize test cost plus the larger child cost. These recurrences follow by induction on the first split. Only worst-case cost is minimax. Expected coverage and forced accuracy use specified priors.

[All three priors and budgets 0–17](exact_frontier.csv) give worst-case certification cost five. Direct proof follows from the constant-language result at m=2 and asking eps, 0, 1. All five audited heuristics match optimal coverage here to numerical precision. The small case gives no evidence of a joint-policy advantage.

## GRA-040 | Equal budget caps, larger systems and failures

[Full results](large_summary.csv) cover 166,050 policy evaluations including repeated targets. We assign total prior mass 0.1, 0.5 or 0.9 uniformly across 26 candidates, and the rest uniformly across 1,028 other languages of at most three states. All outsiders share a reject label. Budgets are 12, 20, 32, 48 and 64. Input length is at most four. All audited policies stop on a unique label and otherwise abstain when no informative affordable split remains. Equal caps allow different actual spending. The early baseline stops on a unique candidate without checking outsiders.

Sequential takes the earliest feasible informative word in length/lexicographic order. Two-stage balances candidates per cost then greedily eliminates outsiders. Joint edge maximizes expected reduction in differently labeled pair mass per cost. Joint information maximizes expected label entropy reduction per cost. Full information maximizes entropy of the answer per cost. Ties favor shorter then lexicographically earlier words after rounding scores to 14 decimals. See [code](study.py).

At prior 0.5 and cap 32, joint information certifies 20/26 candidates and rejects 1,020/1,028 outsiders, versus 16 and 1,016 for two-stage. Both have zero errors inside the declared audit universe, by construction. At cap 12 sequential rejects 306 outsiders versus 198 for joint information, with zero candidate certifications for both. No universal dominance.

Stress test with 600 random labeled four-state and 600 five-state implementations drawn with replacement from one seeded stream. Remove draws equivalent to candidates, using product search when signatures match. Remaining 367 and 424 draws may include three-state-equivalent languages and duplicates. At cap 32 joint information falsely accepts 64/791 versus 59/791 for two-stage, abstaining on 16 versus 26. At cap 48 joint information certifies every in-scope decision yet falsely accepts 77/791 on these larger draws with no abstentions. Extra budget can increase false acceptance as abstentions disappear. These are descriptive paired counts, sensitive to the sampling distribution. We did not test noise or optimize all large policies exactly.

## Reproduce

Run from this directory with Python 3.12. The first two scripts use the standard library. The third uses NumPy and SciPy (tested with 2.3.5 and 1.17.0). The horizon-five search can take substantially longer than the other steps.

    python study.py
    python horizon.py
    python verify.py

Signature bit i is acceptance of the ith word in length then lexicographic order starting at zero. The shared short ID retains the first 15 bits. Verification reads the generated tables and checks every witness, solver objective, outcome accounting and in-scope error counts. No external replication or machine-checked proof yet.

## Context and research priorities

Related foundations include [Chow on bounded-state conformance testing](https://doi.org/10.1109/TSE.1978.231496), [Angluin on learning from queries](https://doi.org/10.1016/0890-5401%2887%2990052-6) and [Golovin, Krause and Ray on equivalence class determination](https://arxiv.org/abs/1010.3091). The project applies these ideas under its own costs and stopping rules. None of the results claims historical novelty.

1. High impact, strong direct evidence, moderate tractability. Test whether reserving budget for questions that all surviving models agree on reduces false acceptance at matched candidate coverage. Use fresh larger machines and report rejections, errors and abstentions separately.
2. High mathematical value, exact evidence, moderate tractability. Bound the longest useful word for nonconstant languages. A certificate of cost C already excludes words costing more than C from a cheaper solution. Tighten this weak bound with mandatory-query costs and search beyond five.
3. High practical impact, weaker evidence, lower tractability. Repeat with uncertain flip rates after establishing noiseless baselines. A single conflicting answer no longer logically excludes a rival.
