# When one answer settles other records

28 December 2026 · Version 0.1.0 · Finite argument and synthetic decision-tree checks

A successor receives several registers and a list of possible links between old and new rows. Every row continues exactly once. Across all the registers together, at most one true link is missing from the list. A trusted lookup names the actual destination of one old row, even if that destination was omitted.

For the registers below, a successor who must order all lookups at once needs **two per register**. A successor who can wait for each answer needs **one per register plus one more in the worst case**. Both must decide, for every row, whether it kept its position.

## Why fixed costs add

Suppose each register has equally many old and new rows and a complete assignment using its listed pairs. There are no listed links between registers. Crossing from one register to another requires at least one further crossing to fill the vacated place. The single exception cannot do both.

For a vector of separate register decisions, the minimum number of fixed unit-cost row lookups is the sum of the local minima, each computed allowing one exception. If a chosen set fails locally, take two local assignments with identical replies but different answers. Complete each with the same fully listed assignment everywhere else. Both are legitimate global histories. Conversely, the union of locally sufficient sets answers every component. This argument does not require the local exceptional cases to occur together.

## A family where waiting helps

Take m registers, m at least one, each with three rows. The first row lists destinations 1 and 2. The second lists 2 and 3. The third lists only 3. Number positions locally. Of the six permutations exactly four use at most one unlisted link.

| Destinations in row order | Positions retained | Unlisted link |
|---|---|---|
| 123 | All | None |
| 213 | 3 | 2 to 1 |
| 132 | 1 | 3 to 2 |
| 231 | None | 3 to 1 |

No single row distinguishes the four answers. Any two determine the third by elimination. The fixed minimum is therefore 2m.

Ask for the middle row in each register. A reply of 2 proves the register unchanged. A reply of 1 determines 213. A reply of 3 leaves 132 or 231, which one more lookup separates. Either changed reply spends the sole exception, so every other register must be unchanged. At most m+1 lookups suffice.

For necessity, follow the sequence of replies when everything is unchanged. Every register must be touched, or a change there could go unnoticed. When the last untouched register is reached, at least m−1 lookups have already been made. All four assignments remain possible there. Whatever row is chosen first, some reply leaves two different answers. At least two further lookups are required on that branch. This proves the worst-case minimum m+1.

## What must travel with the handover

The guarantee concerns one exception shared by all registers. If each has its own allowance, an adversary can force a second query in every register, even with feedback. If the list lacks a complete assignment in some register, the extension argument above needs reconsideration. If the later question combines records differently, check it directly. Here the four position patterns also distinguish the four permutations. The example isolates the benefit of waiting and does not show a saving from coarser decisions.

[Earlier record-matching example](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/03667ad93bf3d830d045d0468b3475abb4081170/artifacts/record-matching/README.md) assumes the candidate list covers every true link. [Test cover](https://arxiv.org/abs/1212.0117) studies separation with chosen binary tests. [Complete forcing](https://arxiv.org/abs/2409.17306) concerns distinguishing perfect matchings with edges. Here each lookup returns a destination and the shared omission restricts the assignments. The contribution is a worked comparison under those assumptions. No literature priority or practical saving claimed.

## Reproduce

Run [check.py](check.py) using `python3 -B check.py` with Python 3.10 or later. For one through five registers it prints register count, feasible assignments (1+3m), fixed cost (2m) and adaptive cost (m+1), then PASS. It enumerates unrestricted permutations through three registers and uses the proved component reduction beyond that, searches fixed subsets, minimises the worst branch recursively and checks two independent exception allowances separately. No external inputs.

Initial AI-assisted derivation and synthetic code for the Richard George Davis research programme. An independent AI challenge proposed the example. The coordinator generalised and checked it. No human specialist review or formal proof assistant. Repository reuse terms apply. Cite version and commit. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues).

The [RGD.cx companion article source](https://github.com/RichardGeorgeDavis/rgd.cx/blob/7e4832ba2f8dd30a4f3e7ecaaa444558ddc25146/data/manual-articles/when-one-answer-settles-other-records.md) presents this finite comparison for general readers. Its site source is marked published and includes a conceptual featured image. The source is committed and pushed; the site was not deployed, so no live route is asserted. The derivation, checker and artifact version are unchanged.
