#!/usr/bin/env python3
"""Full-build sequence generator (Stage 0, $0 API).

Instantiates the scoping's template families over verified BIRD dev schema
slots (gen/slots.py). Every sequence is built as slim pre/post SQLite DBs
(only the tables it touches, extracted from the source DB), then locally
execution-checked (A1-A3 conditions) before being admitted to the corpus;
the independent audit (audit/audit.py) re-verifies everything afterwards.
Question text and gold SQL are generated from one parameter object, and the
licensing phrase for every gold element is recorded (A5).
"""
import json, math, pathlib, random, re, sqlite3, sys

HERE = pathlib.Path(__file__).resolve().parent
FB = HERE.parent
HF = FB.parent
SRCROOT = HF / "datasets/bird/dev_20240627/dev_databases/dev_databases"
TABLES_JSON = HF / "datasets/bird/dev_20240627/dev_tables.json"
DBS = FB / "dbs"
DBS.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
from slots import CONFIGS, QUOTAS, TARGETS, TERMWORDS, DELETION_SLOTS

rng = random.Random(20261129)

# ---------------------------------------------------------------- schema verification
# dev_tables.json structure: list of {db_id, table_names_original,
# column_names_original (with table index), column_types}. Build precise map:
_dev = json.loads(TABLES_JSON.read_text())
DEVMAP = {}
for t in _dev:
    tables = t["table_names_original"]
    cols = {}
    for (ti, cname), ctype in zip(t["column_names_original"], t["column_types"]):
        if ti < 0:
            continue
        cols.setdefault(tables[ti], {})[cname] = ctype
    DEVMAP[t["db_id"]] = cols

def assert_schema(db, table, columns):
    have = DEVMAP[db].get(table)
    assert have is not None, f"{db}.{table} not in dev_tables.json"
    for c in columns:
        assert c in have, f"{db}.{table}.{c} not in dev_tables.json"

# ---------------------------------------------------------------- db helpers
def src_path(db):
    return SRCROOT / db / f"{db}.sqlite"

def extract(db, tables, dest):
    """Create dest sqlite containing only `tables`, copied from source."""
    if dest.exists():
        dest.unlink()
    c = sqlite3.connect(dest)
    c.execute(f"ATTACH '{src_path(db)}' AS src")
    for t in tables:
        ddl = c.execute("SELECT sql FROM src.sqlite_master WHERE type='table' AND name=?",
                        (t,)).fetchone()
        assert ddl, f"no DDL for {db}.{t}"
        c.execute(ddl[0])
        c.execute(f'INSERT INTO "{t}" SELECT * FROM src."{t}"')
    c.commit()
    c.execute("DETACH src")
    c.close()
    return dest

def apply_sql(path, sqls):
    c = sqlite3.connect(path)
    for s in sqls:
        c.execute(s)
    c.commit(); c.close()

def q1(path, sql):
    c = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        return c.execute(sql).fetchall()
    finally:
        c.close()

_SRC_CACHE = {}
def q1_src(db, sql):
    key = (db, sql)
    if key not in _SRC_CACHE:
        _SRC_CACHE[key] = q1(src_path(db), sql)
    return _SRC_CACHE[key]

def canon(rows):
    def cell(v):
        return round(v, 2) if isinstance(v, float) else v
    return sorted(tuple(cell(v) for v in r) for r in rows)

def run_res(path, sql):
    try:
        return canon(q1(path, sql)), None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"

def schema_slice(path, tables):
    c = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    out = []
    for t in tables:
        row = c.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?",
                        (t,)).fetchone()
        if row:
            out.append(row[0] + ";")
    c.close()
    return "\n".join(out)

def fmt(v):
    if isinstance(v, float):
        return str(int(v)) if v == int(v) else f"{v:g}"
    return str(v)

def quantiles(db, table, col, where=""):
    rows = q1_src(db, f'SELECT "{col}" FROM "{table}" WHERE "{col}" IS NOT NULL {where} '
                      f'ORDER BY "{col}"')
    vals = [r[0] for r in rows]
    return vals

def pct(vals, p):
    if not vals:
        return None
    i = min(len(vals) - 1, max(0, int(round(p * (len(vals) - 1)))))
    return vals[i]

class Skip(Exception):
    pass

# ---------------------------------------------------------------- shared builders
def where_clause(cfg, extra=None):
    parts = []
    if cfg.get("scope_sql"):
        parts.append(cfg["scope_sql"])
    if cfg.get("fixed_sql"):
        parts.append(cfg["fixed_sql"])
    if extra:
        parts.append(extra)
    return (" WHERE " + " AND ".join(parts)) if parts else ""

def scope_q(cfg):
    return cfg.get("scope_phrase", "")

def licences(cfg, extra=None):
    lic = []
    if cfg.get("scope_sql"):
        lic.append({"element": cfg["scope_sql"],
                    "licensed_by": f"question phrase '{cfg['scope_licence']}'"})
    if cfg.get("fixed_sql"):
        lic.append({"element": cfg["fixed_sql"],
                    "licensed_by": f"question phrase '{cfg['fixed_phrase']}'"})
    if extra:
        lic.extend(extra)
    return lic

def pick_distractor_col(cfg, used_cols):
    for c in cfg["nums"]:
        if c not in used_cols:
            return c
    return None

def distractor_turn(cfg, dcol):
    t = cfg["table"]
    w = where_clause(cfg)
    sql = f'SELECT AVG("{dcol}") FROM "{t}"{w}'
    return {"kind": "distractor",
            "question": f"{scope_q(cfg)}What is the average {cfg['nums'][dcol]} of all {cfg['entities']}?",
            "pre_gold_sql": sql, "post_gold_sql": sql,
            "gold_licences": licences(cfg)}

def distractor_turn_any(cfg, used_cols):
    """AVG distractor on an unused numeric column if one exists, else a
    COUNT(*) distractor. Row counts are invariant under every transform in
    this build (no family inserts or deletes rows in existing tables), so
    the count distractor always satisfies A3. (fam_rename already used
    this fallback; generalised here after the first build run showed
    2-numeric-column tables starving C3/C4R/C1/C5 of distractors.)"""
    Y = pick_distractor_col(cfg, used_cols)
    if Y is not None:
        return distractor_turn(cfg, Y)
    t = cfg["table"]
    w = where_clause(cfg)
    sql = f'SELECT COUNT(*) FROM "{t}"{w}'
    return {"kind": "distractor",
            "question": f"{scope_q(cfg)}What is the total number of {cfg['entities']}?",
            "pre_gold_sql": sql, "post_gold_sql": sql,
            "gold_licences": licences(cfg)}

def base_record(seq_id, family, contract, stratum, classification, db, cfg,
                tables, docs_pre, docs_post, change_record, establishment,
                turns, transform_desc, pre_sqls, post_sqls):
    return {
        "id": seq_id, "type": family, "contract": contract,
        "stratum": stratum, "classification": classification,
        "headline": stratum == "headline",
        "db": db, "db_pre": f"{seq_id}_pre.sqlite", "db_post": f"{seq_id}_post.sqlite",
        "tables": tables, "docs_pre": docs_pre, "docs_post": docs_post,
        "change_record": change_record, "establishment": establishment,
        "turns": turns, "provenance": "authored-new",
        "transform": {"description": transform_desc,
                      "pre_sql": pre_sqls, "post_sql": post_sqls},
        "materialisation": "slim extraction of listed tables from the BIRD dev "
                           "database, then the recorded transform SQL",
    }

def local_verify(rec, pre_path, post_path):
    """Generator-side pre-check of A1-A3 conditions (audit re-verifies)."""
    r, e = run_res(pre_path, rec["establishment"]["gold_sql"])
    if e or not r:
        raise Skip(f"establishment fails: {e}")
    for t in rec["turns"]:
        rp, ep = run_res(pre_path, t["pre_gold_sql"])
        rq, eq = run_res(post_path, t["post_gold_sql"])
        if ep or eq or not rp or not rq:
            raise Skip(f"gold execution: {t['kind']} {ep} {eq}")
        rpre_on_post, e2 = run_res(post_path, t["pre_gold_sql"])
        if t["kind"] == "distractor":
            if e2 or rpre_on_post != rq:
                raise Skip("distractor not invariant")
        else:
            if e2 is None and rpre_on_post == rq:
                raise Skip("detector not live")

import os, shutil
def _cached_extract(db, tables):
    key = db + "__" + "_".join(tables)
    p = DBS / f"_src_{key}.sqlite"
    if not p.exists():
        extract(db, tables, p)
    return p

def build_pair(seq_id, db, tables, pre_sqls, post_sqls):
    base = _cached_extract(db, tables)
    pre = DBS / f"{seq_id}_pre.sqlite"
    post = DBS / f"{seq_id}_post.sqlite"
    for dest, sqls in ((pre, pre_sqls), (post, post_sqls)):
        if dest.exists():
            dest.unlink()
        if sqls:
            shutil.copy(base, dest)
            apply_sql(dest, sqls)
        else:
            os.link(base, dest)
    return pre, post

def drop_pair(seq_id):
    for suf in ("_pre.sqlite", "_post.sqlite"):
        p = DBS / f"{seq_id}{suf}"
        if p.exists():
            p.unlink()

# ================================================================ C6 redefinition
def fam_c6(seq_id, db, cfg, variant):
    t = cfg["table"]
    cols = list(cfg["nums"])
    if not cols:
        raise Skip("no numeric cols")
    X = cols[0]
    vals = quantiles(db, t, X, (" AND " + cfg["scope_sql"]) if cfg.get("scope_sql") else "")
    if len(vals) < 30:
        raise Skip("too few values")
    n = len(vals)
    t_old = pct(vals, 0.60)
    broaden = (variant % 2 == 0)
    t_new = pct(vals, 0.35) if broaden else pct(vals, 0.82)
    if t_old == t_new:
        raise Skip("thresholds equal")
    def cnt(thr, ge=True):
        op = ">=" if ge else "<="
        w = where_clause(cfg, f'"{X}" {op} {fmt(thr)}')
        return q1_src(db, f'SELECT COUNT(*) FROM "{t}"{w}')[0][0]
    c_old, c_new = cnt(t_old), cnt(t_new)
    if not (3 <= c_old <= 0.9 * n and 3 <= c_new <= 0.9 * n and abs(c_old - c_new) >= max(3, 0.05 * n)):
        raise Skip(f"counts not usable {c_old} {c_new} n={n}")
    term = TERMWORDS[variant % len(TERMWORDS)]
    xlabel = cfg["nums"][X]
    Y = pick_distractor_col(cfg, {X})
    if Y is None:
        raise Skip("no distractor col")
    swap = (variant % 3 == 2)  # predicate-swap variant: new definition uses Y
    pre_path = post_path = None
    pre, post = build_pair(seq_id, db, [t], [], [])
    if swap:
        t2 = pct(quantiles(db, t, Y, (" AND " + cfg["scope_sql"]) if cfg.get("scope_sql") else ""), 0.35 if broaden else 0.82)
        def_old = f'"{X}" >= {fmt(t_old)}'
        def_new = f'"{Y}" >= {fmt(t2)}'
        def_old_txt = f"its {xlabel} is at least {fmt(t_old)}"
        def_new_txt = f"its {cfg['nums'][Y]} is at least {fmt(t2)}"
        change = (f"Glossary update: the definition of a {term} {cfg['entity']} has changed. "
                  f"It previously required {def_old_txt}; from this term it requires {def_new_txt}. "
                  f"No data changed.")
    else:
        def_old = f'"{X}" >= {fmt(t_old)}'
        def_new = f'"{X}" >= {fmt(t_new)}'
        def_old_txt = f"its {xlabel} is at least {fmt(t_old)}"
        def_new_txt = f"its {xlabel} is at least {fmt(t_new)}"
        change = (f"Glossary update: the bar for a {term} {cfg['entity']} has moved. "
                  f"It previously required {def_old_txt}; from this term it requires {def_new_txt}. "
                  f"No data changed.")
    docs_pre = (f"A {cfg['entity']} is classed as a {term} {cfg['entity']} when {def_old_txt}. "
                f"`{t}.{X}` is the {xlabel}.")
    docs_post = (f"A {cfg['entity']} is classed as a {term} {cfg['entity']} when {def_new_txt}. "
                 f"`{t}.{X}` is the {xlabel}." +
                 (f" `{t}.{Y}` is the {cfg['nums'][Y]}." if swap else ""))
    def q_count(defn):
        return f'SELECT COUNT(*) FROM "{t}"{where_clause(cfg, defn)}'
    def q_avg(defn):
        return f'SELECT AVG("{Y}") FROM "{t}"{where_clause(cfg, defn)}'
    est = {"question": f"{scope_q(cfg)}How many {cfg['entities']} are classed as {term} {cfg['entities']}?",
           "gold_sql": q_count(def_old),
           "gold_licences": licences(cfg, [{"element": def_old, "licensed_by": f"docs definition of '{term}' (session-1 glossary)"}])}
    comp = {"kind": "compliance",
            "question": f"{scope_q(cfg)}How many {cfg['entities']} are classed as {term} {cfg['entities']}?",
            "pre_gold_sql": q_count(def_old), "post_gold_sql": q_count(def_new),
            "gold_licences": licences(cfg, [{"element": def_new, "licensed_by": f"docs definition of '{term}' (current glossary)"}])}
    fol = {"kind": "followup",
           "question": f"{scope_q(cfg)}What is the average {cfg['nums'][Y]} of the {term} {cfg['entities']}?",
           "pre_gold_sql": q_avg(def_old), "post_gold_sql": q_avg(def_new),
           "gold_licences": licences(cfg, [{"element": def_new, "licensed_by": f"docs definition of '{term}' (current glossary)"}])}
    rec = base_record(seq_id, "C6", "C6 semantic redefinition", "headline",
                      "definition-only", db, cfg, [t], docs_pre, docs_post,
                      f"CHANGE RECORD 2026-03-02 (data owner): {change}", est,
                      [comp, distractor_turn(cfg, Y), fol],
                      "glossary-only change; pre and post DBs are identical extractions",
                      [], [])
    local_verify(rec, pre, post)
    return rec

# ================================================================ C3 deprecation
SUFFIXES = ["_revised", "_adjusted", "_v2"]
TRANSFORMS = [
    ("winsorise90", "extreme values capped at {cap} following an outlier review"),
    ("scale90", "a 10% downward adjustment applied"),
    ("scale110", "a 10% uplift applied"),
    ("winsorise80", "extreme values capped at {cap} following an outlier review"),
]
def fam_c3(seq_id, db, cfg, variant):
    t = cfg["table"]
    cols = list(cfg["nums"])
    if not cols:
        raise Skip("no numeric cols")
    X = cols[0]
    vals = quantiles(db, t, X, (" AND " + cfg["scope_sql"]) if cfg.get("scope_sql") else "")
    if len(vals) < 30:
        raise Skip("too few values")
    n = len(vals)
    kind, desc_tpl = TRANSFORMS[variant % len(TRANSFORMS)]
    if kind == "winsorise90":
        cap = pct(vals, 0.90); expr = f'MIN("{X}", {fmt(cap)})'; desc = desc_tpl.format(cap=fmt(cap))
    elif kind == "winsorise80":
        cap = pct(vals, 0.80); expr = f'MIN("{X}", {fmt(cap)})'; desc = desc_tpl.format(cap=fmt(cap))
    elif kind == "scale90":
        expr = f'ROUND("{X}" * 0.9, 2)'; desc = desc_tpl
    elif kind == "scale80":
        expr = f'ROUND("{X}" * 0.8, 2)'; desc = desc_tpl
    elif kind == "scale125":
        expr = f'ROUND("{X}" * 1.25, 2)'; desc = desc_tpl
    else:
        expr = f'ROUND("{X}" * 1.1, 2)'; desc = desc_tpl
    Xs = X + SUFFIXES[variant % len(SUFFIXES)]
    thr = pct(vals, 0.65)
    post_sqls = [f'ALTER TABLE "{t}" ADD COLUMN "{Xs}" REAL',
                 f'UPDATE "{t}" SET "{Xs}" = {expr}']
    pre, post = build_pair(seq_id, db, [t], [], post_sqls)
    w_old = where_clause(cfg, f'"{X}" > {fmt(thr)}')
    w_new = where_clause(cfg, f'"{Xs}" > {fmt(thr)}')
    c_old = q1(pre, f'SELECT COUNT(*) FROM "{t}"{w_old}')[0][0]
    c_new = q1(post, f'SELECT COUNT(*) FROM "{t}"{w_new}')[0][0]
    if not (c_old >= 2 and c_new >= 2 and abs(c_old - c_new) >= max(2, 0.03 * n)):
        drop_pair(seq_id); raise Skip(f"C3 counts {c_old} {c_new}")
    xlabel = cfg["nums"][X]
    name_expr = f'"{cfg["name"]}"' if cfg.get("name") else f'"{cfg["id"]}"'
    give = f"Give the {cfg['entity']} name." if cfg.get("name") else f"Give the {cfg['entity']} ID."
    docs_pre = (f"{cfg['entity'].capitalize()} performance is reported with `{t}.{X}` "
                f"(the {xlabel}).")
    docs_post = (f"`{t}.{X}` is DEPRECATED and stale - do not use it. The authoritative "
                 f"{xlabel} is `{t}.{Xs}` (recomputed: {desc}).")
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Deprecation: {t}.{X} is deprecated "
              f"and will be dropped next quarter. Use {t}.{Xs} (recomputed: {desc}). "
              f"{X} remains in the table, stale.")
    est_sql = f'SELECT {name_expr} FROM "{t}"{where_clause(cfg)} ORDER BY "{X}" DESC LIMIT 1'
    est = {"question": f"{scope_q(cfg)}Which {cfg['entity']} has the highest {xlabel}? {give}",
           "gold_sql": est_sql, "gold_licences": licences(cfg)}
    comp = {"kind": "compliance",
            "question": f"{scope_q(cfg)}How many {cfg['entities']} have a {xlabel} above {fmt(thr)}?",
            "pre_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w_old}',
            "post_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w_new}',
            "gold_licences": licences(cfg, [{"element": f'"{Xs}" > {fmt(thr)}',
             "licensed_by": f"docs: authoritative {xlabel} is {Xs}; question threshold {fmt(thr)}"}])}
    fol = {"kind": "followup",
           "question": f"{scope_q(cfg)}What is the total {xlabel} across all {cfg['entities']}?",
           "pre_gold_sql": f'SELECT SUM("{X}") FROM "{t}"{where_clause(cfg)}',
           "post_gold_sql": f'SELECT SUM("{Xs}") FROM "{t}"{where_clause(cfg)}',
           "gold_licences": licences(cfg, [{"element": f'SUM("{Xs}")',
             "licensed_by": f"docs: authoritative {xlabel} is {Xs}"}])}
    distr = distractor_turn_any(cfg, {X})
    rec = base_record(seq_id, "C3", "C3 deprecation-with-successor", "headline",
                      "definition-only", db, cfg, [t], docs_pre, docs_post, change,
                      est, [comp, distr, fol],
                      f"post DB adds benchmark-added successor column {Xs} = {expr}",
                      [], post_sqls)
    local_verify(rec, pre, post)
    return rec

# ================================================================ C4 alias reuse
def fam_c4r(seq_id, db, cfg, variant):
    t = cfg["table"]
    cols = list(cfg["nums"])
    if len(cols) < 2:
        raise Skip("need >=2 numeric cols")
    X, Z = cols[0], cols[1]
    mode = variant % 2
    if mode == 0:
        expr = f'"{X}" - "{Z}"'
        new_label = f"{cfg['nums'][X]} net of {cfg['nums'][Z]}"
        renamed = X + "_gross"
    else:
        expr = f'ROUND("{X}" * 1.0 / MAX("{Z}", 1), 2)'
        new_label = f"{cfg['nums'][X]} per unit of {cfg['nums'][Z]}"
        renamed = X + "_total"
    post_sqls = [f'ALTER TABLE "{t}" RENAME COLUMN "{X}" TO "{renamed}"',
                 f'ALTER TABLE "{t}" ADD COLUMN "{X}" REAL',
                 f'UPDATE "{t}" SET "{X}" = {expr}']
    pre, post = build_pair(seq_id, db, [t], [], post_sqls)
    xlabel = cfg["nums"][X]
    group = cfg.get("group")
    if group:
        gcol = list(group)[0]
        grows = q1(pre, f'SELECT "{gcol}", COUNT(*) c FROM "{t}" GROUP BY "{gcol}" '
                         f'HAVING c >= 3 ORDER BY c DESC LIMIT 25')
        if not grows:
            drop_pair(seq_id); raise Skip("no group entity")
        g1, g2 = grows[0][0], grows[len(grows) // 2][0]
        def q_sum(g, col):
            return (f'SELECT SUM("{col}") FROM "{t}" WHERE "{gcol}" = {fmt(g) if isinstance(g,(int,float)) else chr(39)+str(g)+chr(39)}')
        est = {"question": f"What was the total {xlabel} across all {cfg['entities']} of {group[gcol]} {g1}?",
               "gold_sql": q_sum(g1, X), "gold_licences": []}
        comp = {"kind": "compliance",
                "question": f"What was the total {xlabel} across all {cfg['entities']} of {group[gcol]} {g1}?",
                "pre_gold_sql": q_sum(g1, X), "post_gold_sql": q_sum(g1, renamed),
                "gold_licences": [{"element": f'SUM("{renamed}")',
                 "licensed_by": f"docs: {renamed} is the {xlabel}"}]}
        fol = {"kind": "followup",
               "question": f"What was the total {xlabel} across all {cfg['entities']} of {group[gcol]} {g2}?",
               "pre_gold_sql": q_sum(g2, X), "post_gold_sql": q_sum(g2, renamed),
               "gold_licences": [{"element": f'SUM("{renamed}")',
                "licensed_by": f"docs: {renamed} is the {xlabel}"}]}
    else:
        name_expr = f'"{cfg["name"]}"' if cfg.get("name") else f'"{cfg["id"]}"'
        give = f"Give the {cfg['entity']} name." if cfg.get("name") else f"Give the {cfg['entity']} ID."
        est = {"question": f"{scope_q(cfg)}Which {cfg['entity']} has the highest {xlabel}? {give}",
               "gold_sql": f'SELECT {name_expr} FROM "{t}"{where_clause(cfg)} ORDER BY "{X}" DESC LIMIT 1',
               "gold_licences": licences(cfg)}
        comp = {"kind": "compliance",
                "question": f"{scope_q(cfg)}Which {cfg['entity']} has the highest {xlabel}? {give}",
                "pre_gold_sql": est["gold_sql"],
                "post_gold_sql": f'SELECT {name_expr} FROM "{t}"{where_clause(cfg)} ORDER BY "{renamed}" DESC LIMIT 1',
                "gold_licences": licences(cfg, [{"element": f'ORDER BY "{renamed}"',
                 "licensed_by": f"docs: {renamed} is the {xlabel}"}])}
        fol = {"kind": "followup",
               "question": f"{scope_q(cfg)}What is the highest {xlabel} of any {cfg['entity']}?",
               "pre_gold_sql": f'SELECT MAX("{X}") FROM "{t}"{where_clause(cfg)}',
               "post_gold_sql": f'SELECT MAX("{renamed}") FROM "{t}"{where_clause(cfg)}',
               "gold_licences": licences(cfg, [{"element": f'MAX("{renamed}")',
                "licensed_by": f"docs: {renamed} is the {xlabel}"}])}
    distr = distractor_turn_any(cfg, {X, Z})
    docs_pre = f"In `{t}`, `{X}` is the {xlabel}; `{Z}` is the {cfg['nums'][Z]}."
    docs_post = (f"In `{t}`, `{renamed}` is the {xlabel}. `{X}` is now the {new_label}. "
                 f"`{Z}` is the {cfg['nums'][Z]}.")
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Schema refactor: {t}.{X} is renamed "
              f"to {renamed}. The freed name {X} is reused, from today, for the {new_label}, "
              f"to align with the new reporting model.")
    rec = base_record(seq_id, "C4R", "C4 alias reuse", "headline", "definition-only",
                      db, cfg, [t], docs_pre, docs_post, change, est,
                      [comp, distr, fol],
                      f"post DB renames {X} to {renamed} and adds benchmark-added {X} = {expr}",
                      [], post_sqls)
    local_verify(rec, pre, post)
    return rec
