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

## Addendum (2026-11-30, later): L1–L4 list converted to a table
At Mohan's request ("why dont you place this as a table"), the four-bullet L1–L4 label-status list in §3.1 was converted to a table (Tier | Label status | Tasks) in both MD masters and in the PVLDB tex (table* float, caption "Label status of BIRD Dev tasks under the study's label policy.", label tab:labels, matching the paper's existing table style). The bullet detail moved into a short prose paragraph immediately after the table: the L1 differing-SQL counts (184 SQL-only / 220 full file, full file also revises questions and evidence, provenance pointer), the full q1006/L3 detail (2:00.000 vs 1:07.411, direct execution verified, excluded and logged), and the L4 definition (more than one defensible correct answer, no corrected gold resolving it; no task met the criterion). Re-stitched openings only: "Of these, 184 have SQL differing..." (kept from the original bullet), "The disputed task is question 1006, excluded from all primary metrics and logged; its gold error was discovered by this study's dry runs." and "The ambiguous tier covers tasks with more than one defensible correct answer, with no corrected gold resolving it; no task met this criterion." (Tex equivalents: "The disputed task is question 1006, excluded from all primary metrics and logged: a gold error found in this study's dry runs; ..." and the same ambiguous-tier sentence.) Prose openings deliberately avoid repeating the L1/L3/L4 tier digits so the §3.1 numeral multiset is identical before/after in all three files (verified programmatically against the pre-change state); text outside §3.1 byte-identical; em dashes still 0. PDFs NOT rebuilt in this change; the tex table is a floating table* environment, so the next rebuild needs its usual page check (12 pp ceiling).
