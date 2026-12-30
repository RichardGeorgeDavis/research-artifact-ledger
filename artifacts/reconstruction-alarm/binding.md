# Can a receiver undo a known identity swap?

30 December 2026 · Supplement to [reconstruction alarms](README.md), version 0.2.0

A batch auditor learns exactly which two IDs were reversed before the recorder and the alarm saw them. Can the auditor correct the alarm? The answer depends on what was exported.

Each job finishes once. The true alarm fires if any job finishes more than one position from its dispatch ID. Before both channels, either nothing changes or IDs 1 and 3 exchange places wherever they occur. With the complete reported ID sequence and a reliable swap flag, undo the exchange and recompute. Now export only each reported ID’s parity in finish order and the reported alarm.

| True order | Report after exchange | Export | True alarm |
|---|---|---|---|
| 1234 | 3214 | odd, even, odd, even · alarm | Off |
| 3412 | 1432 | odd, even, odd, even · alarm | On |

Even with the exchange confirmed, the two exports coincide. The same example works with 5 and 6 appended. Conversely, 1432 without an exchange produces that same export and a true alarm. Even both alarm values together need not identify the fault.

## What to retain

For the verdict, one trustworthy bit computed from actual identities and ranks suffices. The collision proves necessity in the worst case. For both verdict and swap status the displayed export permits three answer pairs. There cannot be four because without a swap the verdict must equal the reported alarm. Thus a supplementary message needs three possible symbols in the worst case, or two fixed binary digits. A sender with both answers can send “unchanged”, “swapped and compliant” or “swapped and violating”. This requires a trusted association with the same execution and access before the shared mistake. A second calculation from exported labels cannot supply that access.

For exact order, enumerate the possibilities remaining after each export. A sender who knows both the export and truth can send the index in their agreed sorted list. Fewer symbols would merge two orders in the largest list.

| Jobs | Distinct exports | Ambiguous verdict | Still ambiguous if exchange confirmed | Largest list of true orders |
|---|---:|---:|---:|---:|
| 4 | 11 | 10 | 5 | 4 |
| 6 | 33 | 26 | 13 | 36 |

The last column gives worst-case fixed lengths of two and six extra bits respectively. Recovering the true order alone need not identify the exchange. These counts refer to distinct exports, without a probability model. They price the message given the export, excluding sensing, trust and storage costs. Further faults or missing jobs require a different model.

Run `python3 -B artifacts/reconstruction-alarm/binding.py` from the repository root. The [checker](binding.py) visits every reported order under both fault states. Its rows follow the table. This extension changes the observation contract and leaves the original label bounds intact. Original AI-assisted finite derivation and code for the Richard George Davis research programme. Independent AI enumeration checked the packet counts. No field, priority or peer-review claim. Repository reuse and correction terms apply.
