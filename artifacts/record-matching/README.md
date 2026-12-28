# When the only match is wrong

28 December 2026 · Version 0.1.0 · Finite argument and synthetic checks for people handing over linked records

A register has two old rows A and B and two new rows 0 and 1. Both records continue. The true links are A to 0 and B to 1. A filter admits every pair except B to 1.

There is still a complete assignment. It is unique. It is wrong on both rows.

A recipient who sees only the filtered list can confirm that the assignment follows from it. The missing piece is the reason to trust the list itself. A single independently preserved B to 1 link would expose the fault. Re-running the assignment on the same list cannot do that.

## What the list can establish

Allow each old row one listed destination or no match, with each destination used at most once. Assume the list contains every true link. Suppose independent evidence guarantees at least L continuing rows. Allow every assignment satisfying those rules. Let m be the largest possible number of links.

- If m is less than L, report inconsistent premises.
- Otherwise a specific link is required exactly when removing it leaves a maximum below L. Any surviving assignment of size L or greater witnesses that the link can be absent. If none survives, every permitted assignment includes it.
- When L is less than m, no individual link is required. Remove that link from a largest assignment if present. At least L links remain.

Choosing L equal to m because the software found m links silently adds an assumption about continuity. Even a correct count cannot rescue an incomplete list, as the two-row example shows.

## How much must the recipient ask?

Take four old rows A, B, C and D. Their respective lists are {0,1}, {0,1}, {1,2} and {2,3}. One trusted lookup gives the actual destination of a chosen old row, including a definite absence. Fix the rows to ask in advance. Require a correct answer for every permitted assignment.

| Minimum continuing L | Possible assignments | Required links | Lookups for all identities | Lookups to decide whether A and B occupy 0 and 1 in either order |
|---|---|---|---|---|
| 0 | 44 | 0 | 4 | 2 |
| 3 | 16 | 0 | 4 | 2 |
| 4 | 2 | 2 | 1 | 0 |

At four, only D can occupy 3. That leaves C for 2. A and B may trade places without changing the answer to the last question. At three, start with the identity assignment and delete any one link. An unqueried row could be the deleted one. Either A or B disappearing changes the last answer. Asking about both settles it. The same witnesses work at zero.

For any question, a set of lookups works precisely when it separates every two permitted assignments giving different answers. Otherwise a recipient sees the same replies in both cases. Conversely, if the condition holds, all assignments consistent with the replies give the same answer. This also works for several questions together by comparing answer vectors. It says nothing about finding the cheapest adaptive interview or recovering records outside the list.

## Scope and reproduction

[Earlier grouping example](../grouping-survival/README.md) assumes stable identities. Here the correspondence itself is uncertain. [Statistics Canada](https://www150.statcan.gc.ca/n1/pub/12-605-x/12-605-x2017001-eng.htm) discusses missed links during candidate selection. [Tassa](https://arxiv.org/abs/1107.4711) treats edges in some maximum matching. [Sadinle](https://arxiv.org/abs/1601.06630) models uncertain linkage statistically. This example counts possibilities without assigning probabilities. Its contribution is a worked handover test combining candidate coverage, a lower bound and two different decisions. No claim of priority or measured effectiveness.

Run `python3 -B check.py` in this directory with Python 3.10 or later. [The checker](check.py) enumerates assignments and fixed query subsets, prints the four counts for each bound and ends in PASS. No external data. Independent AI challenges checked the deletion argument and separately enumerated the four-row case. No human specialist review or formal verification.

Initial AI-assisted note and original synthetic code for the Richard George Davis research programme. Repository reuse terms apply. Cite this version and commit. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues).
