# Pivot Budget Proposal — Stale-Memory Pilot (Contract-Sensitive Semantic Data Quality)

Date: 2026-11-29 | Status: **PROPOSAL — costing only. No runs, no spend.** Mohan approved *costing* the redesigned (stale-memory) pilot on 2026-11-29 (Morning Brief chat). Running the smoke, and running the pilot, require his separate approval of this document (§8 states the exact decision). Companion documents: *Pivot Design — Stale-Memory Regime*, *Pilot Results*, *Pilot Budget Proposal* (original design), *Scoping Outline v2* (all 2026-11-29). Costing method follows the custom skill `compute_fair_agent_evaluation`: price from measured anchors, cap every call, whole-trajectory token caps, ledger cap from the projection, checkpoint at 50%.

**What is different from the previous costing:** the previous proposal priced a token model. This one is anchored on **our own measured runs of the same 12 sequences** — the completed pilot ran P01–P09 (72 units, GPT-5, temperature 0) and its results file reports ledger-verified per-system × condition rates. Measured anchors beat modelled tokens; the token model appears here only where a carrier has no measured analogue (CH's history carryover, §3).

---

## 1. Run matrix recap (from the pivot design)

- **4 carriers** — CH (conversation carryover), EP (frozen episodic store of Session-1 worked examples), FR (frozen pre-change schema-RAG index), NM (no-memory / no-definitions control) — × **2 announcement cells** (announced-at-boundary vs silent) × **12 sequences** (P01–P12, golds and detectors execution-verified at the completed pilot's build gate) = **96 sequence-runs, ≈288 scored turns**.
- Each sequence-run = Session-1 establishment (unscored planting) + 3 scored turns = **4 model calls**, exactly as in the completed pilot → **384 calls** total. The announced boundary is a context injection, not an extra generation call (same as the completed pilot's change-log condition). Retrieval (EP/FR), SQL execution, and scoring are local — **$0 API**.
- **Refreshed-docs oracle arm (OR): $0 new cost.** It is the completed pilot itself — already run and paid ($1.303601 total programme spend to date). Its pooled result (0/144 violations) is reused as the upper bound, per the pivot design §2. Nothing in this proposal re-buys it.
- Base design = **1 run per cell, temperature 0** (comparability with OR). No repeats priced: at temperature 0 reruns are byte-identical (Paper #1's pass^k lesson), and the pivot's uncertainty is across sequences, not within cells.
- **Whole-trajectory token caps** (per the skill, unchanged from the completed pilot, which never hit them — maxima observed were 2,669 in / 6,262 out): **12,000 input / 7,000 output tokens per sequence-run**, per-call output cap 2,000. Every call counts toward the ledger: generation, retries, fallbacks.

## 2. Measured anchors (completed pilot, GPT-5 Tier B — verified in the results file)

| Anchor | Value | Source in results file |
|---|---|---|
| Smoke (32 runs, 128 calls) | $0.709621; mean $0.022176/run | §2, §4 |
| Full partial run (72 completed units, 290 calls total) | $1.303601 total; traces attribute $1.298866 to the 72 units → **mean $0.018040/run** | §4 |
| No-memory, schema-only / change-log (9 runs each) | $0.016249 / $0.017058 → mean **$0.016654** | §4 |
| Schema-RAG, schema-only / change-log | $0.017214 / $0.015398 → mean **$0.016306** | §4 |
| Episodic-memory, schema-only / change-log | $0.017620 / $0.021911 → mean **$0.019766** | §4 |
| Provenance-aware, schema-only / change-log | $0.019167 / $0.019702 → mean **$0.019435** | §4 |
| Execution-error retries in 216 scored turns | **0** (retry path never fired) | §4 |

**Ledger-vs-list-price consistency check.** The results file reports mean per-run tokens of 1,003–2,022 in / 1,377–1,986 out by cell (midpoints ≈1,500 in / ≈1,680 out, labelled approximate). At the verified GPT-5 list prices ($1.25/M in, $10.00/M out — OpenRouter official API, verified 2026-11-29 in the previous proposal, and identical to the Paper #2 recordings): 1,500 × $1.25/M + 1,680 × $10.00/M = $0.00188 + $0.01680 = **$0.0187 implied vs $0.0180 measured** — within ~4%. The ledger does **not** imply a different effective rate, so this costing uses the measured per-system rates directly (they already embed the real price, reasoning-token mix, and call pattern). Prices are same-day verified; no re-verification was needed.

**Announcement mapping.** The completed pilot's two conditions (schema-only, change-log) map onto the pivot's silent / announced cells for anchor purposes: averaging each system's two condition means prices a carrier across both announcement cells, which is exactly the pivot's 24 runs per carrier (12 sequences × 2 cells).

## 3. Carrier → anchor mapping and per-carrier cost (Tier B, GPT-5)

| Carrier | Measured anchor | Adjustment | Per-run (central) | × 24 runs |
|---|---|---|---|---|
| **EP** — frozen episodic store | Episodic-memory system, $0.019766 | **×1.00.** Same mechanism (top-k ≤ 3 retrieval, prompt block); content changes (worked examples vs failure repairs) at comparable volume | $0.019766 | **$0.474** |
| **FR** — frozen schema-RAG | Schema-RAG system, $0.016306 | **×1.00.** Same retrieval volume; only the index's freeze date changes, which costs nothing | $0.016306 | **$0.391** |
| **NM** — no-memory control | No-memory system, $0.016654 | **×0.95.** NM drops the docs/glossary excerpt (~250 input tokens/turn ≈ $0.001/run at input prices) that the pilot's no-memory arm carried; bare schema only. Small, stated, conservative | $0.015821 | **$0.380** |
| **CH** — conversation carryover | No-memory system, $0.016654 (no retrieval mechanism; same base generation profile) | **+ $0.0060/run.** CH re-presents the full Session-1 transcript in every later turn. Transcript estimate ≈1,600 tokens (docs excerpt ~250 + establishment question ~60 + the agent's own Session-1 SQL/answer ~1,100 output tokens re-entering as input + result rows ~200), carried into 3 scored turns = ~4,800 extra input tokens × $1.25/M = $0.0060. Output profile unchanged | $0.022654 | **$0.544** |
| **OR** — refreshed-docs oracle | Completed pilot | Already paid | — | **$0** |
| **Tier B total (96 runs)** | | | mean $0.01864/run | **$1.79** |

Arithmetic check: $0.474 + $0.391 + $0.380 + $0.544 = **$1.789 ≈ $1.79**. Cross-check against the naive anchor: 96 × $0.018040 (completed-pilot overall mean) = $1.73 — the pivot prices $0.06 above it, entirely the CH carryover adjustment. The estimate is not optimistic relative to measurement.

**Session-1 planting — not double-counted.** The completed pilot's per-run rates already include the Session-1 establishment turn (4 calls/run: 128 calls / 32 smoke runs; 384 planned calls / 96 runs). The pivot design (§5) states Session 1 is *unchanged in content* — the same establishment material, delivered through the carrier instead of in context. Planting is therefore already inside every anchor above; no separate planting line is added. The one place planting-adjacent cost could grow is CH, and that is exactly the +$0.0060 adjustment (it prices carrying the planted transcript forward, not planting it).

## 4. Tier A — GPT-5 mini (budget fallback)

Mini has never run these sequences, so Tier A is **derived, not measured**: the previous proposal's token model priced the same design at Tier A $0.68 vs Tier B $4.92, a ratio of **0.138**. Applying that ratio per carrier:

| Carrier | Tier A per-run | × 24 runs |
|---|---|---|
| CH | $0.003131 | $0.075 |
| EP | $0.002732 | $0.066 |
| FR | $0.002254 | $0.054 |
| NM | $0.002187 | $0.053 |
| **Tier A total** | | **$0.25** |

(GPT-5 mini prices: $0.25/M in, $2.00/M out — verified 2026-11-29 via OpenRouter official API, per the previous proposal.) **Caveat carried over from the previous recommendation, restated:** a mini null is hard to interpret — if mini shows no violations, we could not distinguish "stale memory doesn't mislead" from "mini can't work the establishment material in the first place" (the completed pilot's establishment accuracy was 83.3% even at GPT-5). Tier A is a budget fallback, not an equivalent design. **No mixed tier is priced** — mixing models across carriers confounds carrier effects with model class; that option was already rejected in the previous round.

## 5. Sensitivity (low / central / high)

Method: per-run rates varied ±50% (covers execution-error retries — zero in the completed pilot, but the pivot's carrier packaging is new — longer carried context, and frontier reasoning variance); the CH adjustment is additionally varied ±50% in the CH line (its +$0.0060 becomes +$0.0030 low / +$0.0090 high, on top of the rate variation).

| Tier | Low (×0.5) | Central | High (×1.5) |
|---|---|---|---|
| **B — GPT-5, all carriers** | **$0.89** | **$1.79** | **$2.68** |
| A — GPT-5 mini, all carriers | $0.12 | $0.25 | $0.37 |

High-case arithmetic (Tier B): CH (0.016654×1.5 + 0.0090) × 24 = $0.816; EP 0.019766×1.5×24 = $0.712; FR 0.016306×1.5×24 = $0.587; NM 0.015821×1.5×24 = $0.570; total $2.685 ≈ $2.68. ✓

## 6. Smoke-first step (mandatory before the full pilot, per the skill)

The pivot's delicate part is **carrier packaging** — planting Session-1 material into a transcript / episode store / frozen index and withholding everything else faithfully. The smoke exists to validate that packaging on the exact pivot runner before full money is committed, and to replace §3's CH estimate with a measurement.

**Smoke design: 2 sequences × 8 cells = 16 sequence-runs (64 calls)**, exercising **all 4 carriers × both announcement cells**:
- **P05** (C4 alias reuse — headline, definition-only; gold unambiguous, 8/8 satisfaction in the completed pilot): the cleanest stale-binding test.
- **P07** (C6 redefinition — headline, definition-only): also validates the mandatory P07 gold-wording repair (§7) end-to-end before it contaminates a full run.

The smoke's 16 runs **are cells of the full 96** (same runner, same ledger; if the smoke passes, they are not re-run — the full stage adds the remaining 80 runs, exactly as the completed pilot's smoke cells carried into its 72).

**Smoke cost (Tier B, from §3 rates):** mean per-run across carriers = $1.79 / 96 = $0.01864 → 16 × $0.01864 = **$0.30 central**; high (×1.5) **$0.45**; even if every smoke run cost at the CH high rate ($0.0340), 16 × $0.0340 = $0.54. (Tier A smoke: 16 × $0.00258 ≈ **$0.04** central.)

**Proposed smoke sub-cap: $3.00 (Tier B)** — set exactly as both previous smokes in this programme were: Paper #2's smoke ($3 authorised, $0.71 actual) and the completed pilot's smoke ($3 sub-cap, $0.71 actual). The sub-cap is a bug-stopper, not a budget: it sits ~10× the central estimate so that a carrier-packaging failure (e.g. CH re-issuing a growing transcript every turn) hits a ledger wall and gets diagnosed, instead of draining the account. It is counted **inside** the total cap (§7 of this proposal, §8 decision), not in addition to it.

**Stop-and-re-cost rule — the exact trigger.** The smoke stops the programme and returns a re-cost to Mohan, with **no full-pilot spend**, if either:
- **Smoke spend exceeds $0.83** — arithmetic: $0.83 / 16 runs = $0.0519/run measured mean; $0.0519 × 96 = **$4.98**, i.e. the measured rate would project the full pilot to the $5 total cap with zero headroom, so the projection must be re-issued before further spend; **or**
- **any carrier's mean tokens per run exceed the whole-trajectory caps** (12,000 in / 7,000 out) — a failed cap under the skill: fix the packaging/enforcer first, do not proceed on estimates.
The $3 sub-cap remains the absolute ledger hard stop during the smoke regardless.

## 7. Prerequisites — gating, before any run

1. **Gold repairs + build re-audit ($0 API, build labour).** The pivot design (§5) mandates, before any re-run: **P03 and P08** — state the `rtype` row scope in the question text (the completed pilot's §5 diagnosis: the model filtered to school rows in 21/32 turns across the two sequences while the gold counts all rows); **P07** — operationalise "this academic year" identically in question, glossary, and gold. Each repair is a logged wording change to the designed artefact, and every changed sequence's golds and detector must be **re-verified by execution** at the pivot's build gate (pre-change gold on post-change DB differs; distractors identical), as at the original gate (12/12 PASS). Carrier packaging (Session-1 material → transcript / episodes / frozen index; Sessions 2+ stripped to bare schema) is built and frozen with the runner + manifest before the smoke, per the Paper #2 pattern.
2. **OpenAI credit top-up — no run can start without it.** The completed pilot was stopped at its first P10 unit by HTTP 429, code `credit_balance_exhausted` ("You have no credits remaining"), at $1.303601 spent. That is the recorded state of the account's credit at the block; this proposal does not assert the balance today. Because spend is drawn from that balance, **the minimum top-up the recommended cap implies is $5** (the Tier B total cap, §8) — restoring less than the cap re-creates the mid-run exhaustion that truncated the last pilot. Topping up is Mohan's action; no limit is worked around, ever.

## 8. Hard-cap recommendation and the decision

**Recommended total hard cap (smoke + full combined): Tier B $5** — 2.8× the central estimate ($1.79), 1.9× the high sensitivity ($2.68), following the programme's pattern (previous round: central $4.92 → high $7.38 → cap $10). The cap is a ledger hard stop with pre-call checks and a **spend-and-progress report at 50% of cap ($2.50)**, clean stop and resume-safe, exactly as the completed pilot's ledger behaved. Tier A cap, if the fallback is chosen: **$1** (central $0.25, high $0.37; smoke sub-cap $0.50, re-cost trigger $0.17 by the same arithmetic: $0.17/16 × 96 = $1.02 ≈ cap).

**The decision being asked.** This document authorises nothing. Mohan is asked for **one** of:

1. **Approve the smoke only** — 16 sequence-runs (P05 + P07 × 8 cells), Tier B, **$3 sub-cap**, stop-and-re-cost trigger at **$0.83**. On completion, the measured per-carrier rates and a re-issued full-pilot projection are reported back before any full-pilot approval is sought.
2. **Approve the smoke + the full pivot pilot** — Tier B (GPT-5, all four carriers, base design), **$5 total cap** including the smoke, staged as: build gate (§7.1) → smoke (trigger applies; a triggered smoke stops the programme for re-costing) → remaining 80 runs. **This is the recommended option** — it is the only unconfounded design, its central cost ($1.79) is anchored on measured rates for these very sequences, and the staging means the full commitment is only ever spent at measured rates.
3. **Hold** — costing stands, nothing runs.

**Whichever run option is chosen, the §7.2 top-up (minimum $5) must land first** — without restored credit, the first billed call will meet the same `credit_balance_exhausted` block that ended the completed pilot, and per this programme's standing rule that block is reported, never worked around.

---

*Verification note: every anchor traces to `files/Profile Idea Pilot Results - Contract-Sensitive Semantic Data Quality - 2026-11-29.md` (§§2, 4 — ledger-recomputed there from `hidden_files/contract_pilot/spend.json`, $1.303601 / 290 calls). Prices trace to the previous proposal's 2026-11-29 verification (OpenRouter official API: GPT-5 $1.25/$10.00, GPT-5 mini $0.25/$2.00 per M) and were cross-checked against the completed pilot's ledger in §2 — consistent within ~4%, so measured rates are used directly. The only modelled (not measured) quantities in this proposal are the CH carryover adjustment (+$0.0060/run, token estimate stated in §3) and the Tier A ratio derivation (§4); the smoke exists to replace the first with a measurement. All totals were recomputed from unit rates × counts with the arithmetic shown.*
