---
name: survey-triage
description: Decide what happens to robospine survey candidates — archive into survey/harnesses/, keep as a candidate note, record as screened, or drop — and harvest reusable harness-design ideas from non-qualifying sources (repos, vendor kits, papers without ablations) into survey/design-notes.md. Use whenever the user asks to review, triage, promote, demote, or decide on candidates (e.g. items added by survey-watch, "재검토 후보", unverified rows in candidates.md, or a paper/repo they name), or asks "should X go into the survey?".
---

# survey-triage

`survey-watch` finds candidates; this skill makes the decision. The archive is the evidence base for a training-free, frontier-API robot harness (`CLAUDE.md`), so an entry must earn its place with **verified, measured evidence on a harness axis**. Ideas that are useful but unproven are kept too, in a separate place where they cannot be mistaken for evidence.

## 0. Load context
Read `CLAUDE.md`, `HANDOFF.md`, the criteria table and 재구성 이력 in `survey/candidates.md`, and skim `survey/synthesis.md` (patterns and open gaps), so you know what the archive already covers and what it is missing.

## 1. Build the queue
Use the items the user named. Otherwise, in this order: "재검토 후보" in `candidates.md` → follow-ups in the latest `survey/watch-log.md` entry → `found` rows that look most relevant to an open gap. Full reads are expensive, so take **at most ~5 per run**. List the queue and the order you chose for the user before reading.

## 2. Two gates per candidate

**Gate 1 — screen (abstract / README, cheap).** Decide the tier and whether harness-axis evidence plausibly exists:
- `core`: a frontier API model is the top-level controller in the action path, at test time, with no training.
- `transfer`: open/fine-tuned models, learned-policy-centric, or no LLM in the execution loop.
- Not a robot-harness question at all → drop (log only), or Context if it is a benchmark or survey.

**Gate 2 — full read (only if Gate 1 passes).** Read the primary source end to end via `web-fetch`; for arXiv HTML, use offset reads past the ~40k-char cut and ask for VERIFIED/UNVERIFIED labels. Pin down:
- **Controller model, by name and version.** Past candidates slipped here: RAX's model was only stated in §10.1, and KnowBody's model is unnamed.
- **Protocol.** Zero-shot vs per-task practice, and the practice budget. Privileged simulator state disqualifies `core` (FAEA).
- **Each comparison, graded by control.** **A**: same model and protocol, one factor changed (ablation). **B**: same model, other differences mixed in. **C**: cross-model or cross-paper. **D**: no comparison. Also record the sample size and whether numbers appear only in figures.
- Cost and latency, if reported.
- **Contact with existing claims.** Does it confirm or contradict a pattern in `synthesis.md` (e.g. Show-Harness's semantic actions vs JustRUA's "semantic hurts")?

## 3. Decide

The system-level decision is exactly one of the following:

| Decision | When | Where |
|---|---|---|
| **Archive** | Primary source verified, and either (a) `core` with ≥1 grade-A/B comparison on a harness axis (ablation, same-model comparison, cost/latency measurement), or (b) `transfer` whose grade-A ablation exists nowhere else in the archive | `survey/harnesses/YYYY-MM-DD_<name>.md` |
| **Candidate note** | Fully read, but transfer without unique evidence, already covered by stronger evidence, or a fairness problem | `survey/candidate-notes/` + row in "노트 있음" |
| **Screened** | Read enough to see it falls short; the reason is the record. This includes no paper (repo/vendor only), no experiments, and an unnamed model | row in "스크리닝" |
| **Drop / Context** | Out of scope / a benchmark or survey | log only / "Context" table |

Independently, **harvest design ideas** from any source, whatever its decision: any concrete mechanism worth considering for our core or plugins goes to `survey/design-notes.md` (§4). This is the home for "relevant, useful for design, but not paper-grade". Examples: safety interlocks from a vendor skill pack, a skill-failure contract from a repo, a protocol-only paper's evidence gate.

If the case is borderline, say so and give the strongest argument each way. Unsure → Screened with "재검토 조건" (what evidence would flip it), not Archive.

## 4. Write

**Archive.** Write the entry with the `survey-write` skill: it owns the page format (main architecture diagram → deep dive per component → numbered findings in prose → appendix), the Mermaid diagram rules and readability check, the tone, and the harness-internals reading checklist. Reuse what you already read in Gate 2 and fetch only what is missing.

Then propagate (survey-write §8 covers the same list):
- `README.md`: archive table row; key insights only if a claim changes.
- `synthesis.md`: lineage, patterns, the RoboDojo table, and open gaps. Mark contradictions explicitly instead of overwriting.
- `axis-memory.md`, if the entry bears on memory.
- `candidates.md`: remove the old row and add a line to 재구성 이력.
- `HANDOFF.md`: counts and verification-status lists.

**Candidate note / Screened.** Use the existing table columns exactly. Screened rows stay short; move idea detail to design-notes and link to it.

**design-notes.md.** Create the file on first use, in Korean like the other survey docs, and add it to the file list in `survey/README.md`. Use one section per axis (`action` · `exec` · `percep` · `memory` · `verify` · `concur` · `safety` · `subpolicy` · `cost` · `eval`), and one row per mechanism:

```
| 아이디어 (구체적 메커니즘) | 출처 (링크) | 종류 | 날짜 | 우리 쪽 쓰임 | 검증 |
| 그리퍼 해제 전 사람의 명시적 확인 (모델이 스스로 승인 생성 금지) | [Unitree RobotSkills](…) | vendor | 2026-10-28 | safety 플러그인 후보 | abs+ |
```

- **종류:** `repo` / `vendor` / `paper-no-eval` / `paper-screened`.
- **우리 쪽 쓰임:** core 후보 / plugin 후보 / eval infra / 실험 아이디어.
- **One mechanism per row.** Write a mechanism, not a description of the system. No performance numbers, because these rows are not evidence. The top of the file states this, along with: "근거가 생기면(통제 비교) candidates → harnesses로 격상 검토".
- When the same idea appears in several sources, append them to one row rather than duplicating it.
- On the first run, offer to migrate the idea text already embedded in screened rows (HomeBody, Unitree RobotSkills, RegenHarness, Inspect Robots, KnowBody, COAP) into design-notes.

## 5. Finish
Add a dated line to `survey/watch-log.md` under a `triage:` bullet listing each decision. Report to the user one line per candidate: decision, tier, best comparison grade, one-line reason, and design-notes rows added. Flag any synthesis-level change. **Ask before committing.**
