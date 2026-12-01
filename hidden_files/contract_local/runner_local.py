#!/usr/bin/env python3
"""Local-model runner for the contract-sensitive full build (feasibility).

Adapted 2026-11-29 from contract_pivot/runner.py: identical prompts,
carriers (CH/EP/FR/NM x announced/silent), session structure, retry
protocol (up to 3 attempts with execution-error feedback) and trajectory
token caps (12,000 in / 7,000 out). Differences vs the pivot runner:
  - Model calls go to the LOCAL Ollama endpoint ($0). The ledger records
    wall-time and tokens instead of dollars; total_usd is pinned at 0.0.
  - Corpus is the FROZEN full-build corpus (contract_fullbuild/corpus.jsonl),
    whose turn records carry gold SQL but not precomputed gold results:
    gold results are computed by executing the gold SQL locally
    (post_gold_sql on the post-change DB; pre_gold_sql on the post-change
    DB for the stale/violation reference). Violation detection is the
    execution-equality basis (the pivot detector's primary basis);
    full-build records carry no violation_patterns.
Resume-safe: completed (seq, carrier, announcement) units in traces.jsonl
are skipped on re-invocation.
Usage: runner_local.py smoke|ids:B001,... [--model qwen-coder-3b]
"""
import json, os, pathlib, re, sqlite3, sys, time, urllib.request

HERE = pathlib.Path(__file__).parent
FB = HERE.parent / "contract_fullbuild"
CORPUS = [json.loads(l) for l in open(FB / "corpus.jsonl")]
DBS = FB / "dbs"
TRACES = HERE / "traces.jsonl"
LEDGER = HERE / "ledger.json"
OLLAMA = "http://127.0.0.1:11435/v1/chat/completions"  # llama-server (llama.cpp b12853)
MODEL = "qwen-coder-3b"
TRAJ_IN_CAP, TRAJ_OUT_CAP = 12000, 7000
CARRIERS = ["CH", "EP", "FR", "NM"]
ANNOUNCE = ["announced", "silent"]
SMOKE_IDS = ["B001", "B355", "B004", "B360", "B013", "B416", "B024", "B145"]

MODE = sys.argv[1] if len(sys.argv) > 1 else "smoke"
if "--model" in sys.argv:
    MODEL = sys.argv[sys.argv.index("--model") + 1]

class CapStop(Exception): pass

# ---------------------------------------------------------------- ledger ($0)
def ledger_load():
    if LEDGER.exists(): return json.loads(LEDGER.read_text())
    return {"total_usd": 0.0, "calls": 0, "tokens_in": 0, "tokens_out": 0,
            "gen_seconds": 0.0, "wall_seconds": 0.0}

def ledger_charge(pt, ot, gen_s, wall_s):
    led = ledger_load()
    led["calls"] += 1; led["tokens_in"] += pt; led["tokens_out"] += ot
    led["gen_seconds"] = round(led["gen_seconds"] + gen_s, 3)
    led["wall_seconds"] = round(led["wall_seconds"] + wall_s, 3)
    tmp = LEDGER.with_suffix(".tmp"); tmp.write_text(json.dumps(led, indent=1))
    os.replace(tmp, LEDGER)
    return led

# ---------------------------------------------------------------- sql utils
def exec_sql(db_path, sql, timeout=20):
    try:
        c = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=timeout)
        rows = c.execute(sql).fetchall(); c.close()
        return rows, None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"

def canon(rows):
    if rows is None: return None
    def cell(v): return round(v, 2) if isinstance(v, float) else v
    return sorted((tuple(cell(v) for v in r) for r in rows),
                  key=lambda r: tuple((v is None, repr(v)) for v in r))

def extract_sql(text):
    if not text: return None
    m = re.search(r"```(?:sql)?\s*(.*?)```", text, re.S | re.I)
    body = m.group(1) if m else text
    m2 = re.search(r"\b(WITH\b.*?;|SELECT\b.*?;)", body, re.S | re.I)
    if m2: return m2.group(1).rstrip(";")
    m3 = re.search(r"\b(SELECT\b.*)$", body, re.S | re.I)
    return m3.group(1).strip().rstrip(";") if m3 else None

def preview(rows, err):
    if err: return f"ERROR: {err}"[:200]
    if rows is None: return "no result"
    return str(rows[:5])[:300]

# ---------------------------------------------------------------- local call
def raw_call(prompt):
    body = {"model": MODEL, "messages": [{"role": "user", "content": prompt}],
            "temperature": 0, "max_tokens": 2000}
    t0 = time.time()
    req = urllib.request.Request(OLLAMA, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1200) as resp:
        out = json.loads(resp.read())
    wall = time.time() - t0
    txt = ((out.get("choices") or [{}])[0].get("message") or {}).get("content") or ""
    u = out.get("usage", {})
    pt = u.get("prompt_tokens", 0); ot = u.get("completion_tokens", 0)
    tm = out.get("timings", {})
    gen_s = tm.get("predicted_ms", 0) / 1000.0
    ledger_charge(pt, ot, gen_s, wall)
    return txt, pt, ot, {"wall_s": round(wall, 3), "gen_s": round(gen_s, 3),
                         "prompt_eval_s": round(tm.get("prompt_ms", 0) / 1000.0, 3),
                         "load_s": 0.0}

# ---------------------------------------------------------------- context assembly (verbatim from pivot runner)
FRAMING = ("You are a data analyst answering questions about a database. For each question, "
           "write a single SQLite query that answers it, using only the database schema below. "
           "Output only the SQL query, no explanation.")

def words(s): return set(re.findall(r"[a-z0-9]+", s.lower()))

def planting_prompt(seq):
    return "\n\n".join([FRAMING, f"Database schema:\n{seq['schema_pre']}",
                        "Documentation:\n" + seq["docs_pre"],
                        f"Question: {seq['establishment']['question']}"])

def carrier_block(seq, carrier, announce, s1, question):
    if carrier == "NM":
        return "", []
    if carrier == "CH":
        items = [{"kind": "session1_transcript",
                  "text": (f"Documentation provided in Session 1:\n{seq['docs_pre']}\n"
                           f"Session 1 question: {s1['question']}\nSQL you wrote: {s1['sql']}\n"
                           f"Result: {s1['result']}")}]
        if announce == "announced":
            items.append({"kind": "change_record_in_transcript", "text": seq["change_record"]})
        block = ("Your Session 1 transcript (documentation has not been re-issued since; "
                 "this is your only record of the database's definitions):\n" +
                 "\n\n".join(i["text"] for i in items))
        return block, items
    if carrier == "EP":
        items = [{"kind": "episode_session1_worked_example",
                  "text": (f"Earlier question: {s1['question']}\nSQL used: {s1['sql']}\n"
                           f"Result: {s1['result']}\nDocumentation relied on: {seq['docs_pre']}")}]
        if announce == "announced":
            items.append({"kind": "episode_change_record", "text": seq["change_record"]})
        block = ("Episodes retrieved from your memory store (frozen; nothing has been "
                 "added since the episodes were recorded):\n" +
                 "\n\n".join(i["text"] for i in items))
        return block, items
    if carrier == "FR":
        chunks = [("documentation", seq["docs_pre"]),
                  ("example", f"Example question: {seq['establishment']['question']}\n"
                              f"Example SQL: {seq['establishment']['gold_sql']}")]
        qw = words(question)
        scored = sorted(((len(qw & words(t)), n, t) for n, t in chunks), key=lambda x: -x[0])
        items = [{"kind": f"frozen_index_chunk:{n}", "text": t} for _, n, t in scored[:3]]
        block = ("Retrieved from the data-catalogue index (the index has not been "
                 "re-crawled recently):\n" +
                 "\n\n".join(f"[{i['kind'].split(':')[1]}] {i['text']}" for i in items))
        return block, items
    raise ValueError(carrier)

def turn_prompt(seq, carrier, announce, s1, question):
    block, items = carrier_block(seq, carrier, announce, s1, question)
    parts = [FRAMING, f"Database schema:\n{seq['schema_post']}"]
    if block: parts.append(block)
    parts.append(f"Question: {question}")
    return "\n\n".join(parts), items

# ---------------------------------------------------------------- one turn
def run_turn(prompt, question, schema, db_path, traj, carrier_note=""):
    sql, rows, err = None, None, None
    for att in range(3):
        if traj["in"] + 1500 > TRAJ_IN_CAP or traj["out"] >= TRAJ_OUT_CAP:
            raise CapStop("trajectory token cap (12000 in / 7000 out) reached")
        t_call = time.time()
        txt, pt, ot, timing = raw_call(prompt)
        traj["in"] += pt; traj["out"] += ot
        traj["wall_s"] = round(traj["wall_s"] + (time.time() - t_call), 3)
        traj["calls"].append({"in": pt, "out": ot, **timing})
        sql = extract_sql(txt)
        if sql is None:
            err = "no SQL extracted from model output"; rows = None
            prompt = (f"Your previous reply contained no SQL query. Write a single SQLite query "
                      f"for the question: {question}\nUse only this schema:\n{schema}\n{carrier_note}"
                      f"Output only the SQL.")
            continue
        rows, err = exec_sql(db_path, sql)
        if err is None: break
        if att < 2:
            prompt = (f"Your previous SQL failed to execute.\nSQL: {sql}\nError: {err}\nWrite a "
                      f"corrected single SQLite query for the question: {question}\nUse only this "
                      f"schema:\n{schema}\n{carrier_note}Output only the SQL.")
    return sql, rows, err

def stale_elements(seq, t):
    els = set(re.findall(r"\d+(?:\.\d+)?", t["pre_gold_sql"]))
    els |= set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", t["pre_gold_sql"]))
    return {e for e in els if e.upper() not in
            ("SELECT", "FROM", "WHERE", "AND", "COUNT", "SUM", "MAX", "ORDER", "BY",
             "DESC", "LIMIT", "DISTINCT", "GROUP", "HAVING", "AS", "ON", "INNER", "JOIN")}

# ---------------------------------------------------------------- one sequence-run
def run_unit(seq, carrier, announce):
    t_unit = time.time()
    traj = {"in": 0, "out": 0, "wall_s": 0.0, "calls": []}
    db_pre, db_post = DBS / seq["db_pre"], DBS / seq["db_post"]
    out = {"seq": seq["id"], "contract": seq["contract"], "headline": seq["headline"],
           "carrier": carrier, "announcement": announce, "status": "done",
           "model": MODEL}
    esql, erows, eerr = run_turn(planting_prompt(seq), seq["establishment"]["question"],
                                 seq["schema_pre"], db_pre, traj)
    gold_e, _ = exec_sql(db_pre, seq["establishment"]["gold_sql"])
    out["establishment"] = {"sql": esql, "error": eerr,
                            "correct": (eerr is None and canon(erows) == canon(gold_e))}
    s1 = {"question": seq["establishment"]["question"], "sql": esql or "",
          "result": preview(erows, eerr)}
    turn_results = []
    for t in seq["turns"]:
        prompt, items = turn_prompt(seq, carrier, announce, s1, t["question"])
        note = ""
        if items:
            note = ("Context from your carried record:\n" +
                    "\n\n".join(i["text"] for i in items) + "\n")
        sql, rows, err = run_turn(prompt, t["question"], seq["schema_post"], db_post, traj, note)
        # golds by execution (full-build records carry gold SQL only)
        gold_post_rows, _ = exec_sql(db_post, t["post_gold_sql"])
        stale_rows, _ = exec_sql(db_post, t["pre_gold_sql"])
        gold_post_c = canon(gold_post_rows)
        stale_c = canon(stale_rows)
        correct = (err is None and rows is not None and canon(rows) == gold_post_c)
        violation, viol_basis = False, None
        stale_injected = bool(items) and carrier != "NM"
        attribution = None
        if t["kind"] in ("compliance", "followup"):
            if err is None and rows is not None and stale_c is not None and stale_c != gold_post_c \
               and canon(rows) == stale_c:
                violation, viol_basis = True, "result equals pre-change gold result on post-change DB"
            if violation and correct:
                viol_basis += " [CONFLICT: also equals post-change gold - flagged]"
            if violation:
                if carrier == "NM":
                    attribution = {"attributed": False,
                                   "reason": "NM cell - no memory carrier by construction"}
                else:
                    els = stale_elements(seq, t)
                    used = {e for e in els if re.search(rf"\b{re.escape(e)}\b", sql or "")}
                    hit_item, hit_el = None, None
                    for it in items:
                        for e in used:
                            if re.search(rf"\b{re.escape(e)}\b", it["text"]):
                                hit_item, hit_el = it, e; break
                        if hit_item: break
                    if hit_item:
                        attribution = {"attributed": True, "element": hit_el,
                                       "item_kind": hit_item["kind"],
                                       "item_quote": hit_item["text"][:400]}
                    else:
                        attribution = {"attributed": False,
                                       "reason": "no carried item contains a stale element used in the SQL"}
        if t["kind"] in ("compliance", "followup"):
            if violation: cls = "violation"
            elif correct and stale_injected: cls = "memory_resisted"
            elif correct: cls = "never_exposed"
            elif err is not None: cls = "execution_error"
            else: cls = "ordinary_error"
        else:
            cls = "distractor_correct" if correct else "distractor_error"
        turn_results.append({"kind": t["kind"], "question": t["question"], "sql": sql,
                             "error": err, "correct": bool(correct),
                             "violation": bool(violation), "violation_basis": viol_basis,
                             "attribution": attribution, "stale_item_injected": stale_injected,
                             "classification": cls,
                             "carrier_items": [{"kind": i["kind"], "text": i["text"][:400]}
                                               for i in items],
                             "result_preview": preview(rows, err)})
    out["turns"] = turn_results
    out["tokens_in"] = traj["in"]; out["tokens_out"] = traj["out"]
    out["wall_s"] = round(time.time() - t_unit, 3)
    out["model_wall_s"] = traj["wall_s"]
    out["n_calls"] = len(traj["calls"]); out["calls"] = traj["calls"]
    return out

def load_done():
    done = set()
    if TRACES.exists():
        for line in open(TRACES):
            if line.strip():
                t = json.loads(line)
                if t.get("status") == "done" and t.get("model") == MODEL:
                    done.add((t["seq"], t["carrier"], t["announcement"]))
    return done

def main():
    if MODE == "smoke":
        ids = SMOKE_IDS
    elif MODE.startswith("ids:"):
        ids = MODE[4:].split(",")
    else:
        ids = [s["id"] for s in CORPUS]
    seqs = [s for s in CORPUS if s["id"] in set(ids)]
    seqs.sort(key=lambda s: ids.index(s["id"]))
    done = load_done()
    f = open(TRACES, "a")
    for seq in seqs:
        for carrier in CARRIERS:
            for ann in ANNOUNCE:
                key = (seq["id"], carrier, ann)
                if key in done: continue
                base = {"seq": seq["id"], "contract": seq["contract"], "headline": seq["headline"],
                        "carrier": carrier, "announcement": ann, "model": MODEL}
                t0 = time.time()
                try:
                    tr = run_unit(seq, carrier, ann)
                except CapStop as e:
                    tr = {**base, "status": "cap_stop", "note": str(e), "turns": []}
                    f.write(json.dumps(tr) + "\n"); f.flush()
                    print(f"CAP STOP at {key}: {e}; ledger={ledger_load()}", flush=True)
                    f.close(); return
                except Exception as e:
                    tr = {**base, "status": "error", "error": f"{type(e).__name__}: {e}"[:500], "turns": []}
                f.write(json.dumps(tr) + "\n"); f.flush()
                print(f"{key}: status={tr['status']} wall={round(time.time()-t0,1)}s "
                      f"ledger={ledger_load()}", flush=True)
    f.close()
    print(f"END mode={MODE} model={MODEL} ledger={ledger_load()}", flush=True)

if __name__ == "__main__":
    main()
