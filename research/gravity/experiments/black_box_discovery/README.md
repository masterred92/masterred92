# Black-box discovery: exact identification, falsification and noisy evidence

GRA-033–036, exploratory batch, 2026-12-28. Synthetic resettable deterministic automata, not evidence for a new physical law or a universal discovery method. Novelty is unestablished. The goal is to test methods with ground truth and make the limits of an inference explicit.

## Model and questions

A complete binary-input DFA has a fixed initial state 0, two outgoing transitions per state, and one binary acceptance flag per state. A query resets to 0, applies a finite input word, and returns the final acceptance bit. An unknown language is the set of accepted words. Different transition diagrams can realize the same language: identification of observable behavior is not identification of the underlying physical implementation.

Priorities (qualitative, not measured scores): (1) detect misspecification (high impact, high tractability, strong exact evidence); (2) measurement-efficient identification (high/high/strong); (3) calibrated inference under noise (high/medium/moderate synthetic evidence); (4) extend to unknown state counts and costs (high/medium/limited evidence). The batch connects to GRA-022–032 and the earlier extrapolation and calibration failures.

### GRA-033 — Exhaustive behavior catalog and sharp horizon

Enumerate all labeled automata with 1–3 states (initial state fixed): 2 + 64 + 5,832 = 5,898. Compute exact acceptance signatures on all 31 words of length 0–4. There are 1,054 distinct languages (26 for up to two states). Distinct signatures imply different languages; independently check every raw automaton against its representative by product-graph BFS, which explores reachable state pairs and returns a shortest distinguishing word or certifies equivalence.

**Established finite-state argument (self-contained proof):** for two DFAs with n and m states form their disjoint union. Partition states by acceptance; refine by the pair of successor blocks. At step k two states share a block iff every word of length at most k has identical acceptance from them (induction on k). Once a refinement is unchanged all subsequent refinements are unchanged. If both acceptance values occur, there are initially two blocks, at most n+m blocks, and each nonstationary refinement increases the count. Thus after n+m-2 steps the partition is stable or discrete; if only one acceptance value occurs all states are equivalent. Consequently inequivalent initial states are distinguished by some word of length at most n+m-2. This proves the horizon 4 for two <=3-state candidates, 5 for a <=3 versus <=4-state candidate. The bound is not an upper bound without a state-count assumption.

**Exact benchmark observation:** horizons 0,1,2,3,4 produce 2,8,116,690,1054 groups, with 277202,68932,6820,580,0 colliding unordered pairs of distinct languages. A sharp 3-vs-3 witness: transitions (1,1,2,0,2,2) and (1,1,2,0,0,2), each accepting only state 1 (bitmask 2), transition array indexed by 2*state+input. Product BFS returns 0000; all words through length 3 agree. Thus the bound cannot be shortened globally at this order. Other exact witnesses are recorded, but novelty is not asserted.

### GRA-034 — Measurement-efficient discovery

All 1,054 languages as targets, equal prior over languages (not raw implementations); all queries are the 31 words through length 4. Stop at a singleton. Four strategies: shortlex; random permutation (five fixed seeds per target); adaptive maximizing 2a(N-a) with a=number answering 1, N=current candidates (equivalent to balanced splitting); cost-aware maximizing 2a(N-a)/(1+word length). Both adaptive strategies prefer shorter then lexicographically earlier words when scores tie. Cost is one reset/measurement plus one per input symbol, a chosen proxy rather than runtime.

8,432 runs. Greedy worst-case 11 is exactly optimal: a binary decision tree of depth 10 has at most 1,024 leaves, less than 1,054. Exhaustive simulation of the deterministic greedy policy for every target supplies the upper bound. This is a bounded computational certificate, not a guarantee of globally optimal greedy splitting (GRA-029–032 already refute this). Cost-aware cuts mean cost from 34.8501 to 31.3966 but raises worst-case query count from 11 to 12. For <=2 states with words through length 2, exact subset minimax verifies worst query and cost optima 5 and 11, both reached by both greedy variants. No claim about cost optimality at order 3 or alternative cost models.

### GRA-035 — Open-world falsification

Draw 3,000 labeled four-state machines with replacement from a seeded uniform transition/acceptance generator; 2,047 have language equivalent to a <=3-state candidate, 953 do not. Test three schemes: early greedy singleton, full length<=4 signature, full length<=5 agreement with the length<=4 candidate. Independent product BFS checks truth (a candidate equivalent to the target necessarily matches the full <=4 signature). The last scheme detects all 953 out-of-class draws and accepts all 2,047 in-class draws. Early greedy falsely accepts all 953, full <=4 falsely accepts 86. Counts are sampled raw-machine draws, not unique languages or estimates for arbitrary real systems.

**Proof of forced acceptance:** any finite candidate set with separating tests admits a split with both children nonempty whenever its size exceeds one. A policy that exclusively chooses such splits always preserves a nonempty candidate set on either answer, reducing its size strictly. Stopping at a singleton produces a candidate for every consistent or inconsistent oracle response sequence, even when the true system is outside the class. The failure is structural; no amount of better split ranking fixes it. Validation requires tests that can contradict the remaining hypothesis (including constant-on-version-space queries). Important distinction: one surviving hypothesis means uniqueness conditional on the class, not evidence that the class is correct.

**Unbounded impossibility:** for any finite adaptive transcript of a deterministic reset-word query learner (including a fixed random seed), choose an unqueried word w. If the candidate language is regular, its symmetric difference with the singleton {w} is regular (construct product with a DFA for the singleton, XOR acceptance). It has the same answers on the transcript and differs on w. By induction the same adaptive query sequence and same transcript result. Hence finite tests alone cannot guarantee equivalence over all regular languages for arbitrary targets. The argument does not exclude probabilistic guarantees with specified distributions, complexity restrictions, or an actual equivalence oracle. A concrete negative control: empty language versus acceptance of exactly 00000 agrees on all 31 words of length <=4.

### GRA-036 — Noisy inference and overconfidence

600 seeded targets (300 per true independent flip probability .05 and .15), uniform over the 1,054 languages, repeated across three policies. Same target and flip sequence across policies; 16 and 32 observation checkpoints. Random chooses words uniformly with replacement; adaptive chooses posterior predictive mass closest to 1/2 (maximal per-query information for a matched symmetric binary channel). Matched Bayesian likelihood uses the true flip rate; mismatch assumes .01. Uniform prior, MAP point prediction, acceptance when posterior MAP >=.95. No oracle used to select queries apart from observed noisy answers. 3,600 checkpoint rows, 1,800 trajectories. Same observation budgets, not exact equal symbol cost. NumPy float64, numerical near-ties may depend on platform.

At true flip .15 and 32 observations, matched adaptive accuracy 254/300, random 149/300, mismatch 253/300; matched accepted 181 with 0 errors, mismatch accepted 271 with 24 errors (8.86%). At 16, mismatch accepts 144 with 57 errors (39.58%). Matched accepts only two with zero errors at 16; abstention trades coverage for risk. These counts do not imply perfect calibration or zero population error. Accuracy alone conceals risk; log loss also worsens on mismatch. This is a synthetic replication of the broader noise-mismatch lesson, not a novel theorem.

## Reproduction
Python 3.12 tested; NumPy 2.3.5 used for stress.py only.
```sh
python benchmark.py
OPENBLAS_NUM_THREADS=1 python stress.py
python -m unittest -v
```
Six controls include the sharp-horizon witness, product equivalence check, exact small minimax, full-catalog greedy optimality, and open-world negative control. Scripts write the full run CSVs locally; checked-in compact summaries and witnesses are sufficient to verify expected outputs. No claims of external replication, preregistration, or formal proof assistant verification. All benchmark design and analysis were AI-assisted; methods and results should be externally audited.

## References and extensions

- Dana Angluin, Learning regular sets from queries and counterexamples, Information and Computation 75(2), 1987, DOI: [10.1016/0890-5401(87)90052-6](https://doi.org/10.1016/0890-5401%2887%2990052-6). L* assumes membership and equivalence/counterexample queries; our bounded membership-only catalog is not L* and is not a scalable substitute.
- Dana Angluin, Queries and Concept Learning, Machine Learning 2, 1988, DOI: [10.1007/BF00116828](https://doi.org/10.1007/BF00116828).
- [REA Lab](https://github.com/pablodiazjorge/rea-lab) — benchmarking inspiration, not a mathematical comparator. No REA software executed.

Highest-value next experiment: design an equal-symbol-budget joint identification/falsification policy, with a candidate class and a declared larger adversarial audit class. Compare adaptive-only, fixed audit reservation, and joint selection against an exact small minimax Pareto frontier; vary misspecification prior, noise and audit horizon. Test whether the policy can keep coverage while reducing false acceptance on held-out larger models. Reject any universal claim on unrestricted state counts (impossibility above). Then compare against a genuine active automata learning baseline with equivalence oracle costs explicitly accounted for.
