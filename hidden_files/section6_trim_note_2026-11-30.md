# §6 (Discussion) trim programme — 2026-11-30

Approved package (3 items) applied to all copies: named MD, anonymous MD, PVLDB main.tex. PDFs NOT rebuilt (page recovery is handled across §6–§8; rebuild comes after §7/§8).

## Item 1 — Zhao passage: cut the restating colon tail

Both MDs (identical):
- Before: "By analogy, that is the premise our four-runs-per-task design and pass^k^ reporting rest on: repeated runs carry information that single runs do not."
- After: "By analogy, that is the premise our four-runs-per-task design and pass^k^ reporting rest on."

PVLDB tex: NO CHANGE. The tex's compressed sentence ("Zhao~\cite{zhao2026hazards} shows single-run time-horizon curves cannot identify within-task hazard while repeated runs restore identification under conditional independence, by analogy, the premise our four-runs-per-task design and pass$^k$ reporting rest on.") contains no restating tail — the identification claim is stated once, as part of Zhao's finding, and the sentence already ends at "rest on." There was nothing redundant to cut without removing substance. The "by analogy" hedge is intact.

## Item 2 — Drift conclusion: cut the restating sentence

Both MDs (identical):
- Before: "What it measures is narrower. Drift itself costs about 11 points on original labels. And the pre-drift memory expected to poison post-drift behavior did not detectably do so."
- After: "What it measures is narrower. The pre-drift memory expected to poison post-drift behavior did not detectably do so."

PVLDB tex (its form is a colon clause, not a standalone sentence):
- Before: "so it supports no ordering among remedies: drift itself costs about 11 points on original labels, and the pre-drift memory expected to poison post-drift behavior did not detectably do so, though the intervals leave a small stale-memory harm possible."
- After: "so it supports no ordering among remedies: the pre-drift memory expected to poison post-drift behavior did not detectably do so, though the intervals leave a small stale-memory harm possible."

Flow check: "What it measures is narrower." does NOT dangle. The preceding sentence sets up the contrast (no drift-detection/re-exploration arm → no ordering among remedies); "narrower" is then cashed out by the stale-memory non-effect that follows, which is exactly the narrower measurement. The tex colon clause likewise now states the narrower finding directly. Paragraph reads cleanly in both forms.

## Item 3 — Precision polish

Both MDs: "was worth −9 points until someone ablated it." → "was worth about −9 points until someone ablated it."
Tex: "was worth $-9$ points until someone ablated it." → "was worth about $-9$ points until someone ablated it."
(The measured values are −8.5 for A0 and −9.8 for A1; "about" makes the rounding explicit.)

## Verification (programmatic, per file, vs pre-edit snapshots)

- Diffs confined to §6: named MD lines 249/251/253 only; anonymous MD lines 247/249/251 only; tex lines 250/252 only (the §6 First/Second/Third paragraphs).
- Text outside §6 byte-identical in all three files (verified by masking §6 and comparing full files).
- Numeral multisets (§6): the ONLY change in each file is removal of one "11" token — the specified cut of the restated "about 11 points" in item 2. No other numeral added, removed, or altered. (The −11.3 headline figure remains, stated once per copy in the paragraph's opening.)
- Em dashes: 0 in §6 and 0 in each full file, before and after.
- §6 word counts: named MD 530 → 512; anonymous MD 530 → 512; tex 484 → 475 (whitespace tokens).
  - MD delta −18 = item 1 (−9) + item 2 (−9 sentence, −1 "And the"→"The") + item 3 (+1 "about").
  - Tex delta −9 = item 2 (−10 clause incl. "and") + item 3 (+1); item 1 no change (see above).
- Contribution to PVLDB page recovery: tex §6 sheds 9 words toward the ~86 needed; the rest must come from §7/§8.
