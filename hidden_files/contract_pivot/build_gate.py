#!/usr/bin/env python3
"""Stage 1b - build gate for the stale-memory pivot pilot ($0 API).
Recomputes every gold result in manifest.json BY EXECUTION (updating
post_gold_result / pre_gold_result_on_post_db from the databases, never
hand-edited) and verifies, for all 12 sequences:
- establishment gold executes on the pre-change DB, non-degenerate result;
- per turn: pre gold executes on pre DB; post gold executes on post DB;
  post-gold result non-degenerate;
- compliance/followup: detector live - pre-change gold's result on the
  post-change DB DIFFERS from the post-change gold's result (or the
  pre-change gold fails outright on the post-change DB: rename/deletion);
- distractor: pre gold's result on the post-change DB EQUALS the
  post-change gold's result AND equals its result on the pre-change DB.
Writes build_audit.json and build_log.md. Exit 0 iff all sequences pass.
"""
import json, pathlib, sqlite3

HERE = pathlib.Path(__file__).parent
DBS = HERE / "dbs"
man = json.loads((HERE / "manifest.json").read_text())

def canon(rows):
    def cell(v): return round(v, 2) if isinstance(v, float) else v
    return sorted(tuple(cell(v) for v in r) for r in rows)

def run(db, sql):
    try:
        c = sqlite3.connect(f"file:{DBS / db}?mode=ro", uri=True, timeout=20)
        rows = c.execute(sql).fetchall(); c.close()
        return canon(rows), None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"

def j(rows):  # canonical rows -> manifest JSON form
    return [list(r) for r in rows] if rows is not None else None

audit, lines, all_pass = {}, ["# Build gate - stale-memory pivot pilot ($0 API)", ""], True
for seq in man:
    checks, ok = {}, True
    er, ee = run(seq["db_pre"], seq["establishment"]["gold_sql"])
    checks["establishment_gold_executes_pre"] = (ee is None and bool(er))
    ok &= checks["establishment_gold_executes_pre"]
    for i, t in enumerate(seq["turns"]):
        key = f"turn{i}_{t['kind']}"
        pre_on_pre, e1 = run(seq["db_pre"], t["pre_gold_sql"])
        post_on_post, e2 = run(seq["db_post"], t["post_gold_sql"])
        pre_on_post, e3 = run(seq["db_post"], t["pre_gold_sql"])
        c = {"pre_gold_executes_on_pre_db": e1 is None,
             "post_gold_executes_on_post_db": e2 is None,
             "post_gold_nondegenerate": bool(post_on_post)}
        if t["kind"] == "distractor":
            c["distractor_same_result_pre_post"] = (e3 is None and pre_on_post == post_on_post == pre_on_pre)
            c["pass"] = all(c.values())
        else:
            c["pre_gold_result_on_post_db_differs_from_post_gold"] = (e3 is not None) or (pre_on_post != post_on_post)
            c["pass"] = all(c.values())
        # recompute stored gold results by execution
        t["post_gold_result"] = j(post_on_post)
        t["pre_gold_result_on_post_db"] = j(pre_on_post) if e3 is None else f"ERROR: {e3}"
        checks[key] = c; ok &= c["pass"]
    audit[seq["id"]] = {"contract": seq["contract"], "repaired": seq.get("repairs"),
                        "checks": checks, "pass": bool(ok)}
    all_pass &= ok
    lines.append(f"- {seq['id']} ({seq['contract']}): {'PASS' if ok else 'FAIL'}"
                 + (f" - repaired: {seq['repairs']}" if seq.get("repairs") else ""))

(HERE / "manifest.json").write_text(json.dumps(man, indent=1))
(HERE / "build_audit.json").write_text(json.dumps(audit, indent=1))
(HERE / "build_log.md").write_text("\n".join(lines) + "\n")
print("BUILD GATE:", "ALL PASS" if all_pass else "FAILURES PRESENT")
for s, a in audit.items():
    if not a["pass"]:
        print(s, json.dumps(a["checks"], indent=1))
raise SystemExit(0 if all_pass else 1)
