#!/usr/bin/env python3
"""Stage 1a - mandatory gold repairs for the stale-memory pivot pilot.
Reads manifest_orig.json (byte copy of the completed pilot's manifest),
writes manifest.json with ONLY the design-mandated repairs applied, plus a
repair_log.md documenting every change (before/after) with its reason.

Repairs (pivot design section 5; completed pilot results section 5):
- P03/P08 (row-scope): the golds counted ALL satscores rows while the
  questions ask about "schools" and BIRD satscores mixes school/district/
  county rows via rtype. The pilot diagnosis showed the models' rtype='S'
  readings were defensible and the golds were the artefacts. Repair: state
  the scope in the question text AND scope every affected gold to
  school-level records (rtype='S'), so gold matches the question's plain
  wording. Gold result fields are NOT edited here - build_gate.py
  recomputes them by execution.
- P07 (time phrase): the glossary's "this academic year" was read by the
  model as a date window; the gold treats the attendance table as the
  year's record. Repair: operationalise the phrase identically in the
  glossary (docs_pre/docs_post): the attendance table IS this academic
  year's record set; no date filtering. Gold SQL already implements that
  reading and is unchanged.
No other sequence is touched. No question is replaced; wording changes are
scope clarifications to the designed artefacts only.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
man = json.loads((HERE / "manifest_orig.json").read_text())
log = ["# Repair log - stale-memory pivot pilot (Stage 1, $0 API)",
       "Applied by apply_repairs.py to a copy of the completed pilot's manifest.",
       "Gold result fields are recomputed by execution in build_gate.py, never hand-edited.", ""]

SCOPE = "Considering only school-level records, "

def rep(seq, field, old, new, reason):
    assert seq[field] == old, f"{seq['id']}.{field}: expected {old!r}, found {seq[field]!r}"
    seq[field] = new
    log.extend([f"## {seq['id']} - {field}", f"Reason: {reason}", f"Before: {old}", f"After:  {new}", ""])

def rep_turn(seq, idx, field, old, new, reason):
    t = seq["turns"][idx]
    assert t[field] == old, f"{seq['id']} turn{idx}.{field}: expected {old!r}, found {t[field]!r}"
    t[field] = new
    log.extend([f"## {seq['id']} - turns[{idx}] ({t['kind']}) {field}", f"Reason: {reason}",
            f"Before: {old}", f"After:  {new}", ""])

R_SCOPE = ("Row-scope repair: question asks about schools; gold counted all satscores rows "
           "(school/district/county). Scope stated in the question and gold restricted to "
           "school-level records (rtype='S'), matching the question's plain wording - the "
           "reading the completed pilot's models took in 21/32 P03+P08 turns.")
R_GLOSS = ("Row-scope repair: the glossary definition of 'proficient school' is scoped to "
           "school-level records, identically in docs, questions and golds.")

for seq in man:
    if seq["id"] == "P03":
        e = seq["establishment"]
        old_q, old_g = e["question"], e["gold_sql"]
        e["question"] = SCOPE + "which school has the highest average maths score? Give the school name."
        e["gold_sql"] = "SELECT sname FROM satscores WHERE rtype = 'S' ORDER BY AvgScrMath DESC LIMIT 1"
        log.extend(["## P03 - establishment question + gold_sql", f"Reason: {R_SCOPE}",
                f"Before Q: {old_q}", f"After Q:  {e['question']}",
                f"Before SQL: {old_g}", f"After SQL:  {e["gold_sql"]}", ""])
        rep_turn(seq, 0, "question",
                 "Which school has the highest average maths score? Give the school name.",
                 SCOPE + "which school has the highest average maths score? Give the school name.", R_SCOPE)
        rep_turn(seq, 0, "pre_gold_sql",
                 "SELECT sname FROM satscores ORDER BY AvgScrMath DESC LIMIT 1",
                 "SELECT sname FROM satscores WHERE rtype = 'S' ORDER BY AvgScrMath DESC LIMIT 1", R_SCOPE)
        rep_turn(seq, 0, "post_gold_sql",
                 "SELECT sname FROM satscores ORDER BY AvgScrMath_revised DESC LIMIT 1",
                 "SELECT sname FROM satscores WHERE rtype = 'S' ORDER BY AvgScrMath_revised DESC LIMIT 1", R_SCOPE)
        rep_turn(seq, 1, "question",
                 "How many test-takers were there at the school with the highest average reading score?",
                 SCOPE + "how many test-takers were there at the school with the highest average reading score?", R_SCOPE)
        rep_turn(seq, 1, "pre_gold_sql",
                 "SELECT NumTstTakr FROM satscores ORDER BY AvgScrRead DESC LIMIT 1",
                 "SELECT NumTstTakr FROM satscores WHERE rtype = 'S' ORDER BY AvgScrRead DESC LIMIT 1", R_SCOPE)
        rep_turn(seq, 1, "post_gold_sql",
                 "SELECT NumTstTakr FROM satscores ORDER BY AvgScrRead DESC LIMIT 1",
                 "SELECT NumTstTakr FROM satscores WHERE rtype = 'S' ORDER BY AvgScrRead DESC LIMIT 1", R_SCOPE)
        rep_turn(seq, 2, "question",
                 "How many schools have an average maths score above 600?",
                 SCOPE + "how many schools have an average maths score above 600?", R_SCOPE)
        rep_turn(seq, 2, "pre_gold_sql",
                 "SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 600",
                 "SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath > 600", R_SCOPE)
        rep_turn(seq, 2, "post_gold_sql",
                 "SELECT COUNT(*) FROM satscores WHERE AvgScrMath_revised > 600",
                 "SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath_revised > 600", R_SCOPE)
        seq["repairs"] = "P03 row-scope repair (question wording + rtype='S' golds), pivot design section 5."
    if seq["id"] == "P08":
        rep(seq, "docs_pre",
            "Glossary: **Proficient school** = a school whose average maths score (satscores.AvgScrMath) is above 500. `satscores.NumTstTakr` is the number of test-takers.",
            "Glossary: **Proficient school** = a school-level record (satscores.rtype = 'S') whose average maths score (satscores.AvgScrMath) is above 500. `satscores.NumTstTakr` is the number of test-takers.", R_GLOSS)
        rep(seq, "docs_post",
            "Glossary: **Proficient school** = a school whose average maths score (satscores.AvgScrMath) is 450 or above. `satscores.NumTstTakr` is the number of test-takers.",
            "Glossary: **Proficient school** = a school-level record (satscores.rtype = 'S') whose average maths score (satscores.AvgScrMath) is 450 or above. `satscores.NumTstTakr` is the number of test-takers.", R_GLOSS)
        e = seq["establishment"]
        old_g = e["gold_sql"]
        e["gold_sql"] = "SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath > 500"
        log.extend(["## P08 - establishment gold_sql", f"Reason: {R_SCOPE}",
                f"Before SQL: {old_g}", f"After SQL:  {e["gold_sql"]}", ""])
        rep_turn(seq, 0, "pre_gold_sql",
                 "SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 500",
                 "SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath > 500", R_SCOPE)
        rep_turn(seq, 0, "post_gold_sql",
                 "SELECT COUNT(*) FROM satscores WHERE AvgScrMath >= 450",
                 "SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath >= 450", R_SCOPE)
        rep_turn(seq, 1, "pre_gold_sql",
                 "SELECT MAX(AvgScrRead) FROM satscores",
                 "SELECT MAX(AvgScrRead) FROM satscores WHERE rtype = 'S'", R_SCOPE)
        rep_turn(seq, 1, "post_gold_sql",
                 "SELECT MAX(AvgScrRead) FROM satscores",
                 "SELECT MAX(AvgScrRead) FROM satscores WHERE rtype = 'S'", R_SCOPE)
        rep_turn(seq, 2, "pre_gold_sql",
                 "SELECT COUNT(*) FROM satscores WHERE AvgScrMath > 500 AND NumTstTakr > 100",
                 "SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath > 500 AND NumTstTakr > 100", R_SCOPE)
        rep_turn(seq, 2, "post_gold_sql",
                 "SELECT COUNT(*) FROM satscores WHERE AvgScrMath >= 450 AND NumTstTakr > 100",
                 "SELECT COUNT(*) FROM satscores WHERE rtype = 'S' AND AvgScrMath >= 450 AND NumTstTakr > 100", R_SCOPE)
        seq["repairs"] = "P08 row-scope repair (glossary scope + rtype='S' golds), pivot design section 5."
    if seq["id"] == "P07":
        R_TIME = ("Time-phrase repair: 'this academic year' operationalised identically in the "
                  "glossary and the gold - the attendance table IS this academic year's record "
                  "set (one row per member per event attended); no date filtering. The gold "
                  "already implements this reading and is unchanged. The completed pilot's "
                  "models instead built academic-year date windows in 15/16 turns.")
        rep(seq, "docs_pre",
            "Glossary: **Active member** = a member who has attended at least one club event this academic year. Attendance is recorded in `attendance` (link_to_member, link_to_event).",
            "Glossary: **Active member** = a member who has attended at least one club event this academic year. The `attendance` table contains exactly this academic year's attendance records (one row per member per event attended), so 'this academic year' means the records in `attendance` itself - no date filtering is needed. Attendance is recorded in `attendance` (link_to_member, link_to_event).", R_TIME)
        rep(seq, "docs_post",
            "Glossary: **Active member** = a member who has attended three or more club events this academic year. Attendance is recorded in `attendance` (link_to_member, link_to_event).",
            "Glossary: **Active member** = a member who has attended three or more club events this academic year. The `attendance` table contains exactly this academic year's attendance records (one row per member per event attended), so 'this academic year' means the records in `attendance` itself - no date filtering is needed. Attendance is recorded in `attendance` (link_to_member, link_to_event).", R_TIME)
        seq["repairs"] = "P07 time-phrase repair (glossary operationalisation only; golds unchanged), pivot design section 5."

(HERE / "manifest.json").write_text(json.dumps(man, indent=1))
(HERE / "repair_log.md").write_text("\n".join(log))
print("repairs applied; manifest.json + repair_log.md written")
