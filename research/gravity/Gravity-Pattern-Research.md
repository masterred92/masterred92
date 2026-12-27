# Gravity — Pattern Discovery Research Charter
Version 0.1 | 2026-12-27

## Mission
Master patterns using mathematics. Discover, classify, explain, predict, transfer, and test recurring structures across abstract mathematics and empirical systems. Mathematical discovery, not merely mathematical literacy, is the target.

A pattern is a specified relationship, regularity, invariant, transformation, or distribution defined relative to an explicit representation and class of alternatives. Apparent regularity is not evidence of universal truth or causal mechanism.

## Knowledge map
Use MSC2020 as the field index. The following inventory covers all 63 top-level subject codes; labels are abbreviated and grouped by Gravity's own research themes, not official supercategories. The complete subfield taxonomy remains to be incorporated. Source: https://msc2020.org/MSC_2020.pdf (first page).
- Meta and history: 00 general mathematics; 01 history; 97 education.
- Foundations: 03 logic and foundations.
- Discrete and arithmetic: 05 combinatorics; 06 orders and lattices; 11 number theory; 39 recurrence and functional equations; 40 series and summation.
- Algebra: 08 universal algebra; 12 fields and polynomials; 13 commutative algebra; 14 algebraic geometry; 15 matrix and multilinear methods; 16 associative algebra; 17 nonassociative algebra; 18 categories and homology; 19 K-theory; 20 groups; 22 Lie and topological groups.
- Analysis: 26 real analysis; 28 measure and integration; 30 one complex variable; 31 potentials; 32 several complex variables; 33 special functions; 41 approximation; 42 Euclidean harmonic methods; 43 abstract harmonic methods; 44 transforms; 45 integral equations; 46 functional analysis; 47 operators.
- Dynamics: 34 ordinary differential equations; 35 partial differential equations; 37 dynamical systems and ergodic methods; 49 variational methods and optimization; 93 control and systems.
- Space and topology: 51 geometry; 52 convex and discrete geometry; 53 differential geometry; 54 topology; 55 algebraic topology; 57 manifolds and cell complexes; 58 analysis on manifolds.
- Probability and computation: 60 probability and stochastic processes; 62 statistics; 65 numerical analysis; 68 computer science; 94 information and communication.
- Applied mathematics: 70 particle mechanics; 74 solid mechanics; 76 fluids; 78 optics and electromagnetism; 80 heat and thermodynamics; 81 quantum theory; 82 statistical mechanics; 83 relativity and gravity; 85 astronomy; 86 geophysics; 90 operations research; 91 games, economics, social science; 92 biology and natural science.

## Foundational lenses
Classical axiomatic mathematics, constructive and intuitionistic mathematics, predicative approaches, type theory, categorical structural methods, finitist approaches and philosophical schools (logicism, formalism, Platonism, structuralism). These are overlapping philosophical and technical axes, not mutually exclusive branches. Record assumptions and compare which results survive changing foundations. Source: https://plato.stanford.edu/entries/philosophy-mathematics/

## Pattern ontology
| Pattern family | Mathematical instruments | Disproof / validation |
|---|---|---|
| Repetition and periodicity | Fourier transforms, autocorrelation, modular arithmetic | Phase-randomized and shuffled controls |
| Recurrence and growth | Recurrences, generating functions, difference equations | Held-out terms, exact proof when possible |
| Symmetry and invariance | Group actions, equivariance, invariant theory | Transform inputs; verify invariance or quantify error |
| Shape and connectivity | Differential geometry, graphs, persistent homology | Perturbations, null geometries, topology counterexamples |
| Scaling and self-similarity | Renormalization, fractal dimension, scaling laws | Compare alternative distributions and finite-size effects |
| Nonlinear evolution | Dynamical systems, Lyapunov exponents, bifurcations | Sensitivity, numerical convergence, baseline models |
| Statistical dependence | Probability, mutual information, Bayesian inference | Held-out samples, surrogate tests, multiple-testing correction |
| Compression and generation | Coding theory, algorithmic information, symbolic regression | Minimum description length or predictive performance versus baselines |
| Spatial/temporal networks | Graph theory, spectral methods, stochastic networks | Degree-preserving randomization and independent data |
| Conservation and constraints | Variational methods, symmetry, optimization | Verify assumptions, equations, boundary cases |

## Discovery loop
1. Specify the object, representation, allowed transformations, observation, and scope.
2. Generate candidate patterns; keep exploration separate from confirmation.
3. Establish null models, baselines, error metrics, and stopping rules.
4. Test out-of-sample; account for selection and multiple tests.
5. Search for counterexamples and equivalent formulations.
6. Search literature and databases by MSC code, terminology, equations, citations, and sequence.
7. Transfer across representations only via explicit mapping; identify what is preserved and what is not.
8. For pure math, prove the quantified claim and specify axioms. For empirical claims, replicate and state uncertainty. Use formal proof checking when practical.
9. Log results, code, datasets, failures, exclusions, negative findings, and novelty status.

## Opportunity screening
Opportunities: absent or weak cross-field transfer, unresolved conjectures, inconsistent definitions, unexplored boundary conditions, empirical invariants without explanation, failed historical approaches with changed computational feasibility. No gap is confirmed by low citation counts alone.
Score candidate projects from 0–3 on tractability, falsifiability, evidence access, cross-field relevance, and novelty after prior-art screening. Use scores as transparent triage only; never infer novelty from score.
Start with recurrence and sequence detection; graph invariants and counterexamples; symmetry recovery; information preservation under transformations; nonlinear dynamics and model discovery. Then test links to physical gravity using independent observations and established physics as baselines.

## Calibration experiment (completed)
Enumerated all 2^15 = 32,768 simple labeled undirected graphs on six vertices. Of these 26,704 were connected. Grouped connected graphs by sorted degree multiset and triangle count: 94 groups. In 2,880 cases diameter differed from the first encountered representative of that group (order-dependent statistic, not a count of distinct graph isomorphism types).
Witness: both graphs have degrees (1,1,2,2,3,3) and no triangles, but one diameter is 4 and one is 3.
A edges: 02,03,05,12,13,14.
B edges: 01,03,05,12,14,23.
This disproves the specific universal hypothesis that degree multiset and triangle count determine diameter. It is a deliberately simple verification benchmark, NOT a claimed novel result. Finite exhaustive enumeration proves only the formally defined finite search claim; a single exact counterexample suffices to refute the universal hypothesis. Script provided separately.

## Evidence status
- Established: known result supported by a reliable reference or proof.
- Computational: directly reproducible, explicitly bounded experiment.
- Conjecture: precisely formulated but unproven mathematical claim.
- Empirical: supported by observations under specified methods and uncertainty.
- Refuted: counterexample or contradiction for stated claim.
- Unscreened: no novelty or full literature review yet.

## Research infrastructure
- MSC2020: https://msc2020.org/
- Literature review: https://zbmath.org/ (open data and review index), https://arxiv.org/ (preprints; not proof of peer review).
- Integer sequences: https://oeis.org/
- Formal mathematical verification: https://mathlib.org/
- Philosophy and foundations: https://plato.stanford.edu/entries/philosophy-mathematics/
- Structuralism: https://plato.stanford.edu/entries/structuralism-mathematics/

## Scope and limitations
This is a seed atlas, not mastery of all mathematics, full indexing of all subdisciplines, or a verified list of missed discoveries. It does not modify the underlying AI model. Mathematical and empirical discovery require different standards. Novelty requires substantial prior-art investigation and independent review.
