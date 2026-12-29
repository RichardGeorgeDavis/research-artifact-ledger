# What a missing slot remembers

29 December 2026 · 0.1.0 · Finite proof and synthetic enumeration

Four jobs leave in order 1, 2, 3, 4. None can finish more than one place early or late. The first and fourth carry the same label. Their labels in dispatch order are A, B, C, A.

One possible finishing order is 2, 1, 4, 3. The receiver sees B, A, A, C. The first A must be job 1. The second must be job 4. Now remove one A and close up the gap. The receiver sees B, A, C. Even knowing the exact finishing order before the loss would not say which A survived.

A blank at the missing position would have preserved that distinction.

## Contract and result

An archivist knows the dispatch positions 1 through n, a predetermined label at each position and a positive integer displacement bound d. Finishing positions form a permutation. Every job finishes within d positions of its dispatch position. Labels travel with jobs. The receiver sees the ordered labels, with no other identity information. The target is the dispatch position of each surviving job. We count distinct labels, with no charge for the known schedule or order. We require correctness for every allowed execution.

| What reaches the receiver | Least number of distinct labels |
|---|---|
| All positions | min(n, 2d) |
| One known position blank | min(n, 2d) |
| One job removed after finishing, missing position unknown, remaining positions closed up | min(n, 2d + 2) |

For the blank case the position is revealed on receipt and could be anywhere. The requirement is to handle every such position. A compacted batch need not reveal where the missing job finished. The bound applies **before** removal.

## Why these numbers are sharp

**All positions.** Equal labels at dispatch positions i and j with j − i ≥ 2d must finish in that order. The latest finish of i is at most the earliest finish of j, and two jobs cannot occupy the same slot. Match successive occurrences of the label to its dispatch list in order.

Conversely, take equally labelled endpoints i < j separated by k ≤ 2d − 1. Set p = i + floor((k − 1)/2). Put the endpoints at p and p + 1 in either order. Both assignments move each endpoint by at most d. Fill the remaining positions of the interval with the interior jobs in order. They move by at most one. Leave everything else in place. Swapping the endpoints changes which record belongs to which job while preserving every label.

**One blank.** The dispatch counts tell us the missing label by subtraction. Restore it at the blank and use the complete decoder. Conversely, in the preceding swap example even a blank at one of the swapped positions leaves a different surviving job at the other position.

**One silent removal.** A survivor from i can now appear at a compacted rank from i − d − 1 to i + d. For equal labels separated by at least 2d + 2 these intervals are disjoint. The observed rank and label therefore identify each survivor.

For the converse take equal labels separated by k ≤ 2d + 1. Put the earlier job at i + floor(k/2) and the later one immediately after it. Each moves by at most d. Fill the interior as before. Erasing either endpoint gives the same shorter word but different surviving identities. No decoder can always choose correctly.

For either required spacing s, a block of min(n,s) consecutive dispatches requires that many distinct labels. Repeating labels cyclically with period s attains the bound.

## Which question will the next person ask?

For a single predetermined binary property, carry the value itself. If both values occur, two labels suffice. In a complete batch one label cannot work for a nonconstant property because an adjacent unequal pair can exchange places. For **every possible later** binary question about dispatch identity, any two rival origins can be distinguished by asking whether the survivor came from one particular position. The full identity requirement returns.

This does not authenticate a label or establish the bound. An incorrect bound can produce a confident wrong answer. With labels A, B, A, reversing jobs 1 and 3 leaves the visible sequence unchanged. A receiver assuming d = 1 will assign both A records incorrectly if d = 2 was actually possible.

## Reproduction and prior work

Run [check.py](check.py) with Python 3.10 or later using `python3 -B check.py`. It enumerates all label partitions up to renaming, for n from 1 through 7 and d from 1 through min(n,3). It compares observed words with distinct surviving identity sequences. Different deletion histories giving the same survivor sequence count once. It also checks each blank position on the six-job cyclic plans. Expected output gives n, d, complete orders, distinct shorter sequences and the two minima.

```
6 1 13 38 2 4
6 2 73 156 4 6
6 3 230 414 6 6
partition tests 6922
```

[RFC 5236](https://www.rfc-editor.org/rfc/rfc5236.html) discusses displacement and loss in measuring packet reordering. [Single-deletion correction for permutations](https://yaakobi.net.technion.ac.il/files/2015/04/40_Single_Deletion_Permutations_ISIT14.pdf) studies a related reconstruction problem. Here the possible orders are prescribed, the label schedule is chosen and the receiver needs only surviving identities. Earlier Ledger examples concern [matching records](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/59721966248ce5e5dcba9eefda07bb994d1ffde5/artifacts/record-matching/README.md) and [what a process log records](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.md).

This is an AI-assisted derivation and checker for the Richard George Davis research programme. Separate AI analyses challenged the bounds and checked small cases. No formal verification, human review, priority or field performance claim. Repository reuse terms apply. Cite this version and commit. Initial release. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues).

RGD.cx companion: [When a Blank Keeps the Record](https://github.com/RichardGeorgeDavis/rgd.cx/blob/0643a8a5ff5c5a94cdb48e8e26d03f5b653a8e89/data/manual-articles/when-a-blank-keeps-the-record.md). The site source is marked `published` and includes conceptual featured art; the source commit does not establish that the route is deployed or live. Its [version-pinned source map](../../sources/missing-slot-blank-article.md) maps article claims to this artifact and checker without changing the research result or version.
