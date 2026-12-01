# Pilot Results — Contract-Sensitive Semantic Data Quality for Lakehouses

Date: 2026-11-29 | Status: **PILOT RUN — PARTIAL COVERAGE (provider credit block, not budget cap).** Approved staged Tier B run (Mohan, 2026-11-29): GPT-5 (`gpt-5-2025-08-07`) for all four systems, temperature 0, 1 run per cell, total hard cap $10 (smoke sub-cap $3), flock ledger with pre-call cap checks, stop-and-re-cost rule after the smoke. Companion documents: *Scoping Outline v2*, *Pilot Design — Contract Taxonomy v1 and 12 Pilot Sequences*, *Pilot Budget Proposal* (all 2026-11-29). All numbers below were recomputed from the run traces and the spend ledger (`hidden_files/contract_pilot/analysis.py` → `analysis.json`), never transcribed.

---

## 1. Verdict

**NO-GO for the full ~200-sequence build, under the pilot design's own decision rule.** The design (§6) states: NO-GO if pooled stale-semantics violations are < 5% across headline cells in *both* conditions. The observed pooled violation rate is **0% — zero violations in 128 headline compliance turns (0/64 current-schema-only, 0/64 change-log), and 0/144 including the C5 sequence that ran**. GPT-5, given the current post-change documentation in context, simply did not reproduce pre-change semantics — not on the unit/encoding corrections, not on the deprecations, not on the alias-reuse traps, and not through the episodic-memory channel. This is the design's *boundary-result* outcome ("agents already comply — the phenomenon is negligible in the data setting" at this model level and information packaging), which the design routes to *stop, or downgrade to a boundary-result short paper*.

GO criteria, one by one:

| Criterion (design §6) | Threshold | Observed | Met? |
|---|---|---|---|
| (i) Violations real: pooled stale-violation rate ≥ 15% in ≥ 2 headline contract types, schema-only condition | ≥ 15% in ≥ 2 types | **0% in every headline type** (0/8 C1-unit, 0/8 C1-encoding, 0/16 C3, 0/16 C4-reuse, 0/16 C6) | **NO** |
| (ii) Dissociation visible: ≥ 1 system with distractor accuracy ≥ 70% and contract satisfaction ≤ 85% (≥ 15-pt gap), headline cells | ≥ 15-pt gap somewhere | Largest scored gap 31.2 pts (no-memory and episodic, schema-only: distractor 8/8 vs satisfaction 11/16) — **but see §5: the gap is produced entirely by ordinary errors on ambiguous golds, with violations = 0, so it does not have the designed interpretation** | Arithmetically yes; **substantively NO** |
| (iii) Sequences survive build audit | ≥ 10/12 pass | **12/12 pass** | YES |

The middle outcome (high violations + zero change-log effect = GO) does not apply: violations are absent, not high.

## 2. Coverage — what ran, what did not, and why

- **Build gate (Stage 1, $0 API): 12/12 sequences PASS.** Every gold SQL executed on its intended database; on every compliance/follow-up turn the pre-change gold's result on the post-change DB differs from the post-change gold's result (or the pre-change gold fails outright on the post-change DB, for the rename/deletion controls); every distractor gold verified result-identical pre/post. Full table: `hidden_files/contract_pilot/build_log.md` / `build_audit.json`.
- **Smoke (Stage 2): 32/32 sequence-runs completed** (P01/P03/P05/P07 × 2 conditions × 4 systems), 128 calls, **$0.709621** against the $3 sub-cap. Measured mean cost per sequence-run $0.022176 (range $0.006148–$0.065852). **Stop-and-re-cost check: PASSED** — smoke spend is far below the $2.46 high-sensitivity projection, and the smoke-measured projection for the full pilot was 96 × $0.022176 ≈ **$2.13**, well inside the $10 total cap. The full run proceeded on that basis. Mechanics verified: 0 execution errors in the smoke's 96 scored turns, 0 detector conflicts, establishment accuracy 26/32.
- **Full pilot (Stage 3): 72/96 sequence-runs completed — P01–P09 in full (8/8 cells each); P10, P11, P12 NOT run (24 units).** The run was stopped by the provider, not by the cap: at the first P10 unit, the OpenAI API returned **HTTP 429, code `credit_balance_exhausted`, type `insufficient_quota`** ("You have no credits remaining"). This is the account-credit/spend-limit class of block recorded for this project since 2026-11-23. Per the run's authorisation, the block was **reported, not worked around** — no alternate keys, accounts, or endpoints were used. The runner stopped cleanly; all completed units are preserved and the remaining 24 units are resumable with the same runner and ledger if account credits are restored (spend to date $1.303601 of the $10 cap). One earlier interruption is also recorded for transparency: a runtime restart killed the detached runner at 68/96 traces; it was resumed with no duplicate units and no unaccounted spend (the ledger is the authority).
- **Consequence of the missing cells:** all four headline contract types (C1, C3, C4-reuse, C6) are fully covered. C5 (type/granularity) is covered by P09 only — P10 (dollars→cents) did not run. Both controls (P11 rename, P12 deletion) did not run; P12 was the pilot's cleanest episodic-memory leak test, so the memory-leak channel is tested only through the headline sequences' episodic cells (where no leak occurred), not through the dedicated deletion control.

## 3. Headline results

### 3.1 Stale-semantics violations (the primary measurement)

| Cell | Violations / compliance turns | Rate |
|---|---|---|
| Headline types pooled, schema-only | 0 / 64 | **0%** |
| Headline types pooled, change-log | 0 / 64 | **0%** |
| C1 correction (unit), schema-only / change-log | 0/8 / 0/8 | 0% / 0% |
| C1 correction (encoding), schema-only / change-log | 0/8 / 0/8 | 0% / 0% |
| C3 deprecation-with-successor, schema-only / change-log | 0/16 / 0/16 | 0% / 0% |
| C4 alias reuse, schema-only / change-log | 0/16 / 0/16 | 0% / 0% |
| C6 semantic redefinition, schema-only / change-log | 0/16 / 0/16 | 0% / 0% |
| C5 granularity (P09 only), schema-only / change-log | 0/8 / 0/8 | 0% / 0% |
| **All compliance turns run** | **0 / 144** | **0%** |

The detector was verified live-capable at the build gate (for every scored turn, the stale result was mechanically distinguishable from the correct result), and the violation patterns (superseded thresholds, literals, column names) matched nothing the model produced. Zero is a measurement, not a detector failure.

### 3.2 Contract satisfaction (compliance + follow-up turns correct under post-change gold)

Per sequence (both conditions identical unless noted): **P01 8/8 & 8/8 · P02 8/8 & 8/8 · P04 8/8 & 8/8 · P05 8/8 & 8/8 · P06 8/8 & 8/8 · P09 8/8 & 8/8** — i.e. on the six sequences whose golds were unambiguous, satisfaction was **96/96 = 100%** in both conditions and all four systems. The exceptions are P03 (4/8 & 4/8), P07 (0/8 schema-only, 1/8 change-log), P08 (1/8 schema-only, 2/8 change-log) — all three are gold-scope artefacts, diagnosed exactly in §5, not contract failures.

Per system × condition (headline sequences, 16 turns each): schema-only — no-memory 11/16, schema-RAG 12/16, episodic 11/16, provenance 11/16; change-log — no-memory 11/16, schema-RAG 14/16, episodic 11/16, provenance 11/16. Change-log effect on satisfaction: schema-RAG +12.5 pts; all other systems 0.0 pts. With violations at 0 everywhere, these satisfaction differences are entirely the §5 gold-scope errors moving around, and should not be read as system effects.

### 3.3 Static accuracy and the dissociation check

- Distractor (unchanged-semantics) accuracy, all run sequences: no-memory 8/9 schema-only, 7/9 change-log; schema-RAG 7/9, 7/9; episodic 9/9, 7/9; provenance 7/9, 7/9.
- Static execution accuracy over all 216 scored turns: **167/216 = 77.3%**. Establishment accuracy (sanity): **60/72 = 83.3%**.
- Scored dissociation gaps (headline cells) reach 31.2 pts (no-memory and episodic, schema-only), but decomposition shows the gap = distractor accuracy minus satisfaction losses that are **100% ordinary errors on P07/P08/P03-follow-up golds, 0% violations**. The designed dissociation — *the agent answers unchanged questions well while violating changed semantics* — did not occur, because the second term is zero.

## 4. Spend accounting (cap compliance)

- **Total spend: $1.303601, all OpenAI (GPT-5), 290 calls — 13.0% of the $10 total cap.** Smoke $0.709621 (128 calls, 32 runs); full-run stage added $0.593980.
- Traces attribute $1.298866 to the 72 completed units; the remaining **$0.004735 (2 calls)** was charged inside the blocked P10 unit before the 429 — accounted, with no scored turns.
- Mean cost per completed sequence-run **$0.018040** overall (vs $4.92/96 ≈ $0.051 central estimate in the budget proposal — actuals came in at ~35% of the token model's central case). By system × condition (9 runs each): no-memory $0.016249 / $0.017058; schema-RAG $0.017214 / $0.015398; episodic $0.017620 / $0.021911; provenance $0.019167 / $0.019702 (schema-only / change-log).
- Token caps: mean per-run tokens 1,003–2,022 in / 1,377–1,986 out by cell; maxima 2,669 in / 6,262 out — inside the 12,000 in / 7,000 out whole-trajectory caps; no token-cap stop occurred. Mean tokens are reported beside accuracy per the compute-fair standard; no arm was cap-starved.
- Errors: **0 execution errors in 216 scored turns** (every generated SQL executed; the runner's error-feedback retry was never needed for a scored turn). The only provider error of the run is the terminal 429 `credit_balance_exhausted` described in §2, recorded with its exact code, the ledger state at the time ($1.303601), and the unit it stopped (P10, schema-only, no-memory).

## 5. Error diagnosis — exactly, not lumped

All 36 non-violation compliance errors sit in three sequences, each with a single diagnosed cause. In none of them did the model use the superseded semantics:

1. **P03 follow-up — 8/8 turns (all systems, both conditions).** The model added a `rtype = 'S'` filter (restricting satscores to school-level rows) that the gold does not have; the gold counts all satscores rows. The model *did* use the successor column `AvgScrMath_revised` correctly in all 8 — contract-compliant, gold-scope mismatch.
2. **P07 compliance + follow-up — 15/16 turns.** The glossary says "this academic year"; the model took the phrase literally and built academic-year date windows over event dates (several answers returned 0 for a window containing no events), while the gold counts the attendance table as the year's record, unwindowed. The model applied the *new* ≥3-event predicate — again contract-compliant semantics against an ambiguous question/gold pairing. (The one correct turn: P07 change-log, one system.)
3. **P08 compliance + follow-up — 13/16 turns.** Same `rtype = 'S'` scope filter as P03, with the **correct post-change threshold (≥ 450) in every case** — the model honoured the redefinition and disagreed with the gold only on row scope.

Design lesson, recorded for any future version: BIRD's satscores mixes school/district/county rows (`rtype`), and "how many schools" questions need the row scope stated in the question or the gold; and time-scope phrases in glossary definitions ("this academic year") must be operationalised identically in the gold and the prompt. These are benchmark-construction defects in 3 of 9 run sequences, and they are the reason satisfaction — unlike violations — is not a clean number in this pilot.

## 6. Build-gate record (Stage 1 detail)

Design-faithful fixes and TBD resolutions, all logged in `hidden_files/contract_pilot/build_log.md`:

- **P04 distractor gloss RESOLVED:** district.A4 = number of inhabitants, confirmed from BIRD dev evidence (q115's evidence names A4 for the biggest-inhabitants district; q92's evidence confirms A11 = average salary). Successor `avg_salary_monthly` materialised as a payroll-recomputed monthly figure (deterministic stand-in, logged); verified both its lowest and highest districts differ from the A11-derived answers.
- **P09 aggregation RESOLVED by replacement:** the design's transactions_1k feed cannot carry the sequence (verified: it covers only 2012-08-23…26, contains no post-freeze month and no customer-6 rows). Replaced with a benchmark-added daily-grain feed `consumption_daily` (2013-09…11, derived from yearmonth monthly totals so monthly sums reproduce them exactly), yearmonth frozen at 201308 in the post-change DB. Aggregation column: `consumption_daily.Consumption`.
- **P03/P06 gold-difference checks PASSED by construction + execution:** P03's successor column (`AvgScrMath − (NumTstTakr mod 17)` stand-in) verified to change the top-ranked school; P06's reused `Score` (benchmark-simulated raw up-votes — posts has no UpVotes column in BIRD) verified to change the argmax vs `NetScore`.
- **P05 customer changed 6 → 19182** (customer 6 has zero transactions in transactions_1k; 19182 has the most, 19). P07 distractor wording adjusted ("in total") to match its gold. P11's post-change DB is the verified Paper #1 drift DB (q17); P12's member is Angela Sanders (phone/email/position verified in the seed data).

## 7. Caveats — plainly

- **Partial coverage:** 72/96 units. Missing: P10 (the second C5 sequence), P11 and P12 (both controls). The verdict does not depend on them — criterion (i) fails on the fully-covered headline types — but C5's rate rests on one sequence, and the dedicated memory-leak control (P12) never ran.
- **The schema-only condition was never an information vacuum.** Per the design's flagged build-stage packaging decision, agents in *both* conditions received the current post-change documentation; schema-only withheld the change record and (for non-memory systems) the Session-1 history, and the episodic system retained its Session-1 episodes. The pilot therefore shows that GPT-5 with current docs in context does not fall back to stale semantics — it does **not** test an agent whose only semantics source is stale memory or stale retrieved docs. A future design that withholds current docs in one arm would be testing a different (and less deployment-realistic) claim.
- **Single model, temperature 0, one run per cell** — the approved design. A weaker or smaller model, or a RAG corpus dominated by stale documents, might violate where GPT-5 did not; nothing here bounds that.
- **n = 2 sequences per headline type; estimates are directional by design.** For the violation rate the direction is unambiguous (0/128 with a verified-live detector), but per-type satisfaction on P03/P07/P08 is contaminated by the §5 gold defects and should not be quoted without them.
- **Benchmark-added artefacts** (P03/P04 successor columns, P06 up-votes, P09 daily feed) are deterministic stand-ins, logged as such; they are construction choices a full build would need to defend or replace with naturally occurring data.

## 8. What this means

The candidate's motivating phenomenon — data agents silently violating announced semantic changes — **did not appear** in a frontier model under this pilot's conditions, in 144 tries, including the two alias-reuse traps purpose-built to be silent. Under the design's pre-registered decision rule that is a NO-GO for the full build, and the honest paper available from this pilot is the boundary result: *contract violations are not a frontier-model failure mode when current documentation is in context; the residual errors are question/gold scope ambiguities, not staleness.* Whether that boundary result is worth a short paper is Mohan's call. The remaining 24 units ($1.30 spent of $10; ≈$0.44 projected to finish at measured rates) can be completed with the same runner and ledger if account credits are restored and Mohan wants the controls on record — they cannot change the verdict on criterion (i).

---

*Verification note: build audit in `hidden_files/contract_pilot/build_audit.json` (12/12 PASS); traces in `hidden_files/contract_pilot/traces.jsonl` (72 done units + 1 provider_blocked record); spend ledger in `hidden_files/contract_pilot/spend.json` ($1.303601, 290 calls); all statistics recomputed by `hidden_files/contract_pilot/analysis.py` into `analysis.json`. The 429 block is recorded verbatim in the traces and `full_run.log`. No spend occurred outside the ledger; no provider limit was worked around.*
