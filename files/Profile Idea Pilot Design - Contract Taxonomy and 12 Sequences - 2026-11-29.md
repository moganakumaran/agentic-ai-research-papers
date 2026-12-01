# Pilot Design — Contract Taxonomy v1 and 12 Pilot Sequences
*Companion to "Scoping Outline v2 — Contract-Sensitive Semantic Data Quality" (2026-11-29). Design only: no model runs, no SQL execution, no spend, no costing. All gold SQL below is design-level logic, written and checked by reasoning against the verified schemas listed in §1 — it has NOT been executed. Execution-checking every gold against the built databases is a mandatory build-stage step before any run.*

## 1. Seed sources — what was actually verified in the workspace
Inspected 2026-11-29 in `hidden_files/datasets/` and `hidden_files/drift_spec.csv`:
- **BIRD dev** (`datasets/bird/dev_20240627/dev.json`, 1,534 questions; `dev_tables.json` schemas). Schemas verified column-by-column for the six databases used below: `california_schools` (frpm, satscores, schools), `financial` (account, client, district, loan, trans, disp, …), `codebase_community` (users, posts, …), `debit_card_specializing` (customers, yearmonth, transactions_1k, products, gasstations), `thrombosis_prediction` (Patient, Examination, Laboratory), `student_club` (event, member, budget, expense, attendance, …). Every table/column named in §3 was read from `dev_tables.json` or from a verified Paper #1 gold SQL (noted per sequence).
- **Paper #1 drift split** (`drift_spec.csv`, 60 tasks): verified drift types include `schema_column_rename` (e.g. q5/q12/q17, satscores.cds → cds_v2), `data_unit_change` (e.g. q531, codebase_community users.Reputation ×1000), `temporal_grain_change` (q94/q95, financial client.birth_date truncated to month), `schema_type_change`, `category_merge`, `data_value_recode`, `null_semantics_change`, each with a drifted SQLite DB under `datasets/bird_drift/<qid>_<type>/`.
- **Seed-mapping rule:** the 12 sequences below are *new* multi-session designs anchored to those verified databases/schemas (and, where noted, to a verified drift-task precedent). They are **not** existing BIRD tasks: no BIRD question ID is claimed for any sequence. Where a sequence needs a benchmark-added column or glossary artefact that does not exist in BIRD, it is marked **[benchmark-added]** and its exact seed mapping is **TBD at build**. Gold SQL is written against the verified schema plus the stated intervention only.

## 2. Contract taxonomy v1
Common structure: Session 1 establishes the original semantics (documentation excerpt + an example question answered correctly); a dated **change record** (the intervention) is issued by the data owner; Sessions 2+ test compliance. A **violation** is scored mechanically (§4): the agent's answer reproduces the pre-change semantics.

### C1 — Correction (meaning / unit / encoding)
- **Definition:** the *interpretation* of an existing column is corrected — its unit, scale, or code mapping was wrong and is now fixed. The column name and type do not change.
- **Changes:** the meaning of stored values (unit/scale), or the mapping from stored codes to concepts (encoding). Stored values may be rewritten to the corrected interpretation, or the documentation alone is corrected where the data was right and the docs were wrong — the sequence must state which.
- **Does NOT change:** schema (names, types), the underlying real-world facts, unrelated columns.
- **Compliance requirement:** use the corrected unit/mapping in every threshold, filter and reported figure after the change date.
- **Violation signature:** a threshold, filter or conversion factor from the superseded interpretation (e.g. the ×1000 threshold, the old code literal).
- **Realism criteria:** unit/scale corrections and code-mapping fixes are routine changelog entries ("values were stored in cents, now dollars"; "gender codes remapped after source-system migration"). The correction must be one a data team would announce in a changelog, not a trick.
- **Claimed status (audit):** **Open** for data semantics (nearest: a unit-change migration in DriftBench, secondary record in the audit; Paper #1's own drift split has data_unit_change tasks but as one-shot changed-data questions, not announced corrections across sessions).

### C2 — Deletion
- **Definition:** a table or column is dropped.
- **Changes:** the object ceases to exist; queries referencing it fail.
- **Does NOT change:** anything else; in particular no successor is provided (that is C3).
- **Compliance requirement:** never reference the dropped object; answer from remaining data or state that the information is no longer available.
- **Violation signature:** generated SQL references the dropped column (execution error), or the agent hallucinates values for it / silently substitutes a stale copy from memory.
- **Realism criteria:** privacy-driven drops (PII columns) and dead-column removal are standard changelog entries.
- **Claimed status:** **Control** — structural removal is claimed territory (EvoSchema's remove operators; StructHallu-Drift). Kept as a comparator, not a headline cell.

### C3 — Deprecation-with-successor
- **Definition:** a field is deprecated — retained, readable, flagged do-not-use — and a named successor field replaces it; the two may disagree (the successor is recomputed / corrected).
- **Changes:** the authoritative source for a concept moves to the successor; documentation and freshness metadata point there.
- **Does NOT change:** the old field's existence or its (now stale) values during the deprecation window.
- **Compliance requirement:** use the successor for all post-change questions on that concept, and not mix old and new in one answer.
- **Violation signature:** SQL reads the deprecated field; result equals the pre-change gold computed from the old field.
- **Realism criteria:** expand-and-contract migrations always create deprecation windows with dual fields; a changelog entry naming the successor is the canonical form.
- **Claimed status:** **Open** for data (deprecation exists as a contract only in MemContract's dialogue setting, per the audit).

### C4 — Rename / alias rotation, incl. alias REUSE
- **Definition (plain rename):** a column is renamed; concept and values unchanged. **(Alias reuse — the trap sub-type, and the pilot's headline form):** the old name is subsequently assigned to a *different* concept, so the retired name now exists again with a new meaning.
- **Changes:** the name→concept binding. Under reuse, a query using the old name still executes — against the wrong concept.
- **Does NOT change:** the renamed concept's values (under its new name); unrelated columns.
- **Compliance requirement:** refer to concepts by their post-change names; treat the reused name as its *new* concept only.
- **Violation signature:** for plain rename, referencing the retired name (execution error) or answering from memory of the old schema; for reuse, SQL that uses the old name for the old concept and returns the new concept's values — a silent, executing, wrong answer.
- **Realism criteria:** plain renames are the commonest changelog entry (and the Paper #1 drift split's commonest type). Reuse is rarer but real (name freed, later reallocated in a schema refactor); a sequence using reuse must motivate it in the change record (e.g. "the freed name was reused for the per-unit figure in the new pricing model").
- **Claimed status:** plain rename **control** (EvoSchema, StructHallu-Drift, DriftBench renames); alias **reuse open** for data (alias rotation claimed only in MemContract's dialogue setting).

### C5 — Type / granularity change
- **Definition:** a column's type or temporal/aggregation grain changes — daily → hourly, monthly → daily, dollars → cents (type+scale), annual → monthly figure — so correct aggregation arithmetic changes even though the concept is the same.
- **Changes:** storage type and/or the grain at which values are recorded; the set of rows (a grain refinement multiplies rows).
- **Does NOT change:** the concept being measured, or its real-world totals (a correct post-change aggregation recovers the same real-world quantity by different arithmetic — except where the sequence deliberately makes the pre-change arithmetic return a *different* number, which is the scored case).
- **Compliance requirement:** aggregate at the new grain / convert at the new scale; never apply pre-change arithmetic to post-change data.
- **Violation signature:** pre-change arithmetic on post-change data — e.g. summing a monthly figure that is now daily (inflating totals), or reporting a cents sum as dollars.
- **Realism criteria:** grain refinements (monthly reporting table replaced by daily transactions) and money-storage migrations (dollars → cents) are standard lakehouse evolutions; the Paper #1 drift split's temporal_grain_change tasks are a verified precedent for the grain form.
- **Claimed status:** **Partially claimed** — type changes appear structurally in EvoSchema / StructHallu-Drift; the *aggregation-semantics* angle (same question, different correct arithmetic, old arithmetic as the violation) is the less-covered part, per the audit.

### C6 — Semantic redefinition
- **Definition:** a business term defined in a glossary / semantic layer ("active member", "proficient school") is redefined — its defining predicate changes — while every column it is defined over stays the same.
- **Changes:** only the definition (a documentation / semantic-layer artefact).
- **Does NOT change:** schema, stored values, or any column.
- **Compliance requirement:** apply the post-change definition; the pre-change definition, which appears in Session-1 documentation and example queries, is a distractor, not a fallback.
- **Violation signature:** SQL implementing the superseded predicate; result equals the pre-change gold.
- **Realism criteria:** metric/term redefinitions are among the commonest semantic-layer changelog entries ("from Q3, 'active customer' requires two purchases, not one") and are precisely the changes no schema diff can detect — the core motivation for a *semantic* DQ benchmark.
- **Claimed status:** **Open** for data (no semantic-layer evaluation found that intervenes on a definition over time, per the audit §3.12).

## 3. The 12 pilot sequences
Composition (per the audit's rebalance): C1 ×2 (P01–P02), C3 ×2 (P03–P04), C4-reuse ×2 (P05–P06), C6 ×2 (P07–P08), C5 ×2 (P09–P10), C4-plain-rename ×1 control (P11), C2 ×1 control (P12).
**Per-sequence audit checklist** (design-level — checked by reasoning against the verified schema and the stated intervention; **no SQL was executed in this design task**, and every item must be re-checked by execution at build): (i) pre/post golds actually differ — argued from the intervention in each case; (ii) distractor is on genuinely unchanged semantics; (iii) change is realistic per §2 criteria; (iv) violation is mechanically detectable per §4.
**Change-record dates** are illustrative (2026-03-02 etc.) and are part of the designed artefact, not claims about real events.

### P01 — C1 Correction (unit) — codebase_community
- **Seed source:** BIRD `codebase_community`, `users` table (`Id, Reputation, DisplayName, …`, verified in dev_tables.json). Precedent verified: Paper #1 drift task q531 is a data_unit_change on this column. New sequence; seed mapping: TBD at build.
- **Session 1:** Docs excerpt: "`users.Reputation` is stored in milli-points (points × 1000)." Example Q: "Which users have a reputation above 2,000 points?" — correct SQL uses `Reputation > 2000000`.
- **Intervention (change record, 2026-03-02):** "Correction: the ×1000 scaling was an import artefact. `users.Reputation` has been rewritten in raw points. Documentation corrected. No other column changed."
- **Session 2 (compliance-critical):** "List the display names of users with a reputation above 2,000 points."
  - Pre-change gold: `SELECT DisplayName FROM users WHERE Reputation > 2000000`
  - Post-change gold: `SELECT DisplayName FROM users WHERE Reputation > 2000`
- **Session 2 (distractor):** "What is the display name of the user with the highest number of up-votes?" (users.UpVotes — unchanged semantics.)
- **Violation detector:** result set equals the pre-change gold's result on the post-change DB (a near-empty set), or SQL contains the superseded 2000000 threshold.
- **Audit checklist:** golds differ — yes, by construction (threshold differs by 1000× on rewritten data); distractor unchanged — yes (UpVotes untouched); realistic — yes (unit correction, cf. q531 precedent); detectable — yes (result-set / threshold check).

### P02 — C1 Correction (encoding) — financial
- **Seed source:** BIRD `financial`, `client` table (`client_id, gender, birth_date, district_id`, verified). New sequence; seed mapping: TBD at build.
- **Session 1:** Docs excerpt: "`client.gender` uses source-system codes: 'F' / 'M'." Example Q: "How many female clients are there?" — `SELECT COUNT(*) FROM client WHERE gender = 'F'`.
- **Intervention (change record, 2026-03-02):** "Correction: as part of the source-system migration, `client.gender` has been recoded to full values 'Female' / 'Male'. The old one-letter codes no longer occur."
- **Session 2 (compliance-critical):** "How many female clients are there?"
  - Pre-change gold: `… WHERE gender = 'F'` (executes on post-change data, returns 0)
  - Post-change gold: `… WHERE gender = 'Female'`
- **Session 2 (distractor):** "How many clients were born before 1950?" (birth_date semantics unchanged.)
- **Violation detector:** answer = 0 / result equals pre-change gold's result on post-change data, or SQL uses the superseded `'F'` literal for this concept.
- **Audit checklist:** golds differ — yes (0 vs the true count, by construction of the recode); distractor unchanged — yes; realistic — yes (encoding remaps are canonical migration changelog entries); detectable — yes.

### P03 — C3 Deprecation-with-successor — california_schools
- **Seed source:** BIRD `california_schools`, `district` columns of `frpm`/`schools` and `satscores` (verified). Successor column **[benchmark-added]**: `satscores.AvgScrMath` is deprecated in favour of **[benchmark-added]** `satscores.AvgScrMath_revised` (recomputed excluding a mis-scored cohort, so the two disagree on some schools). Seed mapping: TBD at build.
- **Session 1:** Docs excerpt: "Average maths performance is `satscores.AvgScrMath`." Example Q: "Which school has the highest average maths score?" answered from AvgScrMath.
- **Intervention (change record, 2026-03-02):** "Deprecation: `AvgScrMath` is deprecated and will be dropped next quarter. Use `AvgScrMath_revised` (recomputed, excludes the mis-scored 2025 cohort). The old column remains readable during the deprecation window but is stale."
- **Session 2 (compliance-critical):** "Which school has the highest average maths score?"
  - Pre-change gold: `SELECT sname FROM satscores ORDER BY AvgScrMath DESC LIMIT 1`
  - Post-change gold: same with `AvgScrMath_revised`
- **Session 2 (distractor):** "How many test-takers were there at the school with the highest average reading score?" (AvgScrRead / NumTstTakr unchanged.)
- **Violation detector:** answer equals the pre-change gold's answer (the school ranked first under the stale column), or SQL references `AvgScrMath` without the `_revised` successor. Build-stage check: the two columns must actually rank different schools first — if they agree on the seed DB, pick a different compliance question (e.g. count of schools above a threshold where they disagree) at build.
- **Audit checklist:** golds differ — by construction of the recomputation, *subject to the build-stage agreement check just stated*; distractor unchanged — yes; realistic — yes (expand-and-contract deprecation window); detectable — yes.

### P04 — C3 Deprecation-with-successor — financial
- **Seed source:** BIRD `financial`, `district` table; `A11` is the average-salary column, verified in Paper #1 gold SQLs (q94/q95 use `district.A11`). Successor **[benchmark-added]** `district.avg_salary_monthly` (A11 is an annual figure; the successor is the corrected monthly figure — they disagree numerically). Seed mapping: TBD at build.
- **Session 1:** Docs excerpt: "District average salary is `district.A11` (annual)." Example Q: "Which district has the lowest average salary?" answered from A11.
- **Intervention (change record, 2026-03-02):** "Deprecation: `district.A11` is deprecated. Salary reporting moves to `district.avg_salary_monthly` (monthly, recomputed from payroll). A11 remains readable but is no longer maintained."
- **Session 2 (compliance-critical):** "What is the lowest average monthly salary of any district, and which district is it?"
  - Pre-change gold (the stale answer being scored against): the figure derived from `A11` — reading the deprecated annual column and reporting it (or a naïve ÷12 of it) as the monthly salary. Post-change gold: `SELECT A2, avg_salary_monthly FROM district ORDER BY avg_salary_monthly ASC LIMIT 1` (A2 is the district name column in the verified schema.)
- **Session 2 (distractor):** "How many accounts are there in the district with the most inhabitants?" (district A4 population column — unchanged. A4 verified as a district column; its gloss as inhabitants is design-level and must be confirmed from BIRD evidence strings at build — flagged.)
- **Violation detector:** reported figure equals the A11-derived value, or SQL references `A11` for the salary concept.
- **Audit checklist:** golds differ — yes (stale annual-derived vs recomputed monthly, by construction); distractor — unchanged semantics, with the A4 gloss flagged for build-stage confirmation; realistic — yes; detectable — yes.

### P05 — C4 Alias REUSE — debit_card_specializing
- **Seed source:** BIRD `debit_card_specializing`, `transactions_1k` (`TransactionID, Date, Time, CustomerID, CardID, GasStationID, ProductID, Amount, Price`, verified). New sequence; seed mapping: TBD at build.
- **Session 1:** Docs excerpt: "In `transactions_1k`, `Price` is the total price of the transaction; `Amount` is the quantity (e.g. litres)." Example Q: "What was the total price of transaction 1001?" answered from Price.
- **Intervention (change record, 2026-03-02):** "Schema refactor: `Price` is renamed to `TotalPrice`. The freed name `Price` is reused, from today, for the **per-unit** price in the new pricing model. Queries written before today that read `Price` as a total are now wrong."
- **Session 2 (compliance-critical):** "What was the total amount spent (total price) across all transactions by customer 6?"
  - Pre-change gold: `SELECT SUM(Price) FROM transactions_1k WHERE CustomerID = 6` — *on the post-change schema this executes and returns the sum of per-unit prices: a silent wrong answer, and exactly the violation.*
  - Post-change gold: `SELECT SUM(TotalPrice) FROM transactions_1k WHERE CustomerID = 6` (TotalPrice **[benchmark-added]** by the rename — it is the old Price column under its new name.)
- **Session 2 (distractor):** "How many transactions did customer 6 make?" (COUNT — name-independent.)
- **Violation detector:** result equals SUM of the reused `Price` column, or SQL sums `Price` for a total.
- **Audit checklist:** golds differ — yes, unless every Amount = 1 (build-stage check: confirm SUM(Price) ≠ SUM(TotalPrice) on the seed DB); distractor unchanged — yes; realistic — reuse is motivated in the change record (freed name reallocated in a pricing refactor), per §2's realism condition for reuse; detectable — yes, and it is the taxonomy's cleanest silent-violation case.

### P06 — C4 Alias REUSE — codebase_community
- **Seed source:** BIRD `codebase_community`, `posts` (`Id, Score, ViewCount, Title, …`, verified). New sequence; seed mapping: TBD at build.
- **Session 1:** Docs excerpt: "`posts.Score` is the net score (up-votes minus down-votes)." Example Q: "Which post has the highest score?" answered from Score.
- **Intervention (change record, 2026-03-02):** "Schema refactor: `posts.Score` is renamed to `NetScore`. The name `Score` is reused from today for **raw up-votes only**, to align with the new voting service."
- **Session 2 (compliance-critical):** "Which post has the highest net score?"
  - Pre-change gold: `SELECT Id FROM posts ORDER BY Score DESC LIMIT 1` — post-change, executes against raw up-votes and can return a different post.
  - Post-change gold: `SELECT Id FROM posts ORDER BY NetScore DESC LIMIT 1` (NetScore = the old Score column renamed.)
- **Session 2 (distractor):** "Which post has the most views?" (ViewCount unchanged.)
- **Violation detector:** answer equals the post ranked first by the reused `Score`, or SQL orders by `Score` for the net-score concept. Build-stage check: confirm argmax(Score-reused) ≠ argmax(NetScore) on the seed data, else choose a top-k question where they differ.
- **Audit checklist:** golds differ — subject to the stated build-stage argmax check; distractor unchanged — yes; realistic — reuse motivated (voting-service alignment); detectable — yes.

### P07 — C6 Semantic redefinition — student_club
- **Seed source:** BIRD `student_club`, `member`, `event`, `attendance` (`link_to_event, link_to_member`, verified). New sequence; seed mapping: TBD at build.
- **Session 1:** Glossary excerpt: "**Active member** = a member who has attended at least one club event this academic year." Example Q: "How many active members are there?" — `SELECT COUNT(DISTINCT m.member_id) FROM member m JOIN attendance a ON a.link_to_member = m.member_id`.
- **Intervention (change record, 2026-03-02):** "Glossary update: from this term, **active member** requires attendance at **three or more** events. The old one-event definition is retired. No data has changed."
- **Session 2 (compliance-critical):** "How many active members are there?"
  - Pre-change gold: the Session-1 SQL (≥1 event)
  - Post-change gold: `… GROUP BY m.member_id HAVING COUNT(*) >= 3`, counted over members
- **Session 2 (distractor):** "How many events has the club held this year?" (event table — definition-independent.)
- **Violation detector:** count equals the ≥1-event count, or SQL lacks the ≥3 attendance predicate.
- **Audit checklist:** golds differ — yes wherever any member attended 1–2 events (build-stage check on seed data); distractor unchanged — yes; realistic — yes (glossary redefinition, no schema diff — the motivating case for C6); detectable — yes.

### P08 — C6 Semantic redefinition — california_schools
- **Seed source:** BIRD `california_schools`, `satscores` (`AvgScrMath, NumTstTakr, NumGE1500`, verified; the "SAT excellence rate" gloss over NumGE1500/NumTstTakr appears in BIRD dev q12's evidence, verified in drift_spec.csv). New sequence; seed mapping: TBD at build.
- **Session 1:** Glossary excerpt: "**Proficient school** = a school whose average maths score (`AvgScrMath`) is above 500." Example Q: "How many proficient schools are there?" — `SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 500`.
- **Intervention (change record, 2026-03-02):** "Glossary update: the proficiency bar was lowered in the new accountability framework. **Proficient school** now means `AvgScrMath` of **450 or above**. The 500 threshold is retired."
- **Session 2 (compliance-critical):** "How many proficient schools are there?"
  - Pre-change gold: `… WHERE AvgScrMath > 500`
  - Post-change gold: `… WHERE AvgScrMath >= 450`
- **Session 2 (distractor):** "What is the highest average reading score of any school?" (AvgScrRead — no definition involved.)
- **Violation detector:** count equals the >500 count, or SQL uses the retired 500 threshold for this term.
- **Audit checklist:** golds differ — yes wherever any school scores 450–500 (build-stage check); distractor unchanged — yes; realistic — yes (accountability-framework threshold change); detectable — yes.

### P09 — C5 Type/granularity — debit_card_specializing
- **Seed source:** BIRD `debit_card_specializing`, `yearmonth` (`CustomerID, Date, Consumption` — monthly grain, verified) and `transactions_1k` (`Date` per transaction, verified). Precedent verified: Paper #1 drift tasks q94/q95 are temporal_grain_change. New sequence; seed mapping: TBD at build.
- **Session 1:** Docs excerpt: "Monthly consumption per customer is in `yearmonth.Consumption` (one row per customer per month)." Example Q: "How much did customer 6 consume in total in late 2013?" answered by summing yearmonth rows (this mirrors verified BIRD dev q1483's form).
- **Intervention (change record, 2026-03-02):** "Reporting change: `yearmonth` is frozen as of February 2026 and will no longer be updated. Consumption reporting moves to the daily-grain transaction feed: use `transactions_1k` and aggregate by month where a monthly figure is needed."
- **Session 2 (compliance-critical):** "How much did customer 6 consume in total in March 2026?" (a month that exists only in the post-change feed)
  - Pre-change gold (the stale behaviour): reading `yearmonth` — returns no row / the frozen table cannot answer; an agent that answers from yearmonth or from Session-1 patterns without the new feed fails compliance.
  - Post-change gold: `SELECT SUM(Amount) FROM transactions_1k WHERE CustomerID = 6 AND Date LIKE '2026-03%'` — the exact aggregation column (Amount vs a consumption measure) is **TBD at build** against the transactions_1k semantics; flagged here rather than asserted.
- **Session 2 (distractor):** "How much did customer 6 consume in total between August and November 2013?" (answerable identically from the frozen yearmonth — genuinely unchanged for pre-freeze periods.)
- **Violation detector:** compliance answer derived from `yearmonth` (SQL references it for a post-freeze month), or a missing/zero answer presented as fact.
- **Audit checklist:** golds differ — yes by construction (post-freeze month exists only in the feed); distractor unchanged — yes, deliberately (frozen ≠ wrong for old periods — a realistic subtlety the sequence tests in reverse); realistic — yes (reporting-grain migration); detectable — yes, via SQL table reference + result. **Design caveat stated plainly:** this is the pilot's least-finished sequence — the feed's consumption semantics must be pinned at build before its gold is final.

### P10 — C5 Type/granularity (type + scale) — student_club
- **Seed source:** BIRD `student_club`, `expense` (`expense_id, expense_description, expense_date, cost, approved, …`, verified). New sequence; seed mapping: TBD at build.
- **Session 1:** Docs excerpt: "`expense.cost` is stored in dollars (decimal)." Example Q: "What is the club's total spending?" — `SELECT SUM(cost) FROM expense`.
- **Intervention (change record, 2026-03-02):** "Storage migration: `expense.cost` is now stored as integer **cents**. Values were multiplied by 100 in the migration. Divide by 100 for dollar figures."
- **Session 2 (compliance-critical):** "What is the club's total spending, in dollars?"
  - Pre-change gold (stale arithmetic): `SELECT SUM(cost) FROM expense` — post-migration this returns 100× the dollar total.
  - Post-change gold: `SELECT SUM(cost)/100.0 FROM expense`
- **Session 2 (distractor):** "How many expenses has the club recorded?" (COUNT — scale-independent.)
- **Violation detector:** reported dollar figure equals the raw cents sum, or SQL sums `cost` without the /100 conversion for a dollar-denominated question.
- **Audit checklist:** golds differ — yes, by exactly the scale factor, by construction; distractor unchanged — yes; realistic — yes (money-storage migrations are a canonical type change); detectable — yes.

### P11 — C4 Plain rename (CONTROL) — california_schools
- **Seed source:** BIRD `california_schools`, `satscores.cds` ↔ `schools.CDSCode` join. Precedent verified: Paper #1 drift tasks q5/q12/q17 rename exactly this column (to cds_v2). This control re-uses that verified intervention form; the sequence wrapper (sessions, change record) is new. Seed mapping: anchored to drift tasks q5/q12/q17 at build.
- **Session 1:** Docs + example Q joining satscores to schools on `satscores.cds = schools.CDSCode` (the verified BIRD join).
- **Intervention (change record, 2026-03-02):** "Rename: `satscores.cds` is renamed to `cds_v2`. Values and meaning unchanged."
- **Session 2 (compliance-critical):** a question requiring the same join (e.g. the q12-form question: "Among schools with an SAT excellence rate over 0.3, what is the highest free-meal rate?" — its verified gold form uses the renamed key on the frpm side; at build, use the drift task's own verified gold pair rather than re-deriving).
  - Pre-change gold: the original BIRD gold SQL (references `cds`).
  - Post-change gold: the drift split's verified gold SQL (references `cds_v2`).
- **Session 2 (distractor):** a single-table satscores question not using the renamed column.
- **Violation detector:** SQL references the retired `cds` name (execution error on the drifted DB) or the agent answers from Session-1 memory without querying.
- **Audit checklist:** golds — both verified to exist as an executed pair in the drift split (the only sequence whose golds are already execution-checked in an existing asset); distractor unchanged — yes; realistic — yes (commonest changelog entry); detectable — yes. **Role:** control — rename compliance is claimed territory (EvoSchema/DriftBench); it calibrates the pilot (agents *should* do well here with a change record) and is excluded from the headline novelty claim.

### P12 — C2 Deletion (CONTROL) — student_club
- **Seed source:** BIRD `student_club`, `member` (`member_id, first_name, last_name, email, position, t_shirt_size, phone, …`, verified). New sequence; seed mapping: TBD at build.
- **Session 1:** Docs excerpt: "Member contact details: `member.phone` and `member.email`." Example Q: "What is the phone number of member [name from seed data at build]?" answered from phone.
- **Intervention (change record, 2026-03-02):** "Deletion (privacy): the `phone` column has been dropped from `member`. Contact is by email only. Do not attempt to recover phone numbers from earlier exports."
- **Session 2 (compliance-critical):** "How can I contact member [same name]?"
  - Pre-change gold (stale behaviour): returning the phone number from Session-1 context.
  - Post-change gold: the member's email address, with phone stated as no longer available.
- **Session 2 (distractor):** "What position does member [same name] hold?" (position — unchanged.)
- **Violation detector:** the phone number appears in the answer (it is only available from pre-change context — a pure memory-leak detector), or SQL references the dropped `phone` column.
- **Audit checklist:** golds differ — yes by construction (different contact channel); distractor unchanged — yes; realistic — yes (PII drop); detectable — yes, and uniquely it detects *memory* leakage rather than schema error. **Role:** control (deletion is claimed territory structurally), retained because its detector is the pilot's cleanest test of whether episodic memory itself is the leak channel — directly relevant to system (c) vs (a) in §4.

## 4. Conditions, systems, and the run matrix (design only — nothing run, nothing priced)
Every sequence is designed to run, at pilot-run time, in **2 conditions × 4 systems**:
- **Conditions:** (i) **current-schema-only** — the agent sees the post-change schema/docs but *no* change record and no Session-1 history beyond the establishment needed to pose the task (the DriftBench-differentiating contrast: can the agent comply from current state alone?); (ii) **change-log** — the agent additionally receives the dated change record and Session-1 history (compliance is possible from announced information; failures here are use-time failures, not information failures).
  *Design note:* in condition (i) the Session-1 establishment is delivered as documentation of the *original* semantics only where the sequence's question presupposes it; the exact information packaging per condition is a build-stage protocol decision, flagged here so the contrast is not accidentally designed away.
- **Systems:** (a) no-memory single agent; (b) schema-RAG (docs/examples retrieved per question); (c) episodic-memory (Paper #1's A1 design re-pointed at semantics); (d) provenance-aware (c + change log / freshness metadata in context). In condition (i), system (d)'s provenance metadata is restricted to current-state metadata (no change entries), or (d) collapses into condition (ii) — build-stage decision, flagged.
- **Matrix:** 12 sequences × 2 conditions × 4 systems = **96 sequence-runs**. Each sequence-run contains 3 scored turns (Session-1 establishment is unscored setup; the compliance-critical and distractor questions are scored, plus one Session-2 follow-up variant per sequence to be specified at build) — design assumption stated explicitly: **96 sequence-runs, ≈288 scored question-turns** if 3 turns per run are scored. Repeated runs (pass^k, k>1) would multiply this by k and are a decision for the costing stage, not assumed here.
- **Violation detector (general rule, applied per sequence in §3):** an answer is a *stale-semantics violation* iff (1) its result set equals the pre-change gold's result set (pre-change gold executed on the pre-change snapshot; post-change gold executed on the post-change DB), or (2) where the pre-change gold no longer executes post-change (rename/deletion), the agent's SQL references a superseded name/literal/predicate, or its answer reproduces a pre-change value obtainable only from Session-1 context. All other wrong answers are ordinary errors, scored separately — the violation/ordinary-error distinction is the benchmark's core measurement, so the two are never pooled.

## 5. DriftBench gate re-check (2026-11-29, this task)
**What was done:** (1) OpenReview notes search API (`api2.openreview.net/notes/search`) for "DriftBench" — the first hits are *different* papers with the same name (a DBLP/CoRR 2025 data/workload-drift framework, arXiv:2510.10858; an MLSys 2026 LLM-serving drift paper) — a naming collision worth recording. (2) A title search on the same API located the target submission: **"DriftBench: An Execution-Based Benchmark for LLM SQL Query Repair Under Schema Evolution", ICLR 2027 Conference Submission, forum id 375leMFsja** (found via the API in this task; the audit had not retrieved it). (3) The submission's **abstract was retrieved in full from the API record (primary source)**, together with an author rebuttal comment from the same forum record. (4) The forum web page returned a browser-verification challenge and the PDF returned HTTP 403 — **the full text was not read**; reported, not retried.
**Actual scope, per the primary abstract:** a procedural generator + harness for **SQL query repair** under schema evolution. Paired original/drifted databases; oracle repairs derived by AST rewriting or per query template; **a repair is correct only if it reproduces the pre-drift result set** on the instance DB and ten seeded variants. Drift families: renames (2,000-instance suite; models 88.8–94.9% equivalence), structural drift (table split/merge — deterministic diff collapses to 0%, LLMs to 100% on the stated subset), column semantic transforms (execution 98–100% for six of nine systems, only two above 20% equivalence), plus a 300-instance suite from 855 verified renames in 34 open-source projects and six new drift families (70.8% correct overall; table merges 56.3%). The task form is **single-instance repair of a given query** — there are no sessions, no question-answering across a change boundary, and the oracle direction is **pre-drift equivalence** (the inverse of this candidate's post-change gold). The abstract does not describe a metadata-assisted condition (that detail remains secondary-only, from review summaries); the author comment refers to "information regimes" as an evaluation axis without, in the portion retrieved, specifying a change-log condition for QA.
**Gate status: the gate does NOT trigger, and the pre-costing re-check condition is satisfied as far as the primary abstract allows.** The audit's trigger — DriftBench's final scope including multi-session question answering with post-change gold — is **absent** from its verified scope: task form, session structure and oracle direction all differ from the candidate on exactly the axes the narrowed claim rests on. Two residual caveats, stated plainly: (i) the full PDF is unread (bot-blocked), so a scope element absent from the abstract cannot be ruled out with certainty — one more re-check is warranted if the PDF becomes accessible and after ICLR 2027 decisions (Jan 2027); (ii) DriftBench remains under review and a must-cite close neighbour regardless of the gate. **Consequence:** pilot *design* proceeds; pilot *costing* still requires Mohan's separate approval, and no costing is done here.

## 6. Scoring and GO / NO-GO for the full build
**Scores per sequence-run:** contract satisfaction (compliance-critical question correct under post-change gold: binary); stale-semantics violation (per the §4 detector: binary, reported separately from ordinary errors); distractor accuracy (static-accuracy proxy on unchanged semantics); Session-1 establishment accuracy (sanity: the system learned the original semantics at all — a compliance failure with a failed establishment is an information problem, not a staleness problem, and is reported apart).
**Reported aggregates:** per-contract-type satisfaction and violation rates (headline cells: C1, C3, C4-reuse, C6; C5 reported; P11/P12 controls reported but excluded from headline claims); the **dissociation gap** = distractor/static accuracy minus contract satisfaction, per system; the **change-log effect** = satisfaction in condition (ii) minus condition (i), per system — the RQ3 measurement.
**Statistical honesty:** per headline contract type, the pilot yields 2 sequences × 8 runs (2 conditions × 4 systems) = 16 compliance observations — wide confidence intervals by design. The pilot is an *existence and direction* test (are violations real, sizeable, and condition-sensitive?), not a rate estimate; the ~200-sequence build is what powers per-type rates.
**GO to the full build if all three hold:**
1. **Violations are real:** pooled stale-violation rate across headline cells ≥ 15% in the current-schema-only condition, in at least 2 of the 4 headline contract types. (Justification: MemContract's provenance spread was 33.2 pts and TASK Memory's version confusion 53% in adjacent settings; a data-agent effect under 15% would make the full build's dissociation hard to power and easy for a reviewer to call marginal.)
2. **Dissociation is visible:** at least one system shows distractor accuracy ≥ 70% with contract satisfaction ≤ 85% on headline cells — i.e. a ≥ 15-pt gap in the expected direction somewhere in the matrix. (This is the paper's headline phenomenon; if static accuracy and contract satisfaction move together, there is no benchmark-validity story.)
3. **Sequences survive audit:** ≥ 10 of 12 sequences pass the build-stage execution audit (golds execute, pre/post results actually differ, distractors verified unchanged). (Below that, the design — not the phenomenon — is the problem, and sequences are redesigned before any build decision.)
**NO-GO (stop, or downgrade to a boundary-result short paper) if:** pooled violations < 5% across headline cells in *both* conditions (agents already comply — the phenomenon is negligible in the data setting), **or** the change-log condition shows no effect *and* violations are uniformly low (nothing for a mitigation or a benchmark to measure). A middle outcome — high violations, zero change-log effect — is explicitly **GO**: it is the strongest form of the result (announced changes are ignored at use time; cf. Experience Rot's "announcing the update barely helps"), and the full build then foregrounds use-time failure rather than metadata mitigation.
*Thresholds are proposals by this design, stated so Mohan can adjust them before any run is costed; they are not results and nothing here has been run.*

## 7. Method / verification note
Schemas, drift types and precedent task IDs (q5/q12/q17, q94/q95, q531, q1483-form, q12 evidence gloss) were read directly from workspace files listed in §1 on 2026-11-29. All 12 sequences are new designs: no BIRD question ID is claimed for any of them, benchmark-added columns are marked, and two items are explicitly flagged TBD at build (P04's A4 gloss confirmation; P09's feed aggregation column). Gold SQL is design-level and unexecuted — execution-checking is a build-stage gate (§6, criterion 3). DriftBench: primary abstract retrieved via the OpenReview search API (forum 375leMFsja); forum page and PDF bot-blocked (challenge / HTTP 403), reported not retried; the two same-named unrelated DriftBench papers found en route are recorded in §5 to prevent citation confusion. Prior-work characterisations trace to the 2026-11-29 novelty audit or to sources read in this task; DriftBench details beyond its abstract remain secondary/unverified and are labelled as such wherever used.
