# The names changed. Did the groups survive?

Version 0.1.0 · 28 December 2026 · Finite proof and executable checks

Six labelled folders arrive from an old archive. The first three used to carry the same place name. The other three carried a different name. The archive has changed its vocabulary. A successor can ask whether two folders now carry the same name, but cannot see the words.

Five carefully chosen comparisons can verify the old grouping. Eight suffice if one comparison might go missing. In some smaller archives even asking every possible question cannot protect against one missing answer.

## The contract

The n records have stable identities. Their reference grouping is known, with k nonempty blocks of sizes s₁ through sₖ. All current labels come from one stable view. Any new partition is possible. A fixed set of distinct unordered pairs is chosen before the new labels are known. Each answer is truthful or visibly missing. The successor must always decide whether the original grouping survived. Returning “unknown” is safe in practice but does not meet this guarantee.

Passing means a one-to-one renaming on the used labels could account for the result. It tells us neither the original words nor who changed them. Independent edits can accidentally preserve the same pattern.

## No missing answers

The minimum is **n − k + k(k − 1)/2**.

Inside each block, link records whose pair is tested. The links must connect the block. Otherwise one connected component could receive a new label and no observed answer would change. A chain of s−1 links connects s records and forces equality throughout if all its answers match the reference.

Between every two blocks there must be a direct comparison. Without one, those two blocks could merge undetected. One comparison suffices once each block is connected internally. Inequality does not propagate along a chain. Knowing that A differs from B and B differs from C leaves A and C free to coincide.

## One missing answer

The guarantee is impossible if any block has size two, or if two blocks are singletons. Removing the sole comparison inside that two-record block hides a split. Removing the only comparison between two singletons hides a merger. All other pair answers can remain identical.

In every other case the minimum is **the total number of records in blocks of size at least three, plus k(k − 1)**.

A nontrivial block must stay connected after any one internal link disappears. Each record needs at least two links, so counting both ends shows that s records need at least s links. A cycle attains this. Singletons need no internal link. Each two blocks need two distinct cross comparisons so one remains. The feasibility conditions ensure those pairs exist. These disjoint requirements prove the lower bound and supply a construction.

For the opening example, use a triangle in each group and two links between the groups. The successor checks the surviving answers against the reference. A mismatch rules out a common one-to-one renaming. If every surviving answer agrees, the two triangles remain connected and at least one cross comparison survives.

| Reference block sizes | No loss | Up to one missing |
|---|---:|---:|
| 3, 3 | 5 | 8 |
| 3, 1 | 3 | 5 |
| 2, 2 | 3 | Impossible |
| 1, 1, 1 | 3 | Impossible |
| 1, 1, 1, 1 | 6 | Impossible |

## What the comparison leaves behind

The eight-test design is specific to that reference and that question. It need not identify the new grouping after a failure. Removing a whole record can destroy several comparisons at once. A copied error can affect many answers. Neither is covered by the one-missing-answer guarantee. If record identities or the reference itself change, obtain evidence for that correspondence separately.

Related [partition learning](https://arxiv.org/abs/2505.05009) asks how to recover unknown groups. This example verifies a known pattern. The [earlier event-order example](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/e0be61f30055b2eced82d515f369891b56e739e0/artifacts/shared-order/README.md) illustrates why a fixed record must be judged against what the recipient may later ask.

The RGD.cx companion article source is marked published and includes a conceptual featured image. It was committed at [`5d7411cb0b2c4a285eaf1410835a23909ad478e2`](https://github.com/RichardGeorgeDavis/rgd.cx/blob/5d7411cb0b2c4a285eaf1410835a23909ad478e2/data/manual-articles/the-names-changed-did-the-groups-survive.md); the site was not deployed, so no live route is asserted.

Run [check.py](check.py) with Python 3.10 or later and assertions enabled. For every alternative grouping, a chosen test set must expose more differing pairs than can be lost. The script tries sets by increasing size for all 75 reference partitions on one through five records and the displayed examples. It prints None for impossible cases and ends with PASS 75.

Initial version for the Richard George Davis research programme. Original AI-assisted argument, examples and code. Independent AI checks challenged the proof and enumerated the examples. No literature priority, practical saving, human specialist review or recovery of historical truth claimed. Cite the version and commit. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues). Repository reuse terms apply.
