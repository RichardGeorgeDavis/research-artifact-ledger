# A stronger baseline changes a synthetic syndrome comparison

- **Version:** 0.1.1
- **Prepared:** 2026-12-15
- **Status:** synthetic demonstration, reproduced, independently checked by AI
- **Author:** Richard George Davis
- **AI assistance:** AI assisted the implementation and analysis. A separate AI refit checked the frozen observations and score summaries. No human specialist review is claimed.

## Question

When a constrained common-mode mixture predicts four possible syndrome counts, does its improvement over an independent-only model survive comparison with an unrestricted categorical fit? This example is for readers designing model comparisons. It illustrates how the conclusion depends on the comparator and source law.

## Construction

For k=0,1,2,3 let B_k(e) be the Binomial(3,e) mass and let q_k(e,g)=(1-g)B_k(e)+g B_k(1-e). Fit e and g on the grid 0, .005, …, .5 by multinomial training likelihood. The independent-only comparator fixes g=0 on the same e grid. The categorical comparator uses the four unsmoothed training proportions. The grid search and categorical estimator have different costs and dimensions, so this is an accuracy comparison without equal-compute controls.

Four source laws were frozen: mixture (e=.1,g=.02), independent (e=.1,g=0), weak identification (e=.45,g=.3), and categorical (.65,.10,.15,.10). Each has 500 pairs of separately drawn 1,000-trial training and test count vectors. The test vector is used only for scoring. These are synthetic pseudorandom observations, not empirical measurements. The original generator used NumPy default_rng with seed 20261016. The frozen count records are included; the verifier refits them without NumPy and does not replay the random generator.

## Result

In the misspecified regime mean test multiclass Brier losses were 0.5347233080 for categorical, 0.5583519757 for mixture and 0.6794928116 for independent-only. Categorical beat mixture in all 500 pairs, and mixture beat independent-only in all 500. In the weak-identification regime independent-only scored 0.6904052639 against mixture 0.6904692659, despite a mixture source. All four regimes, paired differences, Monte Carlo standard errors, source errors and win/tie/loss counts are in [expected.json](expected.json). Smaller loss is better.

For forecast p and test proportions f, the score is 1 + sum(p_k²) − 2 sum(p_k f_k). This is the mean squared distance to a one-hot outcome. See [Brier's original probability-forecast score](https://doi.org/10.1175/1520-0493%281950%29078%3C0001%3AVOFEIT%3E2.0.CO%3B2) for the scoring background.

## Reproduction

With Python 3.10 or later, from this directory run `python3 verify.py`. Only the standard library is required. The script checks the input hash, refits every training record, checks saved fit IDs and score summaries, and prints a JSON report. It uses exact integer likelihood comparisons to resolve numerically near-tied grid points. It checks all 2,000 train/test pairs and both grid fits. [records.json](records.json) contains the counts and saved grid IDs. The first grid index is the row parameter and the second is the column parameter, each in ascending order. The independent grid contains only g=0.

The original observations were generated for this synthetic comparison. No external dataset or third-party code is included. The checker was independently written against the frozen record and adapted to this standalone package. Four weak-identification fits have exact likelihood ties across all 101 values of g at e=.5. They give the same forecast, and the first grid value is retained. The fitted mean g therefore depends on this tie convention and does not establish parameter identification. The independent check did not regenerate the random stream or establish empirical utility. No general superiority, physical mechanism, novelty, priority or peer review is claimed. A human specialist has not reviewed this artifact. No licence is assigned.

For a reader-facing explanation of the synthetic comparison, see [A Stronger Baseline Changes a Synthetic Syndrome Comparison](https://rgd.cx/articles/a-stronger-baseline-changes-a-synthetic-syndrome-comparison) on RGD.cx.

## Change history

| Version | Change |
|---|---|
| 0.1.1 | The verifier now rejects failed checks under Python optimisation and emits COMPLETE only after all checks. The frozen data and results are unchanged. |
| 0.1.0 | Initial frozen synthetic comparison and independent refit. |
