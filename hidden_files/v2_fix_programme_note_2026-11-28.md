# arXiv v2 fix programme — 2026-11-28 (manuscript-text round; NOT a protocol amendment)

**Source.** `files/Paper 1 Submission Readiness Review - 2026-11-28.md`, fix list
items 1–7. **Approval.** Mohan approved all items on 2026-11-28 ("Apply the v2 fixes
and advisories"). No protocol term, split, manifest, analysis, or number in the
study record changed. The archived arXiv v1
(`hidden_files/arxiv_v1_as_submitted_2026-11-28/`, named PDF MD5 9ad67dfa…, MD MD5
49fe6bc0…) was re-verified untouched at the end of this round.

## Copies inventory (all swept)

Canonical texts edited with exact-match, count-asserted replacements:
1. `files/paper-1-pvldb-submission/main.tex`
2. `~/workspace/paper1-public-release/paper/manuscript-pvldb.tex` (byte-identical
   to 1 before and after)
3. `files/Paper 1 Manuscript Draft - Named (arXiv).md`
4. `files/Paper 1 Manuscript Draft - Anonymous.md`
5. `files/paper-1-reviewer-package/02-paper-1-manuscript-anonymous.md`
6. `files/paper-1-reviewer-package/Paper 1 Manuscript Draft - Anonymous.md`
   (5 and 6 byte-identical to each other; they differ from 4 only in the two
   figure-embed path lines, which use the package-local figure filenames)
7. `files/paper-1-manuscript-named-arxiv-pdf/.src/manuscript-named.md`
8. `files/paper-1-manuscript-anonymous-pdf/.src/manuscript-anonymous.md`

Figure 2 image installed in: PVLDB `figures/fig2-forest.png`, public repo
`paper/figures/fig2-forest.png`, `files/Paper 1 Figure 2 - Paired Differences.png`,
reviewer package figure of the same name, `hidden_files/fig2-forest-a16.png`, and
both `.src/media/figure2-forest.png` files. The beginner explainer carries no copy
of the forest figure (its charts are its own) and was not touched.

## The seven fixes

1. **Figures in the arXiv build (must).** Embeds added at the caption positions in
   all six MD copies (per-copy relative paths to the identical image files;
   `{width=85%}`, empty alt, so the existing bold caption paragraphs remain the
   captions). Rebuilt both arXiv PDFs via pandoc 3.14 → pdflatex (TinyTeX;
   newtxtext, 12pt, linestretch 1.1, letter, 1in margins; header carries the
   hypersetup + xurl + Unicode declarations). `pdfimages`: named — Figure 1
   (1720×840) on p. 8, Figure 2 (1720×2428) on p. 12; anonymous identical. Caption
   paragraphs sit on the same pages as their figures (verified by text search and
   by rendering pp. 8 and 12). Page count 22 → **24** in both (the figures are
   now present). Method gate: before the fixed build, the same command rebuilt
   the pre-fix MD to 22 pages with identical fonts (TeXGyreTermesX) and
   word-identical extracted text; page-break positions drift slightly from the
   A17 build, content and count do not.
2. **URL overflow (should).** Root cause: pandoc emitted the artifact URL as
   plain text (no `\url`), whose first hyphen break point falls past the margin;
   xurl alone could not help. Fix: the URL in the two named MD copies is now an
   explicit autolink `(<https://…>)`, rendered text unchanged; the rebuilt p. 22
   breaks the URL across lines inside the margins (visually verified at 110 dpi).
   The anonymous MD carries no URL (anonymized artifact section) and needed no
   change. PVLDB typesetting untouched.
3. **Figure 2 title (advisory).** Title changed in all three generator scripts
   (`make_figure2_a16.py` ×2, `hidden_files/make_figure2_forest_a16.py`) from
   "Paper #1 pilot: paired pass@1 differences by arm contrast and label view" to
   "Paired pass@1 differences by arm contrast and label view". Parity protocol:
   the unmodified script first regenerated the previous figure byte-for-byte
   (MD5 61a88d16b039595c9484c47453e19da1); after the title-only edit, both figures
   were read visually and all 19 data rows transcribed — 57/57 numbers (point,
   CI low, CI high) identical, group headers and GO-margin annotation identical.
   New figure MD5 d1ea251ba4b662e98b5094867f95a247.
4. **Abstract splits (advisory).** DiD sentence (57 words) split after "boundary"
   and after "demonstrated"; verifier sentence (48 words) split after "win".
   Applied to the abstract in both tex copies and all MD copies; no number, sign,
   interval, or claim changed. Compressed abstract (metadata file): the DiD
   passage is not present there; the verifier content appears inside the combined
   generate-and-select sentence, which was split at the same clause ("…on
   corrected labels. Against the verifier-matched baseline…"). New count
   **1,906 characters** (was 1,910; cap 1,920), 285 words; the metadata file's
   count line and Comments page count (24) were updated with dated notes.
   Flagged, not edited: the metadata file's "Abstract (verbatim)" section is the
   2026-11-25 record copy and still carries the pre-A17 A3 wording; it is a dated
   extraction, left as a record.
5. **Em dashes (advisory).** MD named copy: Abstract 2 → 0 (via Fix 4), §1 6 → 4
   (the §1 DiD dash removed by Fix 6; "stored — against an oracle" → colon),
   §6 6 → 4 (budget-overshoot parenthetical pair → parentheses). Total 80 → 74;
   density ≈ 7.3 → 6.8 per 1,000 words. Tex: §1 3 → 2 (Fix 6 only; the tex §1
   has no equivalent of the MD's other parenthetical pairs), §6 3 → 1 (the pair
   converted, as in the MD). Total 68 → 63.
6. **Duplication trims (advisory).** §1 Contribution 2: the abstract-verbatim DiD
   passage and "All of the movement sits…" sentence replaced by varied wording
   with identical numbers (+10.2, +8.2, −2.0 [−8.2, +4.6], 12 tasks); the
   abstract's versions remain canonical (one occurrence of the old passage per
   copy, in the abstract, verified). §7 trims (both copies): provenance bullet —
   the eight-question enumeration replaced by a (§3.1) cross-reference; drift
   bullet — the "60-task numbers are reported alongside" clause folded into a
   (§5.4) cross-reference, and the 90-second-limit passage shortened to the limit
   fact plus a (§3.2) cross-reference, keeping the ~4-points-per-arm consequence
   (77 vs 87 passes). No limitation statement was removed.
7. **Table callouts (advisory).** §5.4 lead-in now "Table 1 reports the arm
   contrasts against the drifted baseline…"; §5.7 lead-in now "…so we report it
   in Table 2 for the primary contrasts…". Both copies; verified ×1 each in
   sources and in all three PDFs' extracted text.

## Rebuilds and verification

- PVLDB `main.pdf` (TinyTeX, pdflatex → bibtex → pdflatex ×2): **12 pages**,
  references begin on p. 11 (visually confirmed; [1] on p. 11, REFERENCES heading
  p. 11), 0 errors, 0 undefined citations/references, 0 overfull boxes.
  MD5 172aa2fdf12a98fef554476ed26bc8ac. Copied to the public repo
  `paper/manuscript-pvldb.pdf`. Ceiling check: PASS — the round is
  length-neutral to slightly negative in the tex (two splits and one variation
  are length-neutral; the §7 trims shorten; the two callouts add 9 words).
- arXiv named PDF: **24 pages**, MD5 04f2a66f0970358ab6cd5f1873fa833d, Author
  metadata = Mogana Kumaran Sivaraman. Anonymous PDF: **24 pages**,
  MD5 fb989226cd98a145148e02d62d33561d, Author metadata empty; extracted text
  contains 0 occurrences of the author name, email, or employer strings, and its
  artifact section carries no URL. Installed in
  `files/paper-1-manuscript-anonymous-pdf/` and in the reviewer package
  (`02-paper-1-manuscript-anonymous.pdf`, byte-identical).
- Sweep: every replacement count-asserted ×1 in each of the 8 text copies at
  edit time; post-build grep sweep confirms old phrasings at 0 and new phrasings
  at their expected counts in all 8 sources and in the extracted text of all
  three PDFs ("Paper #1 pilot" = 0 everywhere, including inside Figure 2 as
  rendered on PVLDB p. 7 and arXiv p. 12).
- Packages refreshed: reviewer package re-zipped (36 entries, MD5
  ceb7aad72039db7cb174670224d05f73); Overleaf bundle regenerated (main.tex,
  refs.bib, pvldb.sty, both figures; MD5 a02d349dc9379eedba914598e755e632).
- CHANGELOG: dated entry appended to `paper-1-pvldb-submission/CHANGELOG.md`.

## Commits (local only; no push — no token available)

- Public repo (`paper1-public-release`, on top of baseline 0b9b0f4): manuscript
  tex + PDF + Figure 2.
- Project repo (goal workspace): the goal-file changes above.
