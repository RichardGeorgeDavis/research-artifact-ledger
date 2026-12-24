# When can a different record improve a decision?

Version 0.1.0 · 24 December 2026 · Bounded mathematical derivation and finite verification

## A correction task

Three cases each admit two of three repairs. In case 1 either b or c works, in case 2 either a or c works, and in case 3 either a or b works. A short record A looks the same in all cases. A second record B tells us only whether this is case 3.

B can solve every case. Choose c for the first two and a for the third. Under equal probabilities, A fails one time in three even with its best rule. Yet on **any two cases** A can choose a common repair and match B perfectly. A search restricted to pairs would miss the loss.

How much can using A instead of B cost when neither record need identify the right repair? The answer depends on which cases one consistent rule on B can solve together.

## Model

Take a finite nonempty set of states, two deterministic records A and B, and a common finite action set. Each state x has a nonempty set G(x) of acceptable actions. A rule sees its own record and chooses one action. Failure costs one and success costs zero. For a shared prior p, let R(A,p) be the minimum expected failure using A. Each rule knows p. Deterministic rules suffice because mixing cannot improve on the best action at a reading.

We seek the largest value of R(A,p) − R(B,p) over all priors, including priors with zero masses. The direction matters. No refinement relation is assumed.

## The calculation

Choose an A reading u and one rule g assigning an action to each B reading. Keep just the states in that A cell for which g(B(x)) belongs to G(x). Skip empty selections.

Give each kept state a nonnegative weight. For each action, the total weight of kept states accepting it must be at most one. Maximise the sum of weights, then maximise over u and g. Call the final value K. This is a finite search over rules and fractional packing problems. At least one state can be kept with weight one, and every individual weight is bounded by one.

**The largest excess failure probability is 1 − 1/K. A maximising prior can be supported in one A cell, with B correct on every state of positive probability.**

Fix any prior and a best B rule g. In each A cell let m be the largest mass of kept states accepting a single common action. When m is positive, dividing the prior masses of the kept states by m gives feasible weights. Hence the kept mass in the cell is at most K times m. If m is zero the kept mass is zero, since every kept state has an acceptable action. A can capture at least m in each cell, even if its best choice also succeeds on discarded states.

Write S for the total success of B. Summing over cells shows A can attain at least S/K. The excess failure is therefore at most S(1 − 1/K), which is at most 1 − 1/K.

Conversely, take a maximising cell, rule and weights. Divide the weights by K and give all other states zero probability. B succeeds everywhere on this support. A sees one reading and no action succeeds with probability greater than 1/K. This attains the bound.

## What the formula unifies

- **One acceptable answer per state.** In a fixed A cell, each B reading can supply at most one correct label for a chosen rule. Each distinct supplied label contributes at most one unit of weight, attainable by picking one representative. Maximising the number of labels gives a maximum matching between B readings and labels. This recovers the [single-answer comparison](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/08c2bf3c9b4d292e610c8824b2ac3f4ea5bf58e4/artifacts/observation-regret-matching/README.md).
- **B permits perfect decisions everywhere.** Keep every state in each cell. Grouping identical acceptable sets by summing their weights recovers the [overlapping-action calculation](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/08c2bf3c9b4d292e610c8824b2ac3f4ea5bf58e4/artifacts/overlapping-actions-deadline/README.md) at a fixed deadline. No limiting argument is needed here.
- **No possible improvement by B.** For every u and g, the kept states must have a common acceptable action whenever nonempty. A common action caps their total weight at one. If there is no common action, give each of r kept states weight 1/(r−1). Every action misses at least one, so these weights are feasible and total more than one. Equivalently, for every rule on B some rule on A preserves all its successes, possibly adding others.

For the opening triangle, weights of one half each are feasible and summing the three action constraints gives twice the total weight at most three. Thus K is 3/2. If B also becomes constant, any one B rule keeps only cases sharing its chosen action. K falls to one. Ignoring the constraint that B must follow one rule would wrongly predict the original advantage.

## How to check it

Run `python3 check.py` beside [the verifier](check.py) with Python 3.10 or later. The check compares all 343 assignments of nonempty acceptable sets on three states and three actions against all 25 ordered pairs of record partitions.

The direct calculation divides the probability triangle along ties between action scores. Each tie has coefficients in {−1,0,1}. Include simplex boundaries. The difference between optimal accuracies is linear on each piece, so a maximum occurs at a vertex. The script includes every such vertex by intersecting pairs of independent planes through the origin and normalising nonnegative rays. It tries both orientations through sign symmetry. The second calculation enumerates B rules and solves the small packing problems by cases.

Expected output across the 8,575 comparisons is 7,213 with zero excess, 1,332 with one half, 24 with one third and six with two thirds. These are enumeration counts, not frequencies in a population. The proof covers general finite inputs. The computation tests three states only.

## Background and limits

[Rauh et al.](https://arxiv.org/abs/1701.07602v3) discuss the wider Blackwell comparison across decision problems. [Tabri, working paper 13/26, abstract and introduction](https://www.monash.edu/__data/assets/pdf_file/0011/4493972/R.Tabri.pdf) studies minimum Bayes risk under processing through partial matching. [Javdani et al.](https://proceedings.mlr.press/v33/javdani14.html) study decisions with overlapping regions. Here the target and acceptance relation stay fixed, either record can cross the other and the prior is varied. This comparison is a self-contained synthesis. No priority claim or exhaustive literature review.

A record can support a correct repair without identifying why a failure occurred. If diagnosis is required, include it in the action and check its correctness too. The bound is not an estimate of how often errors occur in practice. It does not price communication, model an unknown prior, allow the action set to change between records, or establish performance for people or software.

Richard George Davis research programme. AI-assisted derivation, exposition and code. Separate AI checks examined the proof and replaced the small packing cases with an exact active-constraint calculation. They confirmed the counts and prompted the positive-probability qualification. No human specialist review or formal verification. Original text and standard-library code, no third-party data or code included. No open licence granted. Initial version. Cite this path and commit. Report corrections through the repository issue tracker.
