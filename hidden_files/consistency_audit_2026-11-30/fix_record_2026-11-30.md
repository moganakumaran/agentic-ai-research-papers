# Fix record — consistency-audit package applied 2026-11-30

Source: `files/Paper 1 Sections 1-4 Consistency Audit - 2026-11-30.md` (C1 + J2, J4, J5, J8). Applied to all three copies: named MD, anonymous MD, PVLDB main.tex. Approved by Mohan ("go ahead" on the C1 + four wording-repair package). No §5 text touched (the report does not flag §5.4).

## 1. C1 — §4 scoring paragraph: 10-second limit gains the drift-rescoring exception

MDs (before): "Predicted and gold SQL are each executed read-only against the task's database, under the same 10-second limit."
MDs (after): "Predicted and gold SQL are each executed read-only against the task's database, under the same 10-second limit (the drift rescoring of §3.2, at a 90-second limit, excepted)."
Report's recommended wording applied verbatim.

Tex (before): "…under the same 10-second limit, with result sets fetched up to 100,000 rows."
Tex (after): "…under the same 10-second limit (the drift rescoring of \S3.2, at a 90-second limit, excepted), with result sets fetched up to 100,000 rows."
Deviation (syntax only): the qualifier sits mid-sentence because the tex sentence continues past the limit clause; "§3.2" rendered as "\S3.2" per tex convention.

## 2. J2 — §3.1: antecedent for the 184 count restored

All copies (before): "Of these, 184 have SQL differing from the original gold under the SQL-only corrections used here."
All copies (after): "Of the 498 L1 tasks, 184 have SQL differing from the original gold under the SQL-only corrections used here."
Report's recommended wording applied verbatim in all three copies.

## 3. J4 — §3.1: "single post-freeze change" scoped to the frozen manifest

All copies (before): "The single post-freeze change (the L3 relabelling of q1006) was made by dated amendment, with the original hash preserved." (tex: same, lowercase "the".)
All copies (after): "The single post-freeze change to the frozen manifest (the L3 relabelling of q1006) was made by dated amendment, with the original hash preserved."
Report's recommended wording applied verbatim.

## 4. J5 — §3.2: overt variants renamed from "control" to "comparison" condition

MDs (before): "The other 27 are overt variants, which serve as the control condition."
MDs (after): "The other 27 are overt variants, which serve as the comparison condition for the silent variants."
Tex (before): "…and 27 are overt variants, which serve as the control condition."
Tex (after): "…and 27 are overt variants, which serve as the comparison condition for the silent variants."
§1's "same-task undrifted control" (the paired-effect control) deliberately kept; verified intact. Old phrase "serve as the control condition" now occurs 0 times in every copy.

## 5. J8 — §2: pass^k pointer moved to the gate sentence

MDs (before): "Our frozen claim was stated in pass^k^ terms (§4). The study's pre-committed gate used run-mean pass@1, and §5.7 reports pass^k^ for the primary contrasts."
MDs (after): "Our frozen claim was stated in pass^k^ terms. The study's pre-committed gate used run-mean pass@1 (§4), and §5.7 reports pass^k^ for the primary contrasts."
Tex (before): "Our frozen claim was stated in pass$^k$ terms (\S4); the pre-committed gate used run-mean pass@1, and \S5.7 reports pass$^k$ for the primary contrasts."
Tex (after): "Our frozen claim was stated in pass$^k$ terms; the pre-committed gate used run-mean pass@1 (\S4), and \S5.7 reports pass$^k$ for the primary contrasts."
Deviation (syntax only): the tex joins the clauses with a semicolon in one sentence; the pointer move is applied within that structure instead of splitting into two sentences.

## Verification (per file, programmatic)

- Line diff vs pre-edit copies: changes confined to the five target sentences (4 changed line-blocks per file; J2+J4 share one paragraph block). All other text byte-identical.
- Numeral multisets: the only token deltas in every file are consequences of the specified fix wordings — +"90" and +"3.2" (C1's qualifier), +"498" and +"1" from "L1" (J2's antecedent), and a "1,"→"1" punctuation relocation (J8's moved pointer). No numeral value altered or removed.
- Em dashes: 0 in all three files after the edits.
- Named vs anonymous MD: differing-line count unchanged (8 before, 8 after — byline/front matter only); the two MDs received identical edits.
- New forms each present exactly once per file (grep-verified).
