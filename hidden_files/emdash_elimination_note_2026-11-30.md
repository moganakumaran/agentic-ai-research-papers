# Em-dash elimination programme — 2026-11-30

Mohan's rule (approved 2026-11-30, extending the abstract rule paper-wide): no em
dashes anywhere in Paper #1. Applied to the three source files only; PDFs not
rebuilt (final rebuild follows separately).

## Counts (before -> after)

| File | Em dashes | Words |
|---|---|---|
| Paper 1 Manuscript Draft - Named (arXiv).md | 22 -> 0 | 12,406 -> 12,384 |
| Paper 1 Manuscript Draft - Anonymous.md | 23 -> 0 | 12,393 -> 12,370 |
| paper-1-pvldb-submission/main.tex ("---") | 46 -> 0 | 10,584 -> 10,538 |

Word deltas equal the dash counts exactly: each spaced dash was one token, and
replacements added no words (one capitalisation after a sentence split).

## Replacement tally

MDs (per file): definition-list label colons 18 (L1-L4, A0-A4 inside bold;
F1-F9 after bold), 1 paired parenthetical -> parentheses (§2 Zhao passage,
insertion contains commas), 1 trailing specification -> comma ("audited-unchanged,
34 of them"), 1 heading dash -> comma (§5.3 title). Anonymous only: byline dash ->
colon ("Manuscript draft: submitted for double-blind review.").

Tex (46): paired parentheses 3 pairs (6 dashes: no-oracle/gold/human conjunction;
Amendment A14/A15 additions, nested parens retained; drift-cost parenthesis),
paired commas 5 pairs (10), colon singles 10, comma singles 14, sentence split 1
(DIN-SQL decomposition sentence), item-label colons 5 (A0-A4).

## Verification

- Em-dash count 0 in all three files ("—" and tex "---"); MD "---" occurrences
  are table separator rows (|---|---|), not dashes, untouched.
- Whole-document numeral-token multiset identical before/after in all three files.
- En-dash ranges untouched (tex 65--68, \S5.1--\S5.3, 16--22, 2--3; MD 16-22 with
  en dash). Hyphens untouched. Tex brace balance 0. No " ," or "( " artifacts.

## Exceptions

None. Every instance converted without rewording beyond punctuation-forced
changes (colon/comma/parenthesis choice, one capital after a split).
