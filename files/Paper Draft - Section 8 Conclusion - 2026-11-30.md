# Paper Draft — Section 8: Conclusion

**Paper:** *After the Correction: Contract-Sensitive Evaluation of Semantic Data Quality for Data Agents* — Mogana Kumaran Sivaraman, Independent Researcher, San Francisco, CA, USA.
**Status:** Draft, 2026-11-30. No claims wider than the claim-scope table in *Paper Draft — Outline and Citation Map — 2026-11-30*.

---

## 8. Conclusion

We built the first multi-session, contract-based evaluation of data agents under semantic change — correction, deprecation-with-successor, alias reuse, and redefinition — in which violations are detected mechanically, by execution against pre- and post-change golds. The evaluation localises a failure that static accuracy cannot see. When current documentation is in context, agents comply; when semantics reach the agent only through memory carried across the change, silent changes are violated at 0.910, announced changes protect exactly the carriers that can retain the announcement, and an agent with stale memory violates more than twice as often as an agent with no memory at all — while answering unchanged questions at 87.7% in the same runs. The failure is freshness, not comprehension, with one scoped exception: at small model scale, alias reuse resists even refreshed documentation.

For platform builders, the mitigations separate cleanly. Ingest the change into the stores the agent reads — that works, completely, on both frozen carriers measured. Expire the definition entry alone — that does not, because the artefacts derived from the definition, the worked examples above all, continue to teach the superseded semantics; invalidation that reaches this failure must be transitive over derived artefacts, a property standard in build and data systems, present in agent memory only at the level of facts, and unimplemented for the derived semantic artefacts through which memory actually acts. Surface provenance as an adjunct to both, not a substitute for either.

The benchmark, its audit pipeline, and its traces are the artifact this paper leaves behind (Appendix A): 220 audited sequences over the BIRD development databases, with a violation detector that needs no judge. The open work is equally concrete — the data-visible and control strata at full scale, the expert realism rating and the real-derived subset, and a second frontier-scale model family — and the design is built so that each of those is an extension of the corpus rather than a new instrument. Semantics in production data platforms will keep changing after agents have learned them. The question this paper prices is whether what the agent remembers is still true; for the carriers and defaults measured here, after the correction, it usually is not — unless someone writes the correction into the memory itself.
