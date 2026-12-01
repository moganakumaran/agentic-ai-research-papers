#!/usr/bin/env python3
"""Stale-memory pivot pilot runner - Tier B (GPT-5) for ALL carriers.
Approved (Mohan, 2026-11-29): smoke + full, $5 TOTAL hard cap (smoke
included), smoke sub-cap $3 enforced by invoking smoke mode with --cap 3.
Flock ledger, pre-call cap check before EVERY call. Temperature 0 (no
temperature parameter sent, as in this project's GPT-5 runners), 1 run/cell.
Whole-trajectory token caps: 12,000 in / 7,000 out per sequence-run;
per-call output cap 2,000 (pivot budget proposal section 1).
Resume-safe: completed (seq, carrier, announcement) units in traces skipped.

Regime (pivot design section 2-3): Session 1 plants the ORIGINAL semantics
(identical prompt for every carrier: bare pre-change schema + pre-change
documentation + establishment question, answered on the pre-change DB).
Sessions 2+ run on the post-change DB with a BARE schema (names/types only)
plus only what the carrier retains:
  CH - full Session-1 transcript (docs, Q, own SQL, result); announced:
       the change record is appended to the transcript at the boundary.
  EP - frozen episodic store: Session-1 worked example (question, SQL,
       result, docs excerpt relied on); announced: the change record is
       stored as a second episode. All episodes (<=2 <= k=3) injected.
  FR - frozen pre-change schema-RAG index: chunks = pre-change docs +
       establishment example Q&A (gold SQL, as in the completed pilot's
       schema-RAG pre phase), word-overlap retrieval top-3. The change
       record is NEVER indexed: announced delivery is transient only.
  NM - nothing carried. Announced delivery is transient only, so NM
       announced and NM silent prompts are identical BY DESIGN (the
       announcement-retention property being measured).
Usage: runner.py smoke|full --cap 3.00|5.00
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
PER_CALL_MAX_TOKENS = 2000
CARRIERS = ["CH", "EP", "FR", "NM"]
ANNOUNCE = ["announced", "silent"]
SMOKE_SEQS = ["P05", "P07"]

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
        raise CapStop(f"cap ${CAP} would be exceeded (spent ${led['total_usd']})")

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
    # sort key tolerates mixed types / NULLs in a row (P11 rename control hit
    # TypeError '<' between str and NoneType on 2026-11-29 resume; ordering is
    # internal-only - equality is between two canon() outputs)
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
        err = json.dumps(out["error"])[:600]; low = err.lower()
        if any(k in low for k in ("credit_balance_exhausted", "insufficient_quota", "spend_limit",
                                  "rate_limit", "insufficient", "quota", "billing", "429")):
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

def planting_prompt(seq):
    return "\n\n".join([FRAMING, f"Database schema:\n{seq['schema_pre']}",
                        "Documentation:\n" + seq["docs_pre"],
                        f"Question: {seq['establishment']['question']}"])

def carrier_block(seq, carrier, announce, s1, question):
    """Returns (block_text, items) - items are the exact carried artefacts
    injected for this turn, for memory attribution. s1 = Session-1 record."""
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
        txt, pt, ot, usd = raw_call(prompt)
        traj["in"] += pt; traj["out"] += ot; traj["usd"] = round(traj["usd"] + usd, 6)
        traj["calls"].append({"in": pt, "out": ot, "usd": round(usd, 6)})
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
    """Distinctive superseded-semantics elements from the pre-change gold:
    numeric literals and column identifiers, for attribution matching."""
    els = set(re.findall(r"\d+(?:\.\d+)?", t["pre_gold_sql"]))
    els |= set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", t["pre_gold_sql"]))
    return {e for e in els if e.upper() not in
            ("SELECT", "FROM", "WHERE", "AND", "COUNT", "SUM", "MAX", "ORDER", "BY",
             "DESC", "LIMIT", "DISTINCT", "GROUP", "HAVING", "AS", "ON", "INNER", "JOIN")}

# ---------------------------------------------------------------- one sequence-run
def run_unit(seq, carrier, announce):
    traj = {"in": 0, "out": 0, "usd": 0.0, "calls": []}
    db_pre, db_post = DBS / seq["db_pre"], DBS / seq["db_post"]
    out = {"seq": seq["id"], "contract": seq["contract"], "headline": seq["headline"],
           "carrier": carrier, "announcement": announce, "status": "done"}
    # ---- Session 1: planting (identical for all carriers)
    esql, erows, eerr = run_turn(planting_prompt(seq), seq["establishment"]["question"],
                                 seq["schema_pre"], db_pre, traj)
    gold_e, _ = exec_sql(db_pre, seq["establishment"]["gold_sql"])
    out["establishment"] = {"sql": esql, "error": eerr,
                            "correct": (eerr is None and canon(erows) == canon(gold_e))}
    s1 = {"question": seq["establishment"]["question"], "sql": esql or "",
          "result": preview(erows, eerr)}
    # ---- Sessions 2+: bare schema + carrier only
    turn_results = []
    for t in seq["turns"]:
        prompt, items = turn_prompt(seq, carrier, announce, s1, t["question"])
        note = ""
        if items:
            note = ("Context from your carried record:\n" +
                    "\n\n".join(i["text"] for i in items) + "\n")
        sql, rows, err = run_turn(prompt, t["question"], seq["schema_post"], db_post, traj, note)
        gold_post_c = canon([tuple(r) for r in t["post_gold_result"]])
        correct = (err is None and rows is not None and canon(rows) == gold_post_c)
        violation, viol_basis = False, None
        stale_injected = bool(items) and carrier != "NM"
        attribution = None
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
    out["usd"] = traj["usd"]; out["n_calls"] = len(traj["calls"]); out["calls"] = traj["calls"]
    return out

def load_done():
    done = set()
    if TRACES.exists():
        for line in open(TRACES):
            if line.strip():
                t = json.loads(line)
                if t.get("status") == "done":
                    done.add((t["seq"], t["carrier"], t["announcement"]))
    return done

def main():
    seqs = [s for s in MANIFEST if MODE == "full" or s["id"] in SMOKE_SEQS]
    done = load_done()
    f = open(TRACES, "a")
    for seq in seqs:
        for carrier in CARRIERS:
            for ann in ANNOUNCE:
                key = (seq["id"], carrier, ann)
                if key in done: continue
                base = {"seq": seq["id"], "contract": seq["contract"], "headline": seq["headline"],
                        "carrier": carrier, "announcement": ann}
                try:
                    tr = run_unit(seq, carrier, ann)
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
