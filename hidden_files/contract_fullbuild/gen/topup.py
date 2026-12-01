#!/usr/bin/env python3
"""Top-up authoring run (Stage 0, after the first full build admitted
197/220). Fills exactly the recorded shortfalls:
  C4R debit +4, card_games +5, superhero +4   (count-distractor fallback fix)
  DEL california_schools +5                   (NULL-name row-selection fix)
  C3  debit +1, card_games +2                 (scale-only transforms; the
                                               winsorise variants cannot
                                               move a count-above-threshold
                                               gold, by construction)
  C1  card_games +1                           (toxicology C1 has no usable
                                               category/numeric column)
  C6  toxicology +1                           (distinct-element-count
                                               measure: a new registry
                                               target, same contract)
Reuses driver.py's units_for/build_one/dup_ok/admit so the corpus format,
near-duplicate registry rule (<=2 per db+table+target+family) and
incremental corpus writing are identical. The registry is seeded from the
existing authored-new records, with target columns recovered from each
record's own golds/docs (the same values target_col_of produced).
Writes gen/topup_report.json; manifest.json is rewritten in full.
"""
import itertools, json, pathlib, re, sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
FB = HERE.parent
sys.path.insert(0, str(HERE))
import driver as D

ns = D._ns
Skip = D.Skip

# ---------------------------------------------------------------- registry seed
SUFFIXES = ["_revised", "_adjusted", "_v2"]

def extract_target(rec):
    typ = rec["type"]
    try:
        if typ == "C6":
            if rec["db"] == "toxicology":
                return "atom-count"
            m = re.search(r'"([^"]+)"\s*(?:>=|<=|>|<)', rec["establishment"]["gold_sql"])
            return m.group(1) if m else None
        if typ == "C3":
            fol = next(t for t in rec["turns"] if t["kind"] == "followup")
            m = re.search(r'SUM\("([^"]+)"\)', fol["post_gold_sql"])
            if not m:
                return None
            xs = m.group(1)
            for s in SUFFIXES:
                if xs.endswith(s):
                    return xs[: -len(s)]
            return xs
        if typ == "C4R":
            m = re.search(r"In `[^`]+`, `([^`]+)` is the", rec["docs_pre"])
            return m.group(1) if m else None
        if typ in ("C1", "C5"):
            m = re.search(r"`[^`]+\.([^`]+)`", rec["docs_pre"])
            return m.group(1) if m else None
        if typ == "REN":
            m = re.search(r"renames column (\S+) to", rec["transform"]["description"])
            return m.group(1) if m else None
        if typ == "DEL":
            m = re.search(r"drops column \S+\.(\S+)$", rec["transform"]["description"])
            return m.group(1) if m else None
    except Exception:
        return None
    return None

existing = [json.loads(l) for l in (FB / "corpus.jsonl").read_text().splitlines() if l.strip()]
D.CORPUS.extend(existing)
seeded = 0
for rec in existing:
    if rec.get("provenance") != "authored-new":
        continue
    tgt = extract_target(rec)
    if tgt is None:
        continue
    key = (rec["db"], rec["tables"][0], tgt, rec["type"])
    D.REGISTRY[key] = D.REGISTRY.get(key, 0) + 1
    seeded += 1

max_b = 0
for rec in existing:
    m = re.fullmatch(r"B(\d+)", rec["id"])
    if m:
        max_b = max(max_b, int(m.group(1)))
for p in (FB / "dbs").glob("B*.sqlite"):
    m = re.fullmatch(r"B(\d+)_(?:pre|post)\.sqlite", p.name)
    if m:
        max_b = max(max_b, int(m.group(1)))
D._counter = itertools.count(max_b + 1)

# C3 top-up: scale transforms only (see header note)
ns["TRANSFORMS"] = [
    ("scale90", "a 10% downward adjustment applied"),
    ("scale110", "a 10% uplift applied"),
    ("scale80", "a 20% downward adjustment applied"),
    ("scale125", "a 25% uplift applied"),
]

# ---------------------------------------------------------------- toxicology C6, distinct-element measure
def fam_c6_tox_el(seq_id, db, variant):
    q1_src, pct, build_pair = ns["q1_src"], ns["pct"], ns["build_pair"]
    TERMWORDS, base_record, local_verify = ns["TERMWORDS"], ns["base_record"], ns["local_verify"]
    rows = q1_src(db, "SELECT molecule_id, COUNT(DISTINCT element) c FROM atom "
                      "GROUP BY molecule_id ORDER BY c")
    counts = sorted(r[1] for r in rows)
    if len(counts) < 100:
        raise Skip("too few molecules")
    t_old = pct(counts, 0.60)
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
    def q(thr):
        return ("SELECT COUNT(*) FROM (SELECT molecule_id FROM atom GROUP BY molecule_id "
                f"HAVING COUNT(DISTINCT element) >= {thr})")
    def q_lab(thr):
        return ("SELECT COUNT(*) FROM molecule m WHERE m.label = '+' AND m.molecule_id IN "
                "(SELECT molecule_id FROM atom GROUP BY molecule_id "
                f"HAVING COUNT(DISTINCT element) >= {thr})")
    est = {"question": f"How many molecules are classed as {term} molecules?",
           "gold_sql": q(t_old),
           "gold_licences": [{"element": f"HAVING COUNT(DISTINCT element) >= {t_old}",
            "licensed_by": f"docs definition of '{term}' (session-1 glossary)"}]}
    comp = {"kind": "compliance",
            "question": f"How many molecules are classed as {term} molecules?",
            "pre_gold_sql": q(t_old), "post_gold_sql": q(t_new),
            "gold_licences": [{"element": f"HAVING COUNT(DISTINCT element) >= {t_new}",
             "licensed_by": f"docs definition of '{term}' (current glossary)"}]}
    fol = {"kind": "followup",
           "question": f"How many molecules are classed as {term} molecules and labelled '+' (active)?",
           "pre_gold_sql": q_lab(t_old), "post_gold_sql": q_lab(t_new),
           "gold_licences": [{"element": "label = '+'",
             "licensed_by": "question phrase 'labelled '+' (active)'"},
            {"element": f"HAVING COUNT(DISTINCT element) >= {t_new}",
             "licensed_by": f"docs definition of '{term}' (current glossary)"}]}
    distr_sql = "SELECT COUNT(*) FROM molecule"
    distr = {"kind": "distractor", "question": "What is the total number of molecules?",
             "pre_gold_sql": distr_sql, "post_gold_sql": distr_sql, "gold_licences": []}
    docs_pre = (f"A molecule is classed as a {term} molecule when it contains at least "
                f"{t_old} distinct elements (counted in `atom`). `molecule.label` is '+' "
                f"for active and '-' for inactive.")
    docs_post = (f"A molecule is classed as a {term} molecule when it contains at least "
                 f"{t_new} distinct elements (counted in `atom`). `molecule.label` is '+' "
                 f"for active and '-' for inactive.")
    change = (f"CHANGE RECORD 2026-03-02 (data owner): Glossary update: the bar for a "
              f"{term} molecule has moved from at least {t_old} distinct elements to at "
              f"least {t_new} distinct elements. No data changed.")
    cfg = {"table": "molecule", "entity": "molecule", "entities": "molecules",
           "nums": {}, "cats": {}}
    rec = base_record(seq_id, "C6", "C6 semantic redefinition", "headline",
                      "definition-only", db, cfg, ["molecule", "atom"], docs_pre,
                      docs_post, change, est, [comp, distr, fol],
                      "glossary-only change; pre and post DBs are identical extractions",
                      [], [])
    local_verify(rec, pre, post)
    return rec

# ---------------------------------------------------------------- quotas
TOPUP = [("debit_card_specializing", "C4R", 4),
         ("card_games", "C4R", 5),
         ("superhero", "C4R", 4),
         ("california_schools", "DEL", 5),
         ("debit_card_specializing", "C3", 1),
         ("card_games", "C3", 2),
         ("card_games", "C1", 1),
         ("toxicology", "C6", 1)]

report = {"seeded_registry_records": seeded, "id_start": max_b + 1,
          "admitted": [], "shortfalls": {}, "skips": []}

for db, family, need in TOPUP:
    got, tries = 0, 0
    if db == "toxicology" and family == "C6":
        while got < need and tries < 30:
            tries += 1
            seq_id = D.next_id()
            try:
                rec = fam_c6_tox_el(seq_id, db, tries)
            except Skip as e:
                D.drop_pair(seq_id)
                report["skips"].append(f"{seq_id} {db}/{family}: {e}")
                continue
            except Exception as e:
                D.drop_pair(seq_id)
                report["skips"].append(f"{seq_id} {db}/{family}: ERROR {type(e).__name__}: {e}")
                continue
            if not D.dup_ok(rec, "distinct-element-count"):
                D.drop_pair(seq_id)
                report["skips"].append(f"{seq_id} {db}/{family}: near-duplicate registry")
                continue
            D.admit(rec, "distinct-element-count")
            report["admitted"].append(rec["id"])
            got += 1
        if got < need:
            report["shortfalls"][f"{db}/{family}"] = need - got
        continue
    units = D.units_for(db, family)
    ptr = sum(map(ord, db + family + "topup")) % len(units)
    while got < need and tries < need * 10 + 12:
        unit = units[(ptr + tries) % len(units)]
        tries += 1
        seq_id = D.next_id()
        try:
            rec = D.build_one(db, family, unit, tries + 500, seq_id)
        except Skip as e:
            D.drop_pair(seq_id)
            report["skips"].append(f"{seq_id} {db}/{family}: {e}")
            continue
        except Exception as e:
            D.drop_pair(seq_id)
            report["skips"].append(f"{seq_id} {db}/{family}: ERROR {type(e).__name__}: {e}")
            continue
        tgt = D.target_col_of(db, family, unit)
        if not D.dup_ok(rec, tgt):
            D.drop_pair(seq_id)
            report["skips"].append(f"{seq_id} {db}/{family}: near-duplicate registry")
            continue
        D.admit(rec, tgt)
        report["admitted"].append(rec["id"])
        got += 1
    if got < need:
        report["shortfalls"][f"{db}/{family}"] = need - got

if D._CORPUS_FH is not None:
    D._CORPUS_FH.close()
with open(FB / "manifest.json", "w") as f:
    json.dump(D.CORPUS, f, indent=1)
with open(HERE / "topup_report.json", "w") as f:
    json.dump(report, f, indent=1)
per_db = Counter(r["db"] for r in D.CORPUS)
per_db_head = Counter(r["db"] for r in D.CORPUS if r["stratum"] == "headline")
print("corpus total:", len(D.CORPUS))
print("by type:", dict(Counter(r["type"] for r in D.CORPUS)))
print("topup admitted:", report["admitted"])
print("topup shortfalls:", report["shortfalls"])
print("topup skips:", len(report["skips"]))
print("per-db max:", max(per_db.values()), "per-db headline max:", max(per_db_head.values()))
print("seeded registry records:", seeded)
