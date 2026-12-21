# Every signal arrives. How long should a monitor wait?

Version 0.1.0 · 21 December 2026 · Bounded derivation

Suppose a signal arrives after m zeros, with m any nonnegative integer. The rest of the trace is zero. We want to know whether m is even. Each trace eventually settles the question. Yet for any fixed deadline two possible arrivals after it have opposite answers. Give them equal weight and the best classifier still gets half the cases wrong.

There is a precise way to count the answers that can remain in contention indefinitely. The key is to include limits of possible traces, even when those limits are themselves impossible.

## Scope and result

Let D be a nonempty set of infinite sequences over a finite alphabet. The full sequence determines a label from a finite set. For each label y let Dᵧ be the sequences in D with that label. A sequence z belongs to the closure of Dᵧ if every finite prefix of z occurs in Dᵧ. Take closures in the space of **all** infinite sequences over the alphabet.

Let k be the largest number of distinct label closures containing one common sequence. Use zero–one loss and consider every finitely supported probability distribution on D. The classifier knows that distribution. At deadline n it sees only the first n symbols. The best full-sequence classifier has zero error.

**For all sufficiently large n the worst excess error at deadline n is exactly 1 − 1/k.** The worst distribution may depend on n.

## Proof

Let kₙ count the largest number of labels available after any one length-n prefix. In each occupied prefix cell, guessing the most probable label gets at least 1/kₙ of its mass right. Equal weight on one sequence of each label in a maximising cell attains error 1 − 1/kₙ.

The positive integers kₙ never increase and eventually settle at some r. Every common closure point of k labels gives kₙ ≥ k for all n. For the reverse inequality choose a maximising prefix at each sufficiently large length. Some fixed set of r labels occurs together at arbitrarily large lengths because the label set is finite. Among those prefixes infinitely many start with the same symbol. Retain them and repeat at the second symbol, then the third, and so on. This builds a sequence each of whose prefixes can be continued with each of those r labels. Hence it belongs to all r closures and k ≥ r.

## A check that distinguishes the quantifiers

For the arrival problem the infinite all-zero trace lies outside D but in both label closures. Thus k = 2. Restricting the closures to D would wrongly give one. With m modulo three as the label, the same argument gives k = 3 and worst error 2/3. By contrast, for any one fixed finite support there is a longest common prefix among distinct supported sequences if there are at least two. Reading one more symbol separates all of them. A singleton needs no readings. The worst of the individual limiting errors is therefore zero.

A run of unchanged kₙ values cannot certify that the limit has been reached. Two possible arrivals at m = 100 and 101 with different labels give the same worst error through n = 100 and zero at n = 101. There is no general deadline in the proof.

## Prior work, use and limits

[Amjad, van Glabbeek and O’Connor, The Infinite, in Finite Time, Definition 6.7 and Theorem 6.10](https://arxiv.org/pdf/2608.23096v1#page=29) characterise strong monitorability for properties on the full trace space via empty frontier. On the full space with two labels, their boundary test corresponds to k = 1 for zero eventual worst error here. The calculation above quantifies excess error for multiple labels and admits restricted trace domains. It also specialises the [finite observation comparison](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/6c4d63f0e0b0bd2129e5bc8301e2a7925fbb981e/artifacts/observation-regret-matching/README.md) on each finite support.

A monitor designer can use this distinction to challenge a promised fixed deadline. It gives neither a computable stopping algorithm for arbitrary D nor an estimate of real arrival frequencies. It assumes error-free readings and a label determined by the complete observation. The finite alphabet matters to the subsequence argument.

## Provenance and review

Richard George Davis research programme. AI-assisted development and exposition on 21 December 2026 (SAST). An independent AI check reconstructed the prefix and closure argument and tested the excluded limit. The displayed constructions permit verification by hand. No human specialist review, priority claim, third-party data or redistributed source code. No open licence granted.

Initial version. Cite this path and its repository commit. Report corrections through the repository issue tracker.

RGD.cx companion article: https://rgd.cx/articles/every-signal-arrives-how-long-should-a-monitor-wait . The article explains this bounded result; deployment is pending.
