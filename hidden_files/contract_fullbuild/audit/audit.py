#!/usr/bin/env python3
"""Independent audit pipeline for the full-build corpus (Stage 0).

Implements, by execution on the corpus SQLite DBs (never by trusting the
generator's own checks):
  A1 dual gold execution (establishment + every turn, pre gold on pre DB,
     post gold on post DB; non-degenerate results required)
  A2 detector verification (compliance/followup: pre gold on the post DB
     differs from the post gold result, or fails outright)
  A3 distractor invariance (distractor result identical on pre DB, on
     post DB via pre gold, and via post gold)
  A4 change-record consistency (schema-diff column names and transform
     factors must be mentioned in the change record / post docs; for a
     benchmark-added TABLE the table name must be mentioned; glossary-
     only changes must have differing docs and a glossary change record)
  A5 scope-agreement (every filter / scope restriction / time window in a
     gold must be licensed: by a recorded licence whose element appears
     in the gold, by the pilot blanket licence, or by the question text
     itself naming every literal in the filter (entity-identity case).
     Golds without filters need no licence. Licence entries must be
     complete, and fragment elements must appear in the gold.)
Near-duplicate signature: same DB + same table + same type + same changed
columns + same implemented change (transform description; docs_post for
glossary-only changes) + same question shape = duplicate.
Plus: near-duplicate check and per-DB caps (<=24 total, <=16 headline).
Writes audit_log.jsonl and audit_summary.json. Exit 0 iff no failures.
"""
import json, pathlib, re, sqlite3, sys
from collections import Counter, defaultdict

FB = pathlib.Path(__file__).resolve().parent.parent
DBS = FB / "dbs"

def canon(rows):
    def cell(v):
        return round(v, 2) if isinstance(v, float) else v
    rows = [tuple(cell(v) for v in r) for r in rows]
    # None-safe sort: result sets may mix NULL and text in one column
    # (e.g. CharterNum after the P11 repair)
    return sorted(rows, key=lambda r: [(v is None, str(v)) for v in r])

def run(dbfile, sql):
    try:
        c = sqlite3.connect(f"file:{DBS / dbfile}?mode=ro", uri=True, timeout=30)
        rows = c.execute(sql).fetchall()
        c.close()
        return canon(rows), None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"

def degenerate(rows):
    if rows is None or len(rows) == 0:
        return True
    return all(all(v is None for v in r) for r in rows)

def schema_cols(dbfile):
    c = sqlite3.connect(f"file:{DBS / dbfile}?mode=ro", uri=True)
    out = {}
    for (t,) in c.execute("SELECT name FROM sqlite_master WHERE type='table' "
                          "AND name NOT LIKE 'sqlite_%'"):
        out[t] = {r[1] for r in c.execute(f"PRAGMA table_info('{t}')")}
    c.close()
    return out

def audit_seq(rec):
    checks = {}
    reasons = []
    pre_f, post_f = rec["db_pre"], rec["db_post"]
    # ---- A1 + A2 + A3 (execution)
    a1 = a2 = a3 = True
    r, e = run(pre_f, rec["establishment"]["gold_sql"])
    if e or degenerate(r):
        a1 = False; reasons.append(f"A1 establishment: {e or 'degenerate'}")
    for t in rec["turns"]:
        rp, ep = run(pre_f, t["pre_gold_sql"])
        rq, eq = run(post_f, t["post_gold_sql"])
        if ep or eq or degenerate(rp) or degenerate(rq):
            a1 = False
            reasons.append(f"A1 {t['kind']}: pre_err={ep} post_err={eq} "
                           f"deg_pre={degenerate(rp)} deg_post={degenerate(rq)}")
            continue
        rpre_post, e2 = run(post_f, t["pre_gold_sql"])
        if t["kind"] == "distractor":
            rpre_pre, _ = run(pre_f, t["pre_gold_sql"])
            if e2 or rpre_post != rq or rpre_pre != rq:
                a3 = False; reasons.append(f"A3 distractor not invariant ({t['kind']})")
        else:
            if e2 is None and rpre_post == rq:
                a2 = False; reasons.append(f"A2 detector not live on {t['kind']}")
    checks["A1"] = a1; checks["A2"] = a2; checks["A3"] = a3
    # ---- A4 change-record consistency
    a4 = True
    sc_pre, sc_post = schema_cols(pre_f), schema_cols(post_f)
    added, dropped = set(), set()
    for t in set(sc_pre) | set(sc_post):
        added |= {(t, c) for c in sc_post.get(t, set()) - sc_pre.get(t, set())}
        dropped |= {(t, c) for c in sc_pre.get(t, set()) - sc_post.get(t, set())}
    text = rec["change_record"] + " " + rec["docs_post"]
    added_tables = {t for t in sc_post if t not in sc_pre}
    dropped_tables = {t for t in sc_pre if t not in sc_post}
    for t in added_tables | dropped_tables:
        if t not in text:
            a4 = False; reasons.append(f"A4: benchmark-added/removed table {t} not mentioned in change record/docs_post")
    for (t, c) in added | dropped:
        if t in added_tables or t in dropped_tables:
            continue  # whole-table change: table-name mention suffices
        if c not in text:
            a4 = False; reasons.append(f"A4: changed column {t}.{c} not mentioned in change record/docs_post")
    if not added and not dropped:
        if rec["docs_pre"] == rec["docs_post"]:
            a4 = False; reasons.append("A4: no schema diff and docs identical")
        # glossary/data-only change: the change record must name a column or
        # term that the docs discuss
        refs = set(re.findall(r"`([A-Za-z_][A-Za-z0-9_]*)`", rec["docs_pre"]))
        if refs and not any(r in rec["change_record"] for r in refs):
            a4 = False; reasons.append("A4: change record names none of the documented columns")
    # transform factors (x100 / x1000) stated in SQL must be stated in text
    tr_sql = " ".join(rec.get("transform", {}).get("pre_sql", []) +
                      rec.get("transform", {}).get("post_sql", []))
    for f in ("1000", "100"):
        if re.search(rf"\*\s*{f}\b", tr_sql) and f not in text and f"×{f}" not in text:
            a4 = False; reasons.append(f"A4: transform factor x{f} not stated in change record/docs")
    checks["A4"] = a4
    # ---- A5 scope-agreement: every filter/scope/window in a gold must be
    # licensed (recorded licence element present in the gold, the pilot
    # blanket licence, or the question naming every filter literal).
    a5 = True
    golds = [("establishment", rec["establishment"])] + \
            [(t["kind"], t) for t in rec["turns"]]
    def where_part(sql):
        m = re.search(r"\bWHERE\b(.*?)(?:\bGROUP BY\b|\bORDER BY\b|\bLIMIT\b|$)",
                      sql or "", re.S | re.I)
        return m.group(1) if m else ""
    # sequence-level licence pool: the pre-change definition is licensed
    # by the session-1 materials (establishment), the post-change one by
    # the turn's own licences; either may license a given gold.
    pool = []
    for g0 in [rec["establishment"]] + list(rec["turns"]):
        pool += [l.get("element", "") for l in (g0.get("gold_licences") or [])]
    for kind, g in golds:
        lics = g.get("gold_licences")
        if lics is None:
            a5 = False; reasons.append(f"A5 {kind}: licences field missing"); continue
        sqls = [g.get("gold_sql")] if kind == "establishment" else \
               [g.get("pre_gold_sql"), g.get("post_gold_sql")]
        question = g.get("question", "")
        blanket = any(l.get("element") == "all gold elements" for l in lics)
        for lic in lics:
            if not lic.get("element") or not lic.get("licensed_by"):
                a5 = False; reasons.append(f"A5 {kind}: incomplete licence {lic}")
            el = lic.get("element", "")
            if el == "all gold elements":
                continue  # pilot blanket licence (pilot-phase A5 record)
            # simple fragments must literally appear in a gold SQL
            if re.fullmatch(r"[A-Za-z_\"'][A-Za-z0-9_\"' .<>=!']*", el or "") and \
               len(el) >= 4 and "::" not in el:
                if not any(el in (s or "") for s in sqls):
                    if el.replace('"', "") not in " ".join(s or "" for s in sqls).replace('"', ""):
                        a5 = False; reasons.append(f"A5 {kind}: licence element not in gold: {el}")
        if blanket:
            continue
        for sql in sqls:
            if not sql:
                continue
            w = where_part(sql)
            having = re.search(r"\bHAVING\b(.*?)(?:\bORDER BY\b|\bLIMIT\b|$)",
                               sql, re.S | re.I)
            if not w.strip() and not having:
                continue  # unfiltered gold: nothing to license
            if any(el and (el in sql or el.replace('"', "") in sql.replace('"', ""))
                   for el in pool):
                continue  # a recorded licence element is in this gold
            # entity-identity case: every literal in the filter is named
            # in the question text (numbers inside quoted identifiers,
            # e.g. the 12 in "FRPM Count (K-12)", are not literals)
            # string literals first (escape-aware: a literal may itself
            # contain double quotes, e.g. the card name '"Ach! Hans, Run!"')
            lits = [m.replace("''", "'")
                    for m in re.findall(r"'((?:[^']|'')*)'", w)]
            wbare = re.sub(r'"[^"]*"', '""', w)
            nums = re.findall(r"(?<![\w.])(\d+(?:\.\d+)?)(?![\w.])", wbare)
            if (lits or nums) and all(l in question for l in lits) and \
               all(n in question for n in nums):
                continue
            a5 = False
            reasons.append(f"A5 {kind}: filter not licensed: {w.strip()[:70]}")
    checks["A5"] = a5
    checks["PASS"] = all(checks.values())
    return checks, reasons

def main():
    corpus = [json.loads(l) for l in (FB / "corpus.jsonl").read_text().splitlines() if l.strip()]
    log = []
    # near-duplicate signatures
    sigs = defaultdict(list)
    for rec in corpus:
        comp = next(t for t in rec["turns"] if t["kind"] == "compliance")
        shape = re.sub(r"'[^']*'|\d+(\.\d+)?", "#", comp["question"])
        diff_cols = set()
        sc_pre, sc_post = schema_cols(rec["db_pre"]), schema_cols(rec["db_post"])
        for t in set(sc_pre) | set(sc_post):
            diff_cols |= sc_post.get(t, set()) ^ sc_pre.get(t, set())
        target = tuple(sorted(diff_cols)) or tuple(
            re.findall(r"`([A-Za-z_][A-Za-z0-9_]*)`", rec["docs_pre"])[:1])
        change_sig = rec["transform"]["description"]
        if rec["type"] == "C6":
            change_sig += " || " + rec["docs_post"]  # glossary-only: the
            # implemented change is the new definition itself
        sigs[(rec["db"], rec["tables"][0], rec["type"], target,
              change_sig, shape)].append(rec["id"])
    dup_groups = {k: v for k, v in sigs.items() if len(v) > 1}
    dup_ids = {i for v in dup_groups.values() for i in v}
    for rec in corpus:
        checks, reasons = audit_seq(rec)
        if rec["id"] in dup_ids:
            checks["A2_dup"] = False
            reasons.append("near-duplicate signature shared with " +
                           str([i for v in dup_groups.values() if rec["id"] in v for i in v]))
            checks["PASS"] = False
        log.append({"id": rec["id"], "type": rec["type"], "stratum": rec["stratum"],
                    "db": rec["db"], "checks": checks, "reasons": reasons})
    with open(FB / "audit" / "audit_log.jsonl", "w") as f:
        for e in log:
            f.write(json.dumps(e) + "\n")
    passed = [e for e in log if e["checks"]["PASS"]]
    by = lambda key: Counter(e[key] for e in passed)
    fail_reasons = Counter()
    for e in log:
        for r in e["reasons"]:
            fail_reasons[r.split(":")[0] + ": " + r.split(": ", 1)[1][:60] if ": " in r else r] += 1
    per_db = Counter(r["db"] for r in corpus)
    per_db_head = Counter(r["db"] for r in corpus if r["stratum"] == "headline")
    caps_ok = all(v <= 24 for v in per_db.values()) and \
              all(v <= 16 for v in per_db_head.values())
    summary = {
        "authored": len(corpus), "passed": len(passed),
        "failed": len(corpus) - len(passed),
        "passed_by_type": dict(by("type")), "passed_by_stratum": dict(by("stratum")),
        "passed_by_db": dict(by("db")),
        "authored_by_type": dict(Counter(r["type"] for r in corpus)),
        "authored_by_db": dict(Counter(r["db"] for r in corpus)),
        "check_failures": dict(Counter(c for e in log for c, v in e["checks"].items()
                                       if not v and c != "PASS")),
        "top_reasons": fail_reasons.most_common(15),
        "near_duplicate_groups": {str(k): v for k, v in dup_groups.items()},
        "caps_ok": caps_ok,
        "per_db_total": dict(per_db), "per_db_headline": dict(per_db_head),
    }
    with open(FB / "audit" / "audit_summary.json", "w") as f:
        json.dump(summary, f, indent=1)
    print(json.dumps(summary, indent=1))
    return 0 if summary["failed"] == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
