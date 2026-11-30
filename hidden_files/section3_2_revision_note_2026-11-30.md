# §3.2 Revision Note — 2026-11-30

Approved §3.2 package applied to all three source copies:
- `files/Paper 1 Manuscript Draft - Named (arXiv).md`
- `files/Paper 1 Manuscript Draft - Anonymous.md`
- `files/paper-1-pvldb-submission/main.tex`

## Edit 1 — opener cut
Cut "Each split is defined below, with its scoping limits stated alongside the definition." from both MDs; §3.2 now opens with the Repeated-failure split paragraph. The PVLDB tex never carried this sentence (its §3.2 opens directly with `\textbf{Repeated-failure split.}`), so Edit 1 was skipped there.

## Edit 2 — clean-51 audit findings compressed
MDs, before (5 sentences):
"Every drifted gold executes on its drifted database. No drifted result collapses to zero rows where the original is non-empty. Rename results reproduce the originals exactly. Cardinality is preserved under renames and value recodes. And no unit change collapses a count to zero."

MDs, after (1 sentence):
"Every drifted gold executes on its drifted database, with no zero-row collapse where the original is non-empty; rename results reproduce the originals exactly, cardinality is preserved under renames and value recodes, and no unit change collapses a count to zero."

All five findings preserved: (i) every drifted gold executes on its drifted database; (ii) no zero-row collapse where the original is non-empty; (iii) rename results reproduce the originals exactly; (iv) cardinality preserved under renames and value recodes; (v) no unit change collapses a count to zero.

Tex adaptation (its audit clause was already a single compressed sentence with variant wording, "renames and recodes", and the hand-screening of the seven clean category merges in place of a separate sentence): findings (i) and (ii) merged in the same pattern —
before: "every drifted gold executes, no result collapses to zero rows, rename results reproduce…"
after: "every drifted gold executes with no result collapsing to zero rows; rename results reproduce…"
All tex findings preserved verbatim otherwise.

## Edit 3 — paragraph splits (MDs only)
§3.2's final long paragraph split at the two topic seams, sentences byte-identical:
(a) defect enumeration, ending "…The 60-task numbers are reported alongside."
(b) audit paragraph, starting "A post-hoc execution audit for this revision re-checks the 51 from the artifacts."
(c) adjustment/executor paragraph, starting "None of this adjustment is optional." and ending "…reproduce digit-for-digit (§7)."
Figure 1 image and caption follow paragraph (c), unchanged. The tex paragraph was NOT split (left as one paragraph for the 12-page budget, per instructions).

## Verification (programmatic, against pre-edit snapshots)
- Word counts (§3.2 incl. heading/figure block): Named MD 930 → 914; Anonymous MD 930 → 914; tex 778 → 779 (+1: "with" in the merged clause).
- §3.2 numeral multiset identical before/after in all three files (MDs: 81 tokens; tex: 85 tokens), including all operator counts, the 0.5/0.3/0.2 weights, 25.4/17.5/0.061/14.9, all nine q-ids, 22, 90, 15, 28, 19.
- MD sentence sequence identical to before except at the Edit 1 site (opener removed) and the Edit 2 site (5 sentences → 1).
- Text outside §3.2 byte-identical in all three files.
- Em dashes in §3.2: 0 before and after, in all copies.

PDFs not rebuilt; commit is local only (not pushed).
