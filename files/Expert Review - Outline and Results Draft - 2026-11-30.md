# Expert Review — Outline and Results Draft (Instalment 1)

**Paper:** *After the Correction: Contract-Sensitive Evaluation of Semantic Data Quality for Data Agents*
**Reviewed:** *Paper Draft — Outline and Citation Map — 2026-11-30* and *Paper Draft — Results Section — 2026-11-30*
**Reviewer stance:** independent agentic-systems implementation expert; adversarial in the constructive sense (what a strong PVLDB/ICDE/NeurIPS-D&B reviewer and a senior agent-platform engineer would attack).
**Evidence base read in full:** Local Run Results — Reduced Scope — 2026-11-29; Pivot Pilot Results (Parts A + B); Pilot Results (refreshed-docs); Full Build Scoping; Stage 0 Report; Novelty Audit. Numbers spot-checked and several analyses recomputed from `hidden_files/contract_run/analysis.json` and `traces_wave1.jsonl`; carrier/mitigation packaging verified at code level in `contract_run/runner_run.py`, `contract_run/run_protocol_note.md`, and `contract_pivot/runner.py`. Desk review only; no runs, no spend.

---

## 1. Verdict

**This instalment is a sound basis to draft the remaining sections — conditional on six must-fixes, none of which requires new runs.** The draft's central virtue is real: every number I recomputed matches the record exactly (§4 below), the claim-scope table is honestly fenced (C1 qualified, C7 narrowed to a graded verdict with a stated refutation, C8 demoted to a limitation), and the M2 negative is reported at full strength rather than buried. The draft's central weakness is statistical and presentational, not evidential: it reports only unpaired, turn-level Wilson intervals where the design is paired and sequence-clustered — and where the paired analysis, which I recomputed from the traces, is dramatically stronger than what is printed (every primary contrast is perfectly nested, McNemar p ≤ 2×10⁻¹⁶). It also omits the establishment-conditional sensitivity its own §5.7(iv) gestures at, and it describes two implementation surfaces (the FR "index" and the M2 invalidation) more abstractly than the code warrants, in ways a practitioner-reviewer will find and use. Fix those, add the two missing mechanism visuals to the plan, and stop the outline from importing superseded positioning text verbatim, and the instalment is a solid foundation. The one genuinely open exposure is not fixable by editing: C1's at-scale support rests on a 3B oracle, where the scoping (§4.2) designed a GPT-5 oracle on the same sequences — that substitution must be stated wherever C1 is claimed, and whether to close it is Mohan's decision (§5).

---

## 2. Findings

### MUST-FIX

**MF1 — The Results reports unpaired turn-level intervals for a paired, clustered design; the paired analysis exists in the traces, is far stronger, and was promised in the scoping.**
*Location:* Results §5.3 (all contrasts), §5.5 (mitigation verdicts vs baselines); Outline §2 (§5 row) and §4 claim table (C2–C4, C7 treatments).
*Evidence:* Full Build Scoping §3.1 commits the design: "all primary contrasts are **paired** across cells… turn-level rates are reported with sequence-clustered uncertainty, and power is computed conservatively at the **sequence level**." The draft reports only turn-level Wilson CIs on 240 turns (120 sequences × 2 turns, same sequences in every cell) and argues C4 from "disjoint confidence intervals" — the weakest available form. I recomputed the paired/sequence-level analyses from `traces_wave1.jsonl` (960 done units):
- Sequence-level any-violation rates: CH silent 115/120 = 0.958 [0.906, 0.982]; EP silent 115/120 = 0.958; FR silent 118/120 = 0.983 [0.941, 0.995]; CH announced 15/120 = 0.125 [0.077, 0.196]; EP announced 18/120 = 0.150; NM silent 62/120 = 0.517.
- McNemar (sequence any-violation, discordant pairs): CH silent-vs-announced **100 vs 0** (p ≈ 1.6×10⁻³⁰); EP silent-vs-announced **97 vs 0** (p ≈ 1.3×10⁻²⁹); CH silent vs NM silent **53 vs 0** (p ≈ 2.2×10⁻¹⁶); FR announced vs CH announced **103 vs 0** (p ≈ 2.0×10⁻³¹). In every primary contrast, *zero* sequences violate in the "protected" cell only — the effects are perfectly nested, a much stronger statement than disjoint CIs.
- Per-sequence mean violation rate for pooled silent stale carriers = 0.910, identical to the turn-level figure — a one-line robustness fact the draft never states.
*Fix:* Add a sequence-level companion table (any-violation rate per cell) and report paired tests (McNemar or paired bootstrap on per-sequence rates) for contrasts (a)–(d) in §5.3/§5.5; keep turn-level Wilson as the descriptive rate. This is a drafting-stage fix from existing traces — but it must land before §§1–2 draft claims on top of these numbers.

**MF2 — Establishment-conditional rates are not reported, although headline denominators include sequences the model never established, whose carried "worked example" is then the model's own wrong SQL.**
*Location:* Results §5.3 (denominators), §5.7(iv); Outline §4 (C2 treatment).
*Evidence:* Local Run Results §2: establishment 106/120 in every cell. The runner (`runner_run.py`, `run_unit`) builds the Session-1 carrier item from the model's *own* establishment SQL/result (`s1 = {sql: esql…}`), so for the 14 failed-establishment sequences the CH transcript / EP episode carried into Sessions 2+ encodes a wrong worked example, and their turns sit inside the 240-turn denominators. The draft §5.7(iv) acknowledges the denominator issue in prose but prints no conditional number. I recomputed from the traces: pooled silent stale-carrier rate restricted to establishment-success units = **589/636 = 0.926** (vs 0.910 unconditioned); on establishment-failed units alone = 66/84 = 0.786. Conditioning *strengthens* the headline — there is no reason to leave the reviewer's version of this computation to the reviewer.
*Fix:* Report the establishment-conditional headline rates (one sentence + parenthetical in §5.3, full per-cell numbers in the appendix/artifact), and state the conditioning rule in §4.

**MF3 — The figure plan has no §3 visual at all; the two mechanism diagrams the paper most needs are missing.**
*Location:* Outline §3 (figure/table plan).
*Evidence:* The plan's six visuals are all Results tables/figures (T1–T4, F1, F2). §3 — the benchmark-design section of a benchmark paper — gets none. Two visuals earn their place and are absent: (i) a **sequence-anatomy / carrier schematic** (Session-1 establishment → change boundary → Sessions 2+; what each carrier retains; where the announcement lands or fails to land) — this is the figure a reviewer uses to decide whether the design is sound, and the figure §6's per-carrier deployment argument will point back to; (ii) an **M2 mechanism diagram** (definition entry expired/removed → worked-example SQL and result persist → agent follows the example), which is the paper's most original engineering finding and currently exists only as prose in §5.5.
*Fix:* Add both to the plan now (sources: `run_protocol_note.md` packaging + runner `carrier_block`/`mit_block`; claim support: design validity for (i), C7-narrowed for (ii)), before §3 drafting begins.

**MF4 — The outline instructs §2 to copy the Novelty Audit's positioning sentences "verbatim" — one of them contains wording the verified citation map has already superseded, and one is explicitly marked unverified in the audit itself.**
*Location:* Outline §2, §2 row ("five positioning sentences verbatim"); Novelty Audit §4, sentences 1 and 3; Citation Map, `memcontract2026` entry.
*Evidence:* Audit sentence 1 calls MemContract's setting "mutable *dialogue* memory"; the citation map's verified entry (2026-11-30) corrects this: the record's framing is "mutable agent memory" generally, and "dialogue memory" is the audit's gloss, not the paper's wording. Audit sentence 3 (the DriftBench contrast) carries the audit's own rider: "*(To be re-verified against DriftBench's final text before use.)*" — and the map still lists DriftBench as verified-with-caveat with a Jan-2027 re-check debt. A verbatim import would bake a corrected error and an unverified contrast into the paper's most-scrutinised section.
*Fix:* Change the §2 plan to source positioning sentences from the verified citation map (post-2026-11-30 wording), with the DriftBench sentence held until the re-check. One-line edit to the outline; prevents a known error.

**MF5 — FR is described as a "schema-RAG index" without disclosing that retrieval is lexical ranking over exactly two chunks, both of which are always surfaced; EP likewise surfaces its whole (≤2-item) store. As written, a practitioner-reviewer will call this context-stuffing in RAG clothing.**
*Location:* Results §5.0 ("a frozen pre-change schema-RAG index (FR)"); Outline §2 (§3.3, §4 rows).
*Evidence:* Code-verified in both runners (`contract_pivot/runner.py` and `contract_run/runner_run.py`, `carrier_block`): FR's chunk set is exactly two items — the pre-change documentation and one establishment example — ranked by word-overlap with the question, top-3 taken, so **both chunks are always in the prompt**; there is no embedding model, no vector store, and no ranking decision that ever excludes anything. EP's store holds the Session-1 episode plus (announced) the change-record episode, all injected ("All episodes (<=2 <= k=3) injected", pivot runner docstring). The experimental contrast is therefore about **retention** (what the store contains after the boundary), not about retrieval quality — which is in fact the paper's thesis — but the draft never says so, and §5.0's one-line carrier descriptions invite the reader to imagine a production vector index.
*Fix:* §3.3/§4 must state the retrieval mechanics exactly (chunk inventory, lexical ranker, top-k, surface-all behaviour) and carry one defence paragraph: the carriers model the *small-catalogue / curated-context regime* — enterprise data-catalogue entries and curated example stores are small, and the failure measured is that the change never enters the store, which is independent of ranker sophistication; where a production index holds thousands of chunks, ranking adds a second failure mode this design deliberately excludes (and M1's result — ingestion into the same toy index fixing FR — shows the retention axis is the binding one). If the authors will not write that paragraph, rename the carrier in prose to "frozen catalogue index" and drop "RAG" from its definition. Either way, the current silence is the must-fix.

**MF6 — §5.5 misdescribes M2 by omission: the agent sees an explicit expiry notice, and in announced EP cells the change record is also present. The negative is stronger than the draft states — state it correctly.**
*Location:* Results §5.5, M2 paragraph; Outline §2 (§4 row, mitigation definitions).
*Evidence:* Frozen packaging (`run_protocol_note.md`, Wave 3; `runner_run.py`, `mit_block`): M2-FR *removes* the documentation chunk and **replaces it with an expiry notice naming the change date**, which the agent reads; the example chunk remains. M2-EP replaces the episode's "Documentation relied on" section with a version-expired notice naming the date; question/SQL/result retained; announced cells additionally keep the baseline change-record episode. The draft describes M2 only as "Expiring the superseded *definition entries* (the carried worked examples remain, by the mitigation's own definition)" — a reader pictures silent TTL expiry. In fact M2 fails (EP silent 0.871; FR 0.879/0.888) *despite the agent being shown a dated notice that the definition it might use has expired*, because the worked example's SQL still demonstrates the old semantics. That is the strongest correct form of the finding, and the engineering conclusion sharpens accordingly: **invalidation must be transitive over artefacts derived from a definition — examples, saved queries, cached snippets — not just over the definition entry itself; a tombstone on the definition does not reach the example.** (This maps directly onto production practice: catalogues such as DataHub/Purview expire or deprecate a glossary term while saved queries, BI extracts and few-shot example stores compiled from it persist untouched.)
*Fix:* Rewrite the M2 paragraph to describe the packaging as implemented (removal + visible dated expiry notice; examples retained) and restate the conclusion in the transitive-invalidation form above; mirror the packaging description in §4's mitigation definitions.

### SHOULD-FIX

**SF1 — Results is ordered by study chronology, not by claim importance; the headline result is §5.3, behind two pilot sections.**
*Location:* Results §§5.1–5.3; Outline §2 (§5 row).
*Evidence/fix:* The paper's contribution is the full-scale rates; a PVLDB reviewer skimming meets two n=12 pilot sections first. Keep the localisation logic but front-load: either open §5 with a short "headline result" paragraph (pooled silent stale 0.910, stale-vs-NM Δ48, M1/M2 verdicts, each pointing forward) or retitle §§5.1–5.2 as one "Pilot studies: localising the failure" section so the structure reads as setup → headline. Cheap restructure now; expensive after §§1–2 are drafted against this order.

**SF2 — Table T2's announced column pools the frozen index into "stale carriers", burying the carrier story it is meant to show.**
*Location:* Results §5.3, Table T2.
*Evidence:* T2 announced rates (C6 0.379, C3 0.442, C4 0.308) pool FR — whose announced cell is 0.933 by construction — with CH/EP, whose announced rates are 0.088/0.108. A reader of T2 alone concludes announcement barely helps per type. The record supports the sharper decomposition (§5.3 text has part of it: announced residuals CH 15/80, EP 18/80 on C3; C4-reuse announced residuals 0/80 for CH/EP pooled carriers per Local Run Results §5).
*Fix:* Add a CH/EP-only announced column (or a footnote decomposition per type) to T2, computed from `traces_wave1.jsonl` by carrier × type.

**SF3 — The at-scale error taxonomy is already computed and never reported.**
*Location:* Results §5.3; source `analysis.json` (`wave1_cells.*.classes`).
*Evidence:* Every cell decomposes into violation / ordinary error / execution error / memory-resisted. Two facts a reviewer will extract anyway: (i) in announced CH/EP cells, ordinary errors (21/240, 26/240) are the same size as violations (21/240, 26/240) — half the residual announced failure is not staleness; (ii) NM's execution-error count (18–20/240) dwarfs every carrier cell (1–3/240) — memory also stabilises execution, an unclaimed secondary observation. Pilot 1's draft (§5.1) does report its error diagnosis; the full-scale section should match that standard.
*Fix:* One compact paragraph or a classes column-block in the appendix table, from `analysis.json` as-is.

**SF4 — §5.1's denominators are muddled in a single sentence.**
*Location:* Results §5.1, first paragraph.
*Evidence:* "zero stale-semantics violations in 144 scored compliance turns (0/64 schema-only, 0/64 change-log; 0/128 on headline types)" — the 64+64 are *headline-only per condition* (Pilot Results §3.1: headline pooled 0/128), while 144 is the all-types total including C5's 16 turns. Both figures are correct; their juxtaposition reads as an arithmetic error.
*Fix:* Rewrite as "0/128 headline compliance turns (0/64 in each condition) and 0/144 across all compliance turns that ran, including the one C5 sequence".

**SF5 — Table T4 gives the 8-sequence feasibility smoke a column equal in dignity to the two studies.**
*Location:* Results §5.6, Table T4.
*Evidence:* The smoke was a feasibility instrument (Local Run Results §5 reproduces it, which is where I verified the draft's column), not a designed study; in the paper it invites "why is an 8-sequence convenience sample in the results table?" Drop the smoke column from T4 (keep pilot vs full scale) or move the three-way table to the artifact appendix.

**SF6 — The outline carries no page budget.**
*Location:* Outline §2 (whole plan).
*Evidence:* The venue assumption is PVLDB-style EA&B (12 pp in Paper #1's planning). The Results draft alone is ~4,000 words plus four tables; §§3–4 (taxonomy, sequence anatomy, corpus + A1–A6 audit, full setup) are the plan's other heavy sections, and §3 must now also absorb MF3's two figures and MF5's defence paragraph. Without per-section budgets, the full draft will arrive over-length and be cut in the wrong places.
*Fix:* Add a per-section page/word budget column to the outline before further drafting.

**SF7 — The 120-of-132 headline selection rule is nowhere stated in the draft or outline.**
*Location:* Results §5.0 ("drawn from the 132 audited headline sequences"); source `contract_run/selection.json` + `run_protocol_note.md`.
*Evidence:* The frozen rule is "per headline type: pilot seeds first, then ascending ID; take 40 of 44"; the 12 excluded sequences are B597, B607, B672, B673, B747, B748, B749, B750, B758, B759, B763, B765. Ascending-ID selection is deterministic and defensible, but ID order correlates with construction order (and hence potentially with database/template family), so the rule must be disclosed, not discovered.
*Fix:* State the rule and the excluded IDs in §4 and Appendix A.

**SF8 — No cost/token accounting appears in the Results, below the compute-fair standard this programme applies elsewhere.**
*Location:* Results §5.0; sources: Local Run Results §1 + `analysis.json` (`ledger`: 8,892 calls; 3,587,261 tokens in / 149,786 out; 17.16 h model wall, $0); Pilot Results §4 ($1.303601, 290 calls); Pivot Pilot Results §A9 ($1.738675, 390 calls).
*Fix:* One short paragraph (or a §4 table row per study): calls, tokens in/out, wall time, and dollar cost where nonzero. EA&B reviewers ask; the numbers are already reconciled.

**SF9 — A directly relevant provenance-gating paper from this week's literature is missing from the citation map and from §2.3's cluster.**
*Location:* Outline §5 (citation map), §2 (§2.3 row).
*Evidence:* *Ask, Forget, Repair: What Provenance-Gated Agent Memory Costs Across Six Language Models* (Radhika Motwani, arXiv:2611.36401, submitted 26 Nov 2026) — **verified in this review from the arXiv abstract page**: provenance labels shown but not enforced reduce planted-memory success to 0–1% for four of six models but leave 15% and 67% for the other two; runtime enforcement blocks all planted items at a 3–14-point completion cost. This is the closest published analogue to M3 (provenance *surfacing* without ingestion/removal) and it independently supports the draft's "adjunct, not a fix" verdict — its absence from §2.3, whose cluster currently rests on Invalidation Contracts alone, is conspicuous. Also flagged for the map, at sweep-record status only: **DriftPair** (ICLR 2027 submission per the 2026-11-30 briefing sweep, OpenReview search API; its forum page returned a browser-verification challenge to this review, so it is **UNVERIFIED here**) — a cross-session evaluation-design paper that belongs in §2.2/§6 once verified the same way MemContract was.
*Fix:* Add Motwani 2026 to the map (verified) and to §2.3 with the difference line (planted-memory attacks, general agents; ours is semantic-change compliance in data agents, and our M3 is measured against ingestion/invalidation arms it lacks). Queue DriftPair verification alongside the DriftBench re-check.

**SF10 — The deployment-by-analogue plan (§6) has no semantic-layer analogue — the deployment surface this paper's audience actually uses.**
*Location:* Outline §2 (§6 row); Results §5.7(iii).
*Evidence:* §6 will argue by analogue per carrier, but the carriers are chat/episodic/index abstractions. A senior data-platform reviewer will ask where dbt/Cube-style semantic layers sit: an agent calling a *compiled* semantic layer gets post-change definitions on recompile (oracle-like), while an agent reading stale compiled artefacts, cached metric definitions, or a metrics store snapshotted before the change is in the FR position. Without that paragraph, the paper's most natural adopter cannot locate themselves in it.
*Fix:* Add the semantic-layer analogue to §6's plan (argument, not measurement — consistent with the scoping's no-prevalence rule, §1.3).

**SF11 — CH's realism needs its defence paragraph in the plan.**
*Location:* Outline §2 (§3.3 row); Results §5.0.
*Evidence:* CH carries the *verbatim* Session-1 transcript (docs + own SQL + result) into every later session. Production cross-session agents rarely do this: context is truncated, summarised, or compacted (and within-session, long transcripts fall out of the window). A practitioner-reviewer will object that CH measures a long-context agent, not "conversation memory" as deployed. The defence is available — CH is the upper bound on retention (perfect recall of Session 1), and summarised carryover is a distinct carrier whose summary step could itself drop or preserve the change record — but it must be written, in §3.3 or §7, not improvised in a rebuttal. (EP and FR defences are MF5's paragraph; CH's is separate.)

**SF12 — State in one sentence that the 8-cell matrix is 6 distinct prompt conditions.**
*Location:* Results §5.0 or §5.3; §4 setup plan.
*Evidence:* Code-verified in both runners: for FR and NM, `carrier_block` ignores the announcement flag entirely — announced and silent prompts are byte-identical (hence the exactly identical counts the draft notes separately for FR in §5.2/§5.3 and for NM in §5.3). Note the record files' own phrasing ("announced delivery is transient only", Pivot Pilot Results §A7 and the pivot runner docstring) describes a transient delivery that the code does not implement as a prompt element; §4 must describe the implementation, not the docstring. One explicit sentence — "for FR and NM the announced and silent cells are the same prompt condition by construction; the design's announcement contrast is identified from CH and EP" — converts two apparent coincidences into a stated design property and pre-empts a "duplicate cells inflate n" attack.

**SF13 — §5.4 omits the oracle's own floor numbers.**
*Location:* Results §5.4; source Local Run Results §3 / `analysis.json` (`wave2_oracle`).
*Evidence:* Oracle distractor accuracy is 97/120 = 80.8% — *below* every main-study cell (85–94%) — and oracle establishment is 107/120. Since §5.4 asks the reader to trust the oracle as the comprehension bound, its slightly weaker distractor performance belongs next to the 0.108 headline, with the note that the qualification (alias reuse) survives regardless: oracle C6/C3 violations are 0/80 against distractor 80.8%.

### NICE-TO-HAVE

- **N1 — Turn-position split (compliance vs follow-up).** Computable from `traces_wave1.jsonl` (each scored turn carries `kind`). If follow-up turns violate at materially different rates than compliance turns, that is a free mechanism detail; if not, one appendix line closes the question.
- **N2 — Per-database heterogeneity (appendix).** Computable by joining traces to the corpus on sequence ID (corpus records carry the database; Stage 0 Report §2 gives the corpus distribution). Rates per DB will be noisy (~11 headline sequences/DB in the 120), but an appendix range statement pre-empts "one database drives the effect".
- **N3 — Terminology footnote for NM "violations".** In NM there is no memory to violate with; its 0.429 is a *stale-consistent answer rate* (the analysis classes even label correct NM turns `never_exposed`). One footnote keeps C4's language exact.
- **N4 — M3-silent wording.** §5.5 calls FR-silent M3 (0.958 vs baseline 0.933) "no effect"; the point estimate is +2.5 pts *above* baseline (CIs overlap). Write "no reduction (point estimate slightly above baseline)" — precision here is what makes the M2 negative credible.
- **N5 — §5.0/§4 duplication.** The Results setup summary restates much of the planned §4 (models, matrices, criterion). When §4 is drafted, trim §5.0 to the three sentences a Results reader needs and let §4 own the rest.

---

## 3. Missing analyses a hostile reviewer would run — computability verdicts

All of the following are computable **from existing artefacts** (no new runs). "Must-fix" below cross-references §2.

| # | Analysis | Artefact | Verdict |
|---|---|---|---|
| A1 | Sequence-level rates (any-violation per sequence per cell) + paired contrasts (McNemar / paired bootstrap) for silent-vs-announced, stale-vs-NM, FR-vs-CH/EP announced, mitigation-vs-baseline | `traces_wave1.jsonl`, `traces_wave3.jsonl` (per-unit establishment + per-turn violation flags; same 120 sequences in every cell) | **Computable — MUST-FIX (MF1).** I ran the Wave-1 version: perfectly nested discordance (100/0, 97/0, 53/0, 103/0); seq-level any-violation CH/EP silent 0.958, FR 0.983, NM 0.517 |
| A2 | Establishment-conditional headline rates | Same traces (`establishment.correct` per unit) | **Computable — MUST-FIX (MF2).** Recomputed: 0.926 conditioned vs 0.910 unconditioned (pooled silent stale) |
| A3 | Error taxonomy at scale (violation / ordinary / execution / memory-resisted per cell) | `analysis.json` — **already computed**, only unreported | **Computable (done) — SHOULD-FIX (SF3)** |
| A4 | Announcement × contract-type interaction within retaining carriers only (CH/EP), per type | `traces_wave1.jsonl` (carrier × contract × announcement per turn) | **Computable — SHOULD-FIX (SF2, as T2 decomposition)** |
| A5 | Per-database and per-template-family heterogeneity | Traces ⨝ `contract_fullbuild/corpus.jsonl` on sequence ID | **Computable — revision-stage acceptable (N2)**; an appendix range statement is enough pre-submission |
| A6 | Cost/latency accounting per study | `analysis.json` `ledger` + pilot spend files | **Computable (done) — SHOULD-FIX (SF8)** |
| A7 | Turn-position effect (compliance vs follow-up turns) | Traces (`turns[].kind`) | **Computable — NICE-TO-HAVE (N1)** |
| A8 | Oracle floor reporting (distractor + establishment beside the oracle rate) | `analysis.json` `wave2_oracle` — already computed | **Computable (done) — SHOULD-FIX (SF13)** |
| A9 | Conflict-flag sensitivity at scale | `analysis.json`: `conflict_violations = 0` in every cell | **Already discharged** — the draft (§5.3) correctly reports the sensitivity as vacuous; no action |
| A10 | A second frontier model / GPT-5 at full scale / Qwen-32B replication | **Not computable** — requires runs that were not approved or not run (Local Run Results §6, C8) | **Not a drafting fix.** Named here because a reviewer will demand it; the paper's answer is the C8 limitation + Mohan's scope decision (§5), not an analysis |

---

## 4. Number verification — recomputed sample

**No mismatches found.** I recomputed the following from `analysis.json` (and, for A1/A2 above, independently from `traces_wave1.jsonl`), and every value matches the Results draft and the Local Run Results file exactly:

- All 8 Wave-1 cells: violation counts, rates, and Wilson bounds (e.g. CH silent 217/240 = 0.904 [0.860, 0.935]; FR both modes 224/240 = 0.933 [0.895, 0.959]; NM both modes 103/240 = 0.429). My independent Wilson recomputation of 655/720, 206/480, and 26/240 reproduces the printed bounds to three decimals.
- Pooled silent stale-carrier: 217+214+224 = **655/720 = 0.9097 → 0.910** [0.887, 0.929]. NM pooled: 206/480 = **0.429**. **Δ = 48.06 points → "48 points" ✓**, CIs disjoint ✓.
- Per-type (stale carriers pooled): silent C6 232/240 = 0.967, C3 213/240 = 0.888, C4 210/240 = 0.875; announced 0.379 / 0.442 / 0.308 — all match Table T2.
- Attribution: 926/926 carrier violations (sum of `attributed` over CH/EP/FR cells = 21+217+26+214+224+224 = 926) ✓. Distractor total: 842/960 = 87.7% ✓; per-cell range 85.0–94.2% → draft's "85–94%" ✓.
- Oracle: 26/240 = 0.108 [0.075, 0.154]; per-type concentration in C4 (26/80 = 0.325; C6/C3 0/80) ✓. Refresh effect 0.910 − 0.108 = 80 points ✓.
- Wave 3, all 8 arms: rates, CIs, baselines, and — checked separately — the **sequence-level** criterion flags in `analysis.json` (`seq_any_violation` + `criterion_seq_level`) agree with every turn-level verdict in Table T3, as the draft claims (e.g. EP-M2 announced: turn 0.067 MET; seq 11/120 = 0.092 [0.052, 0.157] MET; FR-M3 announced: turn 0.250 NOT MET; seq 0.292 NOT MET) ✓.
- Pilot numbers against their files: Pilot 1 — 0/144, 0/128 headline, 96/96 unambiguous satisfaction, 36 gold-scope errors in P03/P07/P08 ✓. Pilot 2 — cell table (12/12, 0/12, 3/12), pooled stale 48/72 = 66.7%, silent stale 36/36, conflict-exclusion sensitivity 35/36 = 97.2%, attribution 79/79, NM correct 13/24 behind the 25% ✓. Pilot-to-scale shrinkages: announced protection 0 → 0.088–0.108; stale-vs-NM gap 75 pts (pilot) → 48 pts (scale) ✓.
- Claim-scope table (Outline §4) against Local Run Results §6: every treatment (C1 qualified, C3 magnitude softened, C7 narrowed/refuted-in-part, C8 limitation) matches the record's own verdicts.

The one arithmetic *presentation* defect (not a mismatch) is SF4's denominator juxtaposition in §5.1.

---

## 5. Decisions that are Mohan's (separated from fixes that are simply correct)

The must/should-fixes above are correctness or disclosure fixes — they should simply be made. The following are **not** the reviewer's to settle:

1. **Venue and cycle.** The outline's "PVLDB-style EA&B" is labelled an assumption; the scoping (§8.3) records that Paper #1 occupies the PVLDB Feb 1, 2027 cycle and this paper targets a *later* cycle. Confirming venue/cycle sets the page budget (SF6) and the DriftBench/DriftPair re-check timing.
2. **The ICIEEE sentence.** Already flagged in the outline (§2): whether §2 carries the one-sentence citation of Mohan's ICIEEE 2026 registration item (Paper ID 519, no proceedings text) to pre-empt a salami-slicing reading. The review takes no position; it is correctly *not* in the current draft.
3. **Closing the C1/C8 evidence gap with runs.** The scoping designed a GPT-5 full-scale oracle (§4.2) and a Qwen2.5-Coder-32B replication (§5.2); the executed local plan substituted a 3B oracle and dropped the 32B arm. Accepting that substitution (paper proceeds with C1 qualified and C8 as a limitation) versus funding/scheduling either arm later is a scope-and-budget decision. This review only insists the substitution be *stated* wherever C1 is claimed at scale.
4. **Title.** "After the Correction" is a working title inherited from Outline v2; whether it leads the paper is Mohan's call, as with Paper #1.
5. **Realism Part 1 rating.** The expert rating of 48 change records (Scoping §7) is a human task still outstanding; whether it is done before submission or the realism defence rests on Part 2's gating is Mohan's scheduling decision. (Noted because §6's realism answer will need one of the two.)

---

*Review prepared 2026-11-30. Sources for external literature: Motwani 2026 (arXiv:2611.36401) verified from the arXiv abstract page in this review; DriftPair labelled UNVERIFIED here (OpenReview forum page bot-challenged in this review; existence and details rest on the 2026-11-30 briefing sweep's OpenReview search-API record). All other prior-work characterisations are taken from the instalment's own verified citation map and the Novelty Audit, and are flagged above wherever the two disagree.*
