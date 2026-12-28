# GRA-022–025: finite identifiability and measurement design

2026-12-28. Four reproducible studies with exact finite bounds, an algebraic argument, and synthetic stochastic comparisons. No new theorem or physical law claimed. Python 3.10+ standard library only.

    python studies.py
    python -m unittest -v

Seven new control tests passed. All tables are committed except the large per-checkpoint calibration_runs.csv, which the script regenerates. No external data, services or packages required.

## GRA-022 — Exact adaptive and fixed measurement complexity

For N distinct binary response signatures, a noiseless depth-d tree has at most 2^d leaves, so at least ceil(log2 N) questions in the worst case. That information bound need not be reachable for a restricted question library.

Remove constant queries and complement-equivalent partitions. For a remaining candidate set S, split by a question into A and B (both nonempty). Exact dynamic programming minimizes worst depth W(S)=1+min_q max(W(A),W(B)), independently of the sum of leaf depths E(S)=|S|+min_q (E(A)+E(B)). Base cases are zero for at most one candidate. E(S)/|S| is the optimal uniform-class expected depth. Greedy baseline chooses the most balanced split, deterministic tie break. Fixed queries require separation of every candidate pair. Solve minimum set cover by branching on an uncovered pair, recursively covering it with an eligible question.

The graph library is all 21 connected unlabeled simple graphs on five vertices, independently enumerated by minimizing edge masks across all permutations. Binary questions ask whether edge count, triangle count, or one of five sorted degree entries exceeds or equals a given observed threshold. Reduced library uses edge and triangle counts alone. Identical complete signatures are collapsed; if multiple objects share one signature, the analysis identifies only their equivalence class.

| Library | Objects | Identifiable classes | Adaptive worst | Fixed minimum |
|---|---:|---:|---:|---:|
| 4 bit tests | 16 | 16 | 4 | 4 |
| ordered thresholds | 16 | 16 | 4 | 15 |
| singleton tests | 16 | 16 | 15 | 15 |
| graph edge/triangle | 21 | 13 | 4 | 11 |
| graph full | 21 | 21 | 5 | 9 |

For the full graph library, the lower bound five is attained by greedy (mean 4.47619). Independently exhaust all 8-element fixed subsets and find none that distinguish all graphs, and find a successful 9-element subset (monotonicity excludes smaller subsets). For ordered thresholds, every adjacent pair requires its own threshold in a fixed design. For singleton queries, a worst-case negative response eliminates at most one object per query. These are restricted noiseless query costs, not a universal graph identification theorem. Related: Nowak, The Geometry of Generalized Binary Search, https://arxiv.org/abs/0910.4397.

## GRA-023 — Passive recurrence identifiability versus intervention

Consider all affine binary recurrences x_next = c + a1*x1 + a2*x2 + a3*x3 over GF(2), with chronological state (x1,x2,x3); 16 coefficient vectors and 8 starting states = 128 combinations. A known input and exact output gives a linear equation in four coefficients. For a matrix of observed augmented state rows of rank r, a consistent system has exactly 2^(4-r) parameter solutions by rank-nullity. With interventions allowing arbitrary states, queries 000,001,010,100 give four independent rows (the code encodes constant as bit 8).

Passive four-step observation: unique in 64/128, unresolved in 64/128. Same after 8 and 16. Independently follow all 128 deterministic trajectories until state repetition, enumerate all 16 rules consistent with the full orbit, and recover the same count. Because every later state belongs to this finite orbit, these cases remain unresolved forever under one passive initial condition.

General algebraic explanation for this model: augment each state by a constant coordinate 1. The state shift plus affine recurrence is then multiplication by a fixed linear map T on GF(2)^4. Successive observation rows correspond (up to transposition) to v,Tv,T^2v,... . Once a vector is in the span of the preceding ones, that span is T-invariant, since T maps each earlier spanning vector to its successor and the final successor is in the span by assumption. Consequently the span is stable after at most four independent observations. This is an application of standard linear algebra and the Krylov subspace construction, not a new result. It does not hold for arbitrary nonlinear/unmodeled dynamics; intervention access is assumed and noise is absent. Related identifiability discussion: https://stat.ethz.ch/Manuscripts/buhlmann/paper-AnnRev.pdf.

## GRA-024 — Coding theory: redundant measurements

Four hidden binary coefficients, 16 uniform messages. A query is a parity of a nonempty subset of coefficients (15 distinct possible masks). For each number of distinct queries n=4..15, exhaust all combinations (32,192 designs total). Compute the minimum nonzero codeword Hamming weight, equal to minimum pairwise distance for an injective linear code. Select the first lexicographic maximum-distance set at each n. As comparator, repeat individual bits in cyclic order. Maximum distance is optimized only among distinct-query designs; does not necessarily optimize average error probability.

Exact maximum-likelihood error under independent binary flips p=0.1 and 0.2 calculated by summing over every possible received word y: 1 - (1/16) sum_y p^d(y)(1-p)^(n-d(y)), with d(y) minimal codeword distance. This handles ties under uniform messages. Arithmetic uses Fraction; displayed CSV values are floats.

At n=7 and p=.1, best-distance distinct design d=3 yields 14.96944% error, repeat bits d=1 yields 34.39%. At n=15, all nonzero masks give d=8 and 2.61523% error, repetition d=3 yields 10.73832%. At n=5 and 6, distinct queries improve minimum distance but do not improve p=.1 average error over four unprotected bits: detection of ambiguity is not correction. At n=8, d=4 yields the same average error as n=7 d=3 at both tested noise rates. Known coding theory; not a new code. Assumes parity queries are equally available/costly and errors independent; cannot transfer directly to physical sensors. Related background: https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/7/800/files/2024/10/fall2001-ft01-lect1.pdf.

## GRA-025 — Reliability calibration of adaptive measurement design

600 fresh seeds, four flip-rate regimes, seven policies including three calibration sample sizes, checkpoints 6/12/24 => 50,400 records, 16,800 policy runs with paired hypotheses and draws. Eight uniform hypotheses, 11 possible binary queries (three bit queries and eight singleton indicators), equal per-discovery-query cost. Rates: matched all .1; biased bits .35 with singletons .1; reversed; heterogeneous as defined in code. Independent binary flips. Greedy expected information gain chooses query; Bayesian likelihood uses assumed .1, oracle actual rate, or clipped Beta(1,1) posterior mean from independently simulated known-answer calibration tests. Random-assumed and random-known comparators included. Calibration tests assume access to known-answer trials; rates held constant. Four, 16, and 64 tests per query cost an additional 44, 176, and 704 observations, respectively, and uncertainty in rates is not integrated in the posterior.

After 12 discovery queries, biased-bits adaptive assumed 66.83% accuracy / 1.7733 bits log loss vs random assumed 65% / 1.5183 bits. Unlike earlier GRA-018 the adaptive accuracy reversal does not replicate on these fresh seeds, although the worse log loss does. Calibrated (16/query) 89.5% / .4531 bits, oracle 91.67% / .2934 bits. Heterogeneous adaptive assumed 72.17%, calibrated (16/query) 85.17%, oracle 92.67%. Matched assumed adaptive 98%, calibrated (16/query) 96.83%, showing added estimation error when assumptions already correct.

Not a cost-equivalent comparison: calibration may cost much more than discovery itself. It could be amortized across multiple targets only if rates remain stable; 176 calibration tests + 12 discovery queries per target is no more costly than 24 uncalibrated queries per target starting at 15 targets. This arithmetic does not establish a performance advantage at equal cost. Next study should predefine total budgets, repeated targets, unknown-answer calibration, and drift; do not optimize from these same outcomes. Oracle is unattainable without knowledge of rates.

## Transfer and limits
Identification requires a hypothesis class, permissible observations, noise model, and operational definition of equivalence. The mathematical results concern finite artificial systems. Reused graph and binary query families are related to earlier Gravity tasks, not independent physical validation. Transfer the methods, not conclusions, to the separate CodexAtlas, OtherMinds and animal evolution projects.
