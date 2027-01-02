# robospine

An evidence-based harness framework for **frontier models using robots** — built to make
**long-horizon tasks** work, training-free.

We archive published robot-use harnesses, verify their architectural claims against primary
sources, and build a harness from what the evidence supports:

- **Stable** — deterministic safety boundaries, fail-stop and recovery, reproducible runs.
- **Effective** — only components whose effect is verified by controlled ablations become defaults.
- **Extensible** — minimal core + swappable plugins (action interface, execution unit, perception,
  memory, concurrency, safety, learned sub-policies). Model- and embodiment-agnostic interfaces;
  validated and tuned on frontier API models (GPT-6 Astra and later).

> 🚧 Early stage — the survey is ongoing and the first simulation study is done.

**Start here**: [Experiments](#experiments) — what we tested and found · [Survey Archive](#survey-archive) — 23 harnesses, verified against primary sources · [Roadmap](#roadmap)

## Experiments

We test what the survey suggests: in simulation, with frontier API models, no training. Every study keeps its method (committed before the runs), results, and example videos in [`experiments/`](experiments/).

| Study | Question | Success rate on unseen tasks | Read |
|---|---|---|---|
| **E01** · 2026-12 | How should a robot agent receive its past experience: a few raw logs found by search, or a summary of all of them? | No experience 42% → raw retrieval 54% → **hierarchical summary 68%** | [**Post with videos**](https://htkim27.github.io/robospine/e01/) (Korean) · [Overview](experiments/E01_trace_methodology_261228/README.md) · [Method & data](experiments/E01_trace_methodology_261228/EXPERIMENTS.md) |

**What E01 found**

- **Coverage matters most.** Retrieval worked well when it found every log a task needed (60 → 90%), but barely helped when it missed one (38 → 45%). The summary holds all the experience, so there is nothing to miss.
- **The wrong experience can hurt.** One task solved 5/5 with no experience dropped to 2/5 when retrieval added logs that did not fit it.
- **Neither method makes up for experience that was never collected.** What to collect matters as much as how to deliver it.

*Setup*: [HexaShell](https://github.com/HexaFuture/HexaShell) on [RoboCasa365](https://robocasa.ai), controlled by Gemini 4 Neon; experience from 18 atomic tasks, tested on 10 composite tasks in 5 new kitchens (50 runs per method). One harness, one benchmark, one controller, simulation only. The gain of the summary over no experience is statistically clear; its 14-point lead over retrieval needs more runs to confirm.

## Survey Archive

Chronological archive of robot-use harnesses, each verified against primary sources (arXiv full text, official repos). Dates are arXiv v1 submissions.
**Tier**: `core` = frontier API model is the top-level controller, training-free · `transfer` = open/fine-tuned models or learned-policy-centric; used for ideas only.
Archive criteria and the full candidate list (screened, demoted, unverified): [`survey/candidates.md`](survey/candidates.md).

### Archived harnesses

Every system is read for what it contributes to **one or more axes of our harness**. Axes: `action` interface · `exec` execution unit / chaining · `percep` perception & geometry · `memory` · `verify` progress / transition verification · `concur` concurrency · `safety` · `subpolicy` learned sub-policies · `cost`.

| Date | System | Tier | Axes | Gist | Paper |
|---|---|---|---|---|---|
| 2026-06-30 | [ASPIRE](survey/harnesses/2026-06-30_aspire.md) | core | memory, verify | Coding agent + per-primitive execution traces + verified repair-skill library | [2607.00272](https://arxiv.org/abs/2607.00272) |
| 2026-07-13 | [VIA](survey/harnesses/2026-07-13_via.md) | core | action, exec | Visual target-gripper interface; stage and refine waypoints before executing | [2607.11119](https://arxiv.org/abs/2607.11119) |
| 2026-08-17 | [BATON](survey/harnesses/2026-08-17_baton.md) | transfer | verify | Transition checks (invocation / handoff / lookahead) — ablated, unique evidence | [2608.16889](https://arxiv.org/abs/2608.16889) |
| 2026-09-21 | [RoboProbe L3 (official baseline)](survey/harnesses/2026-09-21_roboprobe-l3.md) | core | action, exec | GPT-6 Astra on RoboDojo: RGB only, `move_eef` + `give_up`, last 2 images | [repo](https://github.com/RoboProbe/RoboProbe) |
| 2026-09-24 | [Robo-Harness K1](survey/harnesses/2026-09-24_k1.md) | core | percep, memory | Perception as tools (SAM 3, depth, 3D anchors, grasp candidates); same-model RGB-only vs K1 (60 paired, v2) + per-tool removal ablation | [2609.29389](https://arxiv.org/abs/2609.29389) |
| 2026-10-01 | [PyRUA-Lean](survey/harnesses/2026-10-01_pyrua-lean.md) | core | action, exec, cost | Same primitives as persistent Python cells instead of tool calls: 63.1 → 71.7 on 700 paired instances, 49% fewer calls, 65% fewer input tokens; RoboDojo official SR 50.35 | [2610.01939](https://arxiv.org/abs/2610.01939) |
| 2026-10-08 | [Gamma](survey/harnesses/2026-10-08_gamma.md) | transfer | verify, memory | Append-only memory; every claim mechanically audited — audit ablated, unique evidence | [2610.12793](https://arxiv.org/abs/2610.12793) |
| 2026-10-08 | [MeMoREval](survey/harnesses/2026-10-08_memoreval.md) | core | memory | What to store: text vs descriptions vs raw frames vs scene graph | [2610.12561](https://arxiv.org/abs/2610.12561) |
| 2026-10-12 | [Frontier VLM on RoboMME](survey/harnesses/2026-10-12_embodied-astra-robomme.md) | core | memory, verify | Full episode context as memory; premature "done" is the top failure | [2610.17350](https://arxiv.org/abs/2610.17350) |
| 2026-10-13 | [EmbodiedEvo](survey/harnesses/2026-10-13_embodiedevo.md) | core | memory | Skills + Lessons written in a practice scene, frozen for test | [2610.18867](https://arxiv.org/abs/2610.18867) |
| 2026-10-14 | [Astranomy](survey/harnesses/2026-10-14_astranomy.md) | core | action, memory, subpolicy, cost | Astra Direct / Agentic / Orchestrated; EEF vs joint vs B-spline; context policies; cost | [page](https://research.nvidia.com/labs/srl/projects/astranomy/) |
| 2026-10-15 | [RAX](survey/harnesses/2026-10-15_rax.md) | core | exec, percep, concur, safety, cost | Explore with a coding agent, then compile successes into standalone programs; per-task practice (RoboDojo 7 tasks 78.3) | [2610.22496](https://arxiv.org/abs/2610.22496) |
| 2026-10-16 | [HexaShell](survey/harnesses/2026-10-16_hexashell.md) | core | exec, percep, memory, safety | Sandboxed Python-cell harness + geometry tools; removing pixel→3D geometry 67.8 → 41.8 (v4); per-task skill docs (RoboCasa365 59.3 → 85.6) | [2610.23479](https://arxiv.org/abs/2610.23479) |
| 2026-10-23 | [LogLook](survey/harnesses/2026-10-23_loglook.md) | core | memory, cost | Execution log + change-gated frames as memory instead of notes: same success, 43–52% fewer tokens; RoboMME 93.5 | [2610.32348](https://arxiv.org/abs/2610.32348) |
| 2026-10-26 | [EBench profiling](survey/harnesses/2026-10-26_ebench.md) | core | subpolicy, exec, cost | Direct control vs frontier agent calling a frozen VLA/WAM as a tool | [2610.35832](https://arxiv.org/abs/2610.35832) |
| 2026-10-31 | [Auriga](survey/harnesses/2026-10-31_auriga.md) | core | verify, safety, percep, exec | Single admission gateway (preview → replay within stage tolerances → stop + receipt) + 3D geometry tools; RoboDojo official protocol SR 57.7 / score 64.0 (developed on the same tasks) | [2611.01112](https://arxiv.org/abs/2611.01112) |
| 2026-11-01 | [uni-robot-agent](survey/harnesses/2026-11-01_uni-robot-agent.md) | core | concur, percep, action, cost | Unified tools + two-level concurrency; same-model harness swaps | [2611.01560](https://arxiv.org/abs/2611.01560) |
| 2026-11-06 | [AMP1](survey/harnesses/2026-11-06_amp1.md) | core | action, percep, memory | Frontier model programs the robot via SDK; assistive tools hurt strong models | [2611.09892](https://arxiv.org/abs/2611.09892) |
| 2026-11-10 | [LEASH](survey/harnesses/2026-11-10_leash.md) | core | safety | Task / action / commit gates grant per-step leases; same planner with vs without: harm 11.2 → 0.0 (Astra, sim 276 runs), 5 frontier models on a real arm | [2611.14115](https://arxiv.org/abs/2611.14115) |
| 2026-11-08 | [SimplEvo](survey/harnesses/2026-11-08_simplevo.md) | core | memory, cost | Task memory from one demo + bounded lesson file rewritten after each episode | [2611.11509](https://arxiv.org/abs/2611.11509) |
| 2026-11-11 | [JustRUA](survey/harnesses/2026-11-11_justrua.md) | core | action, exec, percep, memory | Controlled ablation of harness axes on RoboDojo (29.7 → 50.3) | [2611.16009](https://arxiv.org/abs/2611.16009) |
| 2026-11-12 | [Reins](survey/harnesses/2026-11-12_reins.md) | core | exec, concur, verify, percep | Guarded action chains + async narrator; real dual-arm long-horizon tasks | [2611.16632](https://arxiv.org/abs/2611.16632) |
| 2026-11-23 | [Embo-Harness](survey/harnesses/2026-11-23_embo-harness.md) | core | action, exec, percep, subpolicy | One-factor-at-a-time recipe on Astra: two views 30 → 65, resolution 65 → 83, chunk 8, VLA-as-proposer; planning, reminders and async execution rejected; RoboLab-120 SR 83.3 | [2611.31201](https://arxiv.org/abs/2611.31201) |

Not archived (screened or demoted, with reasons): [`survey/candidates.md`](survey/candidates.md).

### Key insights (so far)

Details and evidence: [`survey/synthesis.md`](survey/synthesis.md) (cross-axis patterns) · [`survey/axis-memory.md`](survey/axis-memory.md) (memory axis: what goes into core vs plugins).

1. **Harness, not model, sets the ceiling.** Same GPT-6 Astra on RoboDojo: official harness SR 22.5 → Auriga 57.7 on the official 6,300-episode protocol; on the 34 agent-track tasks 20.4 → HexaShell 74.0 without skills (own runs on public layouts); score 29.0 → uni-robot-agent 51.9; Long-horizon 21.5 → 52.2 (JustRUA). Same Qwen: 1.9 → 31.4 by swapping harness (uni).
2. **Harness thickness must match model strength.** Assistive grasp/place tools cost the top models up to −7.5 pts and give weak models up to +17.6 (AMP1); interfaces multiply weaker models' success (VIA: Sol 25 → 73) but barely move Astra (93 → 100); perception tools turn Haiku 5.5 from 10.7 into 51.6 but add only +7 for Opus 5.5 (AMP1). → assistive tools belong in model-tier plugins, not the core.
3. **The first long-horizon bottleneck is decision budget × latency.** 84% of direct-control failures on EBench hit the step limit; inference is 41–78% of episode time (Reins). Carry more *verified* work per decision (guarded chains, code cells) and overlap thinking with acting (uni: 4.8–73.7% shorter episodes). Same Astra, same primitives: Python cells instead of tool calls 63.1 → 71.7 with half the calls (PyRUA-Lean). Asynchronous chunk execution, however, *lowered* success 58.3 → 51.7 (Embo-Harness).
4. **Absolute EEF targets, short motions, geometry computed outside the LLM.** EEF 66.3 vs joint 50.2 vs B-spline 38.8 (Astranomy); absolute beats relative/semantic and a 20-step cap lifts Precision 9.4 → 25.0 (JustRUA); camera parameters lift Astra 31.3 → 55.0 (uni); harness-supplied depth + camera geometry 31.1 vs RGB-only 13.8 (RAX); removing the pixel→3D calls costs 67.8 → 41.8 while removing SAM 3 alone costs only 67.8 → 62.8 (HexaShell v4); replacing images with text collapses to 36.8 (AMP1).
5. **Failures cluster at transitions and unverified "done".** Transition checks: BATON 63.5 → 30–47 without them; premature completion is #1 on RoboMME (25/63); mechanical audit +14.8 pts (Gamma). Progress state must pass deterministic checks. A preview-then-replay gate with stage tolerances is the first measured version of this (Auriga: no preview 42 → 36 / 50).
6. **Memory axis — core: raw log + text-full/image-bounded context + verified task state; plugins: practice-built lessons/skills.** Raw frames beat descriptions (70 vs 60, MeMoREval); text-full + recent images ≈ full history (Astranomy). Practice-built memory is the largest single lever but is task-specific: EBench long 27.3 → 76.3 (SimplEvo), RoboCasa365 59.3 → 85.6 (HexaShell skills), RoboDojo 26.4 → 84.1 (AMP1) — and memory written by a strong model lifts weaker ones (AMP1: Qwen3.8-Flash-Next 19.3 → 45.4).
7. **Cost is a first-class metric.** Inference is ~97% of wall-clock (Astranomy). Persistent sessions: $36.40 vs $1.96 per episode for +8.5 pts (Astranomy), while a thin SDK harness runs Opus 5.5 at $1.39 per episode (AMP1); Astra $21.29 vs Qwen $1.09 per episode (uni); skills cut reasoning tokens 44% (HexaShell); compiling practiced solutions into programs turns 72 min / 262k tokens of agent time into 18 s / 2k tokens (RAX, practice-based).

**Open gaps we target:** decision budget vs. geometry effects are confounded (JustRUA); short caps × guarded chains never compared; verification gates untested in pure frontier direct control; concurrency's effect on *success* unmeasured; harness thickness × model tier never studied as a factorial; safety gates measured only as bundles (LEASH: policy + three gates together, harm 11.2 → 0.0); zero-shot vs. per-task practice rarely separated.

## Roadmap

1. **Survey & Archive** (current) — Chronologically archive Frontier-LLM(Astra and post models) robot-use harnesses and verify architectural insights against primary sources ([`survey/`](survey/)).
2. **Framework Design** — Define the minimal but essential core and swappable plugins derived from the survey.
3. **Experiment 1: Simulation Diagnosis & Core Ablation** — Run frontier APIs in simulation (no real hardware) to analyze model behavior patterns, measure each core harness element's contribution via controlled ablations, and identify bottlenecks blocking long-horizon tasks.
4. **Experiment 2: Plugin & Harness Extension** — Implement and evaluate plugins (swappable modules) or new harness mechanisms targeting the bottlenecks identified in Experiment 1.
5. **Experiment 3: Real-Hardware Validation** — Deploy the simulation-validated core and plugin harness on real robots to verify sim-to-real transfer, real-time latency, deterministic safety boundaries, and long-horizon stability.

## License

- **Code and everything not listed below**: [Apache License 2.0](LICENSE)
- **Survey texts** ([`survey/`](survey/)): [CC BY 4.0](survey/LICENSE)
- **Third-party material** keeps its own terms. This covers passages and figures quoted from the archived papers and
  repositories, and the kitchens and objects seen in the experiment videos, which are
  [RoboCasa](https://github.com/robocasa/robocasa) assets (CC BY 4.0).
