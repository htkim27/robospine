# robospine

> **Session start:** read `HANDOFF.md` first — it holds the current state, next tasks, and working notes from the previous session.

## Project Purpose (Always Keep in Mind)

**Archive** published LLM robot-use harness efforts, and on that evidence base, build the **most stable, effective, and extensible harness framework**.
The ultimate goal is to build a **harness that enables long-horizon tasks** and achieves SoTA on benchmarks.

- **Stable**: Deterministic safety boundaries, fail-stop and recovery mechanisms, reproducible execution.
- **Effective**: Only include components in the default configuration whose effects are verified by controlled experiments.
- **Extensible**: Minimal core + swappable design axes (action interface, execution unit, perception, memory, concurrency, safety, sub-policies). Model-agnostic and embodiment-agnostic.

Every decision should be judged by: "Is this grounded in archived evidence, and does it contribute to the three criteria above?"

## Focus: Frontier Models Using Robots

The target is **frontier API models (GPT-6 Astra and later: Sol, Opus 5.x, Gemini 4, ...) operating robots through a harness**, training-free. Not training VLAs or other learned policies.

- **Survey scope**: tag every archived system as
  - `core` — a frontier API model is the top-level controller in the action path and the system works without training. Primary evidence for core defaults and experiment design.
  - `transfer` — open/fine-tuned models, learned-policy-centric systems, or methods without an LLM loop. Use only for ideas that can move into the harness layer (plugin candidates, design principles); never compare their numbers directly.
- **Learned sub-policies (VLA/WAM)** are an optional plugin axis, not part of the core.
- **Experiments**: simulation first, frontier APIs; report cost and latency alongside success, since API inference dominates episode time.
- **Fairness**: separate zero-shot results from per-task practice/adaptation (e.g., memory built on training layouts) and report the practice budget.
See `survey/` for the survey archive and `README.md` for the project roadmap.

## Survey Writing Focus

Every survey entry (`survey/harnesses/`) is about **how the harness is built** for a frontier model using a robot, in as much detail as the sources allow.
- Primary: which harness choices were made (per axis, down to tools, arguments, units, prompts, limits), which problem each choice targets, and what it achieved on benchmarks.
- Isolate the harness effect: separate gains from harness components vs. model, practice budget, or protocol; grade each comparison by how well it is controlled.
- Other paper insights: only the essentials, a few lines.

## Experiments

Read `experiments/TODO.md` before experiment work and update it whenever the state changes. Full rules: `experiments/README.md`.

- A study is one set of research questions (`experiments/E01_<name>_<yymmdd>/`); its parts are `E01_01_<name>/`. Create both with `experiments/exp`, which numbers them.
- Write and commit the method (`EXPERIMENTS.md`, `config.yml`) before running.
- Numbers come only from `results.csv`; `exp report` writes the result tables. Never type them by hand.
- Keep failed and interrupted runs. A run without a video and a trace is not complete.
- Traces hold everything that can be had (thinking, text, code, results, motions, states), unselected and without our comments, in one format for `agy` and API runs.
- Never change a finished experiment: a changed condition gets a new number.
- Run `experiments/exp check` before saying an experiment is done.
- Harness versions are locked in `harnesses/`; build Python environments with uv only.

## Working Rules

- Verify numbers and claims against primary sources (arXiv full text, official repos) and tag verification status (`found` / `abs` / `abs+` / `full*` / `full`; definitions in `survey/README.md`).
- Do not use secondary articles, vendor blogs, or LLM-generated reports as evidence.
- Do not include Claude attribution lines in commit messages or PRs.
