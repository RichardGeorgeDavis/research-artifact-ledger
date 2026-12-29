# Inspector-stop process-record article source map

Status: `source map`

Ledger basis: `26234042ef48bdf7b408704f83969454ef180d19`

Companion site source: [What Must the Process Record Say?](https://github.com/RichardGeorgeDavis/rgd.cx/blob/d8b26c6ce16b5aaf64a0a76c707833cb34ba58bd/data/manual-articles/what-must-the-process-record-say.md), with its [featured image](https://github.com/RichardGeorgeDavis/rgd.cx/blob/d8b26c6ce16b5aaf64a0a76c707833cb34ba58bd/public/media/articles/what-must-the-process-record-say-featured.jpg). The site source is marked `published` and pushed. No build or deployment occurred, so the route’s live availability is not asserted.

## Question and bounded claim

Question: in the finite inspector-stop model, when does a process record distinguish two histories that produce the same ordinary reports, and when can faults in that record restore the ambiguity?

Bounded claim: for the stated pair of histories, a reliable bit recording whether X occurred separates their identical ordinary transcripts. Its usefulness depends on the stipulated exposure sets; a log that may fail under X or EA cannot support exact certification in the EQR example. This is a synthetic finite result, not an empirical claim about logs, auditors, institutions or real-world reliability.

## Claim-to-source map

| Article claim | Primary evidence at the pinned Ledger commit | Scope or limitation |
|---|---|---|
| The chain-with-X and ring-with-EA worlds produce identical ordinary reports but different occurrence values. | [`incident.md`, lines 9–16](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.md#L9-L16); [`incident.py`, lines 12–18](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.py#L12-L18). | At most one incident total; affected reporters may answer arbitrarily, including truthfully. X’s possible status is not the same as its occurrence. |
| With all five reports, use P if X occurred and otherwise the majority of P, Q and R. | [`incident.md`, lines 16–18](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.md#L16-L18); original exposure table in [`README.md`, lines 23–30](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/README.md#L23-L30). | The rule applies to the listed observations and faults only. It is not an independently validated audit procedure. |
| Log exposure to AB, BC, CD or DE preserves the EQR decision; exposure to X or EA defeats exact certification. | [`incident.md`, lines 18, 22–24](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.md#L18-L24); [`incident.py`, lines 43–46](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.py#L43-L46). | The Python search checks the finite model; it cannot establish how an actual log is exposed. |
| Across 31 possible non-empty X-exposure groups, 20 models allow exact decisions, ten safe refusal only and one neither; QR, EPR and AEPQ are inclusion-minimal groups defeating exact certification. | [`incident.md`, lines 26–30](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.md#L26-L30); [`incident.py`, lines 33–42](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.py#L33-L42). | The groups are varied one model at a time. Safe refusal requires correct answers on both clean histories and forbids a wrong answer in every history. |
| Four questions suffice in a fixed plan and the adaptive worst case remains four; asking the log first permits a two-question stop on the X branch. | [`incident.md`, lines 22–24](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.md#L22-L24); [`incident.py`, lines 43–46](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/incident.py#L43-L46). | Each ordinary answer and log read costs one; the stated unit cost excludes constructing and protecting the log. It is not a general cost result. |

## Reproduction and evidence class

The pinned `incident.py` uses Python 3.10 or later and no dependencies. Run `python3 -B incident.py` from the artifact directory. The separate [`check.py`](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/26234042ef48bdf7b408704f83969454ef180d19/artifacts/inspector-stop/check.py) checks the original finite reporter menus. These deterministic enumerations reproduce results under their encoded assumptions; they are not formal verification, human specialist review, empirical data or validation of the exposure model. The source claims no priority or field reliability.

This map documents a derivative site article. It adds no new research claim and does not change the artifact version or evidence class.
