# §8 micro-items + PVLDB page recovery — programme note (2026-11-30)

## Phase 1 — §8 micro-items (approved by Mohan)

Applied to the named MD, anonymous MD, and PVLDB main.tex.

1. **Merge** (both MDs, verbatim):
   - Before: "The result holds in both variants of the retrieval design we test. It holds on two models, on structurally similar task pairs, and under drift."
   - After: "The result holds in both variants of the retrieval design we test, on two models, on structurally similar task pairs, and under drift."
   - Tex: no change needed — the tex §8 already carries the merged single-sentence form ("…did not help a Text-to-SQL agent on BIRD: in both retrieval-design variants, on two models, on structurally similar task pairs, and under drift, where stale memory also did not hurt."). Verified present once.
2. **Gloss** (all three copies):
   - Before: "The study's one apparent win was not robust to corrected labels on the identical tasks"
   - After: "The study's one apparent win, generate-and-select, was not robust to corrected labels on the identical tasks"

Verification (programmatic, vs pre-edit snapshots): diffs confined to the §8 paragraph (line 271 in each file); text outside §8 byte-identical in all three files; numeral multisets identical in all three files (no numeral added, removed, or altered); em dashes 0 in all three files. §8 word counts: named MD 182 → 181; anonymous MD 182 → 181; tex 222 → 223 whitespace tokens (the +2-word gloss, no merge needed).

## Phase 2 — PVLDB page recovery, production levers only (zero text changes)

Starting state: PVLDB build 13 pp (Appendix A tail ~86 words on p. 13), references begin p. 11, Figure 2 top of p. 7 rendered 7.00 × 3.88 in (2100 × 1164 px at 300 ppi).

### Scratch test (in /tmp/pvldb_scratch, TinyTeX pdflatex → bibtex → pdflatex ×2)

- **Baseline** (committed tex + Phase 1 gloss): 13 pp, refs p. 11, Figure 2 p. 7 at 7.00 × 3.88 in, 0 undefined refs.
- **Lever (a)** — insert `\small` immediately after `\appendix` (appendix prose set small; the Verbatim prompt blocks already use `fontsize=\scriptsize` and are unaffected): **12 pp, refs p. 11**, Figure 2 unchanged (p. 7, 2100 × 1164 at 300 ppi = 7.00 × 3.88 in). Appendix first page rendered and read visually: references conclude at the top of p. 12, "A PROMPTS" follows with A.1–A.5 complete on the page; prose slightly smaller, headings and verbatim blocks clean, nothing cramped or clipped.
- **Lever (b)** (float-spacing tightening): **not needed and not tested further** — lever (a) alone reached the target.

### Application to the real tex

The identical one-line change (`\small` after `\appendix`) was applied to `files/paper-1-pvldb-submission/main.tex` — the only production change; no text anywhere was altered by Phase 2. Full rebuild of all outputs followed.

## Final build states

- **PVLDB** `main.pdf`: **12 pages**, references begin **p. 11**, 0 errors / 0 undefined references, Figure 2 top of p. 7 at 7.00 × 3.88 in, §8 gloss verified in extracted text, em dashes 0. MD5 `6dec226e…`. Appendix rendered from the real build and inspected: A.1–A.5 complete on p. 12.
- **arXiv named** (`.src` MD refreshed from master — diff vs master exactly the two `media/` figure-path lines; pandoc 3.6.4 route pre-validated by byte-identical reproduction of both committed `.tex` files from the stale `.src` MDs, with `-V fontsize=12pt -V geometry=letterpaper -V geometry=margin=1in -V fontfamily=newtx -V linestretch=1.1 -H header-*.tex`; pdflatex ×2): **25 pages**, Author metadata "Mogana Kumaran Sivaraman", final reference present, Figure 2 p. 12 at 5.53 in wide, §8 merge + gloss verified in extracted text, em dashes 0. MD5 `f30bcba3…`. (Side effect of the refresh: the arXiv PDFs now also carry the §6 trims of 0237cf3 and the §7 merges of 69ab1fa, which the stale `.src` MDs had lagged.)
- **arXiv anonymous**: **25 pages**, Author metadata empty; Mogana / Sivaraman / moganakumaran / Independent Researcher / ieee.org / Gap all 0× in extracted text; §8 gloss present; final reference present; em dashes 0. MD5 `f957b29c…`.
- **Word docx** (pandoc 3.6.4 from the named master + standard post-fixes: `<w:br/>` inserted inside the italic affiliation run after its run properties, replicating the previous build's exact placement; docProps/core.xml dc:title + dc:creator set to the previous build's values): 5 tables, 21 pass^k superscript runs, 2 images (fig2 = new 2100 × 1164 wide figure), §8 gloss present. MD5 `8a72f494…`.
- **Reviewer package** zip: rebuilt at **36 entries** in the original order; exactly 3 entries changed by content (02-paper-1-manuscript-anonymous.md, 02-paper-1-manuscript-anonymous.pdf, Paper 1 Manuscript Draft - Anonymous.md — the MDs regenerated from the new anonymous master with the package's `<Paper 1 Figure …>` path rewrites, diff vs master exactly the two figure lines; the PDF is the new anonymous build); cover note and review-request note byte-identical. Zip MD5 `37dd77cf…`.

## Notes

- The stale `meta.json` "pages" values in the arXiv output dirs were left untouched, per established practice.
- Nothing was pushed.
