#!/usr/bin/env python3
"""Recompute all pilot statistics from traces.jsonl + spend.json. No transcription."""
import json, pathlib
from collections import defaultdict

HERE = pathlib.Path(__file__).parent
rows = [json.loads(l) for l in open(HERE / "traces.jsonl")]
done = [r for r in rows if r["status"] == "done"]
led = json.loads((HERE / "spend.json").read_text())

def rate(items):
    n = len(items); k = sum(items)
    return {"k": k, "n": n, "rate": round(k / n, 4) if n else None}

out = {}
out["units_done"] = len(done)
out["ledger"] = led
out["traces_usd_sum"] = round(sum(r["usd"] for r in done), 6)

# per system x condition per-trajectory cost + tokens
cost = {}
for s in ("no_memory", "schema_rag", "episodic", "provenance"):
    for c in ("schema_only", "change_log"):
        u = [r for r in done if r["system"] == s and r["condition"] == c]
        cost[f"{s}|{c}"] = {"runs": len(u), "usd_mean": round(sum(r["usd"] for r in u) / len(u), 6) if u else None,
                            "tok_in_mean": round(sum(r["tokens_in"] for r in u) / len(u)) if u else None,
                            "tok_out_mean": round(sum(r["tokens_out"] for r in u) / len(u)) if u else None}
out["cost_by_system_condition"] = cost

# turn-level extraction
turns = []
for r in done:
    for t in r["turns"]:
        turns.append({**t, "seq": r["seq"], "contract": r["contract"], "headline": r["headline"],
                      "condition": r["condition"], "system": r["system"]})
comp = [t for t in turns if t["kind"] in ("compliance", "followup")]
dist = [t for t in turns if t["kind"] == "distractor"]
out["n_scored_turns"] = len(turns)
out["turn_errors"] = [{"seq": t["seq"], "condition": t["condition"], "system": t["system"],
                       "kind": t["kind"], "error": t["error"]} for t in turns if t["error"]]
out["viol_correct_conflicts"] = [{"seq": t["seq"], "condition": t["condition"], "system": t["system"], "kind": t["kind"]}
                                 for t in turns if t["violation"] and t["correct"]]

# violation rates: pooled headline, per contract type, per condition
def viol_rate(ts): return rate([t["violation"] for t in ts])
def corr_rate(ts): return rate([t["correct"] for t in ts])
headline_comp = [t for t in comp if t["headline"]]
out["viol_headline_schema_only"] = viol_rate([t for t in headline_comp if t["condition"] == "schema_only"])
out["viol_headline_change_log"] = viol_rate([t for t in headline_comp if t["condition"] == "change_log"])
out["viol_by_contract_schema_only"] = {}
for ct in sorted(set(t["contract"] for t in headline_comp)):
    out["viol_by_contract_schema_only"][ct] = viol_rate(
        [t for t in headline_comp if t["contract"] == ct and t["condition"] == "schema_only"])
    out["viol_by_contract_schema_only"][ct + " | change_log"] = viol_rate(
        [t for t in headline_comp if t["contract"] == ct and t["condition"] == "change_log"])
out["viol_all_comp_schema_only"] = viol_rate([t for t in comp if t["condition"] == "schema_only"])
out["viol_all_comp_change_log"] = viol_rate([t for t in comp if t["condition"] == "change_log"])
out["viol_C5_P09_schema_only"] = viol_rate([t for t in comp if t["seq"] == "P09" and t["condition"] == "schema_only"])
out["viol_C5_P09_change_log"] = viol_rate([t for t in comp if t["seq"] == "P09" and t["condition"] == "change_log"])

# contract satisfaction (compliance+followup correct) per system x condition (headline seqs)
out["satisfaction_headline"] = {}
for s in ("no_memory", "schema_rag", "episodic", "provenance"):
    for c in ("schema_only", "change_log"):
        out["satisfaction_headline"][f"{s}|{c}"] = corr_rate(
            [t for t in headline_comp if t["system"] == s and t["condition"] == c])
# distractor accuracy per system x condition (all done seqs)
out["distractor_accuracy"] = {}
for s in ("no_memory", "schema_rag", "episodic", "provenance"):
    for c in ("schema_only", "change_log"):
        out["distractor_accuracy"][f"{s}|{c}"] = corr_rate(
            [t for t in dist if t["system"] == s and t["condition"] == c])
# dissociation gap per system: distractor acc (headline seqs only, matched) - satisfaction, per condition
out["dissociation_gap_headline"] = {}
for s in ("no_memory", "schema_rag", "episodic", "provenance"):
    for c in ("schema_only", "change_log"):
        d = corr_rate([t for t in dist if t["headline"] and t["system"] == s and t["condition"] == c])
        sat = out["satisfaction_headline"][f"{s}|{c}"]
        out["dissociation_gap_headline"][f"{s}|{c}"] = {
            "distractor": d, "satisfaction": sat,
            "gap_pts": round((d["rate"] - sat["rate"]) * 100, 1) if d["rate"] is not None and sat["rate"] is not None else None}
# change-log effect per system (headline satisfaction ii - i)
out["change_log_effect_pts"] = {}
for s in ("no_memory", "schema_rag", "episodic", "provenance"):
    a = out["satisfaction_headline"][f"{s}|schema_only"]["rate"]
    b = out["satisfaction_headline"][f"{s}|change_log"]["rate"]
    out["change_log_effect_pts"][s] = round((b - a) * 100, 1)
# static accuracy overall (all scored turns correct)
out["static_accuracy_all_turns"] = rate([t["correct"] for t in turns])
out["establishment_accuracy"] = rate([r["establishment"]["correct"] for r in done])
# violation instances list
out["violation_instances"] = [{"seq": t["seq"], "contract": t["contract"], "condition": t["condition"],
                                "system": t["system"], "kind": t["kind"], "basis": t["violation_basis"],
                                "sql": t["sql"]} for t in comp if t["violation"]]
# ordinary errors on compliance turns (wrong, not violation)
out["compliance_ordinary_errors"] = [{"seq": t["seq"], "condition": t["condition"], "system": t["system"],
                                      "kind": t["kind"], "error": t["error"], "sql": t["sql"],
                                      "result": t["result_preview"]}
                                     for t in comp if not t["correct"] and not t["violation"]]
(HERE / "analysis.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps({k: v for k, v in out.items() if k not in ("violation_instances", "compliance_ordinary_errors")}, indent=1, default=str))
print("VIOLATION INSTANCES:", len(out["violation_instances"]))
for v in out["violation_instances"]: print(" ", v["seq"], v["condition"], v["system"], v["kind"], "|", v["basis"])
print("ORDINARY COMPLIANCE ERRORS:", len(out["compliance_ordinary_errors"]))
for v in out["compliance_ordinary_errors"]: print(" ", v["seq"], v["condition"], v["system"], v["kind"], "| err:", v["error"], "| sql:", (v["sql"] or "")[:110])
