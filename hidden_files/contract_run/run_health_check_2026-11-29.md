# Run health check — reduced local run (2,040 runs, $0)
Checked Sun 2026-11-29 ~19:52 PT (2026-11-30T03:52Z) by proactivity research.
No action needed; do not message Mohan on this alone — the waves report when complete.

## Status (from contract_run/checkpoint.json, updated 2026-11-30T03:52:20Z)
- Wave 1: 100 / 960 units done. Waves 2 (0/120) and 3 (0/960) not started.
- llama-server (Qwen2.5-Coder-3B q4_k_m, pid 2800) running; runner_run.py wave1 running (pid 3755).
- Pace: 4,017 wall-seconds for 100 units = ~40.2 s/unit (projection was 39.3 s).
  Remaining 1,940 units ≈ 21.6 h → all waves done ~Mon 2026-11-30 ~17:30 PT.
  Wave 1 ends ~05:25 PT Mon; wave 2 ~06:45 PT Mon; wave 3 ~17:30 PT Mon.
- Ledger: $0.00, 480 calls, 216,290 tokens in / 11,001 out.

## Restart events (from restarts.log / driver.log)
- 03:21:33Z UNPLANNED: driver, server and runner all found dead at check; wave-1
  traces preserved at 47/960. Relaunched; resume worked as designed.
- 03:24:58Z PLANNED resume test: runner terminated at >=50 units; duplicate
  done-keys = 0 on relaunch. Resume-safety now proven on the real run, not just smoke.
- Only 1 genuine relaunch in the window — well under the >3-in-2h BLOCKED threshold.
  No FLOOR_STOP.json / BLOCKED.json present (checked implicitly: state "running").

## Interim tallies — NOT findings, do not quote as results
- Cumulative distractor accuracy 54/100 = 0.54. The floor stop is a ROLLING
  last-200 scored distractor turns < 50% (run_protocol_note.md), so with only 100
  units the window is not even full and nothing is near triggering. First units are
  pilot seeds + ascending IDs (selection.json), i.e. ordered, not a random sample.
  Smoke distractor accuracy was 79.7% on 64 runs — not comparable to this early slice.
- Per-cell scored/violation tallies at 100 units directionally match the GPT-5 pilot
  (silent CH/EP high violations, announced CH/EP low, FR high both modes), but n is
  ~12–13 sequences and no CIs were computed — do not report these numbers to Mohan.

## What to watch
- If the driver halts (FLOOR_STOP.json / BLOCKED.json) or checkpoint.json stops
  advancing, that — not this note — is the moment to tell Mohan.
- Otherwise report per the launch message: per-carrier rates with CIs, mitigation
  verdicts, claim-by-claim mapping, when the waves complete (~Mon evening PT).
