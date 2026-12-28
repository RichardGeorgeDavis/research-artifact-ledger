# Which backup can change the answer?

Version 0.1.0 · 28 December 2026 · Finite derivation and executable check

A desk uses the first available instruction in priority order. A says open, B says close, C says open. If nobody answers, the desk closes. A successor receives a summary and no access to the original availability list.

Suppose A and C are available. The desk stays open after any single withdrawal. If all three are available, withdrawing A closes it. The same notice works in both cases. Adding a backup can make a decision less stable.

## What the successor needs

Both parties know the ordered list of n names, each fixed binary answer and a permanent fallback bit. Any subset may be available. A notice removes up to r named providers, 0 ≤ r ≤ n, and can name absent providers. A deterministic summary must give the first surviving bit for every allowed notice. Each question starts from the original subset. The output identifies no person.

Keep the available names in order. Group consecutive equal answers into runs, including the fallback at the end. Record whole runs while their cumulative removal would expose a changed answer within budget. Keep the bit now at the front as the terminal bit. For any notice, use the first recorded name left, or the terminal bit if none remains. The remaining allowance cannot get past the terminal run to a different answer.

Why is this exact? The empty notice gives the current bit. If a change is possible, every notice producing it must remove the entire leading run. Removing just that run works. Thus the table of answers identifies its unique smallest changing notice. Restrict to notices containing those names, deduct their number and repeat until the table is constant. The table recovers the record and the record recovers the table. Distinct records therefore require distinct messages.

## Counting feasible records

Write f for the fallback. Count the empty prefix once for f and once more if more than r names give the opposite bit. For each length k from 1 through r and final position j from k through n, let t be the opposite of the bit at j. Add **C(j−1,k−1)** if either condition holds.

- The fallback is t.
- More than r−k names strictly after j give t.

Here C counts choices of the earlier names. The final recorded run must expose t. If the fallback differs from t and the successor can remove every later t within the remaining allowance, t cannot be constant. Conversely, keep precisely the chosen prefix and, when needed, enough later t names to outlast that allowance. All recorded switches can be reached by removing at most k names. The same reasoning with zero names recorded proves the empty case.

For total M the minimum fixed width is the ceiling of log₂ M bits, including zero for one possible table. Indexing the feasible records attains it. This counts information, with no claim about fast indexing or implementation cost.

A tempting shortcut counts any later opposite answer. With bits 0,1 and fallback 0, two withdrawals are allowed. Keeping just the first name as a prefix with terminal 1 would predict 1 even after both names disappear. Only three tables exist. The remaining allowance matters at every switch.

| Ordered bits before fallback 0 | Message counts as r rises from 0 to n |
|---|---|
| 1010 | 2, 5, 6, 6, 6 |
| 010101 | 2, 8, 22, 36, 42, 43, 43 |

## Limits and reproduction

The [threshold example](../exclusion-records/README.md) counts support. Priority can reverse an answer several times. The selection rule is a simple [decision list](https://pmc.ncbi.nlm.nih.gov/articles/PMC2330334/). The question here concerns its behaviour on bounded withdrawals. New arrivals, changed priorities, new answers or requests for the selected name require a fresh analysis. Accumulating withdrawals require a budget for the union.

An accompanying [RGD.cx article source](https://github.com/RichardGeorgeDavis/rgd.cx/blob/0de354dd67de2fac53cf3f14158c8f993e6d8fde/data/manual-articles/which-backup-can-change-the-answer.md) explains the example for a wider audience. It is marked published in RGD.cx source but has not been deployed; no live route is asserted.

Run [check.py](check.py) with Python 3.10 or later and assertions enabled. It compares direct first-survivor lookup, decoding, equivalence in both directions and the count for all binary lists and both fallbacks through six names. Expect the two rows and PASS 1538 2353946.

Initial version for the Richard George Davis research programme. AI-assisted original argument, examples and code. Independent AI checks challenged the proof and reproduced the rows. No human specialist review, field trial or priority claim. Cite this version with its commit. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues). Repository reuse terms apply.
