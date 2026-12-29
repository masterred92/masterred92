# When unanimous predictions are worth testing

GRA-041–043 | [Previous study](../question_discovery/) | [Results](results.csv) | [Plans](plans.csv) | [Sampling](pools.csv)

## GRA-041. Question value depends on the alternative

After seven clean tests (all binary words through length two), each of 26 possible languages of complete deterministic automata with up to two states has a unique signature. If the transcript fits, all further answers are certain under that model. Conventional information gain inside this singleton is identically zero. This is a specific case of unanimity. We examine the value of challenging that certainty using three-state alternatives consistent with the transcript.

**Elementary result.** Suppose every candidate predicts the same bit. Let p be the probability the model class is wrong and r the conditional probability of a contradiction given the class is wrong. With noiseless answers a contradiction has probability pr. Its mutual information with the binary indicator of misspecification is H(pr) - p H(r), where H is binary entropy. This follows by subtracting conditional entropy from response entropy, since in-class answers have entropy zero. Thus a unanimous question can inform model validity without distinguishing any two candidates. Neither p nor r can be inferred from unanimity alone.

For a fixed collection of tests and rival weights, the probability of at least one clean contradiction is weighted set coverage. Adding a question gains only the newly covered weight, which can only decrease as the set grows. For two contradictions this diminishing-returns property fails. A single rival contradicting two distinct questions gives marginal gain zero for the second alone and one after the first. This explains why broad coverage and repeated detection may rank differently. It does not imply a universal winning policy.

## GRA-042. Matched conventional and exploratory designs

Every plan uses one input at each length 3, 4, 5, 6, queried three times with reset. Each answer is the majority vote. This costs 66 units (one plus length per individual query), plus the same 17-unit clean screen. All plans spend the full budget. The input menu contains 120 words. Shortlex ties use the first word.

- first chooses all zeros at each length. random averages independent uniform draws within each length exactly.
- popular takes the largest number of contradicting three-state rivals at each length. cover removes already detected rivals before choosing the next input.
- rare minimizes the contradiction count. alternating maximizes adjacent changes. diverse maximizes minimum Hamming distance to earlier words over their shared prefixes.
- double starts from popular, then cycles through lengths, replacing a word to maximize the number of rivals contradicted twice or more. Ties favor one-hit coverage, then total contradictions, then the current plan. This is local search with no optimality guarantee.

We developed the double strategy after exploratory seeds 41001–41003. Reported evaluation uses fresh base seeds 41111–41113 plus 100 times state count. At each of 4, 5 and 6 states we sampled 4,000 labeled machines per seed with replacement, uniform transitions and uniform acceptance bits, initial state zero. Of 36,000 draws, retain 7,415 that pass the initial screen yet have no equivalent language among any machine with at most three states. Matching signatures were checked by reachable product pairs. Repeats are possible. Rates condition on hard survivors and use draw weighting. Results describe synthetic distributions. There was no preregistration or independent external replication.

| Plan | Clean, one contradiction | Clean, two | 15% flips, two |
|---|---:|---:|---:|
| first |30.40%|25.77%|26.12%|
| random |66.55%|31.40%|35.43%|
| popular |64.50%|46.88%|48.28%|
| cover |69.80%|37.03%|40.21%|
| rare |30.79%|15.68%|18.42%|
| alternating |61.13%|36.31%|38.21%|
| diverse |62.35%|34.30%|36.93%|
| double |69.62%|50.60%|50.96%|

Cover beats popular in all nine clean batches at threshold one and loses in all nine at threshold two. Double ranks first at threshold two in every batch at each tested noise rate. The small clean one-hit gap between cover and double is inconclusive. Cover catches every consistent three-state proxy in the clean one-hit setting, illustrating why evaluating on those proxies alone overstates performance.

## GRA-043. Noise and negative controls

Assume independent flips on audit observations only, with rate e in {0, .05, .15}. A majority vote is wrong with probability u = 3e² - 2e³. For d true contradictory questions the count of contradictory votes is the sum of independent Binomial(d,1-u) and Binomial(4-d,u) variables. We compute tail probabilities and cross-check them by enumerating all 4,096 flip patterns. Every method therefore has the same valid-model false rejection rate at fixed e and threshold. At e=.15 this is 22.17% for one contradiction versus 2.04% for two. Compare policies within a column. Higher noisy rejection can include accidental contradictions. A passed audit cannot establish truth.

**Counterexample to universal superiority.** Flip the proposed language at exactly one uniformly chosen word from the 120-word menu. The resulting language is regular by closure under finite changes. Any four distinct fixed queries catch exactly 4/120 of these clean cases at threshold one and none at threshold two. We checked all 3,120 proposal/exception pairs. Even adaptive selection cannot improve the one-hit probability with four probes, since before the first contradiction it follows the same all-agreement path, covering at most four exception locations. The construction shows why the structure of errors matters.

## Reproduction and priorities

Run 'python audit.py' then 'python check.py' here, with Python 3.12 and the sibling question_discovery/study.py. Standard library only. In results.csv, d0 through d4 give counts by true contradictions (expected counts for random). The valid group measures false rejection. The proxy group is used in design. The single group is the counterexample. The n-prefixed rows are the fresh evaluation. The checker prints pooled percentages and per-batch comparisons.

1. Highest priority, tractable with direct evidence. Compare independent flips with persistent errors shared across repeats at the same false rejection limit. Measure how often the ranking reverses.
2. High impact, moderate tractability. Test genuinely multi-candidate unanimity before identification is complete. Include the opportunity cost of giving up a discriminating question.
3. Broader but weaker evidence. Replicate in other rule families under fresh sampling and an uncertain initial screen. Study when a proxy distribution predicts useful audits.

All mathematical arguments here are self-contained. No historical novelty claim. The project builds on the bounded-state and active-learning references in the preceding study.
