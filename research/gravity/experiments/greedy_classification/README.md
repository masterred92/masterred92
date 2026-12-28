# GRA-030–032 — Complete classification, bounded lookahead, and product systems

Research date 2026-12-28 (client local date). Builds on GRA-029. Exact mathematical arguments plus two computational enumeration implementations. Originality not established; external proof review and prior-art search remain necessary.

## Model and reproduction

Finite separating libraries of noiseless binary tests, each with equal unit cost. Exact identification, worst-case tree depth. Greedy chooses a maximum smaller-branch size; best- and worst-tie policies distinguish the minimum and maximum depth over greedy trees. Equivalence permits row/object relabeling, column/question permutations and independent column complements. See sibling minimal_greedy for minimality proof.

    python classify.py
    g++ -O3 -std=c++17 exhaustive.cpp -o exhaustive
    ./exhaustive
    python product.py
    python -m unittest -v

Python standard library only; C++17 compiler for independent exhaustive audit. Four classification tests plus a product test. All tables are committed; executables are not.

## GRA-030: complete classification

**Proposition (novelty unestablished).** Every strict greedy trap with the minimal eight objects and five distinct tests is equivalent to exactly one of the two row sets below, encoding a binary answer vector as an integer (coordinates 0..4):

- A: (0,1,2,4,8,17,18,20)
- B: (0,1,2,4,8,17,18,28)

Both have optimal worst depth 4, greedy depth 5 regardless of tie choices.

### Combinatorial proof

Let m be the maximum smaller branch size on the full eight-object set. GRA-029 proves that no strict trap exists if m<=2 or m=4; hence m=3. A depth-three tree for eight objects requires a balanced 4/4 root, which is unavailable, so O>=4. A greedy root splits 3/5 and any separating greedy tree on the five-side uses at most four more questions, so G<=5. Strict failure therefore means O=4 and G=5.

Choose any greedy root q, orient it to be one on its three-object side, and call the other five objects the base side. If any remaining test split the base side 2/3, the greedy continuation on that side would need at most three additional tests (the child subsets have sizes 2 and 3). The three-side also needs at most two additional tests. That would construct a greedy depth-four tree, a contradiction. Thus every remaining test on the five-side is constant or singleton/complement-singleton. Orient each to be constant zero or isolate one object with a one. Four tests must separate five objects there, so all four must isolate distinct singletons, leaving exactly one all-zero base row. Relabel the four coordinates so the base rows are 0,1,2,4,8 (q is bit 4). The three upper rows are 16+u,16+v,16+w for distinct four-bit words.

None of u,v,w can be zero: otherwise identifying the all-zero base row must ask all five questions, as each of its five one-coordinate neighbors exists. That would imply O>=5, a contradiction.

Let c_j count upper rows with a one in coordinate j. A non-q column contains one base one and c_j upper ones. c_j=3 would produce a 4/4 split, impossible since m=3. Suppose c_j=2. Then that coordinate is another greedy root: its five-side contains four base rows (zero and three unit vectors) and the remaining upper row R with coordinate j zero. On this five-side each of the other three base coordinates has one base one, and if R has a one in any of them it gives a 2/3 split. As shown above such a split would let a greedy continuation achieve depth four globally. Therefore R must be zero in all other base coordinates too, implying R=16, the already forbidden zero upper word. Contradiction. Consequently each c_j<=1.

The three upper words are thus distinct nonempty disjoint subsets of four coordinates. Their support sizes must be (1,1,1) or (1,1,2), up to coordinate permutations. These yield precisely A and B. They are inequivalent: sorted minority sizes are (1,2,2,2,3) and (2,2,2,2,3), respectively, an invariant under the allowed transformations.

Finally, both actually are strict traps. Their sole 3/5 split is q; the five-side is the base singleton family and requires four more questions. Both admit depth-four trees, represented as (coordinate, yes subtree, no subtree) with leaves encoded by answer-vector integer:

    A: (0,(4,17,1),(1,(4,18,2),(2,(4,20,4),(3,8,0))))
    B: (0,(4,17,1),(1,(4,18,2),(2,(3,28,4),(3,8,0))))

No 4/4 split, so depth three is impossible. End of proof.

### Exact counts and computational cross-check

Normal form search considers all C(16,3)=560 triples, including those violating the structural requirements. Exact depth recurrence classifies 10 strict forms, four of A and six of B. These counts also follow from choosing three of four singletons (4 choices) or choosing the doubleton (6 choices). Column q is unique greedy root in each strict form; choose its label in five ways and its orientation in two ways, then orient the four base columns independently (16 ways). This gives 640 distinct row sets for A and 960 for B in the entire 5-cube. Each class is closed under all binary translations; exactly 8/32 of its row sets contain 0, by transitive incidence counting. Thus 160 and 240 normalized sets, 400 total. These are unweighted answer-vector sets, not counts of all labeled object matrices or independent evidence.

Independent C++ search enumerates all C(31,7)=2,629,575 eight-row sets containing 0, tests each for necessary m=3 and no 2/3 split in any greedy five-side (2,800 candidates), then tests unrestricted depth-four feasibility recursively (without the Python depth solver). Exactly 400 strict traps. Canonicalization in Python confirms class counts 160/240. Canonical form is lex minimum sorted row tuple over all column permutations and translations bringing an actual row to zero; a global lex minimum must contain zero since such a translation is always possible. The normal-form proof and independent enumeration establish completeness within the specified model.

## GRA-031: truncated minimax lookahead certificate

Let O(S) be true optimal depth on a separating candidate set S. Define B_0(S)=ceil(log2 |S|), B_h(S)=1+min_q max(B_{h-1}(S_yes),B_{h-1}(S_no)) for h>=1 and |S|>1, and B_h(singleton)=0. Only nontrivial splits permitted. B_h is an admissible lower bound (relax the residual tree to its leaf count after h planned questions). At each step choose a root minimizing the h-horizon estimated depth, breaking bound ties by immediate balance (then arbitrary remaining ties). h=0 in the code denotes ordinary balanced greedy, not a root computed from B_0.

**Exactness certificate:** If B_h(S)<=h+1, then B_h(S)=O(S). Proof: the minimizing truncated tree either identifies each leaf earlier or reaches remaining subsets exactly at depth h. For each unresolved depth-h leaf, h+ceil(log2 |S_leaf|)<=h+1, so it has at most two objects. Any separating binary test can distinguish the remaining pair in one question (some test must do so). Extend the minimizing truncated tree with at most one extra test at each such leaf; its depth is at most B_h. Together with admissibility this proves equality. In particular, whenever O<=h+1, B_h=O and for h>=1 any minimizing root is genuinely optimal: each child has B_{h-1}<=B_h-1<=h and hence exact by the certificate. Receding fixed-horizon root selection stays optimal by induction as O decreases on each child. No guarantee if O>h+1.

For both minimal classes, the exact receding policy depths for h=0,1,2,3,4 are 5,5,5,4,4 respectively regardless of residual tie choice under the specified immediate-balance tiebreak (h<=2 may behave differently if that tie rule is removed). Three-step lookahead suffices by the general certificate because O=4. Two-step bounds do not distinguish the best roots from the uniquely most balanced one in either example (their estimated root cost is four); immediate-balance tie-break makes it fail. This is a bounded-horizon optimization result, not a novel claim about search heuristics generally.

## GRA-032: additive gaps under independent product libraries

Consider a Cartesian product of separating finite object sets. Each permitted test acts on exactly one factor, never on a combination. After any observations, survivors remain a Cartesian product of local subsets. Let O_i, G_i, W_i denote the local optimal, best-greedy, worst-greedy depths. The corresponding global depths equal the sums of local depths.

Proof by induction on the total number of surviving candidates (or sum of factor sizes). Every global question changes one factor. For unrestricted selection, 1+max child sum equals the sum of other factor depths plus 1+max local child depth; minimizing over any factor and its local tests yields exactly sum O_i, by the local Bellman recurrence. For greedy selection the global smaller branch size is the local smaller branch size multiplied by the product of the other factor sizes. Thus any globally balanced-maximizing question must be locally balanced-maximizing in its factor, and every local balanced-maximizer of any globally eligible factor is also globally eligible. Within an eligible factor the local min over greedy splits (for G) or max (for W) therefore gives exactly its local G_i or W_i after adding the other factors' unchanged depths, and minimizing/maximizing over eligible factors does not change that sum. Base case all singleton gives zero. End of proof.

Taking k copies of either A or B gives 8^k objects and 5k coordinate-only questions; optimal depth 4k, every balanced greedy policy worst depth at least 5k and at most 5k. This is an explicit family with additive gap k and ratio 5/4, not a claim that this ratio is maximal (larger known approximation gaps may exist). Independent factor-state recurrence verifies k=1,2,3 including mixed types, up to 512 objects and 15 questions. Product proof is limited to libraries that do not include cross-factor tests.

## Prior art, evidence, and next steps

- Nowak, The Geometry of Generalized Binary Search, https://arxiv.org/abs/0910.4397 (greedy search, structural conditions, approximation literature).
- Garey and Graham, Performance bounds on the splitting algorithm for binary testing, https://fanchung.ucsd.edu/ron/papers/74_03_splitting.pdf (expected cost).
- Lookahead and Pathology in Decision Tree Induction, https://ijcai.org/proceedings/1995/133 (related lookahead studies; different objectives/data models).

The exact minimal classes and limited lemmas were derived here and verified internally with code and elementary arguments. They may be known or implicit in existing work. No claim of priority or external independent replication. Separate future problem: allow selected cross-factor questions and quantify how many are necessary to reduce the additive greedy gap; also search for larger gap per question and earlier structural characterizations. Check literature first, then attempt proof or explicit counterexample.
