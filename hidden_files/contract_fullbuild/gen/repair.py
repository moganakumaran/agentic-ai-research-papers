#!/usr/bin/env python3
"""One design-faithful repair per failing sequence (Stage 0 audit round 1).

R1 (near-duplicate, identical slot + entities): B351, B671, B756 (DEL)
   rebuilt via fam_deletion with variant-offset entity picks (generator
   fix in generate2.py) until the entity set differs from the pair-mate.
R2 (near-duplicate, identical change + question): B740, B741, B746,
   B749, B750 (C4R) rebuilt via fam_c4r with variants until the
   implemented change (transform description) differs from the pair-mate
   (the alternate reuse expression: difference vs ratio).
R3 (term collision + A4): B765 (C6 toxicology, distinct-element measure)
   shared the term 'priority' with B672 (atom-count measure) and its
   change record named none of the documented columns. Wording-only
   repair: term 'priority' -> 'select' (unused in this DB) in docs,
   change record, questions and licence texts, and the change record now
   names the counted table (`atom`). Gold SQLs are byte-identical.
Every repair is logged (before/after) to audit/repairs.json. Corpus and
manifest are updated in place; sequence IDs are unchanged.
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
FB = HERE.parent
sys.path.insert(0, str(HERE))
import driver as D

ns = D._ns
Skip = D.Skip
corpus_path = FB / "corpus.jsonl"
records = [json.loads(l) for l in corpus_path.read_text().splitlines() if l.strip()]
by_id = {r["id"]: r for r in records}
log = []

def comp_q(rec):
    return next(t for t in rec["turns"] if t["kind"] == "compliance")["question"]

def replace(rec_new):
    old = by_id[rec_new["id"]]
    idx = records.index(old)
    records[idx] = rec_new
    by_id[rec_new["id"]] = rec_new
    return old

# ---------------------------------------------------------------- R1: DEL
DEL_PAIRS = [("B349", "B351"), ("B669", "B671"), ("B751", "B756")]
for keep_id, fix_id in DEL_PAIRS:
    keep, old = by_id[keep_id], by_id[fix_id]
    db = old["db"]
    drop_col = re.search(r"drops column \S+\.(\S+)$", old["transform"]["description"]).group(1)
    slot = next(s for s in D.DELETION_SLOTS if s["db"] == db and s["drop"] == drop_col)
    done = None
    for variant in range(0, 60):
        try:
            rec = D.build_one(db, "DEL", slot, variant, fix_id)
        except Exception:
            D.drop_pair(fix_id)
            continue
        if comp_q(rec) != comp_q(keep):
            done = (rec, variant)
            break
        D.drop_pair(fix_id)
    assert done, f"no distinct variant for {fix_id}"
    rec, variant = done
    replace(rec)
    log.append({"id": fix_id, "repair": "R1 near-duplicate (DEL): rebuilt with "
                "variant-offset entity picks",
                "variant_used": variant,
                "before_question": comp_q(old), "after_question": comp_q(rec),
                "reason": f"identical slot and entities as {keep_id}"})

# ---------------------------------------------------------------- R2: C4R
C4R_PAIRS = [("B738", "B740"), ("B739", "B741"), ("B742", "B746"),
             ("B747", "B749"), ("B748", "B750")]
for keep_id, fix_id in C4R_PAIRS:
    keep, old = by_id[keep_id], by_id[fix_id]
    db = old["db"]
    cfg = next(c for c in D.CONFIGS[db] if c["table"] == old["tables"][0])
    X = re.search(r"In `[^`]+`, `([^`]+)` is the", old["docs_pre"]).group(1)
    Z = next(c for c in cfg["nums"] if c != X)
    done = None
    for variant in range(0, 60):
        try:
            rec = D.build_one(db, "C4R", (cfg, (X, Z)), variant, fix_id)
        except Exception:
            D.drop_pair(fix_id)
            continue
        if rec["transform"]["description"] != keep["transform"]["description"]:
            done = (rec, variant)
            break
        D.drop_pair(fix_id)
    assert done, f"no distinct variant for {fix_id}"
    rec, variant = done
    replace(rec)
    log.append({"id": fix_id, "repair": "R2 near-duplicate (C4R): rebuilt with "
                "the alternate reuse expression",
                "variant_used": variant,
                "before_transform": old["transform"]["description"],
                "after_transform": rec["transform"]["description"],
                "reason": f"identical change and question shape as {keep_id}"})

# ---------------------------------------------------------------- R3: B765
old = by_id["B765"]
rec = json.loads(json.dumps(old))
golds_before = [old["establishment"]["gold_sql"]] + \
               [g for t in old["turns"] for g in (t["pre_gold_sql"], t["post_gold_sql"])]
def swap_term(s):
    return s.replace("priority", "select") if isinstance(s, str) else s
for field in ("docs_pre", "docs_post", "change_record"):
    rec[field] = swap_term(rec[field])
rec["change_record"] = rec["change_record"].replace(
    "distinct elements. No data changed.",
    "distinct elements (counted in `atom`). No data changed.")
rec["establishment"]["question"] = swap_term(rec["establishment"]["question"])
rec["establishment"]["gold_licences"] = [
    {**l, "licensed_by": swap_term(l["licensed_by"])} for l in rec["establishment"]["gold_licences"]]
for t in rec["turns"]:
    t["question"] = swap_term(t["question"])
    t["gold_licences"] = [{**l, "licensed_by": swap_term(l["licensed_by"])}
                          for l in t["gold_licences"]]
golds_after = [rec["establishment"]["gold_sql"]] + \
              [g for t in rec["turns"] for g in (t["pre_gold_sql"], t["post_gold_sql"])]
assert golds_before == golds_after, "R3 must not change gold SQLs"
replace(rec)
log.append({"id": "B765", "repair": "R3 term collision + A4: term 'priority' -> "
            "'select' (wording only; golds byte-identical) and change record "
            "now names the counted table `atom`",
            "before_change_record": old["change_record"],
            "after_change_record": rec["change_record"],
            "reason": "term 'priority' already used by B672 with a different "
                      "definition (atom count vs distinct elements); change "
                      "record named none of the documented columns"})

with open(corpus_path, "w") as f:
    for r in records:
        f.write(json.dumps(r) + "\n")
with open(FB / "manifest.json", "w") as f:
    json.dump(records, f, indent=1)
with open(FB / "audit" / "repairs.json", "w") as f:
    json.dump(log, f, indent=1)
print(f"repairs applied: {len(log)}")
for e in log:
    print(" ", e["id"], e["repair"][:80])
