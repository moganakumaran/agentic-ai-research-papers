# Reader-flow gap audit — programme note (2026-11-30)

Scope: whole-manuscript linear-read audit of Paper #1 in all three source copies
(named MD, anonymous MD, PVLDB main.tex), of the same species as the amendment-ID
gap: anything a linear reader of the PDF meets before its key is given, or a
pointer that does not land. Fix authority exercised: pure pointers, glosses, and
first-use expansions only; no claim reworded, no numeral changed (the only added
digit tokens are inside added §-pointers). PDFs not rebuilt.

## Part 1 — §1 amendment-log clause (approved fix)

- Named MD / Anonymous MD (§1): "They were amended only through dated
  amendments." → "They were amended only through dated amendments, logged in
  the frozen protocol released with this paper's artifacts."
- main.tex (§1, combined-sentence form): "…were frozen before any run and
  amended only through dated amendments." → "…and amended only through dated
  amendments, logged in the frozen protocol released with this paper's
  artifacts."

## Part 2 — gap inventory

### (a) Amendment IDs — CLEAN after Part 1, one fix
Every occurrence checked: (A14/A15) in §1 contributions (resolvable via the
Part 1 gloss two paragraphs earlier); "Amendment A16" spelled with date in the
§3.1 provenance heading and twice parenthetically in §3.2; "(Amendment A13;
§5.5)" in §3.3; spelled Amendment A14/A15 throughout §4, §5.2, §5.6; ranges
(A1–A16) in §4 and Artifact availability.
- FIXED: A6 was the only bare, unglossed ID at first use (§3.2, "A6 validated
  the adjustment by execution."). → "Amendment A6 validated…" in both MDs;
  tex: "Amendment A6 validated the adjustment by execution but never
  compared…". Later A6 uses (§3.2, §7) are clean once the first use is keyed.

### (b) Arm codes — one fix, rest clean
- FIXED: first body use of any arm code is §2's "Our A3 arm mirrors that
  design under a budget cap." — functionally glossed by the CHASE-SQL
  description but with no key to §3.3. → "Our A3 arm (arm codes are defined
  in §3.3) mirrors…" (tex: "(arm codes are defined in \S3.3)").
- §2's A1/A2 are functionally described in place (episodic arms replaying raw
  traces) and are keyed by the §3.3 pointer added earlier in §2. Clean.
- A0 and A4: first uses are §3.3's own intro line and bullets. Clean.
- A1-T: introduced at first use (§5.6) with its full description. Clean.
- Abstract and §1 use no arm codes. Clean.

### (c) Label tiers and failure classes — CLEAN
- L1–L4: first code use is the §3.1 table, which is the definition; all later
  uses (§3.2 "all L1", §4 "49-task L1 subset", §7) postdate it.
- F1–F9: defined in §3.5; first code uses (§5.5 F9, §6 F7) postdate it.
  §3.3's "failure class" is the plain term, not a code.

### (d) Defined terms — three fixes, rest clean/noted
- FIXED "attempt-matched": used from the title and abstract onward, defined
  only in §4 Analysis ("attempt-matched (same step limits)"). Pointer added
  at §1's first prose use: "…against audited labels (the accounting is
  defined in §4)." (tex: \S4).
- FIXED "acquisition rate": used in the abstract and §1 contribution 4
  before its §3.4 definition. Gloss added at §1 contribution 4: "(56.5%;
  episodes acquired per failure observed, defined in §3.4)". The abstract's
  use remains unglossed (abstract convention) and is now keyed by §1.
- FIXED "the frozen claim": referenced in §2 and §5.7; its operational
  content (the +12-point GO gate) is stated only in §4, and the claim is
  never quoted verbatim. Pointer added at first reference (§2): "Our frozen
  claim was stated in pass^k^ terms (§4)." (tex: "(\S4)").
- "compute-fair": only pre-definition occurrence is the Keywords line
  (metadata); defined in §4, restated in §7. Clean (noted).
- "GO margin": defined at first technical use in §4 (+12 points, CI
  excluding zero); §1's "decision margins" is the plain-language phrase,
  not the term. Clean (noted).
- "pass^k": introduced and defined in §2 before all results uses; pass@1
  is the k = 1 case in conventional notation. Clean.

### (e) Acronyms — two fixes, rest clean
- FIXED ITSM: sole use (§2) never expanded. → "ITSM (IT service
  management) traces" in all copies.
- FIXED CI: used from the abstract onward, never expanded (the MDs never
  spell "confidence interval"; the tex spells it only in the §5 figure
  \Description, after many uses). Expanded at abstract first use:
  "(95% confidence interval (CI) −5.7…+2.1)" (tex form with \% and math
  range).
- DiD: the abbreviation is never used; the term is always spelled
  "difference-in-differences". Clean.
- EX: the abbreviation is never used; the metric is always written
  "execution accuracy". Clean.
- Considered-and-standard, no fix: LLM, SQL, BIRD, API, CPU, DOI, OS (in
  "OS-style"); proper-name acronyms MERIT and MAST are introduced with
  context and citations.

### (f) Section cross-references — CLEAN
All §-pointers enumerated and verified against target headings and content
(MDs: 58 instances; tex: 57 \S instances, plus Appendix pointers below).
Every one lands, including §3.2→§7 (drift timeouts/reproduction),
§5.2→§7 (q356 fragility), §3.3→§5.5 (A13 cap fix), §5.6→§7 (store
provenance), §5.7→§4/§5.5 (sampling parameters).
- Tex only: "(Appendix~A)" in §4 → Appendix A (Prompts) exists;
  "(Appendix~A.5)" in §5.3 → A.5 (Memory / episode injection block) exists
  and carries the metadata-segment material. The MDs contain no appendix
  and no such pointers (cross-copy divergence, noted under (h)).

### (g) Figure and table references — figures clean; one RECOMMENDATION
- Figure 1 (drift composition) and Figure 2 (forest plot): referenced in
  text and present, with matching captions, in all copies. Clean.
- RECOMMENDATION ONLY (not fixed; fix would change numerals): the text
  calls the §5.4 drift table "Table 1" and the §5.7 pass^k table
  "Table 2" in all copies. In the tex, float source order is
  tab:labels (§3.1) → tab:drift → tab:passk, so the rendered numbers are
  Table 1 = label status, Table 2 = drift, Table 3 = pass^k: both
  hard-coded references are off by one. In the MDs the tables are
  unnumbered and three earlier tables (§3.1, §5.1, §5.2) precede them, so
  a counting reader cannot land the references unambiguously either.
  Recommended fix at the next revision: use \ref{tab:drift} /
  \ref{tab:passk} in the tex, and number or caption the MD tables
  consistently with the references.

### (h) Defined-but-unused / used-but-undefined — one fix, rest noted
- FIXED "mini": used in §5.5 and §5.7 (and lowercase in the tex §5.5) for
  the main-study model, never introduced. Gloss added where §4 first
  names the snapshot: "gpt-5-mini-2025-08-07 (mini in what follows)".
- L4 tier: defined with zero tasks; the paper itself discloses it was
  never used. Clean.
- F6, F8: defined in the §3.5 codebook, not individually reused later;
  completeness is their function. Clean (noted).
- "SQL-only" (abstract) precedes §3.1's two-file distinction, but the
  compound is self-describing and fully defined in §3.1. Clean (noted).
- "clean-51", "recall-control", "shadow store", "mercy call": each
  glossed at first use. Clean.
- Cross-copy divergence (noted, no fix): the tex carries Appendix A
  (verbatim prompt texts) that the MDs do not include; the MDs instead
  point to the released artifacts. Within each document every pointer
  resolves, so this is a divergence between versions, not a reader-flow
  gap inside either one.

## Verification (all three files)
- Whole-document numeral multisets vs pre-Part-1 baseline: identical
  except (i) digits inside the four added §-pointers per file
  (§4 ×2, §3.4, §3.3 → tokens '4' +2, '3.4' +1, '3.3' +1), and (ii) a
  tokenization artifact at the mini gloss, where "…-08-07, via" became
  "…-08-07 (mini…", so the token '07,' reads as '07'. No pre-existing
  numeral was added, removed, or altered in value.
- Em-dash characters: 0 in every copy (unchanged).
- Changed regions per file: exactly the nine edited lines (Part 1 + eight
  audit fixes), confirmed by diff.

## Addendum (2026-11-30): table-number reference fix — recommendation-only item CLOSED

Mohan approved the fix. Applied to all three source copies.

Enumeration (floats in order of appearance):
- MDs (both): (1) §3.1 label-status table, (2) §5.1 primary-contrast
  table, (3) §5.2 generate-and-select contrasts table, (4) §5.4 drift
  table, (5) §5.7 pass^k table. Hard-coded references found: exactly
  two per MD ("Table 1" for the drift table, "Table 2" for the pass^k
  table). Figure references are hard-coded ("Figure 1" drift
  composition, "Figure 2" forest plot) and already match appearance
  order; unchanged.
- PVLDB tex: table floats tab:labels (§3.1) = 1, tab:drift (§5.4) = 2,
  tab:passk (§5.7) = 3 (no §5.1/§5.2 table floats exist in the tex).
  Figure floats fig:drift = 1, fig:forest = 2, both already referenced
  via \ref. Hard-coded table references found: exactly two ("Table 1"
  for drift, "Table 2" for pass^k); the §3.1 reference was already
  Table~\ref{tab:labels}.

Changes:
- Tex: "Table 1 reports the arm contrasts..." ->
  "Table~\ref{tab:drift} reports the arm contrasts..."; "we report it
  in Table 2 for the primary contrasts" -> "we report it in
  Table~\ref{tab:passk} for the primary contrasts". The tex now has no
  hard-coded "Table <digit>" float references; all three table
  references are \ref-based.
- Both MDs: "Table 1 reports the arm contrasts..." -> "Table 4
  reports..."; "Table 2 reports it for the primary contrasts." ->
  "Table 5 reports it for the primary contrasts." (arXiv build order:
  labels 1, §5.1 2, §5.2 3, drift 4, pass^k 5.)

Verification: per-file git diff shows exactly the two reference lines
changed per file and nothing else; whole-document numeral diff confined
to the corrected reference digits (MDs: -1, -2, +4, +5, one each; tex:
-1, -2, with \ref label text carrying no numerals); em-dash characters
remain 0 in every copy. Rendered numbers are confirmed by float order
in the sources and can only be finally confirmed at the next PDF
rebuild (not rebuilt in this task).
