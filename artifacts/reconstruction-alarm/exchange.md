# What must two observers tell a third?

30 December 2026 · Reconstruction alarms 0.3.0 · Finite proof and reproducible examples

An auditor learns that IDs 1 and 3 were exchanged and where both finished. Could a fourth job still change the verdict? Yes. The two batches below have identical reports at the auditor’s interface.

| True order | Report after exchange | Reported positions of 1 and 3 | Reported alarm | True alarm |
|---|---|---|---|---|
| 1234 | 3214 | 3 and 1 | On | Off |
| 1432 | 3412 | 3 and 1 | On | On |

In both cases the reported parity sequence is odd, even, odd, even. Appending 5 and 6 changes nothing. A job violates the rule when its one-based finishing position differs from its true ID by more than one. The [earlier example](binding.md) gave the recipient only the parity sequence, the reported alarm and a reliable exchange flag. Here the extra two positions still leave the other jobs unaccounted for.

## Which observation is missing?

A knows the exchange flag F. B has the two reported positions. All parties, including an outside recipient, see the parity sequence and reported alarm R. Assume reliable observations from the same batch. The two rows give every party identical inputs. No conversation can guarantee the true alarm T.

Give B one more indication H that at least one job other than 1 or 3 violates the rule. Those jobs never change IDs. B now knows the alarm S that would result from reversing the reported association. If the reported positions of 1 and 3 are i and j, S is true exactly when H is true, |i−3| exceeds one or |j−1| exceeds one. The recipient needs R when F is zero, S otherwise. A binary refinement is necessary in the displayed collision and H suffices everywhere. Computing H can require checking every other job. It is not a free measurement.

| Jobs | Pooled records without H | Mixed verdicts | With H | Mixed verdicts with H | Orders still ambiguous with H, counted by record |
|---|---:|---:|---:|---:|---:|
| 4 | 34 | 5 | 44 | 0 | 4 |
| 6 | 266 | 13 | 308 | 0 | 240 |

Counts are distinct observations, not rates. For example, reported 2413 and 4213 with no exchange have the same enriched record. A correct verdict can still leave an exact repair unspecified.

## What the message costs

Use a reliable public binary channel. The transcript fixes the next speaker and stopping time. Everyone knows the batch size, order, protocol and frame start. No free timing, hidden requests or informative silence. Minimise total worst-case bits with zero error. Let X be F and Y indicate whether S differs from R. The corrected verdict differs from R exactly when X AND Y is one.

All four input pairs occur at one public export. Use reported 3214 or 3412 and independently choose F. Either reported order can originate from itself or its exchanged version. Thus both senders matter. In simultaneous fixed slots each must send one bit. In sequence, A sends F and B sends S only if needed. Worst case two bits. A single observer who already knows the truth need only send one. No transmission at all is needed for correction if the recipient already has the full reported order and flag.

For k independent batches, two simultaneous fixed messages need 2k bits. Hold one vector at all ones and the other vector must be uniquely identified, in either direction. With public interaction the exact worst case is **ceil(log₂(3ᵏ)) bits**. The same cost suffices for both the verdicts and the exchange flags. This applies the two-party AND construction of [Kowshik and Kumar, Theorem 1](https://arxiv.org/pdf/0911.3347) to the audit. No new AND bound is claimed.

For the lower bound restrict each coordinate to 01, 10 or 11. Distinct chosen inputs either give different outputs or differ by 01 versus 10 somewhere. In the latter case crossing the two parties’ inputs produces 11 there. A deterministic transcript permitting both inputs also permits both crossings, since each speaker sees only its own input and the common transcript. So 3ᵏ transcripts are necessary even for the verdict alone.

For the upper bound put L = ceil(log₂(3ᵏ)). Assign A’s entire mask X a prefix codeword of length L minus the number of ones in X. The sum of the binary code weights is 3ᵏ divided by 2ᴸ, at most one. Equivalently, allocate aligned blocks of size 2 raised to the number of ones, largest first, within 2ᴸ slots. The block prefix identifies X. B appends Y at just those positions selected by X. There is no delimiter cost under the stated framing. Reversing the roles also gives the verdict but can hide F wherever Y is zero. The same optimal length can leave a successor with different evidence.

## Teaching the warning

Suppose a separate legacy marker means one of R, T or F, consistently across batches. Sender and recipient already agree on binary answers and the following two ordered, independently labelled situations. Those situations must be grounded outside the disputed marker.

| Public demonstration | R | T | F |
|---|---:|---:|---:|
| Reported 3214, unchanged | 1 | 1 | 0 |
| Reported 1234, exchanged from 3214 | 0 | 1 | 1 |

The columns 10, 11 and 01 identify the three meanings. One binary example cannot separate three alternatives. Repeating either example alone cannot suffice. If one labelled answer may be wrong, five examples are necessary and sufficient. Every pair of columns must differ at least three times to correct one substitution. Each binary row separates at most two of the three pairs, so at least five rows are needed. Repeat each displayed row twice and add reported 3214 exchanged from 1234, giving 101. Pairwise distances are 3, 3 and 4. This does not cover a systematic change in convention.

**One combined message.** Assume A also knows which column is intended. The recipient must learn that meaning, the flags and the true verdicts. The legacy marker is unavailable on the live batches. The three possible lessons are independent of the live inputs. Encode the lesson and X together using the same block construction with L = ceil((k + 1) log₂ 3). Three copies of the previous set of blocks fit and there are 3 × 3ᵏ distinct required outputs on the hard inputs. This is exact. For two batches, a compulsory separate two-bit lesson followed by the optimal four-bit exchange costs six bits. The combined message needs five. For one batch both need four. With a retained lesson, subsequent blocks need only the agreed cost.

This saving requires a shared underlying code, a known set of candidate meanings and access to the lesson at A. It is not a way to infer meaning without any common reference. A fresh recipient can use the retained lesson only if the public examples and convention still apply. If a third party alone knows the meaning and must teach it in a separate fixed slot, charge that slot explicitly.

## Checks and limits

Run `python3 -B artifacts/reconstruction-alarm/dialogue.py` from the repository root. The [checker](dialogue.py) enumerates both fault states for every permutation at four and six jobs. Its first columns give jobs, view, distinct records, mixed verdicts, mixed orders and largest order list. It searches the teaching rows and checks every mask, lesson and reply through eight batches. The proof covers arbitrary positive k under the independent-batch model. No claim about message discovery without shared conventions, field reliability or human learning.

Original AI-assisted audit application and code for the Richard George Davis research programme. Separate AI checks covered the enriched observations and the coding argument. No human peer review, formal certification or priority claim. Earlier label and binding conclusions remain conditional on their respective interfaces. Repository reuse and correction terms apply.
