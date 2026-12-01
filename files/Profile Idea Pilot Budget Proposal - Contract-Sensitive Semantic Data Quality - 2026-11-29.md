# Pilot Budget Proposal — Contract-Sensitive Semantic Data Quality for Lakehouses

Date: 2026-11-29 | Status: **PROPOSAL — costing only. No model runs, no spend, and no pilot trajectory has been executed.** Mohan approved *costing* on 2026-11-29 (Morning Brief chat). Running the smoke, and running the pilot, each require his separate approval of this document (§10 states the exact decision). Companion documents: *Scoping Outline v2* and *Pilot Design — Contract Taxonomy v1 and 12 Pilot Sequences* (both 2026-11-29). Costing method follows the custom skill `compute_fair_agent_evaluation`: price from measured anchors, cap every call in an arm, whole-trajectory token caps, ledger cap from the projection, checkpoint at 50%.

---

## 1. Run matrix recap (from the pilot design, §4)

- **12 sequences** (P01–P12) × **2 conditions** — (i) current-schema-only, (ii) change-log — × **4 systems** — (a) no-memory, (b) schema-RAG, (c) episodic-memory, (d) provenance-aware — = **96 sequence-runs**.
- Each sequence-run = Session-1 establishment (unscored setup) + **3 scored turns** (compliance-critical, distractor, one follow-up variant). Scored turns: 96 × 3 = **288**. Total model calls at 1 call per turn: 96 × 4 = **384 calls** (establishment included; execution-error retries ≤2 per turn are extra calls, absorbed in the sensitivity band, §7).
- No self-verifier calls in this design (unlike Paper #1/#2's verifier arms): one generation call per turn, SQL executed locally. Execution and scoring are local SQLite — **$0 API**.
- Base design = **1 run per cell**. A 2-repeat variant is priced in §5.

## 2. Token model per turn (assumptions stated, grounded in the design)

Per-turn input is built from the design's context structure (§3–§4 of the pilot design): system/task framing ≈150 tokens; the database's schema slice (the sequences use 1–3 tables of the verified BIRD dev schemas — e.g. `transactions_1k` 9 columns, `satscores` ~10) ≈400; the Session-1 documentation/glossary excerpt ≈250; the question ≈60; execution-result feedback on retries is not in the central estimate (sensitivity covers it).

| Component | Tokens (input) | Basis |
|---|---|---|
| Framing + instructions | 150 | Paper #1/#2 runner prompts, same family |
| Schema slice (1–3 tables) | 400 | Verified dev_tables.json schemas for the six seed DBs |
| Docs / glossary excerpt (Session-1 semantics) | 250 | Design §3 Session-1 excerpts, ~1 short paragraph + example |
| Question | 60 | BIRD-style question length |
| **Base turn input** | **≈900** | Establishment turn, all systems/conditions |

System/condition increments per scored turn (input tokens):

| System | Cond. (i) schema-only | Cond. (ii) change-log | What the increment is |
|---|---|---|---|
| (a) no-memory | 950 | 1,250 | (ii) adds the dated change record (~150–250 tok, design §3) + Session-1 history |
| (b) schema-RAG | 1,650 | 1,950 | Retrieved docs/examples ≈ +700 over base; (ii) adds change record |
| (c) episodic-memory | 1,850 → 2,250 (grows by turn) | 2,150 → 2,550 | Retrieved episodes ≈ +900, growing as Session-1/2 episodes accumulate (Paper #1 A1 pattern); (ii) adds change record |
| (d) provenance-aware | 1,300 | 1,600 | (c)'s retrieval replaced by compact freshness/change metadata ≈ +350; (ii) adds the change entries themselves |

Output per turn: a SQL query plus a short answer statement — **mini-class 700 tok, GPT-5 frontier 1,100 tok** (reasoning tokens billed as output), **Qwen 500 tok**. These are deliberately above Paper #1's typical SQL-only outputs to leave headroom for the answer statement.

**Whole-trajectory token caps (per the skill — set before any run, mean above cap = failed cap):** per sequence-run cap **12,000 input / 7,000 output tokens** (largest central run is (c)/(ii) at 7,950 input; the +50% high case is 11,925 — the cap sits just above it), per-call output cap **2,000 tokens**. Every call counts toward the ledger: generation, retries, fallbacks.

**Cross-check against measured anchors** (Paper #2 Budget Proposal, 2026-11-23, smoke of 126 trajectories, $0.709964 total — file: `files/Paper 2 Phase 2 Budget Proposal - 2026-11-23.md`): measured per-trajectory costs were mini verifier-on **$0.003904**, mini verifier-off **$0.001042**, Qwen verifier-on **$0.001165**, Qwen verifier-off **$0.000762**, GPT-5 frontier verifier-on **$0.036966**. A Paper #2 "trajectory" is one question with ~2.8 calls (generator + verifier). This pilot's token model gives, per scored turn (1 call, larger context): mini ≈ $0.0017, frontier ≈ $0.016, Qwen ≈ $0.0015 — i.e. between the verifier-off and verifier-on anchors for mini/Qwen, and below the frontier anchor (which carried verifier calls and frontier reasoning on every call). The token model is therefore *not* optimistic relative to measurement; the smoke (§6) replaces both with a direct measurement on this design's own turns before any full-pilot money is committed.

## 3. Pricing sources (all fetched 2026-11-29)

| Model | Input $/M | Output $/M | Source |
|---|---|---|---|
| GPT-5 mini (`gpt-5-mini-2025-08-07`) — mini-class tier | 0.25 | 2.00 | OpenRouter official models API, fetched 2026-11-29: https://openrouter.ai/api/v1/models (entry `openai/gpt-5-mini`). Identical to the rate recorded for the same model in the Paper #2 proposal (OpenAI direct). |
| GPT-5 (`gpt-5-2025-08-07`) — frontier tier | 1.25 | 10.00 | OpenRouter official models API, fetched 2026-11-29: https://openrouter.ai/api/v1/models (entry `openai/gpt-5`). Identical to the rate recorded in the Paper #2 proposal. |
| GPT-4o-mini — reference only | 0.15 | 0.60 | OpenRouter official models API, fetched 2026-11-29 (entry `openai/gpt-4o-mini`). Not used in the tiers: the measured anchors and Paper #1/#2 continuity are on GPT-5 mini, which is the operative "mini-class" model in this project. |
| Qwen2.5-Coder-32B-Instruct via OpenRouter | 0.66 | 1.00 | OpenRouter official models API, fetched 2026-11-29 (entry `qwen/qwen-2.5-coder-32b-instruct`). Identical to the Paper #1 replication listing. |

**Verification note, stated plainly:** OpenAI's own pricing page (https://developers.openai.com/api/docs/pricing) was fetched today, but its extracted text led with newer model rows and did not render the GPT-5 / GPT-5 mini rows, so those two prices could not be read off OpenAI's page directly in this task. They are verified two other ways: (1) OpenRouter's official API lists OpenAI models at OpenAI's list rates (no markup on the base rate), fetched today; (2) both rates exactly match the prices the Paper #2 proposal recorded from OpenAI on 2026-11-23. Prices should be re-read at run-approval time; the caps in §8 absorb a price move of the size seen between the Paper #1 and Paper #2 recordings (none — rates were unchanged).

## 4. Per-tier cost — base design (96 sequence-runs, 384 calls)

Arithmetic shown as unit cost × count; per-system subtotals are 12 sequences × (cond. (i) run + cond. (ii) run).

**Tier A — mini-class only (GPT-5 mini, all 4 systems).** Per-run cost e.g. (a)/(i): 3,750 in × $0.25/M + 2,800 out × $2.00/M = $0.0009 + $0.0056 = $0.0065.

| System | 24 runs subtotal |
|---|---|
| (a) no-memory | $0.16 |
| (b) schema-RAG | $0.17 |
| (c) episodic-memory | $0.18 |
| (d) provenance-aware | $0.17 |
| **Tier A total** | **$0.68** |

**Tier B — frontier only (GPT-5, all 4 systems).** Per-run cost e.g. (a)/(i): 3,750 × $1.25/M + 4,400 × $10.00/M = $0.0047 + $0.0440 = $0.0487.

| System | 24 runs subtotal |
|---|---|
| (a) no-memory | $1.18 |
| (b) schema-RAG | $1.25 |
| (c) episodic-memory | $1.28 |
| (d) provenance-aware | $1.21 |
| **Tier B total** | **$4.92** |

**Tier C — mixed, as specified (frontier for (a) no-memory + (d) provenance-aware; mini for (b) schema-RAG + (c) episodic-memory).**

| System | Model | 24 runs subtotal |
|---|---|---|
| (a) no-memory | GPT-5 | $1.18 |
| (b) schema-RAG | GPT-5 mini | $0.17 |
| (c) episodic-memory | GPT-5 mini | $0.18 |
| (d) provenance-aware | GPT-5 | $1.21 |
| **Tier C total** | | **$2.75** |

⚠ **Methodological caveat on Tier C, stated before any decision:** mixing models across systems confounds the system comparison — a (b)/(c) vs (a)/(d) difference could be a model-class effect, not a system effect, and this project's standard (Paper #1) is compute-fair, same-model arms. Tier C is priced because it was specified, but the better-justified reading of "mixed" is *across studies, not within one*: run the pilot on one model class for all four systems. Given Tier B's absolute cost ($4.92 central), the frontier-for-all-systems option is not a budget stretch in this design — see the recommendation in §10.

**Tier D — Qwen2.5-Coder-32B via OpenRouter, all 4 systems** (Paper #1's replication model; methodologically acceptable — it was Paper #1's cross-model replication arm — and the cheapest line).

| System | 24 runs subtotal |
|---|---|
| (a) no-memory | $0.11 |
| (b) schema-RAG | $0.15 |
| (c) episodic-memory | $0.17 |
| (d) provenance-aware | $0.13 |
| **Tier D total** | **$0.56** |

## 5. Repeats — the 2-repeat variant, and what repeats buy

2-repeat totals are exactly 2× the base (same unit costs × 192 sequence-runs): **A $1.35 · B $9.84 · C $5.49 · D $1.12**.

**What repeats buy — and the temperature-0 caveat.** Paper #1 established that at temperature 0, reruns of the same task are byte-identical or near-identical (the determinism confound recorded in Paper #1's pass^k analysis): a second run at temp 0 buys almost no information — it re-measures the same trajectory. Repeats only add information **at temperature > 0 or across explicit seeds**, where they buy a within-cell variance estimate and a pass^k-style stability read per sequence. For this pilot, whose estimand (design §6) is *existence and direction* of violations — pooled violation rate ≥15% in headline cells, a ≥15-pt dissociation gap — the binding uncertainty is across sequences (n = 2 per contract type), not within cells. **Recommendation: run the base design at temperature 0, 1 run per cell; do not buy repeats for the pilot.** If Mohan wants a stability read, the honest form is a *targeted* second pass at temperature 0.7 with distinct seeds on the headline cells only (C1/C3/C4-reuse/C6 = 8 sequences × 2 conditions × 4 systems = 64 runs ≈ ⅔ of one base tier), recorded as a separate variability arm — priced on request, not included in the caps below.

## 6. Smoke-first step (mandatory before the full pilot, per the skill)

**Smoke design:** 4 sequences — one per headline contract type: **P01** (C1 correction), **P03** (C3 deprecation), **P05** (C4 alias reuse), **P07** (C6 redefinition) — × 2 conditions × 4 systems = **32 sequence-runs (128 calls)**, run with the exact pilot runner, per-call token accounting, flock-protected ledger with pre-call cap checks (the Paper #2 smoke mechanics, which passed 126/126). The smoke measures the actual per-turn cost of *this* design's contexts and replaces §2's estimates with measured rates; the full-pilot projection is then re-issued from the smoke measurement before the pilot runs. A mean per-run token count above the §2 cap = failed cap: fix the enforcer/context before proceeding, do not proceed on the estimate.

**Smoke cost at each tier (token model):** A **$0.23** · B **$1.64** · C **$0.92** · D **$0.19**. (Arithmetic: 4 sequences × Σ over systems/conditions of per-run cost, same unit costs as §4.)

**Proposed smoke hard cap: $3.00** — set exactly as Paper #2's Amendment 7 smoke cap was ($3 authorised, $0.71 actual): it covers the most expensive tier's high-sensitivity case (B: $1.64 × 1.5 = $2.46 < $3.00) with headroom, and it is small enough that a runaway context bug hits the cap, not the account.

## 7. Sensitivity (low / central / high)

Method: token counts per turn varied ±50% (covers execution-error retries, longer retrieved context, longer frontier reasoning); for the frontier tier the high case additionally reflects the mean-vs-median skew Paper #2 measured on GPT-5 (mean $0.036966 vs median $0.029994 — the mean, used here, already prices the skew; the +50% band is on top of it).

| Tier | Low (×0.5 tokens) | Central | High (×1.5 tokens) | High, 2-repeat |
|---|---|---|---|---|
| A mini | $0.34 | $0.68 | $1.02 | $2.03 |
| B frontier | $2.46 | $4.92 | $7.38 | $14.76 |
| C mixed | $1.37 | $2.75 | $4.12 | $8.24 |
| D Qwen | $0.28 | $0.56 | $0.84 | $1.68 |

## 8. Hard-cap recommendations (one per tier) + 50% checkpoint rule

Caps are rounded up from the **high** sensitivity with headroom, following the Paper #2 pattern (projection $23.15 → cap $30). The cap is a ledger hard stop (pre-call checks, clean stop, resume-safe), not a target.

| Tier | Base-design cap | 2-repeat cap (if ever approved) |
|---|---|---|
| A mini | **$2** | $4 |
| B frontier | **$10** | $20 |
| C mixed | **$6** | $12 |
| D Qwen | **$1.50** | $3 |
| Smoke (any tier) | **$3** | — |

**Checkpoint rule (all tiers):** a spend-and-progress report to Mohan at **50% of cap consumed**, and an immediate stop-and-report if the smoke-measured per-run cost exceeds the §2 high estimate — the projection gets re-issued before further spend, as in §6.

**Account caveat (flagged exactly as the Paper #2 proposal flagged it):** the OpenAI tiers (A, B, and the OpenAI half of C) draw on the same OpenAI project as Papers #1/#2. The Paper #2 proposal (2026-11-23) recorded an **enforced monthly project spend limit of $25** (raised by Mohan on 2026-11-22), shared with all other OpenAI work in that cycle; if a run lands in a cycle carrying other OpenAI spend, the project limit — not this proposal's cap — can stop an arm mid-run (the runner records the block and stops that arm cleanly; it does not work around it). Tier B's high 2-repeat case ($14.76) and even its base high case ($7.38) are material fractions of $25. **The limit's current state is unverified** — $25/month is what the workspace record says as of 2026-11-23; whether it still stands, and what this cycle's other OpenAI spend is, must be checked before a frontier-tier run is scheduled. Scheduling after a monthly reset, or Mohan raising the limit, are the two clean resolutions; raising limits is Mohan's action. Tier D (OpenRouter) does not touch this limit.

## 9. Build-stage prerequisites — $0 API, but gating

None of the above can run until the design's build gate is done. It is labour and local compute only (**$0 API spend**), and it is a prerequisite, not an optional extra:

1. **Execution-check every gold SQL** (all 12 sequences, pre- and post-change) against the built pre/post-change databases; confirm pre/post result sets actually differ where the design claims they do (design §6, GO criterion 3: ≥10/12 sequences must pass).
2. **Resolve the 3 flagged TBD items from the pilot design:** P04's distractor gloss (district.A4 as inhabitants — confirm from BIRD evidence strings); P09's feed aggregation column (pin the `transactions_1k` consumption semantics — the design's least-finished item); P03/P06's gold-difference checks (successor columns must actually change the top-ranked answer on the seed data; P05/P07/P08 carry the same class of check).
3. Build the benchmark-added columns (P03 `AvgScrMath_revised`, P04 `avg_salary_monthly`, P05/P06 renamed/reused columns) and the per-condition information packaging (design §4's flagged build-stage decision, incl. keeping system (d) from collapsing into condition (ii)).
4. Freeze the runner + manifest before the smoke, as in Paper #2 (smoke-validated runner used unmodified for the pilot).

## 10. The decision being asked

This document authorises nothing. Mohan is asked for **one** of:

1. **Approve the smoke only** — 32 sequence-runs, hard cap **$3**, at one tier (recommended: the same tier intended for the pilot, so the measurement transfers). On smoke completion, the measured projection for the full pilot is reported back before any pilot approval is sought.
2. **Approve the smoke + the full pilot** at a named tier under its §8 cap — recommended form: **Tier B (GPT-5, all four systems, base design, cap $10)**, because it is the only tier that keeps all four systems on one model (compute-fair, unconfounded), its central cost ($4.92) sits far below the Paper #2 precedent band (~$15–25 per study), and the frontier model is where Paper #1/#2's contract-relevant behaviours (F4/F7-class effects) were observed. Tier A (cap $2) is the acceptable budget fallback with the same clean design at mini scale; Tier D (cap $1.50) buys a second-model replication read, better spent *after* a Tier B pilot as the cross-model check. **Tier C is not recommended** despite being priced (§4 caveat).
3. **Hold** — costing stands, nothing runs.

Whichever option: the §9 build gate comes first, the smoke precedes the pilot, the 50%-of-cap checkpoint applies, and the OpenAI project-limit check (§8) is done before any OpenAI-tier scheduling.

---

*Verification note: every anchor cost traces to `files/Paper 2 Phase 2 Budget Proposal - 2026-11-23.md` (smoke ledger $0.709964 / 126 trajectories; per-configuration means as tabled there). Every current price traces to a primary listing fetched 2026-11-29 (§3, with the OpenAI-page caveat stated there). All totals were recomputed from unit costs × counts in §4's shown arithmetic. Token counts in §2 are design estimates, labelled as such, and are exactly what the §6 smoke exists to replace with measurements.*
