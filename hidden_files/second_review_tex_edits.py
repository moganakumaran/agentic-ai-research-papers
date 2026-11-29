#!/usr/bin/env python3
"""Second-review tex edits (2026-11-28): exact-match, count-asserted replacements
applied to both main.tex copies (PVLDB submission dir + public repo)."""
import pathlib, sys

G = pathlib.Path.home() / "workspace/goals/research-papers-on-agentic-ai-for-data-ai/files"
COPIES = [
    G / "paper-1-pvldb-submission/main.tex",
    pathlib.Path.home() / "workspace/paper1-public-release/paper/manuscript-pvldb.tex",
]

EDITS = [
    # T1 abstract: split terminology
    ("On a purpose-built split of 100 recurring-failure task pairs from BIRD",
     "On a purpose-built split of 100 structurally similar task pairs from BIRD"),
    # T2 abstract: pass^k softening (abstract instance ends the sentence)
    ("and holds at pass$^k$ for $k = 2$ and 4, at the resolution four runs per task afford.",
     "and no statistically detectable difference at pass$^k$ for $k = 2$ and 4, at the resolution four runs per task afford."),
    # T3 abstract: precision clause
    ("56.5\\% acquisition rate",
     "56.5\\% acquisition rate; post-hoc episode precision against gold 24.0\\% (\\S7)"),
    # T4 section 2: MEM-SQL / Memo-SQL (compressed)
    ("negative in all three seeds.",
     "negative in all three seeds. Two further systems retrieve without self-acquisition: MEM-SQL (X.~Wang et al.~\\cite{memsql2026}), from a fixed pool of 823 benchmark-gold pairs distilled offline into templates and components; and Memo-SQL (Yang et al.~\\cite{memosql2026}), whose offline BIRD-training memory stores the ground-truth SQL as the fix. Both stores are gold-sourced by construction; neither is evaluated under attempt-matched compute accounting."),
    # T5 section 3.2: measured recurrence (compressed)
    ("and failure recurrence itself is the design's premise, not a measured property: we did not measure whether paired tasks share failure classes above chance.",
     "and failure recurrence itself was the design's premise, not a measured property. A post-hoc coding of both sides' failure classes (67 of 97 pairs codable) measures it: exact agreement 25.4\\% against a permutation chance rate of 17.5\\% ($p = 0.061$); excluding label-side and unclassed agreements, 14.9\\%. Only 7 pairs combine a shared class with an acquired episode --- too few to estimate a memory effect on genuinely recurring failures. Read the split's results as results on structurally similar task pairs."),
    # T6 section 3.4: correctness assessed retrospectively
    ("never checked against gold; episode correctness was not measured (\\S7).",
     "never checked against gold. Correctness played no part in acquisition; it was assessed only retrospectively, in the post-hoc audit reported in \\S7."),
    # T7 section 4: scorer parity (compressed)
    ("it is not the official BIRD evaluation script.",
     "it is not the official BIRD evaluation script. A post-hoc parity check rescoring the stored primary-split predictions under the official BIRD evaluator (set equality, duplicates collapsed) flips 62 of 1,552 arm judgments, all in one direction --- the official scorer is strictly more lenient, since our multiset comparison counts duplicate rows. Both scorings are preserved and reported (\\S5.1); no headline conclusion changes under either."),
    # T8 section 4: compute-fair definition
    ("with token-matching treated openly as an approximation.",
     "with token-matching treated openly as an approximation. ``Compute-fair'' names exactly that combination --- attempt-matched comparisons with complete token accounting --- not exact token equality between arms (\\S7)."),
    # T9 section 5.1: robustness clause (official-EX + cluster sensitivity)
    ("the null is not hiding among the most similar task pairs.",
     "the null is not hiding among the most similar task pairs.\n\nTwo post-hoc sensitivity analyses leave the null unchanged; neither replaces the frozen primary analysis. Under the official BIRD evaluator, A1$-$A0 is $-2.6$ points ($-6.7\\ldots+1.5$). Under database-level resampling, the interval is [$-5.1$, $+1.6$] (cluster bootstrap) or [$-6.7$, $+3.4$] (two-stage hierarchical bootstrap); no scheme's upper bound approaches the $+12$-point GO margin."),
    # T10 section 5.1: store-quality cross-reference (compressed)
    ("Memory cost more compute and returned nothing.",
     "Memory cost more compute and returned nothing. The store's content quality is audited post hoc (\\S7): episode precision against gold is 24.0\\%, so this null is a null for a store of that measured quality."),
    # T11 section 5.2: DiD (compressed)
    ("the original-label margin is significant on the 49, the corrected-label margin is not.",
     "the original-label margin is significant on the 49, the corrected-label margin is not. A paired difference-in-differences bootstrap puts the label-attributable change at $-2.0$ points [$-8.2$, $+4.6$] --- not itself statistically demonstrated; all of it sits in the 12 tasks whose corrected golds change execution results. The label change shows the win's significance is not robust, not that the effect measurably shrank."),
    # T12 section 5.7: pass^k rewrite (tex wording)
    ("The null holds at every $k$, in both models --- in the replication it is exact at pass$^4$ as well as pass@1. With four runs per task, pass$^4$ is a per-task all-or-nothing estimate with $\\pm$5--10-point intervals: these rows bound large reliability effects, not small ones. Absolute levels: mini A0 degrades from pass$^1$ 0.539 to pass$^4$ 0.443, while Qwen's pass$^4$ (0.567) barely drops from its pass$^1$ (0.583) --- pass$^k$ measures a model property as much as a method property. On corrected labels, mini's A1$-$A0 is $-2.7$ at pass$^2$ ($-10.9\\ldots+5.1$) and $-4.1$ at pass$^4$ ($-16.3\\ldots+6.1$), again null.",
     "No statistically detectable improvement appears at any $k$, in either model: every pass$^k$ interval for the memory contrasts spans zero. The replication's point estimate is exactly 0.0 at pass$^4$ as at pass@1, but an observed 0.0 is not proof of equivalence. With four runs per task, pass$^4$ is a per-task all-or-nothing estimate with $\\pm$5--10-point intervals: these rows bound large reliability effects, not small ones. The drift row is a secondary comparison, not part of the frozen primary contrast. Absolute levels: mini A0 degrades from pass$^1$ 0.539 to pass$^4$ 0.443, while Qwen's pass$^4$ (0.567) barely drops from its pass$^1$ (0.583) --- but the replication ran at temperature 0 against the main study's provider-default sampling (\\S4, \\S5.5), so the consistency gap is not the model's alone; pass$^k$ measures a sampling-regime property as much as a method property. On corrected labels, mini's A1$-$A0 is $-2.7$ at pass$^2$ ($-10.9\\ldots+5.1$) and $-4.1$ at pass$^4$ ($-16.3\\ldots+6.1$), again with no detectable difference."),
    # T13 section 6: pass^k softening
    ("It also holds at pass$^k$ for $k = 2$ and 4, at the resolution four runs per task afford",
     "No statistically detectable difference appears at pass$^k$ for $k = 2$ and 4 either, at the resolution four runs per task afford"),
    # T14 section 7: retrieval identifiability bound (compressed)
    ("We disclose it rather than guess.",
     "We disclose it rather than guess. Retrieval itself is only boundedly identifiable: traces record each hit's fingerprint key and class, fingerprints collide across tasks, and whether the paired Session-1 episode was retrieved is determinable only between 38\\% (unambiguous fingerprints) and 100\\% (fingerprint-level membership) of the 100 eligible trajectories (paired fingerprint first in 83\\%)."),
    # T15 section 7: precision CIs, same-subset comparison, downstream split (compressed)
    ("finds episode precision of 24.0\\% against original labels (33.9\\% against corrected labels where available): three quarters of the self-approved store consists of repairs that execute but do not reproduce the gold result.",
     "finds episode precision of 24.0\\% against original labels (24 of 100; Wilson 95\\% CI 16.7\\ldots33.2), an episode counting as correct when its remediation's execution result equals its own task's gold result under the study scorer. Against corrected SQL, available for 62 of the 100, precision is 33.9\\% (21 of 62; CI 23.3\\ldots46.3); on those same 62 the original-label precision is 29.0\\%, so the label basis accounts for 4.8 points of the gap and the rest is denominator composition. Three quarters of the self-approved store, on original labels, consists of repairs that execute but do not reproduce the gold result. Where the paired Session-1 episode was among the correct 24, A1 and A0 pass identically on the corresponding Session-2 trajectories (41.7\\% each; 24 trajectories, 14 tasks, descriptive); where it was incorrect, A1 trails by 9.2 points ($-16.9\\ldots+2.0$). Both subsets are adversely selected, so neither figure is a causal retrieval effect."),
]

failures = []
for path in COPIES:
    text = path.read_text(encoding="utf-8")
    ok = True
    for i, (old, new) in enumerate(EDITS, 1):
        n = text.count(old)
        if n != 1:
            failures.append(f"{path}: edit T{i} anchor found {n}x (expected 1)")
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
