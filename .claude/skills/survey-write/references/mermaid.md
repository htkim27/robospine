# Mermaid reference for harness entries

The skeletons here show the moving parts. Worked examples of every pattern are in `survey/harnesses/2026-11-12_reins.md` (flowcharts from `references/reins-flow.json`); take the techniques from there, not the rows, nodes, names or layout values, which are specific to Reins.

## Contents
1. Colour code
2. Main architecture (`flowchart LR` with row tags)
3. Fitting the page width
4. One spec for the main diagram and the position maps
5. Internal structure: `stateDiagram-v2`, `sequenceDiagram`, `gantt`
6. Getting the row order right
7. Syntax traps

## 1. Colour code

| Meaning | fill | stroke |
|---|---|---|
| main model (ACTOR) | `#DBEAFE` | `#2563EB` |
| harness code | `#DCFCE7` | `#16A34A` |
| robot | `#F3F4F6` | `#6B7280` |
| auxiliary model / async | `#EDE9FE` | `#7C3AED` (async edges `stroke:#7C3AED,color:#5B21B6`) |
| **focus of this section** | `#FEF3C7` | `#D97706` (width 3px, bold) |
| dimmed (position maps) | `#F9FAFB` | `#D1D5DB`, text `#9CA3AF`, edges `#E5E7EB` |
| neighbour in internal diagrams | `#F3F4F6` | `#9CA3AF` |
| stop / refused | `#FEE2E2` | `#DC2626` |
| success end state | `#DCFCE7` | `#16A34A` |

Red means stop or refused and nothing else, so `gantt` bars do not use `crit` (§5).

## 2. Main architecture

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 12, "rankSpacing": 14, "padding": 4}, "themeVariables": {"fontSize": "15px"}}}%%
flowchart LR
  subgraph ROWB[" "]
    direction LR
    lblROWB["<b>HARNESS</b><br/><small>code</small>"]
    exec["<b>[2.2] chain executor</b><br/>runs a_k<br/>≤ 8 calls · ≤ 16 runs"]
    ctx["<b>[2.6] context manager</b><br/>builds y_k, h_k+1"]
  end
  subgraph ROWA[" "]
    direction LR
    lblROWA["<b>ACTOR</b><br/><small>main loop</small>"]
    callK["<b>[2.1] LLM call k</b><br/>decides a_k<br/>model names"]
    callK1["<b>LLM call k+1</b><br/>decides again"]
  end
  callK -- "① a_k" --> exec
  exec -- "② r_k" --> ctx
  ctx -- "③ h_k+1" --> callK1
  lblROWA ~~~ callK
  lblROWB ~~~~ exec
  style lblROWA fill:none,stroke:none,color:#2563EB,font-size:16px
  style lblROWB fill:none,stroke:none,color:#16A34A,font-size:16px
  classDef actor fill:#DBEAFE,stroke:#2563EB,color:#111827
  classDef harness fill:#DCFCE7,stroke:#16A34A,color:#111827
  class callK,callK1 actor
  class exec,ctx harness
  style ROWA fill:#FFFFFF,stroke:#2563EB,color:#2563EB
  style ROWB fill:#FFFFFF,stroke:#16A34A,color:#16A34A
```

How the parts work:
- **Rows**: one `subgraph` per concurrently running object, title blank (`[" "]`), `direction LR` inside.
- **Row tags**: the first node of each subgraph is a text-only tag (`lbl<ROW>`, `fill:none,stroke:none`, row colour). Mermaid cannot put a subgraph title on the left, so this node is the tag.
- **Pin links**: `lbl<ROW> ~~~ <node>` is an invisible link that keeps the tag at the left of its row. More `~` = longer link = tag pushed further left. One pin per row is enough; a second, longer pin on the same row pushes that tag out on its own and adds empty width.
- **Edge labels**: a short noun or paper symbol with the cycle number (`① a_k`, `⑤ status`). Edges in the same step of the cycle share a number. What the symbol carries goes in the legend table, not on the edge.
- **Async edges**: `-. "label" .->`, then `linkStyle <indices> stroke:#7C3AED,color:#5B21B6`. `linkStyle` indices count every link in source order, **invisible `~~~` links included**, so put the pin links after the real edges to keep the real edges at 0..n-1.
- **Spacing**: the `%%{init}%%` line above is tuned for ~880 px; start from it.

## 3. Fitting the page width

GitHub scales the SVG down to page width, so the reader sees 15 px × scale. `scripts/check_mermaid.py` prints each block's scale; the main diagram needs **≥ 0.72** (≈ 11 px). Mermaid gives every labelled edge its own label column between node columns, so the width is set by the number of node columns and the widest node in each, not by how many lines a node has. In order of effect (Reins went from 0.44 to 0.73):

1. **Fold pass-through parts.** A component that only bundles or forwards its neighbours' data costs a node column and a label column. Merge it into the neighbour and draw its steps in that neighbour's internal diagram (Reins: result builder → inside the context manager).
2. **Keep line 3 no wider than line 1**, and edge labels to a symbol or one word.
3. **Align the row tags** (one pin per row, §2); a stray tag far to the left widens every row.

**An edge that runs through a box**: when one node fans out to two nodes that the layout stacks in the same column, one edge passes through the other box. Node declaration order, edge order and spacing do not change this. A longer link moves a node by one rank so the two targets land in different columns: `A -- "x" ---> B` (one extra dash = one more rank, unlabelled `A ---> B`, dotted `A -. "x" .--> B`). Reins uses `callK ---> chain` and `ledger ---> context`. After any change, re-check row order (§6) and the scale.

## 4. One spec for the main diagram and the position maps

Every deep-dive section opens with a position map: the main diagram with the same nodes, edges, link lengths, rows, pins and declaration order (so the layout is the same), and

- node labels shortened to the name after `[2.x]`, edge labels removed;
- `classDef focus` on this section's nodes, `classDef dim` on all others;
- the focused row's subgraph and tag in normal colours, other rows `stroke:#E5E7EB,color:#9CA3AF`;
- `linkStyle` dark (`stroke:#111827,stroke-width:2.5px`) for edges touching a focus node, `#E5E7EB` for the rest.

Hand-editing eight copies drifts. Write the diagram once as a JSON spec (rows with nodes, edges with kind and link length, pins, focus sets per section; format in the script's docstring, example `references/reins-flow.json`) and render everything from it:

```bash
python3 .claude/skills/survey-write/scripts/flow_maps.py <spec>.json main      # print one diagram
python3 .claude/skills/survey-write/scripts/flow_maps.py <spec>.json --fill <draft>.md survey/harnesses/<entry>.md
```

`--fill` replaces each `{{MAP:main}}` / `{{MAP:2.3}}` line of a draft with the rendered block. Keep the spec and the draft in the scratchpad; the entry holds the rendered result. To change the main diagram later, edit the spec and re-fill, so the position maps follow.

## 5. Internal structure

An internal diagram zooms into one part of the main diagram. Its neighbours are the main diagram's components under the same names, and data enters and leaves with the main diagram's edge symbols and numbers (`from LLM call k: ① a_k`, `to context manager: ⑤ r_k`). If the main diagram routes results through a component, the internal diagram does too.

**`stateDiagram-v2`** for guards, loops, accept/refuse/stop:

```mermaid
stateDiagram-v2
    direction TB
    state "from LLM call k: ① a_k = do[step 1 … n]" as IN
    state "RUN step i (run m)" as RUN
    state "CHECK ρ_i" as CHK
    state "STOP: failed step i, run m, value" as STOP
    state "to context manager: ⑤ r_k" as OUT
    [*] --> IN
    IN --> RUN: i = 1, m = 1
    RUN --> CHK: ② commands, ④ r_i,m
    CHK --> STOP: fails
    CHK --> RUN: passes, steps left
    STOP --> OUT
    OUT --> [*]
    note right of RUN
        step i = (p_i, ρ_i, u_i, n_i)
        ≤ 8 calls, ≤ 16 runs
    end note
    classDef nb fill:#F3F4F6,stroke:#9CA3AF,color:#374151
    classDef fo fill:#FEF3C7,stroke:#D97706,color:#111827
    classDef bad fill:#FEE2E2,stroke:#DC2626,color:#111827
    class IN,OUT nb
    class RUN,CHK fo
    class STOP bad
```
State boxes wrap at roughly 200 px, so keep state text to a few words and put the data on the transition labels. Write notes as short lines you break yourself. A self-loop (`A --> A`) draws a large detour; give the repeated action its own state instead (Reins 2.4: `PENDING → MARK → PENDING`).

**`sequenceDiagram`** for ordering and concurrency:

```mermaid
sequenceDiagram
    participant A as ACTOR<br/>LLM call k, k+1
    participant S as ROBOT<br/>sensors
    box rgb(254, 243, 199) focus
    participant N as NARRATOR<br/>narrator call j
    end
    participant C as HARNESS<br/>context manager
    par actor is busy
        A->>A: reasoning
    and narrator keeps watching
        S->>N: frames
        N-->>C: e_j
    end
    C-->>A: ⑥ h_k+1
```
Participants are `ROW<br/>component` with the main diagram's names. When messages carry the main diagram's ① ② … numbers, leave out `autonumber` so the two numberings do not clash. Use `alt` for branches, `loop` for repeats, `rect rgb(243, 244, 246)` to group phases (keep `rect` grey so it does not compete with the orange focus box).

**`gantt`** for durations and overlap; use paper numbers and mark anything else "illustrative". Windows and waiting are `done` (grey), model calls `active` (blue); no `crit`, since red is reserved for stop:

```mermaid
gantt
    title Window length = latency of the previous narrator call
    dateFormat s
    axisFormat %M:%S
    section camera
    frames at 1 fps                    :cam, 0, 60s
    section narrator
    window W_j (frames 1–16)           :done, wj, 1, 15s
    narrator call j on W_j (22 s)      :active, cj, 16, 22s
    window W_j+1 (22 frames)           :done, wj1, 16, 22s
```

## 6. Getting the row order right

Mermaid's flowchart layout (dagre) decides the vertical order of the rows from the order nodes and links appear in and from crossing minimisation. Declaring the rows top to bottom does **not** guarantee that order, and adding an edge, lengthening a link or removing a pin can flip it. Procedure:

1. Render with `scripts/check_mermaid.py`; it prints each flowchart's tag order top to bottom and the tags' x spread.
2. If the order is wrong, try other declaration orders of the subgraph blocks. In Reins, declaring `NARRATOR, ROBOT, HARNESS, ACTOR` renders as ACTOR → HARNESS → NARRATOR → ROBOT.
3. If no declaration order works, vary the pin lengths as well. `scripts/check_mermaid.py --search-order <block-index> --target ACTOR,HARNESS,...` tries random combinations of both and lists those that give the target order, best tag alignment first.
4. An object whose edges pull it between two others may not reach the intended row. Take the closest order that still reads naturally and say so in the report. In Reins only 2 of 300 combinations gave ACTOR → HARNESS → ROBOT → NARRATOR, both with tags 150–200 px apart. The narrator row between harness and robot reads naturally, since it takes frames from the robot and feeds the harness.
5. Render the position maps from the same spec (§4) and re-check them; their shorter labels can shift the layout.

The result was tested on Mermaid 11.4.1; GitHub may run another version, so tell the user that the order depends on the layout engine.

## 7. Syntax traps

- Quote node and edge labels: `A["..."]`, `-- "..." -->`. Line breaks with `<br/>`.
- `<` and `>` in flowchart labels: write `#lt;` / `#gt;` (state and sequence text accept `<` as in `6 < gap < 12 mm`, but check the render).
- Longer links: `-- "x" --->`, `--->`, `-. "x" .-->`. A reversed labelled link (`A <---|"x"| B`) does not render as intended; do not use it.
- No `;` inside sequence messages.
- `gantt`: a task name must not start with `call` (reserved for click callbacks) and must not contain `:`.
- `stateDiagram-v2`: state descriptions go in `state "text" as ID`; transition labels after `:`.
- `linkStyle` indices include invisible `~~~` links.
- `box` in sequence diagrams takes a colour then a title (`box rgb(254, 243, 199) focus`), and must wrap contiguous participants.
- In Markdown tables (outside Mermaid), a literal `|` breaks the row — use `∣`.
