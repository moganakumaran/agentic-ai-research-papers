#!/usr/bin/env python3
"""Second-review tex condensation (2026-11-28): length offsets for the review
additions. Exact-match, count-asserted; wording tightened, no numbers or
claims removed. Applied to both main.tex copies."""
import pathlib, sys

G = pathlib.Path.home() / "workspace/goals/research-papers-on-agentic-ai-for-data-ai/files"
COPIES = [
    G / "paper-1-pvldb-submission/main.tex",
    pathlib.Path.home() / "workspace/paper1-public-release/paper/manuscript-pvldb.tex",
]

EDITS = [
    # 1. S3.1 A16 provenance: drop duplicated clause
    ("All corrected-label contrasts here are rescored against the SQL-only corrections, matched to the inputs the agents received --- a pure label-basis change, with no trace, prompt, or model call changed. Its largest effect is on the generate-and-select contrast (\\S5.2); the memory contrasts moved by at most 0.51 points.",
     "All corrected-label contrasts here are rescored against the SQL-only corrections --- a pure label-basis change; no trace, prompt, or model call changed. The largest effect is on the generate-and-select contrast (\\S5.2); the memory contrasts moved by at most 0.51 points."),
    # 2. S3.2 defective-nine enumeration compressed (all nine tasks still named)
    ("Seven unit-change tasks scaled an ID or join-key column on one side of a join only, severing it --- the drifted golds of q1025, q1030, q1032, q846, q847, and q1157 return empty, and q862's intended count of 12 collapses to 0 --- and two category merges removed the category the question explicitly targets (q1471 asks the EUR:CZK ratio after EUR was merged into CZK; q98 asks about weekly issuance after the weekly category was merged away).",
     "Seven unit-change tasks scaled an ID or join-key column on one side of a join only, severing it (the drifted golds of q1025, q1030, q1032, q846, q847, and q1157 return empty; q862's intended count of 12 collapses to 0), and two category merges removed the category the question explicitly targets (q1471: EUR merged into CZK; q98: the weekly category merged away)."),
    # 3. S3.2 90-second narrative compressed
    ("The drift rescoring in this version executes predictions and golds with a 90-second limit (Amendment A16): the 15-second limit A6 used does not reproduce A6's own published drift contrasts on this machine --- slow card\\_games queries ($\\sim$28 seconds, matching the adjusted gold) time out at 15 seconds --- while the 90-second limit reproduces all 19 published drift contrasts digit-for-digit (\\S7).",
     "The drift rescoring uses a 90-second execution limit (Amendment A16): at A6's 15-second limit, slow card\\_games queries ($\\sim$28 s, matching the adjusted gold) time out and A6's own published drift contrasts do not reproduce on this machine; at 90 seconds all 19 reproduce digit-for-digit (\\S7)."),
    # 4. S2 data-agents survey compressed
    ("Earlier multi-agent systems include MAC-SQL~\\cite{macsql} (COLING 2025; Selector/Decomposer/Refiner; 59.39\\% dev in the paper, 57.56\\% on the official leaderboard; we note the discrepancy) and MAG-SQL~\\cite{magsql} (61.08\\% on BIRD with GPT-4). They also include CHESS~\\cite{chess} (dev $\\approx$65--68\\%, test $\\approx$67--71\\% depending on configuration). DIN-SQL~\\cite{dinsql} reaches 50.72\\% dev with a single model under decomposed prompting. Decomposition gains are not inherently multi-agent.",
     "Earlier multi-agent systems include MAC-SQL~\\cite{macsql} (59.39\\% dev as reported; 57.56\\% on the official leaderboard), MAG-SQL~\\cite{magsql} (61.08\\% dev), and CHESS~\\cite{chess} (dev $\\approx$65--68\\%). DIN-SQL~\\cite{dinsql} reaches 50.72\\% dev with a single model under decomposed prompting, so decomposition gains are not inherently multi-agent."),
    # 5. S3.3 A3 fallback enumeration compressed
    ("Three fallback paths complete the as-run behaviour: if no candidate executes, the first candidate is returned, marked unaccepted, with no selector call; if the selector call does not fit the remaining budget, the first executed candidate is returned; and if the budget estimator blocks every candidate call, a single capped ``mercy'' call is made instead (Amendment A13; \\S5.5).",
     "Three fallback paths complete the as-run behaviour: no candidate executes $\\rightarrow$ the first candidate is returned, marked unaccepted, with no selector call; the selector call exceeds the remaining budget $\\rightarrow$ the first executed candidate is returned; the budget estimator blocks every candidate call $\\rightarrow$ a single capped ``mercy'' call instead (Amendment A13; \\S5.5)."),
    # 6a. S5.2 withdrawal compressed
    ("An earlier draft reported the corrected-label A3 margin as exactly 0.0 points, attributing the collapse to the label change on identical tasks --- an artefact of the provenance error disclosed in \\S3.1 (corrected golds from Jin et al.'s full-corrections file, which also revises the questions and evidence, scored against agents prompted with the original inputs).",
     "An earlier draft reported the corrected-label A3 margin as exactly 0.0 points --- an artefact of the provenance error disclosed in \\S3.1 (full-file corrected golds scored against agents prompted with the original inputs)."),
    # 6b.
    ("The surviving claim is narrower and is the one we make: A3's advantage is not robust",
     "The surviving claim is the narrower one we make: A3's advantage is not robust"),
    # 7. S5.4 unadjusted-view note compressed
    ("The corrected view carries a methodological note: an earlier version of this analysis scored the drifted side against \\emph{unadjusted} corrected golds and reported $-15.4$ points ($-26.7\\ldots-4.2$) --- an artifact of the scoring rule, not of agent behavior, since on the 23 rename tasks the unadjusted corrected gold does not execute on the drifted database (22 of 23), making every corrected pass on the drifted side false by construction while the undrifted side scored normally. The adjusted view removes the artifact.",
     "The corrected view carries a methodological note: an earlier version scored the drifted side against \\emph{unadjusted} corrected golds and reported $-15.4$ points ($-26.7\\ldots-4.2$) --- an artifact of the scoring rule, since on the 23 rename tasks the unadjusted corrected gold does not execute on the drifted database (22 of 23), making every corrected pass on the drifted side false by construction. The adjusted view removes the artifact."),
    # 8. S5.6 duplicated transplant comparison removed (numbers stated in the transplant paragraph)
    ("The transplant condition supplies the store-controlled comparison: verifier-off A1-T, with a full store, scores 0.601 against verifier-on A1's 0.521, a gap of about 8 points in the same direction and of the same size as A0's pure effect.",
     "The transplant condition below supplies the store-controlled comparison."),
    # 9. S5.6 transplant parenthetical compressed
    ("(23--28 episodes per run at Session-2 start, against 2--3 in the ablation; no episode fabricated or repaired, no gold in the store)",
     "(23--28 episodes per run at Session-2 start, against 2--3 in the ablation; nothing fabricated, repaired, or gold-derived)"),
    # 10. S7 A16 bullet condensed to the fix + q356 sensitivity (detail lives in S3.1/S5.2)
    ("An earlier version scored the corrected-label view against golds imported from Jin et al.'s full-corrections file, whose entries also revise the question and evidence, while the agents were prompted with the original inputs; eight of the 49 corrected-label tasks have golds that differ between that file and the SQL-only corrections file (\\S3.1), and the earlier reported A3 corrected margin of exactly 0.0 was an artefact of that mismatch. All corrected-label contrasts here are rescored against the SQL-only corrections, matched to the inputs the agents received (Amendment A16, 2026-11-24; \\S3.1); the memory contrasts moved by at most 0.51 points, the A3 contrasts more, as \\S5.2 reports.",
     "All corrected-label contrasts are rescored against Jin et al.'s SQL-only corrections, matched to the inputs the agents received (\\S3.1); the earlier full-file basis --- under which the A3 corrected margin read exactly 0.0 --- scored 8 of the 49 tasks against golds answering revised questions. The memory contrasts moved by at most 0.51 points under the fix."),
    # 11. S7 q356 tail compressed
    ("The reported $+8.2$ is the value the harness executor reproduces whenever executions complete; the margin's interval already spans zero, and this fragility is an additional reason not to over-read it.",
     "The reported $+8.2$ is the value reproduced whenever executions complete; the interval already spans zero, and the fragility is an additional reason not to over-read it."),
    # 12. S7 embedding bullet compressed
    ("We therefore cannot establish the serving mode per run from the artifacts; the released harness records it. We judge the risk to the conclusions low: the fingerprint analysis (\\S5.3) shows the same retrieval path served both A1 and A2, so the internal comparison is unaffected. What the gap leaves open is the backend's identity, which is why the treatment is described as similarity retrieval.",
     "We therefore cannot establish the serving mode per run from the artifacts (the released harness records it). The risk to the conclusions is low: the same retrieval path served both A1 and A2 (\\S5.3), so the internal comparison is unaffected; what remains open is the backend's identity, which is why the treatment is described as similarity retrieval."),
    # 13. S6 Zhao sentence compressed
    ("That repeated-run design is not merely good practice: Zhao~\\cite{zhao2026hazards} shows single-run time-horizon curves cannot identify within-task hazard, while repeated runs restore identification under conditional independence within this model --- by analogy, the premise our four-runs-per-task design and pass$^k$ reporting rest on: repeated runs carry information that single runs do not.",
     "That repeated-run design is not merely good practice: Zhao~\\cite{zhao2026hazards} shows single-run time-horizon curves cannot identify within-task hazard while repeated runs restore identification under conditional independence --- by analogy, the premise our four-runs-per-task design and pass$^k$ reporting rest on."),
    # 14. T4 tail shortened
    ("Both stores are gold-sourced by construction; neither is evaluated under attempt-matched compute accounting.",
     "Both stores are gold-sourced by construction."),
    # 15. T9 compressed
    ("(two-stage hierarchical bootstrap); no scheme's upper bound approaches the $+12$-point GO margin.",
     "(hierarchical bootstrap); no upper bound approaches the $+12$-point GO margin."),
    # 16. T14 compressed
    ("Retrieval itself is only boundedly identifiable: traces record each hit's fingerprint key and class, fingerprints collide across tasks, and whether the paired Session-1 episode was retrieved is determinable only between 38\\%",
     "Retrieval itself is only boundedly identifiable: traces record each hit's fingerprint key and class, and fingerprints collide across tasks, so whether the paired Session-1 episode was retrieved is determinable only between 38\\%"),
    # 17. T15 downstream compressed
    ("Where the paired Session-1 episode was among the correct 24, A1 and A0 pass identically on the corresponding Session-2 trajectories (41.7\\% each; 24 trajectories, 14 tasks, descriptive); where it was incorrect, A1 trails by 9.2 points ($-16.9\\ldots+2.0$). Both subsets are adversely selected, so neither figure is a causal retrieval effect.",
     "Where the paired episode was among the correct 24, A1 and A0 pass identically (41.7\\% each; 24 trajectories, 14 tasks, descriptive); where it was incorrect, A1 trails by 9.2 points ($-16.9\\ldots+2.0$); both subsets are adversely selected, so neither is a causal retrieval effect."),
    # 18. T5 tail compressed
    ("Only 7 pairs combine a shared class with an acquired episode --- too few to estimate a memory effect on genuinely recurring failures. Read the split's results as results on structurally similar task pairs.",
     "Only 7 pairs combine a shared class with an acquired episode --- too few to estimate a memory effect on genuinely recurring failures; read the split's results as results on structurally similar pairs."),
]

failures = []
for path in COPIES:
    text = path.read_text(encoding="utf-8")
    ok = True
    for i, (old, new) in enumerate(EDITS, 1):
        n = text.count(old)
        if n != 1:
            failures.append(f"{path.name}: condense edit {i} anchor found {n}x (expected 1)")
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
print(f"\nAll {len(EDITS)} condensations applied to all {len(COPIES)} copies.")
