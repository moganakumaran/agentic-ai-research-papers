# Final-inspection fixes — programme note — 2026-11-30

Applies the full fix list from `files/Paper 1 Final End-to-End Inspection - 2026-11-30.md`
(S1a, S1b, S2, S3, C1, C2, and the six open J items), as approved by Mohan.
All source edits were applied by exact-match replacement with occurrence assertions
(18 edits per MD, 11 in the PVLDB tex); PDFs/Word/zip rebuilt afterwards.

## A. Spelling (S1a, S1b)
- "relabelling" → "relabeling" (§3.1; named MD, anonymous MD, PVLDB tex — 1× each).
- "modelled" → "modeled" (§4; both MDs — 1× each; the tex does not contain the word).
- UK-spelling sweep re-run over all three copies (-ise/-isation/double-l list):
  zero remain. The single "Towards" in the MDs is the cited MemGPT title and is
  intentionally unchanged.

## B. Token premium (S2) — verification-led
Record: per-trajectory traces in `hidden_files/traces_stage1_*.jsonl` (+ stage2 A2/A3
files), Session-2 phase, all 400 trajectories per arm (the population the printed
means use — the 97-task primary restriction gives different means, 3,509.09 / 2,852.71,
and does not reproduce the printed values).
- A1 unrounded mean = 3505.6825 tokens → printed 3,506 ✓ correctly rounded.
- A0 unrounded mean = 2862.34 tokens → printed 2,862 ✓ correctly rounded.
- True premium = (3505.6825 − 2862.34) / 2862.34 = 22.476%.
- From the printed means alone a reader computes (3506 − 2862)/2862 = 22.50%.
Decision: the printed means are correct; the percentage was the inconsistent element.
Printed now as **22.5%** — the correctly rounded value of the true premium at
one-decimal precision (22.476% → 22.5%), and the value consistent with the printed
means. Changed in all three locations, all copies:
- §5.1: "That is +22%" → "+22.5%" (tex: "$+22\%$" → "$+22.5\%$").
- §6: "(+22% tokens for no gain)" → "(+22.5% tokens for no gain)" (tex likewise).
- §7: "A1 used 22% more tokens than A0" → "22.5% more tokens" (tex likewise).
Cross-checks: A2's printed 3,463 (unrounded 3462.64) and A3's 4,102 (4102.40)
also reproduce from the same population.

## C. Table numbering (S3)
Five captions added to the arXiv `.src` MDs only (masters unchanged), as pandoc
table-caption lines (`: …`) after each table; the PVLDB captions were reused
verbatim for the three tables the PVLDB build carries (labels, drift, pass^k);
captions for the §5.1 and §5.2 tables (prose-only in the PVLDB build) were written
to describe those tables. Pandoc emits `\caption{…}` in the longtables; LaTeX
numbers them in float order. Verified in both rendered arXiv PDFs:
Table 1 = §3.1 labels · Table 2 = §5.1 primary · Table 3 = §5.2 A3 ·
Table 4 = §5.4 drift · Table 5 = §5.7 pass^k — matching every in-text citation.
Pagination effect: the five captions add one page — arXiv named and anonymous are
now **26 pp** (was 25). No layout parameters were changed.
Word docx: rebuilt from the captioned named source; pandoc emits each caption as a
`TableCaption` paragraph above its table, and a post-fix prepends "Table N: " to the
five caption paragraphs so they match the arXiv numbering. Existing post-fixes
re-applied and verified: byline `<w:br/>` (1), core.xml title + creator set,
5 tables. Superscript runs are 22 (the 21 body runs + 1 from the Table 5 caption's
pass^k^) — expected, not a regression.

## D. Cosmetics
- C1: §5.2 "Section 5.6 shows the verifier is a net harm" → "§5.6 shows …" (both MDs;
  the tex already used \S).
- C2: §5.1 table harmonised to the table's dominant style, **parentheses + ellipsis**
  (5 of 10 rows already used it): tertile rows [−9.1…+1.5] / [−7.0…+10.2] / [−9.4…+3.1]
  → parentheses; bootstrap rows [−5.1, +1.6] / [−6.7, +3.4] → (−5.1…+1.6) / (−6.7…+3.4).
  Prose bracket conventions (incl. the DiD's) untouched, per the inspection's scoping.
- J items (wording-only, exactly as specified in the §1–§4 consistency audit;
  before → after, applied to both MDs and, in the tex's own form, to the PVLDB tex):
  - J1 (§2): "…cover 498 BIRD Dev tasks, **the set** our corrected-label view uses (§3.1)"
    → "…**the release** our corrected-label view **draws on** (§3.1)".
  - J3 (§3.1): "15 of the 49 primary tasks have golds that differ" →
    "15 of the 49 primary tasks **(§3.2)** have golds that differ"; "21 of the 60 drift
    tasks have differing golds" → "21 of the 60 drift tasks **(§3.2)** have differing golds".
  - J6 (abstract): "…firing in only 9 of 400 Session-2 trajectories" →
    "…in only 9 of **the** 400 Session-2 trajectories **run**" (tex: "fired in only … run.").
  - J7 (§3.2, second instance): "For the **remaining** operators, the corrected query text
    is unchanged…" → "For the **other** operators, …" (tex: "and for the other operators
    the corrected query text is unchanged or …").
  - J9 (§3.3): "…grows during the phase (72 episodes acquired)" →
    "…(72 episodes acquired **in total**)".
  - J10 (§4): "The frozen protocol fixes the primary analysis: the repeated-split contrast
    set of §5.1–§5.3" → "…fixes the primary analysis **set**: the repeated-split
    **contrasts** of §5.1–§5.3" (tex: "The primary analysis set fixed by the frozen
    protocol is the repeated-split contrasts of \S5.1--\S5.3.").

## E. Rebuild + verification
- PVLDB: 12 pp, references begin p. 11, Figure 2 caption p. 7, 0 undefined references,
  0 em dashes. MD5 `55c32aa6…`.
- arXiv named: 26 pp, Author "Mogana Kumaran Sivaraman", Tables 1–5 printed as above,
  Figures 1–2 present, 0 em dashes. MD5 `0ec0f6ad…`.
- arXiv anonymous: 26 pp, Author metadata empty, identity strings 0×, Tables 1–5 as
  above, 0 em dashes. MD5 `900a6c06…`.
- Word docx: as in C above; 0 em dashes; "22.5" present 3×. MD5 `6271ede7…`.
- Reviewer zip: 36 entries; exactly the 3 expected entries refreshed (both anonymous
  MD copies — regenerated from the new master with package-local figure paths — and
  the anonymous PDF). MD5 `100ad4bb…`.
- Numeral multisets, before vs after, every copy: removed {22 ×3}, added {22.5 ×3,
  3.2 ×2 (the J3 pointers)} — no other numeric change anywhere.
- Text diffs confined to items A–D by construction (asserted exact-match edits).
- The stale `meta.json` page counts in the arXiv output dirs were left untouched,
  per established practice (they now lag by one page, as they already lagged before).

Committed locally; not pushed.
