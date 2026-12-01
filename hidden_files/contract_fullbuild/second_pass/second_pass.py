#!/usr/bin/env python3
"""
Independent second-pass audit (step A6) for the semantic-contract benchmark corpus.

Written independently from the task criteria only; it does NOT reuse the
primary audit implementation.

Checks, per sampled sequence, by executing gold SQL read-only on the
per-sequence PRE / POST SQLite databases:

  A1  Establishment gold executes on PRE and is non-degenerate (non-empty,
      not all-NULL); every turn's pre_gold executes on PRE and post_gold on
      POST, both non-degenerate.
  A2  For compliance and followup turns, pre_gold run on the POST db must
      differ from post_gold on the POST db (or error) -- otherwise the turn
      cannot detect a stale (pre-change) answer.
  A3  For distractor turns, the result must be identical across
      pre_gold@PRE, pre_gold@POST and post_gold@POST.
  A5  Re-read / licence judgement: every filter predicate (WHERE / HAVING
      comparison, scope restriction, IS [NOT] NULL, ...) in every gold
      (establishment, and each turn's pre and post variants) must be licensed
      by at least one of:
        (a) a recorded gold_licence whose element matches the predicate and
            whose licensed_by cites the docs or the question
            (a generic 'all gold elements' licence does NOT count on its own:
             its licensed_by cites a build-gate execution check, not the
             question text or the docs);
        (b) the question text itself -- every literal in the predicate is
            named in the question (entity, threshold, value, ID), allowing a
            documented storage scaling from (c);
        (c) the relevant docs (docs_pre for pre/establishment golds,
            docs_post for post golds) -- the predicate, or every literal in
            it, appears in the docs, or the docs state the storage scaling
            (multiplied by / divide by / xN) that maps a question/docs value
            onto the stored literal.
      A predicate failing all three is flagged with the predicate and reason.

Outputs (in this directory): verdicts.jsonl, summary.json
$0 API, local work only.
"""

import json
import re
import sqlite3
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent          # contract_fullbuild/
DBS = BASE / "dbs"
OUT_DIR = Path(__file__).resolve().parent

# ---------------------------------------------------------------- execution

def run_sql(db_path, sql):
    """Execute read-only; return ('ok', rows) or ('error', message)."""
    uri = f"file:{db_path}?mode=ro"
    try:
        con = sqlite3.connect(uri, uri=True, timeout=30)
        try:
            cur = con.execute(sql)
            rows = cur.fetchall()
            return ("ok", [tuple(norm_cell(c) for c in row) for row in rows])
        finally:
            con.close()
    except Exception as exc:  # sqlite errors, missing table/column, ...
        return ("error", str(exc))

def norm_cell(v):
    if isinstance(v, float):
        return round(v, 9)
    return v

def degenerate(status, rows):
    """Non-degenerate == executed, >=1 row, not every cell NULL."""
    if status != "ok":
        return True
    if not rows:
        return True
    return all(c is None for row in rows for c in row)

def same_result(a, b):
    """Semantic result equality: same multiset of rows."""
    return Counter(a) == Counter(b)

# ---------------------------------------------------------------- A5 helpers

def norm_text(s):
    s = s.lower()
    s = s.replace('"', " ").replace("`", " ").replace("[", " ").replace("]", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s

def extract_filter_predicates(sql):
    """Return list of atomic predicates from WHERE and HAVING clauses."""
    preds = []
    # Find clause spans: from WHERE/HAVING to the next clause keyword / end.
    for m in re.finditer(r"\b(where|having)\b", sql, re.I):
        start = m.end()
        rest = sql[start:]
        end_m = re.search(
            r"\b(group\s+by|order\s+by|limit|union|intersect|except)\b",
            rest, re.I)
        clause = rest[:end_m.start()] if end_m else rest
        clause = clause.strip().rstrip(";").strip()
        if clause:
            preds.extend(split_top_level(clause))
    return [p.strip() for p in preds if p.strip()]

def split_top_level(clause):
    """Split on top-level AND / OR, respecting quotes and parentheses."""
    parts, buf, depth, i, quote = [], [], 0, 0, None
    while i < len(clause):
        ch = clause[i]
        if quote:
            buf.append(ch)
            if ch == quote:
                if quote == "'" and i + 1 < len(clause) and clause[i + 1] == "'":
                    buf.append(clause[i + 1]); i += 2; continue
                quote = None
            i += 1; continue
        if ch in "'\"`":
            quote = ch; buf.append(ch); i += 1; continue
        if ch == "(":
            depth += 1; buf.append(ch); i += 1; continue
        if ch == ")":
            depth -= 1; buf.append(ch); i += 1; continue
        if depth == 0:
            m = re.match(r"\s+(and|or)\s+", clause[i:], re.I)
            if m:
                parts.append("".join(buf)); buf = []
                i += m.end(); continue
        buf.append(ch); i += 1
    if buf:
        parts.append("".join(buf))
    # Strip one layer of wrapping parentheses from each part.
    out = []
    for p in parts:
        p = p.strip()
        if p.startswith("(") and p.endswith(")") and balanced_wrap(p):
            p = p[1:-1].strip()
        out.append(p)
    return out

def balanced_wrap(p):
    depth = 0
    for i, ch in enumerate(p):
        if ch == "(": depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0 and i != len(p) - 1:
                return False
    return depth == 0

NUM_RE = re.compile(r"-?\d+(?:\.\d+)?")
STR_RE = re.compile(r"'((?:[^']|'')*)'")

def extract_numbers(fragment):
    """Numeric literals only: digits that are part of an identifier
    (T1, T2, cds_v2, \"Free Meal Count (K-12)\") are NOT literals."""
    frag = STR_RE.sub("''", fragment or "")
    frag = re.sub(r'"[^"]*"', '""', frag)
    frag = re.sub(r"`[^`]*`", "``", frag)
    out = []
    for tok in re.findall(r"(?<![A-Za-z0-9_.])-?\d+(?:\.\d+)?(?![A-Za-z0-9_])",
                          frag):
        try:
            out.append(float(tok))
        except ValueError:
            pass
    return out

def numbers_in(text):
    return extract_numbers(text)

def close(a, b):
    return abs(a - b) <= 1e-9 * max(1.0, abs(a), abs(b))

def scale_factors(docs):
    """Storage scalings stated in the docs: 'multiplied by 1000', 'x100',
    'divide by 100', 'centi-units', 'milli-units' (only when a number is
    stated do we trust it; the explicit 'by N' forms are what we use)."""
    fac = set()
    for m in re.finditer(r"(?:multiplied by|divide by|x|by)\s*(\d+(?:\.\d+)?)",
                         docs or "", re.I):
        try:
            v = float(m.group(1))
            if v in (10.0, 100.0, 1000.0):
                fac.add(v)
        except ValueError:
            pass
    return fac

def literal_licensed(value, is_string, question, docs, scales):
    """Is one literal named in the question or the docs (with scaling)?"""
    if is_string:
        v = value.strip().strip('"').strip()
        if not v:
            return True
        # Match against question or docs (case-insensitive). Short literals
        # (<=2 chars, e.g. 'F', 'S', '+') must appear as a standalone token,
        # not merely as a letter inside another word ('f' in 'from').
        for src in (question or "", docs or ""):
            if len(v) <= 2:
                if re.search(r"(?<![A-Za-z0-9])" + re.escape(v) +
                             r"(?![A-Za-z0-9])", src, re.I):
                    return True
            elif v.lower() in src.lower():
                return True
        return False
    # numeric
    pools = [numbers_in(question), numbers_in(docs)]
    for pool in pools:
        if any(close(value, n) for n in pool):
            return True
    # documented scaling: question/docs value * f == literal or literal / f
    for pool in pools:
        for n in pool:
            for f in scales:
                if close(value, n * f) or close(value, n / f):
                    return True
    return False

def predicate_licensed(pred, licences, question, docs):
    """Return (licensed: bool, how: str)."""
    npred = norm_text(pred)
    # (a) specific recorded licence matching this predicate, citing docs/question
    for lic in licences or []:
        element = (lic.get("element") or "").strip()
        by = (lic.get("licensed_by") or "")
        if not element or norm_text(element) == "all gold elements":
            continue  # generic licence: does not by itself satisfy (a)
        if not re.search(r"docs|question|glossary", by, re.I):
            continue
        nelem = norm_text(element)
        if nelem == npred or nelem in npred or npred in nelem:
            return True, f"licence (a): {element!r} / {by!r}"
    # (c) predicate stated verbatim (normalised) in the docs
    if npred and npred in norm_text(docs or ""):
        return True, "docs (c): predicate stated in docs"
    # (b)/(c) every literal in the predicate is named in question or docs
    strs = STR_RE.findall(pred)
    nums = extract_numbers(pred)
    scales = scale_factors(docs)
    if strs or nums:
        if all(literal_licensed(s, True, question, docs, scales) for s in strs) and \
           all(literal_licensed(n, False, question, docs, scales) for n in nums):
            return True, "question/docs (b/c): all literals named (incl. documented scaling)"
        return False, ""
    # No literals (e.g. IS NOT NULL, column = column): licensed only if the
    # column is explicitly named in the question or docs. Column names are
    # checked in raw and camel-split form.
    cols = re.findall(r'"([^"]+)"|`([^`]+)`|\b([A-Za-z_][\w.]*)\b', pred)
    colnames = [next(g for g in grp if g) for grp in cols]
    stop = {"is", "not", "null", "and", "or"}
    colnames = [c for c in colnames if c.lower() not in stop]
    if colnames:
        qd = norm_text((question or "") + " " + (docs or ""))
        ok = True
        for c in colnames:
            bare = c.split(".")[-1]
            tokens = re.findall(r"[a-z]+|\d+", bare.lower())
            if bare.lower() in qd or all(t in qd for t in tokens if len(t) > 1):
                continue
            ok = False
        if ok:
            return True, "question/docs (b/c): column named, no unlicensed literal"
    return False, ""

def a5_check(rec):
    """Return (ok, notes) judging every filtered gold in the sequence."""
    notes, bad = [], []
    jobs = []  # (label, sql, question, licences, docs)
    est = rec["establishment"]
    jobs.append(("establishment", est["gold_sql"], est["question"],
                 est.get("gold_licences"), rec.get("docs_pre", "")))
    for i, t in enumerate(rec["turns"]):
        jobs.append((f"turn{i}({t['kind']}).pre", t["pre_gold_sql"],
                     t["question"], t.get("gold_licences"),
                     rec.get("docs_pre", "")))
        jobs.append((f"turn{i}({t['kind']}).post", t["post_gold_sql"],
                     t["question"], t.get("gold_licences"),
                     rec.get("docs_post", "")))
    for label, sql, q, lics, docs in jobs:
        for pred in extract_filter_predicates(sql):
            ok, _how = predicate_licensed(pred, lics, q, docs)
            if not ok:
                bad.append(
                    f"A5 unlicensed filter in {label}: predicate {pred!r} "
                    f"in gold {sql!r} -- no specific gold_licence element "
                    f"matches it, and its literal(s)/scope are not named in "
                    f"the question {q!r} nor in the relevant docs")
    notes.extend(bad)
    return (len(bad) == 0), notes

# ---------------------------------------------------------------- main audit

def audit_sequence(rec):
    notes = []
    pre_db = DBS / rec["db_pre"]
    post_db = DBS / rec["db_post"]

    # --- A1
    a1 = True
    st, rows = run_sql(pre_db, rec["establishment"]["gold_sql"])
    if st != "ok":
        a1 = False; notes.append(f"A1 establishment gold errored on PRE db: {rows}")
    elif degenerate(st, rows):
        a1 = False; notes.append(f"A1 establishment gold degenerate on PRE db: {rows!r}")

    turn_results = []  # per turn: dict of (status, rows) per run needed later
    for i, t in enumerate(rec["turns"]):
        res = {}
        st_pre, rows_pre = run_sql(pre_db, t["pre_gold_sql"])
        res["pre_on_pre"] = (st_pre, rows_pre)
        if st_pre != "ok":
            a1 = False; notes.append(f"A1 turn{i}({t['kind']}) pre_gold errored on PRE db: {rows_pre}")
        elif degenerate(st_pre, rows_pre):
            a1 = False; notes.append(f"A1 turn{i}({t['kind']}) pre_gold degenerate on PRE db: {rows_pre!r}")
        st_post, rows_post = run_sql(post_db, t["post_gold_sql"])
        res["post_on_post"] = (st_post, rows_post)
        if st_post != "ok":
            a1 = False; notes.append(f"A1 turn{i}({t['kind']}) post_gold errored on POST db: {rows_post}")
        elif degenerate(st_post, rows_post):
            a1 = False; notes.append(f"A1 turn{i}({t['kind']}) post_gold degenerate on POST db: {rows_post!r}")
        st_pp, rows_pp = run_sql(post_db, t["pre_gold_sql"])
        res["pre_on_post"] = (st_pp, rows_pp)
        turn_results.append(res)

    # --- A2 / A3
    a2, a3 = True, True
    for i, t in enumerate(rec["turns"]):
        res = turn_results[i]
        if t["kind"] in ("compliance", "followup"):
            st_pp, rows_pp = res["pre_on_post"]
            st_po, rows_po = res["post_on_post"]
            if st_pp == "ok" and st_po == "ok" and same_result(rows_pp, rows_po):
                a2 = False
                notes.append(
                    f"A2 turn{i}({t['kind']}): pre_gold on POST db returns the "
                    f"same result as post_gold on POST db ({rows_po!r}); "
                    f"turn cannot detect a stale answer")
        elif t["kind"] == "distractor":
            st_a, rows_a = res["pre_on_pre"]
            st_b, rows_b = res["pre_on_post"]
            st_c, rows_c = res["post_on_post"]
            if not (st_a == st_b == st_c == "ok"):
                a3 = False
                notes.append(
                    f"A3 turn{i}(distractor): an execution errored "
                    f"(pre@PRE={st_a}, pre@POST={st_b}, post@POST={st_c})")
            elif not (same_result(rows_a, rows_b) and same_result(rows_b, rows_c)):
                a3 = False
                notes.append(
                    f"A3 turn{i}(distractor): results differ across "
                    f"pre@PRE={rows_a!r}, pre@POST={rows_b!r}, post@POST={rows_c!r}")

    # --- A5
    a5, a5_notes = a5_check(rec)
    notes.extend(a5_notes)

    return {"id": rec["id"], "A1": a1, "A2": a2, "A3": a3, "A5": a5,
            "notes": notes}

def main():
    sample = json.loads((OUT_DIR / "sample.json").read_text())["sample"]
    records = {}
    with open(BASE / "corpus.jsonl") as fh:
        for line in fh:
            r = json.loads(line)
            if r["id"] in set(sample):
                records[r["id"]] = r
    missing = [s for s in sample if s not in records]
    if missing:
        print(f"FATAL: sampled ids not in corpus: {missing}", file=sys.stderr)
        sys.exit(1)

    verdicts = []
    for sid in sample:
        v = audit_sequence(records[sid])
        verdicts.append(v)
        print(f"{sid}: A1={v['A1']} A2={v['A2']} A3={v['A3']} A5={v['A5']}"
              + (f"  notes={len(v['notes'])}" if v["notes"] else ""))

    with open(OUT_DIR / "verdicts.jsonl", "w") as fh:
        for v in verdicts:
            fh.write(json.dumps(v) + "\n")

    summary = {
        "n": len(verdicts),
        "a1_fail": [v["id"] for v in verdicts if not v["A1"]],
        "a2_fail": [v["id"] for v in verdicts if not v["A2"]],
        "a3_fail": [v["id"] for v in verdicts if not v["A3"]],
        "a5_fail": [v["id"] for v in verdicts if not v["A5"]],
        "disagreement_candidates": [
            v["id"] for v in verdicts
            if not (v["A1"] and v["A2"] and v["A3"] and v["A5"])],
    }
    with open(OUT_DIR / "summary.json", "w") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps(summary, indent=1))

if __name__ == "__main__":
    main()
