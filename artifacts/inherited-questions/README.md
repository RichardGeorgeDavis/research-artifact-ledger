# What does it cost to forget which questions mattered?

Version 0.1.0 · 24 December 2026 · Bounded mathematical derivation and exhaustive finite example

## A record for someone who will ask later

Four switches are each on or off. A planner knows which two switches might matter. A recorder sees the switches, receives a message from the planner and leaves one reply. Later a reader is told which single switch to report. It is guaranteed to be one of the two. The recorder has already left.

If the planner named the pair exactly and the reader remembers it, the recorder need only send two bits in the agreed order. If the reader knows just the requested switch, **four reply symbols no longer suffice. Five do.** No switch changed. The missing information concerns how to interpret a reply.

This example is for someone designing a record before the final question is known. It separates the cost of recording facts from the cost of retaining context. The reader must answer correctly on every permitted input. The model is deterministic, one use, with agreed encoders and decoder, no further communication and no hidden shared memory. We count available symbols on each link separately. Any context given to the reader is side information. Its storage or transmission is not priced here.

## Exact rule for a finite family of questions

Let S range over a nonempty family of nonempty subsets of d coordinates. The data x range independently over all binary strings of length d. The first message f(S) takes at most k values. The recorder knows only f(S) and x. The reader receives the reply and any requested index j in S, and must give x at j.

Fix f. For each used first message m, let U(m) be the union of all sets assigned to it.

**When only j survives**, the fewest reply symbols equal the fewest rows in a binary table with d columns whose projection onto every U(m) contains every binary pattern there.

Each possible reply fixes the decoder's answer to each possible j. Write these answers as a row, filling unreachable entries arbitrarily. For given m and x the recorder must give the same reply for every compatible S. Every index in U(m) can be asked about, so that row must agree with x throughout U(m). All patterns occur. Conversely, the recorder can choose any matching row and send its number. The reader returns the entry in column j. Thus the table condition is both necessary and sufficient.

**When S also survives**, the minimum is two to the power of the largest size of U(m). Two distinct patterns on one union differ at an index belonging to some S in that group. Holding that S and index fixed, the reader must distinguish the patterns. For sufficiency the recorder sends the bits on the union in sorted order, padded to the maximum length. The reader recovers m from S and knows the order. Retaining m alone would suffice for this construction.

Optimise each minimum over partitions into at most k nonempty groups. More first messages can only help. The first statement is a covering array requirement on a family of column sets. The second allows the same reply number to have different meanings in different groups.

## The complete four-switch comparison

| Available first symbols | Minimum replies with j alone | Minimum replies with S and j |
| --- | ---: | ---: |
| 1 or 2 | 16 | 16 |
| 3, 4 or 5 | 8 | 8 |
| 6 | 5 | 4 |

There are six possible pairs. Two proper subsets of the four coordinates cannot cover all pairs. Pick a coordinate missed by each subset. If they are different, their pair is missed by both. If they coincide, any pair through that coordinate is missed. A full union needs 16 replies, attained by recording all four switches.

With fewer than six messages some group contains two distinct pairs, so its union has at least three coordinates. Three triples, 123, 124 and 134, cover all pairs. Assign each pair to the first containing triple. The eight even-parity rows cover every triple because the fourth bit can always complete the parity. Eight is therefore exact for three through five.

Every partition requires coverage of every original pair, since each pair lies in its group’s union. With six messages, use one per pair. Four rows covering every pair would need two ones per column and all four patterns exactly once per pair. Complement columns to make the first row zero. Only three distinct columns remain possible, since each needs two ones in the other three positions. Equal columns miss mixed patterns. Four columns are impossible. Five rows work, namely 1111 and the four rows with a single one. Every pair sees 11, both mixed patterns and 00. With context retained, the four ordered two-bit replies suffice.

A fixed-length binary reply therefore costs three bits versus two in the last row. This is not a saving in total storage unless the retained context is already available or separately accounted for. In particular, the first link alone can use a single constant symbol and the second link alone can use five symbols with the full pair supplied to the recorder. Those two individual minima cannot coexist.

## Check and limits

Run `python3 check.py` with Python 3.10 or later beside [the checker](check.py). No downloads or packages are needed. It enumerates all 203 partitions of the six pairs, split as 1, 31, 90, 65, 15 and 1 by group count. It searches subsets of the 16 possible decoder rows in increasing size, replays the chosen replies and counts distinct required answer patterns with context. The expected minima are the table above. The enumeration checks the finite example under the reduction. The two directions of the proof justify that reduction.

If the recorder learns j before replying, one bit suffices. Restricted data, error allowances, interaction, variable-length coding and multiple uses require separate analysis. No result about human memory or empirical performance follows.

## Sources and contribution

The [earlier stopping example](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/de6229411d19c28e973869e4c817b5692f50d29e/artifacts/overlapping-actions-deadline/README.md) asks whether a single action works across compatible cases. Here the action is a whole answer table and the question is how many such tables a relay must support. The standard [INDEX problem](https://theory.stanford.edu/~tim/w15/l/w15.pdf) explains the full-record extreme. [NIST's definition](https://math.nist.gov/coveringarrays/coveringarray.html) and the [survey of binary covering arrays](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51256) give the combinatorial background. [Basu, Seo and Varshney](https://arxiv.org/abs/2204.02586) study functional source coding with side information under a distortion criterion. Their rate results are not used in this finite proof.

The contribution here is the worked comparison of two handovers at every first-message budget. The array construction and lower bound use established mathematics. Separate AI checks examined the reduction and independently reproduced the finite table with integer masks. Both computations use the same reduction. No claim of priority, human specialist review or formal verification.

Richard George Davis research programme. AI-assisted derivation, exposition and code. Original text and standard-library checker, with no third-party data or code included. No open licence granted. Initial version. Cite the repository path and commit. Report corrections through the repository issue tracker.
