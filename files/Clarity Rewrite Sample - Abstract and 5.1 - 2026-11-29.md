# Clarity Rewrite Sample — Abstract and §5.1

*Sample prepared 2026-11-29 for Mohan's approval. This is a standalone review document: no live manuscript copy has been changed. The rewrite keeps every number, interval, and caveat in the current master; what changes is the presentation — one idea per sentence, numbers carried by a table in §5.1, and each part opening with what it shows. Fidelity checks and readability statistics follow the sample itself, in Part C and Part D.*

---

## Abstract

Episodic memory of past failures is widely assumed to help LLM agents. Memory mechanisms are a standard component of agent architectures. We test that assumption for Text-to-SQL agents over relational databases.

We use the evaluation conditions the claim actually requires. The protocol was frozen before any run. Comparisons are paired and attempt-matched, with complete token accounting. Scoring uses both original benchmark labels and independently audited corrected labels.

On a purpose-built split of 100 structurally similar task pairs from BIRD, episodic memory does not improve pass@1 over a no-memory baseline.

The memory we test is narrow by design. It stores similarity-retrieved raw episodic traces of the agent's own repairs. A repair enters the store only if it executed and the agent's own verifier accepted it. The design has two variants of one retrieval design. One disclosure belongs here: the similarity backend — an embedding model, with a hashed term-frequency fallback — was not logged per run (§7).

The failure-fingerprinted variant scores −1.8 points (95% CI −5.7…+2.1). Its fingerprint fast-path fired in only 9 of 400 Session-2 trajectories. The generic variant scores −4.6 points (−9.5…0.0). Both variants cost equal or greater tokens than the baseline.

The null replicates exactly on an open-weight model: 0.0 points (−4.6…+4.6). That model's memory store was thin; its acquisition rate was 0.132 (§5.5). Pass^k shows no statistically detectable difference either, for k = 2 and k = 4. That statement is limited by the resolution four runs per task afford.

We also test memory under drift. The drift split has 60 tasks, and 55% of them involve silent semantic drift. Nine tasks are semantically defective as posed. We exclude them from the primary drift analysis, leaving 51 tasks, 24 of them silent (Amendment A16).

The frozen pre-drift memory is the hypothesized stale-memory hazard. On the 24 clean silent tasks, it is neutral at this precision. Its point estimate is 0.0 on original labels (−6.3…+5.2), and +1.0 on the corrected view.

Drift itself does hurt. A paired control on identical tasks puts the drift effect at −11.3 points on original labels (−19.6…−3.9). On corrected labels, the effect is −7.4 points (−17.7…+2.5). The corrected view is scored against drift-adjusted SQL-only corrected golds. The original-label interval excludes zero at n = 51; the corrected interval does not. On all 60 tasks, the effects are −8.3 points on original labels and −5.8 points on corrected labels. Neither is significant.

The study's one positive arm is diagnostic rather than decisive. Generate-and-select beats no-memory by +9.8 points on original labels. On corrected labels, its margin is +8.2 points, and that margin is not significant (95% CI −1.0…+18.4). The arm also ran 17% over its nominal token budget.

The two contrasts rest on different task sets: 97 tasks against 49. On the identical 49 tasks, changing only the labels moves the margin from +10.2 to +8.2 points. That move crosses the significance boundary. A paired difference-in-differences bootstrap puts the label-attributable change at −2.0 points [−8.2, +4.6]. So attenuation itself is not statistically demonstrated. What is demonstrated is narrower: the win's significance is not robust to label correction. All of the movement sits in the 12 tasks whose corrected golds change execution results.

One earlier number is withdrawn. An earlier draft reported the corrected margin as exactly 0.0. That figure used corrected golds from a file that also revises the questions the agents never saw. It is withdrawn under Amendment A16 (§7). The corrected view still does not support the win.

Against the verifier-matched baseline, the advantage shrinks to +1.3 points (+1.5 corrected; §5.2), and it is non-significant. The reason is structural: generate-and-select bypasses the self-verifier the other arms use. The replication does not rescue the arm either. Under a strictly enforced cap, it is null on original labels as well.

A post-hoc verifier ablation adds a further caution (Amendment A14, extended by the A15 store transplant). The base agent's self-verifier is a net harm: −8.5 to −9.8 points. The memory null persists without it. It also persists when the verifier-off agent is given a full-size transplanted memory store (§5.6).

We release the evaluation design, the drift split construction, and a strict no-gold memory-acquisition methodology as reusable artifacts. That methodology acquired episodes at a 56.5% rate. The acquired episodes' post-hoc precision against gold is 24.0% (§7).

Our conclusion is narrow, and we argue it is useful. On this substrate, under attempt-matched comparison, episodic failure memory of the form we test is not where the gains are. Evaluations that do not control labels and tokens cannot be trusted to say where they are.

## 5.1 Failure memory does not help (primary contrast)

This section reports the primary contrast, and the result is a null. The store behind that null was not empty, and memory was not free.

The primary contrast compares A1 with A0 on the 97 primary Session-2 tasks.

| View | Scores / contrast |
|---|---|
| Original labels: A0 and A1 pass@1 | 0.539 and 0.521 |
| Original labels: A1 − A0 | **−1.8 points (95% CI −5.7…+2.1)** |
| Corrected labels, 49 tasks: A1 − A0 | −0.5 points (−5.6…+4.6) |
| Corrected labels, 15 changed-gold tasks: A1 − A0 | 0.0 points (−10.0…+10.0) |
| Near distance tertile: A1 − A0 | −3.8 points [−9.1…+1.5] |
| Mid distance tertile: A1 − A0 | +0.8 points [−7.0…+10.2] |
| Far distance tertile: A1 − A0 | −2.3 points [−9.4…+3.1] |
| Official BIRD evaluator: A1 − A0 | −2.6 points (−6.7…+1.5) |
| Cluster bootstrap: interval for A1 − A0 | [−5.1, +1.6] |
| Two-stage hierarchical bootstrap: interval for A1 − A0 | [−6.7, +3.4] |

The pre-committed GO criterion was +12 points, with the interval excluding zero. It fails by a wide margin. The interval also rules out any true gain larger than ≈2 points in this regime. This is an informative null, not merely an underpowered one.

The corrected-label null is not a dilution artifact. Most of the corrected tasks are audited-unchanged — 34 of them. Restricting the view to the tasks whose golds actually changed still leaves the contrast at exactly zero.

No distance tertile is significantly positive. Every tertile interval spans zero. The null is not hiding among the most similar task pairs.

Two post-hoc sensitivity analyses leave the null unchanged. Neither replaces the frozen primary analysis above. The first rescoring uses the official BIRD execution evaluator; the second resamples at the database level instead of the task level, in two ways. Both are in the table. Under no resampling scheme does an upper bound approach the +12-point GO margin.

The store was not empty. In Session 1, A1 observed 177 failures and acquired 100 execution-verified episodes. The acquisition rate was 0.565, under the no-gold policy of §3.4. The other 77 failures were unresolved and logged.

Memory was not free, either. A1's Session-2 trajectories used a mean of 3,506 tokens, against 2,862 for A0. That is +22%, and it is the cost of the injected memory context. Attempt counts were essentially identical: 1.69 against 1.68. Memory cost more compute and returned nothing.

The store's content quality is itself audited post hoc (§7). Only 24.0% of the acquired episodes reproduce their own task's gold result. So this null is a null for a store of that measured quality. It is not a null for memory in the abstract.

---

## Part C — Fidelity checks

### C.1 Numeral check (mechanical)

Every numeral token in the original Abstract + §5.1 — point estimates, interval bounds, percentages, counts, sample sizes, section references — was extracted and compared as a multiset against the rewrite (Abstract + §5.1 + its table).

**Result: exact match. 121 numeral tokens on each side; zero missing, zero added, zero altered.** No number, interval, count, or claim was changed, broadened, or softened.

### C.2 Caveat map — where every scoping condition lives now

28 scoping or caveat items were mapped. Original wording (short quote) → where it survives in the rewrite.

**Abstract**

1. Memory form scoped — "similarity-retrieved raw episodic traces of the agent's own execution-verified, self-accepted repairs, in two variants of one retrieval design" → "It stores similarity-retrieved raw episodic traces of the agent's own repairs. A repair enters the store only if it executed and the agent's own verifier accepted it. The design has two variants of one retrieval design."
2. Backend disclosure — "The similarity backend (an embedding model, with a hashed term-frequency fallback) was not logged per run (§7)" → "One disclosure belongs here: the similarity backend — an embedding model, with a hashed term-frequency fallback — was not logged per run (§7)."
3. Fingerprint rarity — "whose fingerprint fast-path fired in only 9 of 400 Session-2 trajectories" → "Its fingerprint fast-path fired in only 9 of 400 Session-2 trajectories."
4. Token cost — "Both cost equal or greater tokens than the baseline" → "Both variants cost equal or greater tokens than the baseline."
5. Replication store thin — "whose memory store was thin (acquisition rate 0.132; §5.5)" → "That model's memory store was thin; its acquisition rate was 0.132 (§5.5)."
6. pass^k resolution limit — "at the resolution four runs per task afford" → "That statement is limited by the resolution four runs per task afford."
7. Defective-task exclusion — "nine tasks are semantically defective as posed and are excluded from the primary drift analysis, leaving 51 tasks (24 silent; Amendment A16)" → "Nine tasks are semantically defective as posed. We exclude them from the primary drift analysis, leaving 51 tasks, 24 of them silent (Amendment A16)."
8. Stale memory precision scope — "Memory frozen before the drift is neutral on silent drift at this precision" → "On the 24 clean silent tasks, it is neutral at this precision."
9. Corrected drift basis — "the corrected view scored against drift-adjusted SQL-only corrected golds" → "The corrected view is scored against drift-adjusted SQL-only corrected golds."
10. Interval asymmetry — "The original-label interval excludes zero at n = 51; the corrected view does not" → kept as its own sentence, unchanged in substance.
11. All-60 non-significance — "On all 60 tasks the effects are −8.3 … and −5.8 …, neither significant" → "On all 60 tasks, the effects are −8.3 points on original labels and −5.8 points on corrected labels. Neither is significant."
12. A3 framing — "The study's one positive arm is diagnostic rather than decisive" → kept verbatim as the paragraph opener.
13. Different task sets — "The two contrasts rest on different task sets, 97 tasks against 49" → "The two contrasts rest on different task sets: 97 tasks against 49."
14. Attenuation not demonstrated — "attenuation itself is not statistically demonstrated. What is demonstrated is that the win's significance is not robust to label correction" → "So attenuation itself is not statistically demonstrated. What is demonstrated is narrower: the win's significance is not robust to label correction."
15. Movement location — "All of the movement sits in the 12 tasks whose corrected golds change execution results" → kept verbatim.
16. Withdrawn figure — "An earlier draft reported the corrected margin as exactly 0.0; that figure used corrected golds from a file that also revises the questions the agents never saw, and is withdrawn under Amendment A16 (§7)" → "One earlier number is withdrawn. An earlier draft reported the corrected margin as exactly 0.0. That figure used corrected golds from a file that also revises the questions the agents never saw. It is withdrawn under Amendment A16 (§7)."
17. Verifier-matched shrinkage and its reason — "against the verifier-matched baseline the advantage is only +1.3 points (+1.5 corrected; §5.2), because generate-and-select bypasses the self-verifier the other arms use" → "Against the verifier-matched baseline, the advantage shrinks to +1.3 points (+1.5 corrected; §5.2), and it is non-significant. The reason is structural: generate-and-select bypasses the self-verifier the other arms use."
18. Replication cap — "Under a strictly enforced cap in the replication, the same arm is null on original labels as well" → "The replication does not rescue the arm either. Under a strictly enforced cap, it is null on original labels as well."
19. Ablation provenance — "A post-hoc verifier ablation (Amendment A14, extended by the A15 store transplant)" → kept, as the paragraph's opening sentence.
20. Scoped conclusion — "On this substrate, under attempt-matched comparison, episodic failure memory of the form we test is not where the gains are" → kept verbatim.

**§5.1**

21. Pre-committed criterion — "The pre-committed GO criterion (+12 points, CI excluding zero) fails by a wide margin" → "The pre-committed GO criterion was +12 points, with the interval excluding zero. It fails by a wide margin."
22. Informative null — "the interval rules out any true gain larger than ≈2 points in this regime, an informative null, not merely an underpowered one" → "The interval also rules out any true gain larger than ≈2 points in this regime. This is an informative null, not merely an underpowered one."
23. Dilution caveat — "the corrected-label null is therefore not a dilution artifact of the 34 audited-unchanged tasks" → "The corrected-label null is not a dilution artifact. Most of the corrected tasks are audited-unchanged — 34 of them."
24. Tertile scope — "the null is not hiding among the most similar task pairs" → "No distance tertile is significantly positive. Every tertile interval spans zero. The null is not hiding among the most similar task pairs."
25. Post-hoc status — "Two post-hoc sensitivity analyses leave the null unchanged; neither replaces the frozen primary analysis above" → kept as two sentences, unchanged in substance.
26. Store provenance — "A1 observed 177 failures and acquired 100 execution-verified episodes (acquisition rate 0.565) under the no-gold policy of §3.4; 77 failures were unresolved and logged" → "In Session 1, A1 observed 177 failures and acquired 100 execution-verified episodes. The acquisition rate was 0.565, under the no-gold policy of §3.4. The other 77 failures were unresolved and logged."
27. Cost at matched attempts — "a mean of 3,506 tokens against A0's 2,862. That is +22%, the cost of the injected memory context, at essentially identical attempt counts (1.69 vs 1.68)" → "A1's Session-2 trajectories used a mean of 3,506 tokens, against 2,862 for A0. That is +22%, and it is the cost of the injected memory context. Attempt counts were essentially identical: 1.69 against 1.68."
28. Quality scope of the null — "only 24.0% of the acquired episodes reproduce their own task's gold result, so this null is a null for a store of that measured quality, not for memory in the abstract" → "Only 24.0% of the acquired episodes reproduce their own task's gold result. So this null is a null for a store of that measured quality. It is not a null for memory in the abstract."

---

## Part D — Readability statistics (Abstract + §5.1 combined)

| Measure | Before | After |
|---|---|---|
| Words | 1,007 | 1,220 |
| Sentences | 48 | 96 |
| Mean sentence length | 21.0 words | 11.3 words |
| Median sentence length | 20 words | 11 words |
| Longest sentence | 48 words | 24 words |
| Sentences over 30 words | 12 (25%) | 0 (0%) |

Per section: Abstract 683 → 757 words, 32 → 65 sentences. §5.1 324 → 463 words (of which 133 are the new table), 16 → 31 prose sentences.

**One honest cost to weigh before approving the full pass:** clarity here is not free in space. Splitting stacked sentences and labelling the table adds about 21% more words across these two sections. The arXiv version has room for that; the PVLDB version sits at its 12-page ceiling, so a full-paper pass there would need the same treatment paired with deliberate compression elsewhere — or acceptance that some detail moves to the appendix. The style itself does not require cutting any evidence.
