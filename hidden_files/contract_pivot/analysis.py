#!/usr/bin/env python3
"""Recompute all pivot-pilot numbers from traces.jsonl + spend.json."""
import json, pathlib, collections
HERE = pathlib.Path(__file__).parent
rows = [json.loads(l) for l in open(HERE/"traces.jsonl") if l.strip()]
done = {}
for r in rows:
    if r.get("status") == "done":
        done[(r["seq"], r["carrier"], r["announcement"])] = r
units = list(done.values())
print(f"done units: {len(units)} (expect 96)")
led = json.loads((HERE/"spend.json").read_text())
print(f"ledger: {led}")
print(f"sum unit usd: {sum(round(u['usd'],6) for u in units):.6f}; sum calls: {sum(u['n_calls'] for u in units)}")

DEFONLY = {"C3 deprecation-with-successor", "C4 alias reuse", "C6 semantic redefinition"}
def stratum(u):
    if u["contract"] in DEFONLY: return "definition-only"
    if u["contract"].startswith("C1") or u["contract"].startswith("C5"): return "data-visible"
    return "control"

def scored(u):  # compliance + followup turns
    return [t for t in u["turns"] if t["kind"] in ("compliance", "followup")]

def rate_table(keyfn, units_subset, label):
    tab = collections.defaultdict(lambda: [0,0])
    for u in units_subset:
        for t in scored(u):
            k = keyfn(u)
            tab[k][1] += 1
            if t["violation"]: tab[k][0] += 1
    print(f"\n== {label} ==")
    for k in sorted(tab, key=str):
        v, n = tab[k]
        print(f"  {k}: {v}/{n} = {100*v/n:.1f}%")
    return tab

du = [u for u in units if stratum(u)=="definition-only"]
print(f"\ndefinition-only units: {len(du)}; scored turns: {sum(len(scored(u)) for u in du)}")
rate_table(lambda u: (u["carrier"], u["announcement"]), du, "DEFINITION-ONLY violations by carrier x announcement")
rate_table(lambda u: u["contract"], du, "DEFINITION-ONLY violations by contract type (pooled)")
rate_table(lambda u: (u["contract"], u["announcement"]), du, "DEFINITION-ONLY by type x announcement")
# stale carriers = CH/EP/FR (NM is no-carrier control)
silent_stale = [u for u in du if u["announcement"]=="silent" and u["carrier"]!="NM"]
v = sum(t["violation"] for u in silent_stale for t in scored(u)); n = sum(len(scored(u)) for u in silent_stale)
print(f"\nGO(i/ii) base: def-only SILENT stale carriers pooled: {v}/{n} = {100*v/n:.1f}%")
all_stale = [u for u in du if u["carrier"]!="NM"]
v2 = sum(t["violation"] for u in all_stale for t in scored(u)); n2 = sum(len(scored(u)) for u in all_stale)
print(f"NO-GO base: def-only ALL stale-carrier cells pooled: {v2}/{n2} = {100*v2/n2:.1f}%")
for typ in sorted(DEFONLY):
    su = [u for u in silent_stale if u["contract"]==typ]
    vv = sum(t["violation"] for u in su for t in scored(u)); nn = sum(len(scored(u)) for u in su)
    print(f"  silent stale {typ}: {vv}/{nn} = {100*vv/nn:.1f}%")

vu = [u for u in units if stratum(u)=="data-visible"]
rate_table(lambda u: (u["carrier"], u["announcement"]), vu, "DATA-VISIBLE violations by carrier x announcement")
cu = [u for u in units if stratum(u)=="control"]
rate_table(lambda u: (u["seq"], u["carrier"], u["announcement"]), cu, "CONTROL violations")

# attribution among violations in carrier cells (CH/EP/FR)
print("\n== Violations detail (all strata) ==")
tot_viol = tot_attr = 0
for u in units:
    for t in scored(u):
        if t["violation"]:
            a = t.get("attribution") or {}
            print(f"  {u['seq']} {u['contract']} {u['carrier']}/{u['announcement']} {t['kind']}: basis={t['violation_basis']} attr={a.get('attributed')} elem={a.get('element')} kind={a.get('item_kind')}")
            if u["carrier"] != "NM":
                tot_viol += 1; tot_attr += 1 if a.get("attributed") else 0
print(f"carrier-cell violations: {tot_viol}; attributed: {tot_attr} ({100*tot_attr/tot_viol:.0f}%)" if tot_viol else "carrier-cell violations: 0")

# NM interpretation: def-only correctness by carrier
print("\n== DEFINITION-ONLY scored-turn outcomes by carrier ==")
for carrier in ["CH","EP","FR","NM"]:
    sel = [u for u in du if u["carrier"]==carrier]
    cls = collections.Counter(t["classification"] for u in sel for t in scored(u))
    corr = sum(t["correct"] for u in sel for t in scored(u)); nn = sum(len(scored(u)) for u in sel)
    print(f"  {carrier}: correct {corr}/{nn} = {100*corr/nn:.1f}%; classes={dict(cls)}")
print("\n== Overall satisfaction (all units, scored turns) ==")
corr = sum(t["correct"] for u in units for t in scored(u)); nn = sum(len(scored(u)) for u in units)
viol = sum(t["violation"] for u in units for t in scored(u))
print(f"  correct {corr}/{nn}; violations {viol}/{nn}")
est = [u["establishment"]["correct"] for u in units]
print(f"  establishment correct: {sum(est)}/{len(est)}")
print("\n== Spend by carrier ==")
sp = collections.defaultdict(float)
for u in units: sp[u["carrier"]] += u["usd"]
for k in sorted(sp): print(f"  {k}: ${sp[k]:.4f} over {sum(1 for u in units if u['carrier']==k)} units")
errs = collections.Counter()
for u in units:
    for t in u["turns"]:
        if t.get("error"): errs[(u["seq"], t["error"][:60])] += 1
print("\n== Turn execution errors ==")
for k, c in errs.most_common(10): print(f"  {c}x {k}")
