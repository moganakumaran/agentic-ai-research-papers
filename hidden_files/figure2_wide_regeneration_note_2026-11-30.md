# Paper #1 — Figure 2 wide-and-short regeneration — programme note (2026-11-30)

## Why
The §5.1/Figure 2 audit (section5_1_trim_and_fig2_audit_note_2026-11-30.md) found
the PVLDB placement of Figure 2 illegible (~2.33 in wide, ~2.5 pt effective type,
because the tex include's 0.38\textheight cap binds on the tall 8.6 × 12.14 in
plot). The follow-up include-setting sweep showed no setting fixes it within the
12-page budget. Mohan approved the recommended fix: regenerate the plot wide and
short. This note records that regeneration. **Re-layout only: no value, row, or
panel membership changed.**

## New generator and layout spec
- Script: `hidden_files/make_figure2_forest_wide.py` (new; the A16 script
  `make_figure2_forest_a16.py` is untouched). Output: `hidden_files/fig2-forest-wide.png`,
  copied to every ship location (below).
- Canvas: 7.0 × 3.88 in at 300 DPI (2100 × 1164 px), aspect 1.80:1 — designed for
  placement at `width=\textwidth` with placed height 3.88 in ≤ the ~3.9 in the
  page budget absorbs.
- Arrangement: the 5 panels in the original reading order in two columns
  (column 1: repeated original, repeated corrected, drift; column 2: replication
  original, replication corrected), each panel its own axes sharing one x scale;
  the sixth cell (column 2, bottom) carries the legend (GO line, zero line,
  estimate/CI sample, arm key). Zero line and dashed +12 GO line drawn in every
  panel; the GO line is labelled in the legend.
- X scale: tightened from (−24, +27) to (−20, +25), shared by all panels. Every
  whisker (−11.3 … +18.9) and the +12 GO line sit inside with margin; nothing is
  clipped (verified visually on the rendered PNG and on both built PDFs).
- Fonts in absolute points for the 7 in canvas: panel headers 8 pt bold, row
  labels 7.5 pt, value annotations 7 pt, axis ticks 7 pt, legend 7.3 pt, figure
  title 10 pt, axis title 8.5 pt. Colours/markers match the A16 figure
  (#1a5276 markers, #5d8aa8 whiskers, grey zero line, #c0392b dashed GO line).
- Presentation changes (data untouched), made only where the wide geometry
  requires them:
  - Row-label arm descriptors that repeated across panels (fingerprinted memory,
    generic memory, generate-and-select, failure memory) move to the legend's arm
    key. Drift-variant suffixes stay in the drift rows, shortened: (live),
    (stale), (silent), (stale vs live); the legend spells out "silent =
    silent-drift (n = 24)".
  - Panel titles shortened to fit one line at 8 pt in a 3.42 in slot (longest
    measures 3.34 in): "corrected labels, SQL-only" → "corrected, SQL-only"
    (repeated panel), "original labels" → "original" (replication-original
    panel); the replication-corrected title wraps to two lines (column 2 has
    spare height). All n's and the SQL-only basis are preserved; the drift
    header's "silent subset n = 24" moves to the legend.

## Value verification (programmatic, three-way)
A checker (ast-parsed data lists, no execution of either generator) compared
(1) `make_figure2_forest_a16.py`, (2) `make_figure2_forest_wide.py`, (3) the
19-row table in the audit note:
- Per panel, in order — repeated_orig 5/5, repeated_corr 4/4, drift 4/4,
  rep_orig 3/3, rep_corr 3/3: all (point, CI lo, CI hi) identical.
- Audit-note triples == script triples (as sets): 19 == 19.
- **Verdict: PASS 19/19.** The rendered PNG was also read visually: all 19 rows
  and annotations present and legible, no clipped labels or whiskers, GO line at
  +12 in every panel.

## Deployment (new PNG md5 6ecacda9…)
- `files/paper-1-pvldb-submission/figures/fig2-forest.png` (replaced)
- `files/paper-1-manuscript-named-arxiv-pdf/.src/media/figure2-forest.png` (replaced)
- `files/paper-1-manuscript-anonymous-pdf/.src/media/figure2-forest.png` (replaced)
- Reviewer package: `Paper 1 Figure 2 - Paired Differences.png` (was byte-identical
  to the old figure) replaced; package anonymous PDF updated; zip rebuilt —
  36 entries, exactly those 2 entries changed, zip MD5 e4955952….
- Not updated (out of scope, separate/scratch locations): the public-release
  repo copy (~/workspace/paper1-public-release/paper/figures/fig2-forest.png),
  clarity_rewrite_2026-11-29 scratch build dirs, hidden_files/arxiv-v2-build
  (an older, different figure variant).

## Tex change
`files/paper-1-pvldb-submission/main.tex`, Figure 2 include only:
`\includegraphics[width=\textwidth,height=0.38\textheight,keepaspectratio]` →
`\includegraphics[width=\textwidth]`. No other include or text touched.

## Build measurements
- **PVLDB** (TinyTeX pdflatex → bibtex → pdflatex ×2): **12 pages**, references
  begin **p. 11**, 0 errors, 0 undefined references. Figure 2 on **p. 7**,
  rendered **7.00 × 3.88 in** (2100 × 1164 px at 300 ppi effective) — full text
  width at the top of the page; because the canvas is 7 in and it prints at 7 in,
  type is at face value: row labels 7.5 pt, headers 8 pt, annotations/ticks 7 pt
  (vs ~2.5 pt before). Page 7 rendered and read visually: legible throughout.
  main.pdf MD5 eaf87e08….
- **arXiv named** (pandoc 3.6.4 → pdflatex ×2; route pre-validated by reproducing
  the committed .tex byte-for-byte): **25 pages** (was 26 — the shorter figure
  reflows one page out; final reference verified present in extracted text).
  Figure 2 on p. 12 at 5.53 × 3.06 in (85% of the 6.5 in text width, per the MD),
  effective label size ≈ 5.9 pt — same readability as the previous arXiv build.
  Author metadata "Mogana Kumaran Sivaraman"; em dashes 0. MD5 7fe0cd37….
- **arXiv anonymous**: **25 pages**, Author metadata empty; identity strings
  (Mogana / Sivaraman / moganakumaran / Independent Researcher / ieee.org /
  Gap Inc) all 0× in extracted text; em dashes 0. MD5 989d3b8b….
- **Word docx** (pandoc 3.6.4 from the named master MD + standard post-fixes):
  new figure embedded (media image 2100 × 1164, replacing 1720 × 2428); byline
  `<w:br/>` break re-applied (1 insertion, verified); docProps/core.xml title +
  creator set (verified); 5 tables; 21 pass^k superscript runs (same as before).
  Whitespace-normalized text vs the previous docx differs only by the eight
  already-committed wording changes that postdated the last docx build (the five
  consistency fixes of 60bbd1a and the two §5.1 trims of 167e091) — no other text
  difference. MD5 a6feeda3….
