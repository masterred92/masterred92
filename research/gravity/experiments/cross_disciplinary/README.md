# Gravity cross-disciplinary calibration (GRA-016–021)

Use Python 3.10 or later in this directory. These six examples use the standard library.

    python studies.py
    python summarize.py
    python -m unittest -v

The graph enumeration can store 2²¹ masks. The scripts regenerate individual sequence, query and dynamics records. The repository keeps summary tables and exact graph witnesses.

## GRA-016 — Recurrence / discrete mathematics

Search 620 bounded integer affine recurrences of order 1–3 (coefficients and intercept between -2 and 2, nonzero final lag). Select lexicographically by order, L1 coefficient/intercept magnitude, and rule tuple. Require exact prefix fit and four validation predictions, then forecast eight unseen terms. 582 records across prefix lengths 6,10,14: 64 seeded generated recurrences per length; same seed traces reused at each length; independent random integer controls, deterministic quadratic and factorial controls, and an adversarial regime switch after index 17. The quadratic is in the grammar; factorial isn't.

All 192 in-grammar forecasts correct; all 192 random and three factorial controls abstained. All 192 switch cases were accepted unanimously, 128 failed because the switch entered the eight-term holdout. Six-term prefix cases never encountered the switch in their holdout. Thus unanimity within a grammar is not evidence of stationarity; the prefix and validation window must be considered. The intentionally placed change is a stress test, not an estimate of natural change frequency.

## GRA-017 — Graph isomorphism / invariants

Enumerate all undirected simple labeled masks for n=4,5,6,7, remove each permutation orbit exactly, and retain connected representatives. 992 connected isomorphism classes, representing 1,893,726 labeled connected graphs. Four signatures: sorted degrees + triangle count; n rounds of 1-WL structural tuple refinement from identical initial colour; exact traces of adjacency matrix powers 2..n; combination of the latter two. Traces determine the adjacency characteristic polynomial via Newton identities (trace A=0). No floating eigenvalues or probabilistic hashes. At n=7: degree+triangle 462 groups, 1-WL 836, traces 821, combined 853 of 853. Combined also distinguishes all smaller tested representatives. Collision counts are unordered pairs of non-isomorphic representatives, not labeled pairs.

The known 16-vertex rook and Shrikhande graphs both have degree 6 and exactly two common neighbours per vertex pair. Regularity with the same order/degree implies equal 1-WL signatures; exact walk traces through degree 16 agree. The rook graph has eight 4-cliques while Shrikhande has zero, proving non-isomorphism. Thus success up to seven vertices cannot establish a universal fingerprint. Not a new counterexample. See https://mathworld.wolfram.com/ShrikhandeGraph.html and https://arxiv.org/abs/1307.5697.

## GRA-018 — Information theory / Bayesian experimental design

Uniform prior over eight hidden discrete hypotheses. Eleven binary queries: three bits of the hypothesis identifier and eight singleton indicators. Independent binary symmetric observation flips conditional on chosen query; repeated queries allowed, equal cost. Greedy expected information gain I(H;Y|query)=h(sum p(h) P(Y=1|h,query))-h(flip probability), with h binary entropy. Compare random and adaptive selection, each with assumed or oracle-known flip rates. 400 paired seeds with common true hypotheses and query/time random draws, two regimes, four policies, reporting 3/6/12 observations (9,600 checkpoint records; not independent). Matched: all flip rates 0.1. Mismatch: first three rates 0.35, remaining rates 0.1; assumed rates remain 0.1. Known rates are an oracle idealization.

At 12 observations, matched random accuracy 85%, adaptive 96.75%; mismatch random-assumed 67%, adaptive-assumed 61.75%, random-known 74.5%, adaptive-known 92.5%. Adaptive-assumed mismatch mean log loss 1.815 bits vs random-assumed 1.592. The adaptive method can harm when query reliability is misspecified. These results depend on this query set and noise pattern; no dominance claim. Future: sensitivity to model/noise misspecification, estimated reliability from independent calibration, costs and robust/minimax design. Related literature: Huan and Marzouk, https://arxiv.org/abs/1108.4146.

## GRA-019 — Nonlinear dynamics

64 seeds x 3 parameters x 3 initial separations (576 paired trajectories), logistic map x <- r*x*(1-x), 500 iterations. First step with absolute separation >0.01, blank if none. Mean finite-time log absolute derivative over last 400 steps. For r=4 all 64 cases at each epsilon cross, median steps 7,21,34 for eps=1e-4,1e-8,1e-12; exponent ~0.6931, near ln 2. No tested r=2.8 or 3.2 case crosses. Double-precision, finite-time example, not a proof of exact real-number behavior or a physical gravity simulation. Related: https://mathworld.wolfram.com/LogisticMap.html.

## GRA-020 — Computational topology

All 6,212 labeled simplicial complexes with five fixed vertices, arbitrary edges, and arbitrary subsets of triangles whose edges exist (dimension at most two, no tetrahedra). GF(2) boundary ranks by exact bit elimination; beta0=n-rank d1, beta1=E-rank d1-rank d2, beta2=F-rank d2. Euler characteristic identity checked in every case (internal consistency, not independent validation); known triangle boundary/disk and tetrahedral sphere controls. 5,188 complexes have different Betti tuples from their own 1-skeleton. Counts are labeled and not uniformly sampled homotopy types; difference follows from any present triangle giving nonzero boundary rank. A graph alone cannot determine which higher-order interactions are filled unless a construction rule is specified. Related: https://simplicial.readthedocs.io/en/latest/implementation/homology.html.

## GRA-021 — Group actions / symmetry

Exhaustively enumerate 8,184 binary words of length 3 through 12. Canonical representatives under rotation (necklaces) and rotation/reflection (bracelets); verify orbit counts against Burnside fixed-point averages for both actions, computed directly using the same transforms. At n=12, 4,096 words reduce to 352 necklaces or 224 bracelets. Established result, not independent proof by two unrelated implementations. Equivalence depends on whether orientation has physical meaning. Related: https://scicloj.github.io/harmonica/harmonica_book.counting_necklaces.html.

[GRA-025](../identification/) repeated the noisy query comparison. The original accuracy reversal did not hold.
