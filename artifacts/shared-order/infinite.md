# When every observer can stop but no fixed record is enough

Version 0.1.0 · 28 December 2026 · Mathematical note extending [the finite event-order comparison](README.md)

Two offices keep ordered logs A and B forever. A merged history is a sequence in which each event occurs once at a finite position, preserving each local order. Every such merge is allowed. There is no bound on how many entries from one office can precede the next entry from the other.

Consider three questions.

1. Did the first event come from A? One comparison of the two first events suffices.
2. Did an even number of A events precede the first B? Every observer reading from the start can stop upon reaching that B. Yet no finite list of pair orders chosen in advance settles every case. For each positive i, put the first B just before or after the ith A, after all earlier A events. Use the same alternating continuation in both histories, starting from the next unused event in each log. Only the order of that pair changes. The answer flips. Thus every one of those infinitely many comparisons is indispensable for a fixed list.
3. Does the limiting fraction of A entries exist and exceed three fifths? Repeating AB gives one half. Repeating AAB gives two thirds. Either continuation is possible after any finite prefix, so no finite prefix settles the question. Swapping neighbours alters at most one prefix count and leaves the limit, or its failure to exist, unchanged. No individual pair passes the swap test, yet the answers differ.

## Why the swap test works in the middle case

Call a cross-log pair essential if swapping the two events when adjacent changes the answer in some history. A prefix decides an answer when every allowed continuation has that answer.

Suppose every history has a finite deciding prefix for a specified question. Then two histories agreeing on all essential pair orders must give the same answer.

Take the deciding prefix of the first history. In the second history, move each desired event left to its required place, working from the first position onwards. Each move crosses only finitely many events. Each crossed pair has opposite orders in the two initial histories, because the not-yet-placed events still have their original relative order. Hence those pairs are from different logs and none is essential. Every swap preserves both legality and the answer. After finitely many moves the second history has the deciding prefix, so its original answer agreed with the first.

Necessity follows as in the finite case. Omit an essential pair and the two adjacent-swap witnesses agree on every retained comparison. The resulting smallest fixed comparison set may be infinite.

For a yes-or-no question it even suffices that every yes history has a finite witness. If two answers differ, use the prefix on the yes side. For example, seeing two consecutive A entries certifies that this pattern occurs. An alternating history never supplies that witness, and no finite prefix of it rules out a later occurrence.

The distinction is between receiving an eventual answer, having a uniform bound and preserving a fixed set of comparisons. It concerns mathematical histories and observation rules. No observer is assumed to finish an infinite computation. A different recording device, such as one that stores the final answer once known, has a different information contract.

Initial version for the Richard George Davis research programme. Original AI-assisted argument with independent AI challenge. No claim of literature priority, human specialist review or physical implementation. Cite this version with its commit. Report corrections through the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues). Repository reuse terms apply.
