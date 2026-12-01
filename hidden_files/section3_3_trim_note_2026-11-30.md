# Paper 1 — §3.3 Trim Programme Note (2026-11-30)

Mohan's rule for this pass: keep only what is necessary; trim what does not make sense. Four approved edits were applied to §3.3 (Arms) in all three source copies: the named MD, the anonymous MD, and the PVLDB `main.tex`. No other text was changed; PDFs were not rebuilt.

## Edits applied

**Edit 1 — meta-opener cut (MDs only).** "The arms are defined below." removed; §3.3 now opens with the base-agent paragraph. The tex never carried this opener (it opens directly with the base-agent sentence), so it was skipped there.

**Edit 2 — A3 de-duplication (all copies).** A3's call pattern was defined twice: in full in the first paragraph and again in the A3 bullet. The first-paragraph passage is now a pointer — "A3 does not share this agent; it is a generate-and-select design, defined with the arms below." — and the fairness sentence was adjusted to match ("…and, for A3, in the call pattern."). The A3 bullet remains the single full definition: mechanism sentences, CHASE-SQL attribution, the two-factor confession (selection mechanism *and* absence of the verifier, §5.2), the three fallback paths, the mercy call (Amendment A13), and the 3,506 cap are all untouched. The tex carried the same double definition in its own compressed syntax and received the analogous fix.

**Edit 3 — A1 embedding compression (MDs only).** The four-sentence embedding passage became two sentences: "The stored embedding is computed over the question plus schema-element names; the query-side embedding over the question alone. Neither side embeds the raw trace text, which enters only through the injected prompt block." All four facts preserved (stored = question + schema-element names; query = question alone; neither side embeds the raw trace text; the trace enters only through the injected prompt block). The tex already carried this passage in exactly this compressed single-clause form inside its A1 item, so no tex change was made for this edit.

**Edit 4 — subject clarity (all copies).** "Its token budget is capped at A1's measured average tokens per task (3,506)." → "A3's token budget is capped at A1's measured average tokens per task (3,506)."

## Verification

- Word counts (§3.3 body, heading excluded, whitespace split): named MD 608 → 565; anonymous MD 608 → 565; tex 561 → 537.
- Sentence-level diff is confined exactly to Edits 1–4 in every copy; text outside §3.3 is byte-identical in all three files.
- Data numerals are unchanged. The numeral-token diff has exactly two explained entries, both consequences of the specified edits, not data changes: one "(§5.2)" cross-reference token removed from the first paragraph by Edit 2 (the §5.2 pointer survives in the A3 bullet's confession sentence), and one "3" token added by Edit 4, which is the arm label in "A3's". Every quantity — 10-second limit, maximum 3 attempts, k ≤ 3, up to three appended episodes, 3,506, 16–22, 72 — is identical before and after.
- Hard-limit content spot-checked present after the edit: base-agent specification; A1 fingerprint fields, two-path retrieval, same-database restriction, never-compared hash, schema version as staleness flag, no LLM consolidation; backend disclosure (Qwen2.5-Coder-3B via Ollama, hashed term-frequency fallback) and the §7 logging-gap sentence; A2's definition and §5.3 pointer; A4's frozen store (16–22 episodes) vs A1's grown store (72 episodes).
- Em dashes: zero in §3.3 and zero in each full file after the edit.
