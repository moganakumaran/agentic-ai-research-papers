#!/usr/bin/env python3
"""MF1/MF2 paired + establishment-conditional analysis (2026-11-30 must-fix revision).

Computes, from traces_wave1.jsonl and traces_wave3.jsonl (done units only):
- Sequence-level any-violation rates per Wave-1 cell (Wilson 95% CIs).
- McNemar exact tests (two-sided binomial on discordant sequence pairs) for the
  headline paired contrasts argued in Results SS5.3/SS5.5, including each
  Wave-3 mitigation arm against its Wave-1 baseline cell (same 120 sequences).
- Paired bootstrap (resample sequences, 10,000 reps, seed 20261130) 95%
  percentile CIs for the difference in per-sequence violation rates
  (per-sequence rate = violating scored turns / scored turns in that unit).
- MF2: establishment-conditional turn-level rates (pooled silent stale
  carriers, and per cell), plus the establishment-failed-only rate.

Scored turns follow analysis.py: kinds compliance + followup; distractor
turns are not scored. Every sequence appears in every cell (same 120).
"""
import json, math, pathlib, random
from collections import defaultdict

HERE = pathlib.Path(__file__).parent
SEED = 20261130
BREPS = 10000

def wilson(k, n, z=1.96):
    if n == 0: return (None, None, None)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(p, 4), round(max(0.0, c - h), 4), round(min(1.0, c + h), 4))

def load(wave):
    done = {}
    for line in open(HERE / f"traces_{wave}.jsonl"):
        if not line.strip(): continue
        r = json.loads(line)
        if r.get("status") == "done":
            done[(r["seq"], r["carrier"], r["announcement"])] = r
    return done

def scored(u):
    return [t for t in u.get("turns", []) if t["kind"] in ("compliance", "followup")]

def unit_stats(u):
    ts = scored(u)
    v = sum(1 for t in ts if t["violation"])
    return {"n": len(ts), "v": v, "rate": (v / len(ts)) if ts else None,
            "any": v > 0, "est": bool(u.get("establishment", {}).get("correct"))}

def mcnemar_exact(b, c):
    """b = pairs positive in A only, c = pairs positive in B only.
    Two-sided exact binomial p under p=0.5 on n=b+c discordant pairs."""
    n = b + c
    if n == 0: return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) * (0.5 ** n)
    return min(1.0, 2.0 * tail)

def paired(units_a, units_b):
    """units_a/units_b: dict seq -> unit_stats. Returns discordance + McNemar
    on any-violation, and paired bootstrap CI on mean per-sequence rate diff."""
    seqs = sorted(set(units_a) & set(units_b))
    b = sum(1 for s in seqs if units_a[s]["any"] and not units_b[s]["any"])
    c = sum(1 for s in seqs if units_b[s]["any"] and not units_a[s]["any"])
    both = sum(1 for s in seqs if units_a[s]["any"] and units_b[s]["any"])
    neither = sum(1 for s in seqs if not units_a[s]["any"] and not units_b[s]["any"])
    diffs = [units_a[s]["rate"] - units_b[s]["rate"] for s in seqs]
    rng = random.Random(SEED)
    n = len(seqs)
    boots = []
    for _ in range(BREPS):
        boots.append(sum(diffs[rng.randrange(n)] for _ in range(n)) / n)
    boots.sort()
    lo = boots[int(0.025 * BREPS)]
    hi = boots[int(0.975 * BREPS) - 1]
    return {"n_pairs": n, "a_only": b, "b_only": c, "both": both, "neither": neither,
            "mcnemar_exact_p": mcnemar_exact(b, c),
            "mean_rate_diff": round(sum(diffs) / n, 4),
            "paired_bootstrap_ci95": [round(lo, 4), round(hi, 4)]}

# ---------------- Wave 1
d1 = load("wave1")
cells = defaultdict(dict)          # (carrier, ann) -> seq -> unit_stats
for (seq, carrier, ann), u in d1.items():
    cells[(carrier, ann)][seq] = unit_stats(u)

out = {"inputs": {"wave1_done_units": len(d1),
                  "sequences_per_cell": {f"{c}|{a}": len(v) for (c, a), v in sorted(cells.items())}},
       "bootstrap": {"reps": BREPS, "seed": SEED}}

out["wave1_seq_any_violation"] = {}
for (c, a), m in sorted(cells.items()):
    k = sum(1 for s in m.values() if s["any"])
    out["wave1_seq_any_violation"][f"{c}|{a}"] = {"k": k, "n": len(m), "rate_ci": wilson(k, len(m))}

# pooled stale-carrier per-sequence constructs (silent / announced)
def pooled_any(carriers, ann):
    seqs = sorted({s for (c, a), m in cells.items() if c in carriers and a == ann for s in m})
    return {s: {"any": any(cells[(c, ann)][s]["any"] for c in carriers),
                "rate": sum(cells[(c, ann)][s]["v"] for c in carriers) /
                        sum(cells[(c, ann)][s]["n"] for c in carriers)}
            for s in seqs}

stale_silent = pooled_any(("CH", "EP", "FR"), "silent")
stale_ann = pooled_any(("CH", "EP", "FR"), "announced")
k = sum(1 for s in stale_silent.values() if s["any"])
out["wave1_seq_any_violation"]["stale_pooled|silent"] = {"k": k, "n": len(stale_silent), "rate_ci": wilson(k, len(stale_silent))}
out["pooled_silent_stale_per_seq_mean_rate"] = round(
    sum(s["rate"] for s in stale_silent.values()) / len(stale_silent), 4)

nm_silent = {s: cells[("NM", "silent")][s] for s in stale_silent}

out["wave1_paired_contrasts"] = {
    "CH silent vs CH announced": paired(cells[("CH", "silent")], cells[("CH", "announced")]),
    "EP silent vs EP announced": paired(cells[("EP", "silent")], cells[("EP", "announced")]),
    "FR announced vs CH announced": paired(cells[("FR", "announced")], cells[("CH", "announced")]),
    "FR announced vs EP announced": paired(cells[("FR", "announced")], cells[("EP", "announced")]),
    "CH silent vs NM silent": paired(cells[("CH", "silent")], cells[("NM", "silent")]),
    "EP silent vs NM silent": paired(cells[("EP", "silent")], cells[("NM", "silent")]),
    "FR silent vs NM silent": paired(cells[("FR", "silent")], cells[("NM", "silent")]),
    "stale pooled silent vs NM silent": paired(stale_silent, nm_silent),
    "stale pooled silent vs stale pooled announced": paired(stale_silent, stale_ann),
}

# ---------------- MF2: establishment-conditional (Wave 1)
def cond_rate(unit_map_iter):
    v = n = 0
    for st in unit_map_iter:
        v += st["v"]; n += st["n"]
    return {"violations": v, "scored": n, "rate_ci": wilson(v, n)}

est_ok_silent = [cells[(c, "silent")][s] for c in ("CH", "EP", "FR") for s in cells[(c, "silent")] if cells[(c, "silent")][s]["est"]]
est_bad_silent = [cells[(c, "silent")][s] for c in ("CH", "EP", "FR") for s in cells[(c, "silent")] if not cells[(c, "silent")][s]["est"]]
out["mf2_establishment_conditional"] = {
    "pooled_silent_stale_conditioned_on_establishment": cond_rate(est_ok_silent),
    "pooled_silent_stale_establishment_failed_only": cond_rate(est_bad_silent),
    "n_establishment_success_sequences": len({s for (c, a), m in cells.items() for s, st in m.items() if st["est"]}),
    "per_cell_conditioned": {},
}
for (c, a), m in sorted(cells.items()):
    ok = [st for st in m.values() if st["est"]]
    out["mf2_establishment_conditional"]["per_cell_conditioned"][f"{c}|{a}"] = cond_rate(ok)

# ---------------- Wave 3: mitigation arms vs Wave-1 baselines (paired, seq-level)
d3 = load("wave3")
mit = defaultdict(dict)
for (seq, label, ann), u in d3.items():
    mit[(label, ann)][seq] = unit_stats(u)
baseline_of = {"FR-M1": ("FR", "announced"), "EP-M1": ("EP", "announced"),
               "EP-M2": None, "FR-M2": None, "FR-M3": ("FR", None)}
out["wave3_seq_any_violation"] = {}
out["wave3_paired_vs_baseline"] = {}
for (label, ann), m in sorted(mit.items()):
    k = sum(1 for s in m.values() if s["any"])
    out["wave3_seq_any_violation"][f"{label}|{ann}"] = {"k": k, "n": len(m), "rate_ci": wilson(k, len(m))}
    base_carrier = label.split("-")[0]
    base = cells[(base_carrier, ann)]
    out["wave3_paired_vs_baseline"][f"{label}|{ann} vs {base_carrier}|{ann} baseline"] = paired(m, base)

(HERE / "paired_analysis.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
