# How much can one observation lose to another?

Version 0.1.0 · 21 December 2026 · Bounded derivation

## Question

A designer must choose between two deterministic records A and B before knowing which population will use the classifier. Once the population is known, each classifier may use its own best rule. How much extra probability of error could A cost, compared with B?

Take a nonempty finite state space, a fixed target label Y for each state and zero–one loss. For a probability distribution p on states let R(A,p) be the smallest error achievable from A. Ties can be broken arbitrarily. The prior is shared between the two rules and may assign zero mass to some states.

## A matching gives the exact answer

For each value a of A, draw a bipartite graph. Its left vertices are the B readings within that cell, its right vertices the target labels. Join b to y if a state in the cell gives both. A matching is a set of edges with no shared endpoints. Let K be the largest matching size attained in any one cell.

**The maximum of R(A,p) − R(B,p) over p is 1 − 1/K.**

Fix a best B rule. In any A cell consider just the states on which that rule is correct. Choose one such state for each distinct correct label. Their B readings must be different because the rule assigns a single label to each reading. These representatives form a matching. Consequently the correct mass in this cell is spread over at most K labels. A can capture at least a fraction 1/K of it by guessing the label of greatest correct mass there, with an arbitrary guess if the mass is zero.

Summing gives accuracy(A) ≥ accuracy(B)/K. The difference in accuracies is at most (1 − 1/K) accuracy(B) ≤ 1 − 1/K. Conversely put equal mass on one witness state per edge of a largest matching in one cell. B identifies each label perfectly. A sees one reading and succeeds with probability 1/K.

## Check by hand

Use four states in the order 00, 01, 10, 11. Take the number of ones as the target. A records parity and B records the first bit. In the even cell the edges are (0,0) and (1,2). In the odd cell both edges end at label 1. Hence K = 2. Giving equal mass to 00 and 11 makes A lose half a point. Reversing the comparison also gives K = 2, witnessed by 00 and 01. Under the uniform distribution parity wins, with error 1/4 against 1/2. That preference cannot be guaranteed across populations.

One opposite-label pair merged by A and separated by B detects positive regret. To see why pairs alone miss the magnitude, take three states with constant A and three distinct readings of B, each naming a different target. The gap reaches 2/3 even though every two-state restriction gives at most 1/2.

For a stopping decision let B be the full available observation history and A a prefix. The gap is zero exactly when every A cell with several labels has only one B reading. Indeed two distinct labels and two distinct readings in a cell force two disjoint edges. A pure cell can split harmlessly. A mixed cell may also remain hopeless under both records. Zero value from waiting need not mean the answer is known.

## Evidence and limits

This is a fixed-target comparison. [Rauh et al., Coarse-graining and the Blackwell order, v3](https://arxiv.org/abs/1701.07602v3) discuss comparison across decision problems. That broader order is background. The argument above uses only direct counting. It does not cover noisy channels as given, unknown-prior training, restricted populations, differing acquisition costs or general losses. Taking the worst difference under a shared prior differs from subtracting two separately maximised risks.

## Provenance and review

Richard George Davis research programme. AI-assisted mathematical development and exposition on 21 December 2026 (SAST). An independent AI derivation supplied the matching argument and a separate AI check derived the binary zero-gap criterion and reviewed the multi-label proof and examples. The examples can be verified by the counts above. No human specialist review or field priority is claimed. All examples and exposition were prepared for this record. No third-party data or code are included and no open licence is granted.

Initial version. Cite the repository commit and this path. Report corrections through the repository issue tracker.

RGD.cx companion article: https://rgd.cx/articles/how-much-can-one-observation-lose-to-another . The article explains this bounded result; deployment is pending.
