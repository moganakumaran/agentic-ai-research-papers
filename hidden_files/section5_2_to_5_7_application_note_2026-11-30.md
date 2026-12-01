# Paper 1 — §5.2–§5.7 Trim Package Application Note — 2026-11-30

Applied the RECOMMENDED items from `files/Paper 1 Section 5.2-5.7 Audit and Trim Packages - 2026-11-30.md` to all three copies: named MD, anonymous MD, PVLDB `main.tex`. 13 items applied (12 trims/fixes + 1 addition). PDFs/docx/reviewer package rebuilt. Committed locally, not pushed.

## ⚠ PVLDB page-count deviation (author decision needed)

The rebuilt PVLDB `main.pdf` is **13 pages**, not 12. References still begin on **p. 11**, 0 errors, 0 undefined references, Figure 2 still at the top of **p. 7** rendered 7.00 in wide. The spill is small: the Appendix A tail (86 extracted words) flows onto p. 13.

Diagnosis (verified, not conjectured): a clean rebuild of the **pre-edit** tex in a scratch copy of the submission dir, same toolchain (TinyTeX pdflatex → bibtex → pdflatex ×2), gives **12 pages** (MD5 3a70ce73…). A clean rebuild of the post-edit tex gives 13. The approved edits are net-negative in the tex (§5.2–§5.7 region 2,769 → 2,739 words), so the extra page is a float/heading reflow cascade in a layout with zero slack (cf. the Figure 2 placement sweep: the first overflow setting spilled only ~155 words), not added content. No extra trim or layout change was invented to force 12 pp — recovering the page needs ~a few lines of additional cuts or a layout tweak, which is an author decision. All other outputs were rebuilt consistently with the new sources regardless.

## Items applied — MD copies (named and anonymous; §5 text byte-identical in both, before and after)

**5.2-1** — Before: "The replication (§5.5) adds a third leg: under a strictly enforced token cap, A3 is null on original labels too. So the +9.8 rests jointly on the label view, the token budget, and the verifier asymmetry. No single contrast rescues it as a method win." → After: "The replication (§5.5) adds a third leg: under a strictly enforced token cap, A3 is null on original labels too."

**5.2-2** — Before: "…apply (§3.3). And the verifier matters here. Section 5.6 shows it is a net harm: removing it raises A0 by 8.5 points." → After: "…apply (§3.3). Section 5.6 shows the verifier is a net harm: removing it raises A0 by 8.5 points."

**5.2-3** — Before: "So we also computed the original-label contrasts on the identical 49 tasks, from the stored traces." → After: "So we also computed the original-label contrasts on the identical 49 tasks."

**5.3-1** — Before: "This section reports the generic-memory arm. It is also null." → After: "It is also null."

**5.3-2** — Before: "The A1–A2 contrast is therefore not a pure fingerprint ablation. The fingerprint mechanism itself, at this strictness, is nearly inert. We report that as a mechanism finding. It is also a bound on what our null says about fingerprint designs in general." → After: "The A1–A2 contrast is therefore not a pure fingerprint ablation. We report the mechanism's near-inertness at this strictness as a mechanism finding. It is also a bound on what our null says about fingerprint designs in general."

**5.4-2** — Before: "On the clean-51, the arm contrasts' point estimates coincide across label views. Their intervals coincide exactly for A1−A0 and A4−A0. The A4−A1 interval is slightly wider on corrected labels (−2.9…+9.8) than on original labels (−2.0…+9.3)." → After: "On the clean-51, point estimates coincide across label views, and intervals coincide exactly except A4−A1, slightly wider on corrected labels (−2.9…+9.8) than on original labels (−2.0…+9.3)."

**5.4-3** — Before: "They are excluded from the primary analysis below (clean-51). The 60-task numbers follow alongside. The paired drift effect on identical tasks is…" → After: "They are excluded from the primary analysis below (clean-51). The paired drift effect on identical tasks is…"

**5.4-4** — Before: "A4's frozen stores were not empty: 16–22 episodes per run (§3.3)." → After: "A4's frozen stores were not empty (§3.3)."

**5.5-1** — Before: "And its A3 cap was re-estimated and enforced over the whole trajectory, as described below." → After: "And its A3 cap was re-estimated, as described below."

**5.5-3 (ADDITION)** — Inserted after "A3−A0 is +2.6 (−6.1…+11.2)." in §5.5's results paragraph: "Against A1, A3 is likewise null on both views: +0.8 points (−8.0…+9.5) on original labels and −1.0 points (−11.2…+9.2) on corrected labels."

**5.6-1** — Before: "This section ablates the self-verifier. The verifier turns out to be a net harm…" → After: "The verifier turns out to be a net harm…"

**5.6-2** — Before: "An ablation under Amendment A14 answers this directly. The answer has two parts. The ablation covers arms A0 and A1…" → After: "An ablation under Amendment A14 answers this directly. The ablation covers arms A0 and A1…"

**5.6-4** — Before: "It runs 4 runs and 1,600 trajectories." → After: "It covers 4 runs and 1,600 trajectories."

## Items applied — PVLDB tex (8 edits; adaptations noted)

- **5.2-1**: tex form "…A3 is null on original labels too. So the $+9.8$ rests jointly on the label view, the token budget, and the verifier asymmetry; no single contrast rescues it as a method win." → "…A3 is null on original labels too."
- **5.2-2**: "…apply (\S3.3). The verifier matters here: \S5.6 shows it is a net harm, and removing it raises A0 by 8.5 points, so part of A3's advantage…" → "…apply (\S3.3). \S5.6 shows the verifier is a net harm, and removing it raises A0 by 8.5 points, so part of A3's advantage…" (filler bridge removed; tex's trailing clause kept).
- **5.2-3**: "…on the identical 49 tasks, from the stored traces." → "…on the identical 49 tasks."
- **5.3-2**: same merge as MD (tex uses A1--A2).
- **5.4-3**: "…excluded from the primary analysis below (clean-51); the 60-task numbers follow alongside." → "…excluded from the primary analysis below (clean-51)."
- **5.4-4**: "A4's frozen stores were not empty (16--22 episodes per run, \S3.3), so…" → "A4's frozen stores were not empty (\S3.3), so…"
- **5.5-3 (ADDITION)**: after "A3$-$A0 is $+2.6$ ($-6.1\ldots+11.2$)." inserted "Against A1, A3 is likewise null on both views: $+0.8$ points ($-8.0\ldots+9.5$) on original labels and $-1.0$ points ($-11.2\ldots+9.2$) on corrected labels."
- **5.6-2**: "…answers this directly, and the answer has two parts." → "…answers this directly."

**No tex counterpart (no change made, by design):**
- **5.3-1**: tex §5.3 has no meta-opener; it opens directly with A2's scores.
- **5.4-2**: tex already carries the compressed single-sentence form ("On the clean-51 the arm contrasts' point estimates coincide across label views (only the A4$-$A1 interval widens slightly on corrected labels, $-2.9\ldots+9.8$ vs $-2.0\ldots+9.3$); …") — the item's intent is already satisfied; left unchanged.
- **5.5-1**: tex states the cap's re-estimation and whole-trajectory enforcement once, in a single combined sentence (the informative instance, selector call included); the duplicated first mention the item targets does not exist in the tex.
- **5.6-1**: tex §5.6 has no meta-opener.
- **5.6-4**: tex carries "(…; 4 runs, 1,600 trajectories)" — no "runs 4 runs" phrasing to fix.

## Exclusions honoured (verified by guard strings present, count 1, before and after, in every copy)

1. **§5.4 gloss kept** (Mohan's decision): MD "It is about 11 points on original labels and 7 on corrected labels." present once in each MD; tex parenthetical "(about 11 points on original labels, 7 on corrected)" present in tex and in the rebuilt PVLDB PDF text. Item 5.4-1 NOT applied.
2. **5.4-5** (optional, keep): "Live memory (A1) is likewise null under drift on both views: −5.4 points on each (−11.3…+0.5)." unchanged.
3. **5.5-2** (optional, keep): "One process disclosure, in the spirit of this paper: …" unchanged in MDs (tex never carried the phrase).
4. **5.6-3** (optional, keep): "That condition carried a structural caveat, which we state plainly." unchanged.
5. **5.7-1** (optional, keep): "A resolution caveat applies." unchanged; §5.7 word count identical (275 → 275).

## Verification (per file, programmatic)

- **Confinement**: text before §5.2 and from §6/Discussion onward byte-identical to pre-edit snapshots in all three files; §5.1 identical; diffs confined to the package items above. Named and anonymous MD §5 remain byte-identical to each other. Docx text diff vs previous docx = exactly the 13 package edits.
- **Word counts (MD, both copies)**: §5.2 859→826 (−33), §5.3 292→281 (−11), §5.4 615→597 (−18; smaller than the package's −33 estimate because excluded 5.4-1 would have contributed −13), §5.5 571→587 (+16 net = −6 trim + 22 addition), §5.6 604→594 (−10), §5.7 275→275 (0). Total §5.2–§5.7: 3,216 → 3,160.
- **Word counts (tex)**: §5.2 710→678, §5.3 251→246, §5.4 557→548, §5.5 480→502 (+22, addition only), §5.6 512→506, §5.7 259→259. Region 2,769 → 2,739.
- **Numerals**: no numeral value altered anywhere. Token-level accounting — removed tokens occur only inside approved cut passages: MD §5.2–§5.7: "9.8"×1 (5.2-1), "60"×1 (5.4-3), "16"×1 and "22"×1 (5.4-4), and arm-label digits "0"×2, "4"×1, "1"×1 inside §5.4-2's compressed arm mentions ("for A1−A0 and A4−A0. The A4−A1 interval" → "except A4−A1"); tex: "9.8"×1, "60"×1, "16"×1, "22"×1. Added tokens are exactly the §5.5 addition's own: 0.8, 8.0, 9.5, 1.0, 11.2, 9.2 (plus its "A1"/"A3" label digits 1 and 3).
- **Em dashes**: 0 in both MDs, the tex, and all rebuilt PDFs.

## Build results (established routes)

- **PVLDB** (TinyTeX pdflatex → bibtex → pdflatex ×2, clean aux state): **13 pages** (see deviation above), references begin p. 11, 0 errors, 0 undefined refs; Figure 2 top of p. 7, image 2100×1164 at 300 ppi = 7.00 in wide; addition sentence and 5.2-1 cut verified in extracted text. main.pdf MD5 `dcd093be…`.
- **arXiv named** (.src MD refreshed from master — media figure-path lines only; pandoc 3.6.4 invocation pre-validated by byte-identical reproduction of the committed .tex from the old .src MD; pdflatex ×2): **25 pages**, Author "Mogana Kumaran Sivaraman", final reference present, Figure 2 on p. 12 at 5.53 in wide, em dashes 0. MD5 `14ae15ca…`. (Side effect of the refresh: the shipped arXiv PDFs now also carry the earlier 60bbd1a consistency fixes and 167e091 §5.1 trims, which the stale .src MDs had lagged.)
- **arXiv anonymous**: **25 pages**, Author metadata empty; Mogana / Sivaraman / moganakumaran / Independent Researcher / ieee.org / Gap all 0× in extracted text; em dashes 0. MD5 `69369b79…`.
- **Word docx** (pandoc 3.6.4 from named master + post-fixes: byline `<w:br/>` inserted before the affiliation run — verified present exactly in that run; docProps/core.xml title + creator set): 5 tables, 21 pass^k superscript runs, 2 images (fig2 = new 2100×1164 wide figure). MD5 `ae774a44…`.
- **Reviewer package**: anonymous MD copies regenerated from the new anonymous master with the package's figure-path rewrites (`<Paper 1 Figure 1 - Drift Split.png>`, `<Paper 1 Figure 2 - Paired Differences.png>`); anonymous PDF replaced with the new build; zip rebuilt at 36 entries — exactly 3 entries changed (02-…-anonymous.md, 02-…-anonymous.pdf, Paper 1 Manuscript Draft - Anonymous.md); cover note and request note byte-identical. Zip MD5 `ac879d6c…`.
