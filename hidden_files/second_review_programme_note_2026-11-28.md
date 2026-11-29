# Second-review programme note — 2026-11-28

Scope: execute the second GPT review round (Phases 1–3) on Paper #1: verify against the 2026-11-28 adjudication + current manuscript, compute the genuinely new items, revise all copies, rebuild all PDFs, refresh packages, regenerate the Word doc. $0 spend; no new model calls; frozen protocol, traces, and the arXiv v1 archive untouched.

## New computations (this round only; everything else reuses the adjudication)

1. **Precision extension** (`second_review_precision_analysis.py` → `second_review_precision_results.json`). Gates passed: reproduces Analysis C exactly (24/100 original; 21/62 corrected) and Analysis B counts (364/400 retrieved; 100 eligible).
   - Wilson 95% CIs: original 24.0% [16.7, 33.2]; corrected-basis 33.9% [23.3, 46.3].
   - Same-62 subset: original-basis 18/62 = 29.0% [19.2, 41.3]; corrected 21/62 = 33.9%; 2×2 both 17 / orig-only 1 / corr-only 4 / neither 40. Label-basis delta on identical episodes: +4.8 pts (the naive 24.0-vs-33.9 gap of 9.9 pts mixes denominators).
   - 100 episodes span 47 distinct S1 tasks; 14 tasks have ≥1 correct episode; 10 tasks all-correct. Each (run, S1 task) store slot holds exactly 1 episode (no mixed group exists).
   - Downstream (descriptive, adversely selected): paired-episode-correct trajectories (24 traj / 14 tasks): A1 0.417, A0 0.417, A1−A0 +0.0 (task bootstrap [0.0, 0.0] — every task's paired difference is exactly 0). Paired-episode-incorrect (76 traj / 37 tasks): A1 0.447, A0 0.539, −9.2 pts [−16.9, +2.0].
2. **Clean-51 drift audit** (`second_review_drift_audit.py` → `second_review_drift_audit.json`, log alongside). Execution checks C1–C6 at the A16 90-second limit over all 60 tasks. Clean-51: **0 flags**. Controls: 7/9 defective re-detected (6 empty-gold unit changes via zero-row collapse; q862 via count-collapse). q1471/q98 (category merges) invisible to execution checks — as expected; their defect is semantic. Manual screen of the 7 clean merges: none removes its question's target category; 5/7 leave the gold result identical; q197/q198 (toxicology averages) change value only because the merged molecule enters the average — questions remain answerable and non-degenerate. q549/q861/q1334 spot-verified result-identical.

## Text changes

17 MD edits + 15 tex additions + 19 + 4 + 2 tex condensations/trims, all exact-match count-asserted (`second_review_md_edits.py`, `second_review_tex_edits.py`, `second_review_tex_condense.py`, plus two inline asserted batches). Drift-audit passage added after the builds' first pass (MD full version; tex compressed). Full before/after inventory is in the resolution report's change log and the PVLDB CHANGELOG entry (candidate Amendment A18, manuscript-only label).

## Builds

- PVLDB main.pdf: 12 pp, refs begin p. 11, 0 errors/undefined/overfull, refs.bib 32 = bbl 32. MD5 1738e8f1545ca16726de1b7bb12339ec. Synced to public repo.
- arXiv named: 25 pp (was 24), MD5 9db1bb53347ae22dd0efd58d630819c9. Anonymous: 25 pp, MD5 fd3512f207193b8b5dc71057e5548f53, Author metadata empty, 0 identifying strings. Figures on pp. 8/12 in both (pdfimages). Build route: pandoc 3.6.4 → pdflatex with reconstructed header (newtxtext, 12pt, linestretch 1.1, letter, 1in; \DeclareUnicodeCharacter set for the 8 raw characters pandoc leaves; \AtBeginDocument hypersetup for pdftitle/pdfauthor). The v2 build used pandoc 3.14 from /tmp (not persistent); 3.6.4 output verified equivalent on fonts, glyphs (163 U+2212 minuses extracted), figure placement, and metadata.
- Compressed abstract: 1,904 chars (cap 1,920). Comments: 25 pages.
- Reviewer package zip MD5 b10023d547b2446a062c34d3ce44b2ba (36 entries); Overleaf bundle MD5 3dce5114aaa2ef85a1944184a2074bc2.
- Word docx regenerated: 11,932 words (pandoc plain count), 2 media images, "Gap Inc." 0×, "Paper #1 pilot" 0×.

## Decisions recorded

- "Compute-Fair" title NOT changed (author's standing decision; arXiv submission in flight); §4 definition added instead. Flagged in the report.
- Amendment-history condensing: done only where text was duplicated (A16 provenance §3.1/§7; duplicated §5.6 comparison); nothing moved to an appendix (PVLDB counts appendix pages). Fuller narrative remains in the arXiv MD where length allows and in the protocol file.
- Compressed abstract does not carry the new precision clause (no room); flagged for author re-approval.
- Commits local in both repos; NOT pushed (no token in hand).
