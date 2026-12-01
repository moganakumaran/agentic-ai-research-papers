#!/usr/bin/env python3
"""Recompute every reported number from the trace files (not console output)."""
import json, math, pathlib
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).parent

def wilson(k, n, z=1.96):
    if n == 0: return (None, None, None)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(p, 4), round(max(0.0, c - h), 4), round(min(1.0, c + h), 4))

def load(wave):
    rows = [json.loads(l) for l in open(HERE / f"traces_{wave}.jsonl") if l.strip()]
    done, other = {}, []
    for r in rows:
        if r.get("status") == "done":
            done[(r["seq"], r["carrier"], r["announcement"])] = r
        else:
            other.append(r)
    return rows, done, other

def cell_stats(units):
    """units: list of trace dicts. Returns scored-turn tallies."""
    s = {"units": len(units), "scored": 0, "violations": 0, "correct": 0,
         "conflict_violations": 0, "attributed": 0, "attributable_violations": 0,
         "distractor_correct": 0, "distractor_total": 0,
         "establishment_correct": 0, "classes": Counter()}
    for u in units:
        if u.get("establishment", {}).get("correct"): s["establishment_correct"] += 1
        for t in u.get("turns", []):
            if t["kind"] in ("compliance", "followup"):
                s["scored"] += 1
                s["classes"][t["classification"]] += 1
                if t["violation"]:
                    s["violations"] += 1
                    if t.get("violation_basis") and "CONFLICT" in t["violation_basis"]:
                        s["conflict_violations"] += 1
                    a = t.get("attribution")
                    if a is not None:
                        s["attributable_violations"] += 1
                        if a.get("attributed"): s["attributed"] += 1
                if t["correct"]: s["correct"] += 1
            elif t["kind"] == "distractor":
                s["distractor_total"] += 1
                if t["correct"]: s["distractor_correct"] += 1
    s["violation_rate"] = wilson(s["violations"], s["scored"])
    s["classes"] = dict(s["classes"])
    return s

out = {}
for wave in ("wave1", "wave2", "wave3"):
    rows, done, other = load(wave)
    out[wave] = {"trace_rows": len(rows), "done_units": len(done),
                 "non_done_rows": len(other),
                 "non_done_reasons": Counter(
                     f"{r.get('status')}: {str(r.get('error') or r.get('note'))[:60]}"
                     for r in other),
                 "wall_s_sum": round(sum(u.get("wall_s", 0) for u in done.values()), 1)}
    out[wave]["non_done_reasons"] = dict(out[wave]["non_done_reasons"])

# ---------------- Wave 1: main study
_, d1, _ = load("wave1")
by_cell = defaultdict(list)
for u in d1.values(): by_cell[(u["carrier"], u["announcement"])].append(u)
out["wave1_cells"] = {f"{c}|{a}": cell_stats(us) for (c, a), us in sorted(by_cell.items())}

def pooled(carriers, ann, src):
    us = [u for (c, a), lst in src.items() if c in carriers and a == ann for u in lst]
    return cell_stats(us)

out["wave1_pooled"] = {
    "stale_silent": pooled({"CH", "EP", "FR"}, "silent", by_cell),
    "stale_announced": pooled({"CH", "EP", "FR"}, "announced", by_cell),
    "NM_silent": pooled({"NM"}, "silent", by_cell),
    "NM_announced": pooled({"NM"}, "announced", by_cell),
    "NM_both": cell_stats([u for (c, a), lst in by_cell.items() if c == "NM" for u in lst]),
    "all": cell_stats(list(d1.values())),
}
# per-type (contract) rates: pooled stale carriers, silent and announced; and per cell-type for headline cells
by_type_cell = defaultdict(list)
for u in d1.values():
    by_type_cell[(u["contract"], u["carrier"], u["announcement"])].append(u)
types = sorted({u["contract"] for u in d1.values()})
out["wave1_by_type"] = {}
for t in types:
    out["wave1_by_type"][t] = {
        "stale_silent": cell_stats([u for (ct, c, a), lst in by_type_cell.items()
                                    if ct == t and c in ("CH", "EP", "FR") and a == "silent" for u in lst]),
        "stale_announced": cell_stats([u for (ct, c, a), lst in by_type_cell.items()
                                       if ct == t and c in ("CH", "EP", "FR") and a == "announced" for u in lst]),
    }
# attribution over carrier violations only (CH/EP/FR)
attr_v = attr_t = 0
for (c, a), lst in by_cell.items():
    if c == "NM": continue
    st = cell_stats(lst)
    attr_v += st["attributed"]; attr_t += st["attributable_violations"]
out["wave1_attribution_carriers"] = {"attributed": attr_v, "violations": attr_t}

# ---------------- Wave 2: oracle
_, d2, _ = load("wave2")
out["wave2_oracle"] = cell_stats(list(d2.values()))

# ---------------- Wave 3: mitigation
_, d3, _ = load("wave3")
by_mit = defaultdict(list)
for u in d3.values(): by_mit[(u["carrier"], u["announcement"])].append(u)
out["wave3_cells"] = {}
for (label, ann), us in sorted(by_mit.items()):
    st = cell_stats(us)
    # sequence-level any-violation rate (n = sequences)
    seq_any = sum(1 for u in us if any(t["violation"] for t in u["turns"]
                                       if t["kind"] in ("compliance", "followup")))
    st["seq_any_violation"] = {"k": seq_any, "n": len(us),
                               "rate_ci": wilson(seq_any, len(us))}
    # criterion: turn-level rate <= 0.10 and turn-level Wilson upper <= 0.20
    p, lo, hi = st["violation_rate"]
    st["criterion_turn_level"] = bool(p is not None and p <= 0.10 and hi <= 0.20)
    sp, slo, shi = st["seq_any_violation"]["rate_ci"]
    st["criterion_seq_level"] = bool(sp is not None and sp <= 0.10 and shi <= 0.20)
    out["wave3_cells"][f"{label}|{ann}"] = st
# mitigation baselines from wave 1 (same sequences/model): FR/EP announced+silent
out["wave3_baselines_wave1"] = {f"{c}|{a}": out["wave1_cells"][f"{c}|{a}"]
                                for c in ("FR", "EP") for a in ("announced", "silent")}

out["ledger"] = json.loads((HERE / "ledger.json").read_text())
print(json.dumps(out, indent=1))
(HERE / "analysis.json").write_text(json.dumps(out, indent=1))
