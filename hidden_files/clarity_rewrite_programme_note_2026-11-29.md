# Clarity Rewrite Programme Note — 2026-11-29 (candidate A19)

**Scope.** Full clarity rewrite of Paper #1 in the voice of the approved sample
(`files/Clarity Rewrite Sample - Abstract and 5.1 - 2026-11-29.md`; Mohan approved the
sample 2026-11-29: "This voice works — do the full clarity rewrite"). The sample's
Abstract and §5.1 text were used verbatim as the new Abstract and §5.1 of the MD.
Every remaining section was rewritten in the same style: one claim per sentence,
short declaratives, signpost openers, caveats stated once in their own sentences.
Structural devices adopted from the GPT simplified draft (per the adjudication
report): its §5.1-style contrasts table (extended in §5.1), a new §5.2 table in the
MD, §3.1 label tiers and §3.5 taxonomy as lists. No text or numbers were imported
from the GPT draft.

**Copies rewritten (all grep-/hash-verified after deployment).**
Named MD, anonymous MD, both artifact `.src` MDs, both reviewer-package MDs,
PVLDB `main.tex`, public-repo `manuscript-pvldb.tex` (byte-identical to PVLDB tex).
Rebuilt: PVLDB PDF, both arXiv PDFs, reviewer-package zip, Overleaf bundle, Word docx.

## Integrity verification

- **MD numeral check** (`check.py numerals`): whole-document digit-token multiset
  IDENTICAL before vs after — 766 = 766 (named, anonymous, both `.src` copies);
  reviewer-package copies 770 = 770 (figure filenames carry digits). Spelled-number
  word counts identical everywhere except inside the two Mohan-approved sample
  sections (Abstract, §5.1), where the approved text itself adds: one +2, two +1,
  first +1, second +1 (proven by segment-restricted comparison: outside the sample
  sections the diffs are NONE).
- **Tex numeral check** (`check.py texnumerals`): whole-document digit-token
  multiset IDENTICAL — 692 = 692 — and spelled-number counts identical with NO
  exceptions (first 16, one 33, second 7, three 11, two 31, seven 4 in both).
- **Compressed arXiv abstract (1,904 chars): unchanged.** It lives in
  `files/Paper 1 arXiv Submission Metadata - 2026-11-25.md`, which this programme
  did not touch.
- Title, Independent Researcher byline, scoped novelty conjunction (§2),
  §7 Limitations at full strength, all 32 references, and the Artifact
  Availability section naming github.com/moganakumaran/failure-memory-text-to-sql
  survive in substance in every copy (verified in the deployed files and PDFs).
- "Gap Inc." occurs 0× in the named MD, anonymous MD, both arXiv PDFs, and the
  Word docx.

## Caveat map (MD)

Method: every sentence in the original named MD containing a scoping/caveat marker
(negations, scope verbs, bound language, "untested", "not robust", "exploratory",
etc.) was extracted per section — 184 sentences. 157 paired automatically to a
rewrite sentence in the same section at Jaccard similarity ≥ 0.30 (listed in
Appendix A). The remaining 27 fell below threshold because the rewrite split one
original sentence into several short ones (or moved it into a list/table); each
was located manually in the deployed MD and is listed in Appendix B with its
rewrite location. **Result: 184/184 mapped; no caveat dropped.** The sample
file's own Part C map covers the Abstract + §5.1 caveats (28 items) in finer
detail and is consistent with this map.

## Caveat map (PVLDB tex)

Same extraction on the tex (after `texnorm`): 178 caveat sentences in the
original tex; 170 auto-paired; the 8 below-threshold items were verified manually
and are all present: (1) §1 contribution 2 "headline methodological finding is
only visible because both views were pre-committed" (merged sentence);
(2) §2 "whose stored units differ from verbatim replay and which our design
cannot speak to"; (3) §3.1 "every task carries a label status"; (4) §3.4 "and the
rule is enforced in harness code, not by convention"; (5) §3.5 blind-coding
sentence; (6) §4 "column order matters only through row position"; (7) §5.2 "The
label change shows the win's significance is not robust, not that the effect
measurably shrank"; (8) §5.6 "First: the verifier is not a hidden helper."
**Result: 178/178 mapped; no caveat dropped.**

## Readability (named MD, `check.py read`; tables/headings excluded)

Whole document: 578 sentences, mean 19.9, median 17, >30-word 20.1% → **1,020
sentences, mean 11.7, median 11, >30-word 0.7%**. Per-section detail is in the
run log of this programme (work area `clarity_rewrite_2026-11-29/`). Largest
gains: §3.1 (31.7 → 12.6 mean), §3.5 (58.0 → 8.6), §5.5 (26.6 → 10.9),
§8 (28.7 → 13.8), Abstract (21.3 → 11.6). Residual >30-word sentences sit in
§3.3 (4.2%), §3.4 (8.3%), and the §5 figure-caption paragraph (25.0%) — definitional
or caption text.

## Word counts (wc -w)

- Named MD: 12,044 → 12,708 (+5.5%). Anonymous MD: 12,031 → 12,694. `.src` MDs identical counts.
- PVLDB tex: 10,793 → 10,817 (+0.2%).
- Word docx: 12,045 → 12,580 words (python-docx count, paragraphs + tables).

## PVLDB length and the style compromise (integrity > length > style)

The first full clarity pass of the tex (pure sample style) built to **13 pages**
with references starting on p. 12 — over the ceiling. Per the priority order, the
tex was then re-compressed: short sentences were merged back into medium compound
sentences across the **abstract, §1, §2, §3.1–§3.4, §4, §5.1–§5.7, §6, §7,
Conclusion, and Artifact availability** — i.e., effectively the whole tex. Every
numeral token and spelled-number count was re-verified identical after
compression, and no claim or caveat was removed (see tex caveat map above). The
final tex therefore sits between the original's long-sentence style and the
sample's short-sentence style; the MD carries the pure sample style. Final PVLDB
build: **12 pages, 0 errors, references begin on p. 11.** Two process defects
were caught and fixed during the tex splice (a dropped `\keywords` line and a
dropped `\maketitle`/`\vldbtopmatter` block in the first splice); the final
splice script is preserved in the work area (`splice_tex.py`).

## Builds and hashes (final)

- PVLDB `main.pdf`: 12 pp, MD5 8029c7ed51342de89fa7b575d7fb94b4 (same file in the
  public repo as `manuscript-pvldb.pdf`). PVLDB/public tex MD5 14e6698b1f5964c633b1d3aa4317ce95.
- arXiv named PDF: 27 pp, MD5 7a7af55d63b304f22f1eb5428dccf0d0. Title on p. 1;
  Figure 1 image p. 9, Figure 2 image p. 13 (captions pp. 9/14). (Was 25 pp;
  arXiv has no page limit. The growth is the MD's +5.5% plus the two new tables.)
- arXiv anonymous PDF: 27 pp, MD5 9b50f15710e6a80e187331e08c066dfd. Author
  metadata empty; 0 occurrences of Sivaraman/Mogana/ieee in text; "Gap Inc." 0×.
- Reviewer package zip: MD5 61a8be759584eac0536bcccbee2ebf92 (anonymous MD +
  new anonymous PDF inside).
- Overleaf bundle zip: MD5 d6fb423f4f8c14886dbf13e181ae651a (new main.tex inside).
- Word docx: MD5 80d352f441180758c34165352db09a5e; 12,580 words; both figures
  embedded; 4 tables (adds the §5.1 contrasts table and the §5.2 table);
  byline line-break patch re-applied and verified in word/document.xml;
  docProps/core.xml title + author set and verified; "Gap Inc." 0×.

## Appendix A — auto-paired caveat map (MD, 157 pairs)



## Episodic Failure Memory Does Not Help Text-to-SQL Agents: An Attempt-Matched, Corrected-Label Evaluation on BIRD

- [1.0] OLD: **Mogana Kumaran Sivaraman** *Independent Researcher, San Francisco, CA, USA* *This work was conducted independently by the author and does not reflect the views of any employer.* **Keywords:** Text-to-SQL; LLM agents; episodic memory; agent evaluation; benchmark label quality; compute-fair comparison; schema drift
  NEW: **Mogana Kumaran Sivaraman** *Independent Researcher, San Francisco, CA, USA* *This work was conducted independently by the author and does not reflect the views of any employer.* **Keywords:** Text-to-SQL; LLM agents; episodic memory; agent evaluation; benchmark label quality; compute-fair comparison; schema drift

## Abstract

- [1.0] OLD: On a purpose-built split of 100 structurally similar task pairs from BIRD, episodic memory does not improve pass@1 over a no-memory baseline.
  NEW: On a purpose-built split of 100 structurally similar task pairs from BIRD, episodic memory does not improve pass@1 over a no-memory baseline.
- [0.81] OLD: The similarity backend (an embedding model, with a hashed term-frequency fallback) was not logged per run (§7).
  NEW: One disclosure belongs here: the similarity backend — an embedding model, with a hashed term-frequency fallback — was not logged per run (§7).
- [0.42] OLD: The failure-fingerprinted variant, whose fingerprint fast-path fired in only 9 of 400 Session-2 trajectories, scores −1.8 points (95% CI −5.7…+2.1).
  NEW: Its fingerprint fast-path fired in only 9 of 400 Session-2 trajectories.
- [0.92] OLD: The original-label interval excludes zero at n = 51; the corrected view does not.
  NEW: The original-label interval excludes zero at n = 51; the corrected interval does not.
- [0.8] OLD: On the identical 49 tasks, changing only the labels moves the margin from +10.2 to +8.2 points and across the significance boundary.
  NEW: On the identical 49 tasks, changing only the labels moves the margin from +10.2 to +8.2 points.
- [0.32] OLD: A paired difference-in-differences bootstrap puts the label-attributable change at −2.0 points [−8.2, +4.6], so attenuation itself is not statistically demonstrated.
  NEW: So attenuation itself is not statistically demonstrated.
- [0.85] OLD: What is demonstrated is that the win's significance is not robust to label correction.
  NEW: What is demonstrated is narrower: the win's significance is not robust to label correction.
- [0.5] OLD: An earlier draft reported the corrected margin as exactly 0.0; that figure used corrected golds from a file that also revises the questions the agents never saw, and is withdrawn under Amendment A16 (§7).
  NEW: That figure used corrected golds from a file that also revises the questions the agents never saw.
- [1.0] OLD: The corrected view still does not support the win.
  NEW: The corrected view still does not support the win.
- [0.77] OLD: So, on this substrate and under attempt-matched comparison, the gains are not in episodic failure memory of the form we test.
  NEW: On this substrate, under attempt-matched comparison, episodic failure memory of the form we test is not where the gains are.
- [1.0] OLD: Evaluations that do not control labels and tokens cannot be trusted to say where they are.
  NEW: Evaluations that do not control labels and tokens cannot be trusted to say where they are.

## 1. Introduction

- [1.0] OLD: An agent that has seen a failure before should not repeat it.
  NEW: An agent that has seen a failure before should not repeat it.
- [1.0] OLD: Recent work on stale retrieval and silent environment change shows memory hurting agents in ways retrieval metrics do not detect.
  NEW: Recent work on stale retrieval and silent environment change shows memory hurting agents in ways retrieval metrics do not detect.
- [1.0] OLD: An evaluation that ignores both problems (uncontrolled compute and noisy labels) can produce wins that do not exist.
  NEW: An evaluation that ignores both problems (uncontrolled compute and noisy labels) can produce wins that do not exist.
- [0.3] OLD: Our protocol, hypotheses, exclusion rules, and go/no-go margins were frozen before any run and amended only through dated amendments.
  NEW: They were amended only through dated amendments.
- [0.33] OLD: A verifier ablation and a store-transplant condition, both post-hoc amendment analyses (A14/A15), show the base agent's self-verifier is a net harm and that the memory null is not a verifier artifact.
  NEW: They also show the memory null is not a verifier artifact.
- [1.0] OLD: The study's headline methodological finding is only visible because both views were pre-committed.
  NEW: The study's headline methodological finding is only visible because both views were pre-committed.
- [0.55] OLD: That finding is a +9.8-point effect on original labels, +8.2 points on corrected labels (−1.0…+18.4, not significant; at 17% over its token cap; §5.2), and +1.3 points against the verifier-matched baseline, because generate-and-select bypasses the self-verifier the other arms use.
  NEW: On corrected labels the effect is +8.2 points (−1.0…+18.4, not significant), and the arm ran at 17% over its token cap (§5.2).
- [1.0] OLD: On the same 49 tasks with only the labels changed, the margin moves from +10.2 to +8.2 points, across the significance boundary.
  NEW: On the same 49 tasks with only the labels changed, the margin moves from +10.2 to +8.2 points, across the significance boundary.
- [0.43] OLD: The paired difference-in-differences estimate of the label-attributable change is −2.0 points [−8.2, +4.6], which does not demonstrate attenuation itself; what it demonstrates is that the win's significance is not robust to label correction.
  NEW: What it demonstrates is that the win's significance is not robust to label correction.
- [0.41] OLD: Drift costs −11.3 points on original labels on the 51 valid drift tasks (−7.4 on corrected labels, not significant); stale memory is neutral.
  NEW: On corrected labels it costs −7.4 points, not significant.
- [1.0] OLD: **A strict memory-acquisition methodology.** Memory episodes are acquired only from agent-discovered, execution-verified remediations; gold SQL never touches the store.
  NEW: **A strict memory-acquisition methodology.** Memory episodes are acquired only from agent-discovered, execution-verified remediations; gold SQL never touches the store.

## 2. Related work

- [0.54] OLD: Two recent audits reinforce the point from other angles: retrieval metrics can rank memory policies backwards when stored facts go stale (Murshed, 2026, preprint), and a task-level audit of eight frontier benchmarks found verified task validity of only 29.3% for multi-step suites against 92.5% for closed-form benchmarks (Zhu and Cat, 2026, preprint).
  NEW: A task-level audit of eight frontier benchmarks found verified task validity of only 29.3% for multi-step suites, against 92.5% for closed-form benchmarks (Zhu and Cat, 2026, preprint).
- [1.0] OLD: Label and metric validity is a live methodological problem, not a niche concern of this study.
  NEW: Label and metric validity is a live methodological problem, not a niche concern of this study.
- [1.0] OLD: Decomposition gains, in other words, are not inherently multi-agent.
  NEW: Decomposition gains, in other words, are not inherently multi-agent.
- [1.0] OLD: **Agent memory.** The canonical memory mechanisms come from the general domain, not from data work.
  NEW: **Agent memory.** The canonical memory mechanisms come from the general domain, not from data work.
- [0.32] OLD: show that *consolidated* LLM memory degrades with repeated updating and can fall below a no-memory baseline, while an episodic-only control retaining raw trajectories remains competitive.
  NEW: An episodic-only control retaining raw trajectories remains competitive.
- [1.0] OLD: It is not a test of the abstracted variants above.
  NEW: It is not a test of the abstracted variants above.
- [1.0] OLD: Those are different representations, and our design cannot speak to them.
  NEW: Those are different representations, and our design cannot speak to them.
- [0.37] OLD: (2026) show that storing verified corrected queries improves held-out first-attempt accuracy on BIRD by 4.34 points; their abstract does not state what the verification is against.
  NEW: Their abstract does not state what the verification is against.
- [0.7] OLD: Self-approved storage hurting is therefore not unique to our setting; what had not been tested is the full deployment configuration above, with the agent's own execution-and-verifier filter as the only gate.
  NEW: What had not been tested is the full deployment configuration above, with the agent's own execution-and-verifier filter as the only gate.
- [0.71] OLD: Our setting is the benign counterpart — schema and data drift, not corrupted guidance — and §5.4 finds stale memory neutral there; whether that neutrality extends to corrupted experience is untested here.
  NEW: Our setting is the benign counterpart — schema and data drift, not corrupted guidance — and §5.4 finds stale memory neutral there.
- [0.57] OLD: A gap analysis of it, two scoped passes over arXiv and major venues in November 2026, found no study in it.
  NEW: The analysis ran two scoped passes over arXiv and major venues, in November 2026.

## 3.1 Substrate and label policy

- [1.0] OLD: A dilution caveat applies to those counts.
  NEW: A dilution caveat applies to those counts.
- [0.5] OLD: release two corrections files: a full-corrections file, whose entries may also revise the question and evidence, and an SQL-only file ("we only corrected the SQL annotations, preserving original ambiguities in the questions and evidence").
  NEW: The SQL-only file carries the description "we only corrected the SQL annotations, preserving original ambiguities in the questions and evidence".
- [0.44] OLD: An earlier version of this study imported corrected SQL from the full file while the harness prompted agents with the original BIRD question and evidence, so 8 of the 49 corrected-label tasks were scored against golds answering questions the agents never saw.
  NEW: So 8 of the 49 corrected-label tasks were scored against golds answering questions the agents never saw.
- [1.0] OLD: All corrected-label contrasts in this version are rescored against the SQL-only corrections, matched to the inputs the agents received.
  NEW: All corrected-label contrasts in this version are rescored against the SQL-only corrections, matched to the inputs the agents received.
- [0.53] OLD: Its largest effect is on the generate-and-select contrast (§5.2); the memory contrasts moved by at most 0.51 points.
  NEW: The memory contrasts moved by at most 0.51 points.

## 3.2 Splits

- [0.65] OLD: Memory for a task comes only from strictly earlier sessions; Session-2 acquisitions are written to a shadow store that is counted but never retrieved within the study.
  NEW: Session-2 acquisitions are written to a shadow store that is counted but never retrieved within the study.
- [0.79] OLD: The pairing is structural: 0.3 of the similarity weight rests on the gold queries' SQL skeletons, so gold enters split construction (it never enters the system, §3.4), and the split tests structurally similar task pairs.
  NEW: The pairing is structural: 0.3 of the similarity weight rests on the gold queries' SQL skeletons, so gold enters split construction (it never enters the system, §3.4).
- [0.57] OLD: Only 7 pairs combine a shared failure class with an acquired Session-1 episode, too few to estimate a memory effect restricted to genuinely recurring failures.
  NEW: Only 7 pairs combine a shared failure class with an acquired Session-1 episode.
- [0.59] OLD: Recurrence is therefore not established even post hoc, and the split's results should be read throughout as results on structurally similar task pairs.
  NEW: The split's results should be read throughout as results on structurally similar task pairs.
- [0.62] OLD: What it never did was compare drifted against original results task by task, and direct execution now shows the construction is not uniformly valid: 9 of the 60 tasks are semantically defective as posed (Amendment A16).
  NEW: Direct execution now shows the construction is not uniformly valid: 9 of the 60 tasks are semantically defective as posed (Amendment A16).
- [0.37] OLD: The seven clean category merges were screened by hand against their questions: none removes the category its question targets: in five the gold result is unchanged, and in the two toxicology averages it moves only because the merged molecule enters the average.
  NEW: In the two toxicology averages it moves only because the merged molecule enters the average.
- [0.44] OLD: The audit certifies executability and non-degeneracy, not full semantic equivalence; its limits are visible in the controls, since it re-detects seven of the nine defective tasks and the two it cannot see are precisely the category-merge defects, whose detection is semantic rather than executional.
  NEW: The two it cannot see are precisely the category-merge defects, whose detection is semantic rather than executional.
- [0.59] OLD: On renamed schemas, unadjusted corrected golds do not execute at all (22 of the 23 rename tasks), so an unadjusted corrected view under drift is mechanically broken rather than merely approximate.
  NEW: On renamed schemas, unadjusted corrected golds do not execute at all (22 of the 23 rename tasks).
- [0.5] OLD: The 15-second limit A6 used does not reproduce A6's own published drift contrasts on this machine: slow card_games queries that take ~28 seconds and match the adjusted gold time out at 15 seconds.
  NEW: The 15-second limit A6 used does not reproduce A6's own published drift contrasts on this machine.

## 3.3 Arms

- [0.64] OLD: Neither side embeds the raw trace text; the trace itself enters only through the injected prompt block.
  NEW: The trace itself enters only through the injected prompt block.
- [0.41] OLD: After an execution error, A1 additionally runs a fingerprint re-retrieval that can append up to three further episodes to the retry prompt, matching on the same failure class and error signature plus at least one shared schema element.
  NEW: It matches on the same failure class and error signature, plus at least one shared schema element.
- [0.64] OLD: The stored hash itself is never compared at retrieval, and schema version is returned as a staleness flag on fingerprint hits, not enforced as an equality condition.
  NEW: Schema version is returned as a staleness flag on fingerprint hits, not enforced as an equality condition.
- [1.0] OLD: If the selector call does not fit the remaining budget, the first executed candidate is returned instead.
  NEW: If the selector call does not fit the remaining budget, the first executed candidate is returned instead.
- [1.0] OLD: - **A4 — stale memory (drift split only).** This is A1's mechanism, but the store is built on the original databases before drift (16–22 episodes per run), frozen at the drift boundary, and never updated during the drift phase.
  NEW: - **A4 — stale memory (drift split only).** This is A1's mechanism, but the store is built on the original databases before drift (16–22 episodes per run), frozen at the drift boundary, and never updated during the drift phase.

## 3.4 Memory acquisition policy

- [1.0] OLD: A memory evaluation means little if the memory could not plausibly have been built in deployment.
  NEW: A memory evaluation means little if the memory could not plausibly have been built in deployment.
- [1.0] OLD: It never means checked against gold; correctness played no part in acquisition and was assessed only retrospectively, in the post-hoc audit reported in §7.
  NEW: It never means checked against gold; correctness played no part in acquisition and was assessed only retrospectively, in the post-hoc audit reported in §7.
- [1.0] OLD: Gold SQL, gold labels, and human fixes never create, complete, or repair an episode.
  NEW: Gold SQL, gold labels, and human fixes never create, complete, or repair an episode.
- [1.0] OLD: Failures the agent cannot resolve go to a separate unresolved log.
  NEW: Failures the agent cannot resolve go to a separate unresolved log.
- [1.0] OLD: And the rule is enforced in harness code, not by convention.
  NEW: And the rule is enforced in harness code, not by convention.

## 3.5 Failure taxonomy

- [0.4] OLD: Gold-label errors are not failure classes; they are handled by the label policy in §3.1.
  NEW: Gold-label errors are not failure classes.

## 4. Experimental setup

- [0.47] OLD: **Protocol freeze and power.** The protocol — claim, arms, splits, exclusion rules, analysis plan — was frozen before any run, and changed afterwards only through dated amendments (A1–A16), which are released with the study artifacts.
  NEW: Afterwards it changed only through dated amendments (A1–A16), which are released with the study artifacts.
- [1.0] OLD: Main-study requests contained only the model identifier, a single user-turn message, and a completion-token cap (max_completion_tokens = 4000).
  NEW: Main-study requests contained only the model identifier, a single user-turn message, and a completion-token cap (max_completion_tokens = 4000).
- [0.64] OLD: No temperature or other sampling parameter was sent, so the provider's default sampling for the snapshot applied; the harness did not record it further.
  NEW: So the provider's default sampling for the snapshot applied, and the harness did not record it further.
- [0.3] OLD: Scoring is execution accuracy under our own scorer (released as results_equal in pilot_lib.py), not the official BIRD evaluation script.
  NEW: It is not the official BIRD evaluation script.
- [0.64] OLD: Predicted and gold SQL are each executed read-only against the task's database under the same 10-second limit, with result sets fetched up to 100,000 rows.
  NEW: Predicted and gold SQL are each executed read-only against the task's database, under the same 10-second limit.
- [1.0] OLD: Column names are never compared.
  NEW: Column names are never compared.
- [1.0] OLD: Column order matters only through row position.
  NEW: Column order matters only through row position.
- [0.72] OLD: The original-label view is primary for a practical reason: corrected labels cover only 49 of the 97 primary tasks, and the GO margin was powered on the full set.
  NEW: Corrected labels cover only 49 of the 97 primary tasks, and the GO margin was powered on the full set.

## 5.1 Failure memory does not help (primary contrast)

- [0.62] OLD: So the corrected-label null is not a dilution artifact of the 34 audited-unchanged tasks.
  NEW: The corrected-label null is not a dilution artifact.
- [0.35] OLD: Resampled at the database level rather than the task level, the interval is [−5.1, +1.6] under a cluster bootstrap and [−6.7, +3.4] under a two-stage hierarchical bootstrap; under no scheme does an upper bound approach the +12-point GO margin.
  NEW: Under no resampling scheme does an upper bound approach the +12-point GO margin.
- [1.0] OLD: The store was not empty.
  NEW: The store was not empty.
- [0.38] OLD: The store's content quality is itself audited post hoc (§7): only 24.0% of the acquired episodes reproduce their own task's gold result, so this null is a null for a store of that measured quality, not for memory in the abstract.
  NEW: Only 24.0% of the acquired episodes reproduce their own task's gold result.

## 5.2 Generate-and-select: a label-dependent win, over budget

- [0.34] OLD: On original labels, A3 is the study's only positive arm: 0.637 pass@1, beating A0 by **+9.8 points (+4.1…+16.0)** and A1 by **+11.6 (+5.7…+18.0)**.
  NEW: On original labels, A3 is the study's only positive arm.
- [0.31] OLD: On the 49 corrected-label tasks, the margins attenuate but do not vanish: **+8.2 points vs A0 (−1.0…+18.4)** and +8.7 vs A1 (−1.0…+18.9), neither significant.
  NEW: The corrected-label margins attenuate but do not vanish.
- [1.0] OLD: Restricting the task set therefore does not shrink the win.
  NEW: Restricting the task set therefore does not shrink the win.
- [0.6] OLD: What the label change establishes is that the win's significance is not robust to label correction, a statement about significance, not a measured shrinkage of the effect.
  NEW: That is a statement about significance, not a measured shrinkage of the effect.
- [0.56] OLD: Two readings of the corrected-label attenuation remain live: the original-label win is partly a label-noise artifact, or the 49-task corrected view is underpowered (±9 points) and cannot exclude a real effect.
  NEW: Or the 49-task corrected view is underpowered (±9 points) and cannot exclude a real effect.
- [0.4] OLD: The corrected view cannot distinguish these, and we report both rather than claim the win.
  NEW: The corrected view cannot distinguish these readings.
- [0.32] OLD: The changed-gold sensitivity analysis does not support the artifact reading on its own: on the 15 tasks whose golds actually changed, the corrected A3−A0 contrast is +5.0 points (−6.7…+20.0), and on the 34 audited-unchanged tasks it is +9.6 (−2.2…+22.1).
  NEW: The changed-gold sensitivity analysis does not support the artifact reading on its own.
- [0.56] OLD: At n = 15 the intervals are ±13 points, so this is a non-confirmation, not a refutation, of either reading.
  NEW: So this is a non-confirmation, not a refutation, of either reading.
- [1.0] OLD: There is a second, independent reason not to read the +9.8 as a clean selection win.
  NEW: There is a second, independent reason not to read the +9.8 as a clean selection win.
- [0.74] OLD: Against the verifier-off no-memory baseline (Amendment A14), A3 beats A0 by only **+1.3 points (−1.8…+4.4)** on original labels and **+1.5 (−4.6…+7.1)** on corrected labels, neither significant.
  NEW: Against the verifier-off no-memory baseline (Amendment A14), A3 beats A0 by only +1.3 points (−1.8…+4.4) on original labels.
- [1.0] OLD: Rescore the stored predictions against the SQL-only corrections (Amendment A16) and the margin is +8.2 points on the same 49 tasks.
  NEW: Rescore the stored predictions against the SQL-only corrections (Amendment A16), and the margin is +8.2 points on the same 49 tasks.
- [1.0] OLD: On the 24 tasks whose inputs provably never changed, there was never a flip at all (+4.2 original → +3.1 corrected).
  NEW: On the 24 tasks whose inputs provably never changed, there was never a flip at all: +4.2 original → +3.1 corrected.
- [0.7] OLD: The surviving claim is narrower and is the one we make: A3's advantage is not robust to label correction, to the verifier-matched comparison, or to an enforced token cap.
  NEW: A3's advantage is not robust to label correction, to the verifier-matched comparison, or to an enforced token cap.
- [1.0] OLD: A nominally token-matched arm was therefore not token-matched.
  NEW: A nominally token-matched arm was therefore not token-matched.
- [0.41] OLD: We report A3 as-run with this caveat; the replication (§5.5) enforces the cap over the whole trajectory, selector included.
  NEW: We report A3 as-run, with this caveat.

## 5.3 Generic memory is also null — and the fingerprint rarely fired

- [0.32] OLD: A2 was designed to isolate the fingerprint mechanism, but the traces show the fingerprint path barely fired: of A1's 400 Session-2 trajectories, 364 retrieved at least one episode, yet only **9 trajectories (35 of 808 retrieved episodes, 4.3%)** involved a fingerprint-path hit; the remaining 355 retrieved through the same similarity path A2 uses (A2: 373/400 trajectories retrieved, all by similarity retrieval).
  NEW: Yet only 9 trajectories involved a fingerprint-path hit: 35 of 808 retrieved episodes, 4.3%.
- [0.69] OLD: The backend behind the similarity scores (embedding model or term-frequency fallback) was not logged per run (§7).
  NEW: The backend behind the similarity scores was not logged per run (§7).
- [1.0] OLD: The A1–A2 contrast is therefore not a pure fingerprint ablation.
  NEW: The A1–A2 contrast is therefore not a pure fingerprint ablation.
- [1.0] OLD: It is also a bound on what our null says about fingerprint designs in general.
  NEW: It is also a bound on what our null says about fingerprint designs in general.

## 5.4 Drift: a paired effect, neutral stale memory

- [1.0] OLD: On corrected labels, scored against the drift-adjusted SQL-only corrected golds of §3.2, it is **−7.4 points (−17.7…+2.5, not significant)**.
  NEW: On corrected labels, scored against the drift-adjusted SQL-only corrected golds of §3.2, it is **−7.4 points (−17.7…+2.5, not significant)**.
- [0.46] OLD: Drift is a real accuracy cost — about 11 points on original labels, 7 on corrected labels — not the halving that a naive cross-split comparison would suggest.
  NEW: It is not the halving that a naive cross-split comparison would suggest.
- [1.0] OLD: That number was an artifact of the scoring rule, not of agent behavior.
  NEW: That number was an artifact of the scoring rule, not of agent behavior.
- [0.56] OLD: On the 23 rename tasks the unadjusted corrected gold does not execute on the drifted database (22 of 23), so every corrected pass on the drifted side was false by construction, while the undrifted side scored normally.
  NEW: On the 23 rename tasks, the unadjusted corrected gold does not execute on the drifted database (22 of 23).
- [1.0] OLD: Read the A4−A1 row as descriptive, not as an isolation of staleness.
  NEW: Read the A4−A1 row as descriptive, not as an isolation of staleness.
- [0.63] OLD: A4's frozen stores were not empty (16–22 episodes per run, §3.3), so the neutrality is not an empty-store artifact.
  NEW: A4's frozen stores were not empty: 16–22 episodes per run (§3.3).
- [1.0] OLD: Given the number of subset contrasts reported in this section, we read it as suggestive at most.
  NEW: Given the number of subset contrasts reported in this section, we read it as suggestive at most.
- [0.5] OLD: With 51 tasks the intervals are ±5–12 points, so a small stale-memory harm cannot be excluded; the hypothesized *direction* of harm, however, is not observed for the frozen-memory arm anywhere in the split.
  NEW: The hypothesized *direction* of harm, however, is not observed for the frozen-memory arm anywhere in the split.

## 5.5 Replication on an open-weight model: the memory null is not a single-model artifact

- [0.36] OLD: On corrected labels (49 tasks), A1−A0 is +3.6 points (0.0…+8.7), an interval that touches zero and is not a significant effect, and A3−A0 is +2.6 (−6.1…+11.2).
  NEW: That interval touches zero and is not a significant effect.
- [0.38] OLD: On the 15 changed-gold tasks alone, the replication's corrected A1−A0 is exactly 0.0 (every per-task paired difference is zero), so the replication null is likewise not a dilution artifact.
  NEW: So the replication null is likewise not a dilution artifact.
- [1.0] OLD: Two caveats qualify the replication, and we report both.
  NEW: Two caveats qualify the replication, and we report both.
- [0.43] OLD: First, Qwen's memory store was thin: its Session-1 acquisition rate was **0.132 — 27 execution-verified episodes from 205 agent-observed failures** (execution errors or verifier rejections); a further 32 Session-1 failures were silent, wrong results the agent never detected, and never entered acquisition.
  NEW: A further 32 Session-1 failures were silent: wrong results the agent never detected, and never entered acquisition.
- [0.44] OLD: The replication's A3 null therefore cannot be read as a clean refutation of mini's original-label A3 win, but the corrected-label A3 contrast is not significant in either model (+8.2 mini, +2.6 replication), so the label-sensitivity finding is consistent across models.
  NEW: The replication's A3 null therefore cannot be read as a clean refutation of mini's original-label A3 win.
- [1.0] OLD: It does not move the memory contrast.
  NEW: It does not move the memory contrast.

## 5.6 Verifier ablation: the self-verifier is a net harm, and the null is not its artifact

- [1.0] OLD: First: the verifier is not a hidden helper.
  NEW: First, the verifier is not a hidden helper.
- [1.0] OLD: Only the A0 figure is a pure verifier effect.
  NEW: Only the A0 figure is a pure verifier effect.
- [1.0] OLD: That condition carried a structural caveat, which we state plainly.
  NEW: That condition carried a structural caveat, which we state plainly.
- [0.57] OLD: Its A1 store was thin (2–3 episodes per run, with retrieval in only 18 of 100 Session-2 trajectories per run — 72 of 400 pooled).
  NEW: Retrieval occurred in only 18 of 100 Session-2 trajectories per run, 72 of 400 pooled.
- [0.5] OLD: Without verifier rejections, the only acquisition events are execution-error recoveries (11 in 400 Session-1 trajectories; this model's failures are mostly silent).
  NEW: Without verifier rejections, the only acquisition events are execution-error recoveries.
- [1.0] OLD: The well-stocked store does not beat the thin one.
  NEW: The well-stocked store does not beat the thin one.
- [0.44] OLD: Store size was therefore not the binding constraint: the null without the verifier holds with a thin store and with a full one.
  NEW: Store size was therefore not the binding constraint.
- [1.0] OLD: What the transplant does not change is the store's provenance.
  NEW: What the transplant does not change is the store's provenance.
- [1.0] OLD: Its episodes are still only failures the agent detected and self-repaired, harvested under the verifier (§7).
  NEW: Its episodes are still only failures the agent detected and self-repaired, harvested under the verifier (§7).

## 5.7 Reliability: pass^k

- [0.45] OLD: The replication's point estimate is exactly 0.0 at pass^4 as well as at pass@1, but an observed 0.0 is not proof of equivalence.
  NEW: But an observed 0.0 is not proof of equivalence.
- [1.0] OLD: A resolution caveat applies.
  NEW: A resolution caveat applies.
- [0.5] OLD: These rows bound large reliability effects; they do not estimate small ones.
  NEW: These rows bound large reliability effects.
- [0.47] OLD: The table's drift row is a secondary comparison on the drift split, not part of the frozen primary contrast.
  NEW: It is not part of the frozen primary contrast.

## 6. Discussion

- [1.0] OLD: First, **episodic failure memory does not improve Text-to-SQL accuracy under attempt-matched comparison on structurally similar recurring-task pairs**.
  NEW: First, **episodic failure memory does not improve Text-to-SQL accuracy under attempt-matched comparison on structurally similar recurring-task pairs**.
- [1.0] OLD: No statistically detectable difference appears at pass^k for k = 2 and 4 either, at the resolution four runs per task afford (§5.7).
  NEW: No statistically detectable difference appears at pass^k either, for k = 2 and 4, at the resolution four runs per task afford (§5.7).
- [0.5] OLD: That repeated-run design is not merely good practice: Zhao (2026) shows single-run time-horizon curves cannot identify within-task hazard, and that, within this model, repeated runs restore identification under conditional independence — by analogy, the premise our four-runs-per-task design and pass^k reporting rest on: repeated runs carry information that single runs do not.
  NEW: By analogy, that is the premise our four-runs-per-task design and pass^k reporting rest on: repeated runs carry information that single runs do not.
- [1.0] OLD: Whatever limits this agent on Session-2 tasks, it is not a lack of remembered failures.
  NEW: Whatever limits this agent on Session-2 tasks, it is not a lack of remembered failures.
- [0.6] OLD: Within the similarity band studied (all pairs structurally similar, distances 0.086–0.307), the null does not vary with pair distance.
  NEW: Within the similarity band studied, the null does not vary with pair distance.
- [0.52] OLD: So "the pairs were not similar enough" is not supported as an explanation inside this band; the near-duplicate regime below distance 0.10 was excluded by design and remains untested (§7).
  NEW: So "the pairs were not similar enough" is not supported as an explanation inside this band.
- [0.54] OLD: Our data suggests candidate mechanisms but does not adjudicate them: retrieved episodes acting as distractors (+22% tokens for no gain), or Session-2 failures dominated by classes memory cannot fix (e.g., F7 answer-shape errors).
  NEW: The candidates include retrieved episodes acting as distractors (+22% tokens for no gain), and Session-2 failures dominated by classes memory cannot fix, such as F7 answer-shape errors.
- [1.0] OLD: Adjudicating them would require arms this study did not run: oracle retrieval of the known-relevant episode, and injection of random episodes as a placebo.
  NEW: Adjudicating them would require arms this study did not run: oracle retrieval of the known-relevant episode, and injection of random episodes as a placebo.
- [0.82] OLD: Second, **evaluation hygiene is not a formality; it changes the answer.** The same 49 tasks, scored two ways, produce a significant +10.2-point method win and a non-significant +8.2-point margin; on the full primary set, the original-label win is +9.8.
  NEW: Second, **evaluation hygiene is not a formality; it changes the answer.** The same 49 tasks, scored two ways, produce a significant +10.2-point method win and a non-significant +8.2-point margin.
- [0.3] OLD: Third, **drift costs accuracy directly, and no stale-memory harm was observed at this scale.** Measured properly (paired, on identical tasks, on the 51 valid drift tasks), drift costs −11.3 points on original labels, significant, and −7.4 points on corrected labels, not significant.
  NEW: On corrected labels, drift costs −7.4 points, not significant.
- [0.5] OLD: What it measures is narrower: drift itself costs about 11 points on original labels, and the pre-drift memory expected to poison post-drift behavior did not detectably do so.
  NEW: And the pre-drift memory expected to poison post-drift behavior did not detectably do so.

## 7. Limitations and threats to validity

- [1.0] OLD: - **Scope.** All results use one benchmark (BIRD Dev), one task family (Text-to-SQL), and two non-frontier models (gpt-5-mini-2025-08-07; Qwen2.5-Coder-32B-Instruct).
  NEW: - **Scope.** All results use one benchmark (BIRD Dev), one task family (Text-to-SQL), and two non-frontier models (gpt-5-mini-2025-08-07; Qwen2.5-Coder-32B-Instruct).
- [0.35] OLD: The title's claim is scoped accordingly: it concerns episodic failure memory of the form tested here, on BIRD.
  NEW: The title's claim is scoped accordingly.
- [1.0] OLD: - **Representation scope.** The memory tested is verbatim replay of raw episodic traces.
  NEW: - **Representation scope.** The memory tested is verbatim replay of raw episodic traces.
- [1.0] OLD: At n = 49 those intervals exclude only large effects.
  NEW: At n = 49, those intervals exclude only large effects.
- [0.61] OLD: Eight of the 49 corrected-label tasks have golds that differ between that file and the SQL-only corrections file (§3.1); the earlier reported A3 corrected margin of exactly 0.0 was an artefact of that mismatch.
  NEW: Eight of the 49 corrected-label tasks have golds that differ between that file and the SQL-only corrections file (§3.1).
- [0.55] OLD: All corrected-label contrasts in this version are rescored against the SQL-only corrections, matched to the inputs the agents received (Amendment A16, 2026-11-24; §3.1).
  NEW: All corrected-label contrasts in this version are rescored against the SQL-only corrections.
- [0.71] OLD: The memory contrasts (A1−A0, A2−A0) moved by at most 0.51 points under the rescoring; the A3 contrasts moved more, as §5.2 reports.
  NEW: The memory contrasts (A1−A0, A2−A0) moved by at most 0.51 points under the rescoring.
- [0.31] OLD: The SQL-only A3−A0 margin turns on a single task (q356, card_games), whose gold and predictions take ~0.1 s of CPU but were interrupted by the 10-second wall-clock deadline during a loaded rescoring run, moving the margin from +8.2 to +6.1 in that run.
  NEW: The SQL-only A3−A0 margin turns on a single task (q356, card_games).
- [0.44] OLD: The reported +8.2 is what the harness executor reproduces whenever executions complete; the margin's interval already spans zero, and this fragility is an additional reason not to over-read it.
  NEW: The reported +8.2 is what the harness executor reproduces whenever executions complete.
- [0.45] OLD: - **Drift power, defects, and scoring.** Fifty-one valid drift tasks yield ±5–12-point intervals, so small stale-memory effects in either direction are not excluded.
  NEW: So small stale-memory effects in either direction are not excluded.
- [0.39] OLD: The corrected-label drift view scores against SQL-only corrected golds adjusted by the same operator transforms as the original golds, each validated by execution (§3.2, §5.4).
  NEW: The corrected-label drift view scores against SQL-only corrected golds.
- [0.69] OLD: Drift rescoring executes predictions and golds with a 90-second limit; the 15-second limit A6 used does not reproduce A6's own published drift contrasts on this machine (§3.2).
  NEW: The 15-second limit A6 used does not reproduce A6's own published drift contrasts on this machine (§3.2).
- [0.59] OLD: The operator mix itself (23 of 60 renames) is an author-chosen stress test, not a sample from any observed distribution of schema evolution.
  NEW: The mix is not a sample from any observed distribution of schema evolution.
- [1.0] OLD: - **Fairness notion.** The headline A1−A0 contrast is attempt-matched, not token-matched.
  NEW: - **Fairness notion.** The headline A1−A0 contrast is attempt-matched, not token-matched.
- [0.6] OLD: The imbalance favors the memory arm, so it cannot explain the null.
  NEW: So it cannot explain the null.
- [0.52] OLD: But "compute-fair" in this paper means attempt-matched comparisons with complete token accounting; exact token equality is achieved only for the A1–A2 contrast (3,463 vs 3,506).
  NEW: Exact token equality is achieved only for the A1–A2 contrast: 3,463 against 3,506.
- [0.41] OLD: A related identifiability limit concerns retrieval itself: the traces record only each retrieved episode's fingerprint key and failure class, and fingerprints key on failure properties rather than task identity, colliding across tasks, so whether the paired Session-1 episode was among a trajectory's retrieved episodes cannot be determined exactly post hoc.
  NEW: So whether the paired Session-1 episode was among a trajectory's retrieved episodes cannot be determined exactly post hoc.
- [0.7] OLD: It is bounded between 38% (unambiguous fingerprints only) and 100% (fingerprint-level membership) of the 100 eligible trajectories; the paired fingerprint is first in the retrieved list in 83%.
  NEW: It is bounded between 38% (unambiguous fingerprints only) and 100% (fingerprint-level membership) of the 100 eligible trajectories.
- [1.0] OLD: Retrieval-relevance claims finer than these bounds are not identifiable from the study's traces.
  NEW: Retrieval-relevance claims finer than these bounds are not identifiable from the study's traces.
- [0.5] OLD: It cannot contain remediations the agent could not discover, which are arguably the cases where memory would add most.
  NEW: It cannot contain remediations the agent could not discover.
- [1.0] OLD: Three quarters of the self-approved store, on original labels, consists of repairs that execute but do not reproduce the gold result.
  NEW: Three quarters of the self-approved store, on original labels, consists of repairs that execute but do not reproduce the gold result.
- [0.32] OLD: Both subsets are adversely selected — a task enters them only if its Session-1 partner failed and was repaired — so neither figure is a causal retrieval effect; they show that even correct paired content, where it can be identified, delivered no measurable gain.
  NEW: A task enters them only if its Session-1 partner failed and was repaired.
- [0.6] OLD: Secondary and subset contrasts (drift subsets, pass^k, changed-gold sensitivities) should be read as exploratory.
  NEW: Secondary and subset contrasts should be read as exploratory.
- [1.0] OLD: Only the §5.1 primary contrast is confirmatory.
  NEW: Only the §5.1 primary contrast is confirmatory.
- [0.65] OLD: - **Regime.** Pair distances (0.086–0.307, median 0.209) represent moderate recurrence; the near-duplicate regime (distance < 0.10) is represented only by 3 recall-control pairs excluded from the primary metric.
  NEW: The near-duplicate regime (distance < 0.10) is represented only by 3 recall-control pairs, excluded from the primary metric.

## 8. Conclusion

- [0.54] OLD: Under a frozen protocol, under attempt-matched comparison with full token accounting, against both original and audited labels, episodic failure memory did not help a Text-to-SQL agent on BIRD.
  NEW: Under a frozen protocol, episodic failure memory did not help a Text-to-SQL agent on BIRD.
- [1.0] OLD: Under drift, stale memory also did not hurt.
  NEW: Under drift, stale memory also did not hurt.
- [0.53] OLD: The study's one apparent win was not robust to corrected labels on the identical tasks (from +10.2 significant to +8.2 non-significant), shrank to +1.3 points against the verifier-matched baseline, and its replication under an enforced token cap was not significant on either label view.
  NEW: The study's one apparent win was not robust to corrected labels on the identical tasks: from +10.2 significant to +8.2 non-significant.

## Artifact availability

- [0.75] OLD: are third-party artifacts used under their respective licenses and are not redistributed.
  NEW: They are used under their respective licenses and are not redistributed.


## Appendix B — manually mapped caveats (MD, 27 items)

Each item: original sentence (truncated) → its location and form in the rewrite.
All were verified present in the deployed named MD on 2026-11-29.

1. Abstract, thin-store replication sentence → Abstract: "The null replicates exactly on an open-weight model: 0.0 points (−4.6…+4.6). That model's memory store was thin; its acquisition rate was 0.132 (§5.5)." (one sentence split into three)
2. Abstract, paired-control drift sentence → Abstract: "Drift itself does hurt. A paired control on identical tasks puts the drift effect at −11.3 points on original labels (−19.6…−3.9). On corrected labels, the effect is −7.4 points (−17.7…+2.5)…"
3. §2, incident-memory coverage sentence → §2 Agent memory: "…mines fingerprint-conditioned playbooks from ITSM traces and covers 84.3% of held-out incidents (Agrawal & Babu, 2026). But it stores human incident histories, not an agent's self-acquired repairs."
4. §3.1, label-status sentence → §3.1, restructured as the L1–L4 list ("Because label quality is a variable in this study, every task carries a label status:").
5. §3.3, shared base-agent sentence → §3.3 opening: "Arms A0, A1, A2, and A4 share one base agent. The agent takes schema + evidence + question and generates SQL…" (split)
6. §3.3, A3 sentence → §3.3: "A3 does not share this agent. It generates three candidates from a single prompt each, with no error feedback and no retry…"
7. §3.5, blind-coding sentence → §3.5: "The failure classes were derived by blind open coding of dry-run traces, then frozen before the study. Two annotators coded the traces, with 6/6 per-task primary-defect agreement on the local-model run…"
8. §4, token-fairness sentence → §4 Analysis: "Token fairness is reported dually: attempt-matched (same step limits) and token-measured (actual mean tokens per trajectory per arm). Token-matching is treated openly as an approximation."
9. §4, "compute-fair" definition → §4 Analysis: ""Compute-fair" in this paper names exactly that combination: attempt-matched comparisons with complete token accounting. It does not name exact token equality between arms (§7)."
10. §5.1, GO-criterion sentence → §5.1 text + contrasts table: "The pre-committed GO criterion was +12 points, with the interval excluding zero. It fails by a wide margin. The interval also rules out any true gain larger than ≈2 points in this regime."
11. §5.1, tertile sentence → §5.1 stratified sentence and contrasts-table rows (near/mid/far).
12. §5.2, difference-in-differences sentence → §5.2: "A paired difference-in-differences bootstrap puts the label-attributable change at −2.0 points [−8.2, +4.6]. So attenuation itself is not statistically demonstrated…"
13. §5.2, fan-out re-analysis sentence → §5.2: "A post-hoc re-analysis of the stored traces against Mahran's BIRD-FanOut lists checks a fan-out explanation of the attenuation. In that explanation, joins repeat rows and inflate aggregates…"
14. §5.5, replication-scope sentence → §5.5: "We replicated the repeated-failure split on Qwen2.5-Coder-32B-Instruct via OpenRouter. The arms were A0, A1, and A3; A2 and drift were not replicated…"
15. §5.5, F9 parenthetical → §5.5 first-caveat paragraph (parenthetical split into short sentences; byte-identical resubmission, F9 repair loop).
16. §5.5, cap-truncation sentence → §5.5: "Second, the enforced whole-trajectory cap *truncated* A3 rather than matching it. Fully 89% of A3 trajectories hit the cap fallback…"
17. §5.5, "spans two models" sentence → §5.5: "Taken together, the failure-memory null now spans two models, two token regimes, and two very different acquisition rates…"
18. §5.7, pass^k framing sentence → §5.7 opening sentences + Table 2 caption (estimator, paired differences, original labels, 97 primary tasks).
19. §5.7, Qwen pass^4 sentence → §5.7: "Qwen's pass^4 (0.567) barely drops from its pass^1 (0.583). But the replication ran at temperature 0. The main study sent no sampling parameters (§4, §5.5). So the consistency gap cannot be attributed to the model alone…"
20. §5.7, corrected-labels pass^k sentence → §5.7: "On corrected labels, mini's A1−A0 is −2.7 at pass^2 (−10.9…+5.1) and −4.1 at pass^4 (−16.3…+6.1). Again, there is no detectable difference."
21. §7 Scope, frontier-untested sentence → §7 Scope item: "Whether failure memory helps frontier-scale models is untested. So are other data tasks (analytics, data engineering) and other benchmarks."
22. §7 Representation scope sentence → §7 Representation scope item (split into short sentences; distilled/abstracted memory untested here, §2).
23. §7 Corrected-label coverage, A3 attenuation sentence → §7 item: "The A3 margin attenuates under corrected labels: from a significant +10.2 to a non-significant +8.2, on the same 49 tasks. Against the verifier-matched baseline it shrinks further…"
24. §7 Drift item, unadjusted-view sentence → §7 item: "An unadjusted corrected view is not a fallback option. Its golds fail to execute on renamed schemas. And it manufactured a spurious −15.4-point drift effect in an earlier analysis of this study."
25. §7 Embedding logging gap item (long sentence) → §7 item, split: "Retrieval embeddings were produced by a local model when it was available: Qwen2.5-Coder-3B via Ollama. A hashed term-frequency fallback sits in the harness otherwise…"
26. §7 Store survivorship, precision sentence → §7 item: "A post-hoc audit of the 100 acquired Session-1 episodes against gold finds episode precision of 24.0% against original labels. The audit was never used in acquisition. The count is 24 of 100 episodes, with a Wilson 95% CI of 16.7…33.2…"
27. §7 Store survivorship, downstream-split sentence → §7 item: "The downstream split is consistent with §5.1. On the Session-2 trajectories whose paired Session-1 episode was among the correct 24, A1 and A0 pass identically: 41.7% each…"

## Addendum 2026-11-29 (evening) — Abstract paragraph regrouping

Mohan, viewing the Word doc, found the abstract long and fragmented: the clarity rewrite had split it into 16 micro-paragraphs (22–84 words each). Fix applied to the Markdown versions only (PVLDB tex abstract is a single block; untouched): the 16 paragraphs were regrouped into 6 thematic paragraphs (assumption+conditions+headline; memory tested+primary numbers; replication+pass^k; drift split+stale memory+drift effect; generate-and-select+label story+withdrawal+verifier-matched; ablation+artifacts+conclusion), joining existing paragraphs in order with NO sentence changed. Verification on every copy: whitespace-normalized abstract text identical before/after (implies sentence multiset identical; explicit check on the master: 65 = 65 sentences), numeral-token multiset identical (69 tokens), word count identical (757). Applied to all 6 MD copies (named master, anonymous master, both arXiv .src MDs, both reviewer-package MDs). Rebuilt: arXiv named PDF 27 pp MD5 70d86f9cae387f9d94d3a57e958aae27; arXiv anonymous PDF 27 pp MD5 a9bae79688bda424c0e6102d0238eb1a (Author metadata empty, 0 identifying strings); reviewer package zip MD5 fa72646d8abd73638cda69918397f3bb (36 entries, package PDF updated to the new anonymous PDF); Word docx regenerated, abstract = 6 paragraphs, byline break + core title/author re-applied and verified, MD5 8aad661062ad552c78030b0c8286af01.

## Addendum 2026-11-29 (evening, later) — Body wall-of-text paragraph splits

Mohan asked "How about all other sections" after the abstract regrouping. Parent audit: the body was normally paragraphed except four wall-of-text paragraphs. Fix applied to the Markdown versions only, same discipline as the abstract (sentences byte-identical, only paragraph breaks added; bold lead-in kept on the first resulting paragraph only):

- §2 "**Agent memory.**" 698 words, 1 para → 4 paras (108 / 139 / 252 / 199): canonical mechanisms + mixed general-domain evidence / memory-as-liability line + our episodic-replay form and its scope limits / the two August 2026 Text-to-SQL studies, ungated self-vote, MEM-SQL + Memo-SQL, self-approved-storage sentence / incident memory, ExpGuard, closing gap sentences.
- §3.2 "**Drift split.**" 585 words, 1 para → 3 paras (83 / 136 / 366): construction + Figure 1 / scoring views and the drift-adjustment construction / the nine defective tasks, post-hoc audit, adjustment-not-optional, 90-second-limit disclosure.
- §3.2 "**Repeated-failure split.**" 311 words, 1 para → 2 paras (146 / 165): construction, similarity definition, session rules / recurrence scoping notes and post-hoc recurrence measurement.
- §4 "**Model and harness.**" 395 words, 1 para → 3 paras (108 / 230 / 57): model and decoding / scorer mechanics / prompt release and costs.

§5.1 (approved sample structure), §7 (bold-labelled list), and all other sections untouched. Verification on every MD copy: whitespace-normalized whole-document text identical before/after; sentence multiset identical; numeral-token multiset identical; total word count unchanged (named 12,758 by split count); paragraph count +8 per copy; re-joining each split group reproduces the original paragraph exactly. Applied to all 6 MD copies (named master, anonymous master, both arXiv .src MDs, both reviewer-package MDs).

Rebuilt: arXiv named PDF 27 pp MD5 a377053561375e64afc919f4cea6ee9c; arXiv anonymous PDF 27 pp MD5 7d2a2fac000b4218caa672dbbf7f6cb0 (Author metadata empty, 0 identifying strings in full text, figures embedded, title p. 1 on both). Splice pipeline re-validated: splicing the pre-fix MDs reproduces the previous .tex files byte-for-byte, and the new .tex files are whitespace-normalized-identical to the old. Reviewer package zip MD5 cd9bcc151eddda4fa15d2c39ef2dc2a8 (36 entries; package anonymous PDF updated). Word docx regenerated, normalized text identical to previous docx, abstract = 6 paragraphs, byline break + core title/author re-applied and verified, MD5 651997d96f5572613f69ddf0fec24bc6.

PVLDB tex — CHECKED, NOT CHANGED (12 pp ceiling, zero slack): the corresponding passages are also single paragraphs in main.tex — §2 Agent memory ~606 words, §3.2 Drift split ~471 words, §4 Model and harness ~362 words, §3.2 Repeated-failure split ~252 words. Splitting them in tex would add vertical space the budget does not have; reported to Mohan for information only.
