# GRA-029 — Minimal strict greedy counterexample

2026-12-28. A finite combinatorial result with a proof and an explicit independently verified witness. **Novelty not established; independent mathematical review requested.**

## Statement

Let H be a finite set of n objects and Q a separating library of noiseless binary tests (each test is a subset of H, with membership yielding yes). Tests cost one and are available on every branch; identification is exact, with worst-case number of questions as the objective. Remove constants and merge complementary tests. At candidate subset S, a greedy policy selects any test maximizing its smaller branch size. Let O be unrestricted minimum worst-case depth; let G be minimum worst-case depth over greedy policies, allowing ties to be chosen optimally at every node. A strict trap means G>O, not merely that one bad tie choice fails.

**Proposition:** the smallest n admitting a strict trap is 8. Among n=8 strict traps, the smallest number of distinct nonconstant tests (up to complement) is 5.

This is not a statement about the mean depth, weighted priors, errors, or bad tie choices. In particular the earlier GRA-026 six-object tie-dependent failures are consistent with it.

## Proof of lower bound

For nonempty S define m(S) as the largest smaller branch size across available splits; m=0 for singleton. Every separating library induces a separating library on each subset. Any nontrivial split eliminates at least one candidate, hence any separating decision tree without redundant questions has depth at most |S|-1. A depth-d binary decision tree has at most 2^d leaves.

### Lemma: libraries with m(H)<=2 admit an optimal greedy tree, for any n.

Proof by induction on n. n=1 is immediate. If m=1, all splits are singleton versus the rest, so every policy must use n-1 in the worst case. Suppose m=2. Take an optimal tree with no redundant questions. If it has only singleton splits, its depth is n-1, which bounds any greedy tree above, proving equality.

Otherwise follow the unique large branch through the initial chain of singleton splits until the first node q splitting its remaining candidates into two groups of size at least two. Let l be the number of preceding singleton splits. Each earlier singleton split has exactly one singleton leaf (if both children are singleton, the tree has no later nonsingleton split). Since q splits its local subset into two groups each of size at least two, its global smaller branch is at least two, and by m=2 exactly two. Thus q is greedy at the original root.

Promote q to the root and on each answer restrict the original optimal tree to candidates consistent with that answer, pruning nodes with a constant answer. Every original path reaching q loses its question at that original node and gains it at the root, so length does not increase. Every path ending before q was a singleton leaf of depth at most l, and gains at most one question; l+1 is no larger than the original worst depth (the original path to q already used l+1 questions). The promoted tree therefore has depth no greater than the original optimum. Both child libraries still have m<=2: intersection with a subset cannot increase the smaller of the two global branch sizes. By the induction hypothesis replace each child tree by an optimal greedy child tree without increasing depth. This yields a globally optimal greedy tree, proving the lemma.

### n<=7

For n<=5 every library has m<=2, handled by the lemma. For n=6 or 7 with m<=2 the lemma again applies. Otherwise m=3. At n=6 a greedy root splits 3/3; child trees require at most two more tests, attaining the leaf lower bound O>=3. At n=7 a greedy root splits 3/4, so every greedy tree has depth at most four. If O>=4, equality follows. If O=3, an optimal root must split 3/4 because both children can have at most four leaves at depth two. Hence it is greedy, and its child subsets have at most four objects, so by the lemma their optimal trees can be chosen greedy. Therefore G=O in every case for n<=7.

### n=8 with at most four questions

Every nonconstant-on-current-subset test becomes constant after it is asked on a path, so a greedy tree uses at most |Q| questions on a path. If m<=2 use the lemma. If m=3, no 4/4 root exists and identifying eight leaves in depth three would require exactly that split; hence O>=4. With |Q|<=4, G<=4, so G=O. If m=4, the greedy root splits 4/4 and every greedy tree needs at most four questions. If O>=4 equality follows; if O=3, its root must be a 4/4 split, with children of four objects optimally solvable by greedy per lemma. Therefore strict failure for n=8 needs at least five distinct tests.

## Explicit eight-object, five-test witness

H={0,1,2,3,4,5,6,7}. Yes sets (decimal masks label tests):
- 22: {1,2,4}
- 24: {3,4}
- 48: {4,5}
- 66: {1,6}
- 123: {0,1,3,4,5,6}

Unique most-balanced question 22 splits 3/5. On the five-object no branch {0,3,5,6,7}, every nonconstant available test splits 1/4 (possibly complement). Restricting further preserves the singleton/complement-singleton property; four more questions necessary on the worst path. Five suffice overall since the other branch has only three candidates. Thus G=5 independently of ties.

The explicit tree below, represented as (question, yes subtree, no subtree), has depth four:

    (24,
      (22,4,3),
      (66,
        (22,1,6),
        (123,(48,5,0),(22,2,7))))

For each of eight objects, verify.py checks that this tree returns that object's label at depth at most four and that all eight full signatures are different. No 4/4 split exists, ruling out depth three by the leaf bound. Thus O=4. This attains both lower bounds. End of proof.

## Reproduction

    python verify.py
    python -m unittest -v
    python search.py

The first script writes witness.csv and also checks optimal/best-greedy/worst-greedy depths using an independent set-based recurrence. Three unit tests passed, including 1,200 seeded small-libraries checks of the lemma (not its proof) and proper subsets of the particular witness. search.py reproduces the exploratory targeted search using the previous sibling question_selection/studies.py engine: seed 29300+n, 12,000 attempts for each n and max smaller branch m, n=6..8, query library size 3..14. For n=8,m=3 the first strict trap occurred at attempt 3736, masks (4,22,24,48,66,109,123,125). The compact witness was obtained by enumerating subsets of that library, retaining (22,24,48,66,123). The proof, not the sampled search, establishes minimality.

## Prior art and status

Generalized binary search and suboptimality are well-established; e.g. Nowak, The Geometry of Generalized Binary Search, https://arxiv.org/abs/0910.4397; Garey and Graham, Performance bounds on the splitting algorithm for binary testing, https://fanchung.ucsd.edu/ron/papers/74_03_splitting.pdf (addresses expected-cost bounds); Golovin and Krause, Adaptive Submodularity, https://arxiv.org/abs/1003.3967 (related guarantees). Targeted searches did not locate the precise minimality proposition, but absence from search results is not originality evidence. It may be known, implicit, or independently derived before. Request external review of proof and prior art before claiming novelty.

Next: characterize all minimal traps up to relabeling; determine minimal sizes for larger additive gaps; investigate whether bounded lookahead resolves these traps. These are candidate research directions, not verified open problems.
