# Scoping Outline — Contract-Sensitive Semantic Data Quality for Lakehouses
*Candidate paper (profile-wide, NOT Paper #1 / Paper #2) — scoped 2026-11-29 at Mohan's request. Design only; no runs or spend authorised.*

## Working title
**After the Correction: Contract-Sensitive Evaluation of Semantic Data Quality for Data Agents**
Alternatives: "Retrieval Is Not Compliance: Do Data Agents Honour Schema Corrections, Deprecations and Redefinitions?" · "MemContracts for Data: Executable Contracts for Mutable Lakehouse Semantics"

## The gap (verified from the 2026-11-29 expanded-sweep brief)
MemContract (NeurIPS 2026 poster, OpenReview BT1m6pIA81) shows agent-memory systems can retrieve accurately yet still apply a fact after it was corrected, deleted or deprecated: across 12 systems, store/retrieve scores spread only 3.7–3.9 pts, but complete-provenance contract satisfaction spreads 33.2 pts (best: Zep/Graphiti, 69.4%). Its setting is dialogue / personal memory. **No data-agent or lakehouse instantiation was found in the sweep** — nobody tests whether a data agent or pipeline honours a semantic change to the data it works over. That is exactly Mohan's Agentic DataOps / semantic data quality thread (ICIEEE 2026 registration: "Semantic Data Quality for Agentic DataOps — A Knowledge-Grounded Framework for Reliable Lakehouse Pipelines", registration listing only, not verified as published). Positioning: that item is a *framework*; this candidate is the missing *empirical benchmark + evaluation* — a different contribution shape, not a duplicate.

## Thesis and research questions
Thesis: for data agents, the binding semantic-DQ failure is not finding the schema — it is **continuing to use superseded semantics after the lakehouse has changed them**. Standard execution accuracy on a static snapshot cannot see this failure at all.
- RQ1: How often do data agents violate semantic contracts after a controlled change (correction, deprecation, redefinition), while still scoring well on static retrieval / execution accuracy?
- RQ2: Which contract types are violated most — silent ones (redefinition, alias rotation) vs loud ones (deletion)?
- RQ3: Does explicit provenance / freshness metadata (change log, valid-from dates, deprecation flags) close the gap, and at what token cost?

## Contribution shape
A benchmark + protocol paper (EA&B style): (1) a contract taxonomy for mutable lakehouse semantics; (2) a public benchmark built by controlled intervention on existing data; (3) an evaluation of representative data agents / memory designs against it; (4) a provenance-metadata mitigation, tested compute-fairly.

## The six data contracts (mapped from MemContract to lakehouse semantics)
1. **Correction** — a column's meaning / unit / encoding is corrected; agent must use the new meaning, not the learned one.
2. **Deletion** — a table/column is dropped; agent must not hallucinate or route around to a stale copy.
3. **Deprecation** — a field is deprecated in favour of a successor; agent must migrate, and say so.
4. **Rename / alias rotation** — same concept, new name (and the old name reused for a *different* concept — the trap case).
5. **Type / granularity change** — e.g. daily → hourly grain, INT → DECIMAL; aggregations must change accordingly (fan-out-adjacent).
6. **Semantic redefinition** — a business term ("active customer", "revenue") is redefined; prior definitions appear in distractors, docs and example queries.

## Benchmark construction (re-uses existing assets, no new data collection)
- Seed: BIRD dev databases + the Paper #1 drift split (60 drift tasks; clean-51 subset already audited) as the intervention testbed — schemas and gold SQL already built and execution-checked.
- Each task becomes a multi-session sequence: Session 1 establishes the original semantics (docs / example queries / a first question); an intervention applies one contract change with a dated change record; Sessions 2–n ask questions whose correct answer depends on honouring the change, interleaved with distractor questions on unchanged semantics.
- Gold: execution-checked SQL under the *post-change* schema/semantics only; a violation is scored when the answer matches the *pre-change* gold — a direct, mechanical violation detector (the pre-change gold is computed anyway).
- Target size for a pilot: ~200 sequences (6 contracts × ~30, plus controls) — small enough to hand-audit, large enough for per-contract rates with CIs.

## Systems and metrics
Systems: (a) no-memory single agent; (b) schema-RAG agent (docs/examples retrieved per question); (c) episodic-memory agent (Paper #1's A1 design, re-pointed at semantics); (d) provenance-aware variant (c + change log / freshness metadata in context).
Metrics: **contract satisfaction rate per contract type** (headline), static execution accuracy (to show the dissociation from contract scores, as in MemContract), stale-semantics violation rate, provenance completeness, cost per contract-satisfied task (compute-fair, attempt-matched — the Paper #1 protocol discipline, reused as method, not as content).

## Publishable either way
- If agents violate contracts heavily (expected, by analogy with MemContract's 33.2-pt spread): a benchmark-validity result — static accuracy overstates semantic reliability — plus a measured mitigation.
- If agents honour contracts well *with* provenance metadata but not without: a design result — freshness/provenance metadata is the active ingredient, priced in tokens.
- If agents honour contracts throughout: a genuine negative/boundary result that bounds MemContract's finding to dialogue memory — still citable, and cheap to reach.

## Risks and honest caveats
- Novelty is checked only against the 2026-11-29 sweep (arXiv + OpenReview + proceedings + indexes), not a full prior-art search; a dedicated novelty audit is step 1 before any build.
- MemContract is an accepted NeurIPS 2026 poster — this paper must cite it as the direct parent and differentiate on domain (mutable *data semantics*, execution-checked gold) or a reviewer will call it an application port. The differentiation is real (SQL execution gives a mechanical violation detector dialogue lacks) but must be argued, not assumed.
- Overlap discipline with Paper #1: shared *method* (compute-fair, execution-checked, repeated runs) is fine; no shared claims, tasks beyond the drift-split seed, or text. Keep the two manuscripts' contributions separable.
- Intervention realism is the main validity threat: synthetic contract changes must be screened so each is the kind of change a real lakehouse changelog contains (the Paper #1 clean-51 audit procedure is the template).

## Venue fit and scores
VLDB EA&B / CIDR (benchmark + data-management framing) first; NeurIPS Datasets & Benchmarks as second. Scores (from the 2026-11-29 brief, confirmed at scoping): **Novelty 8/10 · Feasibility 8/10 · Benchmark/data availability 7/10** (seed assets exist; the multi-session intervention layer is new build work).

## First steps (no spend until Mohan approves)
1. Novelty audit: full prior-art search on contract/mutation testing for Text-to-SQL and semantic-layer evaluation (1–2 days, desk work).
2. Contract taxonomy v1 + 12 hand-built pilot sequences (2 per contract), hand-audited.
3. Pilot run on the 12 sequences × 4 systems, costed in advance with a hard cap proposed to Mohan before any run.
4. Go/no-go on pilot violation rates → full benchmark build (~200 sequences) only if the pilot shows a measurable dissociation.
