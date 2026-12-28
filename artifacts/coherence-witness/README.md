# Was there a moment when both answers were true?

Version 0.1.0 · 28 December 2026 · Finite argument and executable checks

A desk follows the first available instruction. A says close, B says open, and the fallback is close. A successor needs two answers about the same past moment. Was the desk closed? Would it have opened if A had been withdrawn?

A reader sees A absent, B absent, A still absent with the same local version, then B present with a new version. At the second read the desk was closed. At the fourth read removing A would leave it open. Can the successor put those answers together?

- If only B arrived after the third read, the desk went from closed to open. There was never a moment when withdrawing A would have changed the answer.
- If A arrived just before B, both answers applied together at the end.

The four observations are identical. Even the complete set of withdrawal answers for a single state, as in the [priority handover](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/ae6041c353fe610b861244017681afb7ef4d197f/artifacts/priority-arrivals/README.md), needs evidence that the state was acquired coherently.

## What counts as evidence?

There are finitely many independent binary registers. Each read atomically returns a bit and a local version token. Every write affects one register and gives it a fresh token, even if the value stays the same. Tokens reveal equality only. No shared clock, initial state, limit on unseen writes or restrictions linking writers are assumed. A nonempty sequence of reads is ordered and realisable. The question covers the interval from first to last read, including intermediate writes.

A token pins its bit from its first through its last observation. A single read pins just that position. At a read position, consider every completion of the pinned bits. If all completions give the same requested answer, the reader has a witness it can name.

## When that test is exact

Suppose the condition of interest becomes monotone increasing after independently reversing the meaning of some bits. This is a unate Boolean function. In those coordinates, setting any zero to one can never turn a true condition false.

**Every history compatible with the observations reaches the condition somewhere if and only if some read position already forces it.**

One direction follows immediately from the pins. For the converse suppose no position forces the condition. Complete each position by setting every free coordinate to zero in the increasing coordinates. Each such state fails the condition by monotonicity. Connect neighbours by clearing ended ones before installing new ones. Every intermediate state lies below one of the two endpoints and so also fails. Keep every token spanning the gap unchanged. Use fresh unobserved tokens as necessary and install each newly observed token by its first read. Same-value writes allow distinct tokens even with no bit change. This constructs one compatible history that avoids the condition throughout.

For a fixed binary priority list, enabling a name that says open can only help opening, and enabling one that says close can only hinder it. Reverse the latter availability bits. Testing for closure instead reverses the orientation. A particular winning identity requires its own presence and all earlier absences. For several questions about one moment, test the conjunction of the requested outcomes. Check its monotonicity separately. Individually forced answers do not establish a joint witness.

## A condition that holds between reads

Read X as zero, then Y as one. Neither position forces disagreement. Yet disagreement must occur. Avoiding it would require going from 00 to 11 without ever changing one register before the other. Atomic single-register writes rule that out. An atomic write of both registers would change this conclusion.

For a general condition, keep only states where it is false. At the first read retain those matching the observation. Between reads, follow any number of single-bit edges among retained or reachable false states, forbidding changes to registers pinned across the gap. Filter again at each read. An empty final set means every history reaches the condition. A surviving path supplies an avoiding history, with token assignments as above. This finite test may require exponentially many states. It need not identify when the condition held.

## Reproduction and limits

Run [check.py](check.py) with Python 3.10 or newer and assertions enabled. It enumerates 744 two-register transcripts of one to four reads, up to renaming fresh tokens, against all 16 Boolean conditions. The pin test and avoidance search agree on all 14 unate conditions. In 960 of the 11,904 comparisons, reaching a condition is inevitable without a forced read position. All such cases are disagreement or equality. Expected output is PASS 744 11904 960. The final checks cover the two desk histories.

This is a worked comparison of evidence requirements. [Atomic snapshot notes](https://cs.yale.edu/homes/aspnes/pinewiki/AtomicSnapshots.html) explain repeated collections. [Consistent detection of global predicates](https://ecommons.cornell.edu/entities/publication/e87208a6-4fd2-4554-b2a1-c88b0bafa996) addresses related distributed observation questions. The model here uses a single reader's ordered transcript. It does not claim a new snapshot algorithm, a guarantee of eventual progress, field performance or literature priority.

Initial version for the Richard George Davis research programme. Original AI-assisted examples, argument and code. An independent AI challenge supplied the clearing order and disagreement example. No formal verification or human specialist review. Cite this version and commit. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues). Repository reuse terms apply.
