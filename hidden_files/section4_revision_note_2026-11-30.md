# §4 revision programme note — 2026-11-30

Package: three trims + simplification pass at specified sites only (S1–S7), applied to the
named MD, anonymous MD, and PVLDB main.tex. Mohan's direction: keep only what is necessary,
align the language with the paper's flow, simplify for understanding. No claim, scope,
technical term of art, or numeral changed (one explained exception below).

## Word counts (§4, whitespace split)

- Named MD: 789 → 758
- Anonymous MD: 789 → 758
- PVLDB tex (§4 section only): 698 → 691

## Trims

### TRIM 1 — opener cut (MDs only; absent in tex, skipped there)
- Before: "The setup is defined below: the frozen protocol and its power, the model and harness, and the analysis."
- After: §4 opens directly with the Protocol freeze and power block.

### TRIM 2 — estimand stated once (MDs)
- Kept: "The primary estimand is the paired difference in run-mean pass@1 against original BIRD golds, on the 97 primary tasks."
- Deleted: "Primary contrasts are paired per-task differences in run-mean pass@1."
- Connective repair (reported per brief): the following sentence's "Their intervals are
  task-level bootstrap 95% CIs (10,000 resamples, fixed seed)." became "The contrasts'
  intervals are task-level bootstrap 95% CIs (10,000 resamples, fixed seed)." — after the
  deletion, "Their" had no clean antecedent (nearest plurals were "Corrected labels" /
  "primary tasks").
- Tex: SKIPPED. The tex Analysis block already carries the merged form — "Contrasts are
  paired per-task differences with task-level bootstrap 95\% CIs (10,000 resamples, fixed
  seed)." — a single sentence combining the contrast definition with the bootstrap
  machinery, so the MD's redundancy does not exist there and deleting it would have
  removed the bootstrap statement.

### TRIM 3 — decoding sentence (all copies, identical wording)
- Before: "Decoding was fixed by the harness's request construction, which is released with the artifacts."
- After: "Decoding was fixed by the harness's request construction."

## Simplifications

### S1 (MDs)
- Before: "A simulation-based power analysis started from dry-run base rates: per-task latent success probabilities, 4 runs per task per arm, and a paired test on run-mean pass@1."
- After: "A simulation-based power analysis started from dry-run base rates. It modelled per-task latent success probabilities, with 4 runs per task per arm and a paired test on run-mean pass@1."
- Tex: SKIPPED — the colon-list sentence form is absent; the tex carries a compressed
  parenthetical ("A simulation-based power analysis (dry-run base rates, 4 runs per task
  per arm, paired test on run-mean pass@1) found …"), already simple.

### S2 (all copies)
- Before: "It found power nearly invariant to base rate in [0.30, 0.55]." (MDs)
- After: "Power barely changed across base rates in [0.30, 0.55]."
- Tex adaptation: the phrase sits inside the combined power sentence; replaced in place —
  "found power nearly invariant to base rate in [0.30, 0.55] and a minimum detectable
  effect" → "found power barely changed across base rates in [0.30, 0.55] and a minimum
  detectable effect". Sentence structure otherwise untouched.

### S3 (all copies)
- Before (MDs): "Two later additions are post-hoc, and they are labeled where they appear: the Amendment A14 control and ablation runs (the drift control and the verifier ablation), prompted by external critique of a draft, and the Amendment A15 store-transplant condition (§5.6), added in revision."
- After (MDs): "Two later additions are post-hoc, and they are labeled where they appear. The Amendment A14 control and ablation runs (the drift control and the verifier ablation) were prompted by external critique of a draft. The Amendment A15 store-transplant condition (§5.6) was added in revision."
- Tex adaptation: the tex joins this to the preceding sentence with a semicolon and a
  trailing clause; split as: "The primary analysis fixed by the frozen protocol is the
  repeated-split contrast set of \S5.1--\S5.3. Two later additions are post-hoc and labeled
  where they appear. The Amendment A14 control and ablation runs (the drift control and the
  verifier ablation) were prompted by external critique of a draft. The Amendment A15
  store-transplant condition (\S5.6) was added in revision. Neither addition changes the
  frozen primary contrasts."

### S4 (all copies, identical wording)
- Before: "The comparison first converts every cell value to its string representation."
- After: "Every cell value is first converted to its string representation."

### S5 (all copies)
- Before: "They are reported with the same paired machinery, so the reader can judge multiplicity directly."
- After: "They are reported with the same paired analysis, so the reader can judge multiplicity directly."
- Tex adaptation: tex has no comma before "so"; kept — "reported with the same paired
  analysis so the reader can judge multiplicity directly".

### S6 (all copies)
- Before: "Token fairness is reported dually: attempt-matched (same step limits) and token-measured (actual mean tokens per trajectory per arm)."
- After: "Token fairness is reported two ways: attempt-matched (same step limits) and token-measured (actual mean tokens per trajectory per arm)."
- Tex adaptation: tex comma structure kept — "Token fairness is reported two ways,
  attempt-matched (same step limits) and token-measured (actual mean tokens per trajectory
  per arm), with token-matching treated openly as an approximation."

### S7 (all copies)
- Before: "We did rescore the stored primary-split predictions under the official BIRD evaluator post hoc: set equality over raw result tuples, with duplicates collapsed."
- After: "Post hoc, we rescored the stored primary-split predictions under the official BIRD evaluator (set equality over raw result tuples, with duplicates collapsed)."
- Tex adaptation: the tex parenthetical is shorter ("(set equality, duplicates collapsed)")
  and the sentence continues with the flip clause; only the fronting was applied —
  "Post hoc, we rescored the stored primary-split predictions under the official BIRD
  evaluator (set equality, duplicates collapsed): 62 of 1,552 arm judgments flip, all in
  one direction."

## Verification (programmatic, per file)

- §4 numeral multiset: tex identical before/after. MDs identical except exactly one token:
  the "1" inside the deleted redundant sentence's "pass@1" (TRIM 2) — a direct, explained
  consequence of the specified deletion; the estimand's own "pass@1" and every other
  numeral survive. No numeral value was added, removed (other than that token), or altered.
- Sentence/line diff confined to TRIM 1–3 and S1–S7 sites (plus the reported TRIM 2
  connective repair).
- Text outside §4 byte-identical in all three files.
- Em dashes: 0 in every copy, before and after.
- Protected verbatim confirmed present after edits: compute-fair definition, GO margin
  sentence, no-sampling-parameter disclosure, all scorer mechanics, all cost lines.
