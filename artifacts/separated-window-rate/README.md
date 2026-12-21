# A sharper rate bound from separated windows

Version 0.1.0 · 21 December 2026 · Bounded mathematical derivation

## What does spacing buy?

For readers checking a sieve certificate, replacing every denominator by its largest allowed value loses information. A minimum spacing prevents all the denominators from being that large at once. The gain below requires no change of selector.

The motivating source is [SeparatedParameters.lean, lines 151–191](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/OAI/NumberTheory/GaussianMoat/SeparatedParameters.lean#L151-L191). Its rate estimate uses the count and upper edge. Its parameter theorem also supplies separation. We study just these geometric conditions.

## Finite inequality

Write h = log 2, b = 21/20 and d = Kh for a positive integer K. In a window of scale X > 0 take at least tX distinct integer indices j with X ≤ jh ≤ bX and successive gaps at least K. Here t > 0 is fixed. Assume dt ≤ b − 1. This follows if windows exist at arbitrarily large scales, since (tX − 1)d ≤ (b − 1)X.

Set I = log(b/(b − dt))/d and C = 1/(b − dt) − 1/b. Then

    sum over j of 1/(jh) ≥ I − C/X.

Read the indices from largest to smallest, starting at r = 0. The rth log coordinate is at most bX − rd. Retain the first n = ceil(tX) terms. The resulting lower bound is the sum of f(r/X)/X for r from 0 to n−1, where f(u) = 1/(b − du).

Partition [0,t] into intervals of width 1/X, shortening the last if needed. The left rectangles with these widths have total area no larger than that lower bound. On each interval the area missed is at most its width times the rise of f. The rises telescope, so the total loss is at most C/X. The integral is I. Since f is strictly increasing, I > t/b, the old coefficient.

## Sharpness and a finite counterexample

When feasible, the minimum for the geometric conditions alone uses exactly n indices, starting at floor(bX/h) and stepping down by K. Every feasible list has its rth largest index at most this large, so this construction fits and minimises the sum. For dt < b − 1 it fits for all sufficiently large X by the strict linear slack. Rounding shifts each denominator by less than h, changing the sum by at most nh/X². The extra rectangle width is less than 1/X, so the sums converge to I.

At dt = 1/20 take X = 20NK h for positive integer N. There are N selected indices starting at 21NK and stepping down by K. The sum is a strict left sum below I for every N and converges to I. With N = K = 1 the comparison reduces to 1/21 < log(21/20) after multiplying by h. Thus I is sharp asymptotically for this relaxation and cannot replace the finite bound without an error allowance. Actual admissible prime bins may have additional restrictions.

## Where the gain can be used

[Main.lean, lines 9–46 and 91–103](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/OAI/NumberTheory/GaussianMoat/Main.lean#L9-L103) chooses a window count W before the scale parameter m. Let H be its log lattice-ball cardinality plus one and c its positive coefficient. Choose W with WcI/10⁷ > H. Over scales X = 100ʷ exp(m), w = 0,…,W−1, the total rate is at least

    WcI/10⁷ − (cC/10⁷) exp(−m) sum over w of 100^(−w).

For fixed W the correction eventually falls below the strict margin. Intersect this additional eventual condition with the existing batch, smoothing and density requirements. [WindowBatch](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/OAI/NumberTheory/GaussianMoat/WindowBatch.lean#L28-L39) and [SieveSmoothing](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/lean/OAI/NumberTheory/GaussianMoat/SieveSmoothing.lean#L55-L70) allow this order. The existing error allowance of one is unchanged. The real threshold for W falls, but rounding can preserve the same integer. No numerical onset, speed gain or stronger endpoint theorem follows.

## Provenance and review

Richard George Davis research programme. AI-assisted derivation and exposition on 21 December 2026 (SAST). The pinned OpenAI mathematics sources supply the premises and baseline. The rectangle comparison and packing argument above can be checked directly. An independent AI source and mathematics challenge checked the quantifier order, sharpness and finite caveat. No human specialist review, Lean verification of this modification or priority claim. No third-party source text or code redistributed. No open licence granted.

Initial version. Cite this path and the repository commit. Report corrections through the repository issue tracker.

RGD.cx companion article: https://rgd.cx/articles/what-separation-adds-to-a-gaussian-moat-rate-bound . The article explains this bounded result; deployment is pending.
