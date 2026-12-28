# When the check itself can be wrong

28 December 2026 · Version 0.1.0 · Finite proof and exhaustive examples

A successor asks where three records ended up. The replies are **1, 2, 2**. One destination appears twice. The successor has detected a problem after checking every record. Which answer should change?

Suppose the true destinations, in record order, must be one of 123, 213, 132 or 231. These are the four possibilities in [one earlier register](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/2c2e4ade885f733da1ec39b9f3bf77813a054f17/artifacts/shared-exception/README.md). They have different patterns of records staying in place. Either 123 or 132 could have produced the replies above with one error. A fresh check of row 2 settles it if the first error has already spent the whole allowance.

## What is being counted?

One lookup names one row and returns a digit from 1 to 3. The register stays fixed. We must recover the pattern of retained positions, which here also identifies the assignment. For now at most one reply in the entire exchange may be wrong, including repeats. There is no probability model.

| Required guarantee | Least lookups in the worst case |
|---|---:|
| Identify with reliable replies | 2 |
| Identify on clean replies, otherwise allow rejection but never a wrong decision | 3 |
| Correct one erroneous reply with feedback | 4 |
| Correct one erroneous reply with all questions fixed first | 5 |

Any two reliable rows identify the third. No single row distinguishes four possibilities. To allow rejection, ask all three and reject invalid assignments. Two clean replies cannot suffice for this guarantee, even with feedback. With a chosen first row, two assignments have the same first reply. If the second question distinguishes them, changing that reply can impersonate the other clean history.

## Why four if we can wait?

Ask all three rows once. Keep assignments that disagree in at most one place. If none fit, the premises have failed. If only one fits, return it. Otherwise exactly two remain. Indeed three permutations cannot be pairwise one swap apart, since a swap changes parity. Distinct surviving permutations differ in exactly two places and each disagrees once with the observed replies. Ask any row where they differ. The fourth reply must be reliable.

Three cannot guarantee correction. Pad any shorter strategy to three questions, ignoring extra answers. Each assignment needs seven different transcripts, one clean plus two ways of changing the answer at each of three times. They are distinct by the time and value of the first deviation, even when the next question depends on the past. Four assignments require 28 transcripts and only 27 exist.

## Why five if we must decide what to ask in advance?

To correct one wrong reply, the clean transcripts of two different answers must differ in at least three places. Otherwise one observed transcript can be within one change of both. Conversely, three differences prevent such an overlap.

The pairs 123 and 213, 123 and 132, and 132 and 231 differ on row pairs 12, 23 and 13 respectively. With row counts a, b and c, each of a+b, b+c and a+c must be at least three. Summing gives at least five lookups. Counts 2, 2, 1 work because every two assignments differ on at least two rows.

## When a whole source may be wrong

Now allow one source to corrupt all its replies, with every other source accurate. Assume each source can report any row. Count row lookups as before. A fixed plan must separate different answers on at least three **distinct sources**. Two sources can give the same apparent disagreement under opposite choices of which source is wrong. Three separating sources leave at least one truthful witness common to any two proposed explanations.

With just three sources, each must distinguish every assignment on its own. Two rows per source suffice and are necessary, costing six. Four sources can attain five. Ask A for row 1, B for rows 1 and 2, C for row 2 and D for row 3. Any pair of rows is covered by at least three sources. A second display of the same cached result is still one source. Without an independently justified bound on faulty sources, unanimity alone offers no such guarantee.

## Evidence and scope

Run `python3 -B check.py` with Python 3.10 or later. [The checker](check.py) tests the feedback strategy for all assignments, times and digit replacements, searches fixed source plans and reports the four costs above and [None, None, 6, 5, 5] for one to five sources. Repeating a row within a source cannot improve the fixed source guarantee. The counting argument supplies the adaptive lower bound.

[Function-correcting codes](https://arxiv.org/abs/2102.03094) develop protection of a function of a message. Here the permitted questions are existing row lookups. [Test cover](https://arxiv.org/abs/1212.0117) gives related separation context. This worked comparison changes the unit of failure while holding the register fixed. No priority, field reliability or human review claimed.

Initial AI-assisted note and synthetic code for the Richard George Davis research programme. Independent AI enumeration checked the single-reply costs. The coordinator derived the arguments and checked the source plans. Repository reuse terms apply. Cite version and commit. Report corrections via the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues).
