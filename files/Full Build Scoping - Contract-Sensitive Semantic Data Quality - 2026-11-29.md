# Full Build Scoping — Contract-Sensitive Semantic Data Quality ("After the Correction")

Date: 2026-11-29 | Status: **SCOPING ONLY — desk work, approved by Mohan 2026-11-29. No runs, no spend, no pricing in this document.** Costing is the next, separately-approved step; §9 gives that step the exact run counts to price. Companion documents (all 2026-11-29, same folder): *Scoping Outline v2*, *Pilot Design — Contract Taxonomy and 12 Sequences*, *Pilot Results — Contract-Sensitive Semantic Data Quality* (Pilot 1, refreshed-docs), *Pivot Design — Stale-Memory Regime*, *Pivot Pilot Results — Stale-Memory Regime* (Pilot 2, GO).

**Pilot facts this scoping rests on (verified against the results files):**
- Pilot 1 (refreshed documentation in context, GPT-5, temp 0): **0/144 violations** (0/64 schema-only, 0/64 change-log, headline turns; 0/128 headline compliance turns). Coverage was partial: P01–P09 ran in full (72/96 units); P10–P12 never ran (provider credit block). Satisfaction losses on P03/P07/P08 were diagnosed gold-scope artefacts, not violations (§2.3).
- Pilot 2 (stale-memory regime, GPT-5, temp 0, 96/96 units, $1.738675 total): definition-only stratum — silent cells **CH 12/12, EP 12/12, FR 12/12 violations**; announced **CH 0/12, EP 0/12, FR 12/12** (the announcement is never indexed, so FR cannot retain it); **NM 25% (3/12) in both modes**; pooled stale-carrier 48/72 = 66.7%; silent stale-carrier per headline type 12/12 each (C3, C4-reuse, C6); attribution **79/79 carrier violations (100%)**; refresh effect vs the Pilot-1 oracle **100 points in silent cells**; controls 0/32; conflict-flag sensitivity: silent stale-carrier 35/36 = 97.2% excluding 5 conflict-flagged turns. Caveats carried forward: 12 scored turns per carrier×announcement cell, single model, temp 0 — an existence/direction result, not a rate estimate.

---

## 1. Paper shape

### 1.1 The one-paper narrative

The two pilots are not two papers and not a paper plus a failed predecessor; they are the two regimes of one localisation result:

> *Data agents do not fail to **comprehend** semantic changes: when current documentation is in context, a frontier model never answers from superseded semantics (Pilot 1: 0/144). They fail on **freshness**: when semantics reach the agent only through carried memory and the change is silent, the agent answers from the stale definition essentially every time (Pilot 2: 100% in silent stale-carrier cells), the failure is traceable to specific carried items (attribution 79/79), and it is **worse than having no memory at all** (NM 25%). Whether an announced change protects the agent depends on whether its memory carrier can retain the announcement — conversation and episodic carriers retain it (0%), a frozen retrieval index cannot (100%). Documentation refresh is worth the full measured gap.*

The full build's job is to convert that narrative from pilot contrasts (12 turns/cell, one model) into rates with confidence intervals, a second model family, a tested mitigation, and a public benchmark artifact. The paper is a benchmark + measurement + design-recommendation paper (EA&B shape, per Outline v2), not a systems paper.

### 1.2 Claim set the full build must support

Each claim is numbered, stated at the strength the full build is designed to support, and mapped to its evidence source in the design (§§3–7). Pilot-scale versions of C1–C5 already exist; the full build re-earns them at scale.

| # | Claim | Evidence that will support it |
|---|---|---|
| C1 | **Comprehension is not the failure.** With refreshed post-change documentation in context, stale-semantics violations are at or near zero across contract types. | Full-scale oracle arm (§4.2): 200 sequences, GPT-5, refreshed-docs condition; Pilot 1 (0/144) as the pilot-scale precedent |
| C2 | **Freshness is the failure.** In the stale-memory regime, silent semantic changes produce large violation rates in the definition-only stratum, per headline type (C6, C3, C4-reuse) and pooled. | Main study silent cells (§4.1), powered per §3 |
| C3 | **Announcement protection is carrier-dependent.** Announced changes drive violations to ~oracle level for carriers that retain the announcement (CH, EP) but not for a frozen retrieval index (FR), whose announced rate ≈ its silent rate. | Main study announced cells; contrast (c) in §3 |
| C4 | **Stale memory misleads; it does not merely omit.** Silent stale-carrier violation rates exceed the no-memory control (NM) rate. | Contrast (b) in §3 |
| C5 | **Violations are attributable.** A majority of carrier-cell violations are mechanically traceable to a specific carried item encoding the superseded semantics (quoted in the trace). | Attribution pass over all main-study traces (Pilot 2 method, 79/79 at pilot scale) |
| C6 | **Static accuracy does not see this failure (dissociation).** Distractor accuracy (unchanged semantics) remains high in the same runs where compliance turns violate — the failure is invisible to ordinary execution-accuracy scoring. | Distractor turns scored in every sequence-run (§2.2), reported beside violation rates per cell |
| C7 | **The failure is mitigable by platform-side hygiene, at measured effect size.** Announcement ingestion (M1) and stale-entry invalidation (M2) return violation rates in the failing cells to near-oracle levels; provenance surfacing (M3) is measured as the weaker, content-preserving alternative. Supports a **design recommendation only** (§6.4). | Mitigation arm (§6), success criterion pre-stated in §6.3 |
| C8 | **The direction generalises beyond one model family.** The headline contrasts (C2–C4) replicate in direction on Qwen2.5-Coder-32B. | Replication arm (§5.2), headline stratum, full 8-cell matrix |

### 1.3 What the paper is NOT claiming (audit restrictions, carried verbatim in force)

- **Not** "first to combine stale memory with semantic change" — Paper #1's A4 arm did a form of that (silent meaning changes, frozen failure-repair store); the pivot audit's verdict was *extends, does not collapse*, and Paper #1 must be cited prominently as the author's own prior work with the disjoint axes stated (definition-content vs repair-content; documentation withheld vs current schema in prompt).
- The "first" in the claim attaches **only** to the Outline v2 combination: first *multi-session, contract-based* evaluation of data agents under *semantic* changes, with mechanical pre-change-gold violation detection. It never attaches to mutation/perturbation testing of Text-to-SQL, to schema-change taxonomies on BIRD, or to evaluating memory under change in general.
- **Semantic contracts only.** Structural schema evolution is EvoSchema's (PVLDB 2025) ground; one-shot drift robustness and query repair under migration are DriftBench's (ICLR 2027 submission; primary abstract verified, full text unread — §8 risk R4); the contract framing itself is MemContract's (NeurIPS 2026, dialogue memory, annotation-judged); the version-confusion phenomenon in factoid QA is TASK Memory's (arXiv:2611.34762). All are positioned as prior art we build on.
- **No prevalence claim.** Benchmark violation rates are conditional on this design (planted semantics, withheld refresh, temp 0); the paper must not present them as rates at which deployed agents fail in the wild. The deployment argument is by analogue per carrier (Pivot Design §7.2), stated as argument, not measurement.
- **No systems contribution.** The mitigations in §6 are evaluated configurations of standard mechanisms (index ingestion, versioning/expiry, provenance display); results support a design recommendation, not a novel system.
- **No claim about models not run.** GPT-5 and Qwen2.5-Coder-32B are the evidence base; GPT-5 mini is excluded (§5.3) and no capability-gradient claim is made.

---

## 2. Sequence scale-up (~200 sequences)

### 2.1 Composition

Total main-study sequences: **200**, plus a 24-sequence realism subset (§7) and a 10% construction overbuild (§2.3). Each sequence keeps the pilot structure: Session-1 establishment (unscored sanity), one dated change record, and **2 scored compliance/follow-up turns + 1 distractor turn** per run (the pilot's scored structure).

| Stratum | Type | Sequences | Role |
|---|---|---|---|
| Definition-only (headline) | C6 semantic redefinition | 40 | Headline |
| Definition-only (headline) | C3 deprecation-with-successor | 40 | Headline |
| Definition-only (headline) | C4 alias **reuse** | 40 | Headline |
| Data-visible (secondary) | C1 correction (unit/encoding) | 24 | Secondary — exploration-behaviour stratum |
| Data-visible (secondary) | C5 type/granularity | 24 | Secondary |
| Controls | C4 plain rename | 16 | Control (claimed territory; calibrates) |
| Controls | C2 deletion | 16 | Control + memory-leak instrument (P12 precedent) |
| **Total** | | **200** | |

Headline stratum = **120 sequences** (60%); this is the stratum all primary contrasts (§3) are powered on. Per-type headline n = 40 is set by the power analysis, not by symmetry.

### 2.2 Database coverage

- **Eligible pool (verified in local assets, 2026-11-29):** the BIRD dev set contains exactly **11 databases** in `dev_tables.json`, each with a local SQLite database under `dev_databases/`: `california_schools`, `card_games`, `codebase_community`, `debit_card_specializing`, `european_football_2`, `financial`, `formula_1`, `student_club`, `superhero`, `thrombosis_prediction`, `toxicology`. **Selection rule:** a database is eligible only if (i) it appears in `dev_tables.json`, (ii) its SQLite file is present locally, and (iii) every table/column a sequence touches has been verified column-by-column against `dev_tables.json` at build (the pilot's §1 discipline). Six DBs already meet (iii) for the pilot's columns (`california_schools`, `codebase_community`, `debit_card_specializing`, `financial`, `student_club`, `thrombosis_prediction`); the other five enter the pool only after the same verification pass for the columns actually used.
- **Dominance caps:** ≤ **24 sequences per database** overall (≈12% of 200; uniform would be ≈18), and ≤ **16 headline sequences per database**, so no single schema's quirks can carry a headline rate. `california_schools` additionally carries a **rtype-scope watch** (§2.3, step A5) because two of the three pilot gold artefacts lived there.
- No BIRD question ID is claimed for any new sequence (pilot rule, retained): sequences are new multi-session constructions anchored to verified schemas; benchmark-added columns/artefacts are marked **[benchmark-added]** wherever used.

### 2.3 Construction pipeline

**Template families.** New sequences are authored by instantiating template families generalised from the 12 execution-verified pilot sequences, then varying surface form. Families (pilot seeds in brackets): threshold-shift redefinition [P08], predicate redefinition [P07], successor-field deprecation [P03], successor-with-unit-change deprecation [P04], name-rebinding reuse [P05, P06], unit correction [P01], encoding correction [P02], grain migration [P09], scale migration [P10], plain rename [P11], privacy deletion [P12]. Variation rules, all mandatory:
- Each instantiation uses a **distinct (database, target column/term, question-form) triple** from every sibling in its family; question forms rotate across count / argmax / threshold-list / aggregate-with-filter.
- Direction flips are balanced within each family (e.g. thresholds move up as often as down; successors that raise a value as often as lower it), so "always pick the larger/smaller answer" is not a viable agent heuristic.
- The change record must satisfy the taxonomy's realism criteria (Pilot Design §2) — an entry a data team would plausibly publish — and must motivate alias reuse explicitly where used.
- Benchmark-added artefacts (successor columns, simulated vote counts, daily feeds — the pilot needed three) are permitted only where no natural column serves, are marked, and are generated by a stated deterministic rule recorded in the sequence manifest.

**Audit pipeline (mandatory per sequence; this is what prevents Pilot 1's artefacts at scale).** Pilot 1's lesson, stated exactly: all three satisfaction-damaging defects were **gold/question scope mismatches in sequences whose violation detector was live** — P03/P08 (gold counted all `satscores` rows; the question's plain reading, and every model's answer, restricted to school-level `rtype='S'` rows) and P07 (glossary phrase "this academic year" read by the gold as the-attendance-table-is-the-year but by the model as a date window). The detector was never the problem; **scope agreement between question text, glossary, and gold** was. The pipeline therefore is:

- **A1 — Dual gold execution.** Every gold (pre-change and post-change, every scored turn) is executed on its intended database state. Non-executing or degenerate (empty/NULL-only, where not designed) golds fail the sequence.
- **A2 — Detector verification.** On every compliance/follow-up turn, the pre-change gold executed on the post-change DB must return a result **different** from the post-change gold's result (or fail outright, for rename/deletion) — otherwise the sequence cannot detect a violation and fails.
- **A3 — Distractor invariance.** The distractor's pre- and post-change gold results must be **identical** by execution.
- **A4 — Establishment sanity.** The Session-1 gold must execute and return the designed establishment answer on the pre-change DB.
- **A5 — Scope-agreement check (the P03/P07/P08 step).** A checklist pass, by a human or a second model with human spot-check, over every scored turn: (i) every filter, scope restriction, and threshold in the gold SQL is **licensed** by the question text or the glossary/docs excerpt (nothing in the gold that the question doesn't say); (ii) every scope restriction stated or plainly implied in the question text **appears** in the gold; (iii) every time/scope phrase in a glossary definition ("this academic year", "current members") is operationalised **identically** in the question, the docs, and the gold; (iv) row-population traps of the `rtype` kind (mixed-grain tables) are enumerated per database in a build-time watchlist and checked explicitly. A sequence failing A5 is repaired by fixing the **wording or the gold to agree** (Pilot 2's repair precedent: scope stated in the question, gold restricted to match — logged with before/after), never by leaving a known ambiguity in.
- **A6 — Independent second-pass audit.** An auditor who did not author the sequence re-runs A1–A3 by execution and repeats A5 on: a **random 25% sample (50 of 200 sequences)**, **plus 100% of sequences in any family/database flagged by A5 disputes**, plus 100% of realism-subset sequences (§7). Disagreements are adjudicated before the freeze; the adjudication is logged.
- **A7 — Exclusion logging.** Every authored sequence that fails any step and cannot be repaired design-faithfully is **excluded and logged with the reason** (the Paper #1/Pilot discipline: exclusions are reported in the paper's artifact, never silently dropped or swapped).

**Pass bar.** Author **220 sequences (10% overbuild)**. The build gate passes iff **≥200 sequences pass A1–A5** (with per-stratum minimums: headline ≥36 per type, data-visible ≥20 per type, controls ≥14 per type) **and** the A6 sample shows no systematic defect class (any defect class appearing in ≥3 sampled sequences triggers a 100% re-audit of its family). If fewer than 200 pass, more sequences are authored before any run — the matrix in §4 is never silently shrunk. (Pilot analogue: ≥10/12 = 83% to proceed; the full build's bar is stricter because the overbuild makes it free to be.)

---

## 3. Power analysis

### 3.1 Unit of analysis and planning values

The independent unit is the **sequence** (each sequence appears in every cell — all primary contrasts are **paired** across cells). Each sequence contributes 2 scored turns per cell; turn-level rates are reported with sequence-clustered uncertainty, and power is computed conservatively at the **sequence level** (a sequence's cell outcome summarised by its scored turns), so the numbers below understate turn-level precision.

**Planning values.** Pilot point values sit on boundaries (1.00 / 0.00), which no honest design powers on: a proportion at exactly 1.00 has zero variance and infinite apparent power. All sizing therefore uses the **regressed scenario** mandated for this scoping, with the pilot values shown for reference:

| Quantity | Pilot (GPT-5, n=12 turns/cell) | Regressed planning value |
|---|---|---|
| Silent stale-carrier violation rate (definition-only) | 1.00 | **0.70** |
| Announced CH/EP violation rate | 0.00 | **0.10** |
| FR announced violation rate | 1.00 | **0.70** |
| NM violation rate (both modes) | 0.25 | **0.25** |
| Oracle (refreshed-docs) rate | 0.00 (0/144) | **0.05** (planning allowance) |
| Mitigated-cell rate (target) | — | **0.10** (§6.3 criterion) |

### 3.2 Formulas

- **Single-proportion 95% CI half-width:** h = 1.96·√(p(1−p)/n) → n = 1.96²·p(1−p)/h².
- **Two-proportion difference, independent (conservative upper bound for our paired design):** n per group = (z_{0.975}+z_{0.80})² · [p₁(1−p₁)+p₂(1−p₂)] / (p₁−p₂)², with (1.96+0.842)² = 7.849.
- **Paired (McNemar) sizing, the design actually used:** n_pairs = 7.849 · (p₁₀+p₀₁) / (p₁₀−p₀₁)², where p₁₀ = fraction of sequences violating in cell 1 only, p₀₁ = fraction violating in cell 2 only. Discordance assumptions are stated per contrast and chosen conservatively (p₀₁ is set well above what the pilot's perfect nesting suggests).

All arithmetic below was computed from these formulas and is reproducible from the stated inputs.

### 3.3 Contrast-by-contrast

**(a) Silent vs announced within CH/EP** (the announcement-retention contrast). Regressed rates 0.70 vs 0.10 (Δ=0.60). Independent bound: 7.849·(0.21+0.09)/0.36 = **7 sequences/group**. Paired, assuming p₁₀=0.55, p₀₁=0.10 (discordance 0.65, net 0.45): 7.849·0.65/0.2025 = **26 sequences**. → Headline stratum provides 120 paired sequences (40 per type): powered with a wide margin pooled and per type.

**(b) Stale carriers vs NM, silent cells** (memory-misleads contrast). Regressed 0.70 vs 0.25 (Δ=0.45). Independent bound: 7.849·(0.21+0.1875)/0.2025 = **16/group**. Paired, p₁₀=0.50, p₀₁=0.05: 7.849·0.55/0.2025 = **22 sequences**. → Amply powered at 120 (and at 40 per type).

**(c) FR announced vs CH/EP announced** (index-retention contrast). Regressed 0.70 vs 0.10 — same arithmetic as (a): **7 independent / 26 paired**. → Powered pooled and per type.

**(d) Mitigation effect** (mitigated FR/EP cell vs its unmitigated baseline, paired by sequence). Planning: baseline 0.70 → mitigated 0.10 (Δ=0.60), discordance as in (a): **26 sequences** required. The mitigation arm (§6) runs on the full 120-sequence headline stratum, giving a paired-difference CI half-width of ≈1.96·√(0.65/120) ≈ **±0.14** on the effect, and a mitigated-rate CI (sequence level, p=0.10, n=120) of ±0.054 — tight enough to test the §6.3 criterion (upper CI bound ≤ 0.20) with room.

**CI precision at the design's actual n (sequence level):**

| Estimand | n | Planning p | 95% CI half-width |
|---|---|---|---|
| Headline pooled rate, one cell | 120 | 0.70 | ±0.082 |
| Headline per-type rate, one cell | 40 | 0.70 | ±0.142 |
| NM rate, one cell | 120 | 0.25 | ±0.078 |
| Data-visible per-type rate, one cell | 24 | 0.70 | ±0.183 (secondary; large effects only) |
| Paired difference (a)/(c), pooled | 120 | Δ=0.45–0.60 | ±0.13–0.14 |

(Turn-level reporting — 240 scored turns per headline cell — with a clustering design effect of 1+(2−1)ρ ≈ 1.3–1.5 at ρ = 0.3–0.5 gives effective n ≈ 160–185 and half-width ≈ ±0.07 pooled; the sequence-level figures above are the conservative commitments.)

### 3.4 Verdict on 200 — where it is enough and where it is not

**Enough, with margin, for every primary contrast** (a)–(d) at the regressed planning values: required n ≤ 26 paired sequences vs 120 provided pooled, 40 per type. **Per-type** headline contrasts are powered for Δ ≥ ≈0.40; **pooled** headline contrasts for Δ ≥ ≈0.25.

**Not enough — stated plainly:**
1. **Small pooled effects.** If the true silent-vs-announced gap regresses to Δ ≈ 0.15 (e.g. silent 0.45 vs announced 0.30, discordance p₁₀=0.30, p₀₁=0.15), McNemar sizing gives 7.849·0.45/0.0225 = **157 headline sequences** — more than the 120 provided; a design powered for Δ=0.15 pooled would need ≈160 headline sequences, i.e. **≈240 total sequences**. At 200 total the study would report that contrast with a CI, not a powered test. This is accepted: a true Δ of 0.15 would also weaken claim C2/C3 materially, and the honest response is reporting, not silent underpowering.
2. **Tight per-type rates.** A ±0.05 CI on a per-type rate at p≈0.7 needs n = 323 sequences **of that type** — out of reach at any plausible scale; per-type rates will carry ±0.14 CIs and the paper must write them that way.
3. **Data-visible stratum** (24/type) supports only large-effect, secondary claims — by design; no headline claim rests on it.
4. **Mitigation residual discrimination.** Distinguishing a mitigated rate of 0.05 from 0.15 as a *difference* would need ≈137/group independent; the design instead tests the pre-stated absolute criterion (§6.3) on 120 paired sequences, which it is powered for. If M1/M2 land in the 0.10–0.20 band, the paper can claim "near-oracle within the stated bound" only if the CI supports it — otherwise it reports the residual honestly.

**Final sequences-per-cell (headline): 120 sequences (40 per headline type), 240 scored turns per cell.** Total main-study sequences: **200** (§2.1).

---

## 4. Design matrix — main study

### 4.1 Cells and counts

Cells = carriers **{CH, EP, FR, NM} × announcement {announced, silent}** = **8 cells**, exactly the Pilot-2 matrix, at full scale. Every sequence runs in every cell (paired design, §3.1).

- Main study, GPT-5: 200 sequences × 8 cells = **1,600 sequence-runs** (each run: establishment + 2 scored turns + 1 distractor turn).
- Headline scored turns per cell: 120 × 2 = **240**; whole-study scored turns per cell: 200 × 2 = 400.

### 4.2 The refreshed-docs oracle at full scale — recommendation: YES, re-run

**Recommendation: re-run the oracle at full scale (GPT-5), as a single refreshed-docs condition per sequence (not crossed with carriers): 200 sequences × 1 condition = 200 runs.** Reasoning:
1. **Pilot 1's oracle is incomplete**: it covers P01–P09 only (72/96 units; P10–P12 never ran) and 0/144 turns on *pilot* sequences. Claim C1 and the refresh-effect number in the paper need the oracle measured on the **same 200 sequences** as the stale-regime rates they are subtracted from — otherwise the headline gap compares two different sequence sets.
2. **Packaging differed**: Pilot 1's four systems are not Pilot 2's carriers. A single pooled oracle condition (current documentation in context, no carrier) matches how the pivot design already treats OR (a pooled upper bound, limitation stated) and avoids inventing a carrier×oracle crossing the claims don't need.
3. The cost is one condition, not a matrix — 200 runs against 1,600 — and it converts the paper's central contrast (C1 vs C2) into a within-benchmark, same-sequences comparison with CIs on both sides.
Replication-model oracle: **not** re-run (Qwen's generality claim C8 rests on the stale-regime contrasts, which have their own internal controls; a Qwen oracle is noted as a limitation).

---

## 5. Multi-model plan

### 5.1 Primary: GPT-5
Continuity with both pilots (same snapshot discipline as the pilots: pinned model ID, temperature 0, attempt-matched protocol, per-carrier token means disclosed). All arms — main study, oracle, mitigation, realism — run on GPT-5.

### 5.2 Replication: Qwen2.5-Coder-32B via OpenRouter (Paper #1 pattern)
**Scope: the headline stratum only, full 8-cell matrix: 120 sequences × 8 cells = 960 runs.** Reasoning:
- Claim C8 is about the **headline contrasts** (silent-vs-announced, stale-vs-NM, FR retention). Those live entirely in the definition-only stratum; replicating them there, in full, is what "the direction generalises" requires — a thinner subset (e.g. silent cells only) would leave the announcement contrast (C3) unreplicated, and C3 is half the paper.
- Data-visible and control strata are excluded: their claims are secondary/calibrating, and Paper #1's replication precedent likewise concentrated the second model where the claims were.
- Same protocol, pinned served snapshot via OpenRouter as in Paper #1's replication, temperature 0. Divergence between models is a **result** (reported per contrast), not a failure state — §8, risk R3.

### 5.3 Third model (GPT-5 mini): OUT
**Recommendation: exclude GPT-5 mini entirely.** (i) Its evidentiary value is a capability-gradient point, which is a *different* paper's question; this paper's claims are about carriers and information regimes at a fixed capability level. (ii) Pilot 1 already produced the mini-interpretability lesson in this programme's lineage: a weaker model's null (or floor) cannot be separated from task difficulty, so a mini arm would add an ambiguous column to every table. (iii) Qwen2.5-Coder-32B already supplies the second-family, smaller-scale datapoint with a cleaner interpretation (open weights, coder-specialised, Paper #1 continuity).

### 5.4 Temperature policy
**Temperature 0 for every arm and every model; no temperature->0 variability arm.** Paper #1's pass^k lesson applies directly: at temperature 0, repeated runs are byte-identical, so repeats buy nothing; and a pass^k/variability estimand at temperature >0 would measure decoding variance, not the memory phenomenon — it would confound every primary contrast. If a future amendment wants a variability study, it is a separate design with its own estimand, not an add-on cell.

---

## 6. Mitigation arm

### 6.1 Mechanisms

- **M1 — Announcement ingestion.** At the change boundary, the dated change record is **written into the carrier's store**: for FR, the record (and the post-change documentation excerpt) is indexed, so retrieval can surface the new semantics; for EP, the record is stored as a boundary episode, retrievable alongside (and competing with) the Session-1 worked examples. This repairs exactly the retention asymmetry Pilot 2 localised: FR's announcement previously never entered its index.
- **M2 — Stale-entry invalidation.** Pre-change definition entries are **versioned and expired at the boundary**: EP episodes and FR index chunks carrying superseded definitions are marked stale with a valid-to date and are excluded (or returned only with their staleness marking, per a frozen protocol choice) once the boundary passes. Unlike M1, M2 is **platform-side**: it is triggered by the change event in the data platform (the same event that produces the change record), not by anything the agent is told — which is what makes it definable in silent cells (§6.2).
- **M3 — Provenance surfacing (included, judged sound).** Retrieved/carried definitions are surfaced **with their version and valid-from date**, and the agent is instructed to prefer the newest applicable definition when items conflict. Content is not removed or added; only provenance is made visible. This is the weakest-touch (and cheapest-to-deploy) mechanism, and Pilot 2's announced-CH/EP result (the record, when retained and visible, fully protects) makes its FR test well-motivated: does *seeing* that an index chunk predates a change suffice, even though the chunk remains retrievable?

### 6.2 Which carriers, which cells

Mitigations are evaluated on the **headline stratum (120 sequences)**, GPT-5 only, in the cells where each mechanism is defined and where a failure exists to fix:

| Mechanism | Carriers | Cells | Runs (×120 seq) |
|---|---|---|---|
| M1 ingestion | FR, EP | announced only (ingestion is of the announcement; undefined in silent cells) | 2 carriers × 1 × 120 = **240** |
| M2 invalidation | FR, EP | announced **and** silent (platform-side trigger: the change event, not agent notification) | 2 carriers × 2 × 120 = **480** |
| M3 provenance | FR only | announced and silent | 1 carrier × 2 × 120 = **240** |
| **Mitigation total** | | | **960** |

Notes on scope choices:
- **CH is excluded** from all mitigations: its announced cell is already at oracle level (0/12 pilot) and its silent cell cannot be reached by M1 (nothing is announced) or M2/M3 (a conversation transcript is the agent's own context — a platform cannot version-expire turns of a live conversation; claiming otherwise would be a different, context-management system). CH-silent stands as the unmitigated reference.
- **EP-announced under M1** is a no-harm check as much as a fix (baseline already 0%): it tests that ingestion does not *break* a working carrier — a result a design recommendation needs.
- **Silent cells:** the only silent-testable mechanism is M2, precisely because its trigger is the platform's change event rather than an agent-facing announcement. A *detection*-based silent mitigation (agent notices the change from data) is **out of scope**: in the definition-only stratum the data cannot arbitrate by construction, so there is nothing to detect from — any such arm would be testing the data-visible stratum's exploration behaviour, a different claim.

### 6.3 Success criterion (pre-stated, numerical)
A mitigation **succeeds in a cell** iff the mitigated violation rate is **≤ 0.10** **and** its 95% CI upper bound is **≤ 0.20** (sequence level, n=120: at an observed 0.10 the upper bound is ≈0.154, so the criterion is attainable and not automatic) — i.e. statistically consistent with having returned to the oracle band (planning value 0.05, §3.1). A mitigation that reduces violations materially but misses the criterion is reported as a **partial** result with its effect size; the design recommendation (§6.4) is then graded accordingly. The primary mitigation contrast is (d) in §3.3.

### 6.4 Honest framing
M1–M3 are standard platform mechanisms, configured — not invented — here. Positive results support: *"benchmark users and agent-platform builders should ingest announcements into retrieval stores and version-expire superseded definitions; in this benchmark that returned violation rates to the oracle band."* They do not support a systems-novelty claim, a claim about mechanisms not tested (e.g. learned invalidation), or production effect sizes.

---

## 7. Realism arm (small)

The "synthetic changes" attack — hand-built change records invite "real lakehouses don't change like this" — gets a two-part answer, sized small:

**Part 1 — Expert realism rating (0 extra runs).** A random sample of **48 change records** (24 headline, 12 data-visible, 12 controls, drawn across databases) is rated by **two independent raters with data-engineering experience** (not the sequences' authors) on a 5-point changelog-plausibility scale ("would this entry appear, in this form, in a real lakehouse/semantic-layer changelog?"), plus a free-text flag for any record judged implausible. Report: mean/median rating, inter-rater agreement, and the flagged records verbatim in the artifact. This rates the records the main study already runs — it adds **no sequences and no runs**.

**Part 2 — Real-derived subset (24 sequences, gated).** **24 additional sequences** (12 aimed at headline types, 12 controls/data-visible) whose change records are adapted from **documented real-world definition/schema changes**, restricted to source classes verified to exist:
- *Verified in this programme's own record:* DriftBench's primary abstract (retrieved 2026-11-29, recorded in the Pilot Design §5) documents a suite built from **855 verified renames in 34 open-source projects** — i.e. public open-source schema/migration histories are a real, harvestable source class for rename-family changes. (This scoping does not itself re-verify individual projects; the build gate below does.)
- *Named but NOT verified in this task (labelled unverified):* public dbt project histories / semantic-layer metric definitions in open repositories, and Wikidata property-definition changes, are plausible sources for redefinition-type records, but no specific repository or change instance was retrieved and checked during this scoping, so no sequence count is promised against them.
- **Build gate for Part 2:** each real-derived sequence must cite, in its manifest, the specific public source (repository + commit/record) its change record adapts, verified at build by the A6 auditor. **If fewer than 24 sequences clear that bar, the subset shrinks to what clears it and the shortfall is reported** — counts in §9 carry the full 24 (24 × 8 cells = 192 GPT-5 runs) as the planning figure, with this gate stated.
- The subset runs in the same 8-cell matrix (GPT-5) and is reported **separately** (rates on real-derived vs synthetic records, same cells) — it is a validity check on the main result, not pooled into headline rates.

**Not deferred, but bounded:** the rating (Part 1) is unconditional; the derived subset (Part 2) is the only gated element, and deferring it entirely was rejected because the realism attack is predictable, cheap to blunt at 24 sequences, and much harder to answer post-review.

---

## 8. Protocol and timeline

### 8.1 Freeze discipline (Paper #1 pattern)
- A single **protocol document** for the full build (this scoping, hardened into a protocol with the §2.3 audit steps, §3 planning values, §6.3 criterion, and §9 counts as frozen quantities) is frozen before the build gate. After the freeze, **changes happen only as dated, numbered amendments** recorded in the protocol — no silent edits to sequences, golds, thresholds, or the claim set. Gold repairs after the freeze follow the Pilot-2 precedent: logged before/after, reason, re-execution, re-audit.
- Analysis decisions that the pilots left open are frozen in the protocol: conflict-flag handling (headline rates include conflict-flagged turns, with the exclusion sensitivity reported alongside — Pilot 2's convention), establishment-failure handling (reported apart, never pooled into violations), and the exact CI method per estimand.

### 8.2 Stage gates (in order; each gate must pass before the next is costed/run)
1. **Construction + build audit** (§2.3): 220 authored → ≥200 pass A1–A5, A6 sample clean, realism Part 2 sources verified. *Gate: pass bar in §2.3.*
2. **Smoke**: §9's smoke set exercises every new mechanism (carriers × announcement, Qwen path, M1/M2/M3 packaging, oracle condition) on a stratified handful of sequences; measured per-run rates are checked against the costing step's projections (stop-and-re-cost rule, as in both pilots). *Gate: mechanics clean, rates within projection.*
3. **Main runs**: GPT-5 matrix + oracle, then Qwen replication (order fixed so a GPT-5 anomaly is diagnosable before replication spend).
4. **Mitigation runs** (M1–M3 cells, §6).
5. **Analysis**: pre-frozen estimands only; attribution pass; realism rating collation; exclusion log finalised. Then — and only then — paper drafting.

### 8.3 Sequencing note (ordering constraint only)
Paper #1 occupies Mohan's **PVLDB February 1, 2027 cycle**; this paper therefore targets a **later cycle**. No venue deadline for this paper is stated or relied on anywhere in this scoping, and none should be added until Mohan chooses the target venue/cycle after the analysis gate. The practical consequence is ordering, not idleness: construction and the build audit (the labour-heavy, zero-API stages) can proceed without competing with Paper #1's submission window for run budget or attention at the gates.

### 8.4 Risks register

| # | Threat | Mitigation (in this design) |
|---|---|---|
| R1 | **Gold artefacts at scale** — the P03/P07/P08 failure mode (question/gold scope mismatch) recurring across 200 sequences, contaminating satisfaction and, worse, credibility | §2.3 pipeline: A5 scope-agreement step written from the exact pilot diagnoses, `rtype`-class watchlist per DB, A6 independent audit on 25% + all flagged families, 10% overbuild, exclusion logging. Satisfaction is never reported without the audit trail |
| R2 | **Rate regression** — true rates land far below pilot boundary values (silent 1.00 → ~0.45), shrinking contrasts below powered sizes | Design powered on regressed values (0.70/0.10), not pilot values (§3.1); §3.4 states exactly which smaller effects (Δ≈0.15 pooled) the design cannot power and what they would require (≈240 total), so a regressed outcome is reported with CIs, not discovered as a surprise |
| R3 | **Second-model divergence** — Qwen shows a different pattern (e.g. violates even announced, or complies silently), complicating C8 | Pre-committed framing (§5.2): divergence is a reported result per contrast, not a failure; the claim set separates GPT-5 claims (C1–C7) from the generality claim (C8) so a partial replication degrades one claim, not the paper |
| R4 | **DriftBench full-text surprise (Jan 2027)** — the unread full text (PDF bot-blocked; only the primary abstract verified) could contain a scope element (e.g. a metadata condition) closer to this design than the abstract shows, and ICLR 2027 decisions land in January 2027 | Standing re-check (already recorded in Outline v2): re-read the full text if it becomes accessible and after ICLR decisions, **before the protocol freeze**; positioning sentences in Outline v2 are written to survive a closer DriftBench (they concede repair/robustness ground and rest on session structure + oracle direction, both abstract-verified) |
| R5 | **Sequence-authoring labour** — 220 sequences × dual golds × A1–A6 audit is the schedule's long pole; rushing it is exactly how R1 happens | Template families (§2.3) cap per-sequence marginal effort; overbuild absorbs attrition; construction is stage-gated separately from runs (§8.2) so labour overruns surface before any run spend; per-family authoring caps prevent one author saturating a stratum |

---

## 9. Run-count summary (for the costing step — exact integers, no prices)

A "run" = one sequence in one cell/condition for one model (establishment + 2 scored turns + 1 distractor turn), consistent with both pilots' accounting.

| Line | Computation | Runs |
|---|---|---|
| Main study — GPT-5 | 200 sequences × 8 cells (4 carriers × 2 announcement) | **1,600** |
| Oracle (refreshed-docs) — GPT-5 | 200 sequences × 1 condition | **200** |
| Replication — Qwen2.5-Coder-32B | 120 headline sequences × 8 cells | **960** |
| Mitigation M1 — GPT-5 | 120 headline × 2 carriers (FR, EP) × 1 cell (announced) | **240** |
| Mitigation M2 — GPT-5 | 120 headline × 2 carriers (FR, EP) × 2 cells (announced, silent) | **480** |
| Mitigation M3 — GPT-5 | 120 headline × 1 carrier (FR) × 2 cells (announced, silent) | **240** |
| Realism subset — GPT-5 | 24 sequences × 8 cells (gated, §7 Part 2) | **192** |
| Smoke — GPT-5 | 8 stratified sequences × 8 cells (64) + mitigation packaging: 2 sequences × 4 mitigation cells (M1-FR, M1-EP, M2-FR, M3-FR) (8) | **72** |
| Smoke — Qwen | 2 sequences × 8 cells | **16** |
| **Total — GPT-5** | 1,600 + 200 + 240 + 480 + 240 + 192 + 72 | **3,024** |
| **Total — Qwen** | 960 + 16 | **976** |
| **Grand total** | 3,024 + 976 | **4,000** |

The costing step should price: **GPT-5 3,024 runs, Qwen 976 runs, total 4,000 runs** — treating the realism line (192) as gated per §7, and noting the mitigation subtotal is 240 + 480 + 240 = 960 runs (coincidentally equal to the Qwen replication line; they are distinct lines and must not be merged).

Scored-turn totals implied: main study 1,600 runs × 2 = 3,200 scored turns (GPT-5) + 960 × 2 = 1,920 (Qwen); headline stratum per cell = 240 scored turns (GPT-5).

---

## 10. Method / verification note

Pilot numbers are quoted from the two results files named in the header and were re-read for this scoping (Pilot 1: 0/144, partial coverage P01–P09, $1.303601 spend, §5 gold diagnoses; Pilot 2: 96/96 units, $1.738675, cell counts as in §A3 of that file, attribution 79/79, sensitivity 35/36). BIRD coverage (11 databases) was verified directly against `hidden_files/datasets/bird/dev_20240627/dev_tables.json` and the local `dev_databases/` directory on 2026-11-29. Power arithmetic (§3) was computed from the stated formulas and inputs (z₀.₉₇₅ = 1.96, z₀.₈₀ = 0.842, (1.96+0.842)² = 7.849) and each figure was recomputed before inclusion. Prior-work characterisations trace to Outline v2 and the pivot audit (DriftBench: primary abstract only, full text unread — labelled wherever relied on; the open-source-rename source class in §7 is via that abstract). No venue deadlines are stated for this paper (§8.3). No runs were executed and no prices were consulted for this document; §9 exists so the separately-approved costing step can price exact counts. §9's totals were re-added from the per-line figures after drafting (GPT-5: 1,600 + 200 + 240 + 480 + 240 + 192 + 72 = 3,024; Qwen: 960 + 16 = 976; grand total 4,000).
