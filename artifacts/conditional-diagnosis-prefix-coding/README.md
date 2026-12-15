# Conditional diagnosis preserves alerts with a shorter prefix code

- **Version** 0.1.1
- **Status** bounded derivation and exact synthetic enumeration
- **Author** Richard George Davis
- **AI assistance** AI assisted the derivation and verification. An AI source challenge checked the expected-length proof and delayed-block bound. No human specialist review is claimed.

## Reader question

For a designer comparing communication policies with the same immediate alert diagnosis, how much payload can a conditional code save, and what changes if delivery may be delayed?

## Model and output

A shared known bit X is observed through R1=X xor N1 and R2=X xor N2, with independent Bernoulli(epsilon) flips, 0≤epsilon≤1/2. Report Z=R1 xor R2 on each use. On an alert (Z=1), identify the channel that differs from X. On no alert, report agreement only. A double flip is invisible to Z, with unconditional probability epsilon².

The raw gated policy sends Z and, on an alert, both received bits. The conditional code sends 0 for no alert and 10 or 11 for the two alert diagnoses. It recovers R2 from R1 xor Z on alerts. With p=2 epsilon(1−epsilon), expected payload falls from 1+2p to 1+p bits per use. For 0<epsilon≤1/2 the three outcomes have probabilities 1−p, p/2, p/2. A binary instantaneous prefix code has either all lengths at least two or one length-one word. In the latter case its expected length is at least 2−max(1−p,p/2)=1+p. The proposed code attains the bound. At epsilon=0 the explicit reports both cost one bit per use; allowing known support to replace reports permits zero bits.

## Delayed output

For p in (0,1/2), the marginal entropy is H=h2(p)+p and the per-use excess is delta=1−h2(p)>0. Assign block lengths ceil(−log2 Q(y^n)) using the product design law Q over the three outputs. Kraft's inequality gives a prefix code. For any joint law P with the stated marginals, E_P[−log₂ Q(Yⁿ)] = nH by linearity of expectation. The ceiling adds less than one bit, so the expected length is below nH+1 even without independence. Any integer n>1/delta therefore beats the per-use expected payload. The decoder receives the ordered outputs after the block, so immediate alert timing is lost.

For epsilon=0.1, p=0.18 and H≈0.86007705. The general four-use bound is below 1.11007705 bits per use. Under independent uses, the supplied canonical Shannon-length code has exact expected rate 26/25=1.04 bits per use, compared with 1.18 for the immediate code. At p=1/2 the construction uses 1.5 bits per use, optimal for independent outputs. No matching lower bound is asserted for unspecified temporal dependence.

## Reproduction and limits

Run `python3 verify.py` with Python 3.10 or later. The standard-library verifier enumerates flip outcomes, constructs and checks all 81 four-use codewords at positive test probabilities, and checks exact rational results against [expected.json](expected.json). The verifier checks the weaker n(1+p)+1 bound for the independent sample; the analytic argument gives the general nH+1 marginal bound. The sample block rate assumes independent uses. The script checks the construction, not a physical communication system.

[Shannon, A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) supplies the established source-coding context. This is a bounded application of lossless coding. Framing, padding, buffering, incomplete blocks, latency, errors, energy and implementation cost are excluded. No empirical receiver benefit, unrestricted coding optimum, novelty or priority is claimed.
