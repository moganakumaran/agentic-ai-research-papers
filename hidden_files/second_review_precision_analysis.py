#!/usr/bin/env python3
"""Second-review computations (2026-11-28), existing artifacts only, no model calls.

1) Episode precision with Wilson 95% CIs (original basis n=100; Jin-manifest
   corrected basis n=62) + the SAME-62-subset comparison under both label views.
2) Downstream: on the 100 eligible S2 A1 trajectories (paired S1 task acquired
   an episode in the same run's store; fp-level paired retrieval = 100% per
   Analysis B), split by whether the paired episode was execution-correct vs
   the original gold; report A1 pass, A0 pass on the same task-runs, A1-A0.

GATES (abort if failed): reproduce Analysis C (24/100 original; 21/62 corrected)
and Analysis B trajectory counts (364/400 retrieved; 100 eligible).
Estimator conventions: pilot_lib.exec_sql/results_equal, 90 s limit (A16 lesson).
"""
import json, csv, math, random, sys, pathlib
from collections import defaultdict

HF = pathlib.Path(__file__).parent
sys.path.insert(0, str(HF))
import pilot_lib as L

DBROOT = HF / "datasets/bird/dev_20240627/dev_databases/dev_databases"
def dbpath(db): return str(DBROOT / db / f"{db}.sqlite")

dev = json.load(open(HF / "datasets/bird/dev_20240627/dev.json"))
by_qid = {d["question_id"]: d for d in dev}
by_question = {d["question"]: d for d in dev}

# manifest corrected SQL per qid (unique check)
corr_by_qid = {}
for line in open(HF / "paper2_coding_manifest.jsonl"):
    r = json.loads(line)
    cs = r.get("corrected_sql")
    if cs:
        corr_by_qid.setdefault(r["qid"], set()).add(cs)
multi = {q: v for q, v in corr_by_qid.items() if len(v) > 1}
print(f"manifest corrected_sql: {len(corr_by_qid)} qids, {len(multi)} with >1 distinct value")
corr_by_qid = {q: next(iter(v)) for q, v in corr_by_qid.items()}

def wilson(k, n, z=1.959964):
    if n == 0: return (float('nan'), float('nan'))
    p = k / n
    d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = (z / d) * math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return (max(0.0, c-h), min(1.0, c+h))

# ---- episodes: precision ----
episodes = []  # (run, qid, db, remediation_sql, correct_orig, correct_corr|None)
for run in (1, 2, 3, 4):
    for line in open(HF / f"episodes_stage1_A1_run{run}.jsonl"):
        r = json.loads(line)
        if r.get("phase") != "S1":
            continue
        ep = r["episode"]
        d = by_question[ep["intent"]]
        qid, db = d["question_id"], d["db_id"]
        gold = d["SQL"]
        pred_rows, perr = L.exec_sql(dbpath(db), ep["remediation_sql"], limit=90.0)
        gold_rows, gerr = L.exec_sql(dbpath(db), gold, limit=90.0)
        ok_orig = L.results_equal(pred_rows, gold_rows, gold) if perr is None and gerr is None else False
        ok_corr = None
        if qid in corr_by_qid:
            cs = corr_by_qid[qid]
            crows, cerr = L.exec_sql(dbpath(db), cs, limit=90.0)
            ok_corr = L.results_equal(pred_rows, crows, cs) if perr is None and cerr is None else False
        episodes.append(dict(run=run, qid=qid, db=db, ok_orig=ok_orig, ok_corr=ok_corr))

n = len(episodes)
k_orig = sum(e["ok_orig"] for e in episodes)
sub = [e for e in episodes if e["ok_corr"] is not None]
k_corr = sum(e["ok_corr"] for e in sub)
print(f"episodes S1: n={n}  correct vs original = {k_orig}  corrected-available = {len(sub)}  correct vs corrected = {k_corr}")
assert n == 100 and k_orig == 24, "GATE FAIL: Analysis C original basis not reproduced"
assert len(sub) == 62 and k_corr == 21, "GATE FAIL: Analysis C corrected basis not reproduced"
print("GATE C PASSED (24/100; 21/62)")

lo, hi = wilson(k_orig, n)
print(f"precision vs original golds: {k_orig}/{n} = {100*k_orig/n:.1f}%  Wilson95 [{100*lo:.1f}, {100*hi:.1f}]")
lo, hi = wilson(k_corr, len(sub))
print(f"precision vs Jin corrected (manifest basis): {k_corr}/{len(sub)} = {100*k_corr/len(sub):.1f}%  Wilson95 [{100*lo:.1f}, {100*hi:.1f}]")

# same-62 subset under BOTH views
k_orig_on62 = sum(e["ok_orig"] for e in sub)
both = sum(1 for e in sub if e["ok_orig"] and e["ok_corr"])
orig_only = sum(1 for e in sub if e["ok_orig"] and not e["ok_corr"])
corr_only = sum(1 for e in sub if e["ok_corr"] and not e["ok_orig"])
neither = sum(1 for e in sub if not e["ok_orig"] and not e["ok_corr"])
lo, hi = wilson(k_orig_on62, len(sub))
print(f"SAME-62 subset: vs original = {k_orig_on62}/62 = {100*k_orig_on62/62:.1f}% Wilson95 [{100*lo:.1f}, {100*hi:.1f}]; "
      f"vs corrected = {k_corr}/62 = {100*k_corr/62:.1f}%; both={both} orig-only={orig_only} corr-only={corr_only} neither={neither}")
print(f"same-subset label-basis delta: {100*(k_corr-k_orig_on62)/62:+.1f} pts")

# distinct-task view
tasks = defaultdict(list)
for e in episodes: tasks[e["qid"]].append(e)
print(f"distinct S1 tasks with episodes: {len(tasks)}; tasks with >=1 correct episode (orig): "
      f"{sum(1 for v in tasks.values() if any(e['ok_orig'] for e in v))}; all-correct tasks: "
      f"{sum(1 for v in tasks.values() if all(e['ok_orig'] for e in v))}")

# ---- downstream: eligible trajectories split by paired-episode correctness ----
pairs = {}
for row in csv.DictReader(open(HF / "splits_repeated.csv")):
    pairs[int(row["session2_qid"])] = int(row["session1_qid"])

# episodes per (run, s1 qid): correctness list
ep_by_run_qid = defaultdict(list)
for e in episodes:
    ep_by_run_qid[(e["run"], e["qid"])].append(e["ok_orig"])
multi_ep = {k: v for k, v in ep_by_run_qid.items() if len(v) > 1}
print(f"(run,S1qid) store entries: {len(ep_by_run_qid)}; with >1 episode: {len(multi_ep)}")

def load_traces(arm, run, phase):
    out = {}
    for line in open(HF / f"traces_stage1_{arm}_run{run}.jsonl"):
        r = json.loads(line)
        if r.get("phase") == phase:
            out[r["qid"]] = r
    return out

random.seed(20261122)
def boot_ci(diffs_by_task, reps=10000):
    tasks_ = list(diffs_by_task)
    if len(tasks_) < 2: return (float('nan'), float('nan'))
    vals = []
    for _ in range(reps):
        s = [diffs_by_task[random.choice(tasks_)] for _ in tasks_]
        vals.append(sum(s)/len(s))
    vals.sort()
    return (vals[int(0.025*reps)], vals[int(0.975*reps)])

n_retrieved = 0; total_s2 = 0
groups = {"paired_ep_correct": [], "paired_ep_incorrect": [], "paired_ep_mixed": []}
for run in (1, 2, 3, 4):
    a1 = load_traces("A1", run, "S2")
    a0 = load_traces("A0", run, "S2")
    for qid, tr in a1.items():
        total_s2 += 1
        if tr.get("retrieved"): n_retrieved += 1
        s1 = pairs.get(qid)
        if s1 is None or (run, s1) not in ep_by_run_qid: continue
        oks = ep_by_run_qid[(run, s1)]
        g = ("paired_ep_correct" if all(oks) else
             "paired_ep_incorrect" if not any(oks) else "paired_ep_mixed")
        groups[g].append((qid, run, bool(tr["pass_original"]), bool(a0[qid]["pass_original"])))
print(f"S2 A1 trajectories: {total_s2}; with retrieval: {n_retrieved}")
assert total_s2 == 400 and n_retrieved == 364, "GATE FAIL: Analysis B counts not reproduced"
elig = sum(len(v) for v in groups.values())
print(f"eligible trajectories (paired S1 episode in same-run store): {elig}")
assert elig == 100, "GATE FAIL: eligible count != 100"
print("GATE B PASSED (364/400; 100 eligible)")

for g, rows_ in groups.items():
    if not rows_: continue
    nt = len(rows_); ntask = len(set(q for q, _, _, _ in rows_))
    a1p = sum(r[2] for r in rows_) / nt
    a0p = sum(r[3] for r in rows_) / nt
    by_task = defaultdict(list)
    for q, _, p1, p0 in rows_: by_task[q].append(p1 - p0)
    diffs = {q: sum(v)/len(v) for q, v in by_task.items()}
    lo, hi = boot_ci(diffs)
    print(f"{g}: traj={nt} tasks={ntask}  A1 pass={a1p:.3f}  A0 pass(same task-runs)={a0p:.3f}  "
          f"A1-A0={100*(a1p-a0p):+.1f} pts  task-bootstrap95 [{100*lo:+.1f}, {100*hi:+.1f}]")

json.dump(dict(
    precision_orig=dict(k=k_orig, n=n, wilson=wilson(k_orig, n)),
    precision_corr=dict(k=k_corr, n=len(sub), wilson=wilson(k_corr, len(sub))),
    same62=dict(orig=k_orig_on62, corr=k_corr, both=both, orig_only=orig_only, corr_only=corr_only, neither=neither),
    groups={g: len(v) for g, v in groups.items()},
), open(HF / "second_review_precision_results.json", "w"), indent=1)
print("wrote second_review_precision_results.json")
