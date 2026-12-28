# Which event orders must we keep?

Version 0.1.0 · 28 December 2026 · Finite argument and executable comparison

Two offices record every opening and closing in their own logs. A successor wants to know whether the offices were ever open together. Putting their final statuses side by side will not settle it. Even the two complete local logs can leave the answer open.

Consider A opening, then closing, and B opening once and staying open. There are three ways to merge those events. The offices overlap exactly when B opens before A closes. One trustworthy order comparison suffices. Zero cannot work because both answers occur.

What should be recorded when each office can open many times?

## The comparisons that cannot be omitted

Assume distinct events, no ties and a known finite partial order, such as the order within each office. Every total order respecting it is possible. Fix the question first. A recorder chooses a set of event pairs in advance and preserves which event came first in each pair. Assume these comparisons can be observed accurately without changing the history.

**Keep exactly the pairs for which swapping two neighbouring events can change the answer in at least one permitted history.**

Necessity is local. The two histories on either side of such a swap agree on the order of every other pair. A recorder missing that comparison cannot distinguish them.

For sufficiency take any two histories agreeing on the retained comparisons. Transform the first into the second by moving the next desired event left until it is in place, then moving on to the next position. Every crossed pair appears in opposite orders in the two histories. It cannot be constrained by the known order or by a retained comparison. Each swap is therefore allowed and preserves the answer. This proves sufficiency and gives a unique smallest fixed set.

The argument uses the familiar connectivity of [linear extension graphs](https://page.math.tu-berlin.de/~felsner/Diplomarbeiten/diss_massow_genehmigt.pdf#page=32). If the only allowed histories are ABC and CBA, no single adjacent swap stays inside the family. Yet any one pair distinguishes them. Additional restrictions on histories can invalidate the rule.

## Two lists of opening times and closing times

A and B start closed. They complete m and n windows respectively, alternating opens and closes in each log. All merges preserving the logs are permitted. For positive m and n the minimum fixed set for deciding whether any overlap occurred contains **2mn comparisons**.

For every pair of windows, compare each opening with the other window's closing. The windows overlap exactly when both openings precede the opposite closings. These tests suffice. To see that each is necessary, schedule all earlier windows one at a time, then the chosen windows back to back, then all remaining windows one at a time. Swapping the touching close and open creates the only overlap. Reversing which chosen window goes first forces the other comparison.

## Recording early and asking later

| Windows A × B | Merges | Fixed comparisons | Adaptive worst case |
|---|---:|---:|---:|
| 1 × 1 | 6 | 2 | 2 |
| 1 × 2 | 15 | 4 | 3 |
| 1 × 3 | 28 | 6 | 3 |
| 2 × 2 | 70 | 8 | 4 |
| 2 × 3 | 210 | 12 | 5 |
| 3 × 3 | 924 | 18 | 7 |

The last column assumes a trustworthy service can still answer any cross-log comparison after the fact. It may choose the next question in light of the last answer. It has no free access to the merged order. At each step try every comparison that splits the remaining merges. A depth works if both branches can be answered at one less depth. Stop when all remaining merges agree. The first successful depth is optimal by induction. A finite upper bound follows by comparing the current windows and advancing the one that ends before the other starts. This takes at most two tests per step and at most m+n−1 steps.

These counts measure different capabilities. A witness who already knows the result can transmit a single yes or no. The fixed recorder needs all required sensors, even if their outputs can subsequently be compressed. An adaptive reader requires access to information that might no longer exist. A delayed message can establish that its sender acted before receipt. Silence by a deadline alone cannot establish the opposite order without a delivery guarantee.

## Reproduction and limits

Run [check.py](check.py) with Python 3.10 or later and assertions enabled. It prints the table, enumerating the answer-changing adjacent pairs, checking sufficiency and searching adaptive decision trees. The general fixed-set result rests on the argument above. The adaptive figures apply to the six enumerated sizes.

This extends the [common-moment example](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/8d96252920a2a746c3b3193fcfe31deb5cdd2a12/artifacts/coherence-witness/README.md). The distinction between causal order and an imposed total order matters in distributed systems. See [Lamport on event ordering](https://lamport.azurewebsites.net/pubs/time-clocks.pdf). The assumed comparison service is an information model, not an implementation or a guarantee that two owners can observe the order.

Initial version for the Richard George Davis research programme. Original AI-assisted worked argument and code. An independent AI check challenged the fixed-set proof. No human specialist review, field trial or claim of literature priority. Cite this version with its commit. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues). Repository reuse terms apply.
