# Missing-slot blank article source map

Status: `source map`

Ledger basis: `d057d2dc9471d95f79f5e3017d35f43cae1edd63`

Companion site source: [When a Blank Keeps the Record](https://github.com/RichardGeorgeDavis/rgd.cx/blob/0643a8a5ff5c5a94cdb48e8e26d03f5b653a8e89/data/manual-articles/when-a-blank-keeps-the-record.md), with its [featured image](https://github.com/RichardGeorgeDavis/rgd.cx/blob/0643a8a5ff5c5a94cdb48e8e26d03f5b653a8e89/public/media/articles/when-a-blank-keeps-the-record-featured.png). The site source is marked `published` and pushed. No build or deployment occurred, so the route's live availability is not asserted.

## Question and bounded claim

Question: under a fixed displacement bound, how does retaining the location of one missing finished job affect the number of distinct dispatch labels required to identify every survivor?

Bounded claim: with n dispatches and positive integer displacement bound d, a complete sequence and a sequence that preserves one known blank each require at least `min(n, 2d)` distinct labels. If one finished job is removed and the gap is closed, the minimum is `min(n, 2d + 2)`. The counts concern label alphabet size only, assume exact recovery for every allowed order and missing position, and do not price storage or transmission of the blank.

## Claim-to-source map

| Article claim | Primary evidence at the pinned Ledger commit | Scope or limitation |
|---|---|---|
| The four-job example with labels A, B, C, A yields B, A, A, C under order 2, 1, 4, 3; deleting either A gives B, A, C with different survivors. | [`README.md`, lines 5–9](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/d057d2dc9471d95f79f5e3017d35f43cae1edd63/artifacts/missing-slot/README.md#L5-L9). | Jobs stay within one finishing position of dispatch; the example is an illustration of ambiguity, not the minimum-label design. |
| The complete, known-blank and compacted-deletion minima are `min(n, 2d)`, `min(n, 2d)` and `min(n, 2d + 2)`. | [`README.md`, lines 13–21](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/d057d2dc9471d95f79f5e3017d35f43cae1edd63/artifacts/missing-slot/README.md#L13-L21). | The blank position can be anywhere and is revealed; correctness is required for every allowed execution. The count excludes schedule and order costs. |
| The complete-sequence spacing bound follows from ordered equal-label occurrences, with a swap witness below spacing `2d`; a blank is restored from dispatch counts. | [`README.md`, lines 25–29](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/d057d2dc9471d95f79f5e3017d35f43cae1edd63/artifacts/missing-slot/README.md#L25-L29). | At exact spacing `2d`, finishing intervals can touch at a slot, but distinct jobs cannot occupy it together, so the order is forced. One blank's label is recovered by count subtraction. |
| After compaction, surviving rank lies in the enlarged displacement interval; spacing `2d + 2` suffices, and a closer equal-labelled pair gives an indistinguishable deletion witness. | [`README.md`, lines 31–35](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/d057d2dc9471d95f79f5e3017d35f43cae1edd63/artifacts/missing-slot/README.md#L31-L35). | Ranks are finite and clipped at batch boundaries. The result is about one deletion after finishing and a closed gap. |
| The checker covers label partitions for `1 ≤ n ≤ 7` and `1 ≤ d ≤ min(n,3)` and separately tests all blank positions in six-job cyclic plans. | [`README.md`, lines 45–51](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/d057d2dc9471d95f79f5e3017d35f43cae1edd63/artifacts/missing-slot/README.md#L45-L51); [`check.py`, lines 28–50](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/d057d2dc9471d95f79f5e3017d35f43cae1edd63/artifacts/missing-slot/check.py#L28-L50). | The finite checker supports the enumerated cases; the general result is proved in the README. Its six-job blank check uses `d = 1, 2, 3`. |
| The evidence is an AI-assisted derivation and checker; separate AI analyses challenged the bounds and checked small cases. | [`README.md`, line 56](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/d057d2dc9471d95f79f5e3017d35f43cae1edd63/artifacts/missing-slot/README.md#L56). | No formal verification, human review, priority or field-performance claim. Repository reuse terms apply. |

## Evidence class and change boundary

This map documents a derivative RGD.cx article. It adds no research result, checker change, evidence class or artifact version. The article's site `published` status records the repository source state only; no deployment or live-route claim is made.
