# Did the reports ever agree at the same time?

Version 0.1.0 · 26 December 2026 · Finite derivation and exhaustive small examples

A reviewer reads the first file when only the second is faulty. Later a colleague reads the second when only the first is faulty. Both report clean. Did they ever have a clean pair?

Write 0 for clean and 1 for faulty. Consider two histories with the same start and finish.

| History | First read | Between reads | Last read |
|---|---|---|---|
| First file changes first | 01 | 11 | 10 |
| Second file changes first | 01 | 00 | 10 |

Each file changes once. Even the two read positions and the individual change counts agree across histories. Only the second history contains 00. A record of which change came first resolves this particular ambiguity. A shared immutable snapshot would answer a different question about one specified state.

## What should an investigator pass on?

Fix a finite ordered set T of slots. For each admissible history record the set S of slots in which all the reported values held together. The resulting family F is nonempty. An empty S is allowed. Assume the histories are exhaustive for the stated model and each S is exact within its own history. No probabilities are supplied.

A successor chooses a nonempty set Q of slots, the same in each history. Return two answers.

- **Possible** means some S meets Q.
- **Certain** means every S meets Q. The witness can differ between histories.

For example, if one history permits agreement only on Monday and another only on Tuesday, agreement during those two days is certain. Neither day can be certified individually. Capture of a single actual history requires separate evidence.

Two records are equivalent here if every allowed question gets the same pair of answers. The following descriptions characterise those equivalence classes exactly. They need not be the shortest serialisations.

### Any selection of slots

Keep the union U of the supports and the family M of inclusion-minimal supports. Possibility asks whether Q meets U. Certainty asks whether Q hits every member of M, since each support contains a minimal one.

Conversely, possibility on single slots recovers U. For any X contained in T, certainty fails on the complement of X precisely when X contains some support. For X equal to T the empty query would always fail certainty, so that answer is known without asking. Taking the minimal such X recovers M. This works even when one history has no witness at all. Discarding larger supports before calculating U can lose possible times.

### One contiguous window at a time

Keep U and all inclusion-maximal contiguous windows on which certainty fails. These windows are the maximal gaps left by individual histories, removing any gap contained in another. A window fails exactly when it lies inside a retained gap. Failure passes to every subwindow, and the time line is finite. Conversely, the answers recover U by singletons and the gaps by taking maximal failures.

The restriction matters even for three slots. Compare the following two families.

- A has supports {1}, {1,2}, {3}.
- B has supports {1}, {2}, {3}.

Every slot is possible. Only the full contiguous window is certain in either family because both require slots 1 and 3. Now exclude the middle slot. The query {1,3} is certain for A and uncertain for B. Combining answers about two separate windows cannot recover that distinction.

For four slots there are 65,535 nonempty families of supports. They give 137 different answer tables for contiguous windows and 282 for arbitrary selections. With a shared codebook and all families permitted, the exact worst-case fixed-length record therefore rises from eight bits to nine. Distinct tables need distinct codes and enumeration suffices. This counts information only, excluding the codebook and the work of finding a code.

## Where reuse fails

A later observation may identify which history occurred. Swap the labels on two histories with supports {1} and {2}. Both summaries are unchanged. Selecting the first labelled history now reverses the answer at slot 1. Retain the association between history and support if that question matters. Neither summary grants permission to write or guarantees the current state.

The [earlier stopping rule](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/35a9ea66298af0e085e1253d876c5829e0d66a60/artifacts/distributed-stopping/README.md) assumes fixed inputs. [Afek and colleagues](https://dspace.mit.edu/entities/publication/355717a8-388a-46a4-afc6-800d0d1522b8) study atomic snapshots. [Libkin](https://www.pure.ed.ac.uk/ws/portalfiles/portal/23117001/Libkin_2015_Certain_Answers.pdf) discusses certain answers over incomplete databases. The proof uses the standard [antichain description of monotone Boolean functions](https://mathworld.wolfram.com/BooleanFunction.html). The contribution here is a worked comparison of two handover contracts with a separating example and finite counts. No claim of field priority, implemented concurrency guarantees or measured storage savings.

## Reproduce and review

Run [check.py](check.py) with Python 3.10 or later and assertions enabled. It generates the families directly, checks both decoders and both directions of equivalence against full answer tables. Expect rows giving slots, families, unrestricted tables and window tables.

```text
1 3 3 3
2 15 10 10
3 255 41 36
4 65535 282 137
PASS
```

The auxiliary check counts single-history supports with r runs through twelve slots. Choosing the 2r ordered boundaries among n+1 gaps uniquely specifies the alternating runs, including the empty case. The last checks exercise the disconnected query and the changed history label.

Initial version for the Richard George Davis research programme. AI-assisted original exposition, synthetic examples and Python code. External works are linked only. An independent AI check reproduced the four-slot counts by direct JavaScript enumeration and supplied a second three-slot separation. No human specialist review, machine-checked proof or independent field validation.
