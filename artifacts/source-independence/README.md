# Can we trust the witnesses to describe their own sources?

28 December 2026 · Version 0.1.0 · Synthetic example and finite decision-tree search

Five outlets agree about a register. Did they work independently? They could all report the truth whether or not two of them share a source. Even checking every entry will not settle that question.

We can ask a narrower question. Can the same upstream error affect both A and E? To answer it, assume we know the possibilities and specify who can reliably distinguish them.

## A chain with one uncertain link

The register is one of 123, 213, 132 or 231. Each digit gives the destination of one old row, as in [the preceding example](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/3dbdaffe8f354c1a83a0b96ed45a4e8c5019aca6/artifacts/fallible-checks/README.md). Every outlet knows the register and which of these two arrangements holds.

- Chain. A single fault may affect A and B, B and C, C and D, or D and E.
- Ring. The same possibilities apply, plus E and A.

At most one such pair can be affected throughout. Either or both members can answer arbitrarily, even when asked about the arrangement. Others tell the truth. One question asks one outlet for one digit or for the chain-or-ring answer. We charge one unit either way. The snapshot does not change. This is a model of shared failure, with no probabilities attached.

## Minimum worst-case questions

| Required answer | Fixed questions | Choose after replies | Fixed with safe refusal | Choose after replies with safe refusal |
|---|---:|---:|---:|---:|
| Which arrangement? | 5 | 4 | 2 | 2 |
| Which register? | 10 | 5 | 4 | 3 |
| Both | 15 | 6 | 6 | 5 |

Safe refusal requires the right answer on every clean exchange. Otherwise the recipient may refuse but must never give a wrong answer. For example, ask A and C which arrangement holds. They cannot both be affected. Accept agreement, decline on disagreement. Repeating a question at the same suspect outlet offers no such protection.

Only A and E may look like the obvious people to ask. If both say “chain”, the chain can be real or the closing link can be precisely what compromised both answers. Even unlimited questions restricted to those two cannot always distinguish these histories.

## Why five fixed reports?

Any four outlets fit inside the union of one chain pair and one ring pair. Remove any one vertex from the ring. The remaining four form a path. Its two disjoint end pairs cover them and at most one of the pairs uses the closing link. In the chain history let the affected chain pair report “ring”. In the ring history let the other pair report “chain”. Every queried outlet among the four can give identical replies in both histories. Hold the register constant. No register question breaks this ambiguity. All five reports suffice because at least three are truthful.

For the register, allow the ring in both histories. If two assignments give different clean replies on at most four outlets, two permitted pairs can again conceal the differences. Every outlet therefore needs to distinguish all four assignments by itself. Any two rows work and no single row does. Ten questions suffice. The two fixed lower bounds add because one can hold either answer constant and make even the affected outlets answer truthfully about that field. With safe refusal, two non-neighbouring outlets can each report the arrangement and two rows. The checker establishes minimality.

## Why feedback changes the price

The same possible failure must explain all replies, across both kinds of question. A discrepancy about the register can restrict who is still able to lie about the arrangement. Separately optimising the two interviews would budget four plus five. A joint interview needs six in the worst case.

[The checker](check.py) starts with all register, arrangement and affected-pair possibilities, including no fault. For each question and every reply it keeps precisely the possibilities where the outlet is affected or the reply is true. A state is solved when the requested answer is constant. In refusal mode it can also stop if no clean explanation survives. At depth d a strategy exists exactly when some question leaves every possible reply branch solvable at depth d−1. A branch that retains the entire state cannot improve worst-case depth. Searching from depth zero gives the table, including failure at one less. These are finite computational bounds. Run `python3 -B check.py` with Python 3.10 or later. The output shows fixed plans with ? for an arrangement query, sequential depths, the two known-arrangement controls and PASS.

The model assumes truthful outlets can see the actual arrangement. If every outlet merely reads the same unverified declaration, the answer can be unknowable. A trusted outside inspection of the closing link answers the arrangement question in one step under this two-option promise. It does not demonstrate statistical independence, rule out an unlisted shared origin or prove that a fault occurred.

## Context and checks

[Byzantine quorum systems](https://malkhi.com/files/byzquorums-STOC1997.pdf) provide related work on sets of possible failures. [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) describes how to record derivations. This example prices questions about the failure arrangement itself. It makes no claim of priority or measured reliability.

RGD.cx companion: [What Matching Reports Cannot Reveal About Their Sources](https://github.com/RichardGeorgeDavis/rgd.cx/blob/91873393a2b0b9405632aae6920b902310586c1d/data/manual-articles/what-matching-reports-cannot-reveal-about-their-sources.md). The site source is marked `published` and includes a conceptual featured image; this source commit does not establish that the route is deployed or live.

Initial AI-assisted example and code for the Richard George Davis research programme. A second implementation checked the mandatory arrangement and joint depths and the known-arrangement controls after correction of its reply domain. No independent human or formal verification. Repository reuse terms apply. Cite version and commit. Report corrections via the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues).
