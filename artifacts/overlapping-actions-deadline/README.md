# When several actions would work, how long must an observer wait?

Version 0.1.0 · 21 December 2026 · Bounded mathematical derivation

## A monitor with three choices

A signal arrives after m zeros and is followed by zeros forever. Any nonnegative integer m is possible. A monitor must choose one of three actions numbered 0, 1 and 2. Only the action equal to m modulo three will fail.

After the signal arrives the monitor has two good choices. Before it arrives, every pair of possible arrival times has a good choice in common. But no one choice works for every arrival still possible. At any fixed deadline an adversary can give equal probability to three later arrivals with different residues. A monitor that knows those probabilities still fails one time in three. It cannot be made to do worse because the least probable of three residues has probability at most one third.

## The comparison

Let D be a nonempty set of infinite traces over a finite alphabet. Each trace x determines a nonempty set G(x) of acceptable actions from a finite action set. Call that set its type. Seeing the full trace suffices to choose an acceptable action. At deadline n a rule sees only the first n symbols. For each finitely supported prior on D, choose a deterministic rule minimising the probability of an unacceptable action. Write R(n) for the largest such minimum error over priors. The prior can change with n.

For a feasible prefix u let F(u) be the family of types that can still occur. For any nonempty such family F put a nonnegative weight on each type. For each action, the total weight on types containing that action must be at most one. Write M(F) for the largest possible sum of weights. This is the fractional matching number of the hypergraph with actions as vertices and types as edges. The maximum exists because each type contains an action and hence each weight is bounded by one. A unit weight on a single type shows M ≥ 1.

**At deadline n, R(n) is the maximum of 1 − 1/M(F(u)) over feasible prefixes of length n.**

To check this, put a distribution q on the types in one prefix. Let s be the largest probability of success among the actions. Dividing q by s gives feasible weights, so 1/s ≤ M. Conversely, dividing maximising weights by M gives a distribution under which every action succeeds with probability at most 1/M. Choose one trace per type to realise this distribution. Across prefixes the error is a weighted average of conditional errors, and the worst prefix can carry all the mass.

For a common action, M = 1. If there is no common action, uniform probability on the types makes every action fail with positive probability. In the opening example equal weights of one half on the three pairs give M = 3/2. Summing the three action constraints gives twice the total weight at most three, proving optimality. With only singleton types M counts distinct labels.

## If the monitor does not know the prior

A deterministic choice fixed in advance has worst error one whenever no action works for the entire prefix cell. Concentrate the prior on a trace rejecting the chosen action. If randomisation is allowed and the trace is chosen before the private draw, the monitor can instead guarantee success 1/M without knowing the prior. Apply the finite minimax theorem to the table with actions as rows, types as columns and entries equal to one for acceptance and zero otherwise. The minimum over type distributions of the best row success was just proved to be 1/M. This equals the maximum over action mixtures of the worst column success. Uniform random choice achieves two thirds in the three-action example. A probability guarantee alone cannot justify taking a risk where failure is forbidden.

## The limiting obstruction

For any infinite sequence z, collect the types that occur after every finite prefix of z. Different traces may witness different prefixes. This family F∞(z) consists of the types whose trace sets have z in their closure in the full sequence space. Include sequences outside D and ignore empty families.

**R(n) eventually equals the maximum of 1 − 1/M(F∞(z)) over those sequences.**

Prefix extension can only remove types. Thus the worst error never increases and, with only finitely many families, eventually has a constant value r. Every limiting family has error at most r by inclusion in each of its prefix families. Conversely, the feasible prefixes with error at least r form a finitely branching tree with nodes at every depth. Repeatedly select a child with descendants at arbitrarily large depths. The resulting infinite sequence has decreasing finite families that eventually stabilise at their intersection. Its limiting family therefore has error at least r.

The all-zero sequence in the example is excluded from D, yet all three types occur after each of its prefixes. For any one fixed finitely supported prior the arrival times have a maximum and the error eventually vanishes.

## A stopping certificate

Suppose an exact finite directed graph is supplied with an initial vertex, one deterministic transition per possible next symbol and the correct feasible type family at each reachable vertex. Omit infeasible transitions. Fix an error tolerance ε with 0 ≤ ε ≤ 1. Keep only vertices with error strictly above tolerance. If the initial vertex was removed, stop now. Otherwise a reachable directed cycle in this remaining graph defeats every uniform deadline. Repeating the cycle yields arbitrarily long feasible prefixes above tolerance, even if the infinite repetition is excluded. Without a reachable cycle, one plus the longest remaining path length in edges from the initial vertex is the earliest uniform deadline.

For example, restrict arrivals to m = 0 through 4. The unresolved zero prefixes of lengths 0, 1 and 2 still admit all three residues. At length 3 only 3 and 4 remain and action 2 works for both. Any prefix containing the signal already determines its arrival. The earliest zero-error deadline is three. The last possible signal appears at observation five. With unbounded delays, tracking the zero count modulo three gives a cycle of three unresolved vertices. A signal exits the cycle to a resolved vertex that remembers the excluded action.

## Prior work and limits

[Javdani et al. (2014)](https://proceedings.mlr.press/v33/javdani14.html) use overlapping decision regions and higher-order conflicts in active test selection. The common-action condition is the same region-containment test. This analysis concerns passive deadlines and worst prior error. It supplies no test-cost approximation. The [earlier single-label calculation](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/9ccd8a2fb7c0658b9fc22e6127f6cfabcb682423/artifacts/prefix-regret-limit/README.md) and [strong monitorability, Definition 6.7 and Theorem 6.10](https://arxiv.org/pdf/2608.23096v1#page=29) give related prefix and boundary comparisons.

A known error ceiling does not identify a Bayes action without the prior. The graph test assumes an exact presentation. It does not construct one from observations, verify model completeness or certify a physical system. There is no horizon bound from alphabet and action counts alone. Two traces requiring different singleton actions can agree for arbitrarily many ticks.

## Provenance and review

Richard George Davis research programme, AI-assisted development and exposition, 21 December 2026 (SAST). Independent AI checks examined the finite game, compactness argument, graph criterion and example. They flagged the distinction between randomised and deterministic rules and corrected the tick count in the bounded example. The inequalities and examples above can be checked by hand. No human review or claim of priority. Original exposition with no third-party code or datasets included. No open licence granted.

Initial version. Cite this path and repository commit. Report corrections through the repository issue tracker.

RGD.cx companion article: https://rgd.cx/articles/when-several-actions-would-work-how-long-must-a-monitor-wait . The [site source](https://github.com/RichardGeorgeDavis/rgd.cx/blob/d98005f60fcd674e432092ae41b2d25c1f9c822e/data/manual-articles/when-several-actions-would-work-how-long-must-a-monitor-wait.md) explains this bounded result; deployment is pending.
