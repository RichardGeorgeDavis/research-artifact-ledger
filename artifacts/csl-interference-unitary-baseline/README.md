# A printed unitary-baseline mismatch in a CSL interference comparison

Status: `source review`, `bounded derivation`, `independently checked` (AI)

Version: `0.1.1`

Last updated: `2026-11-26`

Author: Richard George Davis, with AI-assisted source analysis and writing.

## Question and intended use

Do the two matter-wave pattern expressions in Toroš and Bassi's pinned arXiv v2 agree when the collapse factor is set to its unitary value, and what bounds follow from their mass-proportional CSL coherence factor? This note is for readers checking or implementing that paper's source-level comparison. It distinguishes a printed equation mismatch from the separate damping law and its experimental interpretation.

## Claim supported

In the pinned source, Eq. (7) is not literally Eq. (15) with `D=1`: the detector-position phase coefficient differs, and the sign of the `L₂` quadratic-phase term is reversed. This is an apparent internal equation inconsistency in the inspected version, not an author-issued correction. For the bounded CSL comparison here, Eq. (15) with `D=1` is used as the unitary comparator and the printed Eq. (7) is retained as a mismatch.

For the mass-proportional CSL coherence factor in Eq. (53), let `A = λ(m²/m₀²)(t₁+t₂)` and `z = Δx/(2r_C)`. At finite `A>0` and finite nonzero `z`,

`exp(−A) < D_CSL(Δx) < 1`.

The continuous value at zero separation is `D_CSL(0)=1`, and the large-separation limit is `exp(−A)`, not zero. In the source's near-field grating expression, the zero harmonic is unchanged while nonzero harmonics are multiplied by their corresponding damping factors. None of this guarantees a detectable pattern difference for every apparatus.

## Evidence class and review status

This is a version-pinned `source review` and `bounded derivation`. The coordinator inspected rendered pages from the pinned PDF and derived the bounds from Eq. (53). An independent AI source-only challenge checked the Eq. (7)/(15) mismatch, the coherence-factor bounds and limits, and the pattern-scope qualifications. The reviewer could not inspect rendered screenshots; the coordinator separately visually checked the relevant PDF pages. No human specialist review, peer review, experiment or empirical bound is claimed.

## Sources and provenance

| Source or input | Version/date | Role in this artifact | Relevant claim or section | Access or rights notes |
|---|---|---|---|---|
| Marko Toroš and Angelo Bassi, “Bounds on Collapse Models from Matter-Wave Interferometry: Calculational details,” [arXiv:1601.02931v2](https://arxiv.org/abs/1601.02931v2), [full text](https://arxiv.org/html/1601.02931v2), [PDF](https://arxiv.org/pdf/1601.02931v2) | v2, 31 May 2017 | Primary source | §§II–III; Eqs. (7), (15), (49)–(53); PDF pp. 8–9 and 18–19 | Linked and paraphrased; source PDF is not redistributed. |

No code, data, figure or table is included. No open licence is assigned to this artifact or inferred for the source.

## Authorship, chronology and prior work

The matter-wave model and equations discussed here are by Toroš and Bassi. This source comparison and algebraic derivation were prepared by Richard George Davis with AI assistance. The independent source-only reviewer was an AI reviewer, not a human subject specialist.

The cited 2017 paper is the primary source for the expressions and model considered. The current public Research Artifact Ledger index was checked at `main` commit `45c89b900349600c13714a36c6afda4e8ea125e6`; it contained no CSL matter-wave baseline artifact. This bounded index check does not establish field-level novelty, priority or absence of other related work. No such claim is made.

| Event | Date | Evidence | What it establishes |
|---|---|---|---|
| Source version checked | 2017-05-31 | arXiv version record for v2 | Identity/date of the inspected source version |
| Private source review and independent challenge | 2026-10-25 | Pinned-source comparison and challenge record | Date and scope of this bounded review, not priority |
| First public appearance of this artifact | 2026-11-26 | Ledger commit [`7bf14d17a5a9c406416d633c1ee29c77b2f9c1e2`](https://github.com/RichardGeorgeDavis/research-artifact-ledger/commit/7bf14d17a5a9c406416d633c1ee29c77b2f9c1e2), which added this file | Public chronology only, not first conception or priority |

## Method and reproduction

Read Eq. (7) and Eq. (15) in the pinned version and compare the detector-position phase coefficient and the `L₂` quadratic-phase sign. Set `D=1` in Eq. (15); the resulting printed expression does not match Eq. (7) as printed. This comparison records the discrepancy without choosing an authorial correction.

For Eq. (53), write `z=Δx/(2r_C)` and use

`√π erf(z)/(2z) = ∫₀¹ exp(−z²s²) ds`.

For nonzero finite `z`, the integral lies strictly between zero and one. Thus the bracket in Eq. (53) lies in `(0,1)`, giving `exp(−A)<D_CSL<1` for finite `A>0`. Continuity gives `D_CSL(0)=1`; as `|z|` grows without bound, the integral tends to zero and `D_CSL` tends to `exp(−A)`. Expanding the integrand at small `z` gives a bracket `z²/3 + O(z⁴)`. These are algebraic consequences of the pinned equation, not fitted or measured results.

## Results

The pinned source supports a source-level warning: Eq. (7) must not be silently substituted for Eq. (15) at `D=1` as if their printed forms were identical. The CSL factor strictly attenuates each nonzero finite separation when its rate and propagation duration are positive, with a finite large-separation limit. In the selected near-field expression, the zero harmonic remains unchanged. A pattern-level or observable difference depends on the geometry, contributing separations and measurement; experimental resolvability is not established.

## Limitations and unresolved issues

- The apparent Eq. (7)/(15) mismatch is not an author correction; the intended correction is unknown.
- The result is limited to the specified single-particle paraxial expressions and the pinned source version.
- No likelihood, parameter point, apparatus, dataset, environmental-decoherence control, detector uncertainty, experiment or sensitivity was assessed.
- No unique outcome, general Born-rule derivation, general solution to the measurement problem, empirical bound, physical result, novelty or priority claim follows.
- The independent reviewer verified equation and algebra scope but could not inspect PDF screenshots; the coordinator's separate visual check does not turn that review into a human specialist review.

## Independent review

Reviewer and date: Independent AI source-only reviewer, 2026-10-25; requested `gpt-6.1-sol / high`, effective serving identity and effort unconfirmed.

Scope: pinned Eq. (7)/(15) comparison; Eq. (53) coherence-factor bounds and limits; Eq. (49) harmonic scope; no apparatus-specific detectability.

Findings: The reviewer found the equation mismatch and verified the stated bounds. It cautioned that a changed kernel does not guarantee a changed pattern in every apparatus, that the zero harmonic is unchanged, and that the large-separation limit is `exp(−A)`, not zero. The coordinator separately visually checked the pinned PDF pages identified above.

## Change history

| Version/date | Change | Reason and evidence |
|---|---|---|
| 0.1.1 / 2026-11-26 | Replaced the pending first-public-appearance placeholder with the actual initial commit | Public Git history identifies commit `7bf14d17a5a9c406416d633c1ee29c77b2f9c1e2` as the commit that first added this file; chronology is not priority evidence |
| 0.1.0 / 2026-11-26 | Initial bounded source comparison and derivation | Pinned arXiv v2 visual readback and independent public-source challenge |
