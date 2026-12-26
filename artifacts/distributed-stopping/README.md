# How many file owners must a dispatcher ask?

Version 0.1.0 · 26 December 2026 · Finite decision rule and numerical checks

A dispatcher hears that one file changed. Can the team stop checking and replace everything? The answer depends on two limits. How many intact files may be replaced? How many different histories may the next investigator be left unable to distinguish?

For two files, suppose one unnecessary replacement is allowed. A first positive reply permits immediate restoration of both. But the original states “first only” and “both” then leave the same reply and the same restored files. If the next investigator must know which happened, ask the second owner before writing.

## Contract

There are n ≥ 1 files. Every binary change pattern is possible. Each query reveals one file's change indicator truthfully at unit cost. The dispatcher chooses the next unqueried file deterministically from previous replies. No other information about the changes is available. All changed files must be restored from trusted copies by whole-file replacement. Leave the all-clean bundle untouched. On each input at most r ≥ 0 intact files may be replaced.

The successor receives the complete ordered query transcript under a known policy and the restored contents. There is no other record of the original state. At most M ≥ 1 different original change patterns may remain possible for that reader. All limits are integers. Count binary replies, excluding requests, identifiers, storage, work to inspect a file and replacement cost.

## The stopping rule

Let t be the smallest of n, r and ⌊log₂ M⌋. With u files unqueried, stopping is possible exactly when

- no file remains unqueried, or
- at least one change is confirmed and u ≤ t.

**Proof.** Before a positive reply, any unqueried file could be the only changed file. The same transcript is possible on an entirely clean bundle. One requires a write and the other forbids it.

After a positive reply, every unqueried file must be replaced if the dispatcher stops. Each could have changed. All u could also be intact, so u ≤ r is necessary. The 2^u completions have identical transcripts because the policy depends only on replies already received. They leave identical restored contents. Thus 2^u ≤ M is necessary. Replacing just the confirmed changes and all unqueried files meets both bounds. With u = 0 simply restore the known changes.

## Optimal number of replies

Write d = n − t. Ask any d owners, then continue until a change has been seen or every owner has replied. When d = 0 start by asking one owner. The all-clean case still needs n replies.

Under the uniform distribution over all change patterns, the minimum mean number of replies is

`d + sum(2^(-q), q = d, ..., n-1)`, summing over integers q from d through n − 1, with an empty sum equal to zero.

Every strategy requires at least d replies. At any depth q from d to n − 1, the path with q negative replies must continue. This event has probability 2^(−q) even under adaptive ordering, since those q distinct files are fixed on that path. Summing these continuation probabilities gives the lower bound. The rule continues exactly on those paths after d replies and attains it.

With two files, r = 1 and M = 2, the minimum mean is 3/2. Requiring exact diagnosis (M = 1) raises it to 2. With four files, r = 2 and M = 4, it is 2 + 1/4 + 1/8 = 19/8. A larger write allowance alone cannot help if the history limit binds.

## What the result leaves out

If the only possible states are all-clean and all-changed, a single reply identifies the entire pattern. If each owner can restore its own file, restoration alone can require no reports to a dispatcher. If the successor receives only an alarm, the complete-transcript guarantee no longer applies. If each owner answers simultaneously and independently and a central dispatcher must protect the clean case, every owner must distinguish its two inputs. Otherwise a single change at that owner would look clean. No claim is made for partial repairs, unreliable messages, concurrent changes, unequal costs or measured deployment savings.

## Reproduction and provenance

Run [check.py](check.py) with Python 3.10 or later. It enumerates common replacement actions for each possible group of histories and minimises the total query count over every next coordinate by recursion. This calculation does not use the proposed stopping test to select leaves. It checks n from 1 to 6, r from 0 through n, and M from 1 through 2^n. Expect 768 comparisons, the n = 2 value 3/2 for r = 1 and M = 2, and a separate check of the linked-change counterexample at every size. The proof covers finite n. The computation is a small-case check.

The [two-file example](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/b3b7ff2dd19a602401f0ef678be9e3ba239f607e/artifacts/repair-evidence/README.md) gave one sender access to both indicators. Here the question is how many separate observations to acquire before acting. [Deshpande, Hellerstein and Kletenik](https://arxiv.org/abs/1303.0726) give broader background on sequential Boolean evaluation. [Weinberg's communication complexity notes](https://www.cs.princeton.edu/~smattw/Teaching/521fa17lec20.pdf) discuss how transcripts restrict possible inputs. This worked derivation combines a write constraint with a bound on remaining histories. No field priority or comprehensive literature claim.

Richard George Davis research programme, 26 December 2026. AI-assisted derivation, prose and checker. An independent AI challenge derived the same stopping and mean formulas and identified the linked-change limit. No human specialist review or formal proof assistant. Original prose and standard-library code, no third-party data incorporated and no open licence granted. Initial version. Cite this path and commit. Report corrections through the repository issue tracker.
