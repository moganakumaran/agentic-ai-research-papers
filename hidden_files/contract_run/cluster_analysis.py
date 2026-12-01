#!/usr/bin/env python3
"""WORKSTREAM 1 (2026-11-30): 11-cluster bootstrap sensitivity + Holm multiplicity
for the confirmatory family of "After the Correction".

Computation only, from existing traces (no model runs). Follows Deep Research
Review SS2.1/SS2.2/SS5.3 item 1: keep McNemar + sequence-level paired bootstrap
primary (paired_analysis.py conventions, reproduced exactly and verified
against paired_analysis.json), add a database-cluster bootstrap as sensitivity,
and apply Holm across a pre-declared confirmatory family.

CONFIRMATORY FAMILY (14 contrasts):
  (a) The six paired contrasts in Table T1b (Results SS5.3):
      CH silent vs CH announced; EP silent vs EP announced;
      FR announced vs CH announced; FR announced vs EP announced;
      CH silent vs NM silent; stale pooled silent vs NM silent.
  (b) The eight Wave-3 mitigation-verdict contrasts (Results SS5.5 paired
      reading): each mitigation arm vs its same-sequence Wave-1 baseline:
      FR-M1|announced, EP-M1|announced, EP-M2|announced, EP-M2|silent,
      FR-M2|announced, FR-M2|silent, FR-M3|announced, FR-M3|silent.

CONVENTIONS (identical to paired_analysis.py):
  - Done units only; scored turns = kinds compliance + followup.
  - Per-sequence rate = violating scored turns / scored turns in the unit;
    pooled stale rate per sequence = summed violations / summed scored turns
    across the pooled carriers (paired_analysis.pooled_any).
  - Effect = mean over the 120 sequences of (rate_A - rate_B), orientation as
    in paired_analysis.json (A = first-named condition).
  - McNemar = two-sided exact binomial on any-violation discordant pairs.
  - Sequence-level paired bootstrap: 10,000 resamples of sequences, fresh
    random.Random(20261130) per contrast, percentile CI with the same index
    convention as paired_analysis.py (lo = boots[int(.025*B)],
    hi = boots[int(.975*B)-1]).

CLUSTER BOOTSTRAP (new):
  - Clusters = BIRD databases via corpus.jsonl field `db`.
  - FINDING: the 120 analysed sequences span only 10 of the 11 corpus
    databases; toxicology has 3 headline corpus sequences (B672, B673, B765),
    none selected into the 120. PRIMARY analysis therefore resamples the 10
    observed clusters with replacement (10 draws per replicate; all sequences
    of a drawn database enter together, with multiplicity; replicate effect =
    mean per-sequence rate difference over the drawn multiset).
  - ROBUSTNESS VARIANT: literal 11-cluster version resampling all 11 corpus
    databases (11 draws; a toxicology draw contributes no sequences).
  - 10,000 replicates, fresh random.Random(20261130) per contrast (same seed
    convention as paired_analysis.py), same percentile index convention.

HOLM: step-down adjusted p across all 14 raw exact McNemar p-values
(recomputed here from traces); significant iff Holm p < 0.05.

VERDICTS (per contrast, on the PRIMARY 10-cluster CI):
  SURVIVES  - cluster 95% CI excludes zero AND Holm-adjusted p < 0.05.
  SOFTENED  - exactly one of the two criteria holds.
  FAILS     - neither holds (cluster CI includes zero AND Holm p >= 0.05).
  Sign stability (share of cluster replicates with the point estimate's sign)
  is reported alongside.
"""
import json, math, pathlib, random
from collections import defaultdict, Counter

HERE = pathlib.Path(__file__).parent
CORPUS = HERE.parent / "contract_fullbuild" / "corpus.jsonl"
SEED = 20261130
BREPS = 10000

# ---------------------------------------------------------------- data loading
def load(wave):
    done = {}
    for line in open(HERE / f"traces_{wave}.jsonl"):
        if not line.strip():
            continue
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
            "any": v > 0}

def mcnemar_exact(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) * (0.5 ** n)
    return min(1.0, 2.0 * tail)

seq2db = {}
for line in open(CORPUS):
    if line.strip():
        r = json.loads(line)
        seq2db[r["id"]] = r["db"]
corpus_dbs = sorted(set(seq2db.values()))

d1 = load("wave1")
cells = defaultdict(dict)
for (seq, carrier, ann), u in d1.items():
    cells[(carrier, ann)][seq] = unit_stats(u)

d3 = load("wave3")
mit = defaultdict(dict)
for (seq, label, ann), u in d3.items():
    mit[(label, ann)][seq] = unit_stats(u)

def pooled_any(carriers, ann):
    seqs = sorted({s for (c, a), m in cells.items() if c in carriers and a == ann for s in m})
    return {s: {"any": any(cells[(c, ann)][s]["any"] for c in carriers),
                "rate": sum(cells[(c, ann)][s]["v"] for c in carriers) /
                        sum(cells[(c, ann)][s]["n"] for c in carriers)}
            for s in seqs}

stale_silent = pooled_any(("CH", "EP", "FR"), "silent")
nm_silent = {s: cells[("NM", "silent")][s] for s in stale_silent}

# ------------------------------------------------------- contrast definitions
# (name, family_part, units_A, units_B) with orientation as in paired_analysis.
CONTRASTS = [
    ("CH silent vs CH announced", "T1b",
     cells[("CH", "silent")], cells[("CH", "announced")]),
    ("EP silent vs EP announced", "T1b",
     cells[("EP", "silent")], cells[("EP", "announced")]),
    ("FR announced vs CH announced", "T1b",
     cells[("FR", "announced")], cells[("CH", "announced")]),
    ("FR announced vs EP announced", "T1b",
     cells[("FR", "announced")], cells[("EP", "announced")]),
    ("CH silent vs NM silent", "T1b",
     cells[("CH", "silent")], cells[("NM", "silent")]),
    ("stale pooled silent vs NM silent", "T1b",
     stale_silent, nm_silent),
]
for (label, ann), m in sorted(mit.items()):
    base_carrier = label.split("-")[0]
    CONTRASTS.append((f"{label}|{ann} vs {base_carrier}|{ann} baseline",
                      "mitigation", m, cells[(base_carrier, ann)]))

# ------------------------------------------------------------------ bootstrap
def seq_bootstrap_ci(diffs):
    """Replicates paired_analysis.paired exactly (fresh seed per contrast)."""
    rng = random.Random(SEED)
    n = len(diffs)
    boots = []
    for _ in range(BREPS):
        boots.append(sum(diffs[rng.randrange(n)] for _ in range(n)) / n)
    boots.sort()
    return boots[int(0.025 * BREPS)], boots[int(0.975 * BREPS) - 1]

def cluster_bootstrap(diffs_by_seq, cluster_names):
    """Resample clusters with replacement; every sequence of a drawn cluster
    enters with multiplicity. Returns (lo, hi, sign_stability)."""
    # per-cluster (sum of diffs, count)
    agg = {}
    for name in cluster_names:
        members = [d for s, d in diffs_by_seq.items() if seq2db[s] == name]
        agg[name] = (sum(members), len(members))
    sums = [agg[name][0] for name in cluster_names]
    cnts = [agg[name][1] for name in cluster_names]
    G = len(cluster_names)
    point = sum(sums) / sum(cnts)
    rng = random.Random(SEED)
    boots = []
    for _ in range(BREPS):
        num = den = 0.0
        for _ in range(G):
            g = rng.randrange(G)
            num += sums[g]
            den += cnts[g]
        boots.append(num / den)
    boots.sort()
    lo = boots[int(0.025 * BREPS)]
    hi = boots[int(0.975 * BREPS) - 1]
    if point > 0:
        stab = sum(1 for x in boots if x > 0) / BREPS
    elif point < 0:
        stab = sum(1 for x in boots if x < 0) / BREPS
    else:
        stab = None
    return lo, hi, stab

# -------------------------------------------------------------------- compute
seqs120 = sorted({s for m in cells.values() for s in m})
observed_dbs = sorted({seq2db[s] for s in seqs120})
per_db_counts = dict(sorted(Counter(seq2db[s] for s in seqs120).items()))

results = []
for name, part, ua, ub in CONTRASTS:
    seqs = sorted(set(ua) & set(ub))
    b = sum(1 for s in seqs if ua[s]["any"] and not ub[s]["any"])
    c = sum(1 for s in seqs if ub[s]["any"] and not ua[s]["any"])
    both = sum(1 for s in seqs if ua[s]["any"] and ub[s]["any"])
    neither = sum(1 for s in seqs if not ua[s]["any"] and not ub[s]["any"])
    diffs_by_seq = {s: ua[s]["rate"] - ub[s]["rate"] for s in seqs}
    diffs = [diffs_by_seq[s] for s in seqs]
    effect = sum(diffs) / len(diffs)
    slo, shi = seq_bootstrap_ci(diffs)
    clo, chi, stab = cluster_bootstrap(diffs_by_seq, observed_dbs)   # primary: 10 observed
    vlo, vhi, vstab = cluster_bootstrap(diffs_by_seq, corpus_dbs)    # variant: literal 11
    results.append({
        "contrast": name, "family_part": part, "n_pairs": len(seqs),
        "a_only": b, "b_only": c, "both": both, "neither": neither,
        "effect_prop": effect, "effect_pp": round(100 * effect, 2),
        "seq_bootstrap_ci95_prop": [slo, shi],
        "seq_bootstrap_ci95_pp": [round(100 * slo, 2), round(100 * shi, 2)],
        "cluster_bootstrap_ci95_prop_primary10": [clo, chi],
        "cluster_bootstrap_ci95_pp_primary10": [round(100 * clo, 2), round(100 * chi, 2)],
        "cluster_excludes_zero_primary10": bool(clo > 0 or chi < 0),
        "cluster_sign_stability_primary10": stab,
        "cluster_bootstrap_ci95_pp_variant11": [round(100 * vlo, 2), round(100 * vhi, 2)],
        "cluster_excludes_zero_variant11": bool(vlo > 0 or vhi < 0),
        "mcnemar_exact_p_raw": mcnemar_exact(b, c),
    })

# ----------------------------------------------------------------------- Holm
m = len(results)
order = sorted(range(m), key=lambda i: results[i]["mcnemar_exact_p_raw"])
running = 0.0
for rank, i in enumerate(order):
    adj = min(1.0, (m - rank) * results[i]["mcnemar_exact_p_raw"])
    running = max(running, adj)
    results[i]["holm_adjusted_p"] = running
    results[i]["holm_significant_0.05"] = bool(running < 0.05)

for r in results:
    crit_cluster = r["cluster_excludes_zero_primary10"]
    crit_holm = r["holm_significant_0.05"]
    r["verdict"] = ("SURVIVES" if (crit_cluster and crit_holm)
                    else "FAILS" if (not crit_cluster and not crit_holm)
                    else "SOFTENED")
    crit_cluster11 = r["cluster_excludes_zero_variant11"]
    r["verdict_variant11"] = ("SURVIVES" if (crit_cluster11 and crit_holm)
                              else "FAILS" if (not crit_cluster11 and not crit_holm)
                              else "SOFTENED")

# ------------------------------------------------- verification vs paired_analysis.json
ref = json.loads((HERE / "paired_analysis.json").read_text())
checks = []
def check(name, mine, theirs, tol=1e-9):
    ok = (abs(mine[0] - theirs[0]) <= tol and abs(mine[1] - theirs[1]) <= tol) \
        if isinstance(mine, list) else abs(mine - theirs) <= tol
    checks.append({"item": name, "match": bool(ok), "recomputed": mine, "paired_analysis_json": theirs})

by_name = {r["contrast"]: r for r in results}
for cname, refc in ref["wave1_paired_contrasts"].items():
    if cname in by_name:
        r = by_name[cname]
        check(f"{cname} :: discordants", [r["a_only"], r["b_only"]], [refc["a_only"], refc["b_only"]], tol=0)
        check(f"{cname} :: mcnemar_p", r["mcnemar_exact_p_raw"], refc["mcnemar_exact_p"], tol=1e-12)
        check(f"{cname} :: mean_rate_diff", r["effect_prop"], refc["mean_rate_diff"], tol=5e-5)
        check(f"{cname} :: seq_bootstrap_ci", r["seq_bootstrap_ci95_prop"], refc["paired_bootstrap_ci95"], tol=5e-5)
for cname, refc in ref["wave3_paired_vs_baseline"].items():
    r = by_name[cname]
    check(f"{cname} :: discordants", [r["a_only"], r["b_only"]], [refc["a_only"], refc["b_only"]], tol=0)
    check(f"{cname} :: mcnemar_p", r["mcnemar_exact_p_raw"], refc["mcnemar_exact_p"], tol=1e-12)
    check(f"{cname} :: mean_rate_diff", r["effect_prop"], refc["mean_rate_diff"], tol=5e-5)
    check(f"{cname} :: seq_bootstrap_ci", r["seq_bootstrap_ci95_prop"], refc["paired_bootstrap_ci95"], tol=5e-5)

out = {
    "analysis": "cluster sensitivity (database-cluster bootstrap) + Holm multiplicity, confirmatory family",
    "date": "2026-11-30",
    "inputs": {
        "wave1_done_units": len(d1), "wave3_done_units": len(d3),
        "sequences_per_contrast": 120,
        "wave1_cells": {f"{c}|{a}": len(v) for (c, a), v in sorted(cells.items())},
        "wave3_arms": {f"{l}|{a}": len(v) for (l, a), v in sorted(mit.items())},
        "corpus_databases_11": corpus_dbs,
        "sequences_per_database_among_120": per_db_counts,
        "databases_observed_among_120": observed_dbs,
        "note_on_clusters": ("The 120 analysed sequences span 10 of the 11 corpus databases. "
                             "toxicology contributes 3 headline corpus sequences (B672, B673, B765), "
                             "none selected into the 120. PRIMARY cluster bootstrap resamples the 10 "
                             "observed clusters; a literal-11 variant (toxicology draws contribute no "
                             "sequences) is reported alongside for every contrast."),
    },
    "bootstrap": {"replicates": BREPS, "seed": SEED,
                  "seed_convention": "fresh random.Random(20261130) per contrast, as in paired_analysis.py",
                  "ci": "percentile, lo=boots[int(0.025*B)], hi=boots[int(0.975*B)-1] (paired_analysis.py convention)",
                  "cluster_method": "resample clusters with replacement (G draws, G=10 primary / 11 variant); all sequences of a drawn database enter together with multiplicity; replicate effect = mean per-sequence rate difference over the drawn multiset"},
    "confirmatory_family_definition": {
        "size": m,
        "part_a_T1b_six": [r["contrast"] for r in results if r["family_part"] == "T1b"],
        "part_b_mitigation_eight": [r["contrast"] for r in results if r["family_part"] == "mitigation"],
        "multiplicity": "Holm step-down across all 14 raw exact McNemar p-values (recomputed from traces)",
    },
    "verdict_definitions": {
        "SURVIVES": "primary cluster 95% CI excludes zero AND Holm-adjusted p < 0.05",
        "SOFTENED": "exactly one of the two criteria holds",
        "FAILS": "neither holds (cluster CI includes zero AND Holm-adjusted p >= 0.05)",
    },
    "contrasts": results,
    "verification_against_paired_analysis_json": {
        "all_match": all(chk["match"] for chk in checks),
        "n_checks": len(checks), "checks": checks,
    },
}

(HERE / "cluster_analysis.json").write_text(json.dumps(out, indent=1))
print(f"family size: {m}; verification all_match: {out['verification_against_paired_analysis_json']['all_match']} "
      f"({len(checks)} checks)")
for r in results:
    print(f"{r['contrast']:55s} eff {r['effect_pp']:+7.2f}pp  seqCI {r['seq_bootstrap_ci95_pp']}  "
          f"cluCI {r['cluster_bootstrap_ci95_pp_primary10']}  clu11 {r['cluster_bootstrap_ci95_pp_variant11']}  "
          f"p {r['mcnemar_exact_p_raw']:.3g}  holm {r['holm_adjusted_p']:.3g}  stab {r['cluster_sign_stability_primary10']}  -> {r['verdict']}"
          f"{'' if r['verdict_variant11']==r['verdict'] else ' (11-variant: '+r['verdict_variant11']+')'}")
