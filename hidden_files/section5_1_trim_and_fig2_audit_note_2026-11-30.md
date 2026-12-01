# Paper #1 — §5.1 trim + Figure 2 audit — programme note (2026-11-30)

## Part 1 — §5.1 trims (approved package: T1, T2; item 3 kept)

Applied to both MD masters (named + anonymous). PVLDB tex required **no change**: its §5.1
already carries the tertile claim as a single merged sentence ("Stratified by
pair-distance tertile, no stratum is significantly positive (near …, mid …, far …
points, all intervals spanning zero), so the null is not hiding among the most similar
task pairs.") and its sensitivity paragraph (tex line 160) has no "Both are in the
table." sentence or equivalent. Tex verified byte-identical to its pre-task state.

- **T1 (both MDs, §5.1, line 158 named / 156 anonymous).**
  Before: "No distance tertile is significantly positive. Every tertile interval spans
  zero. The null is not hiding among the most similar task pairs."
  After: "No distance tertile is significantly positive; every tertile interval spans
  zero. The null is not hiding among the most similar task pairs."
- **T2 (both MDs, §5.1, line 160 named / 158 anonymous).**
  Before: "…the second resamples at the database level instead of the task level, in
  two ways. Both are in the table. Under no resampling scheme does an upper bound
  approach the +12-point GO margin."
  After: "…in two ways. Under no resampling scheme does an upper bound approach the
  +12-point GO margin."
- **Kept explicitly:** "Memory cost more compute and returned nothing." — verified
  present in both MDs.

Verification (programmatic, per MD): text before §5.1 and after §5.1 byte-identical to
pre-edit snapshots; §5.1 numeral multiset identical (79 numerals, no value added,
removed, or altered); whole-file em-dash count 0; diff confined to the two target
lines. PDFs not rebuilt.

## Part 2 — Figure 2 audit (report only; figure not modified)

### Source
Generator: `hidden_files/make_figure2_forest_a16.py` (Amendment A16 regeneration,
2026-11-24; identical copies in `paper1-public-release/code/make_figure2_forest_a16.py`
and the reviewer package). Values are hard-coded in the script from
`hidden_files/a16_sqlonly_results.json` (corrected panels) and
`hidden_files/a16_analysis_drift.json` (drift panel); original-label panels carried
over from the original generator (`paper1-failure-memory-code/make_figure1.py`).
The shipped PNG `files/paper-1-pvldb-submission/figures/fig2-forest.png` is
**byte-identical** (md5 d1ea251b…) to the script output `hidden_files/fig2-forest-a16.png`
and to both arXiv `.src/media/figure2-forest.png` copies, so the script's values are
exactly what is plotted; the rendered PNG was also read visually and every printed
annotation matches the script. Structure: 5 group panels, 19 contrast rows, axis
−24…+27 points, solid zero line, dashed red line at +12 with "GO margin (+12)" label,
per-row numeric annotations at the right.

### Plotted values vs manuscript (all values in points)

| Panel | Contrast | Figure | Manuscript | Verdict |
|---|---|---|---|---|
| Repeated, orig (n=97) | A1 − A0 | −1.8 [−5.7, +2.1] | §5.1 table −1.8 (−5.7…+2.1); abstract same | MATCH |
| | A2 − A0 | −4.6 [−9.5, 0.0] | §5.3 −4.6 (−9.5…0.0); abstract same | MATCH |
| | A2 − A1 | −2.8 [−7.7, +1.6] | §5.3 −2.8 (−7.7…+1.6) | MATCH |
| | A3 − A0 | +9.8 [+4.1, +16.0] | §5.2 table +9.8 (+4.1…+16.0); abstract same | MATCH |
| | A3 − A1 | +11.6 [+5.7, +18.0] | §5.2 table +11.6 (+5.7…+18.0) | MATCH |
| Repeated, corrected SQL-only (n=49) | A1 − A0 | −0.5 [−5.6, +4.6] | §5.1 table −0.5 (−5.6…+4.6) | MATCH |
| | A2 − A0 | −4.1 [−10.2, +1.5] | §5.3 −4.1 (−10.2…+1.5) | MATCH |
| | A3 − A0 | +8.2 [−1.0, +18.4] | §5.2 table +8.2 (−1.0…+18.4); abstract same | MATCH |
| | A3 − A1 | +8.7 [−1.0, +18.9] | §5.2 table +8.7 (−1.0…+18.9) | MATCH |
| Drift, orig, clean-51 | A1 − A0 (live) | −5.4 [−11.3, +0.5] | §5.4 Table 4 −5.4 (−11.3…+0.5) | MATCH |
| | A4 − A0 (stale) | −2.0 [−7.4, +3.4] | §5.4 Table 4 −2.0 (−7.4…+3.4) | MATCH |
| | A4 − A0 (silent only) | 0.0 [−6.3, +5.2] | §5.4 text 0.0 (−6.3…+5.2); abstract same | MATCH |
| | A4 − A1 (stale vs live) | +3.4 [−2.0, +9.3] | §5.4 Table 4 (orig) +3.4 (−2.0…+9.3) | MATCH |
| Replication, orig (n=97) | A1 − A0 | 0.0 [−4.6, +4.6] | §5.5 0.0 (−4.6…+4.6); abstract same | MATCH |
| | A3 − A0 | +0.8 [−6.4, +8.3] | §5.5 +0.8 (−6.4…+8.3) | MATCH |
| | A3 − A1 | +0.8 [−8.0, +9.5] | **not stated anywhere in text/tables** | FIGURE-ONLY |
| Replication, corrected (n=49) | A1 − A0 | +3.6 [+0.0, +8.7] | §5.5 +3.6 (0.0…+8.7) | MATCH |
| | A3 − A0 | +2.6 [−6.1, +11.2] | §5.5 +2.6 (−6.1…+11.2) | MATCH |
| | A3 − A1 | −1.0 [−11.2, +9.2] | **not stated anywhere in text/tables** | FIGURE-ONLY |

**No plotted value contradicts the manuscript.** Every expected anchor from the brief
(A1−A0 −1.8/−0.5, A2−A0 −4.6, A3−A0 +9.8/+8.2, A4−A0 −2.0, replication 0.0/+3.6)
matches exactly.

### Coverage gaps (no wrong values; completeness notes)
1. **Figure-only contrasts:** replication A3 − A1 (both label views) is plotted but
   never reported in §5.5 or any table. Harmless (both null, consistent with the
   text's "A3 is also null"), but the §5 lead-in says the subsections "give all
   numbers in full".
2. **Text-only contrast:** corrected-labels A2 − A1 = −3.6 [−7.7, +0.5] (§5.3) is not
   plotted, although the original-labels A2 − A1 row is — the corrected repeated
   panel has 4 rows against the original panel's 5. Panel asymmetry only.
3. **Paired drift effect not plotted:** §5.4's headline paired drift effect
   (−11.3 [−19.6, −3.9] original; −7.4 [−17.7, +2.5] corrected; also in the abstract)
   does not appear in the figure. The caption promises "arm contrasts", which the
   drift effect is not, so the caption is accurate; the drift panel plots arm
   contrasts on the drifted tasks (original labels only, as its panel header states;
   the corrected-view A4 − A1 interval [−2.9, +9.8] in Table 4 is likewise not
   plotted).
4. §5.6 (verifier ablation, transplant) and §5.7 (pass^k) contrasts are not in the
   figure; consistent with the caption's scope and the §5 lead-in, which assigns
   A14/A15 numbers to the subsections.

### Caption agreement
MD caption and tex caption agree in substance (tex: "covering the … split" for MD's
"for the arm contrasts on the … split"). The figure contains everything the caption
enumerates: repeated-failure split in both label views ✓, drift split ✓ (original
labels, clean-51 — panel header discloses this), Qwen2.5-Coder-32B replication in
both label views ✓, dashed line at exactly +12 labelled "GO margin (+12)" ✓
(verified in the generator: `axvline(12, ls="--")`, and visually on the axis).
**Caption verdict: accurate, no change needed.**

### Production quality
- The PNG itself: 1720 × 2428 px at 200 DPI (8.6 × 12.14 in native). At native size
  all labels, whiskers, and annotations are crisp and legible; no clipped labels, no
  overlapping whiskers or text (the right-hand value column at x = 19.8 clears the
  longest whisker, +18.9). Panel headers state n and label basis.
- **arXiv/MD build (width 85%):** placed at 5.53 in wide × 7.81 in tall (311 ppi
  effective). Type scales to ≈5.5–6 pt — small but readable. Acceptable.
- **PVLDB build — DEFECT:** main.tex includes the figure as a `figure*` with
  `width=\textwidth, height=0.38\textheight, keepaspectratio`. The height cap binds
  on this tall (1.41:1 h:w) plot: in the current main.pdf (p. 7) the image is placed
  at only **≈2.33 in wide × 3.29 in tall** (738 ppi effective), centred at the top of
  the page with most of the width empty. Effective type size ≈2.3–2.6 pt — the row
  labels and numeric annotations are **illegible in print** (verified by rendering
  p. 7). The figure's content is correct; its PVLDB placement is not.
- Recommendation (for Mohan's decision; not applied): fix the PVLDB placement of
  Figure 2 — e.g. drop the 0.38\textheight cap and let the figure* take the height
  it needs (page-budget impact to be judged against the 12 pp ceiling), or
  regenerate the plot in a wider/shorter layout (two side-by-side panel columns,
  larger row fonts). Secondary, optional: add the corrected A2 − A1 row for panel
  symmetry and either report the replication A3 − A1 values in §5.5 or accept them
  as figure-only.

### Figure 1 cross-check (§3.2, cheap pass)
Caption (both copies): "Drift-split composition: 60 execution-verified variants by
operator, split into silent (33) and overt (27)." The chart (fig1-drift.png,
1720 × 840 @ 200 DPI, from `paper1-failure-memory-code/make_figure2.py` reading
drift_spec.csv) shows exactly that: column rename 23 and type change 4 in overt red
(27 total), value recode 10, unit change 9, category merge 9, temporal grain 4, null
semantics 1 in silent blue (33 total); counts sum to 60 and match §3.2's operator
counts (23/10/9/9/4/4/1). Caption and content agree; the in-figure title restates the
caption, which is redundant but harmless. No defect.

---

## Addendum (2026-11-30, later) — PVLDB Figure 2 placement fix attempt: include-setting sweep

Mohan approved fixing the PVLDB Figure 2 placement. A full include-setting sweep
was run (TinyTeX pdflatex -> bibtex -> pdflatex x2 per setting; rendered size
measured with pdfimages; refs page = page carrying the REFERENCES heading).
The generator's fonts are 9.5 pt panel headers / 9 pt row labels / 8.5 pt value
annotations / 8 pt GO label on an 8.6 in-wide canvas, so effective type scales
linearly with rendered width (type_pt x W / 8.6). Baseline for comparison:
committed main.pdf = 12 pp, refs begin p. 11, Figure 2 on p. 7.

| Include setting | Rendered W x H | Eff. type (8-9.5 pt text) | Pages | Refs begin | Notes |
|---|---|---|---|---|---|
| width=\textwidth, height=0.38\textheight, keepaspectratio (committed) | 2.33 x 3.29 in | ~2.3-2.6 pt | 12 | p. 11 | height cap binds; illegible |
| height=0.40\textheight | 2.45 x 3.46 in | ~2.4-2.7 pt | 12 | p. 11 | |
| height=0.45\textheight | 2.76 x 3.90 in | ~2.7-3.1 pt | 12 | p. 11 | largest 12-page setting found |
| height=0.50\textheight | 3.07 x 4.33 in | ~3.0-3.4 pt | 13 | p. 11 | p. 13 holds only ~155 words (Appendix A tail) |
| height=0.60\textheight | 3.68 x 5.20 in | ~3.6-4.1 pt | 13 | p. 11 | |
| height=0.65\textheight | 3.99 x 5.63 in | ~3.9-4.5 pt | 13 | p. 11 | |
| height=0.70\textheight | 4.30 x 6.07 in | ~4.2-4.8 pt | 13 | p. 12 | |
| height=0.85\textheight | 5.21 x 7.36 in | ~5.1-5.8 pt | 13 | p. 12 | legible, but +1 page and refs slip |
| width=\textwidth (cap removed) | 6.99 x 9.87 in | ~6.8-7.7 pt | 13 | - | "Float too large for page by 133.7 pt"; figure deferred to p. 13 |

**Conclusion: no include setting achieves legibility within the page budget.**
The binding constraint is total volume, not float placement: the committed
12-page paper has essentially no slack (p. 12 is full; the first overflow, at
height=0.50\textheight, spills only ~155 words onto p. 13). The largest setting
that preserves 12 pp / refs p. 11 is height=0.45\textheight -> 2.76 in wide,
~3 pt effective type — still illegible. Note the goal's two thresholds are
themselves slightly inconsistent for this plot: 4.5 in wide yields only
~4.4-5.0 pt for the 8-8.5 pt annotations; a true 5.5 pt needs ~5.7-5.9 in
rendered width (the arXiv build at 5.53 in gives ~5.5-6 pt). Every setting at
or above ~5.2 in wide costs a 13th page and, from 0.70\textheight up, pushes
REFERENCES to p. 12.

**What a real fix requires (decision for Mohan; nothing applied):**
1. Regenerate the plot in a wide, multi-column panel layout whose placed
   height at width=\textwidth (7 in) stays <= ~3.9 in (the height the current
   page budget can absorb, per the 0.45\textheight point), with fonts re-set
   in absolute points for the 7 in canvas (~7-8.5 pt renders at face value).
   That is an aspect flip from the current 0.71:1 (w:h) to >= ~1.8:1, e.g.
   panels in a 2-column grid; row pitch and the -24...+27 axis fit, but it is
   a genuine re-layout of the figure, not a re-render.
2. Or accept ~5.2 in-wide placement (height=0.85\textheight) and find ~half a
   page elsewhere — the paper goes to 13 pp as-is, which the 12-page PVLDB
   limit does not allow without trims (out of scope here).
3. Or split Figure 2 into two smaller figures placed at different points;
   volume-neutral only if combined height stays within the same ~3.9 in
   budget at legible font sizes, which again means re-set fonts/layout.

**End state of this attempt:** main.tex and main.pdf restored byte-identical
to the committed versions (git-clean); the sweep's builds were discarded.
A fresh build of the committed tex was verified during the sweep: 12 pp,
refs p. 11, Figure 2 p. 7 at 2.33 in, 0 em dashes in extracted text, 0
undefined references. (Its extracted text differs from the committed main.pdf
on pp. 3-12 solely by the five wording fixes of commit 60bbd1a plus reflow —
the committed PDF was built 2026-12-01 02:10, before that commit, whose
worker note already recorded "PDFs not rebuilt".)
