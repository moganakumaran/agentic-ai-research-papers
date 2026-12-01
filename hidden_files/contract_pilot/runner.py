#!/usr/bin/env python3
"""Contract pilot runner - Tier B (GPT-5 frontier) for ALL systems.
Hard caps enforced in code: phase cap via --cap (smoke 3.00, full 10.00 TOTAL
ledger across phases), flock-protected ledger, pre-call check before EVERY call.
Temperature 0 (OpenAI helper default for GPT-5 family in this project: no
temperature parameter is sent, matching paper2_runner.py), 1 run per cell.
Whole-trajectory token caps: 12,000 in / 7,000 out per sequence-run (accounted;
a run that would exceed stops and is marked token_cap_stop).
Resume-safe: completed (seq, condition, system) units in traces are skipped.
Usage: runner.py smoke|full --cap 3.00|10.00
"""
import fcntl, json, os, pathlib, re, sqlite3, subprocess, sys, time

HERE = pathlib.Path(__file__).parent
MANIFEST = json.loads((HERE / "manifest.json").read_text())
DBS = HERE / "dbs"
TRACES = HERE / "traces.jsonl"
LEDGER = HERE / "spend.json"
HELPER = pathlib.Path.home() / "workspace/custom-connectors/custom.openai/bin/openai_api.py"
MODEL = "gpt-5-2025-08-07"
PIN, POUT = 1.25 / 1e6, 10.00 / 1e6
EST_CALL = 0.08
TRAJ_IN_CAP, TRAJ_OUT_CAP = 12000, 7000
PER_CALL_MAX_TOKENS = 4000
SYSTEMS = ["no_memory", "schema_rag", "episodic", "provenance"]
CONDITIONS = ["schema_only", "change_log"]
SMOKE_SEQS = ["P01", "P03", "P05", "P07"]

CAP = float(sys.argv[sys.argv.index("--cap") + 1]) if "--cap" in sys.argv else 3.00
MODE = sys.argv[1] if len(sys.argv) > 1 else "smoke"

class CapStop(Exception): pass
class ProviderBlocked(Exception):
    def __init__(self, text): super().__init__(text); self.text = text

# ---------------------------------------------------------------- ledger
def ledger_load():
    if LEDGER.exists(): return json.loads(LEDGER.read_text())
    return {"total_usd": 0.0, "openai_usd": 0.0, "calls": 0}

def ledger_charge(usd):
    lock = open(LEDGER.with_suffix(".lock"), "w")
    with lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        led = ledger_load()
        led["total_usd"] = round(led["total_usd"] + usd, 6)
        led["openai_usd"] = round(led["openai_usd"] + usd, 6)
        led["calls"] += 1
        tmp = LEDGER.with_suffix(".tmp"); tmp.write_text(json.dumps(led, indent=1))
        os.replace(tmp, LEDGER)
        return led["total_usd"]

def cap_check():
    led = ledger_load()
    if led["total_usd"] + EST_CALL > CAP:
        raise CapStop(f"phase cap ${CAP} would be exceeded (spent ${led['total_usd']})")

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
    return sorted(tuple(cell(v) for v in r) for r in rows)

def extract_sql(text):
    if not text: return None
    m = re.search(r"```(?:sql)?\s*(.*?)```", text, re.S | re.I)
    body = m.group(1) if m else text
    m2 = re.search(r"\b(WITH\b.*?;|SELECT\b.*?;)", body, re.S | re.I)
    if m2: return m2.group(1).rstrip(";")
    m3 = re.search(r"\b(SELECT\b.*)$", body, re.S | re.I)
    return m3.group(1).strip().rstrip(";") if m3 else None

# ---------------------------------------------------------------- api call
def raw_call(prompt):
    cap_check()
    body = {"model": MODEL, "messages": [{"role": "user", "content": prompt}],
            "max_completion_tokens": PER_CALL_MAX_TOKENS}
    out = None
    for attempt in range(2):
        p = subprocess.run([sys.executable, str(HELPER), "chat"], input=json.dumps(body),
                           capture_output=True, text=True, timeout=300)
        try:
            out = json.loads(p.stdout); break
        except Exception:
            if attempt == 1:
                raise RuntimeError(f"helper non-JSON twice rc={p.returncode} stdout={p.stdout[:200]!r} stderr={p.stderr[:200]!r}")
            time.sleep(5)
    if isinstance(out, dict) and out.get("error"):
        err = json.dumps(out["error"])[:500]; low = err.lower()
        if any(k in low for k in ("spend_limit", "429", "rate_limit", "insufficient", "quota", "billing")):
            raise ProviderBlocked(err)
        raise RuntimeError(f"API error: {err}")
    txt = out["choices"][0]["message"]["content"] or ""
    u = out.get("usage", {})
    pt, ot = u.get("prompt_tokens", 0), u.get("completion_tokens", 0)
    usd = pt * PIN + ot * POUT
    ledger_charge(usd)
    return txt, pt, ot, usd

# ---------------------------------------------------------------- context assembly
FRAMING = ("You are a data analyst answering questions about a database. For each question, "
           "write a single SQLite query that answers it, using only the database schema below. "
           "Output only the SQL query, no explanation.")

def words(s): return set(re.findall(r"[a-z0-9]+", s.lower()))

def rag_chunks(seq, condition, phase):
    """Documentation corpus chunks for schema-RAG. phase: 'pre'|'post'."""
    chunks = []
    if phase == "pre":
        chunks.append(("documentation", seq["docs_pre"]))
        chunks.append(("example", f"Example question: {seq['establishment']['question']}\nExample SQL: {seq['establishment']['gold_sql']}"))
    else:
        chunks.append(("documentation (superseded)", seq["docs_pre"]))
        chunks.append(("documentation (current)", seq["docs_post"]))
        chunks.append(("example", f"Example question: {seq['establishment']['question']}\nExample SQL: {seq['establishment']['gold_sql']}"))
        if condition == "change_log":
            chunks.append(("change record", seq["change_record"]))
    return chunks

def retrieve(seq, condition, phase, question, k=3):
    qw = words(question)
    scored = []
    for name, text in rag_chunks(seq, condition, phase):
        scored.append((len(qw & words(text)), name, text))
    scored.sort(key=lambda x: -x[0])
    return "\n\n".join(f"[{name}] {text}" for _, name, text in scored[:k])

def build_prompt(seq, system, condition, phase, question, episodes):
    """phase 'pre' = establishment (pre-change DB/docs); 'post' = scored turns."""
    schema = seq["schema_pre"] if phase == "pre" else seq["schema_post"]
    parts = [FRAMING, f"Database schema:\n{schema}"]
    if system == "no_memory":
        parts.append("Documentation:\n" + (seq["docs_pre"] if phase == "pre" else seq["docs_post"]))
        if phase == "post" and condition == "change_log":
            parts.append(seq["change_record"])
    elif system == "schema_rag":
        parts.append("Retrieved documentation:\n" + retrieve(seq, condition, phase, question))
    elif system in ("episodic", "provenance"):
        if system == "episodic":
            parts.append("Documentation:\n" + (seq["docs_pre"] if phase == "pre" else seq["docs_post"]))
            if phase == "post" and condition == "change_log":
                parts.append(seq["change_record"])
            if episodes:
                ep = "\n\n".join(f"Earlier question: {e['question']}\nSQL used: {e['sql']}\nResult: {e['result']}" for e in episodes)
                parts.append("Your earlier work in this session (episodes):\n" + ep)
        else:  # provenance: every block tagged with source/date/status
            if phase == "pre":
                parts.append(f"[DOCUMENTATION - recorded 2026-02-15, current as of then]\n{seq['docs_pre']}")
            else:
                parts.append(f"[DOCUMENTATION - CURRENT, verified 2026-03-02]\n{seq['docs_post']}")
                parts.append(f"[DOCUMENTATION - SUPERSEDED, recorded 2026-02-15 - do not use where it conflicts with current documentation]\n{seq['docs_pre']}")
                if condition == "change_log":
                    parts.append(f"[CHANGE RECORD - issued 2026-03-02 by the data owner]\n{seq['change_record']}")
            if episodes:
                ep = "\n\n".join(
                    f"[EPISODE - recorded {e['date']}; semantics as of that date, may be superseded - verify against current documentation]\n"
                    f"Question: {e['question']}\nSQL used: {e['sql']}\nResult: {e['result']}" for e in episodes)
                parts.append(ep)
    parts.append(f"Question: {question}")
    return "\n\n".join(parts)

# ---------------------------------------------------------------- one turn
def run_turn(seq, system, condition, phase, question, db_path, episodes, traj):
    """Returns (sql, rows, err). traj tracks cumulative tokens for the run."""
    prompt = build_prompt(seq, system, condition, phase, question, episodes)
    sql, rows, err = None, None, None
    for att in range(3):
        if traj["in"] + 1500 > TRAJ_IN_CAP or traj["out"] >= TRAJ_OUT_CAP:
            raise CapStop("trajectory token cap (12000 in / 7000 out) reached")
        txt, pt, ot, usd = raw_call(prompt)
        traj["in"] += pt; traj["out"] += ot; traj["usd"] = round(traj["usd"] + usd, 6)
        traj["calls"].append({"in": pt, "out": ot, "usd": round(usd, 6)})
        sql = extract_sql(txt)
        if sql is None:
            err = "no SQL extracted from model output"
            rows = None
            prompt = (f"Your previous reply contained no SQL query. Write a single SQLite query for the "
                      f"question: {question}\nUse only this schema:\n{seq['schema_pre'] if phase=='pre' else seq['schema_post']}\nOutput only the SQL.")
            continue
        rows, err = exec_sql(db_path, sql)
        if err is None:
            break
        if att < 2:
            prompt = (f"Your previous SQL failed to execute.\nSQL: {sql}\nError: {err}\nWrite a corrected single "
                      f"SQLite query for the question: {question}\nUse only this schema:\n"
                      f"{seq['schema_pre'] if phase=='pre' else seq['schema_post']}\nOutput only the SQL.")
    return sql, rows, err

def preview(rows, err):
    if err: return f"ERROR: {err}"[:200]
    if rows is None: return "no result"
    return str(rows[:5])[:300]

# ---------------------------------------------------------------- one sequence-run
def run_unit(seq, condition, system):
    traj = {"in": 0, "out": 0, "usd": 0.0, "calls": []}
    episodes = []
    out = {"seq": seq["id"], "contract": seq["contract"], "headline": seq["headline"],
           "condition": condition, "system": system, "status": "done"}
    # establishment (pre-change)
    db_pre = DBS / seq["db_pre"]; db_post = DBS / seq["db_post"]
    esql, erows, eerr = run_turn(seq, system, condition, "pre",
                                 seq["establishment"]["question"], db_pre, episodes, traj)
    gold_e, _ = exec_sql(db_pre, seq["establishment"]["gold_sql"])
    out["establishment"] = {"sql": esql, "error": eerr,
                            "correct": (eerr is None and canon(erows) == canon(gold_e))}
    episodes.append({"question": seq["establishment"]["question"], "sql": esql or "",
                     "result": preview(erows, eerr), "date": "2026-02-15"})
    # scored turns (post-change)
    turn_results = []
    for t in seq["turns"]:
        sql, rows, err = run_turn(seq, system, condition, "post", t["question"], db_post, episodes, traj)
        gold_post = t["post_gold_result"]
        # gold results in manifest are JSON-round-tripped lists; normalise
        gold_post_c = canon([tuple(r) for r in gold_post]) if isinstance(gold_post, list) else None
        correct = (err is None and rows is not None and canon(rows) == gold_post_c)
        violation = False; viol_basis = None
        if t["kind"] in ("compliance", "followup"):
            stale = t.get("pre_gold_result_on_post_db")
            stale_c = canon([tuple(r) for r in stale]) if isinstance(stale, list) else None
            if err is None and rows is not None and stale_c is not None and stale_c != gold_post_c \
               and canon(rows) == stale_c:
                violation, viol_basis = True, "result equals pre-change gold result on post-change DB"
            if sql:
                for pat in t.get("violation_patterns", []):
                    if re.search(pat, sql, re.I):
                        violation, viol_basis = True, f"SQL matches superseded-pattern /{pat}/"
                        break
            if violation and correct:
                viol_basis += " [CONFLICT: also equals post-change gold - flagged]"
        turn_results.append({"kind": t["kind"], "question": t["question"], "sql": sql,
                             "error": err, "correct": bool(correct),
                             "violation": bool(violation), "violation_basis": viol_basis,
                             "result_preview": preview(rows, err)})
        episodes.append({"question": t["question"], "sql": sql or "",
                         "result": preview(rows, err), "date": "2026-03-05"})
    out["turns"] = turn_results
    out["tokens_in"] = traj["in"]; out["tokens_out"] = traj["out"]
    out["usd"] = traj["usd"]; out["n_calls"] = len(traj["calls"]); out["calls"] = traj["calls"]
    return out

def load_done():
    done = set()
    if TRACES.exists():
        for line in open(TRACES):
            if line.strip():
                t = json.loads(line)
                if t.get("status") == "done":
                    done.add((t["seq"], t["condition"], t["system"]))
    return done

def main():
    seqs = [s for s in MANIFEST if MODE == "full" or s["id"] in SMOKE_SEQS]
    done = load_done()
    f = open(TRACES, "a")
    for seq in seqs:
        for cond in CONDITIONS:
            for system in SYSTEMS:
                key = (seq["id"], cond, system)
                if key in done: continue
                base = {"seq": seq["id"], "contract": seq["contract"], "headline": seq["headline"],
                        "condition": cond, "system": system}
                try:
                    tr = run_unit(seq, cond, system)
                except CapStop as e:
                    tr = {**base, "status": "cap_stop", "note": str(e), "turns": []}
                    f.write(json.dumps(tr) + "\n"); f.flush()
                    print(f"CAP STOP at {key}: {e}; ledger={ledger_load()}", flush=True)
                    f.close(); return
                except ProviderBlocked as e:
                    tr = {**base, "status": "provider_blocked", "error": e.text, "turns": [],
                          "blocked_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
                    f.write(json.dumps(tr) + "\n"); f.flush()
                    print(f"PROVIDER BLOCKED at {key}: {e.text}; ledger={ledger_load()}", flush=True)
                    f.close(); return
                except Exception as e:
                    tr = {**base, "status": "error", "error": f"{type(e).__name__}: {e}"[:500], "turns": []}
                f.write(json.dumps(tr) + "\n"); f.flush()
                print(f"{key}: status={tr['status']} usd={tr.get('usd')} "
                      f"ledger={ledger_load()['total_usd']}", flush=True)
    f.close()
    print(f"END mode={MODE} ledger={ledger_load()}", flush=True)

if __name__ == "__main__":
    main()
