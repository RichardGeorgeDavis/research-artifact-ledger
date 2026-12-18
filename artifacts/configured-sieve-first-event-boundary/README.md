# A protected residue changes the first-event ranking

- **Version** 0.1.1
- **Status** bounded mathematical derivation and exact certificate checks
- **Author** Richard George Davis
- **AI assistance** AI assisted the derivation and checking. An independent AI challenge reconstructed the inequalities and certificates. No human specialist review is claimed.

## Question

Does the first candidate always maximise the probability of being the first survivor in a particular origin-conditioned random sieve? This is a question about a configured probability law. It makes no prediction of the next actual prime.

## Law and result

For a prime z define T(z) as the product of q/(q−1) over primes q≤z, and Θ(z)=1/T(z). Let z(n) be the largest prime with T(z)≤log n. The product grows without bound, since its Euler expansion contains the harmonic sum through z.

Take a prime origin p with p≡199 modulo 210. Fix forbidden residue zero for q=2,3,5,7. For other primes q≤z(p), draw a forbidden residue uniformly from the q−1 residues other than p modulo q. For q>z(p), draw uniformly from all q residues. Draw independently across primes. The candidate p+h survives when it avoids the forbidden residue at every prime q≤z(p+h). The first eight positive offsets with gcd(p+h,210)=1 are 10, 12, 22, 24, 28, 30, 34 and 40, indexed from zero.

Write Aᵢ for survival, Sᵢ=P(Aᵢ), and Fᵢ=P(Aᵢ and no earlier candidate survives). The selector maximises F₀ through F₇, with ties going to the smaller index. The probability of no survivor is reported separately and is outside this maximum.

If log p>100, then F₂>F₀. If log p>220, then F₂ is strictly larger than every other candidate probability. These are sufficient bounds for this residue class. They do not identify the smallest counterexample or the overall mode when no survivor is included.

## Derivation

Put Q=z(p), Zᵢ=z(p+hᵢ), and r the first prime after Q. The cutoff gives T(Q)≤log p<T(Q)r/(r−1). The same relation holds at each candidate with its own next prime. Since T(97)≤97, log p>100 implies Q≥97 and r≥101. Thus Θ(Q)<101/(100 log p).

Let B be the product of (q−2)/(q−1) over primes 11≤q≤Q. For q≤Q above the wheel, a candidate whose offset is divisible by q is protected by the excluded origin residue. Otherwise its survival factor is (q−2)/(q−1). For q>Q up to Zᵢ the factor is (q−1)/q. Hence Sᵢ=B bᵢ Θ(Zᵢ)/Θ(Q), where the eight bᵢ are 1, 1, 10/9, 1, 1, 1, 16/15 and 1. The protected offsets are 22 and 34.

For j=0,1 the cutoff inequalities give Sⱼ/S₂<(909/1000) log(p+22)/log(p+hⱼ). The logarithm ratio is below 1001/1000 because log(p+22)−log(p+hⱼ)≤12/(p+10), log p>100 and p>220. Thus Sⱼ/S₂<909909/1000000. For j=3,4,5,7 monotonicity of Zᵢ gives Sⱼ/S₂≤9/10. For j=6 it gives S₆/S₂≤24/25.

For j=0,1, condition on A₂. At q=11, candidate 2 is protected and candidate j survives with probability 9/10. For each prime 13≤q≤Q the two offsets have distinct nonzero residues, so the conditional survival factor is (q−3)/(q−2). At later primes the factor is at most one. Independence across moduli gives P(Aⱼ|A₂)≤R, where R=(9/10) times the product of (q−3)/(q−2) over primes 13≤q≤Q. Comparing each factor with (q−1)/q gives R<(69993/16000)/log p, using T(11)=77/16.

The union bound yields F₂≥S₂(1−2R). For log p>100 this gives F₂/S₂>730007/800000, which exceeds 909909/1000000 by 10399/4000000. Since F₀=S₀, the first conclusion follows. For log p>220 the lower bound is 153637/160000>24/25. Every competing Fⱼ≤Sⱼ, so candidate 2 uniquely wins among the eight.

The strict margins between the bounds, after division by S₂, are 10399/4000000 for the comparison with candidate 0 at log p>100 and 37/160000 for the largest competing upper bound at log p>220. These are margins between inequalities, not measured probability differences. The selector uses shared forbidden draws across candidates and excludes the no-survivor outcome from its maximum.

## Certified examples

The origins 519·2^145+1 and 2013·2^320+1 are both 199 modulo 210. Their logarithms exceed 100 and 220 respectively, using log 2>56/81>11/16. The first two terms of the positive series 2(1/3+1/81+⋯) for log 2 give the stated lower bound. Both have a base-7 Proth certificate. For N=k·2^m+1 with positive odd k<2^m, the congruence 7^((N−1)/2)=−1 modulo N forces every prime divisor ℓ to satisfy 2^m dividing ℓ−1. Thus ℓ≥2^m+1>√N, proving N prime. The first example certifies F₂>F₀ and the second certifies the unique candidate maximum. Neither example is claimed minimal.

Run the following from the repository root.

    python3 artifacts/configured-sieve-first-event-boundary/verify.py

The script checks the wheel, rational constants, both logarithmic lower bounds and modular certificates. It does not expand the enormous cutoff products or calculate full probability distributions. The proof supplies the general comparison.

## Context and limits

[Banks, Ford and Tao](https://arxiv.org/html/1908.08613v3) introduce the random-residue sieve and cutoff in §1.3. The fixed wheel, origin conditioning and eight-candidate selector are the configuration analysed here. The paper does not assert this ranking rule. [Holt](https://arxiv.org/html/2405.03540v1) studies biases in a different deterministic-sieve setting. Related residue and consecutive-prime models are discussed by [Ash and co-authors](https://sites.bc.edu/rob-gross/wp-content/uploads/sites/88/2020/01/ABGS.pdf) and [Lemke Oliver and Soundararajan](https://lemkeoliver.github.io/papers/16-primebias.pdf).

The [finite census](../bft-first-event-census/README.md) found first-index selection throughout its fixed interval. That observation is compatible with the theorem above. The contribution here is the explicit boundary for the configured law. The proof uses standard product comparisons, a union bound and Proth certificates. A bounded literature comparison did not establish field novelty or priority. No actual-prime forecasting advantage, complete cutoff enumeration or smallest counterexample is established.
