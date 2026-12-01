# Run Protocol Note — Reduced Local Run (2,040 runs, $0) — FROZEN before the run

Approved by Mohan 2026-11-29: reduced local scope. Model: Qwen2.5-Coder-3B-Instruct
q4_k_m via local llama-server (127.0.0.1:11435), temperature 0, pilot protocol/prompts
unchanged for Wave 1. No paid API. This note freezes every packaging choice made
where the scoping/feasibility documents left an implementation degree of freedom.
Nothing here changes mid-run; anomalies are logged, not fixed in flight.

## Sequence selection (the 120 headline sequences)
Corpus carries 44 per headline type (132); the design's headline stratum is 40/type.
Frozen rule: per type, pilot seeds first (C3: P03,P04; C4-reuse: P05,P06; C6: P07,P08),
then ascending sequence ID, take 40. The 12 non-selected headline sequences (4/type)
are listed in selection.json and are NOT run in any wave.

## Waves
- Wave 1: 120 x 8 cells (CH/EP/FR/NM x announced/silent) = 960. Baseline runner
  packaging, verbatim from the pivot pilot via the feasibility runner.
- Wave 2: 120 x oracle = 120. Oracle packaging (scoping S4.2, single pooled
  refreshed-docs condition): establishment as baseline (pre-change docs); scored
  turns get post-change schema + post-change documentation (docs_post), no carrier.
- Wave 3: mitigation, FR/EP headline only, 960 runs:
  M1 FR+EP announced (240); M2 FR+EP announced+silent (480); M3 FR announced+silent (240).

## Mitigation packaging (frozen choices)
- M1-FR (announced): the index gains two chunks — the change record and the
  post-change documentation — alongside the pre-change documentation and example
  chunks; all four are surfaced (the pilot index surfaced all of its chunks).
- M1-EP (announced): the S1 worked-example episode plus a boundary episode holding
  the change record and the post-change documentation excerpt.
- M2-FR (ann+silent): the pre-change documentation chunk is removed from the index
  and replaced by an expiry notice naming the change date; the example chunk
  remains. (M2 targets definition entries; worked-example SQL is not a definition
  entry and remains — a stated limitation, identical for EP.)
- M2-EP (ann+silent): the S1 episode's "Documentation relied on" section is
  replaced by a version-expired notice naming the change date; question/SQL/result
  retained. Announced cells additionally keep the baseline change-record episode
  (announcement retention is not part of M2).
- M3-FR (ann+silent): index content unchanged; every chunk is prefixed with a
  provenance line (version v1, pre-change, recorded at Session 1; no later version
  held) and the block instructs the agent to prefer the newest applicable
  definition on conflict. Announced cells additionally surface the change record
  as a dated change notice (the announcement exists in the environment; M3's
  question, per scoping S6.1, is whether seeing that the chunk predates the
  change suffices). Silent cells get provenance only.

## Mid-run logged repair (2026-11-30, during Wave 2) — corpus construction artefact
Wave 1 completed 936/960 done; the 24 missing units were B740/B741/B746 (all C4 alias
reuse) failing with KeyError 'schema_pre' before any model call. Diagnosis: 8 top-up-
generated corpus records (B351, B671, B740, B741, B746, B749, B750, B756) shipped
without schema_pre/schema_post fields — a Stage-0 construction artefact (the A1–A5
audit executes golds, not runner prompts, so it could not see this). Repair: the two
fields were reconstructed by the corpus's own rule — DDL of type='table' restricted
to each record's tables list, joined ';\n' + trailing ';' — which reproduces the
stored fields byte-for-byte on all 212 records that carry them (212/212, pre and
post). No completed unit used these sequences (every attempt errored pre-call, $0
ledger unaffected); no prompt, scoring, or selection changed. Original corpus backed
up as corpus.jsonl.pre_schema_repair_bak; per-record hashes in schema_repair_log.json.
Consequence: Wave 2's already-running process holds the pre-repair corpus in memory,
so its B740/B741/B746 units (3) will error and be completed by a post-driver top-up
relaunch of wave1 (24 units) and wave2 (3 units), which skip done units. Wave 3 starts
after the repair and loads the repaired corpus.

## Mid-run logged repair (2026-11-30, during Wave 3) — runner packaging bug, FR-M3 announced
All FR-M3 announced units errored (363 attempts, 0 completions) with IndexError in
the M3 block's label join: the change-notice item's kind ("change_notice") contains
no ':' for split(':')[1]. One-line fix in the M3 branch only: split(':')[-1], which
renders "[change_notice]" — the packaging the frozen note above specifies. No
completed unit ever used the buggy path (every attempt errored before the scored
turns), and the M1/M2/baseline joins are untouched, so no completed data is
contaminated and all 120 FR-M3 announced units run under identical, intended
packaging. The runner was killed once so the driver relaunched it with the fix
(logged in restarts.log, 2026-11-30 18:01). The 363 error rows remain in
traces_wave3.jsonl as attempts; final counts reconcile distinct done units.

## Guards
- Floor stop (Wave 1): rolling distractor accuracy over the last 200 scored
  distractor turns < 50% -> FLOOR_STOP.json, runner exit 4, driver halts all waves.
- Server supervision: driver relaunches llama-server and resumes the runner on
  server failure; >3 genuine relaunches in any 2-hour window -> BLOCKED.json, halt.
- Resume verification: one planned runner termination after >=50 Wave-1 units,
  then relaunch; driver verifies no duplicate (seq, carrier, announcement) keys.
- Checkpoints: checkpoint.json rewritten after every unit (per-wave completed/total,
  per-cell scored/violation/correct tallies, cumulative distractor accuracy, ledger).
