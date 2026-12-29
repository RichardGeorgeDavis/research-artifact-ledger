# Reconstruction-alarm article source map

Status: `source map`

Ledger basis: `caa082e8fc183ddc0e0724a38dffdd1251c5b9e9` · artifact `0.1.0`

Companion site source: [When a Reconstruction Cannot Check Its Own Assumption](https://github.com/RichardGeorgeDavis/rgd.cx/blob/84396111c121365f3b2b5a07e4af42a98cca679c/data/manual-articles/when-a-reconstruction-cannot-check-its-own-assumption.md), with its [featured image](https://github.com/RichardGeorgeDavis/rgd.cx/blob/84396111c121365f3b2b5a07e4af42a98cca679c/public/media/articles/a-reconstruction-cannot-check-its-own-assumption-featured.png). The site source is marked `published` and pushed. No build or deployment occurred, so no live route is asserted.

## Question and bounded claim

Question: in a finite dispatch model with a claimed displacement limit, how many distinct labels are needed to identify jobs under that limit, identify compliant jobs while detecting failures, or detect failures alone?

Bounded claim: for `n` dispatch positions, claimed limit `d` and an outer failure limit `D` with `d < D ≤ n − 1`, the three respective minima are `min(n, 2d)`, `min(n, d + D + 1)` and `min(n, d + D + 1, 2(n − 1 − d) + 1)`. The alarm must reject every violation within the outer limit and no compliant order. These are guarantees in the stated synthetic model, not claims about a real process or monitor.

## Claim-to-source map

| Article claim | Primary evidence at the pinned Ledger commit | Scope or limitation |
|---|---|---|
| The labels `A, B, A` can match both a compliant identity order and a violating reverse order. | [`README.md`, lines 5–7](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/caa082e8fc183ddc0e0724a38dffdd1251c5b9e9/artifacts/reconstruction-alarm/README.md#L5-L7). | The example uses three jobs and displacement limit one. It illustrates ambiguity; it is not an impossibility claim for all label plans. |
| Identity recovery under compliance, recovery plus exact alarm, and detection alone have different label minima. | [`README.md`, lines 11–21](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/caa082e8fc183ddc0e0724a38dffdd1251c5b9e9/artifacts/reconstruction-alarm/README.md#L11-L21). | `D` is a separately justified outer limit on the failures the alarm must cover. A sufficient label plan can detect violations; the article does not claim otherwise. |
| For six jobs with `d = 4`, three labels suffice for detection while six are required to identify compliant jobs. | [`README.md`, lines 34–43](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/caa082e8fc183ddc0e0724a38dffdd1251c5b9e9/artifacts/reconstruction-alarm/README.md#L34-L43). | This is a finite instance of the stated formulas; it does not establish operational performance. |
| A visible blank preserves location information; silent deletion can leave compliant and violating histories with the same surviving sequence even with unique identifiers. | [`README.md`, lines 45–51](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/caa082e8fc183ddc0e0724a38dffdd1251c5b9e9/artifacts/reconstruction-alarm/README.md#L45-L51). | The impossibility follows from the specified one-deletion construction. It is not a general claim about every receiver or any record with additional evidence. |
| A pre-deletion trusted bit can separate the cited cases but does not recover arbitrary missing identities. | [`README.md`, lines 49–51](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/caa082e8fc183ddc0e0724a38dffdd1251c5b9e9/artifacts/reconstruction-alarm/README.md#L49-L51). | Producing and associating the bit requires access to actual dispatch identities and original finishing ranks; operational trust is not established. |
| The checker enumerates label partitions up to renaming against permutations for `n = 3…7`, covering 15,547 partition/limit combinations; it does not simulate the monitor. | [`README.md`, lines 53–57](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/caa082e8fc183ddc0e0724a38dffdd1251c5b9e9/artifacts/reconstruction-alarm/README.md#L53-L57); [`check.py`, lines 18–51](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/caa082e8fc183ddc0e0724a38dffdd1251c5b9e9/artifacts/reconstruction-alarm/check.py#L18-L51). | Finite exhaustive checking supports the encoded cases and minima; it is not formal verification or a substitute for the written argument. |
| The work is AI-assisted and has no formal verification, human review, field-performance evidence or priority claim. | [`README.md`, line 61](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/caa082e8fc183ddc0e0724a38dffdd1251c5b9e9/artifacts/reconstruction-alarm/README.md#L61). | Repository reuse terms apply. |

## Evidence class and change boundary

This map documents a derivative RGD.cx article. It adds no research result, checker change, evidence class, license or artifact version. The article's site `published` status records the repository source state only; no deployment or live-route claim is made.
