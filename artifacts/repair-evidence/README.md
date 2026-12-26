# Which bit should survive a repair?

Version 0.1.0 · 26 December 2026 · Finite worked example for maintainers of reproducible research

A repair can make four different histories look identical. If the next reader will need to know what went wrong, the best time to save that distinction may be just before fixing it.

## A two-file handover

A verifier V and its expected results E must match a trusted release. Suppose either file, both or neither can differ. The recipient has an earlier report that does not distinguish the possibilities. A sender who can inspect the files sends one fixed-length message. The recipient can replace whole files from trusted copies, without querying the old files again. Count the message separately from inspection, replacement and validation. No failures during replacement are modelled.

If only changed files may be replaced, four different actions are required. Two bits are necessary and sufficient. If both files may always be replaced, zero bits suffice for restoration. Neither conclusion depends on how the four histories arose.

Now allow at most one unnecessary replacement. A single action fails because the case where both files differ forces replacement of both, which is forbidden when neither differs. One bit suffices. Three different questions work.

| Question | If no | If yes | Largest number of histories behind one answer |
| --- | --- | --- | ---: |
| Does anything differ? | Leave alone | Replace both | 3 |
| Does V differ? | Replace E | Replace both | 2 |
| Does E differ? | Replace V | Replace both | 2 |

Each row is sufficient. None of the three questions determines either of the others. There is a minimum length without a unique least informative sufficient record. A record recoverable from both independent file indicators would be constant on all four states.

## The next reader

Suppose the next reader inherits just that bit and the restored files. Which files originally differed? All restored copies are identical. For any answer shared by m histories, an informed sender must retain at least m distinct additional labels for exact diagnosis. Numbering those histories locally suffices. The worst additional fixed length is the ceiling of log₂ of the largest m.

The first question costs two more bits in the worst case. Either file question costs one more. Without a surviving source for those extra labels, diagnosis is impossible on an ambiguous answer. If touching an intact bundle is forbidden, the first question is forced up to relabelling. The clean state must have a message to itself. That restriction raises the two-stage worst case from two to three bits. Sending the full diagnosis at once still takes two if the first-message limit is removed.

## What gets written

Use the byte counts of [two release files](https://github.com/RichardGeorgeDavis/research-artifact-ledger/tree/d2e6644d3f827ac1e38ae5451121c45432d5ebd9/artifacts/synthetic-syndrome-model-comparator), 8,419 for verify.py and 4,624 for expected.json. Count the bytes of each replacement once, over one instance of each state. There is no deployment frequency assumption.

| Rule | Bytes across four cases |
| --- | ---: |
| Exact file indicators | 26,086 |
| Ask about V | 35,334 |
| Ask about any difference | 39,129 |
| Ask about E | 42,924 |
| Always replace both | 52,172 |

Asking about V minimises this sum among one-bit policies under the one-extra constraint. For an independent argument, one action must replace both. The other must serve the clean case, so it replaces neither, V alone or E alone. Use it wherever feasible to minimise bytes. These choices give precisely the three rows of the first table. Different frequencies, inspection prices, patch writes or permission to read during repair can change the choice.

## Method and limits

Run [policies.py](policies.py) with Python 3.10 or later. It enumerates 256 deterministic action tables and independently checks the binary messages and decoders. State and action masks use 2 for V and 1 for E. Expect minimum message counts 4, 2, 1 for zero, one and two spare replacements, five distinct two-action tables with one spare, and a final PASS. This checks the finite model. It does not run the linked scientific comparison or estimate field performance.

The one-sided allowance is the asymmetric covering problem in [Cooper, Ellis and Kahng, Asymmetric binary covering codes](https://people.math.sc.edu/cooper/codes.pdf). An action covers a changed set if deleting at most the allowed number of its ones yields that set. The [earlier decision comparison](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/df6d95d22a37b5d01c7e74131ccd58c2a542bf73/artifacts/correction-regret/README.md) asks about error with records already given. Here the message is chosen before restoration, and a later diagnostic question distinguishes equally short messages. This is an application of known ideas, with no priority claim.

Richard George Davis research programme, 26 December 2026. AI-assisted derivation and code. Independent AI review challenged the repair assumptions and checked the source version distinction. The coordinator verified the finite cases. No human specialist review or formal verification. Original prose and code, no third-party data reproduced and no open licence granted. Initial version. Cite the file and commit. Report corrections through the repository issue tracker.
