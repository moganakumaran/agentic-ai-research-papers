#!/usr/bin/env python3
"""Driver for the reduced local run: supervises llama-server + runner waves.

- Ensures the local server is up (starts it if needed; every start logged).
- Runs wave1 -> wave2 -> wave3 via runner_run.py; on runner exit 3 (server
  down) or other nonzero exit, relaunches server and resumes the runner.
- >3 genuine relaunches in any 2h window -> BLOCKED.json, halt.
- Runner exit 4 (floor stop) -> halt everything, status written.
- One planned resume test in wave 1: after >=50 completed units, terminate
  the runner once, verify no duplicate keys, relaunch (not counted as a
  genuine relaunch).
Writes driver.log, restarts.log, driver_status.json in this directory.
"""
import json, os, pathlib, subprocess, sys, time, urllib.request

HERE = pathlib.Path(__file__).parent
BIN = pathlib.Path.home() / "workspace/tools/llama.cpp/llama-b12853/llama-server"
GGUF = pathlib.Path.home() / "workspace/tools/models/qwen2.5-coder-3b-instruct-q4_k_m.gguf"
HEALTH = "http://127.0.0.1:11435/health"
WAVES = ["wave1", "wave2", "wave3"]
TOTALS = {"wave1": 960, "wave2": 120, "wave3": 960}

def log(msg):
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(HERE / "driver.log", "a") as f: f.write(line + "\n")

def rlog(msg):
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    with open(HERE / "restarts.log", "a") as f: f.write(line + "\n")
    log("RESTART: " + msg)

def status(state, **kw):
    d = {"state": state, "updated": time.strftime("%Y-%m-%dT%H:%M:%S%z"), **kw}
    (HERE / "driver_status.json").write_text(json.dumps(d, indent=1))

def server_ok():
    try:
        with urllib.request.urlopen(HEALTH, timeout=5) as r: return r.status == 200
    except Exception:
        return False

def start_server(reason):
    env = dict(os.environ)
    env["LD_LIBRARY_PATH"] = str(BIN.parent) + ":" + env.get("LD_LIBRARY_PATH", "")
    out = open(HERE / "llama_server_run.log", "a")
    p = subprocess.Popen([str(BIN), "-m", str(GGUF), "--host", "127.0.0.1",
                          "--port", "11435", "--alias", "qwen-coder-3b",
                          "-c", "8192", "-t", "4"],
                         stdout=out, stderr=subprocess.STDOUT, env=env,
                         start_new_session=True)
    rlog(f"llama-server started pid={p.pid} reason={reason}")
    for _ in range(60):
        if server_ok():
            log("server healthy"); return True
        time.sleep(5)
    log("server did not become healthy in 300s"); return False

def wave_completed(wave):
    cp = HERE / "checkpoint.json"
    if cp.exists():
        try:
            return json.loads(cp.read_text())["waves"][wave]["completed"]
        except Exception:
            return 0
    return 0

def dup_check(wave):
    path = HERE / f"traces_{wave}.jsonl"
    keys = []
    if path.exists():
        for line in open(path):
            if line.strip():
                t = json.loads(line)
                if t.get("status") == "done":
                    keys.append((t["seq"], t["carrier"], t["announcement"]))
    return len(keys) - len(set(keys))

def main():
    relaunches = []          # timestamps of genuine relaunches
    test_done = False
    if not server_ok():
        if not start_server("initial start (server was down)"):
            status("blocked", reason="server failed initial start"); return 1
    else:
        log("server already healthy at driver start")
    for wave in WAVES:
        status("running", wave=wave, completed=wave_completed(wave))
        while True:
            if wave_completed(wave) >= TOTALS[wave]:
                log(f"{wave} complete: {TOTALS[wave]} units"); break
            proc = subprocess.Popen([sys.executable, str(HERE / "runner_run.py"), wave],
                                    stdout=open(HERE / f"runner_{wave}.log", "a"),
                                    stderr=subprocess.STDOUT)
            # supervise: planned resume test in wave1
            while proc.poll() is None:
                time.sleep(20)
                if wave == "wave1" and not test_done and wave_completed("wave1") >= 50:
                    log("planned resume test: terminating runner at >=50 units")
                    proc.terminate()
                    try: proc.wait(timeout=30)
                    except Exception: proc.kill()
                    d = dup_check("wave1")
                    rlog(f"planned resume test: terminated runner; duplicate done-keys={d}; relaunching")
                    if d > 0:
                        (HERE / "BLOCKED.json").write_text(json.dumps(
                            {"reason": f"duplicate keys after resume test: {d}"}))
                        status("blocked", reason="duplicates after resume test"); return 1
                    test_done = True
                    break
            rc = proc.returncode
            if test_done and wave == "wave1" and rc is not None and rc < 0:
                continue  # we terminated it ourselves; relaunch loop
            if rc == 0:
                log(f"{wave} runner exited 0; completed={wave_completed(wave)}")
                break
            if rc == 4:
                log("FLOOR STOP from runner; halting all waves")
                status("floor_stop", wave=wave, completed=wave_completed(wave)); return 4
            # genuine relaunch path
            now = time.time()
            relaunches = [t for t in relaunches if now - t < 7200]
            relaunches.append(now)
            rlog(f"runner {wave} exited rc={rc}; genuine relaunches in last 2h={len(relaunches)}")
            if len(relaunches) > 3:
                (HERE / "BLOCKED.json").write_text(json.dumps(
                    {"reason": f">3 relaunches in 2h window at wave {wave}, rc={rc}"}))
                status("blocked", reason="relaunch budget exceeded", wave=wave); return 1
            if not server_ok():
                if not start_server(f"runner {wave} rc={rc}"):
                    status("blocked", reason="server restart failed", wave=wave); return 1
            status("running", wave=wave, completed=wave_completed(wave),
                   relaunches_2h=len(relaunches))
    status("complete", completed={w: wave_completed(w) for w in WAVES})
    log("ALL WAVES COMPLETE")
    return 0

if __name__ == "__main__":
    sys.exit(main())
