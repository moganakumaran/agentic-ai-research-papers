# §2 (Related Work) revision programme note — 2026-11-30

Approved by Mohan 2026-11-30 (items 1–7) plus an additional sentence-level trim
pass under the same rules. Applied to all three source copies: Named MD,
Anonymous MD, PVLDB main.tex. PDFs NOT rebuilt.

## Results
- MD (both copies, §2 identical): 1,181 → 1,046 words (−135).
- Tex: 970 → 872 words (−98) by raw token count (LaTeX commands included).
- Text outside §2 and §7 byte-identical in every copy (asserted in-script).
- Em dashes: 0 in all copies (rule already applied; none introduced).
- "formalises" / "distils": 0 in all copies (each occurred only in §2).

## Approved items
1. Spelling: formalises → formalizes (ExpGuard sentence); distils → distills
   (ExpeL sentence), all copies.
2. CHASE-SQL §2: "73.01% dev, 73.0% test" → "73.01% dev", matching §1.
3. Murshed duplication: stale-retrieval sentence cut from the Benchmarks block
   (kept in the Agent memory liability paragraph). Lead-in fixed to singular:
   "A recent audit reinforces the point from another angle." Tex: the combined
   "Two recent audits…" sentence likewise reduced to the Zhu and Cat audit;
   \cite{stalebench} remains live in the Agent memory paragraph.
4. Duplicated novelty sentence cut from the end of the August-2026 paragraph
   ("What had not been tested is the full deployment configuration above…").
   The final conjunction paragraph states the claim once.
5. Data agents compression: removed MAC-SQL 59.39 / 57.56 + discrepancy note
   (and its COLING 2025 / component parenthetical), MAG-SQL 61.08, CHESS
   ≈65–68 / ≈67–71 ranges, DIN-SQL 50.72, DSBench 34.12, DataAgentBench 57,
   DABstep 14.55. Earlier systems compressed to one numberless sentence;
   DIN-SQL carries the "decomposition gains are not inherently multi-agent"
   point without its figure; broader benchmarks close in one sentence
   ("report substantially lower best-agent accuracies, and data-agent
   evaluation remains unsettled"). Payload preserved: CHASE-SQL + A3 mirror,
   no cross-session failure memory, within-task compute, SQLAgent /
   schema-grounding.
6. Drafting-history meta-commentary cut ("An earlier draft claimed the broader
   cell empty…"). Gap analysis compressed to one sentence: "A gap analysis
   (two scoped passes over arXiv and major venues, November 2026) found no
   study in it."
7. Incident-memory paragraph compressed to Agrawal & Babu (84.3% kept) +
   ExpGuard + benign-vs-corrupted distinction, §5.4 forward reference kept.
   The limitation sentence was MOVED to §7 in every copy as a new final item,
   "**Corrupted experience.** §5.4 finds stale memory neutral under schema and
   data drift. Whether that neutrality extends to corrupted experience
   (misleading guidance in stored trajectories; §2) is untested here."
   (Tex: matching \item in the itemize list.)

## Additional trims (Mohan's open instruction)
- A1. "; human performance is 92.96%" cut from the Benchmarks block, all
  copies (known candidate; GPT-4's 54.89% kept). Decorative scene-setting,
  never used elsewhere.
- A2. MEM-SQL sentence "The pool is distilled offline into templates,
  reusable blocks, and concept–schema mappings." cut (MD); tex analogue
  "distilled offline into templates and components" cut. Enumerative detail;
  the payload (fixed pool of 823 benchmark-gold pairs; nothing in the store
  originates from the agent's own failures) is carried by the neighbouring
  sentences. Flagged here so it can be restored if Mohan prefers.
- Sentences examined and deliberately KEPT: "Version matters when quoting
  results" (part of the protected Spider 2.0 version note); "Label and metric
  validity is a live methodological problem…" (Benchmarks block thesis);
  MERIT's second-polarity sentence (defines the dual-polarity system);
  "Their abstract does not state what the verification is against"
  (adjudicated caveat); the τ-bench protocol sentences in Reliability
  (pre-empt the pass^k gate question).

## Numeral accounting (§2 only)
- MD removed: 73.0, 92.96, 59.39, 57.56, 61.08, 65, 68, 67, 71, 50.72, 34.12,
  57, 14.55 (approved + A1), plus 2025 (COLING year inside the item-5
  parenthetical), 4 (GPT-4 inside the removed MAG-SQL sentence), 2026
  (Murshed citation year, item 3). Added: none.
- Tex removed: 73.0, 92.96, 59.39, 57.56, 61.08, 65, 68, 50.72, 34, 57
  (the 34--57% range), 14.55, 2026 (Murshed citation year). Added: none.
- All protected figures verified present after the edit: Vo 66.34 / 69.79 /
  47.35 / 48.44; Wang 4.34, 5.6%, 2.03, three seeds; MEM-SQL 823; Jin 52.8% /
  498 / −9 to +9; Spider 2.0 17.0 / 21.3.

## Addendum — §2 micro-pass (2026-11-30, Mohan approved)

Five edits only, applied to both MD masters and main.tex:
1. Roadmap sentence cut (MDs only; the tex §2 has no roadmap sentence).
2. GPT-4 clause cut: MDs lost the standalone sentence "On it, GPT-4 reached
   54.89% execution accuracy."; tex lost the equivalent sentence. The BIRD
   identification sentence (12,751 pairs / 95 databases) is unchanged.
3. Data agents opener "Multi-agent Text-to-SQL is an active design space." cut;
   the block now opens with CHASE-SQL in all copies.
4. Generative Agents + MemGPT sentences merged into one in all copies. In the
   MDs the merged sentence adds the "(Park et al., 2023)" citation the
   Generative Agents sentence previously lacked (the tex already carried
   \cite{generativeagents}); both citations live in the tex.
5. Polarity sentence cut: standalone sentence in the MDs; in the tex it was a
   parenthetical inside the Vo sentence, removed leaving "oracle-verified,
   improving Spider ...".

Verification: MD §2 1,046 -> 1,010 words in both masters (the merge is net +5
words in the MDs because of the added Park citation, so the total is above the
~985-995 pre-estimate; pure cuts were 41 words). Tex §2 872 -> 852 tokens.
Numeral diff (MDs): removed 54.89 and the "4" of GPT-4; added exactly one
numeral, the "2023" of the prescribed Park citation. Tex: removed 54.89 and
"4"; added none. All protected figures verified present (Vo, Wang, MEM-SQL
823, Jin 52.8/498, Spider 17.0/21.3, Agrawal 84.3). Text outside §2
byte-identical in every copy (asserted programmatically); em dashes remain 0
paper-wide; tex brace balance 0 in §2. PDFs not rebuilt.
