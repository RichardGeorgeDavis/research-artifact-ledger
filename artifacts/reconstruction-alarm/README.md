# Can a reconstruction detect its own failure?

30 December 2026 · 0.3.0 · Finite argument with exhaustive small cases

Three jobs carry the labels A, B, A. No job is supposed to move more than one place. The receiver sees A, B, A and reconstructs jobs 1, 2, 3. Under the rule, this is the only possible order. But jobs 3, 2, 1 produce exactly the same record. An independent count of three completions also agrees.

A unique answer under an assumption need not confirm the assumption. To audit it, allow the histories in which it fails.

[Identity-swap supplement](binding.md) · The receiver learns which IDs were exchanged. Can it correct the verdict after compression?

[Separated observers and teaching the warning](exchange.md) · What does a recipient need when neither observer holds the answer?

## Two promises

There are n dispatch positions. Each job finishes once, carrying a fixed label. The receiver knows the label plan and sees all labels in finishing order. Displacement is the largest absolute difference between any job’s dispatch and finishing positions. The claimed displacement limit is d. A separately justified outer limit D bounds the failures to be covered, with integers 1 ≤ d < D ≤ n − 1. If no tighter outer limit is known, use D = n − 1.

We require an alarm on **every** violation and no alarm on **any** compliant order. The stronger task also identifies each job when the order complies. We count distinct label values. No extra evidence is available to this decoder.

| Receiver’s task | Minimum distinct labels |
|---|---|
| Recover identities assuming compliance | min(n, 2d) |
| Recover compliant identities and detect violations | min(n, d + D + 1) |
| Detect violations only | min(n, d + D + 1, 2(n − 1 − d) + 1) |

The first row is the [earlier recovery result](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/d057d2dc9471d95f79f5e3017d35f43cae1edd63/artifacts/missing-slot/README.md). The next two ask what changes when compliance is a question.

## Recovery with an alarm

Reuse a label only at dispatch positions more than d + D apart. At each finishing position r, look for an origin with that label within d of r. If none exists, raise the alarm. Otherwise that candidate is the actual origin. Any different actual origin lies within D of r, putting two identical labels at most d + D apart. This proves the rule and explains why the outer limit matters.

For the converse take two equally labelled origins i < j with gap k ≤ d + D.

- If k ≤ D, swap them in the dispatch order. The labels stay unchanged. For k ≤ d this confuses two compliant orders. For d < k ≤ D it hides a violation.
- If D < k ≤ d + D, finish i at j − D and j at i + D. These are distinct increasing positions strictly inside the interval because k < 2D. The endpoints move k − D places. Fill the remaining interval positions with the interior jobs in order. They move at most one place. Leave all other jobs in place. This order complies. Exchanging just the two endpoints now moves each D places without changing any label.

Every block of min(n, d + D + 1) consecutive positions must therefore have distinct labels. Cycling through that many labels attains the bound.

## When an alarm suffices

Use positions 1 through n. A central origin with n − d ≤ i ≤ d + 1 can finish anywhere without breaking the rule. Such origins may all share one label. Giving every other origin its own label then suffices. For six jobs with d = 4, only dispatches 1 and 6 can violate the limit. Three labels suffice for detection, while identifying every compliant job requires six.

Here is why no other saving is available. Pairs with d < k ≤ d + D already give hidden violations by the preceding constructions. For k ≤ d, suppose the two origins are not both central.

- If i < n − d, leave i at i and move j right to i + d + 1, shifting intervening jobs left one. This is compliant because j moves d + 1 − k places. Swap i and j in that finishing order. Now i violates the limit.
- Otherwise j > d + 1. Leave j at j and move i left to j − d − 1, shifting intervening jobs right one. Swapping the two origins now makes j violate the limit.

In both cases the labels stay unchanged. Thus any pair within d + D must differ unless both are central. If the central interval is empty, the same block bound as before applies. If it is nonempty, d + D ≥ n, so all noncentral origins need distinct labels and none may share with the centre. There are 2(n − 1 − d) noncentral origins. This gives the third row.

## What survives a deletion?

If one position remains visibly blank, its label follows from the missing count. Both alarm guarantees carry over. For the stronger task one may recover the whole compliant order. Necessity follows because a complete receiver could always mask a position before asking the blank decoder. If only survivors need identification, the omitted identity follows from the known inventory.

A silent deletion can defeat even unique identifiers. Compare dispatch order with the order obtained by moving job 1 to position d + 2 and shifting the intervening jobs left one place. The latter violates d by one, within D. Delete job 1 after completion in each order and close the gap. The same jobs survive in the same order. Even knowing which job disappeared does not settle compliance.

One trusted bit can separate these cases if computed before deletion by a monitor that sees actual dispatch identities paired with original finishing ranks. It records whether any displacement exceeded d. The bit is sufficient for the alarm, not for recovering arbitrary missing data. Producing it requires access to those pairs and a trustworthy association with this execution. Reconstructing identities from the same ambiguous labels before checking them can reproduce the original mistake.

## Check the finite examples

Run [check.py](check.py) using Python 3.10 or later with `python3 -B check.py`. For n = 3 through 7 the program compares all label partitions up to renaming, for every permitted pair of limits, against all complete permutations within the outer limit. It checks both criteria and minima in 15,547 partition and limit combinations. It does not simulate the monitor.

For n = 6 each printed row gives d, D, compliant orders, violating orders, violations sharing a compliant word under the old cyclic 2d plan, the alarm-only minimum and the joint minimum. For d = 1 and D = 2 expect `1 2 13 60 49 4 4`. With D = 5 the same label plan hides 455 of 707 violations. These counts describe enumerated possibilities, with no probability model.

[Work on diagnosability under uncertain observations](https://ijcai.org/proceedings/2016/183) provides related context for distinguishing faulty behaviour. [RFC 5236](https://www.rfc-editor.org/rfc/rfc5236.html) discusses displacement and loss in packet ordering. Our finite dispatch model fixes the pre-loss positions and prices the labels. Neither source establishes its assumptions or these bounds.

Original AI-assisted proof and code for the Richard George Davis research programme. Separate AI checks addressed the joint bound, six-job cases and lost positions. No formal verification, human review, field performance or priority claim. Original bounds released 29 December 2026. Added the identity-swap case on 30 December. Repository reuse terms apply. Cite version and commit. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues).
