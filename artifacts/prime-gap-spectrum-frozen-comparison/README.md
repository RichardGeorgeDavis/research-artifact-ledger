# A frozen prime-gap spectrum fails its advancement rule

- **Version** 0.1.0
- **Prepared** 2026-12-15
- **Status** reproduced scoring and bootstrap, frozen ranking comparison, independent implementation check
- **Author** Richard George Davis

AI assisted the analysis and implementation. A separate implementation replayed the score intervals and verified the frozen selections against elementary prime labels. The model fitting and original forecast-generation process were not independently regenerated. No human specialist review is claimed.

## Question and bounded result

Does a low-frequency summary of the preceding 16 normalised prime gaps improve exact-next-prime ranking over a raw 16-gap model on the same candidate pool? On 4,615 frozen origins, the spectral model selected the exact next prime 740 times and the raw model 728 times. The gain was 12/4,615, or 0.260 percentage points. The paired 200-origin moving-block 95% interval was [−0.087, +0.650] percentage points. The predeclared advancement rule required +1 percentage point, a positive lower bound, and a spectral prime-valued rate at least the larger of the first-wheel and five-gap rates minus 1 percentage point. The first two conditions failed and the third passed, so the model did not advance.

First-wheel order selected the exact next prime 1,168 times. The five-gap median selected it 669 times and a fixed uniform draw 532 times. The eight-candidate pool covered 4,260 next primes. A missed next prime counts as a miss for every method. Prime-valued outputs are a different outcome, including cases where the chosen prime is not the immediate next prime.

## Frozen comparison

At origin p, write x_j=log(g_j/log(p_{j−1})) for gap g_j=p_j−p_{j−1}. The raw model uses the preceding 16 values. The spectral model uses their mean and sine/cosine coefficients for frequencies 1, 2 and 3 in chronological order. Both use linear ridge regression to predict log(g_next/log(p)), the same chronological fit/tune split and the same seven penalty values. Their feature dimensions differ. Predicted gaps rank the first eight integers n>p with gcd(n,210)=1 by absolute log-distance from the predicted gap, ties to smaller n. These model selections are frozen in [selections.jsonl](selections.jsonl).

Origins are every 105th prime beginning above 11,000,000, with origin ≤18,999,789 (equivalently below 18,999,790). Each row contains the origin followed by the raw, spectral, first-wheel, five-gap median and uniform selections. The uniform control uses Python Random seed 20261126. The five-gap median minimises the distance from the median of the last five raw gaps, ties to smaller n.

## Reproduction

Run `python3 verify.py` with Python 3.10 or later. The standard-library verifier checks the selection-file hash, reconstructs the origin sequence and primality labels with a sieve through 19,000,000, checks the three controls, and reproduces exact-next and prime-valued counts. It recomputes the paired non-circular moving-block intervals for lengths 100, 200 and 400 using 10,000 draws and seed 20261126. Percentiles use the nearest rank. It prints a COMPLETE result after all checks pass. [expected.json](expected.json) records the reference metrics and original evidence hashes.

The original analysis froze model selections before scoring the separate labels. This package reproduces scoring and checks the elementary labels; it does not refit the models or independently establish the original execution chronology. The intervals depend on assumptions about local stationarity and dependence. The range was cleared against a bounded local exposure inventory, not all possible prior exposure. The result is specific to this model, candidate pool and range. It does not disprove other spectral methods, establish equivalence, or predict future primes. No novelty or priority claim is made. No licence is assigned.

## Reader-facing article

[A Prime-Gap Spectrum Misses Its Advancement Rule](https://rgd.cx/articles/a-prime-gap-spectrum-misses-its-advancement-rule) explains the frozen comparison and its advancement gate. The [pinned RGD.cx article source](https://github.com/RichardGeorgeDavis/rgd.cx/blob/9721e64f86d0599f5c3ad591b09f4961fbd9c6ee/data/manual-articles/a-prime-gap-spectrum-misses-its-advancement-rule.md) records the editorial version. The site source is committed; this link does not establish deployment. The article adds no new model fit, forecast or independent human review.

## Change history

| Version | Change |
|---|---|
| 0.1.0 | Initial frozen scoring record and independent bootstrap replay. |
