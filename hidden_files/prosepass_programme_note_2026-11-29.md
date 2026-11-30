# Prose-naturalness pass — programme note (2026-11-29)

Approved by Mohan 2026-11-29. Trigger: Turnitin AI-detection report (29% flagged) run at Chungbuk National University on the first Word doc (old title, pre-second-review text), submission ID trn:oid:::3117:662364894, report PDF at `~/workspace/user/files/Paper_1_Manuscript_Draft_-_AI.pdf`. Flagged-word map (~2,708 words) was extracted from the report highlights with PyMuPDF during the analysis step.

## Method and integrity

- Targeted only flagged passages still present in the current masters, plus the same pattern in the same sections. Already-rewritten passages (§3.2 recurrence, §3.4 clarification, old §5.7) untouched.
- Rhythm revision only: sentence splits, varied openings, short plain sentences, formulaic transitions removed. No synonym-swapping of technical terms; no em dashes added (MD count fell 44 → 36).
- Per-passage check: the multiset of numeral-bearing tokens (edge-stripped digit tokens) is identical old vs new for every pair; spelled-number word counts also compared (no warnings). Whole-document numeral-token multisets identical before/after in the named MD, both arXiv .src tex builds, and the PVLDB main.tex.
- Compressed arXiv abstract (1,904 chars) unchanged, per standing approval.
- PVLDB tex: 50 pairs in the tex's own compressed wording; net word delta +3; rebuild verified 12 pp, references begin p. 11, 0 errors.

## Prose statistics (arXiv named MD, baseline script)

| measure | before | after |
|---|---|---|
| words | 12,054 | 12,096 |
| em dashes | 44 (3.65/1,000) | 36 (2.98/1,000) |
| sentences | 529 | 559 |
| mean length | 22.2 | 21.1 |
| median | 19 | 18 |
| SD | 14.7 | 14.1 |
| sentences >40 words | 52 (9.8%) | 46 (8.2%) |


Honest note: SD ticked down slightly; the variation gain is in sentence count, the short/long mix, and varied openings. No re-scan score is promised or implied.

## MD change log (51 pairs; applied identically to all 6 MD copies)

### MD pair 0
- OLD: The two contrasts use different task sets (97 vs 49 tasks).
- NEW: The two contrasts rest on different task sets, 97 tasks against 49.

### MD pair 1
- OLD: It is non-significant, and against the verifier-matched baseline the advantage is only +1.3 points (+1.5 corrected; §5.2), because generate-and-select bypasses the self-verifier the other arms use.
- NEW: Against the verifier-matched baseline the advantage shrinks to +1.3 points (+1.5 corrected; §5.2), and it is non-significant, because generate-and-select bypasses the self-verifier the other arms use.

### MD pair 2
- OLD: Under a strictly enforced cap in the replication, the same arm is null on original labels as well.
- NEW: Nor does the replication rescue it: under a strictly enforced cap, the same arm is null on original labels as well.

### MD pair 3
- OLD: On this substrate, under attempt-matched comparison, episodic failure memory of the form we test is not where the gains are.
- NEW: So, on this substrate and under attempt-matched comparison, the gains are not in episodic failure memory of the form we test.

### MD pair 4
- OLD: Long-term episodic stores, reflection buffers, and failure libraries are built into most serious agent stacks, and the intuition behind them is appealing: an agent that has seen a failure before should not repeat it. For data agents — systems that answer questions by generating and executing SQL over enterprise schemas — the intuition seems especially strong, because failures recur: the same schema quirks, value formats, and join traps appear across questions on the same database.
- NEW: Most serious agent stacks now ship with some form of it: long-term episodic stores, reflection buffers, failure libraries. The intuition is appealing. An agent that has seen a failure before should not repeat it. For data agents, systems that answer questions by generating and executing SQL over enterprise schemas, the intuition seems especially strong, because failures recur: the same schema quirks, value formats, and join traps appear across questions on the same database.

### MD pair 5
- OLD: The highest BIRD execution accuracy reported by a multi-agent Text-to-SQL system at its time, CHASE-SQL (73.01% dev, 73.0% test), is a generate-and-select method whose gains come at explicitly higher test-time compute; it says nothing about memory.
- NEW: CHASE-SQL, the multi-agent Text-to-SQL system with the highest BIRD execution accuracy reported at its time (73.01% dev, 73.0% test), is a generate-and-select method. Its gains come at explicitly higher test-time compute, and it says nothing about memory.

### MD pair 6
- OLD: General-domain agent research offers a cautionary signal.
- NEW: Signals from general-domain agent research are cautionary.

### MD pair 7
- OLD: Meanwhile the labels themselves are suspect. A recent audit of BIRD and Spider 2.0 reported a 52.8% annotation error rate on the BIRD Mini-Dev subset it audited, with leaderboard rank shifts of up to nine places after correction.
- NEW: The labels are suspect too. A recent audit of BIRD and Spider 2.0 put the annotation error rate at 52.8% on the BIRD Mini-Dev subset it audited, with leaderboard rank shifts of up to nine places after correction.

### MD pair 8
- OLD: Sixty execution-verified drifted database variants (55% silent semantic drift), a same-task undrifted control, and a frozen pre-drift memory arm let us measure both the drift effect and negative transfer directly.
- NEW: We built sixty execution-verified drifted database variants (55% silent semantic drift), added a same-task undrifted control, and froze a pre-drift memory arm. Together these let us measure the drift effect directly, and negative transfer with it.

### MD pair 9
- OLD: Memory episodes are acquired only from agent-discovered, execution-verified remediations (gold SQL never touches the store) with the acquisition rate (56.5%) reported as a headline statistic, so a null result cannot be dismissed as an empty store.
- NEW: Memory episodes are acquired only from agent-discovered, execution-verified remediations; gold SQL never touches the store. We report the acquisition rate (56.5%) as a headline statistic, so nobody can dismiss a null result as an empty store.

### MD pair 10
- OLD: BIRD (Li et al., NeurIPS 2023 Datasets & Benchmarks) is the standard large-scale Text-to-SQL benchmark: 12,751 question–SQL pairs over 95 databases, where GPT-4 reached 54.89% execution accuracy against 92.96% human performance. Spider 2.0 (Lei et al., ICLR 2025) moves to enterprise workflows, where a leading agent scored 17.0% (arXiv v1) to 21.3% (ICLR 2025 version) — a reminder that version matters when quoting results. Jin et al. audited both benchmarks and reported an annotation error rate of 52.8% on the BIRD Mini-Dev subset they audited, with corrected-label rank shifts of −9 to +9 places; their released corrections cover 498 BIRD Dev tasks, which is the set our corrected-label view uses (§3.1).
- NEW: BIRD (Li et al., NeurIPS 2023 Datasets & Benchmarks) is the standard large-scale Text-to-SQL benchmark: 12,751 question–SQL pairs over 95 databases. On it, GPT-4 reached 54.89% execution accuracy; human performance is 92.96%. Spider 2.0 (Lei et al., ICLR 2025) moves to enterprise workflows, where a leading agent scored 17.0% (arXiv v1) to 21.3% (ICLR 2025 version). Version matters when quoting results. Jin et al. audited both benchmarks. They reported an annotation error rate of 52.8% on the BIRD Mini-Dev subset they audited, with corrected-label rank shifts of −9 to +9 places, and their released corrections cover 498 BIRD Dev tasks, the set our corrected-label view uses (§3.1).

### MD pair 11
- OLD: DIN-SQL (NeurIPS 2023) reaches 50.72% dev with a single model under decomposed prompting — a reminder that decomposition gains are not inherently multi-agent.
- NEW: DIN-SQL (NeurIPS 2023) reaches 50.72% dev with a single model under decomposed prompting. Decomposition gains, in other words, are not inherently multi-agent.

### MD pair 12
- OLD: The canonical memory mechanisms are general-domain. Reflexion stores verbal self-reflections in an episodic buffer and reuses them across trials; ExpeL pools raw trajectories and distils cross-task insights for recall at inference; Generative Agents maintain a memory stream with reflection synthesis; MemGPT (Packer et al., 2023) popularized tiered, OS-style memory. None of these was evaluated on Text-to-SQL or any data-agent task. Evidence that memory helps is mixed even in general domains: Zhang et al. show that
- NEW: The canonical memory mechanisms come from the general domain, not from data work. Reflexion stores verbal self-reflections in an episodic buffer and reuses them across trials. ExpeL pools raw trajectories and distils cross-task insights for recall at inference. Generative Agents maintain a memory stream with reflection synthesis, and MemGPT (Packer et al., 2023) popularized tiered, OS-style memory. None of these was evaluated on Text-to-SQL, or on any data-agent task. Even in general domains the evidence that memory helps is mixed: Zhang et al. show that

### MD pair 13
- OLD: Our A1/A2 arms implement one form of the episodic family: verbatim replay of raw traces of the agent's own execution-verified, self-accepted repairs, with no LLM consolidation and no distillation into lessons.
- NEW: Our A1/A2 arms implement one form of the episodic family. They replay raw traces verbatim: the agent's own execution-verified, self-accepted repairs, with no LLM consolidation and no distillation into lessons.

### MD pair 14
- OLD: The deployment-realistic cell is that conjunction, and a gap analysis of it (two scoped passes over arXiv and major venues, November 2026) found no study in it.
- NEW: That conjunction is the deployment-realistic cell. A gap analysis of it, two scoped passes over arXiv and major venues in November 2026, found no study in it.

### MD pair 15
- OLD: A6 validated the adjustment by execution, but it never compared drifted against original results task by task, and direct execution now shows the construction is not uniformly valid: 9 of the 60 tasks are semantically defective as posed (Amendment A16). Seven unit-change tasks scaled an ID or join-key column on one side of a join only, severing it. The drifted golds of q1025, q1030, q1032, q846, q847, and q1157 return empty, and q862's intended count of 12 collapses to 0. Two category merges removed the category the question explicitly targets (q1471 asks the EUR:CZK ratio after EUR was merged into CZK; q98 asks about weekly issuance after the weekly category was merged away).
- NEW: A6 validated the adjustment by execution. What it never did was compare drifted against original results task by task, and direct execution now shows the construction is not uniformly valid: 9 of the 60 tasks are semantically defective as posed (Amendment A16). Seven unit-change tasks scaled an ID or join-key column on one side of a join only, severing it; the drifted golds of q1025, q1030, q1032, q846, q847, and q1157 return empty, and q862's intended count of 12 collapses to 0. Two category merges removed the very category the question targets. In q1471 the question asks the EUR:CZK ratio after EUR was merged into CZK; in q98 it asks about weekly issuance after the weekly category was merged away.

### MD pair 16
- OLD: The adjustment is not optional. Unadjusted corrected golds do not execute at all on renamed schemas (22 of the 23 rename tasks), so an unadjusted corrected view under drift is mechanically broken rather than merely approximate.
- NEW: None of this adjustment is optional. On renamed schemas, unadjusted corrected golds do not execute at all (22 of the 23 rename tasks), so an unadjusted corrected view under drift is mechanically broken rather than merely approximate.

### MD pair 17
- OLD: The drift rescoring in this version executes predictions and golds with a 90-second limit (Amendment A16): the 15-second limit A6 used does not reproduce A6's own published drift contrasts on this machine, slow card_games queries that take ~28 seconds and match the adjusted gold time out at 15 seconds, while the 90-second limit reproduces all 19 published drift contrasts digit-for-digit (§7).
- NEW: The drift rescoring in this version executes predictions and golds with a 90-second limit (Amendment A16). The 15-second limit A6 used does not reproduce A6's own published drift contrasts on this machine: slow card_games queries that take ~28 seconds and match the adjusted gold time out at 15 seconds. At a 90-second limit, all 19 published drift contrasts reproduce digit-for-digit (§7).

### MD pair 18
- OLD: No LLM consolidation is applied to stored episodes.
- NEW: Stored episodes get no LLM consolidation.

### MD pair 19
- OLD: Three fallback paths complete the as-run behaviour: if no candidate executes, the first candidate is returned, marked unaccepted, with no selector call; if the selector call does not fit the remaining budget, the first executed candidate is returned; and if the budget estimator blocks every candidate call, a single capped "mercy" call is made instead (Amendment A13; §5.5). Its token budget is capped at A1's measured average tokens per task (3,506): see §5.2 for how that cap behaved as implemented, and §5.5 for the fix applied in the replication.
- NEW: Three fallback paths complete the as-run behaviour. If no candidate executes, the first candidate is returned, marked unaccepted, with no selector call. If the selector call does not fit the remaining budget, the first executed candidate is returned instead. And if the budget estimator blocks every candidate call, a single capped "mercy" call is made (Amendment A13; §5.5). Its token budget is capped at A1's measured average tokens per task (3,506). How that cap behaved as implemented is in §5.2; the fix applied in the replication is in §5.5.

### MD pair 20
- OLD: A1's mechanism with the store built on the original databases before drift (16–22 episodes per run), frozen at the drift boundary, and never updated during the drift phase.
- NEW: This is A1's mechanism, but the store is built on the original databases before drift (16–22 episodes per run), frozen at the drift boundary, and never updated during the drift phase.

### MD pair 21
- OLD: The acquisition rule is the methodological core of the study, because a memory evaluation is only meaningful if the memory could plausibly have been built in deployment.
- NEW: The acquisition rule is the methodological core of the study. A memory evaluation means little if the memory could not plausibly have been built in deployment.

### MD pair 22
- OLD: "Verified" in this paper means exactly that conjunction: the remediation executed, and the agent's own verifier accepted it. It never means checked against gold. Correctness played no part in acquisition; it was assessed only retrospectively, in the post-hoc audit reported in §7.
- NEW: "Verified" in this paper means exactly that conjunction. The remediation executed, and the agent's own verifier accepted it. It never means checked against gold; correctness played no part in acquisition and was assessed only retrospectively, in the post-hoc audit reported in §7.

### MD pair 23
- OLD: The **acquisition rate** (episodes acquired divided by failures the agent observed) is reported as a headline statistic alongside accuracy, so that a null accuracy result can be checked against the possibility that the store was simply empty. The rule is enforced in harness code, not by convention.
- NEW: We report the **acquisition rate** (episodes acquired divided by failures the agent observed) as a headline statistic alongside accuracy, so that a null accuracy result can be checked against the possibility that the store was simply empty. And the rule is enforced in harness code, not by convention.

### MD pair 24
- OLD: Failure classes were derived by blind open coding of dry-run traces (two annotators, 6/6 per-task primary-defect agreement on the local-model run; seed classes admitted only at reconciliation), then frozen before the study:
- NEW: We derived the failure classes by blind open coding of dry-run traces (two annotators, 6/6 per-task primary-defect agreement on the local-model run; seed classes admitted only at reconciliation) and froze them before the study:

### MD pair 25
- OLD: Scoring is execution accuracy under our own scorer (released as results_equal in pilot_lib.py); it is not the official BIRD evaluation script. A post-hoc parity check rescoring the stored primary-split predictions under the official BIRD evaluator (set equality over raw result tuples, duplicates collapsed) flips 62 of 1,552 arm judgments, all in one direction: the official scorer is strictly more lenient, because our multiset comparison counts duplicate rows with multiplicity. Both scorings are preserved and reported (§5.1); no headline conclusion changes under either. Predicted and gold SQL are each executed read-only against the task's database under the same 10-second limit, with result sets fetched up to 100,000 rows. A prediction that errors, times out, or is absent scores incorrect. A gold execution that errors or times out likewise makes the comparison false for every arm. The comparison first converts every cell value to its string representation. Column names are never compared; column order matters only through row position. If the gold query contains ORDER BY, the two stringified row lists must be identical in order. Otherwise they are compared as multisets (sorted row tuples), so duplicate rows count with multiplicity. There is no numeric tolerance: values must match exactly after string conversion, so 1 and 1.0 differ, and dates and timestamps compare as their stored strings. NULLs pass through the same string conversion on both sides. The full prompt set, including the verifier prompt, is released with the artifacts. Total cost of the main study was $14.91 across 3,760 trajectories (2,800 repeated-split, 960 drift). The replication cost $2.37. The post-critique control and ablation runs (Amendment A14) cost $2.81. The Amendment A15 transplant condition cost $0.55. All were inside pre-set budget caps recorded in the amendments.
- NEW: Scoring is execution accuracy under our own scorer (released as results_equal in pilot_lib.py), not the official BIRD evaluation script. We did rescore the stored primary-split predictions under the official BIRD evaluator post hoc (set equality over raw result tuples, duplicates collapsed): 62 of 1,552 arm judgments flip, all in one direction. The official scorer is strictly more lenient, because our multiset comparison counts duplicate rows with multiplicity. Both scorings are preserved and reported (§5.1); no headline conclusion changes under either. Predicted and gold SQL are each executed read-only against the task's database under the same 10-second limit, with result sets fetched up to 100,000 rows. A prediction that errors, times out, or is absent scores incorrect; so does a gold execution that errors or times out, which makes the comparison false for every arm. The comparison first converts every cell value to its string representation. Column names are never compared. Column order matters only through row position. If the gold query contains ORDER BY, the two stringified row lists must be identical in order; otherwise they are compared as multisets (sorted row tuples), so duplicate rows count with multiplicity. There is no numeric tolerance. Values must match exactly after string conversion, so 1 and 1.0 differ, and dates and timestamps compare as their stored strings. NULLs pass through the same string conversion on both sides. The full prompt set, including the verifier prompt, is released with the artifacts. Costs: the main study ran $14.91 across 3,760 trajectories (2,800 repeated-split, 960 drift); the replication cost $2.37; the post-critique control and ablation runs (Amendment A14) cost $2.81; the Amendment A15 transplant condition cost $0.55. All were inside pre-set budget caps recorded in the amendments.

### MD pair 26
- OLD: The frozen protocol's primary contrast is A1 − A0 on the repeated-failure split; all other contrasts are secondary and reported with the same paired machinery so the reader can judge multiplicity directly.
- NEW: The frozen protocol's primary contrast is A1 − A0 on the repeated-failure split. Everything else is secondary, reported with the same paired machinery so the reader can judge multiplicity directly.

### MD pair 27
- OLD: Restricting the corrected view to the 15 tasks whose golds actually changed leaves the contrast at exactly 0.0 points (−10.0…+10.0). The corrected-label null is therefore not a dilution artifact of the 34 audited-unchanged tasks.
- NEW: Restrict the corrected view to the 15 tasks whose golds actually changed and the contrast sits at exactly 0.0 points (−10.0…+10.0). So the corrected-label null is not a dilution artifact of the 34 audited-unchanged tasks.

### MD pair 28
- OLD: A1's Session-2 trajectories used a mean of 3,506 tokens against A0's 2,862 (+22%, the injected memory context) at essentially identical attempt counts (1.69 vs 1.68).
- NEW: A1's Session-2 trajectories used a mean of 3,506 tokens against A0's 2,862. That is +22%, the cost of the injected memory context, at essentially identical attempt counts (1.69 vs 1.68).

### MD pair 29
- OLD: A3 is the study's only positive arm on original labels: 0.637 pass@1, beating A0 by **+9.8 points (+4.1…+16.0)** and A1 by **+11.6 (+5.7…+18.0)**.
- NEW: On original labels, A3 is the study's only positive arm: 0.637 pass@1, beating A0 by **+9.8 points (+4.1…+16.0)** and A1 by **+11.6 (+5.7…+18.0)**.

### MD pair 30
- OLD: A3's corrected-label advantage, if anything, is larger where the gold was unchanged.
- NEW: If anything, A3's corrected-label advantage is larger where the gold was unchanged.

### MD pair 31
- OLD: A second, independent reason not to read the +9.8 as a clean selection win: A3's pipeline differs from the base agent's in more than the selection step. As run, A3 generates three candidates from one prompt each (no error feedback, no retry) and returns the selector's pick without the self-verification step A0 and A1 apply (§3.3). Section 5.6 shows the verifier is a net harm, removing it raises A0 by 8.5 points, so part of A3's advantage may be verifier avoidance rather than selection. The verifier-matched contrast bears this out: against the verifier-off no-memory baseline (Amendment A14), A3 beats A0 by only **+1.3 points (−1.8…+4.4)** on original labels and **+1.5 (−4.6…+7.1)** on corrected labels, neither significant. The replication (§5.5) adds a third leg: under a strictly enforced token cap, A3 is null on original labels too. The +9.8 therefore rests jointly on the label view, the token budget, and the verifier asymmetry; no single contrast rescues it as a method win.
- NEW: There is a second, independent reason not to read the +9.8 as a clean selection win. A3's pipeline differs from the base agent's in more than the selection step: as run, A3 generates three candidates from one prompt each (no error feedback, no retry) and returns the selector's pick without the self-verification step A0 and A1 apply (§3.3). And the verifier matters here. Section 5.6 shows it is a net harm; removing it raises A0 by 8.5 points, so part of A3's advantage may be verifier avoidance rather than selection. The verifier-matched contrast bears this out. Against the verifier-off no-memory baseline (Amendment A14), A3 beats A0 by only **+1.3 points (−1.8…+4.4)** on original labels and **+1.5 (−4.6…+7.1)** on corrected labels, neither significant. The replication (§5.5) adds a third leg: under a strictly enforced token cap, A3 is null on original labels too. So the +9.8 rests jointly on the label view, the token budget, and the verifier asymmetry. No single contrast rescues it as a method win.

### MD pair 32
- OLD: An earlier draft of this section reported the corrected-label A3 margin as exactly 0.0 points, and attributed the collapse to the label change on identical tasks.
- NEW: An earlier draft of this section reported the corrected-label A3 margin as exactly 0.0 points. It attributed the collapse to the label change on identical tasks.

### MD pair 33
- OLD: Rescoring the stored predictions against the SQL-only corrections (Amendment A16) gives +8.2 points on the same 49 tasks.
- NEW: Rescore the stored predictions against the SQL-only corrections (Amendment A16) and the margin is +8.2 points on the same 49 tasks.

### MD pair 34
- OLD: The adjusted view removes the artifact.
- NEW: The adjusted view removes that artifact.

### MD pair 35
- OLD: On all 60 tasks the arm contrasts are −4.6 (A1−A0), −1.7 (A4−A0), and +2.9 (A4−A1) on both label views.
- NEW: The picture on all 60 tasks: arm contrasts of −4.6 (A1−A0), −1.7 (A4−A0), and +2.9 (A4−A1), on both label views.

### MD pair 36
- OLD: The A4−A1 row is descriptive, not an isolation of staleness.
- NEW: Read the A4−A1 row as descriptive, not as an isolation of staleness.

### MD pair 37
- OLD: Stale memory (A4) is within ±2 points of no-memory overall on both label views. It is **exactly 0.0 on the 24 clean silent-drift tasks** on original labels (−6.3…+5.2), and +1.0 points (−5.2…+7.3) on the corrected view.
- NEW: Stale memory (A4) sits within ±2 points of no-memory overall, on both label views. On the 24 clean silent-drift tasks it is **exactly 0.0** on original labels (−6.3…+5.2), and +1.0 points (−5.2…+7.3) on the corrected view.

### MD pair 38
- OLD: The discarded run is preserved in the artifacts.
- NEW: We preserved the discarded run in the artifacts.

### MD pair 39
- OLD: The headline result is a second, independent null for failure memory: A0 and A1 both score **0.583 pass@1**, a paired difference of **exactly 0.0 points (95% CI −4.6…+4.6)** on the 97 primary tasks. A3 is also null in the replication (+0.8 vs A0, −6.4…+8.3). On corrected labels (49 tasks), A1−A0 is +3.6 points (0.0…+8.7) — the interval touches zero and is not a significant effect — and A3−A0 is +2.6 (−6.1…+11.2).
- NEW: The headline result is a second, independent null for failure memory. A0 and A1 both score **0.583 pass@1**: a paired difference of **exactly 0.0 points (95% CI −4.6…+4.6)** on the 97 primary tasks. A3 is also null in the replication (+0.8 vs A0, −6.4…+8.3). On corrected labels (49 tasks), A1−A0 is +3.6 points (0.0…+8.7), an interval that touches zero and is not a significant effect, and A3−A0 is +2.6 (−6.1…+11.2).

### MD pair 40
- OLD: Taken together: the failure-memory null now spans two models, two token regimes (A1 at 3,506 vs 1,614 mean tokens under each model's own tokenizer; the counts are per-model context costs, not doses of a common quantity), and two very different acquisition rates. Model identity moves the baseline level (Qwen's no-memory 0.583 vs mini's 0.539) but does not move the memory contrast.
- NEW: Taken together, the failure-memory null now spans two models, two token regimes (A1 at 3,506 vs 1,614 mean tokens under each model's own tokenizer; the counts are per-model context costs, not doses of a common quantity), and two very different acquisition rates. Model identity moves the baseline level (Qwen's no-memory 0.583 vs mini's 0.539). It does not move the memory contrast.

### MD pair 41
- OLD: The base agent's self-verifier could in principle absorb exactly the corrections memory would supply, making the memory null an artifact of agent design. An ablation under Amendment A14 answers this directly, and the answer has two parts. The ablation covers arms A0/A1 on the repeated split with the verifier disabled (executed SQL accepted immediately), 4 runs, 1,600 trajectories.
- NEW: The base agent's self-verifier could in principle absorb exactly the corrections memory would supply. If it did, the memory null would be an artifact of agent design. An ablation under Amendment A14 answers this directly, and the answer has two parts. It covers arms A0/A1 on the repeated split with the verifier disabled (executed SQL accepted immediately), 4 runs, 1,600 trajectories.

### MD pair 42
- OLD: First, the verifier is not a hidden helper; it is a **net harm**.
- NEW: First: the verifier is not a hidden helper. It is a **net harm**.

### MD pair 43
- OLD: The well-stocked store does not beat the thin one, and neither beats no memory.
- NEW: The well-stocked store does not beat the thin one. Neither beats no memory.

### MD pair 44
- OLD: The coupling itself remains a design finding. Memory acquisition that depends on verifier signals inherits the verifier's failure modes. Here, the store was stocked by a component that is itself net-harmful.
- NEW: The coupling itself remains a design finding: memory acquisition that depends on verifier signals inherits the verifier's failure modes. Here, the store was stocked by a component that is itself net-harmful.

### MD pair 45
- OLD: Within the similarity band studied (all pairs structurally similar, distances 0.086–0.307), the null does not vary with pair distance, so "the pairs were not similar enough" is not supported as an explanation inside this band; the near-duplicate regime below distance 0.10 was excluded by design and remains untested (§7). Candidate mechanisms our data suggests but does not adjudicate — retrieved episodes acting as distractors (+22% tokens for no gain), Session-2 failures dominated by classes memory cannot fix (e.g., F7 answer-shape errors) — are listed as hypotheses.
- NEW: Within the similarity band studied (all pairs structurally similar, distances 0.086–0.307), the null does not vary with pair distance. So "the pairs were not similar enough" is not supported as an explanation inside this band; the near-duplicate regime below distance 0.10 was excluded by design and remains untested (§7). Our data suggests candidate mechanisms but does not adjudicate them: retrieved episodes acting as distractors (+22% tokens for no gain), or Session-2 failures dominated by classes memory cannot fix (e.g., F7 answer-shape errors). We list them as hypotheses.

### MD pair 46
- OLD: One contrast is sensitive to executor wall-clock timeouts under load: the SQL-only A3−A0 margin turns on a single task (q356, card_games), whose gold and predictions take ~0.1 s of CPU but were interrupted by the 10-second wall-clock deadline during a loaded rescoring run, moving the margin from +8.2 to +6.1 in that run. The reported +8.2 is the value the harness executor reproduces whenever executions complete; the margin's interval already spans zero, and this fragility is an additional reason not to over-read it.
- NEW: One contrast is sensitive to executor wall-clock timeouts under load. The SQL-only A3−A0 margin turns on a single task (q356, card_games), whose gold and predictions take ~0.1 s of CPU but were interrupted by the 10-second wall-clock deadline during a loaded rescoring run, moving the margin from +8.2 to +6.1 in that run. The reported +8.2 is what the harness executor reproduces whenever executions complete; the margin's interval already spans zero, and this fragility is an additional reason not to over-read it.

### MD pair 47
- OLD: Fifty-one valid drift tasks yield ±5–12-point intervals; small stale-memory effects in either direction are not excluded. Nine of the 60 drift tasks are semantically defective as posed (§3.2) and are excluded from the primary drift analysis; the exclusion moves the paired drift effect from −8.3 to −11.3 points on original labels (§5.4).
- NEW: Fifty-one valid drift tasks yield ±5–12-point intervals, so small stale-memory effects in either direction are not excluded. Nine of the 60 drift tasks are semantically defective as posed (§3.2) and are excluded from the primary drift analysis. That exclusion moves the paired drift effect from −8.3 to −11.3 points on original labels (§5.4).

### MD pair 48
- OLD: But "compute-fair" in this paper means attempt-matched comparisons with complete token accounting. Exact token equality is achieved only for the A1–A2 contrast (3,463 vs 3,506).
- NEW: But "compute-fair" in this paper means attempt-matched comparisons with complete token accounting; exact token equality is achieved only for the A1–A2 contrast (3,463 vs 3,506).

### MD pair 49
- OLD: The splits, acquisition methodology, and protocol record released with this paper are intended to make that standard cheap to meet.
- NEW: The splits, acquisition methodology, and protocol record released with this paper are there to make that standard cheap to meet.

### MD pair 50
- OLD: Neither changes the frozen primary contrasts.
- NEW: Neither addition changes the frozen primary contrasts.

## PVLDB tex change log (50 pairs)

### TEX pair 0
- OLD: It is non-significant, and against the verifier-matched baseline the advantage is only $+1.3$ points ($+1.5$ corrected; \S5.2), because generate-and-select bypasses the self-verifier the other arms use.
- NEW: Against the verifier-matched baseline the advantage shrinks to $+1.3$ points ($+1.5$ corrected; \S5.2), and it is non-significant, because generate-and-select bypasses the self-verifier the other arms use.

### TEX pair 1
- OLD: Under a strictly enforced cap in the replication, the same arm is null on original labels as well.
- NEW: Under a strictly enforced cap in the replication, the same arm is null on original labels too.

### TEX pair 2
- OLD: On this substrate, under attempt-matched comparison, episodic failure memory of the form we test is not where the gains are.
- NEW: So on this substrate, under attempt-matched comparison, the gains are not in episodic failure memory of the form we test.

### TEX pair 3
- OLD: An earlier draft reported the corrected margin as exactly 0.0; that figure used corrected golds from a file that also revises the questions the agents never saw, and is withdrawn under Amendment A16 (\S7).
- NEW: An earlier draft reported the corrected margin as exactly 0.0. That figure used corrected golds from a file that also revises the questions the agents never saw; it is withdrawn under Amendment A16 (\S7).

### TEX pair 4
- OLD: The two headline contrasts use different task sets, so we also computed the original-label contrasts on the identical 49 tasks, from the stored traces.
- NEW: The two headline contrasts use different task sets. So we also computed the original-label contrasts on the identical 49 tasks, from the stored traces.

### TEX pair 5
- OLD: For data agents, the intuition seems especially strong. Data agents are systems that answer questions by generating and executing SQL over enterprise schemas.
- NEW: For data agents the intuition seems especially strong: these are systems that answer questions by generating and executing SQL over enterprise schemas.

### TEX pair 6
- OLD: The highest BIRD accuracy reported by a multi-agent Text-to-SQL system at its time, CHASE-SQL (73.01\% dev, 73.0\% test), is a generate-and-select method whose gains come at explicitly higher test-time compute; it says nothing about memory.
- NEW: CHASE-SQL, the multi-agent Text-to-SQL system with the highest BIRD accuracy reported at its time (73.01\% dev, 73.0\% test), is a generate-and-select method. Its gains come at explicitly higher test-time compute, and it says nothing about memory.

### TEX pair 7
- OLD: General-domain work offers a cautionary signal: consolidated LLM memory can degrade performance below a no-memory baseline
- NEW: Signals from general-domain work are cautionary: consolidated LLM memory can degrade performance below a no-memory baseline

### TEX pair 8
- OLD: Meanwhile the labels themselves are suspect. A recent audit of BIRD and Spider 2.0 reported a 52.8\% annotation error rate on the BIRD Mini-Dev subset it audited, with leaderboard rank shifts of up to nine places after correction.
- NEW: The labels are suspect too. A recent audit of BIRD and Spider 2.0 put the annotation error rate at 52.8\% on the BIRD Mini-Dev subset it audited, with leaderboard rank shifts of up to nine places after correction.

### TEX pair 9
- OLD: Sixty execution-verified drifted database variants (55\% silent semantic drift), a same-task undrifted control, and a frozen pre-drift memory arm let us measure both the drift effect and negative transfer directly:
- NEW: Sixty execution-verified drifted database variants (55\% silent semantic drift), a same-task undrifted control, and a frozen pre-drift memory arm: together they let us measure the drift effect and negative transfer directly.

### TEX pair 10
- OLD: Memory episodes are acquired only from agent-discovered, execution-verified remediations; gold SQL never touches the store. The acquisition rate (56.5\%) is reported as a headline statistic, so a null result cannot be dismissed as an empty store.
- NEW: Memory episodes are acquired only from agent-discovered, execution-verified remediations; gold SQL never touches the store. We report the acquisition rate (56.5\%) as a headline statistic, so nobody can dismiss a null result as an empty store.

### TEX pair 11
- OLD: BIRD~\cite{bird} is the standard large-scale Text-to-SQL benchmark: 12,751 question--SQL pairs over 95 databases, where GPT-4 reached 54.89\% execution accuracy against 92.96\% human performance. Spider 2.0~\cite{spider2} moves to enterprise workflows, where a leading agent scored 17.0\% (arXiv v1) to 21.3\% (ICLR 2025 version) --- version matters when quoting results. Jin et al.~\cite{jin} audited both benchmarks and reported an annotation error rate of 52.8\% on the BIRD Mini-Dev subset they audited, with corrected-label rank shifts of $-9$ to $+9$ places.
- NEW: BIRD~\cite{bird} is the standard large-scale Text-to-SQL benchmark: 12,751 question--SQL pairs over 95 databases. On it, GPT-4 reached 54.89\% execution accuracy; human performance is 92.96\%. Spider 2.0~\cite{spider2} moves to enterprise workflows, where a leading agent scored 17.0\% (arXiv v1) to 21.3\% (ICLR 2025 version). Version matters when quoting results. Jin et al.~\cite{jin} audited both benchmarks and reported an annotation error rate of 52.8\% on the BIRD Mini-Dev subset they audited, with corrected-label rank shifts of $-9$ to $+9$ places.

### TEX pair 12
- OLD: DIN-SQL~\cite{dinsql} reaches 50.72\% dev with a single model under decomposed prompting, so decomposition gains are not inherently multi-agent.
- NEW: DIN-SQL~\cite{dinsql} reaches 50.72\% dev with a single model under decomposed prompting --- decomposition gains are not inherently multi-agent.

### TEX pair 13
- OLD: The canonical memory mechanisms are general-domain.
- NEW: The canonical memory mechanisms come from the general domain.

### TEX pair 14
- OLD: None of these was evaluated on Text-to-SQL or any data-agent task.
- NEW: None was evaluated on Text-to-SQL, or on any data-agent task.

### TEX pair 15
- OLD: Our A1/A2 arms implement one form of the episodic family: verbatim replay of raw traces of the agent's own execution-verified, self-accepted repairs, with no LLM consolidation and no distillation into lessons.
- NEW: Our A1/A2 arms implement one form of the episodic family. They replay raw traces verbatim: the agent's own execution-verified, self-accepted repairs, with no LLM consolidation and no distillation into lessons.

### TEX pair 16
- OLD: The deployment-realistic cell is that conjunction, and a gap analysis of it (two scoped passes over arXiv and major venues, November 2026) found no study in it.
- NEW: That conjunction is the deployment-realistic cell. A gap analysis of it, two scoped passes over arXiv and major venues in November 2026, found no study in it.

### TEX pair 17
- OLD: A6 validated the adjustment by execution, but it never compared drifted against original results task by task, and direct execution now shows the construction is not uniformly valid: 9 of the 60 tasks are semantically defective as posed (Amendment A16). Seven unit-change tasks scaled an ID or join-key column on one side of a join only, severing it (the drifted golds of q1025, q1030, q1032, q846, q847, and q1157 return empty; q862's intended count of 12 collapses to 0), and two category merges removed the category the question explicitly targets (q1471: EUR merged into CZK; q98: the weekly category merged away).
- NEW: A6 validated the adjustment by execution. What it never did was compare drifted against original results task by task, and direct execution now shows the construction is not uniformly valid: 9 of the 60 tasks are semantically defective as posed (Amendment A16). Seven unit-change tasks scaled an ID or join-key column on one side of a join only, severing it (the drifted golds of q1025, q1030, q1032, q846, q847, and q1157 return empty; q862's intended count of 12 collapses to 0). Two category merges removed the very category the question targets (q1471: EUR merged into CZK; q98: the weekly category merged away).

### TEX pair 18
- OLD: The adjustment is not optional: unadjusted corrected golds do not execute on renamed schemas (22 of 23), so an unadjusted corrected view under drift is mechanically broken.
- NEW: The adjustment is not optional. Unadjusted corrected golds do not execute on renamed schemas (22 of 23); an unadjusted corrected view under drift is mechanically broken.

### TEX pair 19
- OLD: The drift rescoring uses a 90-second execution limit (Amendment A16): at A6's 15-second limit, slow card\_games queries ($\sim$28 s, matching the adjusted gold) time out and A6's own published drift contrasts do not reproduce on this machine; at 90 seconds all 19 reproduce digit-for-digit (\S7).
- NEW: The drift rescoring uses a 90-second execution limit (Amendment A16). At A6's 15-second limit, slow card\_games queries ($\sim$28 s, matching the adjusted gold) time out, and A6's own published drift contrasts do not reproduce on this machine. At 90 seconds, all 19 reproduce digit-for-digit (\S7).

### TEX pair 20
- OLD: No LLM consolidation is applied.
- NEW: Stored episodes get no LLM consolidation.

### TEX pair 21
- OLD: Three fallback paths complete the as-run behaviour: no candidate executes $\rightarrow$ the first candidate is returned, marked unaccepted, with no selector call; the selector call exceeds the remaining budget $\rightarrow$ the first executed candidate is returned; the budget estimator blocks every candidate call $\rightarrow$ a single capped ``mercy'' call instead (Amendment A13; \S5.5).
- NEW: Three fallback paths complete the as-run behaviour. If no candidate executes, the first candidate is returned, marked unaccepted, with no selector call. If the selector call exceeds the remaining budget, the first executed candidate is returned. If the budget estimator blocks every candidate call, a single capped ``mercy'' call is made (Amendment A13; \S5.5).

### TEX pair 22
- OLD: A1's mechanism with the store built on the original databases before drift (16--22 episodes per run), frozen at the drift boundary, and never updated during the drift phase.
- NEW: A1's mechanism, but with the store built on the original databases before drift (16--22 episodes per run): frozen at the drift boundary, never updated during the drift phase.

### TEX pair 23
- OLD: The acquisition rule is the methodological core of the study, because a memory evaluation is only meaningful if the memory could plausibly have been built in deployment.
- NEW: The acquisition rule is the methodological core of the study. A memory evaluation means little if the memory could not plausibly have been built in deployment.

### TEX pair 24
- OLD: ``Verified'' here means exactly that conjunction: the remediation executed, and the agent's own verifier accepted it, never checked against gold. Correctness played no part in acquisition; it was assessed only retrospectively, in the post-hoc audit reported in \S7.
- NEW: ``Verified'' here means exactly that conjunction. The remediation executed, and the agent's own verifier accepted it, never checked against gold. Correctness played no part in acquisition and was assessed only retrospectively, in the post-hoc audit reported in \S7.

### TEX pair 25
- OLD: It is reported as a headline statistic alongside accuracy, so that a null accuracy result can be checked against the possibility that the store was simply empty. The rule is enforced in harness code, not by convention.
- NEW: It is reported as a headline statistic alongside accuracy, so that a null accuracy result can be checked against the possibility that the store was simply empty. And the rule is enforced in harness code, not by convention.

### TEX pair 26
- OLD: Failure classes were derived by blind open coding of dry-run traces (two annotators, 6/6 per-task primary-defect agreement on the local-model run; seed classes admitted only at reconciliation), then frozen before the study:
- NEW: Failure classes come from blind open coding of dry-run traces (two annotators, 6/6 per-task primary-defect agreement on the local-model run; seed classes admitted only at reconciliation), frozen before the study:

### TEX pair 27
- OLD: Scoring is execution accuracy under our own scorer (released as \texttt{results\_equal} in \texttt{pilot\_lib.py}); it is not the official BIRD evaluation script. A post-hoc parity check rescoring the stored primary-split predictions under the official BIRD evaluator (set equality, duplicates collapsed) flips 62 of 1,552 arm judgments, all in one direction: the official scorer is strictly more lenient, since our multiset comparison counts duplicate rows. Both scorings are reported (\S5.1); no headline conclusion changes. Predicted and gold SQL are each executed read-only against the task's database under the same 10-second limit, with result sets fetched up to 100,000 rows. A prediction that errors, times out, or is absent scores incorrect. A gold execution that errors or times out likewise makes the comparison false for every arm. The comparison first converts every cell value to its string representation. Column names are never compared; column order matters only through row position. If the gold query contains ORDER BY, the two stringified row lists must be identical in order; otherwise they are compared as multisets (sorted row tuples), so duplicate rows count with multiplicity. There is no numeric tolerance: values must match exactly after string conversion, so 1 and 1.0 differ, and dates and timestamps compare as their stored strings.
- NEW: Scoring is execution accuracy under our own scorer (released as \texttt{results\_equal} in \texttt{pilot\_lib.py}), not the official BIRD evaluation script. We did rescore the stored primary-split predictions under the official BIRD evaluator post hoc (set equality, duplicates collapsed): 62 of 1,552 arm judgments flip, all in one direction. The official scorer is strictly more lenient, since our multiset comparison counts duplicate rows. Both scorings are reported (\S5.1); no headline conclusion changes. Predicted and gold SQL are each executed read-only against the task's database under the same 10-second limit, with result sets fetched up to 100,000 rows. A prediction that errors, times out, or is absent scores incorrect; so does a gold execution that errors or times out, which makes the comparison false for every arm. The comparison first converts every cell value to its string representation. Column names are never compared. Column order matters only through row position. If the gold query contains ORDER BY, the two stringified row lists must be identical in order; otherwise they are compared as multisets (sorted row tuples), so duplicate rows count with multiplicity. There is no numeric tolerance. Values must match exactly after string conversion, so 1 and 1.0 differ, and dates and timestamps compare as their stored strings.

### TEX pair 28
- OLD: The frozen protocol's primary contrast is A1$-$A0 on the repeated-failure split; all other contrasts are secondary, reported with the same paired machinery so the reader can judge multiplicity directly.
- NEW: The frozen protocol's primary contrast is A1$-$A0 on the repeated-failure split. Everything else is secondary, reported with the same paired machinery so the reader can judge multiplicity directly.

### TEX pair 29
- OLD: and neither changes the frozen primary contrasts.
- NEW: and neither addition changes the frozen primary contrasts.

### TEX pair 30
- OLD: Restricting the corrected view to the 15 tasks whose golds actually changed leaves the contrast at exactly 0.0 points ($-10.0\ldots+10.0$). The corrected-label null is therefore not a dilution artifact of the 34 audited-unchanged tasks.
- NEW: Restrict the corrected view to the 15 tasks whose golds actually changed and the contrast sits at exactly 0.0 points ($-10.0\ldots+10.0$). So the corrected-label null is not a dilution artifact of the 34 audited-unchanged tasks.

### TEX pair 31
- OLD: A1's Session-2 trajectories used a mean of 3,506 tokens against A0's 2,862 ($+22\%$, the injected memory context) at essentially identical attempt counts (1.69 vs 1.68).
- NEW: A1's Session-2 trajectories used a mean of 3,506 tokens against A0's 2,862 ($+22\%$: the injected memory context), at essentially identical attempt counts (1.69 vs 1.68).

### TEX pair 32
- OLD: A3 is the study's only positive arm on original labels: 0.637 pass@1. It beats A0 by \textbf{$+9.8$ points ($+4.1\ldots+16.0$)} and A1 by \textbf{$+11.6$ ($+5.7\ldots+18.0$)}.
- NEW: On original labels, A3 is the only positive arm: 0.637 pass@1, beating A0 by \textbf{$+9.8$ points ($+4.1\ldots+16.0$)} and A1 by \textbf{$+11.6$ ($+5.7\ldots+18.0$)}.

### TEX pair 33
- OLD: A second, independent reason not to read the $+9.8$ as a clean selection win: as run, A3 generates three candidates from one prompt each (no error feedback, no retry) and returns the selector's pick without the self-verification step A0 and A1 apply (\S3.3), and \S5.6 shows the verifier is a net harm, removing it raises A0 by 8.5 points, so part of A3's advantage may be verifier avoidance rather than selection. The verifier-matched contrast bears this out: against the verifier-off no-memory baseline (Amendment A14), A3 beats A0 by only \textbf{$+1.3$ points ($-1.8\ldots+4.4$)} on original labels and \textbf{$+1.5$ ($-4.6\ldots+7.1$)} on corrected labels, neither significant. The replication (\S5.5) adds a third leg: under a strictly enforced token cap, A3 is null on original labels too. The $+9.8$ therefore rests jointly on the label view, the token budget, and the verifier asymmetry; no single contrast rescues it as a method win.
- NEW: A second, independent reason not to read the $+9.8$ as a clean selection win. As run, A3 generates three candidates from one prompt each (no error feedback, no retry) and returns the selector's pick without the self-verification step A0 and A1 apply (\S3.3). The verifier matters here. \S5.6 shows it is a net harm; removing it raises A0 by 8.5 points, so part of A3's advantage may be verifier avoidance rather than selection. The verifier-matched contrast bears this out. Against the verifier-off no-memory baseline (Amendment A14), A3 beats A0 by only \textbf{$+1.3$ points ($-1.8\ldots+4.4$)} on original labels and \textbf{$+1.5$ ($-4.6\ldots+7.1$)} on corrected labels, neither significant. The replication (\S5.5) adds a third leg: under a strictly enforced token cap, A3 is null on original labels too. So the $+9.8$ rests jointly on the label view, the token budget, and the verifier asymmetry. No single contrast rescues it as a method win.

### TEX pair 34
- OLD: An earlier draft reported the corrected-label A3 margin as exactly 0.0 points --- an artefact of the provenance error disclosed in \S3.1 (full-file corrected golds scored against agents prompted with the original inputs).
- NEW: An earlier draft reported the corrected-label A3 margin as exactly 0.0 points. That was an artefact of the provenance error disclosed in \S3.1 (full-file corrected golds scored against agents prompted with the original inputs).

### TEX pair 35
- OLD: The adjusted view removes the artifact.
- NEW: The adjusted view removes that artifact.

### TEX pair 36
- OLD: on all 60 tasks they are $-4.6$ (A1$-$A0), $-1.7$ (A4$-$A0), and $+2.9$ (A4$-$A1) on both views.
- NEW: on all 60 tasks: $-4.6$ (A1$-$A0), $-1.7$ (A4$-$A0), and $+2.9$ (A4$-$A1) on both views.

### TEX pair 37
- OLD: The A4$-$A1 row is descriptive: staleness, store size (16--22 frozen episodes per run vs 72 acquired by A1), recency, and acquisition substrate vary together in that contrast.
- NEW: The A4$-$A1 row is descriptive --- staleness, store size (16--22 frozen episodes per run vs 72 acquired by A1), recency, and acquisition substrate vary together in that contrast.

### TEX pair 38
- OLD: Stale memory (A4) is within $\pm$2 points of no-memory overall on both label views. It is \textbf{exactly 0.0 on the 24 clean silent-drift tasks} on original labels ($-6.3\ldots+5.2$), and $+1.0$ points ($-5.2\ldots+7.3$) on the corrected view
- NEW: Stale memory (A4) sits within $\pm$2 points of no-memory overall, on both label views. On the 24 clean silent-drift tasks it is \textbf{exactly 0.0} on original labels ($-6.3\ldots+5.2$), and $+1.0$ points ($-5.2\ldots+7.3$) on the corrected view

### TEX pair 39
- OLD: The discarded run is preserved in the artifacts.
- NEW: We preserved the discarded run in the artifacts.

### TEX pair 40
- OLD: The headline result is a second, independent null for failure memory: A0 and A1 both score \textbf{0.583 pass@1}. The paired difference is \textbf{exactly 0.0 points (95\% CI $-4.6\ldots+4.6$)} on the 97 primary tasks. A3 is also null in the replication ($+0.8$ vs A0, $-6.4\ldots+8.3$). On corrected labels (49 tasks), A1$-$A0 is $+3.6$ points ($0.0\ldots+8.7$). The interval touches zero and is not a significant effect.
- NEW: The headline result is a second, independent null for failure memory. A0 and A1 both score \textbf{0.583 pass@1}: the paired difference is \textbf{exactly 0.0 points (95\% CI $-4.6\ldots+4.6$)} on the 97 primary tasks. A3 is also null in the replication ($+0.8$ vs A0, $-6.4\ldots+8.3$). On corrected labels (49 tasks), A1$-$A0 is $+3.6$ points ($0.0\ldots+8.7$): the interval touches zero and is not a significant effect.

### TEX pair 41
- OLD: Taken together: the null spans two models, two token regimes (A1 at 3,506 vs 1,614 mean tokens under each model's own tokenizer --- per-model context costs, not doses of a common quantity), and two very different acquisition rates. Model identity moves the baseline level (0.583 vs 0.539) but not the memory contrast.
- NEW: Taken together, the null spans two models, two token regimes (A1 at 3,506 vs 1,614 mean tokens under each model's own tokenizer --- per-model context costs, not doses of a common quantity), and two very different acquisition rates. Model identity moves the baseline level (0.583 vs 0.539), not the memory contrast.

### TEX pair 42
- OLD: First, the verifier is not a hidden helper; it is a \textbf{net harm}.
- NEW: First: the verifier is not a hidden helper. It is a \textbf{net harm}.

### TEX pair 43
- OLD: The well-stocked store does not beat the thin one, and neither beats no memory.
- NEW: The well-stocked store does not beat the thin one. Neither beats no memory.

### TEX pair 44
- OLD: The coupling itself remains a design finding --- memory acquisition that depends on verifier signals inherits the verifier's failure modes, and here the store was stocked by a component that is itself net-harmful.
- NEW: The coupling itself remains a design finding: memory acquisition that depends on verifier signals inherits the verifier's failure modes. Here, the store was stocked by a component that is itself net-harmful.

### TEX pair 45
- OLD: Within the similarity band studied (all pairs structurally similar, distances 0.086--0.307), the null does not vary with pair distance, so ``the pairs were not similar enough'' is not supported as an explanation inside this band; the near-duplicate regime below distance 0.10 was excluded by design and remains untested (\S7). Candidate mechanisms, listed as hypotheses our data suggests but does not adjudicate, are retrieved episodes acting as distractors ($+22\%$ tokens for no gain), and Session-2 failures dominated by classes memory cannot fix (e.g., F7 answer-shape errors).
- NEW: Within the similarity band studied (all pairs structurally similar, distances 0.086--0.307), the null does not vary with pair distance. So ``the pairs were not similar enough'' is not supported as an explanation inside this band; the near-duplicate regime below distance 0.10 was excluded by design and remains untested (\S7). Candidate mechanisms, listed as hypotheses our data suggests but does not adjudicate, are these: retrieved episodes acting as distractors ($+22\%$ tokens for no gain), and Session-2 failures dominated by classes memory cannot fix (e.g., F7 answer-shape errors).

### TEX pair 46
- OLD: One contrast is sensitive to executor timeouts under load: the SQL-only A3$-$A0 margin turns on a single task (q356), whose gold and predictions take $\sim$0.1 s of CPU but were interrupted by the 10-second wall-clock deadline during a loaded rescoring run, moving the margin from $+8.2$ to $+6.1$. The reported $+8.2$ is the value reproduced whenever executions complete; the interval already spans zero, and the fragility is an additional reason not to over-read it.
- NEW: One contrast is sensitive to executor timeouts under load. The SQL-only A3$-$A0 margin turns on a single task (q356), whose gold and predictions take $\sim$0.1 s of CPU but were interrupted by the 10-second wall-clock deadline during a loaded rescoring run, moving the margin from $+8.2$ to $+6.1$. The reported $+8.2$ is what reproduces whenever executions complete; the interval already spans zero, and this fragility is an additional reason not to over-read it.

### TEX pair 47
- OLD: Fifty-one valid drift tasks yield $\pm$5--12-point intervals; small stale-memory effects in either direction are not excluded. Nine of the 60 drift tasks are semantically defective as posed (\S3.2) and are excluded from the primary analysis; the exclusion moves the paired drift effect from $-8.3$ to $-11.3$ points on original labels (\S5.4).
- NEW: Fifty-one valid drift tasks yield $\pm$5--12-point intervals, so small stale-memory effects in either direction are not excluded. Nine of the 60 drift tasks are semantically defective as posed (\S3.2) and are excluded from the primary analysis. That exclusion moves the paired drift effect from $-8.3$ to $-11.3$ points on original labels (\S5.4).

### TEX pair 48
- OLD: But ``compute-fair'' here means attempt-matched comparisons with complete token accounting. Exact token equality is achieved only for the A1--A2 contrast (3,463 vs 3,506).
- NEW: But ``compute-fair'' here means attempt-matched comparisons with complete token accounting; exact token equality is achieved only for the A1--A2 contrast (3,463 vs 3,506).

### TEX pair 49
- OLD: We read this less as a verdict on memory in principle than as a measurement of where the burden of proof now sits: claims that agent memory helps --- and agent evaluation results generally --- should survive corrected labels and whole-trajectory compute accounting before they are believed.
- NEW: We read this less as a verdict on memory in principle than as a measurement of where the burden of proof now sits. Claims that agent memory helps, and agent evaluation results generally, should survive corrected labels and whole-trajectory compute accounting before they are believed.
