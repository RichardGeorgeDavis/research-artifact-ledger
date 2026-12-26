# How much must a reviewer reread to locate a misplaced credit?

Version 0.1.0 · 26 December 2026 · Worked interval testing argument and finite checks

A handover lists three claims and the reviewer credited with each. A custodian can compare the credits with an authoritative record. The next reader can ask for a yes or no on a consecutive group of claims, but cannot see the record in full.

Ask about claims 1–2 and 2–3. Two negative replies clear the record. A positive followed by a negative identifies claim 1, and a negative followed by a positive identifies claim 3. Two positive replies identify claim 2 **only if at most one credit is wrong**. Errors at both ends give the same replies.

This example separates three costs. Two replies locate a single error. The custodian reads four claim occurrences to produce them if each group is checked separately. A correct replacement still requires a source for the right name.

## Contract

There are n ≥ 1 ordered credits. Fix every question before receiving any reply. Each question covers a nonempty interval of at most L consecutive positions, L ≥ 1. The custodian truthfully reports whether any credit in it differs from a fixed, complete reference. Every allowed error set is possible, including no error. All parameters are integers. A test returns one bit, regardless of interval length.

Count both the number q of tests and the total R of their lengths. R counts comparison work when each test is scanned fully and separately. It is neither the number of distinct positions nor a lower bound on work with caching, indexing or early termination. Exclude the cost of building the reference, sending requests, locating evidence and supplying replacements.

## How many replies?

| Goal | Minimum number of tests |
|---|---:|
| Detect any error | ⌈n/L⌉ |
| Locate at most one error, L = 1 | n |
| Locate at most one error, L = 2 | ⌈2n/3⌉ |
| Locate at most one error, L ≥ 3 | ⌈(n+1)/2⌉ |
| Locate every error when up to two are possible | n |

Detection requires covering every position, since a missed position looks clean. Consecutive batches attain the bound. With two errors allowed, compare an error at i−1 alone with errors at i−1 and i. Some interval must contain i but exclude i−1, so it must start at i. This holds for every i from 2 to n. Covering position 1 requires a start there too. Single-position checks suffice. The same reasoning applies to any higher error limit.

## The trade-off for a single possible error

Give each position the list of tests covering it. An error there turns exactly those replies positive. These lists must be distinct and nonempty. Reading the positions from left to right, with an empty list just outside either end, requires at least n+1 changes. Each interval contributes just two boundary events, so 2q ≥ n+1.

At most q positions can have lists of length one. The rest require at least two entries each. Hence

    R ≥ 2n − q.

For L = 2, combining this with R ≤ 2q gives 3q ≥ 2n. For L = 1 every position must be checked separately.

**For every feasible q from the minimum in the table through n, the least total length is exactly 2n − q.** To construct the tests, arrange q test names in runs with a total of n−q links between neighbours. A run of three names A, B, C spells out five consecutive positions with lists

    A     AB     B     BC     C

Each name covers an interval of length at most three. Separate runs use different names. The q single names and n−q links give n distinct nonempty lists with total length q + 2(n−q). For L ≥ 3 use one run of n−q+1 names and leave the rest isolated. It fits because 2q ≥ n+1. For L = 2 use n−q disjoint pairs and leave the others isolated, possible because 3q ≥ 2n. For L = 1 use isolated names.

For overhead a per question and cost b per position read, both nonnegative, the least cost at a given q is 2bn + (a−b)q. Choose the fewest tests if a exceeds b and individual checks if b exceeds a. At equality every optimal construction ties. More than n tests cannot improve this comparison because they already read at least n positions.

For seven claims and length at most three, four tests read ten positions. Seven individual checks read seven. The four-test design saves three replies at the cost of three extra position reads. A short handover can make more work for the person checking it.

## What makes correction possible?

A location does not tell us the right replacement if several other credits are possible. Two references differing only in the right name at that position produce identical mismatch replies. Ask for a trusted excerpt tied to the position, claim, roster and version. A binary choice with exactly one alternative is a special case where knowing the error fixes the value.

If the excerpt agrees with the supposedly wrong name, stop. If it disagrees, a further error can still be hidden. In the opening example, errors at 1 and 2 also give two positives. Changing 2 leaves 1 wrong. A fresh comparison of the proposed record with the reference can prevent a false clearance. This is a further round and may require a full scan by the custodian. If the reference copied the original mistake, even that comparison can fail. The method establishes agreement with the reference, not historical truth or permission to change a record.

## Scope, prior work and reproduction

This is an application of established interval group testing. [Cicalese and Amgarten Quitzau](https://www.math.uni-bielefeld.de/ahlswede/workshop/quitzau.pdf) describe nonadaptive and two-stage testing with intervals and faulty replies. [Discriminating Codes in Geometric Setups](https://doi.org/10.4230/LIPIcs.ISAAC.2020.24) studies separating points with geometric ranges. The [earlier observer example](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/6d216047c286fd7a68ce41984f0dd7a4cbba106b/artifacts/observer-attribution/README.md) recovers labels from a faithfully encoded history. Here a label may already be misplaced. The present worked comparison combines an interval length cap, repeated reads and a separate replacement requirement. No claim of field priority, real-world error frequency or operational savings.

An RGD.cx companion article, “Two Yeses Can Hide Two Wrong Credits,” presents the three-claim ambiguity and seven-claim reply/read comparison. Its site source was committed and pushed on 26 December 2026 at revision `61ed0aa126ba2f74f0fbc01d16497a0790470d5d`. The site was not deployed; no live route is asserted.

Run [check.py](check.py) with Python 3.10 or later and assertions enabled. It enumerates every subset of distinct intervals with one through n tests for n from 1 through 6. It checks coverage, distinct replies for each admissible error set and minimum total lengths at every feasible q. Repeating a test cannot add information in the noiseless model. A separate generator checks every construction through n = 32. Expect “PASS 21 exhaustive settings, 5533 constructions”.

Initial version for the Richard George Davis research programme. AI-assisted original text, examples and checker. Independent AI challenges derived the test bounds and checked the total-length construction. No human specialist review, machine-checked proof or field validation.
