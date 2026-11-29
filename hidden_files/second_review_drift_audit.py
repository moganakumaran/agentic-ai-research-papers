#!/usr/bin/env python3
"""Second-review clean-51 drift semantic audit (2026-11-28). $0, artifacts only.

Execution-based audit of all 60 drift tasks (the 9 known-defective tasks serve
as positive controls). Per task, using drift_spec.csv's drift-adjusted ORIGINAL
gold on the drifted DB vs the original gold on the original DB:
  C1 drifted gold executes on drifted DB
  C2 original gold executes on original DB
  C3 no zero-row collapse (orig >=1 row, drifted 0 rows) -> FLAG
  C4 rename/value-recode: row-count preserved; rename additionally: full
     result-identical check (the spec's own claim, verified independently)
  C5 category-merge: question-target survival screen (detail text recorded
     for manual review)
  C6 unit-change: single-numeric-cell result must not collapse to 0 when the
     original is > 0 (the q862 failure mode)
Flags are screens, not verdicts; flagged tasks get manual review in the report.
"""
import json, csv, sys, pathlib
HF = pathlib.Path(__file__).parent
sys.path.insert(0, str(HF))
import pilot_lib as L

DBROOT = HF / "datasets/bird/dev_20240627/dev_databases/dev_databases"
dev = {d["question_id"]: d for d in json.load(open(HF / "datasets/bird/dev_20240627/dev.json"))}
DEFECTIVE = {1025, 1030, 1032, 846, 847, 1157, 862, 1471, 98}

rows = list(csv.DictReader(open(HF / "drift_spec.csv")))
register = []
for i, r in enumerate(rows):
    qid = int(r["qid"]); db = r["database"]; op = r["operator"]
    d = dev[qid]
    orig_db = str(DBROOT / db / f"{db}.sqlite")
    orows, oerr = L.exec_sql(orig_db, d["SQL"], limit=90.0)
    drows, derr = L.exec_sql(r["drifted_db_path"], r["drifted_gold_sql"], limit=90.0)
    flags = []
    if derr is not None: flags.append(f"C1 drifted gold fails to execute: {derr[:80]}")
    if oerr is not None: flags.append(f"C2 original gold fails to execute: {oerr[:80]}")
    if orows is not None and drows is not None:
        if len(orows) >= 1 and len(drows) == 0:
            flags.append("C3 zero-row collapse (orig >=1 row, drifted 0 rows)")
        if op in ("schema_column_rename", "data_value_recode") and len(orows) != len(drows):
            flags.append(f"C4 cardinality changed under {op}: {len(orows)} -> {len(drows)} rows")
        if op == "schema_column_rename" and not L.results_equal(drows, orows, d["SQL"]):
            flags.append("C4 rename result not identical to original result")
        if op == "data_unit_change" and len(orows) == 1 and len(drows) == 1:
            try:
                ov, dv = float(orows[0][0]), float(drows[0][0])
                if ov > 0 and dv == 0: flags.append("C6 unit-change count collapse to 0 (q862 mode)")
            except (TypeError, ValueError, IndexError):
                pass
    register.append(dict(qid=qid, db=db, operator=op, drift_type=r["drift_type"],
                         defective_known=qid in DEFECTIVE, detail=r["detail"],
                         question=d["question"],
                         n_orig=None if orows is None else len(orows),
                         n_drift=None if drows is None else len(drows),
                         flags=flags))
    print(f"[{i+1}/60] q{qid} {op}: flags={len(flags)}", flush=True)
    json.dump(register, open(HF / "second_review_drift_audit.json", "w"), indent=1)

clean = [t for t in register if not t["defective_known"]]
bad = [t for t in register if t["defective_known"]]
print(f"total 60; clean-51 flagged: {sum(1 for t in clean if t['flags'])}; known-defective flagged: {sum(1 for t in bad if t['flags'])}/9")
for t in bad:
    print(f"CONTROL q{t['qid']} ({t['operator']}): flags={t['flags']}")
for t in clean:
    if t["flags"]:
        print(f"FLAG q{t['qid']} ({t['operator']}, {t['drift_type']}): {t['flags']} | detail: {t['detail']} | Q: {t['question'][:110]}")
json.dump(register, open(HF / "second_review_drift_audit.json", "w"), indent=1)
print("wrote second_review_drift_audit.json")
