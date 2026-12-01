# Scoping Outline v2 — Contract-Sensitive Semantic Data Quality for Lakehouses
*Candidate paper (profile-wide, NOT Paper #1 / Paper #2) — v2 revised 2026-11-29 after the novelty audit (verdict: PARTIALLY CLAIMED). Design only; no runs or spend authorised. Supersedes v1 (2026-11-29) on claim, scores and pilot composition; v1's thesis, RQs, systems and publishable-either-way analysis stand unless changed below.*

## Working title
**After the Correction: Contract-Sensitive Evaluation of Semantic Data Quality for Data Agents**

## The claim (narrowed by the audit — verbatim, to be used in any abstract draft)
> *The first multi-session, contract-based evaluation of data agents under **semantic** changes to the data they work over — correction of a column's meaning/unit/encoding, deprecation in favour of a successor, reuse of a retired name for a different concept, and redefinition of a business term — in which violations are detected mechanically: an answer matching the execution-checked **pre-change** gold, against post-change gold, is a contract violation. Structural schema evolution (EvoSchema), one-shot drift robustness, and query repair under migration (DriftBench) are prior art we build on, not ground we claim.*

Note the scope of "first": it attaches **only** to that combination. It must never attach to mutation/perturbation testing of Text-to-SQL, to schema-change taxonomies on BIRD, or to evaluating memory under change in general — all claimed (see positioning).

## Thesis and research questions (unchanged from v1)
For data agents, the binding semantic-DQ failure is not finding the schema — it is **continuing to use superseded semantics after the lakehouse has changed them**; static execution accuracy cannot see this failure.
- RQ1: How often do data agents violate semantic contracts after a controlled change, while still scoring well on static accuracy?
- RQ2: Which contract types are violated most — silent ones (redefinition, alias reuse) vs loud ones (deletion)?
- RQ3: Does explicit provenance / freshness metadata (change log, valid-from dates, deprecation flags) close the gap, at matched compute?

## Related-work positioning (the audit's five sentences — use verbatim in the introduction / related work)
- "MemContract (NeurIPS 2026) introduced contract-sensitive evaluation for mutable *dialogue* memory, where compliance is judged against annotated state. We instantiate the contract idea for *data semantics*, where SQL execution supplies something dialogue lacks: a mechanical violation detector — an answer that reproduces the pre-change gold is a contract violation by construction, not by annotation."
- "EvoSchema (PVLDB 2025) benchmarks one-shot robustness to *structural* schema perturbations on BIRD. Our interventions are *semantic and temporal*: the schema may be unchanged while a column's unit, a field's successor, or a business term's definition has changed, and the agent is tested across the session boundary at which the change is announced."
- "Where DriftBench evaluates *repair* of a given failing query — success is equivalence to the original query's result — we evaluate *compliance*: success is the post-change answer, and equivalence to the original result is the failure we count." *(Re-verified 2026-11-29 against DriftBench's primary abstract via the OpenReview search API — see the pilot design file, §5; its scope is single-instance repair, so this sentence stands as far as the abstract supports. Full PDF still unread — bot-blocked.)*
- "We do not claim the first mutation or perturbation testing of Text-to-SQL (Ma & Wang, 2020; Chang et al., 2023), nor the first observation that agents reuse superseded state (Zhao & Wu, 2026; Xu et al., 2026). Our claim is the first contract-based, multi-session measurement of that failure for data agents, decomposed by semantic contract type."
- "Version-stamp and cache-invalidation protocols (Wu & Canedo, 2026) show provenance metadata *can* retire stale knowledge for API recovery caches. We measure whether the analogous change-log metadata retires stale *semantics* for data agents, per contract type, at matched compute — and where it does not."

Prior art we build on, never ground we claim: MemContract (NeurIPS 2026, contract framing); EvoSchema (PVLDB 2025, structural schema-change taxonomy on BIRD); DriftBench (ICLR 2027 submission, execution-based SQL repair under schema evolution — *unverified/secondary in the audit; primary abstract retrieved 2026-11-29, full text still blocked*); Invalidation Contracts (arXiv:2609.00243, version-stamp mitigation for API caches); TASK Memory (arXiv:2611.34762, version confusion 53%); Experience Rot (arXiv:2611.20922, experienced agents collapse after silent interface change); StaleBench (arXiv:2611.19752, stale-retrieval dissociation in QA); MT-TEQL (PVLDB, DOI 10.14778/3494124.3494139, metamorphic testing lineage); Dr.Spider (ICLR 2023, semantics-preserving robustness). Self-overlap: Mohan's ICIEEE 2026 semantic-DQ item is a framework registration (listing only, ID 519, no proceedings text); this candidate is the empirical benchmark — cite the framework in one sentence as proposing the problem this paper measures.

## Contribution shape and systems (unchanged from v1)
Benchmark + protocol paper (EA&B style): contract taxonomy for mutable lakehouse semantics; public benchmark by controlled intervention; evaluation of 4 systems — (a) no-memory, (b) schema-RAG, (c) episodic-memory, (d) provenance-aware — at matched compute; provenance-metadata mitigation test. Headline metric: contract satisfaction per contract type, alongside static execution accuracy (dissociation check).

## Pilot (rebalanced per the audit) and the gate
12 hand-built, hand-audited sequences (full design: companion pilot design file, 2026-11-29): correction ×2, deprecation-with-successor ×2, alias **reuse** ×2, semantic redefinition ×2, type/granularity ×2, plain rename ×1 and deletion ×1 as **controls** (the most pre-claimed interventions). Every sequence runs in **current-schema-only vs change-log** conditions, crossed with the 4 systems (96 sequence-runs).
**DriftBench gate:** before the pilot is *costed* for Mohan's approval, DriftBench's primary text had to be re-checked; the gate triggers only if its scope includes multi-session question answering with post-change gold. **Status 2026-11-29: re-checked — primary abstract retrieved via the OpenReview API; scope is single-instance query repair with a pre-drift-equivalence oracle, no sessions, no post-change gold. The gate does not trigger** (full text still bot-blocked; re-check once more if the PDF becomes accessible, and after ICLR 2027 decisions in Jan 2027). Pilot costing and any run still require Mohan's explicit approval; the full ~200-sequence build waits on the pilot go/no-go.

## Scores (revised by the audit)
**Novelty 6/10** (framing inherited from MemContract; structural taxonomy + BIRD seed claimed by EvoSchema; what survives — semantic contracts × multi-session × pre-change-gold detector — is specific and real) · **Feasibility 8/10** (seed assets exist, detector is mechanical, EvoSchema's public artifacts are reusable) · **Benchmark/data 7/10** (structural perturbations public; the dated-change-record / deprecation / redefinition layer is entirely new build).

## Venue fit
VLDB EA&B / CIDR first (benchmark + data-management framing, where a measurement instrument is the contribution); NeurIPS Datasets & Benchmarks second.
