# The exact D=1 Gaussian-prime component maximum

Status: `bounded derivation`, `reproduced`, `independently checked`

Version: `0.1.1`

Last updated: `2026-11-26`

Author(s): Richard George Davis, with AI-assisted derivation and preparation

## Question and intended use

What is the largest connected component in the graph whose vertices are Gaussian primes in `Z[i]` and whose edges join points at Euclidean distance one? This worked example is for readers studying bounded-step walks on Gaussian primes, finite quotient certificates and the difference between a general certificate bound and a sharper fixed-instance argument.

## Claim supported

For the exact D=1 step set `{(1,0),(-1,0),(0,1),(0,-1)}`, every component of the Gaussian-prime graph has at most three vertices, and this maximum is attained. The graph consists of four three-vertex paths and isolated vertices.

## Evidence class and review status

The exact maximum is a bounded mathematical derivation from Gaussian divisibility, the norm and the four lattice steps. An independent AI review checked the parity classification and neighbour cases on 15 October 2026. Requested reviewer settings were `gpt-6-astra / high`; serving telemetry is unavailable. This is not a human specialist review, peer review, Lean formalisation or novelty assessment.

The accompanying finite periodic certificate has been reproduced by the portable checker in this artifact. It certifies a separate sieve-graph result: 2,304 allowed residues modulo 65, in 243 components, with maximum periodic component size 580. The certificate also yields a generic Gaussian-prime restoration bound of 270,416, and a sharper certificate-derived bound of 37,136. Both bounds are conservative for this exact D=1 graph; the parity proof gives the exact maximum 3. The certificate and its bounds do not prove the universal finite-sieve premise for other values of D.

## Sources and provenance

| Source or input | Version/date | Role in this artifact | Relevant claim or section | Access or rights notes |
|---|---|---|---|---|
| OpenAI, *Bounded-Step Walks on Gaussian Primes*, [pinned manuscript](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/build/main.tex) | Manuscript dated 2026-09-26; repository commit `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb` | Supplies context for the broader bounded-step theorem on the classical Gaussian moat problem | Context only; this artifact proves only the elementary fixed case D=1 | Public source; no manuscript text is reproduced |
| Ilan Vardi, “Prime Percolation,” *Experimental Mathematics* 7 (1998), [DOI 10.1080/10586458.1998.10504373](https://doi.org/10.1080/10586458.1998.10504373); [author-linked original PostScript](https://www.lix.polytechnique.fr/Labo/Ilan.Vardi/prime_percolation.ps) | 1998; §7, printed p. 285 | Reports largest component 580 for Gaussian integers coprime to 130 with diagonal steps of length √2 | Prior source for the same infinite periodic graph as the D=1 sieve graph, under the affine isomorphism below; not a Gaussian-prime component count | Public source; the original PostScript locator was checked; no text is reproduced |
| D=1 certificate and its verification record | Private result record dated 2026-10-15; certificate SHA-256 `ea92b6b17ea3989f3e2482e126c7e4da043c5678a18d11a25ded3409e4d0bede` | Finite periodic quotient certificate and restoration-bound calculations | Separate certificate demonstration described above | The JSON is a project-generated finite certificate; no private paths or notes are included |
| Gaussian-integer parity, units and norm argument | Self-contained derivation below | Exact component classification | Exact maximum 3 | Elementary derivation; no third-party text reproduced |

## Authorship, chronology and prior work

The Gaussian moat problem is classical; the cited manuscript supplies the broader theorem context used here. Vardi's 1998 paper reports the 580 largest-component count for the periodic coprimality graph with step length √2. The map `F(z)=(1+i)z+65` sends the D=1 sieve graph to that infinite graph: it maps the set coprime to the selected Gaussian factors over 5 and 13 bijectively onto Gaussian integers coprime to 130, and sends unit steps to diagonal steps of length √2. It sends period lattice `65 Z[i]` to `65(1+i) Z[i]`, not to `130 Z[i]`. Independent review enumerated both quotients and found maximum 580, with 2,304 vertices/243 components modulo 65 and 4,608 vertices/486 components modulo 130, and no nonzero cycle displacement in either. Thus 580 is a reproduced known periodic-graph result, not a new mathematical finding. This artifact records a portable certificate, checker and explicit restoration arithmetic as a worked example; no novelty or priority claim is made.

| Event | Date/time and zone | Evidence and immutable identifier | What this date establishes |
|---|---|---|---|
| First retained private record of the D=1 certificate | 2026-10-15; local record date | Retained research record and the certificate hash listed above | The date of that retained record only; not first conception or priority |
| Cited manuscript's stated date and pinned snapshot | Manuscript dated 2026-09-26; repository commit `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb` | Pinned OpenAI/math manuscript | The manuscript's stated date and the cited source version; not an exhaustive priority search |
| First public appearance of this artifact | 2026-11-26; public commit `918dfc400a73a0e9aea2c4314baba8d3bdd74320` | Repository history | Public repository chronology only |

The cited manuscript supplies the broader theorem context. Vardi's §7 is direct prior work for the same infinite 580-vertex periodic coprimality graph under the map above. This does not make 580 an exact maximum for the Gaussian-prime graph; the parity proof below gives that distinct fixed-case result. The cited manuscript's historical references beyond Vardi were not independently inspected here. No exhaustive search for earlier treatments of the elementary D=1 prime graph or the certificate implementation was performed. No novelty, originality or priority claim is made.

## Method and reproduction

Let `z=a+bi`. Since

`z/(1+i) = ((a+b)+(b-a)i)/2`,

`1+i` divides `z` exactly when `a+b` is even. A Gaussian prime divisible by `1+i` must be an associate of `1+i`, because it is irreducible. Thus the only even-coordinate-sum Gaussian primes are the four associates `(1,1)`, `(1,-1)`, `(-1,1)` and `(-1,-1)`. Every unit lattice step changes the parity of `a+b`, so every edge has one of these four vertices as an endpoint.

For each `(s,t)` with `s,t ∈ {−1,1}`, the four neighbours of `(s,t)` are `(0,t)`, `(s,0)`, `(2s,t)` and `(s,2t)`. The first two are Gaussian units, not primes. The latter two have norm 5, so they are Gaussian primes. The eight norm-5 neighbours are distinct. No edge can join two odd-parity primes, and no other even-parity Gaussian primes exist. Therefore the entire graph is four disjoint three-vertex paths plus isolated vertices. The path `2+i — 1+i — 1+2i` attains size 3.

To reproduce the finite certificate check, run from this directory with Python 3.10 or later:

```sh
python3 verify-certificate.py
```

The checker exhaustively reconstructs the allowed residues modulo 65, verifies every listed component and integer potential against all four labelled steps, confirms coverage and zero winding, and checks both the original and refined restoration-bound arithmetic. Expected final output includes `PASS` with `Q=65`, `allowed=2304`, `components=243`, `maximum=580`, `original_bound=270416` and `refined_bound=37136`.

The checker validates the finite certificate and the displayed restoration arithmetic. It uses explicit runtime checks, so validation remains enabled when Python optimisation is requested. It does not encode or formally verify the parity proof of the exact maximum 3; that proof is given above and was independently reviewed as stated in the review section.

## Results

The certificate uses `P={(5,2,1),(13,3,2)}` and `Q=65`; the allowed residue graph has 2,304 vertices, 243 components and maximum component size 580. Let `E` be the 16 associates of `2+i`, `2−i`, `3+2i` and `3−2i`, the four Gaussian factors selected by this sieve. A Gaussian prime excluded by one of these factors must be its associate, by irreducibility; hence every target prime outside `E` lies in the allowed periodic graph. With `f=|E|=16` and degree `Δ=4`, the original generic restoration expression is `max(Q², f(1+ΔQ²)) = 270,416`. Replacing the periodic component bound `Q²` by the certified maximum `M=580` gives the sharper certificate-derived expression `max(M, f(1+ΔM)) = 37,136`. For this restoration step, a target component avoiding `E` lies within one certified periodic component and has at most `M` vertices; one meeting `E` contains at most `f` exceptional vertices and can touch at most `Δf` components of the remaining graph, each of size at most `M`. These calculations concern how the finite certificate bounds the target graph.

The direct parity classification is stronger for this fixed graph: its exact maximum component size is 3. The three numbers 270,416, 37,136 and 3 arise from distinct arguments and must not be presented as interchangeable bounds or as evidence for the general theorem.

## Limitations and unresolved issues

This is a fixed D=1 result. It establishes no case for D>1, no universal finite-sieve existence result, no validation of the complete source theorem, no Lean or kernel check, no new prime prediction, no relation to ordinary rational-prime prediction, and no novelty or priority claim. The independent review was AI-only and did not constitute qualified human mathematical review. The finite certificate does not supply the exact maximum proof; the latter is an elementary argument inspected separately.

## Independent review

Reviewer and date: Independent AI mathematical review, 2026-10-15; an independent AI package review, 2026-11-26; and an independent public-source/map review, 2026-11-26. Requested settings were `gpt-6-astra / high`, `gpt-6.1-sol / high` and `gpt-6.1-sol / high`, respectively; runtime telemetry is unavailable.

Scope of review: D=1 parity classification, Gaussian-prime neighbour cases, certificate-derived restoration refinement and exact component maximum; plus the Vardi 580 source locator, affine graph equivalence, quotient-lattice distinction and independent finite censuses.

Findings and unresolved points: The reviews checked the exact parity classification, independently reconstructed the finite certificate using a different residue condition, confirmed the component counts and restoration arithmetic, and reviewed the final exceptional-set explanation. The first package review identified that `assert` checks could be disabled by Python optimisation; the checker now uses explicit runtime checks, and the second review rejected seven corrupted certificates under `python -O`. The third review checked the original PostScript and corrected the 580 locator to printed p. 285 (the earlier challenge packet said p. 286); it established the affine equivalence, noted that the mapped period lattice is `65(1+i)Z[i]` rather than `130Z[i]`, and independently found 580 as the maximum in both finite quotients with zero winding. Thus 580 is known prior work for the equivalent periodic graph. The independent review did not audit the shipped checker or certificate encoding. No human specialist review, source-theorem audit, formalisation, exhaustive novelty search or D>1 result is claimed.

## Change history

| Version/date | Change | Reason and evidence |
|---|---|---|
| 0.1.0 / 2026-11-26 | Initial bounded artifact | Private D=1 certificate, restoration derivation and independent parity review; no novelty or priority claim |
| 0.1.1 / 2026-11-26 | Added source-qualified Vardi antecedent and exact affine/period-lattice crosswalk for the 580 periodic maximum; corrected public-appearance chronology | Independent check of Vardi's original PostScript and both residue quotients; distinguishes the known periodic result from the exact Gaussian-prime maximum 3; no priority claim |
