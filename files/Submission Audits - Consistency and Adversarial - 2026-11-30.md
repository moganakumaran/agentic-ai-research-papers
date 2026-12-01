# Submission Audits — Consistency and Adversarial Missing-Analysis — 2026-11-30

**Paper:** *After the Correction: Contract-Sensitive Evaluation of Semantic Data Quality for Data Agents* — Full Draft v1 (2026-11-30).
**Audits:** (A) whole-paper consistency audit, every number traced to the record; (B) adversarial missing-analysis audit per the custom skill, computing hostile-reviewer analyses from the traces. Both desk work, $0. Draft not edited by either audit.
**Artefacts:** Worker B's computations are saved as `hidden_files/contract_run/adversarial_audit.py` / `adversarial_audit.json` (its pipeline first reproduces all eight Table T1 cells exactly from `traces_wave1.jsonl`).

---

## Verdict

**READY AFTER THE MUST-FIXES — all seven are text edits; no new runs are required and no headline claim falls.**

The quantitative record is exceptionally clean: Worker A found **no wrong rate, CI, count, cost, or corpus figure anywhere in the draft**, and Worker B's independent recomputation from the raw traces **survives every robustness check it ran** (leave-one-database-out, establishment-exclusion scoring, per-database and per-type decompositions, oracle-concentration). The must-fixes are consistency-of-statement and claim-generality defects — a stale change log, two wrong section pointers, one unqualified claim in §1, one self-contradictory sentence in §3.3, and two places where a pooled claim invites a per-type reading the data do not uniformly support.

---

## MUST-FIX (7)

### From the consistency audit

**MF-1. The change log contradicts the draft on the ICIEEE citation.** Change log (L425, L435) states the ICIEEE item is "not cited", the sentence "absent", and counts "31 distinct keys". The draft itself contains the sentence (§2 preamble, L39) and the full reference (L405). Recomputed: **32 keys cited, 32 reference entries, exact 1:1 match** — the log is stale by exactly the ICIEEE key, added 2026-11-30 after the log was written. *Fix: update the log (count 32; sentence present; decision recorded as taken).*

**MF-2. §5.3 misattributes the confirmatory family's declaration.** §5.3 (L229) says "declared in §5.0"; the family is declared in **§4.4** (L161), and §5.0 itself says §4.4. The draft contradicts itself. *Fix: §5.3 → "declared in §4.4".*

**MF-3. §5.0 points to the wrong section for the carrier mechanics.** §5.0 (L177) says "§4 states the retrieval mechanics in full"; the mechanics are in **§3.3** (L114). §4 contains none. *Fix: §5.0 → "§3.3".*

**MF-4. C1 is asserted without its mandatory alias-reuse qualification in §1.** §1 (L29 and Contribution (3), L31) states C1 in unqualified headline form ("localise the failure to freshness, not comprehension"). The claim-scope fence requires the alias-reuse exception *wherever C1 is stated* (oracle C4 alias reuse 26/80 = 0.325). The qualification is correctly carried in the Abstract, §5.1, §5.4, §6.1, §7 and §8 — §1 is the only breach. *Fix: add the exception clause to both §1 statements.*

**MF-5. §3.3 contradicts itself on FR-announced.** L109 says the change record "is delivered transiently with the change event" to FR-announced; L114 says FR announced and silent prompts are "identical by construction". The record supports L114 (identical counts 224/240 both modes; the two cells are the same condition). If L109 stood, the temperature-0 identity argument collapses. *Fix: delete/rewrite the L109 parenthetical.*

### From the adversarial audit

**MF-6 (= B-E1). C4's pooled framing hides a degenerate NM cell and a weak C3 cell.** NM by contract type (computed from traces, never reported): **C6 no-memory = 0/80 violations and 0/80 correct** — with no definition in context the model reproduces neither gold for a redefined term, so the detector structurally cannot register NM staleness for C6; the C6 stale-vs-NM gap is not "misleading" evidence of the same kind. **C3: stale 0.887 vs NM 0.738 — gap only +15 pts; sequence-level McNemar 5 vs 0, p = 0.062 (n.s. at n=40/type)**. C4R is the clean case (+32.5 pts, p ≈ 0.001). The pooled C4 contrast remains valid and highly significant, but the "more than twice as often as no memory" sentence invites a per-type reading the data do not support uniformly. *Fix: add the NM-by-type row (one table line) and qualify C4 as pooled — strongest for C4R, degenerate-baseline for C6, weakest for C3.*

**MF-7 (= B-E2). One mitigation "MET" is pooled-only.** EP-M2 announced is declared MET (0.067), but per type: C6 0.025, C4R 0.000, **C3 0.175 [0.107, 0.273] — fails the ≤0.10 / CI-upper ≤0.20 criterion on its own**. M1 is clean per type on both carriers (all cells ≤0.025), so the main mitigation claim is safe. (Sequence-level criterion readings otherwise agree with turn-level on all 8 arms — §4.3's claim verified.) *Fix: one sentence in §5.5 noting the EP-M2-announced MET is pooled and does not hold for deprecation (C3) alone.*

---

## SHOULD-FIX

**SF-1 (A). Front matter and log misdescribe the tables.** L7 and log item 6 say "tables T1–T3"; the draft contains T1, T1b, T2, T3 **and T4**. Description error only (no figure is anywhere claimed rendered).

**SF-2 (A). Figures F1, F2, F4 are never referenced in the body.** Only F3 is referenced (§3.2, correctly marked planned). The outline assigns F1→§5, F2/F4→§5.5/§3. Add in-text "(planned)" references or drop the front-matter claim that all four are referenced.

**SF-3 (A). Log cites the wrong section for the held DriftBench sentence.** Log item 1 says §2.2; DriftBench is positioned in **§2.1**.

**SF-4 (A). §5.3 establishment scope word.** "106/120 sequences in every cell" (L252) is true for all eight Wave-1 cells, but the oracle and FR-M3-announced cells record 107. Scope to "every main-study cell".

**SF-5 (= B-E3). M3's "partial effect" is type-specific.** FR-M3 announced pooled 0.250 decomposes as C6 0.075, C4R 0.000, **C3 0.675** — provenance does essentially nothing for deprecation, the same type carrying the announced CH/EP residuals. Report the split; it strengthens the paper's C3-is-hardest thread.

**SF-6 (= B-M9). Temperature-0 identity is prompt-level, not bit-exact.** FR announced/silent prompts are identical by construction, yet local-serving outputs differ on 1/120 sequences (NM: 3/120). No rate moves. §5.3's parenthetical should say "identical counts" rather than implying identical runs. (Related to MF-5: the fix there makes this the accurate residual statement.)

**SF-7 (= B-M3). Distractor dissociation is database-dependent.** Distractor accuracy by DB: financial 0.481, california_schools 0.571, european_football_2 0.875, 1.000 for six DBs — the pooled 87.7% "floor" averages ceiling and coin-flip databases. Violations in financial still run 0.859 (dissociation survives directionally), but §5.3's unqualified "answers unchanged-semantics questions well" is not true per-database. Also FR distractor accuracy (0.942) exceeds CH/EP/NM (~0.85) — the frozen index *helps* unchanged questions. Add a per-DB distractor line (appendix/artifact) and a softening clause.

---

## COMPUTABLE AT $0 — RUN BY WORKER B, RESULTS AVAILABLE FOR OPTIONAL INSERTION

- **Leave-one-database-out (B-M1): PASSES.** Headline contrasts stable: CH sil−ann LODO range [0.794, 0.854]; EP [0.757, 0.816]; FRann−CHann [0.829, 0.866]; pooled-silent−NM [0.451, 0.495]. One sentence in §5.3 alongside the cluster sensitivity pre-empts the heterogeneity attack.
- **Per-database rates (B-M2):** pooled silent stale ranges 0.679 (california_schools) to 1.000 (card_games, formula_1, superhero); CH-announced residual 0.000–0.333. Does not threaten contrasts (per LODO); a hostile reviewer will compute it — an appendix line disarms it.
- **Establishment sensitivity (B-M4): PASSES, matches the draft.** Excluding all 14 establishment-failed sequences: pooled silent stale 0.926 — identical to the draft's conditional figure. New detail worth one clause in §5.7(iv): failures concentrate (7/14 in european_football_2; by type C4R 7, C3 6, C6 1).
- **Turn-position (B-M5):** pooled silent stale compliance 0.889 → follow-up 0.931 — no decay within the session; the follow-up inherits/compounds the failure. One sentence available for §5.3.
- **Oracle concentration (B-M7): DEFEATED.** The 26 C4R oracle violations spread over 22 sequences and 7 databases (max 2 per sequence). Not a few bad sequences.
- **Carrier redundancy (B-M8):** CH-silent and EP-silent violation sets have Jaccard 0.986; all 103 NM violation turns also violate under ≥1 stale carrier — supports the retention-mechanism story.
- **Selection confounds (B-M6):** excluded 12 have longer post-change gold SQL (77.0 vs 59.5 chars) and more tables (1.25 vs 1.02); identical type mix; skewed DB mix (6 of superhero's 12 excluded; all 3 toxicology). Nothing suggests the selected 120 are easier except on dimensions that cut the other way. Residual closable only by running the 12 (see Gaps).

## NOTES (no action required; recorded so they are known-checked)

- **N-1 (A).** The record's label `C4R` never literally appears; the draft uniformly writes "C4 … including alias reuse". Substantively consistent everywhere.
- **N-2 (A).** "Frozen carriers (FR, EP)" (§§4–6) is looser than §3.3, which defines only FR as frozen (EP receives the change-record episode when announced). Internally consistent in use; tighten only if MF-5's edit touches the same sentences anyway.
- **N-3 (A).** §5.3's cluster paragraph cites a "sensitivity template published for the identical BIRD nesting" with no citation key and no reference entry. The computation verifies; the attribution dangles. Attach the key or drop the attribution phrase.
- **N-4 (A).** Abstract's "only announcement ingestion returns violations to the documentation band (0.017)" checked against T3: defensible (M2/EP-announced meets its criterion from an already-low baseline; it does not "return" anything). No change.

## GAPS — NOT FIXABLE BY TEXT (all already disclosed in §7 unless noted)

- **G1. C8 / second model family at scale** (32B replication not run): declared not-discharged in §5.7/§7. New spend/infrastructure (did not fit the 6 GiB VM cap). OPEN, disclosed.
- **G2. Run the excluded 12 headline sequences** (96 runs): $0 API, ~1–2 h local. Cheap insurance against the selection attack (B-M6). Optional, not disclosed as planned — Mohan's call.
- **G3. Data-visible + control strata at full scale** (~8–15 h local, $0 API): declared open work in §7/§8. OPEN, disclosed.
- **G4. Expert realism rating + real-derived realism subset:** human work, days; declared debts in §7. OPEN, disclosed.
- **G5. Summarised/compacted CH carrier; production top-k vector RAG:** new conditions (~960 runs each, ~11 h local each). Scoped out in §3.3/§5.7; the two generalisations a deployment-minded reviewer will demand first. OPEN, scoped.
- **G6. Same-sequences GPT-5 replication of Wave 1** (pilot comparability beyond direction): estimable ~$15–25 from pilot unit costs. New spend — requires Mohan's explicit approval; the $0-local standing constraint otherwise applies.

## ATTACKS THE DRAFT ALREADY DEFEATS (verified by Worker B)

Per-database clustering + multiplicity (cluster bootstrap, Holm — §5.3/§5.5; corroborated by LODO). Establishment conditionality (§5.3; exclusion recomputation agrees exactly). Announced residuals by type (§5.3 deprecation concentration matches the computed table). Oracle/C1 scoping (alias-reuse exception in Abstract, §5.4, §5.7, §8; concentration diffuse per B-M7). Attribution 926/926 (verified against trace fields; NM correctly excluded by construction). FR realism (mechanics disclosed verbatim in §3.3/§5.0/§5.7 with the retention-vs-ranking defence — answered for the retention claim; effect-size generalisation remains G5). Construct validity / BIRD-only / temp-0 scope (§5.7, §7 conditionality, incl. the semantic-layer counter-design boundary). GPT-5 pilot thinness (labelled existence-and-direction in §5.2/§5.6/§5.7; no directional reversal at scale).

## WHERE THE WORKERS AGREE / DIFFER

No substantive disagreement. The audits are complementary by design: Worker A's must-fixes are statement defects *inside* the text (it verified every reported number as correct); Worker B's are *absences* around correct numbers (per-type decompositions the pooled claims need as qualifications). The one overlap — FR announced/silent identity — produced MF-5 (A: §3.3 self-contradiction) and SF-6 (B: serving non-determinism nuance); both fixes are compatible and should be applied together. Severity adjudication by the coordinator: B's E1 and E2 are must-fixes because the sentences they qualify appear in headline positions (abstract/§5.3 C4 framing; §5.5 criterion verdict) and a reviewer computing the decomposition — as B did, at $0 — would read the unqualified forms as overclaims; B's E3 is a should-fix because the pooled M3 statement is accurate as far as it goes and the split strengthens rather than corrects.

## COUNTS

Consistency audit: 5 must-fix, 4 should-fix, 4 notes; headline-number verification **clean in full**. Adversarial audit: 3 required text changes (2 promoted to must-fix, 1 to should-fix here), 9 computed analyses (all headline claims survive), 6 gaps (5 disclosed, 1 optional-insurance). **Reconciled: 7 must-fix, 7 should-fix, 4 notes — every must-fix is a text edit.**
