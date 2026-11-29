#!/usr/bin/env python3
"""Second-review MD edits (2026-11-28): exact-match, count-asserted replacements
applied to every Markdown copy of the Paper #1 manuscript."""
import pathlib, sys

F = pathlib.Path.home() / "workspace/goals/research-papers-on-agentic-ai-for-data-ai/files"
COPIES = [
    F / "Paper 1 Manuscript Draft - Named (arXiv).md",
    F / "Paper 1 Manuscript Draft - Anonymous.md",
    F / "paper-1-reviewer-package/02-paper-1-manuscript-anonymous.md",
    F / "paper-1-reviewer-package/Paper 1 Manuscript Draft - Anonymous.md",
    F / "paper-1-manuscript-named-arxiv-pdf/.src/manuscript-named.md",
    F / "paper-1-manuscript-anonymous-pdf/.src/manuscript-anonymous.md",
]

EDITS = [
    # M10 abstract: split terminology
    ("On a purpose-built split of 100 recurring-failure task pairs from BIRD, episodic memory does not improve pass@1 over a no-memory baseline.",
     "On a purpose-built split of 100 structurally similar task pairs from BIRD, episodic memory does not improve pass@1 over a no-memory baseline."),
    # M9 abstract: pass^k softening
    ("and holds at pass^k for k = 2 and 4, at the resolution four runs per task afford.",
     "and no statistically detectable difference at pass^k for k = 2 and 4, at the resolution four runs per task afford."),
    # M11 abstract: precision clause in release sentence
    ("a strict no-gold memory-acquisition methodology (56.5% acquisition rate) as reusable artifacts.",
     "a strict no-gold memory-acquisition methodology (56.5% acquisition rate; the acquired episodes' post-hoc precision against gold is 24.0%, §7) as reusable artifacts."),
    # M14 section 2: MEM-SQL / Memo-SQL distinctions after the Wang ungated passage
    ("negative in all three seeds.",
     "negative in all three seeds. Two further memory systems retrieve without any self-acquisition. MEM-SQL (X. Wang et al., 2026) draws on a fixed pool of 823 benchmark-gold question–SQL pairs distilled offline into templates, reusable blocks, and concept–schema mappings; nothing in its store originates from the evaluated agent's own failures. Memo-SQL (Yang et al., 2026) builds its error-correction memory offline from the BIRD training set, where the fix stored against each model error is the ground-truth SQL itself. Both stores are gold-sourced by construction, and neither is evaluated under attempt-matched compute accounting."),
    # M1 section 3.2: measured recurrence replaces the stale scoping sentence
    ("We did not measure whether paired Session-1 and Session-2 tasks share failure classes at above-chance rates, so failure recurrence itself is the design's premise, not a measured property of the split.",
     "Failure recurrence itself was the design's premise rather than a measured property of the split; a post-hoc coding of both sides' failure classes (67 of the 97 pairs codable on both sides) now measures it. Exact class agreement occurs in 25.4% of codable pairs against a permutation chance rate of 17.5% (p = 0.061), and in 14.9% once label-side and unclassed agreements are excluded — at or below chance on the substantive reading. Only 7 pairs combine a shared failure class with an acquired Session-1 episode, too few to estimate a memory effect restricted to genuinely recurring failures. Recurrence is therefore not established even post hoc, and the split's results should be read throughout as results on structurally similar task pairs."),
    # M2 section 3.4: correctness assessed retrospectively
    ("It never means checked against gold; episode correctness was not measured (§7).",
     "It never means checked against gold. Correctness played no part in acquisition; it was assessed only retrospectively, in the post-hoc audit reported in §7."),
    # M3 section 4: scorer parity disclosure
    ("Scoring is execution accuracy under our own scorer (released as results_equal in pilot_lib.py); it is not the official BIRD evaluation script.",
     "Scoring is execution accuracy under our own scorer (released as results_equal in pilot_lib.py); it is not the official BIRD evaluation script. A post-hoc parity check rescoring the stored primary-split predictions under the official BIRD evaluator — set equality over raw result tuples, duplicates collapsed — flips 62 of 1,552 arm judgments, all in one direction: the official scorer is strictly more lenient, because our multiset comparison counts duplicate rows with multiplicity. Both scorings are preserved and reported (§5.1); no headline conclusion changes under either."),
    # M15 section 4: compute-fair definition
    ("with token-matching treated openly as an approximation.",
     "with token-matching treated openly as an approximation. \"Compute-fair\" in this paper names exactly that combination — attempt-matched comparisons with complete token accounting — and not exact token equality between arms (§7)."),
    # M4 section 5.1: robustness paragraph (official-EX + cluster sensitivity)
    ("the null is not hiding among the most similar task pairs.",
     "the null is not hiding among the most similar task pairs.\n\nTwo post-hoc sensitivity analyses leave the null unchanged; neither replaces the frozen primary analysis above. Rescored under the official BIRD execution evaluator, A1−A0 is −2.6 points (−6.7…+1.5). Resampled at the database level rather than the task level, the interval is [−5.1, +1.6] under a cluster bootstrap and [−6.7, +3.4] under a two-stage hierarchical bootstrap; under no scheme does an upper bound approach the +12-point GO margin."),
    # M5 section 5.1: store-quality cross-reference
    ("Memory cost more compute and returned nothing.",
     "Memory cost more compute and returned nothing. The store's content quality is itself audited post hoc (§7): only 24.0% of the acquired episodes reproduce their own task's gold result, so this null is a null for a store of that measured quality, not for memory in the abstract."),
    # M6 section 5.2: DiD sentence
    ("The attenuation happens when the labels change on the same tasks, which excludes subset composition as its explanation: the original-label margin is significant on the 49, the corrected-label margin is not.",
     "The attenuation happens when the labels change on the same tasks, which excludes subset composition as its explanation: the original-label margin is significant on the 49, the corrected-label margin is not. A paired difference-in-differences bootstrap on the same 49 tasks puts the label-attributable change at −2.0 points [−8.2, +4.6], so the change in the margin is not itself statistically demonstrated; all of it sits in the 12 tasks whose corrected golds change execution results, the other 37 contributing exactly 0.00. What the label change establishes is that the win's significance is not robust to label correction — a statement about significance, not a measured shrinkage of the effect."),
    # M7 section 5.7: pass^k rewrite
    ("The null holds at every k, in both models — in the replication it is exact at pass^4 as well as pass@1. A resolution caveat applies. With four runs per task, pass^4 is a per-task all-or-nothing estimate, and its intervals run ±5–10 points. These rows bound large reliability effects; they do not estimate small ones. Absolute levels: mini A0 degrades from pass^1 0.539 to pass^4 0.443. Qwen's pass^4 (0.567) barely drops from its pass^1 (0.583). The open model is far more run-consistent. Pass^k measures a model property as much as a method property. On corrected labels, mini's A1−A0 is −2.7 at pass^2 (−10.9…+5.1) and −4.1 at pass^4 (−16.3…+6.1), again null.",
     "No statistically detectable improvement appears at any k, in either model: every pass^k interval for the memory contrasts spans zero. The replication's point estimate is exactly 0.0 at pass^4 as well as at pass@1, but an observed 0.0 is not proof of equivalence. A resolution caveat applies. With four runs per task, pass^4 is a per-task all-or-nothing estimate, and its intervals run ±5–10 points. These rows bound large reliability effects; they do not estimate small ones. The table's drift row is a secondary comparison on the drift split, not part of the frozen primary contrast. Absolute levels: mini A0 degrades from pass^1 0.539 to pass^4 0.443. Qwen's pass^4 (0.567) barely drops from its pass^1 (0.583), but the replication ran at temperature 0 while the main study sent no sampling parameters (§4, §5.5), so the consistency gap cannot be attributed to the model alone. Pass^k measures a sampling-regime property as much as a method property. On corrected labels, mini's A1−A0 is −2.7 at pass^2 (−10.9…+5.1) and −4.1 at pass^4 (−16.3…+6.1), again with no detectable difference."),
    # M8 section 6: pass^k softening
    ("It also holds at pass^k for k = 2 and 4, at the resolution four runs per task afford (§5.7).",
     "No statistically detectable difference appears at pass^k for k = 2 and 4 either, at the resolution four runs per task afford (§5.7)."),
    # M13 section 7: retrieval identifiability bound appended to the embedding-gap bullet
    ("We disclose it rather than guess.",
     "We disclose it rather than guess. A related identifiability limit concerns retrieval itself: the traces record only each retrieved episode's fingerprint key and failure class, and fingerprints key on failure properties rather than task identity, colliding across tasks, so whether the paired Session-1 episode was among a trajectory's retrieved episodes cannot be determined exactly post hoc. It is bounded between 38% (unambiguous fingerprints only) and 100% (fingerprint-level membership) of the 100 eligible trajectories; the paired fingerprint is first in the retrieved list in 83%. Retrieval-relevance claims finer than these bounds are not identifiable from the study's traces."),
    # M12 section 7: precision CIs, same-subset comparison, downstream split
    ("finds episode precision of 24.0% against original labels (33.9% against corrected labels where available): three quarters of the self-approved store consists of repairs that execute but do not reproduce the gold result.",
     "finds episode precision of 24.0% against original labels (24 of 100 episodes; Wilson 95% CI 16.7…33.2), where an episode counts as correct when its remediation SQL's execution result equals its own task's gold result under the study scorer. Against Jin et al.'s corrected SQL, available for 62 of the 100 episodes, precision is 33.9% (21 of 62; CI 23.3…46.3); on those same 62 episodes the original-label precision is 29.0%, so the label basis accounts for 4.8 points of the apparent gap and the rest is denominator composition. Three quarters of the self-approved store, on original labels, consists of repairs that execute but do not reproduce the gold result. The downstream split is consistent with §5.1: on the Session-2 trajectories whose paired Session-1 episode was among the correct 24, A1 and A0 pass identically (41.7% each; 24 trajectories over 14 tasks, descriptive), and where the paired episode was incorrect A1 trails A0 by 9.2 points (−16.9…+2.0). Both subsets are adversely selected — a task enters them only if its Session-1 partner failed and was repaired — so neither figure is a causal retrieval effect; they show that even correct paired content, where it can be identified, delivered no measurable gain."),
    # M16a references: MEM-SQL after Wang, J.
    ("- Wang, J., Qi, Y., Hou, W., Che, Y., & Wen, M. (2026). From Test-Time Scaling to Reusable Memory: Measuring Crystallization in Text-to-SQL. arXiv:2608.07213.",
     "- Wang, J., Qi, Y., Hou, W., Che, Y., & Wen, M. (2026). From Test-Time Scaling to Reusable Memory: Measuring Crystallization in Text-to-SQL. arXiv:2608.07213.\n- Wang, X., Pei, W., Hou, S., Liu, Y., Chen, H., Li, B., Luo, Y., & Du, H. (2026). MEM-SQL: Memory-Empowered Text-to-SQL. arXiv:2611.18338."),
    # M16b references: Memo-SQL after Xu, Z.
    ("- Xu, Z., Yin, H., Zhang, Z., Zhao, K., & Liu, X. (2026). Experience Rot: Experienced Agents Fail Where Novices Succeed. arXiv:2611.20922.",
     "- Xu, Z., Yin, H., Zhang, Z., Zhao, K., & Liu, X. (2026). Experience Rot: Experienced Agents Fail Where Novices Succeed. arXiv:2611.20922.\n- Yang, Z., Wang, W., Xu, Y., Song, L., Matsuda, Y., Han, W., & Bai, B. (2026). Memo-SQL: Structured Decomposition and Experience-Driven Self-Correction for Training-Free NL2SQL. Findings of ACL 2026, pp. 5130–5148."),
]

failures = []
for path in COPIES:
    text = path.read_text(encoding="utf-8")
    ok = True
    for i, (old, new) in enumerate(EDITS, 1):
        n = text.count(old)
        if n != 1:
            failures.append(f"{path.name}: edit M{i} anchor found {n}x (expected 1)")
            ok = False
            continue
        text = text.replace(old, new)
    if ok:
        path.write_text(text, encoding="utf-8")
        print(f"OK {path}")
    else:
        print(f"SKIPPED (not written): {path}")

if failures:
    print("\nFAILURES:")
    print("\n".join(failures))
    sys.exit(1)
print(f"\nAll {len(EDITS)} edits applied to all {len(COPIES)} copies.")
