---
name: survey-write
description: Write or rewrite a robospine harness entry (survey/harnesses/*.md) in the house format — decision-centric analysis of how a frontier-model robot harness is built, which problem each design choice targets, and how much of the result is really the harness. Use whenever an entry is created (after survey-triage decides "Archive"), reformatted, deepened, or refreshed with new sources, or when the user asks to "write up", "정리", "다시 작성", "형식 맞춰" a harness/paper in the survey.
---

# survey-write

A harness entry answers three questions, in this order:
1. **What did this harness bet on?** (its design choices, per axis, down to tools, arguments, limits, prompts)
2. **What problem does each choice solve, and is its effect actually isolated?** (graded evidence)
3. **What did it achieve, and what do we take from it?**

Everything else (paper story, related work, side findings) is either cut or kept to a few lines in the appendix. The reader should get the harness's identity from the first screen: TL;DR + 하네스 카드.

## 0. Load context
- `CLAUDE.md` (purpose, Survey Writing Focus, evidence rules), `survey/harnesses/_template.md` (the format).
- Exemplars to imitate: `2026-11-12_reins.md` (real robot, no code, figure-only numbers), `2026-11-11_justrua.md` (ablation study, many alternatives), `2026-09-21_roboprobe-l3.md` (baseline harness, code vs paper conflicts).
- The existing entry, if rewriting: keep every verified fact; nothing is dropped silently.

## 1. Gather harness internals (primary sources only)
Read through the `web-fetch` agent; several calls in one message run in parallel. The previous entry usually lacks harness detail, so a rewrite almost always needs a fresh read. Ask for:
- **Paper full text** `https://arxiv.org/html/<id>`: tell the agent it truncates at ~40k chars and must move offsets to the end, **appendices included** (prompts, tool tables and limits live there).
- **Code** when public: README, tool/schema definitions, system prompt, agent loop, context policy, limits, safety checks. `raw.githubusercontent.com` gives file contents.
- **Project page**: figure captions, per-task tables.
- Labels: every item `VERIFIED (location)` or `UNVERIFIED`; quotes under 125 chars; never "section missing" unless the end was reached; list what was read.
- **Figure-only numbers**: when the agent cannot read a figure, it can still fetch the image URL (`.../html/<id>v1/<fig>.png`, project-page `img/`). The harness saves the bytes under the session `tool-results/` folder, and you read the image yourself with Read.
- Checklist of what to extract: controller model + settings + runtime; per-turn input (images: which cameras, how many kept; text state format); full tool list with arguments, units, frames, limits, return strings; execution unit mechanics; perception / geometry path; verification and completion logic; context and caching policy; concurrency; recovery; safety; budgets and episode end conditions; protocol (zero-shot vs practice budget, prompt hints); every comparison with numbers; cost / latency / tokens; author-stated limitations; paper-vs-code conflicts.

## 2. Analyse before writing
- **Find the bet.** One sentence: what does this harness believe the model should do vs the harness should do? (e.g. Reins: "the model only decides; measurement, judgment and watching are the harness's job".)
- **List 3–6 design decisions.** A decision is a choice another harness could make differently (absolute vs relative targets, full vs truncated history, guarded chain vs single call). Not a component inventory.
- **Grade each decision's evidence.** A = same model, one factor changed. B = same model, several factors at once or tiny sample. C = model or conditions also differ. D = no comparison. Check run counts and variance: a difference inside the reported SD is "noise-level" even if it is an A comparison. Evidence from a later paper that builds on this harness may be cited, marked as such.
- **Separate harness from everything else.** Model choice, practice budget, prompt hints, privileged information, sample selection. Headline numbers that mix harness and practice are reported as such, never as harness effect.
- **Connect to the archive.** Which `synthesis.md` pattern does each decision confirm or contradict? Which open gap does it touch?

## 3. Write (format = `_template.md`)
Section order is fixed: header table → TL;DR → 1. 하네스 카드 → 2. 핵심 설계 결정 → 3. 한눈에 보는 흐름 → 4. 벤치마크 성과 → 5. 우리 하네스로 가져갈 것 → 6. 주의 → 부록 (A 축별 명세, B 도구 목록, C 프롬프트와 입력 형식, D 재현하려면 원문에 없는 것, E 그 외 인사이트, F 미확인). Appendix sections may be merged, renamed or added when the source calls for it (e.g. a chain-semantics section, an ablation table), but the main body order does not change.

**하네스 카드**: use the fixed vocabulary from the template's 선택 column so entries are comparable; bold only the choices that distinguish this harness.

**Decisions**: each is `### Dn. <decision as a sentence>` with four bullets **문제 / 설계 / 증거 / 판정**. 증거 carries the numbers, the grade letter and the source location. 판정 starts with one of 입증됨 / 부분 입증 / 미입증 (or a short equivalent) and ends with what it means for us.

**Diagrams**: Mermaid, not ASCII.
- §3 is a `flowchart` of the components and data flow; show decision branches (accept / refuse / stop) where the harness has them.
- If the source shows an execution trace, add a `sequenceDiagram` in the appendix; for an ablation path, a `flowchart LR` of steps with scores.
- Syntax traps: always quote node and edge labels (`A["..."]`, `-- "..." -->`); use `#lt;` / `#gt;` for `<` `>`; never put `;` in sequence messages; use `<br/>` for line breaks.

**Tables**: a literal `|` inside a cell breaks the row, even in backticks. Write `∣` (U+2223) or rephrase (e.g. `π(· ∣ g, h_k)`).

## 4. Tone
- Korean, plain declarative (`~다`), short sentences, one idea per bullet. Like the existing survey docs.
- Lead with the claim, then the number, then the source: "20스텝 상한으로 Precision 9.4 → 25.0 (A, Table 1)".
- Numbers always carry their condition (model, benchmark, n, protocol). Arrows `→` for before/after, `vs` for side-by-side.
- Bold sparingly: the bet, the key numbers, the distinguishing choices. Not whole sentences.
- No marketing words from the paper ("remarkable", "significantly") and no hedging filler. If it is unproven, say "미입증" once, plainly.
- Quote prompts and tool strings verbatim in English inside quotes; explain them in Korean.
- Keep English terms where they are names (tool names, model names, `give_up`); translate the rest.

## 5. Evidence rules
- Only primary sources (arXiv text, official repo, official project page). Vendor material is tagged. No secondary articles or LLM reports.
- Every number traceable to a location (Table / § / App. / Fig. / file). Figure-read numbers say "Fig. N (이미지 확인)".
- Conflicts between paper and code, or between sections, go into 주의 and a 논문 ↔ 코드 table in the appendix. Never pick one silently.
- 검증 상태 states exactly what was read verbatim and what was not.
- If the v1 date changes (a paper is found for a repo-only entry), rename the file `YYYY-MM-DD_<name>.md` with `git mv` and fix every link (`grep -rn` the old name).

## 6. Propagate
After writing, check whether the entry changed any claim elsewhere and update in the same pass:
- `README.md` archive row (date, link, gist) and Key insights if a number or claim moved.
- `survey/synthesis.md`: lineage row, RoboDojo table, the patterns the decisions touch, open gaps, the core/plugin table.
- `survey/axis-memory.md` for memory-related decisions.
- `HANDOFF.md` §1 verification-status lists.
Report to the user: the bet, each decision with its grade, what changed from the previous version (corrections included), and any synthesis-level change. Ask before committing unless the user has already said to commit.
