# Two stable queries beat a specified nominal policy under nuisance

- **Version** 0.1.1
- **Status** bounded derivation and exact finite enumeration
- **Author** Richard George Davis
- **AI assistance** AI assisted the enumeration and preparation. No human specialist review is claimed.

## Question

For a reader comparing diagnostic-query policies under a declared nuisance model, can a nominal information-greedy policy have worse worst-case mean bit error than a policy using stable queries at the same cost? This example supplies one explicit case and a minimax lower bound.

## Model

The hidden state consists of two independent fair bits U and V. There are two nuisance states, 0 and 1. Each of four unit-cost queries AU, AV, BU and BV can be used at most once, with a budget of two. At nuisance 0, Ai returns bit i exactly. At nuisance 1, each Ai returns an independent fair bit unrelated to the hidden state. Bi returns bit i through an independent binary symmetric channel with error 1/4 in either nuisance state. All noise draws are independent conditional on the state and nuisance. Terminal loss is the mean of the two bit-error indicators.

The specified nominal information-greedy policy assumes nuisance 0 and queries AU and AV, decoding both answers directly. Its risks at nuisance 0 and 1 are 0 and 1/2. Querying BU and BV and decoding directly has risk 1/4 in both states.

## Lower bound

At nuisance 1 an A query carries no information about either bit. Each coordinate can receive at most one B observation. A coordinate observed through B has optimal error 1/4, and an unobserved coordinate has error 1/2. The independent fair prior and independent noise leave the other coordinate's observations uninformative about this bit. Thus every legal policy has mean error at least 1/4 at nuisance 1, including adaptive policies. The two-B policy attains this bound for both nuisance states, so its worst-case risk is minimax.

## Reproduction

Run `python3 verify.py` with Python 3.10 or later. The standard-library verifier uses exact rational arithmetic. It enumerates all 36 deterministic two-query trees, allowing the second query to depend on the first answer. For each tree it calculates the best terminal bitwise decoder at nuisance 1 and compares the full table with [expected.json](expected.json). It checks the nominal and stable policy risks at both nuisance states. Randomisation cannot lower the minimum of the nuisance-1 risk below the minimum over deterministic trees. The verifier enumerates exactly two queries. A policy that stops earlier can be padded with an unused query and ignore its answer, so the lower bound also covers the at-most-two budget. Given a deterministic policy, the transcript determines the selected queries and adds no information beyond the recorded answers. The direct BU/BV policy supplies the matching upper bound.

## Context and limits

[Golovin and Krause, Adaptive Submodularity](https://arxiv.org/abs/1003.3967v5) study conditions under which adaptive greedy policies have guarantees. The model here is a separate elementary minimax illustration and does not claim those conditions hold. Ordinary minimax decision analysis explains the result. This example does not establish that every greedy policy fails, that any real diagnostic system has this nuisance law, or that a measured application benefit exists. No novelty, priority or peer-review claim is made.

No external dataset or third-party code is included. The nuisance law, costs and loss are illustrative assumptions.
