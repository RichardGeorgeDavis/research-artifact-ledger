# A version-specific vector inconsistency in a wire-medium impedance derivation

Status: `source review`, `bounded derivation`, `independently checked` (AI)

Version: `0.1.1`

Last updated: `2026-11-26`

Author(s): Richard George Davis, with AI assistance disclosed below

## Question and intended use

Do the pinned arXiv manuscript and the journal-formatted article copy define the same wire-medium vector used in their dense-TEM impedance derivation, and what follows when each printed definition is substituted into the displayed fields? This note is for readers checking, teaching or implementing the source equations. It separates what each copy prints from the component-label mismatch shared by both.

## Claim supported

The two inspected copies differ in the printed x-component of the unit vector \(\hat u_p\): arXiv v1 gives \(+\cos\alpha\,\hat u_x\), while the journal-formatted copy deposited by ISCTE gives \(-\cos\alpha\,\hat u_x\). Substitution into each copy's displayed TEM fields and PEC condition yields opposite scalar functions for \(-E_x/H_y\) in the dense-TEM limit: \(+jA\tan\phi\) for arXiv v1 and \(-jA\tan\phi\) for the journal copy. Both copies' Eq. (22) instead print \(-E_y/H_x\), although their stated TM fields have \(H=H_y\hat u_y\), electric components in the xz plane, and tangential pair \((E_x,H_y)\); the printed component ratio is not defined for that stated polarisation. In the journal copy, the displayed vector pair is generally non-orthogonal and Fig. 2 depicts \(\hat u_p\) toward positive x, unlike the negative x-component in Eq. (11).

These are source-text and printed-equation findings. They do not identify the intended correction or establish a self-consistent corrected electromagnetic model.

## Evidence class and review status

This is a version-pinned source review plus an independently checked symbolic substitution. The coordinator visually inspected rendered pages from both PDFs and separately derived the limiting signs. An independent AI reviewer visually checked the source pages, vector dot products and signs; the requested model/effort was `gpt-6.1-sol / high`, but effective runtime identity and effort were not exposed for confirmation. No human specialist review, peer review, numerical solve, simulation or measurement is claimed.

## Sources and provenance

| Source or input | Version/date | Role in this artifact | Relevant claim or section | Access or rights notes |
|---|---|---|---|---|
| Mário G. Silveirinha, Carlos A. Fernandes and Jorge R. Costa, “Additional Boundary Condition for a Wire Medium Connected to a Metallic Surface,” [arXiv:0711.4515v1](https://arxiv.org/abs/0711.4515v1), [PDF](https://arxiv.org/pdf/0711.4515v1) | Submitted 2007-11-28; pinned v1 | Author manuscript source | Physical PDF pp. 9–13 and 18; Eqs. (11), (14), (15b), (17a), (19b), (22), and Fig. 2 | Source is linked, not redistributed. |
| IOP Publishing, [publisher-hosted article PDF](https://iopscience.iop.org/article/10.1088/1367-2630/10/5/053011/pdf) | Retrieved 2026-11-26 | Publisher-copy corroboration | Printed pp. 6–9 and 12; Eqs. (11), (14), (15b), (17a), (19b), (22), and Fig. 2 | Downloaded PDF inspected directly and compared page-by-page with the corresponding ISCTE deposit pages. Source linked, not redistributed. The publisher PDF includes cover matter and differs bytewise from the repository copy. |
| ISCTE repository record for the same article, [metadata](https://repositorio.iscte-iul.pt/entities/publication/0d0c5218-58b7-44b4-8029-e234171b7348/full) and [deposited journal-formatted PDF](https://repositorio.iscte-iul.pt/bitstreams/073a66a6-7823-416c-a836-664e581c2d7b/download) | Journal article identified as *New Journal of Physics* 10 (2008) 053011, DOI [10.1088/1367-2630/10/5/053011](https://doi.org/10.1088/1367-2630/10/5/053011) | Version comparison | Printed journal pp. 6–9 and 12; Eqs. (11), (14), (15b), (17a), (19b), (22), and Fig. 2 | The repository PDF is journal-formatted and identifies the published article; Version-of-Record status was not established in this review. The file is not publisher-hosted. Source is linked, not redistributed. |

## Authorship, chronology and prior work

The underlying article and equations are by Silveirinha, Fernandes and Costa. This note's source comparison and algebraic substitution were prepared by Richard George Davis with AI assistance; AI use contributed to source comparison, derivation checking and drafting. The independent reviewer was an AI reviewer, not a human subject specialist.

The 2008 article is the primary work for the wire-medium model and equations discussed here. The public Research Artifact Ledger index was checked on 2026-11-26 at `main` commit `caa87d8f41e94b3dfa1e902b535e123a51069d31` and contained no indexed artifact on this paper's vector/sign comparison. That bounded index check does not establish field-level novelty, priority or absence of other related work. No such claim is made.

## Method and reproduction

The arXiv and ISCTE PDFs were visually inspected as rendered images, with text extraction used only as a locator. The publisher-hosted PDF was additionally retrieved and visually inspected. Its printed pp. 6–9 and 12 match the corresponding ISCTE pages in rendered pixels. Publisher-hosted PDF SHA-256: `139262bc1e93a08dc2124bb280ab44fc73893e8c3605e72299ffafc7df28f73f`. Its bytes differ from the ISCTE deposit. ArXiv v1 PDF SHA-256: `185c27d853747de8dba751617055f2edea578c5fc0393043fb0b520944b7197c`. ISCTE-deposited journal-formatted PDF SHA-256: `7ad6cfb468daf84c2e819c3067b28b23c0822e1e3ff5b2773289db6b82387d17`.

For the vector comparison, Eq. (11) on arXiv physical p. 9 gives \(\hat u_\alpha=(-\sin\alpha,0,\cos\alpha)\) and \(\hat u_p=(+\cos\alpha,0,\sin\alpha)\), whose dot product is zero. Journal physical p. 7 gives the same \(\hat u_\alpha\) but \(\hat u_p=(-\cos\alpha,0,\sin\alpha)\), whose dot product with \(\hat u_\alpha\) is \(\sin(2\alpha)\); the vectors coincide at \(\alpha=45^\circ\). Journal Fig. 2 on physical p. 6 depicts \(\hat u_p\) toward positive x, while Eq. (11) gives it a negative x-component. No coordinate change resolving these differences is declared in the inspected passages.

For the sign substitution, put \(A=\eta_0\cos\alpha/\sqrt{\epsilon_h}\) and \(\phi=(\omega/c)\sqrt{\epsilon_h}T\sec\alpha\), with \(\cos\alpha\ne0\). Set the displayed TM amplitudes to zero, use Eqs. (14), (15b) and (17a), and apply the PEC condition (19b) at \(z=-T\). The two TEM amplitudes then obey \(B^-=B^+e^{2j\phi}\). Let \(s=+1\) for the arXiv vector's printed positive x-component and \(s=-1\) for the journal equation's printed negative x-component. Direct substitution gives, wherever the ratio is defined,

\[
-\frac{E_x(0)}{H_y(0)}=s\,jA\tan\phi.
\]

Thus the arXiv printed fields give \(+jA\tan\phi\), while the journal Eq. (11) vector substituted into the journal Eq. (17a) fields gives \(-jA\tan\phi\). Both copies' Eq. (22) scalar expression is \(+jA\tan\phi\). The result is a literal comparison of displayed equations, not a claim that all printed equations jointly define a corrected or physically validated model. At tangent poles the ratio is undefined; at tangent zeros it vanishes.

## Results

The inspected arXiv and journal-formatted copies share the Eq. (22) component labels \(-E_y/H_x\) even though those components are absent from the article's stated TM polarisation; both \(E_y\) and \(H_x\) vanish in the declared field description. Separately, the journal copy changes the printed \(\hat u_p\) x-component from positive to negative relative to arXiv v1 and its own Fig. 2. Substituting the two printed vectors into their respective displayed dense-TEM field formulas produces opposite signs for the geometry-consistent quotient \(-E_x/H_y\), with the journal result opposite its own Eq. (22) scalar expression.

## Limitations and unresolved issues

The ISCTE repository copy is not publisher-hosted. The publisher-hosted PDF was directly inspected in this update. No author intent, correction, erratum, publisher action, physical consequence, numerical consequence, implementation error, novelty, priority or peer-review outcome is established. A common orthogonal coordinate change preserves dot products and therefore cannot alone reconcile the displayed orthogonality difference; no nearby declared coordinate transformation was found. The sign calculation substitutes the printed vector and fields and applies the printed PEC condition; it is not a full electromagnetic consistency proof. No numerical solve, source-figure digitisation, full-wave reproduction, experiment or device assessment was performed. The Ledger does not assign an open reuse licence, and none is assigned by this note.

## Independent review

Reviewer and date: Independent AI reviewer, 2026-11-26; requested model/effort `gpt-6.1-sol / high`, actual runtime identity and effort unconfirmed.

Scope of review: Visual source check of vector definitions, field components, Eq. (22) labels, journal Fig. 2 direction, vector dot products, dense-TEM sign substitution and public Ledger index fit.

Findings and unresolved points: The packet's version-specific vectors, dot products and opposite \(\pm jA\tan\phi\) signs pass. The reviewer additionally verified that the journal figure depicts \(\hat u_p\) toward positive x while the journal Eq. (11) gives a negative x-component. It recommended a new, narrowly scoped artifact and no claim about intended correction or physical consequence.

## Change history

| Version/date | Change | Reason and evidence |
|---|---|---|
| 0.1.1 / 2026-11-26 | Added direct publisher-hosted PDF corroboration | Printed pp. 6–9 and 12 visually match the corresponding ISCTE deposit pages; no change to the bounded derivation or its limitations. |
| 0.1.0 / 2026-11-26 | Initial source-version comparison and symbolic substitution | Pinned arXiv v1 and ISCTE-deposited journal-formatted PDF; rendered-page check and independent AI source/arithmetic challenge. |
