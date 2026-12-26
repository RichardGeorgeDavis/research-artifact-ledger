# The answer stayed yes. Did the correction travel far enough?

Version 0.1.0 · 27 December 2026 · Finite derivation and executable checks

A summary says two reviewers checked a calculation. A correction narrows the documented credit to the second reviewer. A dashboard asks whether anyone checked the calculation. Its answer remains yes.

A successor then has to exclude the second reviewer. The old summary now says the check still has a witness. The corrected summary says it does not. A test that stopped when the dashboard stayed green missed the change that mattered to the successor.

## What must the handover preserve?

Consider a fixed roster of n named sources. A set S supports a particular claim. The claim initially passes because at least t sources support it, with 1 ≤ t ≤ n. A recorder sees S and sends one message. Later a successor receives a list E of up to r distinct names to exclude, with 0 ≤ r ≤ n. The successor must decide whether at least t members of S remain outside E.

The roster, threshold, limit, coding rule and initial pass are shared. Every initially passing support set is possible. There is no later access to the record. The task is to return the decision, without explaining it or identifying the remaining witnesses. Count the smallest number of different messages that guarantees a correct answer. For a fixed-length field, M messages cost the ceiling of log₂ M bits.

The decisive question is whether the notice itself certifies that every excluded name originally supported the claim.

## A. Any roster name may be excluded

With k supporters, the smallest number of removals that can overturn the result is k−t+1. If k ≥ t+r the result always survives. Give all such sets one shared message. Send the exact support set in every other case.

The minimum is

    M = sum of C(n,k) for t ≤ k ≤ min(n,t+r−1)
        + one if n ≥ t+r, otherwise + zero.

Here C(n,k) counts k-element subsets. An empty sum is zero. To see necessity, imagine listing the answers for all permitted exclusions. For a set that can fail, take the shortest exclusion lists that cause failure. They are exactly the subsets of S of size k−t+1. Every supporter belongs to at least one such list, and no other name belongs to any of them. Their union recovers S. Distinct vulnerable sets therefore cannot share a message. No always-passing set can share a message with a vulnerable one.

This also tests reuse after a correction. For two initially passing records, the old decision table remains valid for every allowed future question exactly when the support sets coincide or both have at least t+r members.

## B. Every excluded name is certified as an original supporter

Only questions with E contained in S are valid. Keep the smaller of r and the margin k−t. The answer is yes when the length of the notice does not exceed that stored number.

The minimum is

    M = min(r,n−t) + 1.

For a lower bound, take a nested sequence of support sets, one of each size from t through min(n,t+r). For any two, let the smaller have size k. Remove k−t+1 of its members. This is a permitted notice for both. The smaller set fails and the larger passes. Each set in the sequence needs a different message. The margin rule uses exactly that many.

A question valid for only one of the two sets cannot prove they need separate messages. That is why the first argument cannot be carried over unchanged. A notice that only names a suspended source gives no assurance that it supported this particular claim.

## What the distinction costs

| Names | Threshold | Maximum exclusions | Any names, messages | Certified supporters, messages |
|---|---:|---:|---:|---:|
| 2 | 1 | 1 | 3 | 2 |
| 5 | 3 | 2 | 16 | 3 |
| 6 | 2 | 2 | 36 | 3 |

The last row needs six bits in A and two in B. Six bits also suffice for the original membership vector. The smaller record depends on the notice issuer having done more work. The figures exclude maintaining that evidence, the notice, the roster and the codebook.

A single stored record can answer repeated independent questions under the same limit. If exclusions accumulate, use the maximum number of distinct excluded names over the whole period. With a threshold of one, {A,B} and {A,B,C} both survive any one removal. Removing A and then B separates them. Changing the threshold, adding supporters, correcting source identities or requiring a witness list changes the task. Source counts alone establish neither independence nor truth.

## Context and reproduction

The [earlier audit](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/c3026bddd5e616887443215b0c064e162786ca70/artifacts/attribution-audit/README.md) asks where a credit was misplaced. This example asks which later decisions a repaired record can support. [Deletion propagation through views](https://www.pure.ed.ac.uk/ws/portalfiles/portal/11934720/PODS2002.pdf) and [query resilience](https://arxiv.org/abs/1507.00674) provide related background on dependencies and removals. The contribution here is the worked comparison of two notice contracts. No claim of field priority or measured savings.

The [RGD.cx companion article source](https://github.com/RichardGeorgeDavis/rgd.cx/blob/bcde03ee5fdd9ccc5b4e17f8eda4e98f77a361c1/data/manual-articles/the-answer-stayed-yes-next-reviewer.md) is marked `published` and includes a conceptual cover image. This pins source status only; it does not establish deployment or a live route.

Run [check.py](check.py) with Python 3.10 or later and assertions enabled. It enumerates every initially passing subset and permitted list through eight names, groups the unrestricted response tables and recovers vulnerable sets from their shortest failures. For certified notices it verifies the decoder on every valid input and checks that every pair in the lower-bound chain has a common separating question. It prints the three numerical rows above followed by PASS 240. The two closing examples test the unchanged dashboard and cumulative exclusions.

Initial version for the Richard George Davis research programme. AI-assisted original argument, prose, synthetic examples and code. An independent AI challenge derived both bounds. A separate JavaScript enumeration reproduced the two larger examples. No human specialist review, formal verification or field study.
