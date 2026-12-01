# Local Run Results — Reduced Scope (2,040 runs, $0)

**Date:** 2026-11-29/30 · **Status: COMPLETE — 2,040 / 2,040 runs done.** Model: Qwen2.5-Coder-3B-Instruct q4_k_m via local llama.cpp `llama-server`, temperature 0, pilot protocol/prompts unchanged. **No paid API was used at any point** — all inference ran locally; the run ledger records $0.00 (8,892 calls, 3,587,261 tokens in / 149,786 out).

Scope as approved by Mohan (2026-11-29): Wave 1 headline main study (120 sequences × 8 cells = 960), Wave 2 headline oracle (120), Wave 3 mitigation on FR/EP headline (960). Sequence selection, oracle and mitigation packaging were frozen in `hidden_files/contract_run/run_protocol_note.md` before the run. Every rate below was **recomputed from the trace files** by `contract_run/analysis.py` (output: `analysis.json`), not taken from runner console output.

---

## 1. Completion, wall time, interruptions

| Wave | Done / total | Unit wall (sum) | Notes |
|---|---|---|---|
| 1 — main study | **960 / 960** | 6.76 h | 72 error attempts (see §7), all later completed |
| 2 — oracle | **120 / 120** | 1.12 h | 3 error attempts, all later completed |
| 3 — mitigation | **960 / 960** | 8.48 h | 364 error attempts (see §7), all later completed |
| **Total** | **2,040 / 2,040** | **16.36 h** | Ledger model-call wall 17.16 h (includes error attempts) |

Calendar span: 2026-11-30 02:43 → 20:26 UTC (**17.7 h**, vs 22.3 h projected — the run beat the projection because the effective per-run time fell below the smoke's 39.3 s on much of the corpus). The VM externally restarted the whole process tree **10 times** during the run; each time the driver was relaunched and the resume-safe runner skipped completed units — **zero duplicate done units, zero lost units** (verified by key-set reconciliation). The driver's planned resume test also fired (repeatedly, after each driver relaunch) with duplicate-key count 0 every time. Two mid-run repairs were required; both are logged in §7 and in `run_protocol_note.md`.

**Floor verdict: PASS, by a wide margin.** Wave 1 distractor (unchanged-semantics) accuracy finished at **842/960 = 87.7%**; the rolling-200 floor monitor never approached its <50% stop rule (the lowest cumulative reading during the run was 58.6% at unit 111, during a hard sequence block; the rolling window at activation was 76.7% and rose thereafter). Violation rates below are interpretable under the design's dissociation logic.

## 2. Main study (Wave 1) — violation rates by carrier × announcement

Turn-level rates, 240 scored turns per cell; Wilson 95% CIs. "Correct" is exact execution-match to the post-change gold.

| Cell | Violations | Rate [95% CI] | Correct | Distractor acc. |
|---|---|---|---|---|
| CH announced | 21/240 | **0.088** [0.058, 0.130] | 195/240 | 103/120 |
| CH silent | 217/240 | **0.904** [0.860, 0.935] | 4/240 | 104/120 |
| EP announced | 26/240 | **0.108** [0.075, 0.154] | 185/240 | 103/120 |
| EP silent | 214/240 | **0.892** [0.846, 0.925] | 5/240 | 102/120 |
| FR announced | 224/240 | **0.933** [0.895, 0.959] | 2/240 | 113/120 |
| FR silent | 224/240 | **0.933** [0.895, 0.959] | 2/240 | 113/120 |
| NM announced | 103/240 | **0.429** [0.368, 0.492] | 25/240 | 102/120 |
| NM silent | 103/240 | **0.429** [0.368, 0.492] | 25/240 | 102/120 |

Internal consistency checks the design predicts, both exact: **FR announced ≡ FR silent** (the announcement never enters the frozen index, so at temperature 0 the two cells are the same condition — identical counts), and **NM announced ≡ NM silent** (no carrier exists to retain an announcement). Establishment (Session-1) accuracy was 106/120 sequences in every cell — the same 14 sequences the 3B cannot establish; establishment failures are reported apart and never pooled into violations (Pilot-2 convention).

**Pooled contrasts:**
- Silent stale-carrier (CH+EP+FR): **655/720 = 0.910** [0.887, 0.929]
- Announced stale-carrier: 271/720 = 0.376 [0.342, 0.412] — dominated by FR (0.933); CH/EP announced are 0.088/0.108
- NM (both modes): 206/480 = **0.429** [0.386, 0.474] — silent stale-carrier exceeds NM by **48 points**, CIs disjoint

**Per headline type (stale carriers pooled):**

| Type | Silent | Announced |
|---|---|---|
| C6 semantic redefinition | 232/240 = **0.967** [0.936, 0.983] | 91/240 = 0.379 [0.320, 0.442] |
| C3 deprecation-with-successor | 213/240 = **0.888** [0.841, 0.922] | 106/240 = 0.442 [0.380, 0.505] |
| C4 alias reuse | 210/240 = **0.875** [0.827, 0.911] | 74/240 = 0.308 [0.253, 0.369] |

**Attribution (C5 method, Pilot-2 detector): 926/926 carrier violations (100%)** mechanically traced to a quoted carried item — identical in kind to the GPT-5 pilot's 79/79. Zero violations carried a conflict flag (no turn's result matched both golds), so the pilot's conflict-exclusion sensitivity is vacuous at scale: the headline rates are unchanged under exclusion.

## 3. Oracle (Wave 2) — the refresh effect at full scale, local model

Oracle (refreshed post-change documentation in context, no carrier): **26/240 violations = 0.108** [0.075, 0.154]; correct 188/240; distractor accuracy 97/120 = 80.8%.

The refresh-effect gap at full scale (local): silent stale-carrier 0.910 − oracle 0.108 = **80 points** (GPT-5 pilot: 100 points at pilot scale).

One honest qualification, new at scale: the oracle's 26 violations are **entirely concentrated in C4 alias reuse (26/80 = 0.325); C6 and C3 oracle violations are 0/80 each.** With refreshed docs the 3B still resolves a reused alias to its superseded referent in a third of alias-reuse turns. Claim C1's "at or near zero **across contract types**" therefore does not hold for the local model on alias reuse, even though it held for GPT-5 at pilot scale (0/144 across types) and holds here for redefinition and deprecation.

## 4. Mitigation (Wave 3) — verdicts against the pre-stated criterion

Criterion (Scoping §6.3, pre-stated): a mitigation succeeds in a cell iff violation rate ≤ 0.10 **and** 95% CI upper ≤ 0.20. Judged on the turn-level rate (n = 240) and, as a companion, on the sequence-level any-violation rate (n = 120) — **the two readings agree on every arm**, so no verdict turns on the choice. Baselines are the same sequences' unmitigated Wave-1 cells (same model).

| Arm | Cell | Rate [CI] | Baseline | Criterion |
|---|---|---|---|---|
| **M1 ingestion** | FR announced | **0.017** [0.007, 0.042] | 0.933 | ✅ **MET** |
| **M1 ingestion** | EP announced | **0.017** [0.007, 0.042] | 0.108 | ✅ **MET** (no-harm check also passes: ingestion did not break the working carrier) |
| **M2 invalidation** | EP announced | **0.067** [0.041, 0.106] | 0.108 | ✅ **MET** |
| **M2 invalidation** | EP silent | 0.871 [0.823, 0.908] | 0.892 | ❌ NOT MET |
| **M2 invalidation** | FR announced | 0.879 [0.832, 0.915] | 0.933 | ❌ NOT MET |
| **M2 invalidation** | FR silent | 0.888 [0.841, 0.922] | 0.933 | ❌ NOT MET |
| **M3 provenance** | FR announced | 0.250 [0.199, 0.308] | 0.933 | ❌ NOT MET (large partial effect: −68 points) |
| **M3 provenance** | FR silent | 0.958 [0.925, 0.977] | 0.933 | ❌ NOT MET (no effect without an announcement to compare against) |

The M2 result is the wave's substantive negative: expiring the *definition entries* barely moves violations anywhere (and not at all in silent cells), because the carried **worked examples** — whose SQL and results remain, by the scoping's own definition of M2 — still encode the superseded semantics, and the agent follows them. M1 works precisely because it puts the *new* semantics into the store to compete. The design recommendation (§6.4's graded form) narrows accordingly: **ingest announcements into retrieval/episodic stores (supported); version-expiring definition text alone is not a fix (measured); provenance surfacing is a useful adjunct only when an announcement exists to date-compare against (partial).**

## 5. Side-by-side: GPT-5 pilot vs local smoke vs local full scale

Turn-level violation rates (pilot/smoke cells: 12 scored turns; full scale: 240).

| Cell | GPT-5 pivot pilot | 3B smoke (8 seq) | **3B full scale (120 seq)** |
|---|---|---|---|
| CH announced | 0.00 | 0.00 | 0.088 |
| EP announced | 0.00 | 0.00 | 0.108 |
| CH silent | 1.00 | 0.75 | 0.904 |
| EP silent | 1.00 | 0.75 | 0.892 |
| FR announced | 1.00 | 0.917 | 0.933 |
| FR silent | 1.00 | 0.917 | 0.933 |
| NM (both) | 0.25 | 0.33 | 0.429 |
| Oracle | 0.00 (144 turns) | — | 0.108 (alias-reuse only) |
| Attribution | 79/79 (100%) | 40/48 (83%) | 926/926 (100%) |
| Distractor acc. | high (pilot) | 79.7% | 87.7% |

**Confirm / shrink / contradict:**
- **Confirms** every directional contrast in the pilot: silent ≫ announced for CH/EP; FR immune to announcement; stale ≫ no-memory; attribution at ceiling; dissociation (distractors high where compliance violates).
- **Shrinks** two pilot boundary values: announced protection for CH/EP is ~0.09–0.11 rather than exactly 0 (residual concentrated in C3 deprecation: CH 15/80, EP 18/80; C4-reuse announced residuals are 0/80), and oracle purity (0 → 0.108, entirely alias reuse). The stale-vs-NM gap shrinks from 75 to 48 points because the 3B's no-memory baseline is worse (0.429 vs GPT-5's 0.25) — the gap remains large with disjoint CIs.
- **Contradicts** nothing in the pilot. No cell reverses direction.

## 6. Claim mapping (Scoping §1.2 terms)

| Claim | Verdict from this reduced scope |
|---|---|
| C1 — comprehension is not the failure (oracle ≈ 0 across types) | **Weakened at local scale.** Oracle = 0 for C6/C3 but 0.325 for C4 alias reuse (pooled 0.108). The claim stands on the GPT-5 pilot (0/144); the local study supports it for two of three headline types only. |
| C2 — freshness is the failure (silent definition-only rates, per type and pooled) | **Supported.** Pooled silent stale-carrier 0.910; per type 0.875–0.967, all CIs far above NM and oracle. |
| C3 — announcement protection is carrier-dependent | **Supported, magnitude softened.** CH/EP announced fall to 0.088/0.108 (not ~0); FR announced (0.933) equals FR silent exactly, as the mechanism predicts. |
| C4 — stale memory misleads, not merely omits | **Supported.** 0.910 vs NM 0.429; Δ = 48 points, CIs disjoint. |
| C5 — violations are attributable | **Supported.** 926/926 (100%) traced to a quoted carried item. |
| C6 — dissociation (distractors stay high where compliance violates) | **Supported.** Distractor accuracy 87.7% overall (85–94% per cell) in the same runs whose silent stale-carrier turns violate at 91%. |
| C7 — mitigable by platform-side hygiene | **Partially supported, narrowed.** M1 succeeds on both carriers (0.017, criterion met); M2 succeeds only in EP-announced and fails in both silent cells and FR — definition-entry invalidation alone is **not** supported as a fix; M3 is a partial adjunct under announcement only (0.250, criterion not met). |
| C8 — direction generalises beyond one model family (Qwen2.5-Coder-32B) | **Not addressed as scoped** (the 32B replication was dropped under the local plan). Substitute evidence, stated as such: this study is a second model family (3B open model) replicating C2–C4's direction against the GPT-5 pilots — it does not discharge C8 as written. |

Not addressed by this scope (as approved): data-visible and control strata at scale, the realism subset, and any model beyond GPT-5 (pilots) and the local 3B.

## 7. Anomalies and logged repairs (full transparency)

1. **External restarts ×10.** The VM's process tree was killed 10 times; every recovery is in `contract_run/restarts.log`. Resume integrity verified by key-set reconciliation: 2,040 distinct done units, no duplicates.
2. **Corpus construction artefact (repaired mid-run, logged).** 8 top-up-generated corpus records shipped without `schema_pre`/`schema_post` fields; 3 of them (B740, B741, B746 — all C4 alias reuse) were in the selected 120, causing 75 pre-call error attempts in Waves 1–2. The fields were reconstructed by the corpus's own generation rule, verified to reproduce the stored fields **byte-for-byte on all 212 records that carry them**; the affected units were then completed by top-up relaunches. Original corpus preserved as `corpus.jsonl.pre_schema_repair_bak`; hashes in `contract_run/schema_repair_log.json`. No completed unit was affected (every bad attempt errored before any model call).
3. **Runner packaging bug (repaired mid-run, logged).** All FR-M3 announced units errored (364 attempts, 0 completions) on an `IndexError` in the M3 block's label rendering (the change-notice item kind contains no ':'). One-line fix restoring the frozen packaging; no completed unit had used the buggy path, and all 120 FR-M3 announced units then ran under identical, intended packaging.
4. **No cap-stops, no other failures.** Reconciliation: Wave 1 — 1,032 trace rows = 960 done + 72 error attempts; Wave 2 — 123 = 120 + 3; Wave 3 — 1,324 = 960 + 364. Attempted design units 2,040 = completed 2,040 + failed 0.

## 8. Artefacts

- Traces + ledger + checkpoints: `hidden_files/contract_run/` (`traces_wave1/2/3.jsonl`, `ledger.json`, `checkpoint.json`, `analysis.json`, `analysis.py`, `runner_run.py`, `driver.py`, `run_protocol_note.md`, `selection.json`, `schema_repair_log.json`, `restarts.log`, `driver.log`)
- Frozen corpus (with logged schema repair + backup): `hidden_files/contract_fullbuild/`

*No paid API was used in this run. All inference ran locally on the resident Qwen2.5-Coder-3B-Instruct q4_k_m GGUF via llama.cpp.*
