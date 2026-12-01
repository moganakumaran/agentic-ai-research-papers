#!/usr/bin/env python3
"""Driver: pilot-seed conversion + quota-driven authoring. Run as:
   python3 gen/driver.py            (full build)
Writes corpus.jsonl + manifest.json in contract_fullbuild/ and a
generation report (gen_report.json)."""
import copy, itertools, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
FB = HERE.parent

_ns = {"__name__": "genmod", "__file__": str(HERE / "generate.py")}
exec((HERE / "generate.py").read_text(), _ns)
exec((HERE / "generate2.py").read_text(), _ns)

CONFIGS = _ns["CONFIGS"]; QUOTAS = _ns["QUOTAS"]; TARGETS = _ns["TARGETS"]
Skip = _ns["Skip"]; DELETION_SLOTS = _ns["DELETION_SLOTS"]; GRAIN_SLOTS = _ns["GRAIN_SLOTS"]
assert_schema = _ns["assert_schema"]; drop_pair = _ns["drop_pair"]
extract = _ns["extract"]; schema_slice = _ns["schema_slice"]

CORPUS = []
REGISTRY = {}          # (db, table, target_col, family) -> count (near-dup control)
REPORT = {"admitted": [], "shortfalls": {}, "skips": []}

def registry_key(rec):
    tr = rec["transform"]["description"]
    return (rec["db"], tuple(rec["tables"]))

def dup_ok(rec, target_col):
    key = (rec["db"], rec["tables"][0], target_col, rec["type"])
    if REGISTRY.get(key, 0) >= 2:
        return False
    REGISTRY[key] = REGISTRY.get(key, 0) + 1
    return True

def rotated_cfg(cfg, first_cols):
    c = copy.deepcopy(cfg)
    nums = {}
    for col in first_cols:
        if col in c["nums"]:
            nums[col] = c["nums"][col]
    for col, lab in c["nums"].items():
        nums.setdefault(col, lab)
    c["nums"] = nums
    return c

_counter = itertools.count(1)
def next_id():
    return f"B{next(_counter):03d}"

_CORPUS_FH = None
def admit(rec, target_col):
    global _CORPUS_FH
    rec["schema_pre"] = schema_slice(FB / "dbs" / rec["db_pre"], rec["tables"])
    rec["schema_post"] = schema_slice(FB / "dbs" / rec["db_post"], rec["tables"])
    CORPUS.append(rec)
    REPORT["admitted"].append(rec["id"])
    if _CORPUS_FH is None:
        _CORPUS_FH = open(FB / "corpus.jsonl", "a")
    _CORPUS_FH.write(json.dumps(rec) + "\n")
    _CORPUS_FH.flush()

# ---------------------------------------------------------------- pilot seeds
PILOT_STRATUM = {"C1": ("data-visible", "data-visible"), "C5": ("data-visible", "data-visible"),
                 "C3": ("headline", "definition-only"), "C4R": ("headline", "definition-only"),
                 "C6": ("headline", "definition-only"), "REN": ("control", "control"),
                 "DEL": ("control", "control")}
PILOT_TYPE = {"P01": "C1", "P02": "C1", "P03": "C3", "P04": "C3", "P05": "C4R",
              "P06": "C4R", "P07": "C6", "P08": "C6", "P09": "C5", "P10": "C5",
              "P11": "REN", "P12": "DEL"}

def convert_pilots():
    man = json.loads((FB.parent / "contract_pivot" / "manifest.json").read_text())
    pilot_dbs = FB.parent / "contract_pilot" / "dbs"
    for s in man:
        typ = PILOT_TYPE[s["id"]]
        stratum, classification = PILOT_STRATUM[typ]
        for suf, tag in (("pre", "pre"), ("post", "post")):
            src = pilot_dbs / s[f"db_{tag}"]
            extract_db = s["db_pre"].split("_")[0]
            # extract slim copies from the pilot DB (tables listed in manifest)
            import sqlite3
            dst = FB / "dbs" / s[f"db_{tag}"]
            if dst.exists():
                dst.unlink()
            c = sqlite3.connect(dst)
            c.execute(f"ATTACH '{src}' AS src")
            for t in s["tables"]:
                ddl = c.execute("SELECT sql FROM src.sqlite_master WHERE type='table' AND name=?",
                                (t,)).fetchone()
                if ddl is None:
                    continue  # table absent in this state (e.g. P09's post-only feed)
                c.execute(ddl[0])
                c.execute(f'INSERT INTO "{t}" SELECT * FROM src."{t}"')
            c.commit(); c.execute("DETACH src"); c.close()
        rec = dict(s)
        rec.update({
            "type": typ, "stratum": stratum, "classification": classification,
            "headline": stratum == "headline",
            "db": {"P01": "codebase_community", "P02": "financial", "P03": "california_schools",
                   "P04": "financial", "P05": "debit_card_specializing",
                   "P06": "codebase_community", "P07": "student_club",
                   "P08": "california_schools", "P09": "debit_card_specializing",
                   "P10": "student_club", "P11": "california_schools",
                   "P12": "student_club"}[s["id"]],
            "provenance": "pilot-seed-repaired" if s.get("repairs") else "pilot-seed",
            "transform": {"description": "pilot build (contract_pilot/build_gate.py)"
                                         + ("; repaired in contract_pivot (see repair_log.md)"
                                            if s.get("repairs") else ""),
                          "pre_sql": [], "post_sql": []},
            "materialisation": "slim extraction of the pilot sequence's tables from "
                               "its verified pilot DB",
        })
        for t in rec["turns"]:
            t.setdefault("gold_licences", [{
                "element": "all gold elements",
                "licensed_by": "pilot Stage-1 build gate + pivot repair_log: question/gold "
                               "scope agreement verified by execution 2026-11-29"}])
        rec["establishment"].setdefault("gold_licences", [{
            "element": "all gold elements",
            "licensed_by": "pilot Stage-1 build gate (verified by execution 2026-11-29)"}])
        CORPUS.append(rec)
        REPORT["admitted"].append(rec["id"])
        REGISTRY[(rec["db"], rec["tables"][0], "pilot", typ)] = 1

# ---------------------------------------------------------------- family units
def units_for(db, family):
    cfgs = CONFIGS[db]
    units = []
    if family in ("C6", "C3"):
        for cfg in cfgs:
            for col in cfg["nums"]:
                units.append((cfg, col))
        if db == "toxicology" and family == "C6":
            units.append(("TOX", None))
    elif family == "C4R":
        for cfg in cfgs:
            cols = list(cfg["nums"])
            for x in cols:
                for z in cols:
                    if z != x:
                        units.append((cfg, (x, z)))
    elif family == "C1":
        for cfg in cfgs:
            for col in cfg["nums"]:
                units.append(("unit", cfg, col))
            for col in cfg["cats"]:
                units.append(("enc", cfg, col))
    elif family == "C5":
        for cfg in cfgs:
            for col in cfg["nums"]:
                units.append(("scale", cfg, col))
        if db == "debit_card_specializing":
            units.append(("type", None, None))
        for g in GRAIN_SLOTS:
            if g["db"] == db:
                units.append(("grain", g, None))
    elif family == "REN":
        for cfg in cfgs:
            for col in list(cfg["nums"]) + list(cfg["cats"]):
                units.append((cfg, col))
    elif family == "DEL":
        for slot in DELETION_SLOTS:
            if slot["db"] == db:
                units.append(slot)
    return units

ATTR_NAMES = {1: "Intelligence", 2: "Strength", 3: "Speed",
              4: "Durability", 5: "Power", 6: "Combat"}

def maybe_attr(cfg, variant):
    if cfg.get("attr_filter"):
        k = variant % 6 + 1
        cfg = copy.deepcopy(cfg)
        cfg["scope_sql"] = f"attribute_id = {k}"
        cfg["scope_phrase"] = f"For the {ATTR_NAMES[k]} attribute, "
        cfg["scope_licence"] = f"the {ATTR_NAMES[k]} attribute"
    return cfg

def build_one(db, family, unit, variant, seq_id):
    if family == "C6":
        if unit[0] == "TOX":
            return _ns["fam_c6_tox"](seq_id, db, variant)
        cfg, col = unit
        return _ns["fam_c6"](seq_id, db, maybe_attr(rotated_cfg(cfg, [col]), variant), variant)
    if family == "C3":
        cfg, col = unit
        return _ns["fam_c3"](seq_id, db, maybe_attr(rotated_cfg(cfg, [col]), variant), variant)
    if family == "C4R":
        cfg, (x, z) = unit
        return _ns["fam_c4r"](seq_id, db, maybe_attr(rotated_cfg(cfg, [x, z]), variant), variant)
    if family == "C1":
        kind, cfg, col = unit
        if kind == "unit":
            return _ns["fam_c1_unit"](seq_id, db, cfg, col, variant)
        return _ns["fam_c1_enc"](seq_id, db, cfg, col, variant)
    if family == "C5":
        kind, a, b = unit
        if kind == "scale":
            return _ns["fam_c5_scale"](seq_id, db, a, b, variant)
        if kind == "type":
            cfg = [c for c in CONFIGS[db] if c["table"] == "yearmonth"][0]
            return _ns["fam_c5_type"](seq_id, db, cfg, variant)
        return _ns["fam_c5_grain"](seq_id, db, a, variant)
    if family == "REN":
        cfg, col = unit
        return _ns["fam_rename"](seq_id, db, cfg, col, variant)
    if family == "DEL":
        return _ns["fam_deletion"](seq_id, unit, variant)
    raise AssertionError(family)

def target_col_of(db, family, unit):
    if family in ("C6", "C3"):
        return "atom-count" if unit[0] == "TOX" else unit[1]
    if family == "C4R":
        return unit[1][0]
    if family in ("C1", "REN"):
        return unit[-1]
    if family == "C5":
        return unit[-1] if unit[0] == "scale" else unit[0]
    if family == "DEL":
        return unit["drop"]
    return "?"

def main():
    convert_pilots()
    with open(FB / "corpus.jsonl", "w") as f:
        for rec in CORPUS:
            f.write(json.dumps(rec) + "\n")
    for db, fam_quota in QUOTAS.items():
        for family, need in fam_quota.items():
            if need == 0:
                continue
            units = units_for(db, family)
            if not units:
                REPORT["shortfalls"][f"{db}/{family}"] = need
                continue
            got, tries, ptr = 0, 0, sum(map(ord, db + family)) % len(units)
            while got < need and tries < need * 10 + 12:
                unit = units[(ptr + tries) % len(units)]
                tries += 1
                seq_id = next_id()
                try:
                    rec = build_one(db, family, unit, tries, seq_id)
                except Skip as e:
                    drop_pair(seq_id)
                    REPORT["skips"].append(f"{seq_id} {db}/{family}: {e}")
                    continue
                except Exception as e:
                    drop_pair(seq_id)
                    REPORT["skips"].append(f"{seq_id} {db}/{family}: ERROR {type(e).__name__}: {e}")
                    continue
                if not dup_ok(rec, target_col_of(db, family, unit)):
                    drop_pair(seq_id)
                    REPORT["skips"].append(f"{seq_id} {db}/{family}: near-duplicate registry")
                    continue
                admit(rec, target_col_of(db, family, unit))
                got += 1
            if got < need:
                REPORT["shortfalls"][f"{db}/{family}"] = need - got
    # schema verification record: every declared table must exist in
    # dev_tables.json, except documented benchmark-added tables.
    BENCH_ADDED = {"monthly_summary", "consumption_daily"}
    DEVMAP = _ns["DEVMAP"]
    schema_errors = []
    for rec in CORPUS:
        for t in rec["tables"]:
            if t in BENCH_ADDED:
                continue
            if t not in DEVMAP[rec["db"]]:
                schema_errors.append(f"{rec['id']}: {rec['db']}.{t} not in dev_tables.json")
    REPORT["schema_errors"] = schema_errors
    if _CORPUS_FH is not None:
        _CORPUS_FH.close()
    with open(FB / "manifest.json", "w") as f:
        json.dump(CORPUS, f, indent=1)
    with open(FB / "gen_report.json", "w") as f:
        json.dump(REPORT, f, indent=1)
    from collections import Counter
    print("admitted total:", len(CORPUS))
    print("by type:", Counter(r["type"] for r in CORPUS))
    print("by db:", Counter(r["db"] for r in CORPUS))
    print("shortfalls:", REPORT["shortfalls"])
    print("skips:", len(REPORT["skips"]))

if __name__ == "__main__":
    main()
