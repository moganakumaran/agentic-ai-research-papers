# Full Build Budget Proposal — Contract-Sensitive Semantic Data Quality ("After the Correction")

Date: 2026-11-29 | Status: **PROPOSAL — costing only. No runs, no spend.** Mohan approved the full-build *scoping* and then approved *costing* it on 2026-11-29 (Morning Brief chat). Construction, the smoke, and every run stage require his separate approval of this document (§9 states the exact decision). Companion documents (all 2026-11-29, same folder): *Full Build Scoping* (run counts in its §9 are the basis here), *Pivot Pilot Results — Stale-Memory Regime*, *Pilot Results — Contract-Sensitive Semantic Data Quality* (Pilot 1), *Pivot Budget Proposal — Stale-Memory Pilot*. Costing method follows the custom skill `compute_fair_agent_evaluation`: price from measured anchors, cap every call, whole-trajectory token caps, ledger cap from the projection, checkpoint at 50%.

**Headline: grand-total central $51.75; grand-total hard cap $86, structured as per-stage caps (§5). One stage (Stage 2, GPT-5 main + oracle, central $31.29) exceeds the recorded $25/month OpenAI project limit even at its central estimate — see §6 before approving anything.**

---

## 1. Basis — run counts, verified against the scoping

Every count below was recomputed from the scoping's stated multiplications (§9 of *Full Build Scoping*). **All recompute exactly; no discrepancy was found, so nothing was silently fixed.**

| Line | Scoping computation | Runs | Recomputed |
|---|---|---|---|
| Main study — GPT-5 | 200 sequences × 8 cells | 1,600 | ✓ |
| Oracle (refreshed-docs) — GPT-5 | 200 × 1 condition | 200 | ✓ |
| Mitigation M1 — GPT-5 | 120 × 2 carriers (FR, EP) × 1 cell | 240 | ✓ |
| Mitigation M2 — GPT-5 | 120 × 2 carriers × 2 cells | 480 | ✓ |
| Mitigation M3 — GPT-5 | 120 × 1 carrier (FR) × 2 cells | 240 | ✓ |
| Realism subset — GPT-5 (gated, scoping §7) | 24 × 8 cells | 192 | ✓ |
| Smoke — GPT-5 | 64 (matrix) + 8 (mitigation packaging) | 72 | ✓ |
| **GPT-5 total** | 1,600 + 200 + 240 + 480 + 240 + 192 + 72 | **3,024** | ✓ |
| Replication — Qwen2.5-Coder-32B | 120 headline × 8 cells | 960 | ✓ |
| Smoke — Qwen | 2 × 8 cells | 16 | ✓ |
| **Qwen total** | 960 + 16 | **976** | ✓ |
| **Grand total** | 3,024 + 976 | **4,000** | ✓ |

A "run" = one sequence in one cell/condition for one model (Session-1 establishment + 2 scored turns + 1 distractor turn = 4 model calls), consistent with both pilots' accounting. Retrieval, SQL execution, and scoring are local — $0 API. Temperature 0, 1 run per cell, no repeats (Paper #1's pass^k lesson: temp-0 reruns are byte-identical; the scoping §5.4 freezes this).

## 2. Measured anchors — every rate traced

### 2.1 GPT-5 per-carrier rates (ledger-derived from Pilot 2, the stale-memory pilot)

Pilot 2 ran the *same* 8-cell carrier matrix, the same 4-call run structure, and the same runner family the full build reuses. Its results file (§A9) reports per-carrier spend over 24 completed units each; the rates below are those totals divided by 24. (The per-carrier totals in the results file are rounded to the cent, so rates carry ~±0.1% rounding; their sum, $1.6611, matches the file's completed-units total of $1.661125.)

| Carrier | Pilot-2 spend / units (§A9) | Per-run rate |
|---|---|---|
| CH — conversation carryover | $0.4396 / 24 | **$0.018317** |
| EP — frozen episodic store | $0.4449 / 24 | **$0.018538** |
| FR — frozen schema-RAG index | $0.3223 / 24 | **$0.013429** |
| NM — no-memory control | $0.4543 / 24 | **$0.018929** |
| **All carriers (completed units)** | $1.661125 / 96 | **$0.017303** |

Notes: (i) Pilot 2's ledger total was $1.738675 / 390 calls including $0.077550 for 6 calls inside 3 aborted P11 attempts (a runner defect, patched) — an incident overhead of ~4.7% on that pilot. It is **not** built into the rates above; it sits inside the §4 sensitivity band. (ii) These measured rates supersede the pivot budget proposal's earlier per-24 estimates (EP $0.474, FR $0.391, NM $0.380, CH $0.544), which were themselves derived from Pilot 1 — actuals came in close (EP $0.445, FR $0.322, NM $0.454, CH $0.440 per 24), and this proposal uses the actuals.

### 2.2 GPT-5 oracle-condition rate (from Pilot 1)

The oracle re-run uses Pilot 1's packaging (refreshed post-change documentation in context, no carrier). Pilot 1's completed units cost $1.298866 / 72 units = **$0.018040/run** (Pilot 1 results §4) — used as the oracle central rate. Pilot 1's *smoke* mean, **$0.022176/run**, is the highest measured GPT-5 per-run mean in the programme and is used in §4 as the worst-case cross-check rate for all GPT-5 runs.

### 2.3 Qwen2.5-Coder-32B rate (measured, two project sources)

| Source | Figure | Per-trajectory |
|---|---|---|
| Paper #1 replication (2,000 trajectories, $2.37 total) | project record | **$0.001185** |
| Paper #2 smoke (Qwen, verifier-on) | $0.001165/trajectory | $0.001165 |

Central rate used: **$0.001185/run** (the Paper #1 replication figure — the larger sample, n = 2,000). **Stated assumption:** those projects' trajectories are multi-call agent runs of comparable structure to this build's 4-call runs, so the per-trajectory rate is applied per run. This is the one anchor whose unit match is approximate rather than exact; the Qwen smoke (16 runs, Stage 1) exists precisely to replace it with a measured per-run rate for this runner before the 960-run replication is committed, and the between-stage re-cost rule (§5) applies to it. Qwen list price for reference: $0.66/M in, $1.00/M out (OpenRouter official API, verified 2026-11-29 in the pivot budget proposal). GPT-5 list price: $1.25/M in, $10.00/M out (same verification); the GPT-5 rates above are ledger-measured and already embed the real price, so list prices are not re-applied to them.

### 2.4 Mitigation rate adjustments — none, stated

M1 (announcement entries added to the FR index / EP store), M2 (version/expiry metadata on entries), and M3 (provenance fields surfaced with retrieved definitions) each change context structure only marginally: an announcement record or a date/version string is tens of tokens against per-run inputs of ~1,000–2,700 tokens measured in the pilots — a delta of at most a few percent of the input side, and input is the cheap side ($1.25/M vs $10.00/M out). No defensible token delta can be computed from the pilot traces for these not-yet-built packagings, so **M1/M2/M3 runs are priced at the unadjusted FR/EP anchors** and the residual uncertainty is carried by the §4 sensitivity band and re-measured at the smoke (the GPT-5 smoke includes 8 mitigation-packaging runs for exactly this purpose).

## 3. Component-by-component costing (central)

Mapping stated per component: component → anchor → rate. Arithmetic shown; subtotals recomputed.

### 3.1 GPT-5 components

| Component | Anchor → rate | Computation | Subtotal |
|---|---|---|---|
| Main study — CH | Pilot-2 CH, $0.018317 | 400 runs (200 seq × 2 ann.) × $0.018317 | $7.33 |
| Main study — EP | Pilot-2 EP, $0.018538 | 400 × $0.018538 | $7.42 |
| Main study — FR | Pilot-2 FR, $0.013429 | 400 × $0.013429 | $5.37 |
| Main study — NM | Pilot-2 NM, $0.018929 | 400 × $0.018929 | $7.57 |
| **Main study subtotal** | | 1,600 runs | **$27.69** |
| Oracle re-run | Pilot-1 completed mean, $0.018040 | 200 × $0.018040 | **$3.61** |
| Mitigation M1 (FR+EP, announced) | FR/EP anchors, unadjusted (§2.4) | 120 × $0.013429 + 120 × $0.018538 = $1.61 + $2.22 | **$3.84** |
| Mitigation M2 (FR+EP, both cells) | FR/EP anchors, unadjusted | 240 × $0.013429 + 240 × $0.018538 = $3.22 + $4.45 | **$7.67** |
| Mitigation M3 (FR, both cells) | FR anchor, unadjusted | 240 × $0.013429 | **$3.22** |
| **Mitigation subtotal** | | 960 runs | **$14.73** |
| Realism subset (gated) | Pilot-2 overall mean, $0.017303 (24 seq × 8 cells = 48 runs/carrier) | 192 × $0.017303 | **$3.32** |
| Smoke — GPT-5 | Pilot-2 overall mean, $0.017303 (mitigation-packaging runs priced at the overall mean, above their FR/EP anchors — conservative) | 72 × $0.017303 | **$1.25** |
| **GPT-5 total** | | **3,024 runs** | **$50.59** |

Cross-check: 27.69 + 3.61 + 14.73 + 3.32 + 1.25 = $50.60 ≈ $50.59 (cent rounding in displayed subtotals; the unrounded sum is $50.592).

### 3.2 Qwen components

| Component | Anchor → rate | Computation | Subtotal |
|---|---|---|---|
| Replication (headline, 8 cells) | Paper #1 replication, $0.001185 | 960 × $0.001185 | **$1.14** |
| Smoke — Qwen | Same | 16 × $0.001185 | **$0.02** |
| **Qwen total** | | **976 runs** | **$1.16** |

### 3.3 Grand total (central)

**$50.59 (GPT-5) + $1.16 (Qwen) = $51.75 for 4,000 runs.**

## 4. Sensitivity and worst case

Method: per-run rates varied ±50% per component (the band used in both pilot proposals; it covers execution-error retries, reasoning-token variance, the §2.1 incident overhead, and the §2.4 unadjusted mitigation packagings).

| Component | Low (×0.5) | Central | High (×1.5) |
|---|---|---|---|
| Main study (GPT-5) | $13.84 | $27.69 | $41.53 |
| Oracle re-run | $1.80 | $3.61 | $5.41 |
| Mitigation (M1+M2+M3) | $7.37 | $14.73 | $22.10 |
| Realism (gated) | $1.66 | $3.32 | $4.98 |
| Smoke — GPT-5 | $0.62 | $1.25 | $1.87 |
| Replication + smoke — Qwen | $0.58 | $1.16 | $1.73 |
| **Grand total** | **$25.87** | **$51.75** | **$77.62** |

**Worst-case cross-check (Pilot-1 rate):** pricing *all* 3,024 GPT-5 runs at Pilot 1's smoke mean of $0.022176/run — the highest measured GPT-5 per-run mean in the programme, and the right upper anchor for oracle-style packaging — gives 3,024 × $0.022176 = **$67.06**, plus Qwen at its high ($1.73) = **$68.79**. This scenario sits *below* the +50% high sensitivity ($77.62), because +50% on the Pilot-2 mean ($0.017303 × 1.5 = $0.025955) already exceeds the Pilot-1 rate. The staged caps in §5 are set from the high sensitivity, so they cover the Pilot-1-rate scenario with room to spare; the cross-check exists to show the caps are not hostage to one pilot's rates.

## 5. Staged caps — the structural recommendation

The build executes in gated stages (scoping §8.2). Caps are therefore proposed **per stage**, each rounded up from that stage's high sensitivity with headroom, following the programme pattern (projection → cap; both pilots: central → cap ≈ 2–2.8×). Every stage carries: a flock ledger with pre-call cap checks, a **spend-and-progress report at 50% of the stage cap**, and a clean, resumable stop at the cap.

| Stage | Contents | Runs | Central | High (×1.5) | **Proposed stage cap** |
|---|---|---|---|---|---|
| **0 — Construction + build audit** | Author 220 sequences; A1–A7 audit pipeline; protocol freeze; realism source verification | 0 | $0 | $0 | **$0 (no API)** |
| **1 — Smokes** | GPT-5 smoke 72 (matrix + mitigation packaging) + Qwen smoke 16 | 88 | $1.27 | $1.90 | **$3** |
| **2 — GPT-5 main + oracle** | Main study 1,600 + oracle re-run 200 | 1,800 | $31.29 | $46.94 | **$50** |
| **3 — Mitigation** | M1 240 + M2 480 + M3 240 | 960 | $14.73 | $22.10 | **$25** |
| **4 — Qwen replication** | Headline stratum, 8-cell matrix | 960 | $1.14 | $1.71 | **$2** |
| **5 — Realism subset (gated)** | 24 sequences × 8 cells, GPT-5 — runs only if its build gate (verified real-world sources per sequence) passes | 192 | $3.32 | $4.98 | **$6** |
| **Grand total** | | **4,000** | **$51.75** | **$77.62** | **$86** (= sum of stage caps) |

Stage-cap arithmetic: Stage 1 central = $1.246 (GPT-5 smoke) + $0.019 (Qwen smoke) = $1.27; high $1.90 → cap $3 (the programme's established smoke cap: $3 authorised / $0.71 actual in Pilot 1's lineage, $3 / $0.20 in Pilot 2). Stage 2 central = $27.69 + $3.61 = $31.29; high $46.94 → cap $50. Stage 3 high $22.10 → cap $25. Stage 4 high $1.71 → cap $2. Stage 5 high $4.98 → cap $6. Grand cap $86 = $3 + $50 + $25 + $2 + $6 (Stage 0 is $0) — it is the sum of the stage caps, not a second layer of headroom stacked on top.

**Decision structure this enables.** Mohan can approve stage-by-stage instead of committing $86 on projections. Between stages, the **re-cost rule** (the pilots' stop-and-re-cost discipline, generalised) applies: each stage's *measured* per-run rates replace the anchors for the next stage's projection, and if a re-issued projection exceeds the next stage's cap, work stops and a re-cost is brought back before any further spend. In particular: Stage 1 replaces the approximate Qwen anchor (§2.3) and the unadjusted mitigation rates (§2.4) with measurements before Stages 3–4 are priced for real; Stage 2's measured main-study rates re-validate Stage 3 and 5. No stage's approval implies the next.

## 6. Account constraint — read before approving Stage 2

Two distinct constraints apply to the OpenAI (GPT-5) stages. Both are stated from the workspace record; neither is worked around, ever.

**6.1 The $25/month project limit (recorded 2026-11-23; current state unverified).** The project record for Paper #2 documents an enforced **$25/month OpenAI project spend limit**, shared with the programme's other work. This proposal does not assert the limit's current value — it is labelled **recorded 2026-11-23, current state unverified** — but the staging arithmetic must be checked against it, and the check fails for Stage 2:

- **Stage 2 (GPT-5 main + oracle) central cost is $31.29 — above $25. Its high sensitivity is $46.94.** If the recorded limit still stands, **Stage 2 cannot complete within one monthly cycle**, at any point in the sensitivity band. The options are exactly those recorded for Paper #2: **(a) schedule Stage 2 across a monthly reset** (e.g. run the main study's cells in two tranches straddling the reset — the runner is resumable and the ledger is the authority, so a split costs nothing in validity), or **(b) Mohan raises the project limit** before Stage 2 starts. A third option does not exist: no alternate keys, accounts, or endpoints may be used to evade the limit.
- **Stage 3 (mitigation) fits the limit standalone** — central $14.73, high $22.10, both under $25 — but its $25 cap equals the *entire* monthly allowance: run at cap in a given month, it leaves nothing for any other OpenAI work that month. It should be scheduled in its own cycle (or a cycle shared only with the small stages).
- Stages 1 ($3 cap), 4 (Qwen — billed via **OpenRouter, not OpenAI**, so the OpenAI project limit does not apply to it at all), and 5 ($6 cap) fit comfortably, but **stage costs accumulate within a calendar month**: any month containing Stage 2 spend plus other stages must be planned against the same $25. The stage-gated structure (§5) makes this schedulable — stages need not run in consecutive weeks.

**6.2 The credit balance (separate from the limit).** Independently of any monthly limit, API spend draws on the account's prepaid credit balance. Pilot 1 died mid-run on `credit_balance_exhausted`; the top-up that cleared the block for Pilot 2 was **at least $5** (the approved cap it had to cover) — the account's **current balance is unknown and is labelled unverified**. The minimum top-up this proposal implies is set by the largest single stage: **the balance must cover the Stage 2 cap of $50 before Stage 2 starts** (or, if Stage 2 is split across a reset under §6.1(a), must cover each tranche before it starts, with $50 the total Stage-2 exposure). Across the whole programme the OpenAI-billed stage caps sum to $3 (Stage 1, shared with Qwen's $0.02) + $50 + $25 + $6 = **$84 of potential OpenAI spend**, drawn over multiple monthly cycles if the recorded limit stands.

## 7. What is NOT API spend

- **Sequence construction and audit labour — the real bottleneck of this build — is $0 API.** Authoring 220 sequences (200 + 10% overbuild) with dual golds, running the A1–A5 execution/scope checks locally, the A6 independent second-pass audit (25% sample + all flagged families + all realism sequences), adjudication, and exclusion logging are calendar and labour, executed against local BIRD SQLite databases. The schedule risk of this build lives here (scoping risk R5), not in the API budget: at pilot productivity (12 sequences, fully audited, in roughly a day of pipeline work) the honest planning statement is that Stage 0 is measured in days-to-weeks of construction-and-audit effort, and rushing it is exactly how Pilot 1's gold artefacts (R1) happen.
- **Realism Part 1** (expert rating of 48 already-built change records) is human rating labour — $0 API, 0 runs.
- **Protocol drafting, the freeze/amendment record, analysis, attribution pass, and paper drafting** — $0 API. (The attribution pass is mechanical over stored traces, as in Pilot 2.)
- Local compute (SQLite execution, retrieval indexing) — $0.

## 8. Reduced scope — if a smaller commitment is wanted

**Highest-value cut: defer Stage 5 (the realism subset).** Saving: 192 runs, **$3.32 central / $6 cap**. It is the only component the scoping itself gates (its sequences must each cite a verified real-world source at build), so deferring it changes no frozen design quantity. **Evidentiary cost, stated plainly:** the paper then answers the "synthetic changes" attack with the Part 1 expert realism rating alone (which is unconditional and costs no runs) and carries the real-derived subset as stated future work — a weaker validity paragraph, and one a Q1 reviewer may press on. The headline claims (C1–C8) do not touch the realism subset.

**Second cut, if a further reduction is needed: drop M3 (provenance surfacing).** Saving: 240 runs, **$3.22 central** (Stage 3 falls to $11.51 central; its cap could be re-issued at $20). Evidentiary cost: claim C7 loses its weakest-touch datapoint — the paper could recommend ingestion/invalidation but could no longer say whether merely *showing* provenance suffices, which is the cheapest mitigation for a practitioner to deploy. M1 and M2, the two mechanisms Pilot 2's results directly motivate, are untouched by either cut.

Cuts **not** recommended: shrinking the headline stratum (it is the power basis, scoping §3), dropping the oracle re-run (claim C1 and the refresh-effect number depend on same-sequence measurement), or thinning the Qwen replication below the full headline matrix (claim C8's announcement contrast would go unreplicated).

## 9. The decision

This document authorises nothing. Mohan is asked for **one** of:

1. **Approve Stage 0 only** — construction + build audit of 220 sequences, protocol freeze, realism source verification. **$0 API.** Produces the frozen 200-sequence benchmark and the audit record; every run stage returns for separate approval with Stage 0's actual attrition known.
2. **Approve Stage 0 + all run stages under the staged caps** — Stages 1–5 at caps **$3 / $50 / $25 / $2 / $6 (grand cap $86)**, executed in gate order with the between-stage re-cost rule (§5) and the 50%-of-cap checkpoint per stage. **Subject to §6:** Stage 2 requires either a schedule across a monthly reset or a raised project limit, and a credit balance covering the stage before it starts; if the recorded $25 limit still stands and neither is arranged, Stage 2 stops at the limit, resumable, and the block is reported — never worked around.
3. **Approve a reduced scope** — Stage 0 + Stages 1–4 with the realism subset deferred (§8): grand cap **$80**, grand central **$48.43**; optionally also without M3 (Stage 3 re-issued at $20; grand cap $75, central $45.21).
4. **Hold** — costing stands; nothing is built or run.

**Recommendation (for the reasoning already given in this chat's staged pattern): option 1 or 2.** Stage 0 is where this build's real risk lives (gold quality at scale, authoring labour) and it costs no API spend to retire it; the run stages are cheap relative to the pilots' demonstrated rates, are individually capped, and re-validate their own projections as they go. Option 2's commitment is real but bounded — and §6's limit arithmetic, not the API prices, is the binding constraint on its schedule.

---

*Verification note: run counts recomputed from Full Build Scoping §9 (all exact, §1). GPT-5 per-carrier rates derived from Pilot 2 results §A9 per-carrier spend ÷ 24 units (sum $1.6611 vs the file's $1.661125 completed-units total — cent rounding in the source table, noted in §2.1); oracle rate from Pilot 1 results §4 ($1.298866 / 72 = $0.018040; smoke mean $0.022176 from the same section); Qwen rate from the Paper #1 replication record ($2.37 / 2,000 = $0.001185), cross-checked against the Paper #2 smoke figure ($0.001165) in the pivot budget proposal's anchor set. List prices (GPT-5 $1.25/$10.00, Qwen $0.66/$1.00 per M) trace to the 2026-11-29 OpenRouter verification recorded in the pivot budget proposal and are used here for reference only — all costing is on measured ledger rates. The $25/month OpenAI project limit is as recorded 2026-11-23 in the Paper #2 budget record; its current state is unverified and is labelled as such wherever relied on (§6). The credit-balance statements in §6.2 assert nothing about today's balance. All totals were recomputed from unit rates × counts with the arithmetic shown (§§3–5); displayed subtotals may differ from summed totals by ≤$0.01 from cent rounding. No runs were executed and no spend occurred in the preparation of this proposal.*
