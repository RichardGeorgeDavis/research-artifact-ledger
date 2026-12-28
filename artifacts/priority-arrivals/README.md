# When a new instruction takes priority

Version 0.1.0 · 28 December 2026 · Finite proof and executable check

A desk follows the first available instruction. A says close, B says open. With neither available, the desk closes. With only A available, it also closes. Even a list of answers to every possible withdrawal cannot distinguish these circumstances.

Now make B available. The first desk opens. The second stays closed. A had been invisible in every answer because it agreed with the fallback. It matters because it outranks B.

## What changed in the handover?

In the [withdrawal model](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/d4e87ac1e33243e6c2bb89a4e128d03835a449bb/artifacts/priority-records/README.md), a successor could only remove names. Here a notice can make names available too. The priority order, n ≥ 1 named binary instructions and a permanent fallback are public and fixed. The original available subset is hidden. A successor gets one deterministic record, no access to the original, and must answer every allowed notice exactly.

Each notice sets disjoint groups on and off, at most r names in total, 0 ≤ r ≤ n. Setting a name to its existing state is allowed and costs one. Each question starts from the same original. Only the winning bit is requested.

## One arrival suffices to test all arrivals

Fix the off set D. Record the winning bit after those withdrawals. If any budget remains, record how far down the order an opposite instruction could still take precedence. Specifically, use the last opposite-bit position before the survivor, counting all catalogue positions, or zero if none. Place the fallback last and number names from one.

Only the earliest forced-on name matters. It flips the recorded bit exactly when it has the opposite bit and lies at or before that boundary. With no arrivals the recorded bit stands.

Conversely, withdrawal answers give the bits. To recover a boundary, try each opposite name alone as an arrival. If it belongs to D, remove it from D before switching it on. The resulting state is the one after D with that name added back. The test stays within budget. The last name that flips the bit is the boundary. Consequently two originals agree on every permitted notice exactly when they agree on notices with at most one arrival. This reduces the test family. It does not make all the stored rows necessary.

## The largest number of distinct answer tables

Across catalogues of length n, the exact maximum is

**M(n,r) = Σₖ₌₀ʳ C(n,k) + C(n−1,r)**

where C counts subsets and is zero when the requested size exceeds the population. The worst catalogue therefore needs exactly the ceiling of log₂ M bits in a fixed-width record. Distinct tables require distinct messages. An agreed enumeration of the possible tables attains that width.

**Upper bound.** Keep the first r available names, or all of them if fewer. In the latter case the whole original is known. With r names kept, store the bit that would win after removing all r. To reach anything beyond the kept names, a notice must spend its whole allowance removing them. Otherwise the first surviving kept name and earliest arrival settle the answer. Each size-r prefix has at most two possible tail bits. A prefix ending at position n has only the fallback. Thus an extra possibility occurs for at most C(n−1,r) prefixes. At r = 0 the empty prefix permits at most two answers.

**Attainment.** Alternate the bits, ending with the opposite of the fallback. Every size-r prefix avoiding n has both tail choices, by including or omitting n with no other tail names. For equal prefixes with different tails, withdraw the prefix. For unequal stored lists let j be the first position where membership differs. Withdraw their q common earlier names. Here q < r. One original now selects j. If the other gives the same bit, force on j+1 as well. It has the opposite bit and wins only in the other original. If j = n, the fallback already separated them. This covers shorter lists too. At zero budget both outputs occur.

| Catalogue with fallback 0 | Withdrawals only | Both kinds of change, by budget from 0 to n |
|---|---|---|
| 1010 | 2, 5, 6, 6, 6 | 2, 6, 8, 8, 8 |
| 010101 | 2, 8, 22, 36, 42, 43, 43 | 2, 12, 32, 52, 62, 64, 64 |

For six alternating instructions and budget two, allowing arrivals increases the count from 22 to 32. Both still fit in five bits. At budget one the width rises from three to four. A distinction in behaviour need not change storage width.

## Scope and checks

A previously unavailable name is already in this catalogue. A wholly new name, a reordered list, changed instruction text, notices guaranteed to change state or a demand for the winner's identity changes the problem. The counts describe information, without a claim about encoding speed, actual storage savings or priority in the literature.

An accompanying [RGD.cx article source](https://github.com/RichardGeorgeDavis/rgd.cx/blob/b8584af404bcf3ad3e3aa85c386781d12e4aeeb0/data/manual-articles/the-quiet-instruction-that-can-block-a-new-one.md) explains the model for a wider audience and includes a conceptual cover image. It is marked published in RGD.cx source but has not been deployed; no live route is asserted.

Run [check.py](check.py) with Python 3.10 or later and assertions enabled. It enumerates every binary catalogue of lengths one through six, both fallbacks, all budgets, hidden subsets and notices. It checks decoding, boundary recovery, equivalence in both directions, the upper bound and alternating attainment. The two mixed rows precede PASS 1536 19347200. The withdrawal columns come from the earlier linked proof and checker.

Initial version for the Richard George Davis research programme. Original AI-assisted proof, examples and code. Independent AI checks reproduced the mixed rows and challenged both arguments. No human specialist review or field trial. Cite this version and commit. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues). Repository reuse terms apply.
