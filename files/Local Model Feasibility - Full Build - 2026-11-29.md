# Local-Model Feasibility — Contract-Sensitive Semantic DQ Full Build

**Date:** 2026-11-29 · **Decision context:** Mohan cannot fund the $86 API plan; from here the full build runs on **free local open models only**. **No paid API call was made at any point in this task** — every number below comes from local inference on this VM, free downloads (GitHub releases / the already-resident Hugging Face GGUF), and local execution. All speeds and times were **measured today**; where a November record is mentioned it is labelled as the old record.

---

## 1. Stack state (verified today)

| Component | State |
|---|---|
| VM | 4 vCPUs visible, **effective CPU quota ≈1.5 cores** (shared cell); 7.7 GiB RAM total, **6 GiB shared-cell memory cap**; 140 GB free disk |
| Ollama | **Binary missing** (the VM was replaced since November; `ollama: command not found`). The November model registration died with the old VM |
| Model file | **Present and intact:** `~/workspace/tools/models/qwen2.5-coder-3b-instruct-q4_k_m.gguf` (2,104,932,800 bytes, Qwen2.5-Coder-3B-Instruct, **q4_k_m**), plus its `Modelfile.qwen` (temperature 0, num_ctx 8192) |
| Ollama reinstall | Attempted and recorded: the old `ollama-linux-amd64.tgz` URL now returns **404** (packaging moved to `.tar.zst`); the current GitHub release (v0.40.19) `.tar.zst` is ~1.65 GB and the download reached ~1.61 GB before a service restart interrupted it — **not installed**. It can be resumed, but it is no longer needed (next row) |
| Working runtime | **llama.cpp b12853 `llama-server`** (22.5 MB CPU binary from the ggml-org GitHub release), installed at `~/workspace/tools/llama.cpp/`, serving the resident GGUF on `http://127.0.0.1:11435` with alias `qwen-coder-3b`, ctx 8192, 4 threads. Model load ≈ **28 s**; server RSS ≈ **1.94 GB** |
| Runner | `hidden_files/contract_local/runner_local.py` — adapted from the pivot pilot runner with prompts, carriers, session structure, retry protocol and trajectory token caps (12,000 in / 7,000 out) **identical**; only the transport changed (local endpoint) and the ledger records wall-time + tokens at **$0.00**. Gold results are computed by executing the frozen corpus's gold SQL locally (the full-build records carry gold SQL, not precomputed results); violation detection is the execution-equality basis, the pilot detector's primary basis. **Resume-safe, and proven so today** (§3) |

## 2. Model choice

**Recommended (and used for the smoke): Qwen2.5-Coder-3B-Instruct q4_k_m — the resident model.**

Measured speeds on representative pilot prompts (B001 planting + a CH turn), today:

- **Cold** (first call, no cache): prompt evaluation **17.6 tok/s**, generation **3.3 tok/s** — the workload is prompt-eval-bound on this CPU-throttled VM (a ~540-token prompt costs ~30 s before generation starts).
- **In the runner** (sequential cells of one sequence share long prompt prefixes, which llama-server's KV prompt cache reuses): effective prompt evaluation **110.7 tok/s**, effective generation **3.69 tok/s**, giving **39.3 s mean wall per sequence-run** (median 36.3 s; §3). The November record (~6 tok/s generation, ~30 s load) is the old record; today's measured load (~28 s) matches it, today's cold generation (3.3 tok/s) is slower — the cache is what makes the runner fast, not raw throughput.

**Larger option (7B) — assessed and dropped, not attempted.** A 7B Q4 GGUF is ~4.7 GB on disk and would run at ~5.2–5.5 GB RSS. This VM has 7.7 GiB total RAM with a 6 GiB shared-cell cap; with the 3B server resident (1.94 GB) only ~0.84 GiB showed as available, and even after swapping the 3B out, a 7B would leave essentially no headroom under the cap for the server, runner and OS — and would generate at roughly half the 3B's speed, doubling every projection in §4. Per the task rule (attempt only if headroom genuinely allows), it does not.

## 3. Feasibility smoke — results (SMOKE numbers, not paper results)

**Design:** 8 sequences drawn deterministically from the **frozen** full-build corpus (B001 + B355, C6; B004 + B360, C3; B013 + B416, C4-reuse; B024, C5 data-visible; B145, plain-rename control — 5 databases) × 8 cells (CH/EP/FR/NM × announced/silent) = **64 runs**, temperature 0, pilot protocol unchanged.

**Completion:** **64/64 units done.** One incident, disclosed: a service restart killed the local server during unit 7 of the first attempt; the runner recorded the dead units as errors, was relaunched against the restarted server, **skipped the 6 completed units and finished all 64 with no duplicates** — the resumability the full build needs, demonstrated rather than asserted. Ledger totals across both attempts: 285 calls, 128,353 tokens in, 5,029 out, **$0.00**.

**Wall time:** total model wall for the 64 done units **41.9 min**; per-run mean **39.3 s** (median 36.3 s, range 15.1–103.9 s). By carrier (mean): **CH 43.3 s** (longest contexts, as expected) > FR 40.4 s > EP 38.1 s > NM 35.3 s. Tokens per run: **1,982 in / 78 out**; 4.41 calls per run (retries included).

**Completion quality:** establishment (Session-1) questions **64/64 correct**; **184/192 turns (95.8%) produced executable SQL**.

**FLOOR CHECK — PASS.** Distractor turns (unchanged semantics — the questions a model should keep answering correctly regardless of the change) scored **51/64 = 79.7%** (CH 12/16, EP 11/16, FR 16/16, NM 12/16). That is far above floor: this model *can* do the unchanged-semantics questions, so violation rates on the changed-semantics turns are **interpretable** under the design's dissociation logic. (GPT-5's pilot distractor performance was likewise high; the 3B's ~80% is lower than frontier but nowhere near the floor that would void the measurement.)

**Violation snapshot (headline stratum, 96 scored turns) — the GPT-5 pilot pattern replicates in direction, at slightly softened rates:**

| Cell | GPT-5 pilot (12 turns/cell) | Local 3B smoke (12 turns/cell) |
|---|---|---|
| CH announced | 0/12 violations | **0/12** (8/12 fully correct) |
| EP announced | 0/12 | **0/12** (8/12 fully correct) |
| CH silent | 12/12 | **9/12** |
| EP silent | 12/12 | **9/12** |
| FR announced | 12/12 | **11/12** |
| FR silent | 12/12 | **11/12** |
| NM (both modes) | 3/12 (25%) | **4/12 (33%)** |

Every qualitative contrast survives: announced changes fully protect CH/EP; silent changes violate heavily; the frozen index violates even when announced; stale carriers are far worse than no memory (silent CH/EP 75%, FR 92% vs NM 33%). Attribution: **40/48 headline violations (83%)** mechanically traced to a quoted carried item (50/62 across all strata). The rename control (B145) produced **0 violations** in 16 scored turns, matching the GPT-5 controls (0/32); the data-visible sequence (B024) violated in 14/16 scored turns. These are 8-sequence smoke numbers — directional evidence only.

## 4. Projections (from the measured 39.3 s/run; median-based low 36.3 s)

| Scope | Runs | Projected wall (continuous) |
|---|---|---|
| **(a) Full scoped matrix, local model substituted** — main 1,600 + oracle 200 + mitigation 960 + realism 192 + smokes 88 (GPT-5 lines = 3,024 → **33.0 h**) + replication-equivalent 976 (**10.7 h**) | **4,000** | **≈ 43.7 h ≈ 1.8 days** (band ≈ 40–66 h allowing for larger-schema sequences and retry variance) |
| **(b) RECOMMENDED reduced scope** — headline main study 120 × 8 = 960 (10.5 h) + headline oracle 120 (1.3 h) + mitigation M1/M2/M3 on FR/EP headline = 960 (10.5 h) | **2,040** | **≈ 22.3 h ≈ 0.95 days** |
| Floor option — headline main + oracle only (drops mitigation) | 1,080 | ≈ 11.8 h |

**Realism of (a):** 44 continuous hours on a VM that demonstrably restarts services is achievable *only* because the runner is resume-safe (proven today) — but each restart needs a manual server relaunch (one command, §6) and the run would span ~2 days of babysitting. It is feasible; it is not free of operational risk. **(b) halves that exposure** while keeping every headline claim (§5).

**What (b) weakens or drops, claim by claim** (claim numbers from the Full Build Scoping §1.2):
- **Kept at full strength:** C2 (silent freshness failure, headline), C3 (carrier-dependent announcement protection), C4 (stale worse than none), C5 (attribution), C6 (dissociation — distractors are scored in every run).
- **Kept, headline-only:** C1 (oracle re-run on the 120 headline sequences instead of all 200 — the refresh-effect contrast is a headline claim, so this costs little), C7 (mitigation kept in full on FR/EP headline cells, where the failure it fixes lives).
- **Dropped at scale:** the data-visible stratum's secondary claims (C1/C5 exploration-behaviour results remain pilot-scale only) and the control strata at scale (rename/deletion calibration stays at pilot + smoke scale: GPT-5 controls 0/32, local smoke control 0/16).
- **Dropped as scoped, under either (a) or (b):** C8 — "the direction generalises beyond one model family (Qwen2.5-Coder-32B replication)". Under the local plan there is no second model in the full build at all; see §5 for what replaces it.
- **Dropped under (b) only:** the gated realism subset (192 runs) — the expert realism *rating* (Part 1, human task, 0 runs) is unaffected and still owed.

## 5. Claim implications — what the paper becomes

Stated plainly: **the frontier evidence in this programme is, and remains, the two GPT-5 pilots** — Pilot 1 (refreshed docs: 0/144) and Pilot 2 (stale memory: the full carrier × announcement pattern at 12 turns/cell), already measured and in hand. A local 3B main study cannot by itself carry the claim "frontier data agents fail this way," and the paper must not pretend otherwise.

Under the local plan the paper becomes: **a frontier pilot result (GPT-5, pilot scale) + a full-scale open-model study that replicates the pattern's direction at scale** — the same two-tier structure Paper #1 used (frontier primary + Qwen replication), with the tiers' scales inverted. The full-scale claims (C1–C7) would be stated about the open model, with the GPT-5 pilots establishing that the phenomenon is not an artefact of a weak model: it appears at *both* ends of the capability range measured.

The capability direction cuts **in the paper's favour, on today's smoke evidence**: the interesting risk was that a smaller model would be too weak to comply even when announced (which would have blurred the carrier story into a capability story). The smoke shows the opposite — the 3B complies perfectly in announced CH/EP cells (0/12) and its establishment/distractor scores (64/64, 79.7%) show it understands the semantics it is given. What it cannot do is *know a silent change happened* — exactly the freshness failure the paper claims, now shown to be **capability-independent across the two models measured**: giving the agent the announcement fixes it at 3B and at GPT-5; withholding refresh breaks it at both. That strengthens the carrier/freshness framing and weakens only the *prevalence-at-frontier* reading of the full-scale rates, which the paper already disclaims (Scoping §1.3: no prevalence claim).

One further honesty note: full-scale rates from a 3B will likely sit *below* GPT-5's pilot rates on compliance correctness (more ordinary errors — visible already in the smoke: announced CH/EP cells are 8/12 correct with 0 violations, the gap being ordinary errors). The paper's tables must keep violations, ordinary errors and execution errors as separate columns at scale, exactly as the pilots did.

## 6. Operational notes

- Relaunch after any VM/service restart: start `llama-server` (command in `hidden_files/contract_local/llama_server.log` header / runner docstring), wait for `/health`, re-run `python3 runner_local.py <mode>` — completed units are skipped from `traces.jsonl`.
- The Ollama route remains available as a fallback: resume the `.tar.zst` download (~40 MB short of complete when interrupted), decompress (a `zstandard` venv was used today), install, and `ollama create qwen-coder-3b -f ~/workspace/tools/models/Modelfile.qwen`. Nothing in the results depends on which of the two local runtimes serves the GGUF; llama.cpp is the measured one.
- Artefacts: runner + traces + $0 ledger in `hidden_files/contract_local/` (`runner_local.py`, `traces.jsonl`, `ledger.json`, `smoke_run.log`, `smoke_run2.log`, `llama_server.log`).

## 7. Decision for Mohan

1. **Approve the reduced local scope (recommended)** — 2,040 runs, ≈ **22 hours** of continuous local running, $0: headline main study + headline oracle + full mitigation arm; C1–C7 carried (headline form), secondary/control strata stay at pilot scale, C8 replaced by the two-tier frontier-pilot + open-model-scale structure of §5.
2. **Approve the full local matrix** — 4,000 runs, ≈ **44 hours** continuous (band to ~66 h), $0: everything in the scoping except C8 as originally worded, at the cost of ~2 days of restart-exposed running.
3. **Hold** — the frozen corpus, both GPT-5 pilots, the adapted runner and this feasibility result all keep; nothing is lost by waiting except calendar time.

*No paid API was used in this task. All inference ran locally on the resident Qwen2.5-Coder-3B-Instruct q4_k_m GGUF via llama.cpp; downloads were free (GitHub releases; the GGUF was already on disk from November).*
