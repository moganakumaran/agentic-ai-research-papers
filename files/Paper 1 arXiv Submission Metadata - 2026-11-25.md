# Paper #1 — arXiv Submission Metadata

Prepared 2026-11-25. Every field below was extracted from the current named manuscript,
`Paper 1 Manuscript Draft - Named (arXiv).md` (post-fix state, 2026-11-25) — copy-paste as-is
except where a field is explicitly marked as a recommendation or TO UPDATE.

## Title

Episodic Failure Memory Does Not Help Text-to-SQL Agents: A Compute-Fair, Corrected-Label Evaluation on BIRD

## Author

Mogana Kumaran Sivaraman
Affiliation (as printed in the paper): Independent Researcher, San Francisco, CA, USA

## Abstract (verbatim from the manuscript; 619 words)

Episodic memory of past failures is widely assumed to help LLM agents, and memory mechanisms are a standard component of agent architectures. We test that assumption for Text-to-SQL agents over relational databases. We use the evaluation conditions the claim actually requires: a protocol frozen before any run, paired comparisons under an attempt-matched protocol with complete token accounting, and scoring against both original benchmark labels and independently audited corrected labels. On a purpose-built split of 100 recurring-failure task pairs from BIRD, episodic memory does not improve pass@1 over a no-memory baseline. The memory tested is similarity-retrieved raw episodic traces of the agent's own execution-verified, self-accepted repairs, in two variants of one retrieval design. The similarity backend (an embedding model, with a hashed term-frequency fallback) was not logged per run (§7). The failure-fingerprinted variant, whose fingerprint fast-path fired in only 9 of 400 Session-2 trajectories, scores −1.8 points (95% CI −5.7…+2.1). The generic variant scores −4.6 points (−9.5…0.0). Both cost equal or greater tokens than the baseline. The null replicates exactly (0.0 points, −4.6…+4.6) on an open-weight model, whose memory store was thin (acquisition rate 0.132; §5.5), and holds at pass^k for k = 2 and 4, at the resolution four runs per task afford. Under a purpose-built drift split (60 tasks, 55% silent semantic drift), nine tasks are semantically defective as posed and are excluded from the primary drift analysis, leaving 51 tasks (24 silent; Amendment A16). Memory frozen before the drift is neutral on silent drift at this precision (point estimate 0.0 on original labels, −6.3…+5.2, on the 24 clean silent tasks; +1.0 on the corrected view). That frozen memory is the hypothesized stale-memory hazard. A paired control on identical tasks puts the drift effect itself at −11.3 points on original labels (−19.6…−3.9) and −7.4 points on corrected labels (−17.7…+2.5), the corrected view scored against drift-adjusted SQL-only corrected golds. The original-label interval excludes zero at n = 51; the corrected view does not. On all 60 tasks the effects are −8.3 points on original labels and −5.8 points on corrected labels, neither significant. The study's one positive arm is diagnostic rather than decisive. Generate-and-select beats no-memory by +9.8 points on original labels but by a non-significant +8.2 points (95% CI −1.0…+18.4) on corrected labels, while running 17% over its nominal token budget. The two contrasts use different task sets (97 vs 49 tasks); on the 49 corrected-label tasks alone, the original-label margin is +10.2, so the attenuation is a label effect on identical tasks, not a subset effect. An earlier draft reported the corrected margin as exactly 0.0; that figure used corrected golds from a file that also revises the questions the agents never saw, and is withdrawn under Amendment A16 (§7). The corrected view still does not support the win — it is non-significant, and against the verifier-matched baseline the advantage is only +1.3 points (+1.5 corrected; §5.2), because generate-and-select bypasses the self-verifier the other arms use. Under a strictly enforced cap in the replication, the same arm is null on original labels as well. A post-hoc verifier ablation (Amendment A14, extended by the A15 store transplant) adds a further caution: the base agent's self-verifier is a net harm (−8.5 to −9.8 points), and the memory null persists without it, including when the verifier-off agent is given a full-size transplanted memory store (§5.6). We release the evaluation design, the drift split construction, and a strict no-gold memory-acquisition methodology (56.5% acquisition rate) as reusable artifacts. Our conclusion is narrow and, we argue, useful. On this substrate, under attempt-matched comparison, episodic failure memory of the form we test is not where the gains are. Evaluations that do not control labels and tokens cannot be trusted to say where they are.

## Categories (recommendations)

- **Primary: cs.DB (Databases)** — *Recommendation.* The paper's contribution is an evaluation of Text-to-SQL agents over relational databases (BIRD), including benchmark-label quality and schema drift; its natural readership and the PVLDB venue both sit in databases.
- **Cross-list: cs.AI (Artificial Intelligence)** — *Recommendation.* The subject under test is an LLM-agent architecture component (episodic failure memory), and the negative result speaks to agent design generally.
- **Cross-list: cs.CL (Computation and Language)** — *Recommendation.* Text-to-SQL is a core semantic-parsing / NLP task, and the corrected-label findings bear directly on NLP benchmark practice.

## Comments field (final — page count confirmed 2026-11-26)

> 24 pages. Study artifacts — frozen protocol and amendments, splits, run traces, harness and analysis code, and the full prompt set — are released at https://github.com/moganakumaran/failure-memory-text-to-sql

(Page count updated 2026-11-28 to the v2 build's count: the v2 named PDF, rebuilt 2026-11-28 with Figures 1 and 2 embedded, is 24 pages. The earlier 22-page count belonged to the figure-less build.)

## License (recommendation)

**arXiv non-exclusive license to distribute** — *Recommendation.* It is the least restrictive option arXiv offers, grants arXiv only distribution rights, and is compatible with later publication in PVLDB.

## Submission notes

1. **New submission vs replacement — check first.** Log in to arXiv and open "your submissions" / the article's page: whether the 2026-11-23 attempt actually posted decides this. If it posted, submit the rebuilt PDF as a **replacement (new version)** of that arXiv ID; if it never posted, this is a **new submission**.
2. **Endorsement may be triggered.** A first-time submission to a category can require endorsement by an established arXiv author in that category. A draft endorsement-request message is already in the goal files (`arXiv Endorsement Request - Draft Message.md`).
3. **Submit the rebuilt PDF.** The Markdown manuscript is the source of truth. The named PDF was rebuilt from the final manuscript on 2026-11-28 (24 pages, all fix rounds included, Figures 1 and 2 embedded) and is the upload file; the Comments page count above is confirmed against it.
4. **⚠ Abstract length.** The verbatim abstract above is 4,047 characters; arXiv's submission form caps the abstract field at 1,920 characters. A shortened abstract (same claims, compressed) will be needed for the form itself — the full text above is the manuscript's abstract, kept verbatim here for the record.
5. **Title form.** Use the title exactly as above for arXiv — the `[Experiment, Analysis & Benchmark]` suffix belongs only to the PVLDB version, not the arXiv one.

## Compressed abstract for the arXiv form — FINAL (approved by Mohan, 2026-11-25)

Drafted 2026-11-25 for the arXiv submission form's abstract field (cap 1,920 characters including spaces) and approved by Mohan the same day, including his addition of the corrected-label memory figure (−0.5) from §5.2 — the one claim below sourced to the paper body rather than the full abstract. Every other claim and number is taken from the full abstract above — nothing new, nothing strengthened. The manuscript's own abstract is unchanged; this is only for the form field.

**Character count: 1906 characters including spaces** (measured programmatically; 285 words). Updated 2026-11-28: the generate-and-select sentence was split at the verifier-matched clause to match the manuscript abstract's v2 sentence split; no claim or number changed.

```
Episodic memory of past failures is widely assumed to help LLM agents. We test that assumption for Text-to-SQL agents over relational databases, under the conditions the claim requires: a protocol frozen before any run, paired comparisons under an attempt-matched protocol with complete token accounting, and scoring against both original benchmark labels and independently audited corrected labels. On a purpose-built split of 100 recurring-failure task pairs from BIRD, episodic memory does not improve pass@1 over a no-memory baseline. The failure-fingerprinted variant scores −1.8 points (95% CI −5.7…+2.1) and the generic variant −4.6 points (−9.5…0.0) on original labels; on corrected labels the fingerprinted variant scores −0.5 points (−5.6…+4.6). Both cost equal or greater tokens than the baseline. The null replicates exactly (0.0 points, −4.6…+4.6) on an open-weight model and holds at pass^k for k = 2 and 4. On a drift split (51 clean tasks, nine semantically defective tasks excluded), memory frozen before the drift is neutral on silent drift at this precision (0.0 points on original labels, −6.3…+5.2, on the 24 clean silent tasks; +1.0 on corrected labels), while the drift effect itself is −11.3 points on original labels (−19.6…−3.9) and −7.4 on corrected labels (−17.7…+2.5). The one positive arm is diagnostic rather than decisive: generate-and-select beats no-memory by +9.8 points on original labels but by a non-significant +8.2 points (−1.0…+18.4) on corrected labels. Against the verifier-matched baseline its advantage is only +1.3 points (+1.5 corrected), because generate-and-select bypasses the self-verifier the other arms use. Our conclusion is narrow: on this substrate, under attempt-matched comparison, episodic failure memory of the form we test is not where the gains are, and evaluations that do not control labels and tokens cannot be trusted to say where they are.
```

### Claims cross-check (draft → full-abstract source)

| Draft claim / number | Full-abstract sentence it comes from |
|---|---|
| "Episodic memory of past failures is widely assumed to help LLM agents." | "Episodic memory of past failures is widely assumed to help LLM agents, and memory mechanisms are a standard component of agent architectures." |
| "We test that assumption for Text-to-SQL agents over relational databases" | "We test that assumption for Text-to-SQL agents over relational databases." |
| Protocol frozen before any run; paired attempt-matched comparisons; complete token accounting; original + independently audited corrected labels | "We use the evaluation conditions the claim actually requires: a protocol frozen before any run, paired comparisons under an attempt-matched protocol with complete token accounting, and scoring against both original benchmark labels and independently audited corrected labels." |
| "On a purpose-built split of 100 recurring-failure task pairs from BIRD, episodic memory does not improve pass@1 over a no-memory baseline." | Verbatim: "On a purpose-built split of 100 recurring-failure task pairs from BIRD, episodic memory does not improve pass@1 over a no-memory baseline." (Note: the full abstract states this null for the evaluation as designed — scored under both label views — without printing a separate corrected-label figure for the memory arms; the final version adds the fingerprinted variant's corrected-label figure from §5.2 at Mohan's direction — see the next rows.) |
| Fingerprinted variant −1.8 points (95% CI −5.7…+2.1) | "The failure-fingerprinted variant, whose fingerprint fast-path fired in only 9 of 400 Session-2 trajectories, scores −1.8 points (95% CI −5.7…+2.1)." |
| Generic variant −4.6 points (−9.5…0.0) | "The generic variant scores −4.6 points (−9.5…0.0)." |
| Fingerprinted variant on corrected labels: −0.5 points (−5.6…+4.6) | Paper §5.2 (Amendment A16 SQL-only corrected contrast, A1−A0 on the 49 tasks). Added at Mohan's direction 2026-11-25 — the one claim in this compressed abstract sourced to the paper body rather than the full abstract. |
| "both cost equal or greater tokens than the baseline" | "Both cost equal or greater tokens than the baseline." |
| Replication: exactly 0.0 points (−4.6…+4.6) on an open-weight model | "The null replicates exactly (0.0 points, −4.6…+4.6) on an open-weight model…" |
| Null holds at pass^k for k = 2 and 4 | "…and holds at pass^k for k = 2 and 4, at the resolution four runs per task afford." |
| Drift split: nine defective tasks excluded, 51 tasks remain | "…nine tasks are semantically defective as posed and are excluded from the primary drift analysis, leaving 51 tasks (24 silent; Amendment A16)." |
| Frozen memory neutral on silent drift: 0.0 original (−6.3…+5.2) on the 24 clean silent tasks; +1.0 corrected | "Memory frozen before the drift is neutral on silent drift at this precision (point estimate 0.0 on original labels, −6.3…+5.2, on the 24 clean silent tasks; +1.0 on the corrected view)." |
| Drift effect itself: −11.3 original (−19.6…−3.9); −7.4 corrected (−17.7…+2.5) | "A paired control on identical tasks puts the drift effect itself at −11.3 points on original labels (−19.6…−3.9) and −7.4 points on corrected labels (−17.7…+2.5)…" |
| Generate-and-select "diagnostic rather than decisive"; +9.8 on original labels | "The study's one positive arm is diagnostic rather than decisive. Generate-and-select beats no-memory by +9.8 points on original labels…" |
| Generate-and-select +8.2, non-significant (−1.0…+18.4), on corrected labels | "…but by a non-significant +8.2 points (95% CI −1.0…+18.4) on corrected labels…" |
| Verifier-matched advantage only +1.3 (+1.5 corrected), because it bypasses the self-verifier | "…against the verifier-matched baseline the advantage is only +1.3 points (+1.5 corrected; §5.2), because generate-and-select bypasses the self-verifier the other arms use." |
| Takeaway: memory of this form "is not where the gains are"; evaluations not controlling labels and tokens "cannot be trusted" | "Our conclusion is narrow and, we argue, useful. On this substrate, under attempt-matched comparison, episodic failure memory of the form we test is not where the gains are. Evaluations that do not control labels and tokens cannot be trusted to say where they are." |

Cut for length (all in the full abstract, none load-bearing for the form field): the memory-form description (similarity-retrieved raw traces; fingerprint fast-path 9/400; unlogged backend), the replication store's thinness (acquisition rate 0.132), the all-60-task drift figures, generate-and-select's 17% token-budget overrun and the 97-vs-49 task-set explanation, the withdrawn "exactly 0.0" history, the verifier net-harm ablation (−8.5 to −9.8 points), and the artifact-release sentence (56.5% acquisition rate).
