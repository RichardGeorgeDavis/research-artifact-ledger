# Who checks the inspector?

29 December 2026 · Version 0.1.0 · Finite argument and executable example

Two outlets deny sharing an upstream dependency. An inspector agrees. What if the very connection under investigation could also compromise that inspector?

The useful stopping question is whether an alternative history could still produce all the replies and reverse the conclusion. We can sometimes rule out every such alternative without finding an infallible witness.

## The rule

Describe a possible world by a history and one allowed set of reporters that may fail throughout the interview. For each permitted question, a reporter outside that set gives the specified truthful answer. Affected reporters can answer arbitrarily. Questions are always available, the history stays fixed and the required conclusion is unique in each world.

A fixed list suffices precisely when every two worlds requiring different conclusions have a question on the list with different truthful answers and a reporter unaffected in both worlds.

If that question exists, the two worlds cannot produce identical replies. If it does not, answer each question in the same way in both worlds. Honour the unaffected reporter wherever there is one, and choose a common reply wherever both may fail. The identical history of replies also forces an adaptive interviewer to follow the same route. Repetition cannot separate that pair.

With finitely many worlds, one separating question per conflicting pair therefore suffices whenever separation is possible. A particular interview can end earlier, as soon as every remaining world gives the same conclusion. If no world fits, investigate the premises. If the remaining worlds disagree and no permitted question can separate a conflicting pair, withhold certification or change the evidence available.

## Five outlets and three possible inspectors

In the [previous register](https://github.com/RichardGeorgeDavis/research-artifact-ledger/blob/776755726add9e029aeaa41fc71b368c87897cfc/artifacts/source-independence/README.md), A through E may form a chain or a ring. Here only the endpoints see whether the closing connection EA exists. The question is whether a single listed fault could affect both A and E. The chain allows AB, BC, CD or DE. The ring also allows EA. At most one connection fails. The inspectors know the answer unless affected. Each question costs one and asks whether EA exists.

| Fault | Reporters that may give arbitrary answers |
|---|---|
| None or BC | None of these five |
| AB | A, Q |
| CD | R |
| DE | E |
| EA, ring only | A, E, P |

The middle outlets do not observe the closing connection. Their local observations can agree across both histories. The table is an assumption about how evidence travels. It is not inferred from agreement.

With A, E and P, a clean chain and a ring hiding its closing connection can both produce unanimous denials. A hundred further inspectors exposed to exactly the same failure would not resolve this.

Add Q. If the chain suffers AB, Q can say “ring” while A, E and P say “chain”. In the ring with EA affected, Q truthfully says “ring” while the other three say “chain”. Add R instead of Q and the same ambiguity arises with CD in the chain. A second inspector alone does not repair the original choice.

But **E, Q and R** suffice. So do **P, Q and R**. At most one member of either triple can be affected. Take the majority. No reporter is guaranteed right in every history. Even an adaptive interviewer needs three replies in the worst case. If the first question goes to anyone except P, reply “ring”. That reporter could fail in a chain. Reply “chain” to the second question. Whoever gets it could fail in a ring. If P goes first, reply “chain”. P could fail in a ring. Reply “ring” to any different second reporter, who could fail in a chain. If P is repeated, repeat “chain”. Each branch leaves both histories possible.

If refusal is acceptable on a fault but the answer must be correct on clean interviews, ask Q and R. Accept agreement and withhold on disagreement. One report cannot suffice because each reporter can mimic the opposite clean answer in at least one direction.

## What the claim leaves open

The guarantee ends at the stated fault table. If another upstream event can compromise all three chosen routes, the same majority can be wrong. A complete inspection of EA outside those routes would answer the question directly, but the work of establishing that access has its own cost. Neither a list of organisations nor a count of agreeing people establishes statistical independence.

Finiteness matters. Suppose truthful inspections ask whether the first trace appears at step k. If a first trace is promised, checking in order eventually identifies its position, with no common finite bound. If no trace is also possible, every finite run of negative replies remains compatible with a later first trace. Merely continuing to ask cannot certify absence on that history.

## Reproduce

Run [check.py](check.py) with Python 3.10 or later using `python3 -B check.py`. It enumerates possible transcripts for each subset and searches the worst reply branch recursively. Each line gives available reporters, mode, every smallest fixed set and minimum worst-case depth. An empty list and None mean no guarantee. The final menu gives EQR and PQR with depth three for mandatory decisions, and six two-report options at depth two for safe refusal.

[Byzantine quorum systems](https://users.ece.cmu.edu/~reiter/papers/1998/DC.pdf) give related context for reasoning with sets of possible failures. This example asks about the dependency itself. Initial AI-assisted argument and synthetic checker for the Richard George Davis research programme. Separate AI analysis challenged the stopping rule and independently enumerated the five-reporter case after clarification. No claim of priority, human review or practical fault rates. Repository reuse terms apply. Cite version and commit. Report corrections via the [issue tracker](https://github.com/RichardGeorgeDavis/research-artifact-ledger/issues).

RGD.cx companion: [Who Checks the Inspector?](https://github.com/RichardGeorgeDavis/rgd.cx/blob/4aa004ff1b342d1cf3e7715a4de2fe873f779335/data/manual-articles/who-checks-the-inspector.md). The site source is marked `published` and includes conceptual featured art; the source commit does not establish that the route is deployed or live.

The process-record companion has a [version-pinned claim-to-source map](../../sources/inspector-stop-process-record-article.md) and is published in the RGD.cx source at [commit `d8b26c6`](https://github.com/RichardGeorgeDavis/rgd.cx/commit/d8b26c6ce16b5aaf64a0a76c707833cb34ba58bd). No build or deployment was performed; this source commit does not establish that its route is live.
