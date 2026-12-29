# What must the process record say?

29 December 2026 · Supplement 0.1.1 to [Who checks the inspector?](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/aa87069ac9bc072cfed3e4344287d5edc9179d55/artifacts/inspector-stop/README.md)

Suppose you inherit five reports and a record of which inputs the reporters could access. Does that let you tell which reports to trust? For this finite example, the missing distinction is whether a particular shared route was used.

## Two executions, one transcript

Use the [original fault table](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/aa87069ac9bc072cfed3e4344287d5edc9179d55/artifacts/inspector-stop/README.md). Add one possible incident X that affects E, Q and R together in either history. At most one incident occurs in total. Affected reporters can answer arbitrarily, including truthfully. Each ordinary answer and each log read costs one.

| History | Incident | A | E | P | Q | R | X occurred |
|---|---|---|---|---|---|---|---|
| Chain | X | Chain | Ring | Chain | Ring | Ring | Yes |
| Ring | EA | Chain | Ring | Chain | Ring | Ring | No |

Every ordinary reply agrees across the rows. So does the statement that X was possible. Any exact repair must distinguish these rows. With all ordinary reports available, one reliable occurrence bit suffices. If X occurred, trust P. Otherwise take the majority of P, Q and R. The bit cannot replace the reports. With X active, EQR alone can imitate either history.

The log can itself be wrong under AB, BC, CD or DE, even if all four are allowed to affect it. P is then correct and the majority is correct, so either branch works. In contrast, a log that can fail under X can hide the first row. A log that can fail under EA can imitate it in the second row.

## Cost and limits

Four questions suffice even with a fixed list. With a truthful log, asking the log first permits stopping after two on the X branch. Worst-case adaptive cost remains four. Here is a lower bound.

Until asked about the log, give the ordinary replies in the table. Without the log the rows remain indistinguishable. If asked first, deny X and the original three-question lower bound applies. If asked second, deny X. For a first answer of chain from A or P, answer ring to a different second ordinary reporter other than P, and chain to P or the repeated reporter. A ring can use EA, and a chain can affect any one of E, Q or R. For a first answer of ring from E, Q or R, answer chain to any second ordinary question. The first reporter may fail in a chain and the second may fail in a ring. If the log comes third after two ordinary replies, confirm X when both questions addressed EQR, leaving either history possible. Otherwise deny X. Ring with EA still fits, and a chain can explain the at most one EQR answer by a single original incident. Repeating a truthful log adds nothing.

## What if the omitted incident affects a different group?

Vary the single new exposure set across all 31 nonempty subsets, one model at a time. With no log, 20 models permit exact decisions, ten permit only a safe refusal policy and one permits neither. Safe refusal requires a correct answer on both clean histories and forbids a wrong answer on any history. The smallest groups by inclusion that defeat exact certification are QR, EPR and AEPQ. Each includes every reporter unaffected by EA, AB or CD respectively. Equivalently the union of the two affected sets covers everyone. Every other defeating set contains one of these groups.

A reliable occurrence bit restores or preserves exact certification for every proper subset. If the incident occurs, choose any reporter outside it. Otherwise use the original rule. If everyone can be affected together, even the occurrence bit leaves both histories possible when it says yes. A log that can fail under the new incident cannot repair any pre-existing collision between that incident and an original fault. It can simply say no.

## Reproduce and interpret

Run [incident.py](incident.py) with Python 3.10 or later, using `python3 -B incident.py`. The first two lines give the counts and minimal groups above. The remaining lines test a protected log, exposure to X, exposure to EA and exposure to the four other incidents. Expect PQRL with adaptive depth four, no solution, no solution and PQRL with depth four. The search checks conflicting world pairs for fixed plans and recursively tests every informative next question for adaptive depth.

This synthetic extension combines the earlier separation argument with an observation about a process. [W3C PROV-DM on usage](https://www.w3.org/TR/prov-dm/#term-Usage) supplies vocabulary for recording use. [Byzantine quorum systems](https://users.ece.cmu.edu/~reiter/papers/1998/DC.pdf) provide related reasoning about overlapping failures. Neither source validates these exposure assumptions. The contribution is a worked example for auditors, with no priority, field reliability or general cost claim. The unit price excludes building and protecting the log. Timestamp drift, incomplete capture and simultaneous incidents require fresh analysis.

Original AI-assisted derivation and code for Richard George Davis. Separate AI checks addressed the counts, fault assumptions and four-question lower bound. No formal or human review claimed. Repository reuse terms apply. Cite this supplement, version and commit. This addition leaves the original example unchanged. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues).
