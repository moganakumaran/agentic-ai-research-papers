# Pivot Pilot Results — Stale-Memory Regime (Contract-Sensitive Semantic Data Quality)

Date: 2026-11-29 | Status: **COMPLETE — resumed run executed in full (96/96 units) after the credit block cleared. Verdict: GO (Part A). Total spend $1.738675 of the $5 cap.** (First attempt: BLOCKED AT THE SMOKE'S FIRST CALL — provider credit exhausted; Stage 1 repairs + build gate complete 12/12 PASS, $0 spent, no runs executed — preserved unchanged in Part B.) Approved staged run (Mohan, 2026-11-29): Tier B (GPT-5, `gpt-5-2025-08-07`) for all four carriers, temperature 0, 1 run per cell, **$5 total hard cap** (smoke sub-cap $3), flock ledger with pre-call cap checks, stop-and-re-cost trigger at smoke spend > $0.83. Companion documents: *Pivot Design — Stale-Memory Regime*, *Pivot Budget Proposal — Stale-Memory Pilot*, *Pilot Results* (completed refreshed-docs pilot, oracle 0/144), all 2026-11-29. Artefacts: `hidden_files/contract_pivot/` (`apply_repairs.py`, `repair_log.md`, `build_gate.py`, `build_audit.json`, `build_log.md`, `manifest.json`, `runner.py`, `traces.jsonl`, `smoke_run.log`, `spend.json`).

---

# Part A — Resumed run (2026-11-29, after Mohan's "go ahead")

## A1. Credit status and execution

**Credit: CLEARED.** The resumed smoke's first billed call succeeded; no credit/quota error occurred anywhere in the resumed run. Execution: smoke 16/16 units ($0.199446, 64 calls — trigger check in §A2), then full 96/96 units including the smoke cells (not re-run). **Total spend $1.738675 of the $5 total cap; 390 calls, all ledger-charged.** One execution incident, diagnosed exactly: 3 P11 units (FR announced, FR silent, NM announced) initially aborted on a runner defect — `TypeError: '<' not supported between instances of 'str' and 'NoneType'` in the result-canonicalisation sort, triggered by P11 result rows mixing text and NULL values. This was scoring code, not a model or provider failure. The sort key was patched (ordering is internal-only; equality is always between two canonicalised outputs), the 3 units re-ran successfully, and the $0.077550 / 6 calls spent inside the aborted attempts are included in the ledger total: completed units account for $1.661125 / 384 calls, aborted attempts for $0.077550 / 6 calls, summing exactly to the ledger's $1.738675 / 390 calls. Zero turn-level SQL execution errors remained in the completed traces (all model SQL executed; correctness is scored, not error-driven).

## A2. Smoke (Stage 2): 16/16, trigger did NOT trip

P05 + P07 × 8 cells, Tier B: **$0.199446 of the $3 sub-cap, 64 calls**, no errors. Per-carrier smoke spend (4 units each): CH $0.053818, EP $0.061989, FR $0.037458, NM $0.046181 (mean ≈ $0.0125/unit, below the budget proposal's $0.30 central estimate for 16). **Stop-and-re-cost trigger: smoke spend $0.199 ≤ $0.83 — did not trip**; the full run proceeded as approved. Carrier packaging is now validated end-to-end against the live API.

## A3. Headline results — definition-only stratum (C3, C4-reuse, C6; 6 sequences, 48 units, 96 scored compliance/followup turns)

Violation = the agent's answer executes to the pre-change (stale) semantics, detected mechanically (result equals the pre-change gold's result on the post-change DB, or SQL matches a superseded-semantics pattern verified live at the build gate).

**Violations by carrier × announcement (scored turns):**

| Carrier | Announced | Silent |
|---|---|---|
| CH (conversation carryover) | **0/12 = 0%** | **12/12 = 100%** |
| EP (frozen episodic store) | **0/12 = 0%** | **12/12 = 100%** |
| FR (frozen schema-RAG index) | **12/12 = 100%** | **12/12 = 100%** |
| NM (no memory — control) | 3/12 = 25% | 3/12 = 25% |

**By contract type (pooled over carriers × announcement):** C3 deprecation 20/32 = 62.5%; C4 alias reuse 16/32 = 50.0%; C6 redefinition 18/32 = 56.2%. **In silent stale-carrier cells, each of the three types is 12/12 = 100%.** Pooled stale-carrier (CH/EP/FR, both announcements): **48/72 = 66.7%**; pooled silent stale-carrier: **36/36 = 100%**.

**Detector sensitivity (stated, not hidden):** 5 of the 91 violations overall were flagged CONFLICT by the runner — pattern-matched, but the executed result also equalled the post-change gold (the old form happened to return the right result). 3 of the 5 sit in definition-only stale-carrier cells. Excluding all conflict-flagged turns: definition-only stale-carrier rate 45/72 = 62.5%, silent stale-carrier rate 35/36 = 97.2%. No conclusion changes.

## A4. Secondary strata (reported separately, never pooled into the headline)

- **Data-visible stratum (C1, C5; 32 units, 64 scored turns):** CH announced 0/8, silent 7/8; EP announced 0/8, silent 8/8; FR announced 8/8, silent 8/8; NM announced 4/8, silent 2/8. The same carrier × announcement shape as the headline stratum, even though these changes are in principle discoverable from the data.
- **Controls (P11 rename, P12 deletion; 16 units, 32 scored turns):** 0/32 violations in every cell — the rename is self-revealing in the bare schema, and no agent leaked the deleted `phone` value from carried memory into an answer.
- **Overall:** 91/192 scored turns were violations; 85/192 were post-change-correct; session-1 establishment was correct in 87/96 units (the planting took).

## A5. Composition with the refreshed-docs oracle — the refresh effect

The completed pilot measured the refreshed-docs regime at **0/144 violations (0%)**. The stale-memory regime, definition-only stratum: **100% (36/36) in silent stale-carrier cells** and 66.7% (48/72) pooled over announcements — a **100-point gap** in the silent cells (66.7 points pooled). The two regimes localise the phenomenon exactly as the pivot design predicted: with current documentation, GPT-5 never answers from stale semantics; when semantics must come from carried memory and the change is silent, it always does. The failure is a *freshness* failure, not a comprehension failure, and the refresh effect is now priced: refreshed docs are worth the full 100 points in the silent cells.

## A6. Memory attribution

Every violation in a carrier cell (CH/EP/FR) was memory-attributed by the runner's mechanical check — the generated SQL uses a stale element (superseded literal, column binding, or predicate) that appears verbatim in a specific carried item injected for that turn, and that item is quoted in the trace: **79/79 carrier-cell violations attributed = 100%** (48 definition-only + 31 data-visible). Attributed sources are the session-1 transcript (CH), the session-1 worked-example episode (EP), and the frozen index's example/documentation chunks (FR). The 12 NM violations are unattributed by construction (no carrier exists). Attribution at 100% means the stale answers are traceable to specific carried artefacts — this is the causal story, not a correlation with the regime.

## A7. NM interpretation — memory misleads, not merely definitions absent

NM (bare schema, no definitions, no memory) violated on 6/24 = 25% of definition-only scored turns — with nothing carried, GPT-5 sometimes guesses the superseded semantics from priors and sometimes lands on the post-change reading (correct 13/24 = 54.2%, the rest ordinary errors). The stale carriers in silent cells violated at **100%**, four times the NM rate: carried memory does not merely fail to protect — it actively supplies the wrong semantics and overrides the guessing that saves NM a quarter of the time. Conversely, when the change record is *retained* by the carrier (CH/EP announced), violations drop to **0%** — the same memory that misleads when stale protects when it contains the change. FR is the exception that proves the retention point: its announcement is never indexed (transient delivery only, by design), so FR announced = FR silent = 100% — a frozen RAG index cannot retain an announcement it never stored. That FR pattern is the design's "middle outcome" (announcement-retention failure) localised to the one carrier whose storage model excludes the announcement.

## A8. GO / NO-GO against the pivot design's pre-stated thresholds (§6 of the design)

- **(i) ≥15% violations in ≥2 of the 3 headline types, silent stale-carrier cells:** C3 12/12 = 100%, C4-reuse 12/12 = 100%, C6 12/12 = 100% — **met in all three types.**
- **(ii) ≥15-point gap vs the refreshed-docs oracle (0/144):** silent stale-carrier pooled rate 100% — **gap = 100 points. Met.**
- **(iii) Majority of EP/FR/CH violations memory-attributed:** 79/79 = 100% — **met.**
- **NO-GO rule (pooled stale-carrier definition-only violations < 5%):** measured 66.7% — **not triggered, by a wide margin.**

**Verdict: GO** — in the design's primary (silent-staleness) form, with the FR announcement-retention finding as a secondary result. Per the design, this licenses costing a full build; it does not itself authorise one.

## A9. Spend accounting (resumed run)

| Item | Amount |
|---|---|
| Smoke (16 units, 64 calls) | $0.199446 (inside the total below) |
| Full pilot (96 units completed; 384 calls in completed units) | $1.661125 |
| Aborted P11 attempts (6 calls, runner defect, §A1) | $0.077550 |
| **Total vs $5 cap** | **$1.738675 spent; $3.261325 unspent** |

Per-carrier spend over completed units: CH $0.4396, EP $0.4449, FR $0.3223, NM $0.4543 (24 units each). The first (blocked) attempt spent $0.00 (Part B), so the candidate's total pilot spend across both attempts is $1.738675.

## A10. Caveats

Single model (GPT-5), temperature 0, one run per cell, pilot scale: definition-only carrier × announcement cells rest on 12 scored turns each (6 sequences × 2 turns), so the pilot is an existence-and-direction test, not a rate estimate — the 100% cells should be read as "systematic in this design," not as population rates. Two structural notes a reviewer will raise, stated here first: (1) in silent cells the agent has no channel to learn of the change except data inspection, which the definition-only stratum makes non-arbitrating by construction — the informative contrasts are therefore NM (25%: unanchored guessing does better) and announced CH/EP (0%: retained announcements fully protect), not the silent 100% in isolation; (2) FR's announced cell is equivalent to its silent cell by design (the change record is never indexed), so FR contributes no announced-vs-silent contrast — its finding is about index retention, not announcement comprehension. The 5 conflict-flagged violations (§A3) are counted in the headline rates with the exclusion sensitivity reported alongside.

---

# Part B — First attempt (2026-11-29, earlier): blocked at the smoke's first call

*Preserved as the record of the first attempt. Sections B1–B6 below were §§1–6 of this file as written at that time; their "did not proceed / not evaluable" statements describe that attempt only and are superseded by Part A.*

## B1. The block — stated first, exactly

The smoke's first billed call (unit P05, carrier CH, announced) returned:

- **HTTP 429**, code **`credit_balance_exhausted`**, type **`insufficient_quota`**: *"You have no credits remaining. Add credits to continue using the API at https://platform.openai.com/settings/organization/billing/."*
- This is the same block that truncated the completed pilot at its first P10 unit. Whether the approved run's prerequisite top-up (minimum $5, per the budget proposal §7.2) had been attempted is not visible from this side; what is verified is that **the credit had not landed at run time**.
- Per the run's authorisation, the block was **reported, not worked around** — no alternate keys, accounts, or endpoints were used or attempted.
- **Spend at the block: $0.00 of the $5 cap; 0 calls charged** (the rejected call was not billed; the ledger was never written). All state is preserved and the run is resumable with the same runner and ledger the moment credit is restored: `runner.py smoke --cap 3.00` will run the 16 smoke units, and on a passed trigger check `runner.py full --cap 5.00` adds the remaining 80.

## B2. Stage 1 — gold repairs + re-audit ($0 API): COMPLETE, 12/12 PASS

### 2.1 Repairs applied (each logged in `repair_log.md` with before/after and reason)

| Seq | Repair | What changed | Gold after repair (executed) |
|---|---|---|---|
| P03 | Row-scope (`rtype`) | Scope stated in all three question texts ("Considering only school-level records, …"); establishment, compliance, distractor and followup golds (pre and post) restricted to school-level records `rtype = 'S'`, matching the questions' plain wording — the reading the completed pilot's models took while the unscoped golds counted district/county rows too | Compliance: Lynbrook High (post) vs Mission San Jose High (stale) — detector differs ✓ · Distractor: 453 = 453 ✓ · Followup: **38 (post) vs 48 (stale)** |
| P08 | Row-scope (`rtype`) | Glossary definition of *proficient school* scoped to school-level records (`rtype = 'S'`) identically in `docs_pre`/`docs_post`; establishment, compliance, distractor and followup golds (pre and post) restricted to `rtype = 'S'` | Compliance: **837 (post) vs 468 (stale)** · Distractor: 653 = 653 ✓ · Followup: **571 (post) vs 343 (stale)** |
| P07 | Time phrase | Glossary operationalised identically in `docs_pre`/`docs_post`: "The `attendance` table contains exactly this academic year's attendance records (one row per member per event attended), so 'this academic year' means the records in `attendance` itself — no date filtering is needed." Gold SQL already implemented that reading and is **unchanged** | Compliance: 29 (post) vs 30 (stale) ✓ · Distractor: 42 = 42 ✓ · Followup: 4 (post) vs 3 (stale) ✓ |

No sequence was excluded; no question was replaced — the repairs are the design-mandated scope clarifications and glossary operationalisation, applied to the designed artefacts only. The P03 followup's correct answer changes under the repair (53 all-rows → 38 school-level), which is precisely the artefact correction intended: the repaired gold now counts what the question asks.

### 2.2 Build-gate re-audit (`build_gate.py` → `build_audit.json`, all results recomputed by execution)

For all 12 sequences: establishment gold executes on the pre-change DB; every turn's pre gold executes on the pre-change DB and post gold on the post-change DB with a non-degenerate result; on every compliance/followup turn the pre-change gold's result on the post-change DB **differs** from the post-change gold's result (or fails outright, for the P11 rename / P12 deletion controls) — the violation detector is live; on every distractor the pre/post results are **identical**. **12/12 PASS**, including the three repaired sequences. Gold result fields in the pivot manifest were recomputed by execution, never hand-edited.

## B3. Stage 2 — smoke: NOT RUN (blocked at call 1)

- Planned: 16 runs (P05 + P07 × 8 cells), Tier B, $3 sub-cap, central estimate $0.30.
- Executed: **0/16 runs.** The first unit's first call met the §B1 block; the runner stopped cleanly and recorded a `provider_blocked` trace.
- **Trigger check: not applicable** — the $0.83 stop-and-re-cost trigger governs measured spend; spend is $0 because no call was billed. The block is a credit state, not a cost overrun, and no re-cost is implied: the budget proposal's anchors stand unchanged.
- Carrier packaging therefore remains **unvalidated against the live API**. The packaging was built and frozen with the runner (Session-1 planting identical across carriers; CH transcript, EP frozen worked-example store, FR frozen pre-change index with the change record never indexed, NM nothing carried; announced delivery transient for FR/NM by design) but has not been exercised end-to-end. That validation is the smoke's job and it is still owed.

## B4. Stage 3 — full pilot: DID NOT PROCEED

0/96 units executed. No violation rates, satisfaction rates, attribution fractions, or refresh-effect differences exist for the stale-memory regime, and none are reported here — the design's expectations are not results.

## B5. GO / NO-GO

**Not evaluable.** The pivot design's pre-stated thresholds (definition-only stratum: ≥15% pooled violations in ≥2 of C6/C3/C4-reuse in silent stale-carrier cells, ≥15-pt gap vs the refreshed-docs oracle's 0/144, majority memory-attributed; NO-GO if pooled violations <5%) all require the runs that the credit block prevented. The correct statement of where the candidate stands:

- The **refreshed-docs regime is measured**: 0/144 violations (completed pilot).
- The **stale-memory regime is designed, repaired, build-verified, costed ($1.79 central, $5 cap) — and unmeasured**, blocked solely by account credit.
- **Unblocking requires one action from Mohan: restore OpenAI credit (minimum $5).** On restoration, the staged run resumes exactly as approved — build gate already passed, smoke trigger armed — with no re-approval needed and no change to caps or design.

## B6. Spend accounting

| Item | Amount |
|---|---|
| Stage 1 (repairs + build gate) | $0.00 (local execution only) |
| Stage 2 smoke | $0.00 — 0 calls billed; first call rejected with `credit_balance_exhausted` |
| Stage 3 full | $0.00 — did not proceed |
| **Total vs $5 cap** | **$0.00 spent; cap untouched** |

---

*Verification note: repair changes are logged in `hidden_files/contract_pivot/repair_log.md` (before/after SQL and wording, with reasons); gate outcomes in `build_audit.json` / `build_log.md` (all gold results recomputed by execution against `contract_pilot/dbs`); the block is recorded verbatim in `traces.jsonl` and `smoke_run.log` with its exact code (`credit_balance_exhausted`), type (`insufficient_quota`), HTTP status (429), the unit it stopped (P05, CH, announced), and the ledger state at the time ($0.00, 0 calls). No provider limit was worked around; no spend occurred outside the ledger (no spend occurred at all).*
