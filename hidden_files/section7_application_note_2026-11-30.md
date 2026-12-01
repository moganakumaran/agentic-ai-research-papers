# Paper 1 — §7 Trim Package Application Note — 2026-11-30

Applied the approved §7 package (items P1–P7) from `files/Paper 1 Section 7 Audit and Trim Package - 2026-11-30.md` to all three copies. P8 excluded per Mohan's decision (it stays). PDFs not rebuilt (rebuild follows §8 and the page-recovery decision). Not pushed.

## Per-item status

| Item | Named MD | Anonymous MD | PVLDB tex |
|---|---|---|---|
| P1 — delete Coverage closing pointer sentence | Applied verbatim (−19 words) | Applied verbatim (−19 words) | Applied — tex compressed form ("The changed-gold composition and sensitivities are reported in \S3.1 and \S5.") deleted (−11 tex words) |
| P2 — merge rescoring-movement sentences | Applied verbatim (−2 words) | Applied verbatim (−2 words) | Already present — tex has only the first sentence ("…moved by at most 0.51 points under the fix."), no A3 sentence to merge; no change |
| P3 — merge fragility triple | Applied verbatim (0 words by token count) | Applied verbatim (0) | Already present — tex already carries the merged form verbatim; no change |
| P4 — merge unadjusted-view triple | Applied verbatim (0) | Applied verbatim (0) | Already present — tex already carries the compressed form; no change |
| P5 — merge operator-mix pair | Applied verbatim (−4 words) | Applied verbatim (−4 words) | Already present — tex already carries the compressed form; no change |
| P6 — merge identity pair | Applied verbatim (0) | Applied verbatim (0) | Already present — tex already carries the merged form; no change |
| P7 — merge adverse-selection triple | Applied verbatim (0) | Applied verbatim (0) | Already present — tex already carries a compressed form (middle sentence absent); no change |
| P8 — OPTIONAL bridge sentence ("The downstream split is consistent with §5.1.") | **Excluded — confirmed present and untouched** | **Excluded — confirmed present and untouched** | No tex counterpart exists; nothing touched |

Note on word counts: the audit's per-item savings estimates for the pure merges (P3, P4, P6, P7) assumed sentence-boundary words would drop; under whitespace-token counting those merges save 0 words (they remove sentence breaks, not tokens). P2 saves 2 (drops "as" + one "The"-class token rearrangement), P5 saves 4. All before/after strings were applied exactly as specified in the report regardless — the merges are wording changes, and the counts below are the measured ones.

## Word counts (§7, whitespace tokens)

| Copy | Before | After | Δ |
|---|---|---|---|
| Named MD | 1,361 | 1,336 | −25 |
| Anonymous MD | 1,361 | 1,336 | −25 |
| PVLDB tex | 1,085 | 1,074 | −11 |

## Page-recovery ledger (PVLDB target ~86 tex words)

§6 package: 9. §7 package: 11 (P1 only; P2–P7 were already absorbed in the tex). **Subtotal §6+§7: 20. Remaining: ~66** — to be decided after §8, per the audit's recommendation (do not force it out of §7's fences).

## Verification (programmatic, against pre-edit snapshots)

- **Diff confinement:** text before §7 and after §7 byte-identical in all three files; the named-MD diff touches only the Coverage, Provenance, Drift, Embedding, and Store item paragraphs.
- **Numerals:** §7 numeral multisets identical except exactly two removed tokens per file — "3.1" and "5" — both inside the P1 cut passage (§3.1 / §5 section references in the deleted pointer sentence). No numerals added; no value altered.
- **Fences re-read:** every merged passage retains all of its propositions — P2 keeps the A3-moved-more clause and its (§5.2) pointer; P3 keeps reproduction, zero-spanning interval, and fragility; P4 keeps not-a-fallback, execution failure, and the −15.4 artifact; P5 keeps stress-test and not-a-sample with 23 of 60; P6 keeps backend identity, the similarity-retrieval naming, and the disclosure sentence; P7 keeps adverse selection, the entry condition, and the non-causal conclusion. The Coverage item's "not robust / not proof spurious" pair immediately preceding the P1 deletion is intact.
- **P8:** "The downstream split is consistent with §5.1." confirmed present in both MDs after the edits.
- **Corrupted experience item:** byte-identical before/after in all three copies (checked over a 260-char window from the item head).
- **Em dashes (U+2014):** 0 in every full file, before and after.
