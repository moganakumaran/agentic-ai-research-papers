# Paper 1 — §3.1 trim programme note (2026-11-30)

Approved §3.1 trim package (two edits only), applied to all three source copies:
`files/Paper 1 Manuscript Draft - Named (arXiv).md`,
`files/Paper 1 Manuscript Draft - Anonymous.md`,
`files/paper-1-pvldb-submission/main.tex`.

## Edit 1 — meta-opener cut (MDs only)
Cut "This section defines the substrate and the label policy." §3.1 now opens with
"The substrate is classic BIRD Dev (dev_20240627, pinned): 1,534 tasks over 11 databases."
The PVLDB tex never carried the meta-opener (verified absent in the pre-edit tex), so
Edit 1 was a no-op there.

## Edit 2 — L3 compression
MDs, before: "These tasks are excluded from all primary metrics and logged: 1 task,
question 1006. Its gold error was discovered by this study's dry runs. In it, the gold's
string-parsing ordering returns a 2:00.000 lap as "fastest", while the milliseconds
column's minimum is 1:07.411. Direct execution verified the error, and two independent
models corroborated it."
MDs, after: "Excluded from all primary metrics and logged: 1 task, question 1006, whose
gold error was discovered by this study's dry runs. The gold's string-parsing ordering
returns a 2:00.000 lap as "fastest", while the milliseconds column's minimum is
1:07.411. Direct execution verified the error."
Tex (compressed inline variant): cut "and corroborated by two independent models" from
the L3 parenthesis, leaving "; verified by direct execution)". The tex already merged
the dry-run discovery into the exclusion clause, so only the corroboration cut applied.

## Verification (per file, programmatic)
- Word counts (§3.1, whitespace split over the extracted section incl. heading):
  named MD 475 → 455; anonymous MD 475 → 455; tex 416 → 410.
  (The brief's ~473 → ~438 expectation used a different counting basis; the applied
  edits are exactly the two specified: Edit 1 removes 9 words, Edit 2 removes 11 words
  in the MDs and 6 in the tex.)
- §3.1 numeral multiset identical before/after in all three files (covers 1,534; 11;
  498; 184; 220; 1,035; 1006; 2:00.000; 1:07.411; 15; 49; 34; 21; 60; 3; 12; 6; 8;
  0.51; A16 / 2026-11-24; all others).
- Text outside §3.1 byte-identical in all three files.
- Em dashes: 0 in §3.1 and 0 paper-wide in every copy after the edit.

PDFs not rebuilt; commit local only, not pushed.
