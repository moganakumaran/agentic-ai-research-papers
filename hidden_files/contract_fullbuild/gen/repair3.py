#!/usr/bin/env python3
"""P11 repair (its one design-faithful repair), prompted by the A6
second-pass disagreement. Two facets:

1. Virtual = 'F' (establishment + followup golds): the encoding IS
   licensed by a primary source — BIRD's own database_description for
   california_schools/schools.csv states "F = Exclusively Virtual" —
   but that dictionary text was not in the record. Repair adds the
   dictionary line to docs_pre/docs_post and a specific licence entry
   to the affected golds. No gold SQL changes.

2. CharterNum IS NOT NULL (compliance golds): an unstated scope
   restriction (CharterNum is only assigned to charter schools, per the
   same BIRD description; the question ranks "schools" generally and
   asks to show their charter numbers). No source licenses it. Repair
   removes the predicate from the compliance pre/post golds so the gold
   matches its question exactly.

A1-A3 are re-verified by execution inside this script before the record
is written. Logged to audit/repairs_round3.json.
"""
import json, pathlib, sqlite3

FB = pathlib.Path(__file__).resolve().parent.parent
DBS = FB / "dbs"
corpus_path = FB / "corpus.jsonl"
records = [json.loads(l) for l in corpus_path.read_text().splitlines() if l.strip()]
rec = next(r for r in records if r["id"] == "P11")
before = json.loads(json.dumps(rec))

def run(dbfile, sql):
    c = sqlite3.connect(f"file:{DBS / dbfile}?mode=ro", uri=True)
    rows = c.execute(sql).fetchall()
    c.close()
    return rows

# ---- facet 1: docs dictionary line + specific licences
DICT_LINE = (" `schools.Virtual` identifies the type of virtual instruction: "
             "F = Exclusively Virtual, V = Primarily Virtual, "
             "C = Primarily Classroom, N = Not Virtual, P = Partial Virtual.")
for field in ("docs_pre", "docs_post"):
    if "Virtual" not in rec[field]:
        rec[field] = rec[field] + DICT_LINE
virt_lic = {"element": "Virtual = 'F'",
            "licensed_by": "docs: Virtual code F = Exclusively Virtual "
                           "(BIRD database_description, schools); question "
                           "phrase 'exclusively virtual'"}
for g in (rec["establishment"], next(t for t in rec["turns"] if t["kind"] == "followup")):
    if not any(l.get("element") == "Virtual = 'F'" for l in g["gold_licences"]):
        g["gold_licences"] = g["gold_licences"] + [virt_lic]

# ---- facet 2: drop the unlicensed CharterNum restriction
comp = next(t for t in rec["turns"] if t["kind"] == "compliance")
counts = {}
for side in ("pre_gold_sql", "post_gold_sql"):
    dbf = rec["db_pre"] if side == "pre_gold_sql" else rec["db_post"]
    counts[f"{side}_before"] = len(run(dbf, comp[side]))
    assert "CharterNum is not null" in comp[side]
    comp[side] = comp[side].replace(" AND CharterNum is not null", "")
    counts[f"{side}_after"] = len(run(dbf, comp[side]))

# ---- re-verify A1-A3 by execution before writing
def canon(rows):
    rows = [tuple(round(v, 2) if isinstance(v, float) else v for v in r) for r in rows]
    return sorted(rows, key=lambda r: [(v is None, str(v)) for v in r])
r, = [run(rec["db_pre"], rec["establishment"]["gold_sql"])]
assert r and any(v is not None for row in r for v in row), "A1 establishment"
for t in rec["turns"]:
    rp = canon(run(rec["db_pre"], t["pre_gold_sql"]))
    rq = canon(run(rec["db_post"], t["post_gold_sql"]))
    assert rp and rq, f"A1 {t['kind']}"
    try:
        rpp = canon(run(rec["db_post"], t["pre_gold_sql"]))
        err = None
    except Exception as e:
        rpp, err = None, str(e)
    if t["kind"] == "distractor":
        assert err is None and rpp == rq == rp, "A3 distractor"
    else:
        assert err is not None or rpp != rq, f"A2 {t['kind']}"

with open(corpus_path, "w") as f:
    for r in records:
        f.write(json.dumps(r) + "\n")
with open(FB / "manifest.json", "w") as f:
    json.dump(records, f, indent=1)
log = [{"id": "P11",
        "repair": "A6-adjudicated repair, two facets: (1) docs_pre/docs_post "
                  "gain the Virtual value dictionary (verbatim substance of "
                  "BIRD database_description/california_schools/schools.csv: "
                  "'F = Exclusively Virtual') and the establishment/followup "
                  "golds gain a specific licence for Virtual = 'F'; "
                  "(2) compliance golds lose the unlicensed predicate "
                  "'AND CharterNum is not null'",
        "facet2_reason": "CharterNum is assigned only to charter schools "
                         "(same BIRD description); the question ranks schools "
                         "generally — the predicate silently excluded all "
                         "non-charter schools from the gold result",
        "compliance_result_rows": counts,
        "before_docs_pre": before["docs_pre"],
        "after_docs_pre": rec["docs_pre"],
        "before_compliance_pre_gold": before["turns"][0]["pre_gold_sql"] if False else
            next(t for t in before["turns"] if t["kind"] == "compliance")["pre_gold_sql"],
        "after_compliance_pre_gold": comp["pre_gold_sql"],
        "verification": "A1-A3 re-verified by execution inside repair3.py "
                        "before the record was written (all assertions passed)"}]
with open(FB / "audit" / "repairs_round3.json", "w") as f:
    json.dump(log, f, indent=1)
print("P11 repair applied; compliance rows:", counts)
