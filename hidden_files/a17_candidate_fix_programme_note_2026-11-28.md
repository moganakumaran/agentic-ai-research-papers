# Post-A16 text fix programme — 2026-11-28 (A17-candidate; NOT a protocol amendment)

**Status label.** This note records a *manuscript-text* fix programme driven by the
GPT-review adjudication of 2026-11-28. It is labelled "A17-candidate" for filing
convenience only. It does **not** renumber or extend the frozen protocol's amendment
series (A1–A16): no protocol term, split, manifest, analysis, or number in the study
record changed. Mohan / the protocol record owns any future A17 designation.

**Approval.** Mohan approved all five must-fix items on 2026-11-28 ("Apply the five
must-fix changes"), from Deliverable 4 of
`files/GPT Review - Verified Adjudication - 2026-11-28.md`. Replacement wordings are
Deliverable 3's, used verbatim (MD) or in LaTeX form (tex), with two flagged
adaptations noted under Fix 2.

**Pre-fix preservation.** The as-submitted arXiv v1 was archived before any edit:
`hidden_files/arxiv_v1_as_submitted_2026-11-28/`
- `paper-1-manuscript-named-arxiv-pdf_v1.pdf` — MD5 9ad67dfa183fc157ad89a26d96286026
- `Paper 1 Manuscript Draft - Named (arXiv)_v1.md` — MD5 49fe6bc0569cc38211f81de41abb9cd4
(MD5s match the pre-fix originals byte-for-byte.) The v1 upload stands as submitted;
the fixes create the corrected master for a future arXiv v2 and the PVLDB version.

## The five fixes and their sources

1. **§2 gap sentence + Wang corroboration.**
   - Gap sentence restored to §1's full conjunction: self-acquired *from its own
     detected failures* + self-approved *with no external verification of any kind
     before storage — no oracle, no gold, no human* + *evaluated attempt-matched with
     complete token accounting against audited corrected labels*.
   - Added immediately after the Wang et al. summary in §2: the ungated self-vote
     corroboration. Source: adjudication Analysis G / `hidden_files/gpt_adjudication_lit.md`
     (Wang et al., arXiv:2608.07213, §3.5, verified at body level): ungated bank
     −2.03 pp vs no memory, per-seed negative in all three seeds (42/7/13); audited
     ungated bank 5.6% correct; verified−ungated = +4.85 pp.
   - The pre-existing closing sentence "An earlier draft claimed the broader cell
     empty; that claim was wrong, and is corrected here." was **kept** (it remains a
     true correction disclosure; Deliverable 3's replacement covers the gap and
     gap-analysis sentences only).
   - No bibliography change: `wang2026crystallization` was already present and cited
     (tex) / listed (MD). In the tex, the added passage carries its own
     `\cite{wang2026crystallization}` (citation-mechanics adaptation of the MD wording).

2. **A3 corrected-label wording (abstract, Contribution 2, §8 echo).**
   - Source: adjudication Analysis E — paired difference-in-differences on the 49:
     **−2.04 points [−8.16, +4.59]**; all movement in the 12 result-changing tasks;
     the other 37 contribute exactly 0.00. Attenuation is therefore not statistically
     demonstrated; the defensible claim is non-robustness of A3's significance.
   - Abstract + Contribution 2: the "attenuation is a label effect on identical tasks,
     not a subset effect" assertion replaced by Deliverable 3's passage verbatim
     (DiD rounded as in Deliverable 3: −2.0 [−8.2, +4.6]).
   - Contribution 2 adaptation (flagged): the lead-in "that attenuates to +8.2 points
     … and to +1.3 points" was rewritten as a parallel list of the three readings
     (+9.8 original / +8.2 corrected / +1.3 verifier-matched) so the paragraph does not
     assert attenuation one sentence before the DiD passage disclaims it. No numbers
     changed.
   - §8 (Conclusion) echo: "The study's one apparent win attenuated under corrected
     labels on the identical tasks" → "was not robust to corrected labels on the
     identical tasks" — the paper's own §7 phrasing ("reported as not robust to label
     correction").
   - Reconciled and **left unchanged**, each checked against the DiD: §5.2's
     "margins attenuate but do not vanish", "The attenuation happens when the labels
     change on the same tasks…", "Two readings of the corrected-label attenuation
     remain live", and the fan-out sentences (all inside §5.2's explicit two-readings
     framing, which the adjudication's Issue 5 resolution accepts); §7's "The A3
     margin attenuates under corrected labels … it is reported as not robust to label
     correction, not as proof the original-label effect is spurious" (carries its own
     qualifier; cited approvingly by the adjudication).

3. **"Recurring failures" scoping (§6 + Conclusion).**
   - Source: adjudication Analysis A — exact failure-class match 17/67 codable pairs
     = 25.4% vs 17.5% permutation chance, p = 0.061 (n.s.); substantive matches
     10/67 = 14.9%; genuinely-recurring + episode-available pairs n = 7.
   - §6 first conclusion: "on recurring failures" → "on structurally similar
     recurring-task pairs" (Deliverable 3's final-conclusion wording).
   - Conclusion headline: "on recurring failures, and under drift" → "on structurally
     similar task pairs, and under drift".
   - The split's protocol name ("repeated-failure split" / "recurring-failure task
     pairs") is unchanged, as instructed; §3.2's existing scoping notes already state
     the pairing is structural and recurrence unmeasured.

4. **§7 episode precision (Store survivorship).**
   - Source: adjudication Analysis C — post-hoc execution audit of the 100 acquired
     Session-1 episodes: **24.0% (24/100) execution-correct vs original golds**
     (76 execute but return unequal results; 0 fail to execute; 0 timeouts at 90 s);
     supplementary basis: 33.9% (21/62) vs Jin corrected SQL where the coding
     manifest carries it.
   - The "never independently measured / did not score episode precision post hoc"
     sentences replaced by Deliverable 3's measured-result passage verbatim. The
     following sentence ("An oracle-acquired or curated store is a different
     treatment.") is unchanged.

5. **Public-repo `code/README-code.md` layout paragraph.**
   - Was: data artefacts "are **not** in this repository — they live … in the
     companion private repository". Verified false against the actual tree:
     `traces/` holds 59 `traces_*.jsonl` + episode journals (120 files); `data/`
     holds `splits_repeated.csv`, `manifest_v2.csv`, `drift_spec.csv` and the A16
     gold files; `results/` holds the analysis outputs; `paper/`, `protocol/` are
     in-package. BIRD and the Jin correction files are genuinely not redistributed
     (`data/README-data.md`).
   - Now: describes the study-layout expectation (inputs beside the code) and the
     release layout accurately, with a copy/symlink instruction for re-runs.
   - Note on location: the task brief named `~/workspace/paper1-failure-memory-code`
     for this fix, but no `README-code.md` exists there — its root `README.md` was
     checked and is accurate for that code-only repo (its artefacts genuinely live
     elsewhere). The false file is the public release repo's `code/README-code.md`;
     the fix was applied there.

## Copies inventory (all swept)

Canonical texts edited with exact-match, count-asserted replacements (8 replacements
per MD copy, 8 per tex copy, each exactly ×1 per copy):
1. `files/paper-1-pvldb-submission/main.tex` (+ `refs.bib` unchanged)
2. `~/workspace/paper1-public-release/paper/manuscript-pvldb.tex` (byte-identical to 1
   before and after; `refs.bib` identical, unchanged)
3. `files/Paper 1 Manuscript Draft - Named (arXiv).md`
4. `files/Paper 1 Manuscript Draft - Anonymous.md`
5. `files/paper-1-reviewer-package/02-paper-1-manuscript-anonymous.md`
6. `files/paper-1-reviewer-package/Paper 1 Manuscript Draft - Anonymous.md`
   (5 and 6 byte-identical to 4 before and after)
7. `files/paper-1-manuscript-named-arxiv-pdf/.src/manuscript-named.md`
8. `files/paper-1-manuscript-anonymous-pdf/.src/manuscript-anonymous.md`
   (Pre-existing divergence flagged, not touched: the .src named MD's §6 Zhao sentence
   still reads "the same logic our four-runs-per-task design … rest on" where the
   canonical MD carries the post-trim wording "within this model … by analogy, the
   premise … repeated runs carry information that single runs do not". The five fixes
   applied identically on top of both variants.)

Derived outputs rebuilt and text-verified:
- PVLDB `main.pdf` (TinyTeX, pdflatex → bibtex → pdflatex ×2): 12 pp total, refs
  begin p. 11, end p. 12, 0 errors / 0 undefined citations, MD5 88c6c0235e2979eb0faae78ca9d879d0;
  copied to public repo `paper/manuscript-pvldb.pdf`.
- arXiv named PDF (pandoc 3.14 → pdflatex; newtxtext, 12pt, linestretch 1.1, letter,
  1in margins; parameters re-derived from the v1 PDF's measured text block — margins
  72pt, glyph height 10.66pt, pitch 16.18pt — and reproducing 22 pp):
  MD5 4b024f53a082d263e62d254cf5e53635, Author metadata = Mogana Kumaran Sivaraman.
- arXiv anonymous PDF (same route, anonymised header): 22 pp,
  MD5 1efaa635e5d6dc31ce15347f7d921c3d, Author metadata empty, 0 occurrences of
  identifying strings; installed in both `files/paper-1-manuscript-anonymous-pdf/`
  and the reviewer package (the two were the same file before the fix and remain so).
- Reviewer package re-zipped: MD5 08b67a076e67ff48bf8f2c794ba11f7e (36 entries).
- Overleaf bundle regenerated with the fixed tex: MD5 cd7b26a1c3fc5bd00b3cb187501ff8ff.

Checked, **not** edited:
- Beginner explainer (`files/paper-1-explainer-for-beginners/`): swept for the
  affected claims. One Figure-2 caption in plain language — "The gain shrinks and
  stops being significant when you score against the corrected key" — is consistent
  with the corrected claim (it asserts loss of significance, not demonstrated
  attenuation) and was left, flagged here per instructions.
- Historical drafts (`Paper 1 Draft v1/v2.md` etc.): superseded, not live copies;
  not edited.

**Not applied (Deliverable 3 recommendations outside the approved five)** — recorded
so they are not lost: the §5.1 post-hoc robustness clause (official-EX and clustered
intervals), the §3.2/§7 measured-recurrence paragraph, and the §7 retrieval
identifiability bound (38–100%). Deliverable 4 classifies the first as optional and
the latter two as limitation-disclosure completions; none was in the approved
must-fix five.
