# A finite threshold leaves a bounded QMUPL Born-weight error

Status: `source review`, `bounded derivation`, `independently checked` (AI)

Version: `0.1.0`

Last updated: `2026-11-26`

Author: Richard George Davis, with AI-assisted source analysis and writing.

## Question and intended use

How close are the finite-threshold first-exit probabilities in the specified QMUPL spin-pointer model to the corresponding projective Born weights? This note gives readers a uniform error bound for that model's two-branch effective-time calculation and distinguishes eventual exit in effective time from an outcome reached by a fixed physical deadline.

## Claim supported

In the pinned Bassi–Salvetti source, the effective-time signed log-amplitude ratio satisfies

`dX = tanh(X) ds + dW`,

with generator `L = (1/2)∂² + tanh(x)∂`. For initial `|x|<b`, `b>0`, let the positive outcome be first exit at `+b`. Since `h(x)=tanh(x)` satisfies `Lh=0`, the exit probability is

`P₊(x) = 1/2 [1 + tanh(x)/tanh(b)]`.

The projective positive-branch Born weight is `w₊(x)=1/2[1+tanh(x)]`. Their absolute difference obeys

`|P₊(x)-w₊(x)| = |tanh(x)|[1/tanh(b)-1]/2 < 1/(exp(2b)+1)`.

The right side is the supremum over the open interval `|x|<b`; it is not attained there. At the source's `b=50`, the uniform bound is `3.72007597602083596…×10⁻⁴⁴`. This quantifies a finite-threshold approximation in the named model; it is not an exact Born-rule derivation for general measurements.

The first exit is finite almost surely in effective time. With `g(x)=x tanh(x)`, one has `Lg=1`; stopping at exit or time `s` gives `E(s∧τ)=E[g(X_{s∧τ})]-g(x)≤b tanh(b)-x tanh(x)`, hence `Eτ<∞`. This effective-time result alone does not guarantee exit by a fixed physical measurement duration.

## Evidence class and review status

This is a version-pinned source review and bounded stochastic/algebraic derivation. An independent AI challenge checked the source identity and equation locators, generator, harmonic function, finite-exit argument, optional-stopping step, probability formula, strict pointwise bound, unattained supremum, exponential identity and value at `b=50`. No independent human specialist review, empirical validation, experiment or peer review is claimed.

## Sources and provenance

| Source | Version/date | Role | Relevant scope | Access or rights notes |
|---|---|---|---|---|
| A. Bassi and D. G. M. Salvetti, “The quantum theory of measurement within dynamical reduction models,” [arXiv:quant-ph/0702011v2](https://arxiv.org/abs/quant-ph/0702011v2), [full text](https://arxiv.org/html/quant-ph/0702011v2) | v2, 16 May 2007 | Primary source | §§IV.2–IV.3; Eqs. (43), (47)–(59) | Linked and paraphrased; source text is not redistributed. |

No code, data, figure or table is included. No open licence is assigned to this artifact or inferred for the source.

## Method and reproduction

For `h=tanh`, use `h'=sech²` and `h''=−2 tanh·sech²` to obtain `Lh=0`. For `g=x tanh(x)`, direct differentiation gives `Lg=1`. Before applying optional stopping to `h(X)`, the `g` identity bounds the expected stopped exit time and proves almost-sure finite exit; the stopped `h` process is bounded. At exit, continuity gives `Xτ∈{−b,+b}`, so `tanh(x)=E[tanh(Xτ)]=(2P₊−1)tanh(b)`. Subtract the projective weight to obtain

`|P₊−w₊| = |tanh(x)|(1/tanh(b)−1)/2`.

Because `|tanh(x)|<tanh(b)` on the open interval, the difference is strictly below `(1−tanh(b))/2=1/(exp(2b)+1)`. Values approach this bound as `x→±b`, so it is a supremum, not a maximum. Substitution of `b=50` gives the stated decimal value.

The paper separately defines the physical clock through `s(t)=λ∫X_sep(u)²du` and supplies a measurement-window approximation and tail estimates. A fixed-deadline claim needs a validated clock value and an upper bound on `P(τ>s(t*))`; the eventual-exit probability can exceed the positive exit probability by that remaining tail. In the paper's specified post-interaction evolution, the separation decays exponentially, so the accumulated effective clock is finite. No unlimited physical time or deadline guarantee is inferred here.

## Limitations

- The result is limited to the paper's spin-½ von Neumann measurement with its specified Gaussian pointer, QMUPL dynamics, initial state, effective clock and two threshold outcomes.
- Effective-time eventual exit is not an empirical prediction that a physical apparatus reaches that threshold by a chosen duration.
- The finite bound is not zero, and the source-specific calculation does not derive Born weights for other measurement classes, models or probability measures.
- No apparatus sensitivity, experimental data, general measurement-problem solution, novelty or priority claim follows.
- The independent reviewer checked the bounded public-source mathematics, not empirical adequacy or field-wide prior art; requested model/effort telemetry was not available.

## Independent review

Reviewer and date: independent AI source-only reviewer, 2026-11-26; requested `gpt-6.1-sol / high`, effective serving identity and effort unconfirmed.

Finding: the mathematical claims pass after two wording/metadata corrections. The reviewer identified the correct arXiv title and authors and clarified that the bound is an unattained supremum over the open starting interval. It independently verified the finite-exit and optional-stopping argument, sign convention, exact `b=50` value and physical-clock limitation. No broader Born-rule conclusion is supported.
