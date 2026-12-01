#!/usr/bin/env python3
"""Stage 0 audit round 2 repairs: licence-record completions for the
three C1-unit sequences whose scaled (pre-change) compliance gold was
licensed semantically (question states the plain-units threshold;
session-1 docs state the x100/x1000 storage scaling) but whose recorded
licence element named only the plain-units predicate.

Repair: append to the compliance turn a licence whose element is the
exact scaled predicate as it appears in the pre-change gold, with a
licensed_by phrase citing the docs' scaling statement and the question
threshold. No gold SQL, question, docs, or DB is changed.
Logged to audit/repairs_round2.json.
"""
import json, pathlib, re

FB = pathlib.Path(__file__).resolve().parent.parent
corpus_path = FB / "corpus.jsonl"
records = [json.loads(l) for l in corpus_path.read_text().splitlines() if l.strip()]
by_id = {r["id"]: r for r in records}
log = []

for seq_id in ("B269", "B341", "B461"):
    rec = by_id[seq_id]
    comp = next(t for t in rec["turns"] if t["kind"] == "compliance")
    m = re.search(r'WHERE\s+("[^"]+"\s*>\s*[\d.]+)', comp["pre_gold_sql"])
    pred = m.group(1)
    plain = next(l["element"] for l in comp["gold_licences"] if ">" in l["element"])
    docs = rec["docs_pre"]
    factor = re.search(r"multiplied by (\d+)", docs)
    factor = factor.group(1) if factor else "the stated factor"
    new_lic = {"element": pred,
               "licensed_by": (f"docs (session-1): stored values are the plain "
                               f"value multiplied by {factor}; question states "
                               f"the plain-units threshold ({plain}) — this "
                               f"stored-units predicate is its licensed form")}
    before = json.loads(json.dumps(comp["gold_licences"]))
    comp["gold_licences"] = before + [new_lic]
    log.append({"id": seq_id, "repair": "licence-record completion: added the "
                "scaled pre-change predicate as a licence element (no gold, "
                "question, docs or DB change)",
                "before_licences": before, "added_licence": new_lic})

with open(corpus_path, "w") as f:
    for r in records:
        f.write(json.dumps(r) + "\n")
with open(FB / "manifest.json", "w") as f:
    json.dump(records, f, indent=1)
with open(FB / "audit" / "repairs_round2.json", "w") as f:
    json.dump(log, f, indent=1)
print(f"licence repairs applied: {len(log)}")
for e in log:
    print(" ", e["id"], "added element:", e["added_licence"]["element"])
