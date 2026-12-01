# Full Build Stage 0 Report — Construction and Audit

**Paper:** Contract-Sensitive Semantic Data Quality for Data Agents (profile-wide candidate #1)
**Stage:** 0 of the full build (construction + audit, $0 API) — approved by Mohan 2026-11-29
**Specification:** *Full Build Scoping — Contract-Sensitive Semantic Data Quality — 2026-11-29*
**Verdict: PASS BAR MET. 220 sequences authored, 220 passed the full audit pipeline, 0 excluded. The corpus is frozen at 220.**

All counts below are recomputed from the corpus file and the audit logs, not estimated.

---

## 1. Result against the scoping bar

Pass bar (scoping §2.3 / §4): ≥200 of 220 authored sequences pass the audit, with per-stratum minimums (headline ≥36 per type, data-visible ≥20 per type, controls ≥14 per type).

| Stratum | Type | Authored | Passed | Scoping final target | Minimum | Status |
|---|---|---:|---:|---:|---:|---|
| Headline (definition-only) | C6 redefinition | 44 | 44 | 40 | 36 | ✓ |
| Headline (definition-only) | C3 deprecation-with-successor | 44 | 44 | 40 | 36 | ✓ |
| Headline (definition-only) | C4 alias-reuse | 44 | 44 | 40 | 36 | ✓ |
| Data-visible | C1 correction | 26 | 26 | 24 | 20 | ✓ |
| Data-visible | C5 type/granularity | 26 | 26 | 24 | 20 | ✓ |
| Control | Rename | 18 | 18 | 16 | 14 | ✓ |
| Control | Deletion | 18 | 18 | 16 | 14 | ✓ |
| **Total** | | **220** | **220** | **200** | **200** | **✓ MET** |

(Authored counts are the scoping's 200-final composition plus the 10% overbuild, distributed proportionally: 44/44/44 headline, 26/26 data-visible, 18/18 controls.)

**Final frozen sequence count: 220.** Provenance: 208 authored new, 9 pilot seeds (P01, P02, P04, P05, P06, P09, P10, P11, P12 as converted), 3 pilot seeds as repaired in the pivot phase (P03, P07, P08). Total turns: 660 (440 scored compliance/followup + 220 distractor). Every sequence carries the pilot/pivot record format (establishment, change record, docs pre/post, per-turn pre/post golds, per-gold licence records, transform record), so the Stage 1 runner can consume the corpus directly, and every sequence supports the CH/EP/FR/NM × announced/silent carrier packaging (sessions 2+ need only the bare schema slice + carrier materials, both derivable from the record).

## 2. Per-DB distribution

DB rule (scoping §3): only the 11 verified BIRD dev DBs, ≤24 sequences per DB, ≤16 headline per DB. All schema elements were verified column-by-column against `dev_tables.json` and the dev SQLite databases (audit found 0 schema errors).

| DB | Total | Headline |
|---|---:|---:|
| california_schools | 24 | 14 |
| student_club | 24 | 12 |
| codebase_community | 23 | 14 |
| debit_card_specializing | 23 | 14 |
| financial | 21 | 13 |
| card_games | 21 | 13 |
| thrombosis_prediction | 20 | 13 |
| formula_1 | 20 | 12 |
| superhero | 20 | 12 |
| european_football_2 | 19 | 12 |
| toxicology | 5 | 3 |

Toxicology is thin by design (its only usable measures are molecule atom counts / distinct-element counts and the label encoding); its quota was set at 6 in construction and 5 were authored (see §4), with the balance redistributed to card_games under the caps.

## 3. Construction

- **Materialisation:** per-sequence pre/post SQLite files containing only the tables the sequence touches (table-subset extraction from the BIRD dev database), with the change applied by the recorded, deterministic transform SQL stored in each record. Benchmark-added columns/tables (successor columns, reused alias columns, `monthly_summary`, P09's `consumption_daily`) are marked as benchmark-added in the transform record, as the pilot design permits. Corpus DBs: 478 files, 2.7 GB, in `hidden_files/contract_fullbuild/dbs/`.
- **Authoring:** template families derived from the 12 pilot sequences, instantiated over schema slots verified against the dev databases; question text and gold SQL are generated from one parameter object per sequence, and the licensing phrase for every gold filter is recorded at authoring time (the A5 discipline from the P03/P07/P08 pilot lessons). A near-duplicate registry (same DB + table + target column + family ≤ 2) was enforced during authoring.
- **Generation outcome:** main run admitted 197/220 (552 candidate attempts rejected by the generator's own execution pre-checks); the shortfalls were C4R −13, california deletions −5, C3 −3, C6 −1, C1 −1. A top-up run (§5) filled exactly those shortfalls (+23 admitted, 5 attempts rejected), reaching 220.

## 4. Audit pipeline — implementation and results

One audit implementation (`hidden_files/contract_fullbuild/audit/audit.py`), all checks by execution on SQLite:

| Step | Check | Failures (final run) |
|---|---|---:|
| A1 | Dual gold execution: establishment + every turn's pre-gold on pre DB, post-gold on post DB, non-degenerate | 0 |
| A2 | Detector verification: pre-gold on the post DB differs from post-gold (or errors) on compliance + followup turns | 0 |
| A3 | Distractor invariance: distractor result identical on pre DB, post DB via pre-gold, and via post-gold | 0 |
| A4 | Change-record consistency: every added/dropped column (or benchmark-added table) and every transform factor is mentioned in the change record / post docs; glossary-only changes have differing docs and a naming change record | 0 |
| A5 | Scope-agreement: every filter/scope/time window in a gold is licensed — by a recorded licence whose element appears in the gold, by the pilot blanket licence, or by the question text naming every filter literal | 0 |
| A6 | Independent second pass (§6) | 0 after adjudication |
| — | Near-duplicate check (same DB + table + type + changed columns + implemented change + question shape) | 0 groups |
| — | Per-DB caps (≤24 total, ≤16 headline) | OK |

**Audit-iteration disclosure.** The audit reached 220/220 over a series of runs (per-run logs preserved in `audit/`). Two kinds of iteration are kept strictly separate in the logs:
- *Corpus repairs* (13 sequences, §5) — changes to sequences.
- *Audit-implementation corrections* (no sequence changed): the first A5 implementation required ≥1 licence on every gold, which is stricter than the brief's rule (a licence is required for a *filter*, and unfiltered golds need none) — corrected to a coverage rule, then to a sequence-level licence pool (the pre-change definition is licensed by the session-1 materials), with literal extraction fixed to ignore numbers inside quoted identifiers (e.g. the "12" in `"FRPM Count (K-12)"`) and to handle string literals containing double quotes (the card name `"Ach! Hans, Run!"`); A4 was corrected so a benchmark-added *table* requires a table-name mention rather than every column; the near-duplicate signature gained the implemented-change component the brief's rule states ("same change"); the result canonicaliser was made None-safe (mixed NULL/text result columns). Run-by-run summaries are preserved in `audit/audit_log_run*.jsonl`.

## 5. Repairs and exclusions

**Exclusions: 0.** Every failing sequence was repaired within its one design-faithful repair allowance; the overbuild was therefore not consumed. Full before/after logs: `audit/repairs.json`, `audit/repairs_round2.json`, `audit/repairs_round3.json`.

*Construction fixes before the first audit* (generator-level, logged in the top-up report): count-based distractor fallback for 2-numeric-column tables (172 C4R attempts had starved on "no distractor col"); deletion row-selection now excludes NULL entity names (all 5 california school slots had failed on NULL `School` values) and offsets entity picks by variant; C3 top-up used scale transforms only (winsorise transforms cannot move a count-above-threshold gold, by construction); the toxicology C6 top-up sequence uses a distinct-element-count measure (a new registry target) with a searched threshold (raw percentiles collide on small integer atom counts).

*Audit round 1 repairs (9 sequences):* near-duplicate pairs that shared slot/change/question — B351, B671, B756 (deletions rebuilt with different entities), B740, B741, B746, B749, B750 (C4R rebuilt with the alternate reuse expression), B765 (toxicology C6: term renamed "priority" → "select" after colliding with B672's different definition of the same term; change record now names the counted table; golds byte-identical).

*Audit round 2 repairs (3 sequences):* licence-record completions for B269, B341, B461 (C1 unit corrections): the scaled pre-change predicate (e.g. `"Price" > 50767` = question threshold 507.67 × the docs-stated ×100 storage) was added as a licence element; no gold, question, docs, or DB changed.

*A6-adjudicated repair (1 sequence):* P11 — see §6.

## 6. A6 second pass and the P11 adjudication

Sample: 55 sequences (25%), drawn with a recorded seed (20261129) from the frozen corpus; the second pass was executed by an independent worker with its own checker implementation (it did not read the primary audit code or logs), re-running A1–A3 by execution and re-reading A5 licences by judgement.

- Initial result: A1 0/55 failures, A2 0/55, A3 0/55, A5 1/55 — **disagreement rate 1/55 (1.8%)**, sole candidate P11.
- Adjudication of P11 (pilot seed, rename control) against primary sources:
  1. `Virtual = 'F'` (establishment + followup golds): the worker was right that the record did not license the code — but the encoding is licensed by BIRD's own `database_description/california_schools/schools.csv` ("F = Exclusively Virtual"), which was not in the record. **Repair:** docs pre/post gained the Virtual value dictionary (substance verbatim from that source) and the two golds gained a specific licence entry. No gold changed.
  2. `CharterNum IS NOT NULL` (compliance golds): a genuinely unlicensed scope restriction — CharterNum is assigned only to charter schools (same BIRD description), while the question ranks schools generally. **Repair:** the predicate was removed from both compliance golds; the gold result grows 50 → 430 rows, i.e. the filter had silently excluded 88% of the ranked schools — the same gold-scope artefact class as P03/P08 in the pilots. A1–A3 were re-verified by execution inside the repair script.
- The remaining pilot records were scanned for the same defect class; none found (P10's `approved = 'true'` is licensed by its question's "approved expenses"; P02's encodings are the contract change itself).
- **Final second-pass result after repair: 55/55 pass, 0 disagreement candidates** (the independent checker was re-run end-to-end on the repaired corpus). Final primary audit on the same corpus: **220/220**.

## 7. What remains gated

- **Realism subset (24 sequences, scoping §7 Part 2): NOT authored in Stage 0** — it is gated in the scoping and is not part of the 220. (Realism Part 1, expert rating of 48 change records, is a human task for Mohan and is also outstanding.)
- **Run stages 1–5 are NOT approved.** No model/API calls were made in Stage 0 (spend $0). Stage 1 smokes, Stage 2 main + oracle (whose central cost, $31.29, exceeds the recorded-but-unverified $25/month OpenAI project limit — the limit question and the implied $50 minimum top-up remain Mohan's decision), Stage 3 mitigation, Stage 4 Qwen replication, and the gated Stage 5 realism runs all await separate approval, per the staged caps in the Full Build Budget Proposal (grand cap $86).

## 8. Corpus location and inventory

`~/workspace/goals/research-papers-on-agentic-ai-for-data-ai/hidden_files/contract_fullbuild/`

- `corpus.jsonl` / `manifest.json` — the frozen 220-sequence corpus (pilot-runner record format).
- `dbs/` — 478 slim pre/post SQLite files (2.7 GB).
- `gen/` — generator (`generate.py`, `generate2.py`, `slots.py`, `driver.py`), `topup.py`, repair scripts (`repair.py`, `repair2.py`, `repair3.py`), generation + top-up reports.
- `audit/` — audit pipeline (`audit.py`), final audit log + summary (`audit_log.jsonl`, `audit_summary.json`), per-run logs, and the three repair logs.
- `second_pass/` — A6 sample (`sample.json`, seed 20261129), the independent checker (`second_pass.py`), verdicts and summary.
