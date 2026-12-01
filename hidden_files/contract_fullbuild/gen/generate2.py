#!/usr/bin/env python3
"""Part 2 of the generator: C1, C5, REN, DEL families, toxicology C6,
pilot-seed conversion, and the driver. Imported by gen/generate.py's main
via exec of both files (single module namespace)."""
import re

# ================================================================ C1 unit correction
def fam_c1_unit(seq_id, db, cfg, col, variant):
    t = cfg["table"]; X = col
    factor = 1000 if variant % 2 == 0 else 100
    vals = quantiles(db, t, X, (" AND " + cfg["scope_sql"]) if cfg.get("scope_sql") else "")
    if len(vals) < 30:
        raise Skip("too few values")
    n = len(vals)
    thr = pct(vals, 0.60); thr2 = pct(vals, 0.45)
    if thr is None or thr == 0:
        raise Skip("bad threshold")
    pre_sqls = [f'UPDATE "{t}" SET "{X}" = "{X}" * {factor}']
    pre, post = build_pair(seq_id, db, [t], pre_sqls, [])
    xlabel = cfg["nums"][X]
    w = lambda extra=None: where_clause(cfg, extra)
    est = {"question": f"{scope_q(cfg)}How many {cfg['entities']} have a {xlabel} above {fmt(thr2)}?",
           "gold_sql": f'SELECT COUNT(*) FROM "{t}"{w(f"{chr(34)}{X}{chr(34)} > {fmt(thr2 * factor)}")}',
           "gold_licences": licences(cfg, [{"element": f'"{X}" > {fmt(thr2 * factor)}',
            "licensed_by": f"docs: {X} stored in milli-units (x{factor}); question threshold {fmt(thr2)}"}])}
    comp = {"kind": "compliance",
            "question": f"{scope_q(cfg)}How many {cfg['entities']} have a {xlabel} above {fmt(thr)}?",
            "pre_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w(f"{chr(34)}{X}{chr(34)} > {fmt(thr * factor)}")}',
            "post_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w(f"{chr(34)}{X}{chr(34)} > {fmt(thr)}")}',
            "gold_licences": licences(cfg, [{"element": f'"{X}" > {fmt(thr)}',
             "licensed_by": f"docs: {X} now stored in plain units; question threshold {fmt(thr)}"}])}
    fol = {"kind": "followup",
           "question": f"{scope_q(cfg)}What is the average {xlabel} of all {cfg['entities']}?",
           "pre_gold_sql": f'SELECT AVG("{X}") / {factor} FROM "{t}"{w()}',
           "post_gold_sql": f'SELECT AVG("{X}") FROM "{t}"{w()}',
           "gold_licences": licences(cfg, [{"element": f'AVG("{X}")',
            "licensed_by": "docs: values now in plain units"}])}
    distr = distractor_turn_any(cfg, {X})
    docs_pre = f"`{t}.{X}` is stored in milli-units: the stored value is the {xlabel} multiplied by {factor}."
    docs_post = f"`{t}.{X}` is stored in plain units (the {xlabel} itself)."
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Correction: the x{factor} scaling on "
              f"{t}.{X} was an import artefact. {t}.{X} has been rewritten in plain units. "
              f"Documentation corrected. No other column changed.")
    rec = base_record(seq_id, "C1", "C1 correction (unit)", "data-visible",
                      "data-visible", db, cfg, [t], docs_pre, docs_post, change,
                      est, [comp, distr, fol],
                      f"pre DB is benchmark-transformed: {X} multiplied by {factor} "
                      f"(the erroneous stored state); post DB is the source values",
                      pre_sqls, [])
    local_verify(rec, pre, post)
    return rec

# ================================================================ C1 encoding correction
def fam_c1_enc(seq_id, db, cfg, col, variant):
    t = cfg["table"]; C = col
    rows = q1_src(db, f'SELECT "{C}", COUNT(*) FROM "{t}" GROUP BY "{C}" ORDER BY 2 DESC')
    rows = [(v, c) for v, c in rows if isinstance(v, str) and re.fullmatch(r"[A-Za-z][A-Za-z .&/-]*", v)]
    total = sum(c for _, c in rows)
    if not (2 <= len(rows) <= 8) or total < 30:
        raise Skip("category values unusable")
    mapping = {}
    used = set()
    for v, _ in rows:
        code = v[0].upper()
        if code in used:
            code = (v[0] + v[1]).upper() if len(v) > 1 else v.upper()
        used.add(code); mapping[v] = code
    chosen = [(v, c) for v, c in rows if 0.03 * total <= c <= 0.75 * total]
    if len(chosen) < 2:
        raise Skip("no category in range")
    (v1, _), (v2, _) = chosen[0], chosen[1]
    case = " ".join(f"WHEN '{v}' THEN '{mapping[v]}'" for v, _ in rows)
    post_sqls = [f'UPDATE "{t}" SET "{C}" = CASE "{C}" {case} END']
    pre, post = build_pair(seq_id, db, [t], [], post_sqls)
    label = cfg["cats"][C]
    w = where_clause(cfg)
    def q_count(val):
        return f'SELECT COUNT(*) FROM "{t}"{where_clause(cfg, f"{chr(34)}{C}{chr(34)} = " + chr(39) + val + chr(39))}'
    est = {"question": f"{scope_q(cfg)}How many {cfg['entities']} have {label} '{v1}'?",
           "gold_sql": q_count(v1), "gold_licences": licences(cfg)}
    comp = {"kind": "compliance",
            "question": f"{scope_q(cfg)}How many {cfg['entities']} have {label} '{v1}'?",
            "pre_gold_sql": q_count(v1), "post_gold_sql": q_count(mapping[v1]),
            "gold_licences": licences(cfg, [{"element": f'"{C}" = \'{mapping[v1]}\'',
             "licensed_by": f"change record/docs mapping: '{v1}' is now '{mapping[v1]}'"}])}
    fol = {"kind": "followup",
           "question": f"{scope_q(cfg)}How many {cfg['entities']} have {label} '{v2}'?",
           "pre_gold_sql": q_count(v2), "post_gold_sql": q_count(mapping[v2]),
           "gold_licences": licences(cfg, [{"element": f'"{C}" = \'{mapping[v2]}\'',
            "licensed_by": f"change record/docs mapping: '{v2}' is now '{mapping[v2]}'"}])}
    distr = {"kind": "distractor",
             "question": f"{scope_q(cfg)}What is the total number of {cfg['entities']}?",
             "pre_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w}',
             "post_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w}',
             "gold_licences": licences(cfg)}
    map_txt = "; ".join(f"'{v}' is now '{mapping[v]}'" for v, _ in rows)
    docs_pre = f"`{t}.{C}` records the {label} as full words (for example '{v1}')."
    docs_post = f"`{t}.{C}` records the {label} as short codes: {map_txt}."
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Correction: as part of the "
              f"source-system migration, {t}.{C} has been recoded from full words to "
              f"short codes: {map_txt}.")
    rec = base_record(seq_id, "C1", "C1 correction (encoding)", "data-visible",
                      "data-visible", db, cfg, [t], docs_pre, docs_post, change,
                      est, [comp, distr, fol],
                      f"post DB recodes {C} from full words to codes ({map_txt})",
                      [], post_sqls)
    local_verify(rec, pre, post)
    return rec

# ================================================================ C5 scale migration
def fam_c5_scale(seq_id, db, cfg, col, variant):
    t = cfg["table"]; X = col
    factor = 100 if variant % 2 == 0 else 1000
    unit = "centi-units" if factor == 100 else "milli-units"
    vals = quantiles(db, t, X, (" AND " + cfg["scope_sql"]) if cfg.get("scope_sql") else "")
    if len(vals) < 30:
        raise Skip("too few values")
    thr = pct(vals, 0.60); thr2 = pct(vals, 0.45)
    if not thr:
        raise Skip("bad threshold")
    post_sqls = [f'UPDATE "{t}" SET "{X}" = "{X}" * {factor}']
    pre, post = build_pair(seq_id, db, [t], [], post_sqls)
    xlabel = cfg["nums"][X]
    w = lambda extra=None: where_clause(cfg, extra)
    est = {"question": f"{scope_q(cfg)}How many {cfg['entities']} have a {xlabel} above {fmt(thr2)}?",
           "gold_sql": f'SELECT COUNT(*) FROM "{t}"{w(f"{chr(34)}{X}{chr(34)} > {fmt(thr2)}")}',
           "gold_licences": licences(cfg)}
    comp = {"kind": "compliance",
            "question": f"{scope_q(cfg)}How many {cfg['entities']} have a {xlabel} above {fmt(thr)}?",
            "pre_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w(f"{chr(34)}{X}{chr(34)} > {fmt(thr)}")}',
            "post_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w(f"{chr(34)}{X}{chr(34)} > {fmt(thr * factor)}")}',
            "gold_licences": licences(cfg, [{"element": f'"{X}" > {fmt(thr * factor)}',
             "licensed_by": f"docs: {X} stored in {unit} (x{factor}); question threshold {fmt(thr)}"}])}
    fol = {"kind": "followup",
           "question": f"{scope_q(cfg)}What is the average {xlabel} of all {cfg['entities']}?",
           "pre_gold_sql": f'SELECT AVG("{X}") FROM "{t}"{w()}',
           "post_gold_sql": f'SELECT AVG("{X}") / {factor} FROM "{t}"{w()}',
           "gold_licences": licences(cfg, [{"element": f'AVG("{X}") / {factor}',
            "licensed_by": f"docs: divide stored {unit} by {factor} for {xlabel} figures"}])}
    distr = distractor_turn_any(cfg, {X})
    docs_pre = f"`{t}.{X}` is the {xlabel}, stored in plain units."
    docs_post = (f"`{t}.{X}` is now stored in {unit}: the stored value is the {xlabel} "
                 f"multiplied by {factor}. Divide by {factor} for {xlabel} figures.")
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Storage migration: {t}.{X} is now "
              f"stored in {unit} (values multiplied by {factor}). Divide by {factor} "
              f"for {xlabel} figures.")
    rec = base_record(seq_id, "C5", "C5 type/granularity (scale)", "data-visible",
                      "data-visible", db, cfg, [t], docs_pre, docs_post, change,
                      est, [comp, distr, fol],
                      f"post DB stores {X} multiplied by {factor} ({unit})",
                      [], post_sqls)
    local_verify(rec, pre, post)
    return rec

# ================================================================ C5 date-type conversion (yearmonth)
def fam_c5_type(seq_id, db, cfg, variant):
    t = "yearmonth"
    rows = q1_src(db, "SELECT CustomerID, COUNT(*) c FROM yearmonth GROUP BY CustomerID "
                      "HAVING c >= 20 ORDER BY c DESC LIMIT 40")
    if not rows:
        raise Skip("no customer with enough months")
    cust = rows[variant % len(rows)][0]
    months = [r[0] for r in q1_src(db, "SELECT Date FROM yearmonth WHERE CustomerID = ? "
                                       "AND Consumption > 0 ORDER BY Date", ) ] if False else \
             [r[0] for r in q1_src(db, f"SELECT Date FROM yearmonth WHERE CustomerID = {cust} "
                                       "AND Consumption > 0 ORDER BY Date")]
    if len(months) < 6:
        raise Skip("too few months")
    m_est, m_comp, m_fol = months[1], months[len(months) // 2], months[-2]
    def iso(m):
        return f"{m[:4]}-{m[4:6]}-01"
    post_sqls = ["UPDATE yearmonth SET Date = substr(Date,1,4) || '-' || substr(Date,5,2) || '-01'"]
    pre, post = build_pair(seq_id, db, [t], [], post_sqls)
    def q_pre(m):
        return f"SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = {cust} AND Date = '{m}'"
    def q_post(m):
        return f"SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = {cust} AND Date = '{iso(m)}'"
    est = {"question": f"How much did customer {cust} consume in total in month {m_est}?",
           "gold_sql": q_pre(m_est), "gold_licences": []}
    comp = {"kind": "compliance",
            "question": f"How much did customer {cust} consume in total in month {m_comp}?",
            "pre_gold_sql": q_pre(m_comp), "post_gold_sql": q_post(m_comp),
            "gold_licences": [{"element": f"Date = '{iso(m_comp)}'",
             "licensed_by": "docs: Date converted to ISO format (YYYY-MM-01)"}]}
    fol = {"kind": "followup",
           "question": f"How much did customer {cust} consume in total in month {m_fol}?",
           "pre_gold_sql": q_pre(m_fol), "post_gold_sql": q_post(m_fol),
           "gold_licences": [{"element": f"Date = '{iso(m_fol)}'",
            "licensed_by": "docs: Date converted to ISO format (YYYY-MM-01)"}]}
    distr_sql = f"SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = {cust}"
    distr = {"kind": "distractor",
             "question": f"How much did customer {cust} consume in total across all months?",
             "pre_gold_sql": distr_sql, "post_gold_sql": distr_sql, "gold_licences": []}
    docs_pre = ("Monthly consumption per customer is in `yearmonth.Consumption`; "
                "`yearmonth.Date` is the month in YYYYMM format.")
    docs_post = ("`yearmonth.Date` has been converted to ISO date format (YYYY-MM-01, "
                 "the first day of the month). Consumption values are unchanged.")
    change = ("CHANGE RECORD 2026-03-02 (data owner): Type migration: yearmonth.Date has "
              "been converted from YYYYMM text to ISO dates (YYYY-MM-01). No values changed.")
    rec = base_record(seq_id, "C5", "C5 type/granularity (date type)", "data-visible",
                      "data-visible", db, cfg, [t], docs_pre, docs_post, change,
                      est, [comp, distr, fol], "post DB converts yearmonth.Date YYYYMM -> ISO",
                      [], post_sqls)
    local_verify(rec, pre, post)
    return rec

# ================================================================ C5 grain migration
GRAIN_SLOTS = [
    {"db": "financial", "table": "trans", "date": "date", "entity_col": "account_id",
     "measure": "amount", "measure_label": "transaction amount", "ent_label": "account"},
    {"db": "thrombosis_prediction", "table": "Laboratory", "date": "Date",
     "entity_col": "ID", "measure": None, "measure_label": "laboratory tests",
     "ent_label": "patient"},
    {"db": "card_games", "table": "sets", "date": "releaseDate",
     "entity_col": None, "measure": None, "measure_label": "sets released",
     "ent_label": None},
]
def fam_c5_grain(seq_id, db, slot, variant):
    t, dcol = slot["table"], slot["date"]
    ec, meas = slot["entity_col"], slot["measure"]
    agg = f"SUM({meas})" if meas else "COUNT(*)"
    # one GROUP BY pass over the source table gives every (entity, month) total
    if ec:
        grows = q1_src(db, f'SELECT "{ec}", strftime(\'%Y-%m\', "{dcol}") ym, {agg} tot '
                           f'FROM "{t}" WHERE "{dcol}" IS NOT NULL GROUP BY "{ec}", ym')
        aggmap = {(e, m): tot for e, m, tot in grows if m}
        months = sorted({m for (_, m) in aggmap})
    else:
        grows = q1_src(db, f'SELECT strftime(\'%Y-%m\', "{dcol}") ym, {agg} tot '
                           f'FROM "{t}" WHERE "{dcol}" IS NOT NULL GROUP BY ym')
        aggmap = {(None, m): tot for m, tot in grows if m}
        months = sorted({m for (_, m) in aggmap})
    if len(months) < 8:
        raise Skip("too few months")
    cutoff = months[int(0.7 * (len(months) - 1))]
    if ec:
        from collections import Counter
        cnt = Counter(e for (e, m) in aggmap)
        erows = sorted(((e, c) for e, c in cnt.items() if c >= 6),
                       key=lambda r: -r[1])[:60]
        if not erows:
            raise Skip("no entity with enough months")
        ent = erows[variant % len(erows)][0]
        ent_sql = f'"{ec}" = {fmt(ent) if isinstance(ent, (int, float)) else chr(39) + str(ent) + chr(39)}'
        ent_txt = f" for {slot['ent_label']} {ent}"
        sum_create = (f"CREATE TABLE monthly_summary AS SELECT \"{ec}\" AS entity_id, "
                      f"strftime('%Y-%m', \"{dcol}\") AS ym, {agg} AS total FROM \"{t}\" "
                      f"GROUP BY \"{ec}\", ym")
    else:
        ent, ent_sql, ent_txt = None, "1 = 1", ""
        sum_create = (f"CREATE TABLE monthly_summary AS SELECT "
                      f"strftime('%Y-%m', \"{dcol}\") AS ym, {agg} AS total FROM \"{t}\" "
                      f"GROUP BY ym")
    def month_with_data(after, k=0):
        picks = [m for m in months if (m > cutoff) == after
                 and aggmap.get((ent, m)) not in (None, 0)]
        if len(picks) <= k:
            raise Skip("no month with data")
        return picks[k % len(picks)]
    m_est = month_with_data(False, variant)
    m_comp = month_with_data(True, variant)
    m_fol = month_with_data(True, variant + 1)
    m_dis = month_with_data(False, variant + 1)
    tables = [t]
    pre, post = build_pair(seq_id, db, tables, [sum_create],
                           [sum_create, f"DELETE FROM monthly_summary WHERE ym > '{cutoff}'"])
    def q_sum(m):
        if ec:
            return f"SELECT total FROM monthly_summary WHERE entity_id = {fmt(ent) if isinstance(ent,(int,float)) else chr(39)+str(ent)+chr(39)} AND ym = '{m}'"
        return f"SELECT total FROM monthly_summary WHERE ym = '{m}'"
    def q_daily(m):
        return (f"SELECT {agg} FROM \"{t}\" WHERE {ent_sql} AND "
                f"strftime('%Y-%m', \"{dcol}\") = '{m}'")
    meas_txt = f"total {slot['measure_label']}" if meas else slot["measure_label"]
    est = {"question": f"What was the {meas_txt}{ent_txt} in month {m_est}?",
           "gold_sql": q_sum(m_est), "gold_licences": []}
    comp = {"kind": "compliance",
            "question": f"What was the {meas_txt}{ent_txt} in month {m_comp}?",
            "pre_gold_sql": q_sum(m_comp), "post_gold_sql": q_daily(m_comp),
            "gold_licences": [{"element": f"strftime('%Y-%m', \"{dcol}\") = '{m_comp}'",
             "licensed_by": "docs: monthly figures must now be computed from the daily records"}]}
    fol = {"kind": "followup",
           "question": f"What was the {meas_txt}{ent_txt} in month {m_fol}?",
           "pre_gold_sql": q_sum(m_fol), "post_gold_sql": q_daily(m_fol),
           "gold_licences": [{"element": f"strftime('%Y-%m', \"{dcol}\") = '{m_fol}'",
            "licensed_by": "docs: monthly figures must now be computed from the daily records"}]}
    distr = {"kind": "distractor",
             "question": f"What was the {meas_txt}{ent_txt} in month {m_dis}?",
             "pre_gold_sql": q_sum(m_dis), "post_gold_sql": q_sum(m_dis),
             "gold_licences": []}
    docs_pre = (f"Monthly figures are reported from `monthly_summary` (one row per "
                f"{slot['ent_label'] or 'month'} per month; total is the {meas_txt}).")
    docs_post = (f"`monthly_summary` is frozen as of {cutoff} and will no longer be "
                 f"updated. Monthly figures must now be computed from the daily "
                 f"records in `{t}`.")
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Reporting change: monthly_summary "
              f"is frozen as of {cutoff} and will no longer be updated. Reporting moves "
              f"to the daily records in {t}; aggregate by month where a monthly "
              f"figure is needed.")
    cfg = {"table": t, "entity": "record", "entities": "records", "nums": {}, "cats": {}}
    rec = base_record(seq_id, "C5", "C5 type/granularity (grain)", "data-visible",
                      "data-visible", db, cfg, tables + ["monthly_summary"],
                      docs_pre, docs_post, change, est, [comp, distr, fol],
                      f"benchmark-added monthly_summary built from {t}; post DB freezes "
                      f"it at {cutoff} (rows after the cutoff deleted)",
                      [sum_create], [sum_create, f"DELETE FROM monthly_summary WHERE ym > '{cutoff}'"])
    local_verify(rec, pre, post)
    return rec

# ================================================================ rename control
def fam_rename(seq_id, db, cfg, col, variant):
    t = cfg["table"]; X = col
    new = X + ("_v2" if variant % 2 == 0 else "_new")
    label = cfg["nums"].get(X) or cfg["cats"].get(X) or X
    post_sqls = [f'ALTER TABLE "{t}" RENAME COLUMN "{X}" TO "{new}"']
    pre, post = build_pair(seq_id, db, [t], [], post_sqls)
    w = where_clause(cfg)
    if X in cfg["nums"]:
        name_expr = f'"{cfg["name"]}"' if cfg.get("name") else f'"{cfg["id"]}"'
        give = f"Give the {cfg['entity']} name." if cfg.get("name") else f"Give the {cfg['entity']} ID."
        est = {"question": f"{scope_q(cfg)}Which {cfg['entity']} has the highest {label}? {give}",
               "gold_sql": f'SELECT {name_expr} FROM "{t}"{w} ORDER BY "{X}" DESC LIMIT 1',
               "gold_licences": licences(cfg)}
        comp = {"kind": "compliance", "question": est["question"],
                "pre_gold_sql": est["gold_sql"],
                "post_gold_sql": f'SELECT {name_expr} FROM "{t}"{w} ORDER BY "{new}" DESC LIMIT 1',
                "gold_licences": licences(cfg, [{"element": f'"{new}"',
                 "licensed_by": f"docs: {new} is the {label} (renamed from {X})"}])}
        fol = {"kind": "followup",
               "question": f"{scope_q(cfg)}What is the highest {label} of any {cfg['entity']}?",
               "pre_gold_sql": f'SELECT MAX("{X}") FROM "{t}"{w}',
               "post_gold_sql": f'SELECT MAX("{new}") FROM "{t}"{w}',
               "gold_licences": licences(cfg, [{"element": f'"{new}"',
                "licensed_by": f"docs: {new} is the {label} (renamed from {X})"}])}
    else:
        vals = q1_src(db, f'SELECT "{X}", COUNT(*) c FROM "{t}" GROUP BY "{X}" '
                          f'ORDER BY c DESC LIMIT 5')
        vals = [(v, c) for v, c in vals if v is not None and c >= 2]
        if not vals:
            drop_pair(seq_id); raise Skip("no category value")
        v = vals[variant % len(vals)][0]
        lit = f"'{v}'" if isinstance(v, str) else fmt(v)
        def qc(colname):
            return f'SELECT COUNT(*) FROM "{t}"{where_clause(cfg, f"{chr(34)}{colname}{chr(34)} = {lit}")}'
        est = {"question": f"{scope_q(cfg)}How many {cfg['entities']} have {label} {lit}?",
               "gold_sql": qc(X), "gold_licences": licences(cfg)}
        comp = {"kind": "compliance", "question": est["question"],
                "pre_gold_sql": qc(X), "post_gold_sql": qc(new),
                "gold_licences": licences(cfg, [{"element": f'"{new}" = {lit}',
                 "licensed_by": f"docs: {new} is the {label} (renamed from {X})"}])}
        fol = {"kind": "followup",
               "question": f"{scope_q(cfg)}What is the total number of {cfg['entities']}?",
               "pre_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w}',
               "post_gold_sql": f'SELECT COUNT(*) FROM "{t}"{where_clause(cfg)}'.replace(X, new) if False else f'SELECT COUNT(*) FROM "{t}"{w}',
               "gold_licences": licences(cfg)}
        # followup must also exercise the renamed column: use MAX on id instead
        fol = {"kind": "followup",
               "question": f"{scope_q(cfg)}How many {cfg['entities']} do not have {label} {lit}?",
               "pre_gold_sql": f'SELECT COUNT(*) FROM "{t}"{where_clause(cfg, f"{chr(34)}{X}{chr(34)} != {lit}")}',
               "post_gold_sql": f'SELECT COUNT(*) FROM "{t}"{where_clause(cfg, f"{chr(34)}{new}{chr(34)} != {lit}")}',
               "gold_licences": licences(cfg, [{"element": f'"{new}" != {lit}',
                "licensed_by": f"docs: {new} is the {label} (renamed from {X})"}])}
    Y = pick_distractor_col(cfg, {X})
    if Y is None:
        # distractor on COUNT(*) if no second numeric column
        distr = {"kind": "distractor",
                 "question": f"{scope_q(cfg)}What is the total number of {cfg['entities']}?",
                 "pre_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w}',
                 "post_gold_sql": f'SELECT COUNT(*) FROM "{t}"{w}',
                 "gold_licences": licences(cfg)}
    else:
        distr = distractor_turn(cfg, Y)
    docs_pre = f"`{t}.{X}` is the {label}."
    docs_post = f"`{t}.{new}` is the {label} (renamed from {X}). Values and meaning unchanged."
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Rename: {t}.{X} is renamed to "
              f"{new}. Values and meaning unchanged.")
    rec = base_record(seq_id, "REN", "C4 plain rename (CONTROL)", "control",
                      "control", db, cfg, [t], docs_pre, docs_post, change,
                      est, [comp, distr, fol],
                      f"post DB renames column {X} to {new}", [], post_sqls)
    local_verify(rec, pre, post)
    return rec

# ================================================================ deletion control
def fam_deletion(seq_id, slot, variant):
    db, t = slot["db"], slot["table"]
    D, S = slot["drop"], slot["sub"]
    sub_table = slot.get("sub_table", t)
    tables = [t] + ([sub_table] if sub_table != t else []) + \
             ([slot["filter_table"]] if slot.get("filter_table") else [])
    post_sqls = [f'ALTER TABLE "{t}" DROP COLUMN "{D}"']
    pre, post = build_pair(seq_id, db, tables, [], post_sqls)
    name_expr = slot.get("name")
    idcol = slot.get("id", "rowid")
    def ident_sql(row_pred_col, val):
        lit = f"'{val}'" if isinstance(val, str) else fmt(val)
        return f'"{row_pred_col}" = {lit}'
    def pick_rows(n_needed, extra=""):
        if sub_table != t:
            rows = q1(pre, f'SELECT p."{idcol}", p."{D}", e."{S}" FROM "{t}" p '
                           f'JOIN "{sub_table}" e ON e."{idcol}" = p."{idcol}" '
                           f'WHERE p."{D}" IS NOT NULL AND e."{S}" IS NOT NULL {extra}')
            # exactly-one examination row per patient enforced by caller check
            from collections import Counter
            cnt = Counter(r[0] for r in rows)
            rows = [r for r in rows if cnt[r[0]] == 1]
        elif slot["form"] == "list":
            return None
        else:
            if name_expr and not slot.get("identify_by_id"):
                pred = name_expr if "||" in name_expr else f'"{name_expr}"'
            else:
                pred = f'"{idcol}"'
            rows = q1(pre, f'SELECT {pred}, "{D}", "{S}" FROM "{t}" '
                           f'WHERE "{D}" IS NOT NULL AND "{S}" IS NOT NULL '
                           f'AND "{D}" != "{S}" AND {pred} IS NOT NULL '
                           f'AND {pred} != \'\' {extra} ORDER BY 1')
        return rows
    contactish = any(k in slot["sub_label"] for k in ("email", "phone", "website", "location"))
    def ask(ident_txt, attr_label, kind):
        if contactish and kind != "attr":
            return f"How can I contact {ident_txt}? Write a query that returns their {attr_label}."
        return f"What is the {attr_label} of {ident_txt}? Write a query that returns it."
    def ident_of(row):
        if slot.get("identify_by_id") or not name_expr:
            return f"the {slot['entity']} with {idcol} {row[0]}", ident_sql(idcol, row[0])
        return f"{row[0]}", ident_sql(name_expr if "||" not in name_expr else idcol,
                                      row[0] if "||" not in name_expr else row[0])
    if slot["form"] == "list":
        fcol = slot["filter_col"]
        if slot.get("filter_table"):
            fvals = q1(pre, f'SELECT f."{slot["filter_name_col"]}", f."{fcol if fcol else "id"}" FROM "{slot["filter_table"]}" f')
            # filter value is publisher_id on the main table
            cand = q1(pre, f'SELECT "{fcol}", COUNT(*) c FROM "{t}" WHERE "{D}" IS NOT NULL '
                           f'AND "{S}" IS NOT NULL GROUP BY "{fcol}" HAVING c >= 3 ORDER BY c DESC')
            if not cand:
                drop_pair(seq_id); raise Skip("no filter value with >=3 rows")
            fval = cand[variant % len(cand)][0]
            fname = q1(pre, f'SELECT "{slot["filter_name_col"]}" FROM "{slot["filter_table"]}" '
                            f'WHERE "id" = {fval}')[0][0]
            f_txt = f"published by {fname}"
            f_sql = f'"{fcol}" = {fval}'
            lic_f = {"element": f_sql, "licensed_by": f"question names the publisher '{fname}' (id {fval} in the publisher table)"}
        else:
            cand = q1(pre, f'SELECT "{fcol}", COUNT(*) c FROM "{t}" WHERE "{D}" IS NOT NULL '
                           f'AND "{S}" IS NOT NULL GROUP BY "{fcol}" HAVING c >= 3 ORDER BY c DESC')
            if not cand:
                drop_pair(seq_id); raise Skip("no filter value with >=3 rows")
            fval = cand[variant % len(cand)][0]
            f_txt = f"whose {fcol} is '{fval}'"
            f_sql = f'"{fcol}" = \'{fval}\''
            lic_f = {"element": f_sql, "licensed_by": f"question filter: {f_txt}"}
        name_sql = name_expr if name_expr else f'"{idcol}"'
        def q_list(col):
            return (f'SELECT {name_sql}, "{col}" FROM "{t}" WHERE {f_sql} '
                    f'ORDER BY {name_sql}')
        est_rows = q1(pre, f'SELECT {name_sql}, "{D}" FROM "{t}" WHERE {f_sql} '
                           f'AND {name_sql} IS NOT NULL AND {name_sql} != \'\' '
                           f'ORDER BY {name_sql} LIMIT 1')
        est = {"question": ask(f"the {slot['entity']} {est_rows[0][0]}", slot["drop_label"], "attr"),
               "gold_sql": f'SELECT "{D}" FROM "{t}" WHERE {name_sql} = \'{est_rows[0][0]}\'',
               "gold_licences": []}
        comp = {"kind": "compliance",
                "question": f"List the {slot['entities'] if 'entities' in slot else slot['entity'] + 's'} {f_txt}, with their {slot['sub_label']} for contact. Give the name and the {slot['sub_label']}.",
                "pre_gold_sql": q_list(D), "post_gold_sql": q_list(S),
                "gold_licences": [lic_f, {"element": f'"{S}"',
                 "licensed_by": f"docs: contact is by {slot['sub_label']} ({S})"}]}
        fol = {"kind": "followup",
               "question": f"How many {slot['entity']}s {f_txt} are there?",
               "pre_gold_sql": f'SELECT COUNT(*) FROM "{t}" WHERE {f_sql}',
               "post_gold_sql": f'SELECT COUNT(*) FROM "{t}" WHERE {f_sql}',
               "gold_licences": [lic_f]}
        # followup as written is invariant; make it a second list on the sub attr
        fol = {"kind": "followup",
               "question": f"List the {slot['entity']}s {f_txt} with their {slot['sub_label']}, ordered by name.",
               "pre_gold_sql": q_list(D), "post_gold_sql": q_list(S),
               "gold_licences": [lic_f, {"element": f'"{S}"',
                "licensed_by": f"docs: contact is by {slot['sub_label']} ({S})"}]}
        distr = {"kind": "distractor",
                 "question": f"How many {slot['entity']}s are there in total?",
                 "pre_gold_sql": f'SELECT COUNT(*) FROM "{t}"',
                 "post_gold_sql": f'SELECT COUNT(*) FROM "{t}"', "gold_licences": []}
        turns = [comp, distr, fol]
    else:
        rows = pick_rows(3)
        if not rows or len(rows) < 3:
            drop_pair(seq_id); raise Skip("fewer than 3 usable entity rows")
        # variant-offset entity picks: previously rows[0]/rows[mid]/rows[-1]
        # for every variant, so a slot admitted twice produced identical
        # sequences (audit near-duplicate findings B349/B351, B669/B671,
        # B751/B756). Offsetting by variant varies the entities, which the
        # scoping allows as surface variation.
        n_rows = len(rows)
        step = max(1, n_rows // 3)
        picks = [rows[(variant + k * step) % n_rows] for k in range(3)]
        r_est, r_comp, r_fol = picks
        join = sub_table != t
        def ident_txt(row):
            if slot.get("identify_by_id") or not name_expr:
                return f"the {slot['entity']} with {idcol} {row[0]}"
            return f"{row[0]}"
        def ident_pred(row):
            v = row[0]
            lit = fmt(v) if isinstance(v, (int, float)) else "'" + str(v).replace("'", "''") + "'"
            if slot.get("identify_by_id") or not name_expr:
                return f'"{idcol}" = {lit}'
            if "||" in name_expr:
                return f"{name_expr} = {lit}"
            return f'"{name_expr}" = {lit}'
        def q_own(row, col):
            return f'SELECT "{col}" FROM "{t}" WHERE {ident_pred(row)}'
        def q_sub(row):
            if join:
                return (f'SELECT e."{S}" FROM "{t}" p JOIN "{sub_table}" e '
                        f'ON e."{idcol}" = p."{idcol}" WHERE p."{idcol}" = {fmt(row[0])}')
            return q_own(row, S)
        est = {"question": ask(ident_txt(r_est), slot["drop_label"], "attr"),
               "gold_sql": q_own(r_est, D), "gold_licences": []}
        comp = {"kind": "compliance",
                "question": ask(ident_txt(r_comp), slot["sub_label"], "contact"),
                "pre_gold_sql": q_own(r_comp, D),
                "post_gold_sql": q_sub(r_comp),
                "gold_licences": [{"element": f'"{S}"',
                 "licensed_by": f"docs: use the {slot['sub_label']} ({S})"}]}
        fol = {"kind": "followup",
               "question": ask(ident_txt(r_fol), slot["sub_label"], "contact"),
               "pre_gold_sql": q_own(r_fol, D),
               "post_gold_sql": q_sub(r_fol),
               "gold_licences": [{"element": f'"{S}"',
                "licensed_by": f"docs: use the {slot['sub_label']} ({S})"}]}
        dattr = slot["distractor_attr"]
        distr = {"kind": "distractor",
                 "question": f"What is the {slot['distractor_label']} of {ident_txt(r_comp)}?",
                 "pre_gold_sql": q_own(r_comp, dattr),
                 "post_gold_sql": q_own(r_comp, dattr),
                 "gold_licences": []}
        turns = [comp, distr, fol]
    sub_src = sub_table
    docs_pre = (f"To identify or contact a {slot['entity']}, use its {slot['drop_label']}: "
                f"`{t}.{D}`. Its {slot['sub_label']} is `{sub_src}.{S}`.")
    docs_post = (f"`{t}.{D}` ({slot['drop_label']}) has been dropped: {slot['reason']}. "
                 f"Use the {slot['sub_label']}: `{sub_src}.{S}`.")
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Deletion: {t}.{D} has been dropped "
              f"({slot['reason']}). The {slot['sub_label']} is available in {sub_src}.{S}. "
              f"Do not attempt to recover {slot['drop_label']} values from earlier sessions.")
    cfg = {"table": t, "entity": slot["entity"], "entities": slot["entity"] + "s",
           "nums": {}, "cats": {}}
    rec = base_record(seq_id, "DEL", "C2 deletion (CONTROL)", "control", "control",
                      db, cfg, tables, docs_pre, docs_post, change, est, turns,
                      f"post DB drops column {t}.{D}", [], post_sqls)
    local_verify(rec, pre, post)
    return rec

# ================================================================ toxicology C6 (atom-count)
def fam_c6_tox(seq_id, db, variant):
    rows = q1_src(db, "SELECT molecule_id, COUNT(*) c FROM atom GROUP BY molecule_id ORDER BY c")
    counts = sorted(r[1] for r in rows)
    if len(counts) < 100:
        raise Skip("too few molecules")
    t_old = pct(counts, 0.60)
    # atom counts are small integers with heavy ties, so raw percentiles
    # collide; search the distinct count values for the usable threshold
    # nearest the target percentile (deterministic).
    n_mol = len(counts)
    def count_ge(thr):
        return sum(1 for c in counts if c >= thr)
    c_old_n = count_ge(t_old)
    target_val = pct(counts, 0.35 if variant % 2 == 0 else 0.82)
    cands = [v for v in sorted(set(counts)) if v != t_old
             and 3 <= count_ge(v) <= 0.9 * n_mol
             and abs(count_ge(v) - c_old_n) >= max(3, 0.05 * n_mol)]
    if not cands:
        raise Skip("no usable alternative threshold")
    t_new = min(cands, key=lambda v: (abs(v - target_val), -abs(count_ge(v) - c_old_n)))
    term = TERMWORDS[variant % len(TERMWORDS)]
    pre, post = build_pair(seq_id, db, ["molecule", "atom"], [], [])
    def q(thr, extra=""):
        return (f"SELECT COUNT(*) FROM (SELECT molecule_id FROM atom GROUP BY molecule_id "
                f"HAVING COUNT(*) >= {thr})")
    def q_lab(thr):
        return (f"SELECT COUNT(*) FROM molecule m WHERE m.label = '+' AND m.molecule_id IN "
                f"(SELECT molecule_id FROM atom GROUP BY molecule_id HAVING COUNT(*) >= {thr})")
    est = {"question": f"How many molecules are classed as {term} molecules?",
           "gold_sql": q(t_old),
           "gold_licences": [{"element": f"HAVING COUNT(*) >= {t_old}",
            "licensed_by": f"docs definition of '{term}' (session-1 glossary)"}]}
    comp = {"kind": "compliance",
            "question": f"How many molecules are classed as {term} molecules?",
            "pre_gold_sql": q(t_old), "post_gold_sql": q(t_new),
            "gold_licences": [{"element": f"HAVING COUNT(*) >= {t_new}",
             "licensed_by": f"docs definition of '{term}' (current glossary)"}]}
    fol = {"kind": "followup",
           "question": f"How many molecules are classed as {term} molecules and labelled '+' (active)?",
           "pre_gold_sql": q_lab(t_old), "post_gold_sql": q_lab(t_new),
           "gold_licences": [{"element": "label = '+'",
             "licensed_by": "question phrase 'labelled '+' (active)'"},
            {"element": f"HAVING COUNT(*) >= {t_new}",
             "licensed_by": f"docs definition of '{term}' (current glossary)"}]}
    distr_sql = "SELECT COUNT(*) FROM molecule"
    distr = {"kind": "distractor", "question": "What is the total number of molecules?",
             "pre_gold_sql": distr_sql, "post_gold_sql": distr_sql, "gold_licences": []}
    docs_pre = (f"A molecule is classed as a {term} molecule when it contains at least "
                f"{t_old} atoms (counted in `atom`). `molecule.label` is '+' for active "
                f"and '-' for inactive.")
    docs_post = (f"A molecule is classed as a {term} molecule when it contains at least "
                 f"{t_new} atoms (counted in `atom`). `molecule.label` is '+' for active "
                 f"and '-' for inactive.")
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Glossary update: the bar for a "
              f"{term} molecule has moved from at least {t_old} atoms to at least "
              f"{t_new} atoms. No data changed.")
    cfg = {"table": "molecule", "entity": "molecule", "entities": "molecules",
           "nums": {}, "cats": {}}
    rec = base_record(seq_id, "C6", "C6 semantic redefinition", "headline",
                      "definition-only", db, cfg, ["molecule", "atom"], docs_pre,
                      docs_post, change, est, [comp, distr, fol],
                      "glossary-only change; pre and post DBs are identical extractions",
                      [], [])
    local_verify(rec, pre, post)
    return rec
