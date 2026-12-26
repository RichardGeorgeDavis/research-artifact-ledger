# Which observer said it?

Version 0.1.0 · 26 December 2026 · Finite counting argument and executable reconstruction

Two desks track a developing story. At noon, one reports a problem. At one, both do. At two, one does. A later audit clears one desk to speak for the record. Can a successor reconstruct that desk’s reports?

Even if a log records how many different desks reported a problem in every contiguous window, it cannot say whether the same desk spoke at noon and at two. Every window spanning the two events already includes both desks at one. There are four ways to assign the two outside reports. Keeping one name at noon still leaves the two o’clock report unresolved.

## What the successor is promised

There are m known names and n ordered slots. Each observer either reports a positive in a slot or does not. All binary histories are permitted. For every contiguous window of length at most L, with 1 ≤ L ≤ n, retain the exact number of distinct names with at least one positive inside it. A repeated positive from the same observer counts once per window.

After the record is made, a correction may select any one name. The successor must recover that observer’s original report in any requested slot. The correction supplies the name only. It gives no answer, original log or constraint on the history. We measure extra fixed-length bits conditional on the surviving table, with the roster, order and coding rule shared. Trust is supplied by the caller. No counting rule here establishes credibility.

## Two observers

Singleton counts tell us which slots are empty, shared or exclusive to one desk. Read the exclusive slots in order. Start a new group after a shared slot or whenever no permitted window can span the gap from the preceding exclusive slot.

Within a group the window between successive exclusive slots contains only empty slots between them. Its count tells us whether the owner stayed the same or switched. Keeping the first owner in each group therefore suffices. Flipping all owners in one group leaves every count unchanged. A window crossing groups either contains a shared slot or exceeds the permitted length. Thus k nonempty groups require exactly k extra bits. Empty slots alone can separate owners when the horizon is short.

This specialises the [earlier agreement question](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/fe9e0a3a605629b8cbdfacb15fcb3a97e477d2ee/artifacts/agreement-windows/README.md). With two observers, possible and certain intersection answers encode exactly the counts 0, 1 and 2. If arbitrary disconnected queries are retained, one can compare every pair of exclusive slots directly. A single orientation bit then suffices whenever any exclusive slot exists. With three or more observers, possible and certain answers alone need not reveal the count.

## Any number of observers

Write K(a,t) for the count from slot a through t. Consider a feasible table. At step t set b = max(1,t−L+1). Before adding this slot, group the names by their most recent positive slot j from b through t−1. Pool all older and never-positive names in one further group.

For b ≤ a ≤ t define

    d(a) = K(a,t) − K(a,t−1),    taking K(t,t−1) = 0.

This gain counts exactly the current positives whose preceding positive was before a, including those with no earlier positive. The number to choose from the pool is d(b). From group j choose d(j+1) − d(j). Denote these required numbers by r and the corresponding group sizes by s.

**Multiply the binomial coefficients C(s,r) over all groups at all steps.** Call the product N. The exact additional fixed-length cost is the ceiling of log₂ N bits, zero when N is one.

To see why the product works, start with every name in the pool. Each group supplies a specified number of names. Those selected move together to the current slot. The rest keep their previous positions until they age into the pool. The sizes at the next step therefore depend only on the counts. Every selection has the same number of continuations. Each selection sequence creates a unique history, and its gains reproduce every supplied count by addition. Conversely every compatible history makes exactly one such sequence. A selection outside the available group size signals an impossible table.

Two different histories disagree on some name and slot. The caller can ask precisely that question, so the record must distinguish all N histories. Number the possible subsets within each group in a shared order. Their indices form the digits of a mixed-radix integer from zero through N−1. The successor decodes one group at a time, updating the named groups as it goes. This meets the bound without assuming any particular distribution.

## What a longer window buys

For three observers and four slots there are 4,096 labelled histories. Grouping them by the table a successor inherits gives the following results.

| Longest window | Distinct tables | Largest number of histories sharing a table | Worst extra bits |
|---|---:|---:|---:|
| 1 | 256 | 81 | 7 |
| 2 | 544 | 24 | 5 |
| 3 | 644 | 24 | 5 |
| 4 | 660 | 24 | 5 |

The longer windows distinguish more histories overall while leaving the hardest case unchanged after length two. The table itself has a storage cost. These figures do not measure net savings.

## Conditions that change the answer

If the correction gives the answer itself, no association is needed to repeat that answer. If it always selects a known desk, histories differing only on others may be merged. If only two of three desks could report in a slot, one positive has two possible owners, although the unrestricted formula gives three. Missing reports, changing rosters, probabilistic trust and sources that copy one another require a separate model. The counts do not prove the reported event happened.

## Evidence and reproduction

Run [check.py](check.py) with Python 3.10 or later and assertions enabled. It builds tables by direct union, groups histories without the product formula, checks their sizes and verifies lossless coding for each member. It covers every width for one through four observers with respective maximum slot counts 4, 6, 4 and 3. Expect the first three numerical columns above prefixed by 3 and 4, then PASS 47. The subset lists are deliberately explicit for small inputs. No runtime optimality claim.

[Colored range queries](https://users.dcc.uchile.cl/~gnavarro/ps/tcs12.3.pdf) provide background on counting distinct items and previous occurrences. [Buneman, Khanna and Tan](https://www.research.ed.ac.uk/en/publications/why-and-where-a-characterization-of-data-provenance/) distinguish questions about data origins. This worked derivation asks how many assignments of names remain after aggregation and what later selection costs. It makes no claim of literature priority.

The RGD.cx companion, [Can You Still Name the Desk?](https://github.com/RichardGeorgeDavis/rgd.cx/blob/f3edc8216b8e636f4bfdbd938717bcc11c9b30c7/data/manual-articles/can-you-still-name-the-desk.md), explains the finite source-selection promise in article form and keeps recoverability distinct from credibility. Its source is committed to RGD.cx `main`; site deployment is pending.

Initial version for the Richard George Davis research programme. Original synthetic inputs, AI-assisted argument, exposition and code. Independent AI challenges recovered the two-name grouping rule and the product argument. A separate JavaScript enumeration reproduced the four rows and checked each class size. No human specialist review, formal verification or operational deployment study.
