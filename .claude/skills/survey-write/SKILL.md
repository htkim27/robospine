---
name: survey-write
description: Write or rewrite a robospine harness entry (survey/harnesses/*.md) in the house page format — a main architecture diagram (concurrent objects as rows, time left to right), a deep dive per component (position map + internal-structure diagram), and an evaluation section of numbered findings in plain prose, all diagrams as inline Mermaid checked for readability, consistency with each other, and consistent naming. Use whenever an entry is created (after survey-triage decides "Archive"), reformatted, deepened, refreshed with new sources, or its diagrams are redrawn, or when the user asks to "write up", "정리", "다시 작성", "형식 맞춰", "그림 다시", "가독성", "싱크 맞춰" a harness or paper in the survey.
---

# survey-write

A harness entry exists so that a person — and later an agent building our own harness — can understand **how this harness is built, what each part does, and how much of the result is really the harness**. The page reads in three layers, and each layer has one job:

- **1. 전체 구조** shows the core flow of one cycle at a glance: who passes what to whom, in what order. Nothing more.
- **2. 부분별 딥다이브** holds the detail: each part's decisions, arguments, limits, internal logic and evidence.
- **3. 평가와 기여** says what was proven, building on the parts it points back to.

A fact lives in the layer whose job it is and is referenced, not repeated, elsewhere. One element has one name everywhere — in diagrams, prose, tables and findings.

The rules in this file decide. `2026-11-12_reins.md` (diagram spec `references/reins-flow.json`) is a worked example of the **format** only: consult it when a rule leaves a question open. Its rows, components, names, edge layout and layout values (row order, pins, long links) are Reins-specific; derive yours from this harness's analysis (§2), and never carry its terms, numbers or bet into another entry. Other entries may still be in the older format (TL;DR → 하네스 카드 → D1–Dn decisions); convert them when you touch them.

## 0. Load context

- `CLAUDE.md` (purpose, core/transfer, Survey Writing Focus, evidence rules).
- The existing entry if rewriting: keep every verified fact. Nothing is dropped silently; facts that no longer fit the main body move to the appendix.
- `references/mermaid.md` before drawing anything (templates, colour code, width budget, row order, syntax traps).
- Not the whole Reins entry up front. When you reach a section and the rules leave a question open, read only Reins' matching section (e.g. its 3장 before writing findings, one deep-dive section before your first one).

## 1. Gather harness internals (primary sources only)

Read through the `web-fetch` agent; several calls in one message run in parallel.
- **Paper full text** `https://arxiv.org/html/<id>`: it truncates at ~40k chars, so tell the agent to move offsets to the end, **appendices included** (prompts, tool tables, limits live there).
- **Code** when public: README, tool/schema definitions, system prompt, agent loop, context policy, limits, safety checks (`raw.githubusercontent.com` for file contents).
- **Project page**: figure captions, per-task tables.
- Ask for labels: every item `VERIFIED (location)` or `UNVERIFIED`; quotes under 125 chars; never "section missing" unless the end was reached; list what was read. Tool-made summaries are often wrong, so this labelling is what you rely on.
- Ask also for **the paper's own words**: what it calls each component, each data item and each unit (Reins: "task ledger", "entry e_j", "eight calls and sixteen runs", "checked steps"). These become the names in §2.
- **Figure-only numbers**: have the agent fetch the image URL; the bytes land under the session `tool-results/` folder and you read the image yourself.
- Extract: controller model, settings, runtime; per-turn input; full tool list (arguments, units, frames, limits, return strings); execution-unit mechanics; perception/geometry path; verification and completion logic; context and caching policy; concurrency; recovery; safety; budgets and end conditions; protocol (zero-shot vs practice, prompt hints); every comparison with numbers; cost/latency/tokens; author-stated limitations; paper-vs-code conflicts.
- When rewriting, re-check any carried-over claim that does not fit the rest (Reins: an "actor cap of 60k" next to actor prompts of 171k; the 60k cap was the narrator's). An old entry is not a source.

## 2. Analyse before writing

- **The bet** in one sentence: what does the model do, what does the harness do? (Reins: "the model only decides; measuring, judging and watching are the harness's job".)
- **The components**: list the parts that do work (model calls, executors, checkers, sensors, auxiliary model instances) and the data each passes to which other, with the direction of every flow. This list becomes the main diagram's nodes and edges. A part that only forwards data to its neighbour is folded into that neighbour for the main diagram, and its inner steps go to that neighbour's internal diagram (Reins: the result bundling lives inside the context manager).
- **Which runs concurrently with what**: these become the rows.
- **One cycle in order**: number the synchronous path. Edges that happen in the same step share a number (Reins: `① a_k` goes to the chain executor or the ledger; the three `⑤` inputs reach the context manager together).
- **The name table**: one name per component, data item and unit, used unchanged in every diagram, the prose, the tables and section 3. Take the paper's term and symbol first (`r_i,m`, `e_j`, "task ledger"). Where the paper has no name, coin a plain one and say in the legend that it is ours. Never reuse one word for two things (Reins: chain "단계" vs ledger "계획 단계"; "히스토리" `h_k` vs "내레이터 기록" `e_j` vs "영속 기록"). In prose, component names stay English, as tool names do.
- **Grade every comparison**: **A** = same model, one element changed. **B** = same model, several elements changed together or tiny sample. **C** = model or other conditions also differ. **D** = no comparison. A difference inside the reported spread is noise-level even if it is an A comparison.
- **Separate harness from everything else**: model choice, practice budget, prompt hints, privileged information, sample selection. Mixed headline numbers are reported as mixed.
- **Connect to the archive**: which `synthesis.md` pattern each finding confirms or contradicts, which open gap it touches.

## 3. Page structure

The order is fixed; each section's content follows its job.

**Header**
- Metadata table: 제목, 저자 / 기관, 날짜, 링크, Tier, 제어 모델, 평가 프로토콜, 축, 검증 상태.
- `> **한 줄 요약**:` the bet in one or two sentences.

**1. 전체 구조** — the core flow, nothing that belongs to a single part.
1. One-sentence lead: time runs left to right, rows (left tags) are concurrent objects, the top row is the main loop, and the per-part rules and numbers are in the `[2.x]` sections.
2. **The main architecture diagram** (§4).
3. **그림 읽는 규칙**: the four rules of §4 written out, then a table with a one-line definition of every edge symbol. Then one line on which component names are the paper's and which are ours. People and agents should read the diagram identically from this alone.
4. **한 사이클을 순서대로 읽으면**: a numbered walkthrough whose numbers match the diagram's; asynchronous flows as a final bullet. It says what happens, not how each part does it.
5. **Object table**: 객체 / 정체 / 도는 시점 / 주는 것 → 받는 쪽, one row per diagram row, in the order the rows render.

**2. 부분별 딥다이브** — the detail.
- One `### 2.x` per component in the main diagram; the main diagram's nodes carry the matching `[2.x]` tag. The heading names the component and says what it does ("2.2 Chain executor: `do` 체인을 검사하며 실행"). A component too small for its own section is folded into a neighbour's; a cross-cutting concern with no node of its own (safety, recovery) gets a section focused on the nodes that enforce it.
- Each section opens with diagrams, stacked vertically (never side by side in a table — the second one becomes unreadable):
  - **① 메인 구조에서의 위치**: the position map — the main diagram with short labels, this section's nodes and edges in focus orange, everything else grey.
  - **② 내부 구조**: the part's inner workings, Mermaid type chosen by what it is (§4). It is a zoom into the main diagram: data enters from and leaves to the same neighbours, with the same edge symbols and numbers.
  - **③ …** only when a second view adds something (e.g. a timing `gantt`).
- Then the body: **무엇을 하나 → 어떻게 만들었나 → 근거**. The body carries what the diagrams cannot: arguments, units, verbatim tool strings, tables of tools or settings, worked examples, rejected alternatives. Each piece of evidence gives its grade, its source location, and the section 3 finding that discusses it ("(**A**, n=5, 3.2)"). Add **논문에 없는 것** when relevant.

**3. 평가와 기여** — what was proven, read on top of section 2.
- Numbered subheadings that **state the finding as a sentence** ("3.2 내레이터는 효과가 깔끔하게 입증된 유일한 부품이다"), not topic labels.
- Under each, **plain prose paragraphs**, explained intuitively: what was compared, what changed, why it matters, how strong the evidence is (grade inside the prose). Name the parts by their section 2 names and point to them ("내레이터(2.5)"); do not re-explain their mechanics. No bullet lists here.
- Cover: the whole-harness effect, each isolated component effect, what is *not* proven (headline contributions without ablations, and components whose effect shows only inside a whole-harness comparison), model-vs-harness effects, caveats on reading the numbers (sample size, hints, protocol), and what we take into our harness (core / plugin / experiment), each item tied to its part and its finding.
- A results table is allowed inside one subsection as reference.

**부록**: harness card in the shared vocabulary (제어 구조, 행동 인터페이스, 실행 단위, 인지 / 기하, 진행 검증, 메모리 / 컨텍스트, 동시성, 복구, 안전, 하위 정책, 연습 / 적응 — bold only the distinguishing choices), what is missing to reproduce, other notes (corrections to earlier versions included, with date), still unconfirmed. Add appendix sections when the source calls for it (tool table, prompt text, paper ↔ code conflicts).

## 4. Diagram rules

All diagrams are **inline Mermaid** in the `.md`. No image files and no external rendering: agents must be able to read the structure from the source, and GitHub renders it natively. Labels inside diagrams are **English** (names and paper symbols stay exact, widths stay predictable); prose stays Korean.

**Reading rules** (written under the main diagram, and obeyed by every diagram on the page):
1. **Node = a component that does work (who).** Line 1 `[2.x] name`, line 2 its role as a verb, line 3 the key limit or number from the paper, no wider than line 1. Data is never a node — if you are tempted to draw "result y_k" as a box, the box is really the component that builds it.
2. **Edge = the data passed (what).** Always a noun, using the paper's symbol where one exists (`a_k`, `r_k`, `y_k`, `e_j`, `h_k+1`). The arrow points the way the data actually moves — check this against the paper; it is the most common error.
3. **Line style = when it flows.** Solid = synchronous (the main loop waits for it); purple dashed = asynchronous (runs all the time).
4. **Numbers = order of the synchronous path within one cycle** (①, ②, …). The same number means the same step. Asynchronous edges get no number because they can arrive at any time.

**Main architecture**: `flowchart LR`, one `subgraph` per concurrent object (row), main loop on top, a text-only tag node at the left of each row instead of a subgraph title. It must be readable at page width: text at ≥ ~11 px (scale ≥ 0.72) and no edge running through a box. Width comes from the number of node columns, so fold pass-through parts (§2) and keep labels short; details belong in the legend table and section 2. Tactics are in `references/mermaid.md`.

**Position maps** are rendered with the main diagram from one spec (`scripts/flow_maps.py`), so their layouts cannot drift apart.

**Internal diagrams** use the main diagram's names: sequence participants are `ROW<br/>component`, state-diagram entry and exit states say "from <component>: <edge>" and "to <component>: <edge>". A path in the main diagram that goes through a component (e.g. results reach the actor only via the context manager) must not be shortcut in an internal diagram.

**Mermaid type by what the part is**:

| The part is mainly about | Type |
|---|---|
| Overall structure, position maps | `flowchart LR` + subgraphs + `classDef` |
| Guards, loops, accept/refuse/stop branches (executors, gates, context policies) | `stateDiagram-v2` |
| Ordering, request/response, concurrency (model I/O, measuring, auxiliary instances, safety stops) | `sequenceDiagram` with `par` / `alt` / `loop` / `rect` |
| Durations and overlap in time (windows, latencies) | `gantt` |

**Colour code** (same on every diagram): blue = main model, green = harness code, grey = robot, purple = auxiliary model / asynchronous flow, **orange = focus of this section**, red = stop / refused only, green end state = success. In sequence diagrams wrap the focused participants in an orange `box`.

**Accuracy in diagrams**: draw only what the source states. A value the paper does not give is not drawn; if one is needed to illustrate a mechanism, label it "illustrative". Do not invent argument names or schemas.

## 5. Verify before finishing

**Readability.** Run the bundled check and look at every screenshot yourself:

```bash
python3 .claude/skills/survey-write/scripts/check_mermaid.py survey/harnesses/<entry>.md --out <scratchpad>/mermaid-qa
```

It renders each Mermaid block at GitHub page width (~880 px) in headless Chrome with Mermaid 11.4.1, reports syntax errors, prints each block's scale (warning below 0.72) and the row-tag order of flowcharts, and writes one PNG per block. Judge each PNG as a reader would:
- Is any text too small? Are labels clipped or wrapped mid-term?
- Does an edge run through a box, or cross the diagram so that it hides what it connects?
- Is anything there that the reader does not need? Remove it or move it to text.
- Can the structure be understood from the picture plus the legend, without the body?
- Are the rows in the intended order, with the main loop on top? If not, follow `references/mermaid.md` §6; if the intended order is out of reach, take the closest order that still reads naturally and say so.

Change, re-render, look again, until nothing on this list is left.

**Sync.** Read the page once top to bottom for the layers:
- Every main-diagram node has its `[2.x]` section; every internal diagram enters and leaves through the main diagram's neighbours, with its edge symbols and numbers.
- The legend, the walkthrough and the object table agree with the diagram and with each other, and none of them carries part-level detail.
- No mechanism is explained twice; later mentions point to the section that explains it.
- Every evidence line in section 2 points to a section 3 finding, and every finding names the parts it rests on.

**Names.** Grep the page for each entry of the name table and for the names it replaced; one element, one name. Check that every coined name is flagged as ours in the legend.

Report what you checked and what you changed; if something stays imperfect, say so.

## 6. Tone

- Korean, plain declarative (`~다`), short sentences.
- Lead with the claim, then the number, then the source: "20스텝 상한으로 Precision 9.4 → 25.0 (A, Table 1)".
- Numbers always carry their condition (model, benchmark, n, protocol). `→` for before/after, `vs` for side by side.
- Bold sparingly: the bet, key numbers, distinguishing choices.
- No marketing words from the paper and no hedging filler; if unproven, say "미입증" once, plainly.
- Quote prompts and tool strings verbatim in English; explain them in Korean. Keep English for names (components, tools, models, symbols); translate the rest.
- A literal `|` inside a table cell breaks the row, even in backticks — write `∣` (U+2223).

## 7. Evidence rules

- Primary sources only (arXiv text, official repo, official project page). Vendor material is tagged. No secondary articles or LLM-generated reports.
- Every number traceable to a location (Table / § / App. / Fig. / file); figure-read numbers say "Fig. N (이미지 확인)".
- A limit or number is attached to the component the source attaches it to.
- Paper-vs-code or section-vs-section conflicts are stated, never resolved silently.
- 검증 상태 says exactly what was read verbatim and what was not (`found` / `abs` / `abs+` / `full*` / `full`, defined in `survey/README.md`), and when items were re-checked.
- If the v1 date changes, rename the file `YYYY-MM-DD_<name>.md` with `git mv` and fix every link.

## 8. Propagate

After writing, update anything the entry changed, in the same pass:
- `README.md` archive row and Key insights if a number or claim moved.
- `survey/synthesis.md`: patterns touched, RoboDojo table, open gaps, core/plugin table.
- `survey/axis-memory.md` for memory-related findings.
- `HANDOFF.md` §1 verification-status lists.
- Grep the repo for any corrected claim, so an error does not survive elsewhere.

Report to the user: the bet, the components and which were proven (with grades), what changed from the previous version (corrections included), what the readability, sync and naming checks found and fixed. Ask before committing unless the user already said to commit.
