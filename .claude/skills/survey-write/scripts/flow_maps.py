#!/usr/bin/env python3
"""Render an entry's main architecture diagram and its position maps from one spec.

The main diagram (section 1) and every position map (① in each 2.x section) must share nodes,
edges, link lengths, pins and declaration order, or the layouts drift apart. Keep them in one JSON
spec and render all of them from it.

Usage:
  python3 flow_maps.py SPEC.json main            # print the main diagram
  python3 flow_maps.py SPEC.json 2.3             # print the position map for focus set "2.3"
  python3 flow_maps.py SPEC.json --fill IN.md OUT.md
      # replace every {{MAP:<key>}} line in IN.md with a ```mermaid block (key = main or a focus key)

Spec (see references/reins-flow.json):
  init   : the %%{init}%% line
  rows   : declaration order, each {id, sub, color, fill, cls, nodes: [[id, name, role, limit|null]]}
           name is "[2.x] label"; position maps show only the label after "] "
  edges  : [[src, dst, label, "sync"|"async", long]]  long=true adds one rank (A ---> B)
  pins   : [[row_id, node_id, tilde_count]]  invisible links that keep row tags on the left
  focus  : {key: [node ids]}
"""
import json, re, sys

DIM_TEXT, DIM_EDGE, FOCUS_STROKE = "#9CA3AF", "#E5E7EB", "#D97706"


def edge_line(e, full):
    s, d, lab, kind, long_ = e
    dash = "-" if long_ else ""
    if kind == "async":
        return f'  {s} -. "{lab}" .-{dash}> {d}' if full else f"  {s} -.-{dash}> {d}"
    return f'  {s} -- "{lab}" --{dash}> {d}' if full else f"  {s} --{dash}> {d}"


def render(spec, key):
    full = key == "main"
    focus = set() if full else set(spec["focus"][key])
    rows, edges = spec["rows"], spec["edges"]
    L = [spec["init"], "flowchart LR"]
    for r in rows:
        L += [f'  subgraph {r["id"]}[" "]', "    direction LR",
              f'    lbl{r["id"]}["<b>{r["id"]}</b><br/><small>{r["sub"]}</small>"]']
        for nid, name, role, lim in r["nodes"]:
            lab = (f"<b>{name}</b><br/>{role}" + (f"<br/>{lim}" if lim else "")) if full else name.split("] ")[-1]
            L.append(f'    {nid}["{lab}"]')
        L.append("  end")
    L += [edge_line(e, full) for e in edges]
    L += [f"  lbl{r} {'~' * k} {n}" for r, n, k in spec["pins"]]
    all_ids = [n[0] for r in rows for n in r["nodes"]]
    for r in rows:
        ids = [n[0] for n in r["nodes"]]
        on = full or any(i in focus for i in ids)
        L.append(f'  style lbl{r["id"]} fill:none,stroke:none,color:{r["color"] if on else DIM_TEXT},font-size:16px')
        if full:
            L += [f'  classDef {r["cls"]} fill:{r["fill"]},stroke:{r["color"]},color:#111827',
                  f'  class {",".join(ids)} {r["cls"]}',
                  f'  style {r["id"]} fill:#FFFFFF,stroke:{r["color"]},color:{r["color"]}']
    if full:
        asy = [str(i) for i, e in enumerate(edges) if e[3] == "async"]
        if asy:
            L.append(f"  linkStyle {','.join(asy)} stroke:#7C3AED,color:#5B21B6")
        return "\n".join(L)
    L += [f"  classDef focus fill:#FEF3C7,stroke:{FOCUS_STROKE},stroke-width:3px,color:#111827,font-weight:bold",
          f"  classDef dim fill:#F9FAFB,stroke:#D1D5DB,color:{DIM_TEXT}",
          f"  class {','.join(i for i in all_ids if i in focus)} focus",
          f"  class {','.join(i for i in all_ids if i not in focus)} dim"]
    for r in rows:
        on = any(n[0] in focus for n in r["nodes"])
        L.append(f'  style {r["id"]} fill:#FFFFFF,stroke:{FOCUS_STROKE if on else DIM_EDGE},color:{"#111827" if on else DIM_TEXT}')
    hot = [str(i) for i, e in enumerate(edges) if e[0] in focus or e[1] in focus]
    cold = [str(i) for i, e in enumerate(edges) if not (e[0] in focus or e[1] in focus)]
    if hot:
        L.append(f"  linkStyle {','.join(hot)} stroke:#111827,stroke-width:2.5px")
    if cold:
        L.append(f"  linkStyle {','.join(cold)} stroke:{DIM_EDGE}")
    return "\n".join(L)


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    spec = json.load(open(a[0]))
    if a[1] == "--fill":
        text = open(a[2]).read()
        out = re.sub(r"\{\{MAP:([\w.]+)\}\}", lambda m: "```mermaid\n" + render(spec, m.group(1)) + "\n```", text)
        open(a[3], "w").write(out)
    else:
        print(render(spec, a[1]))


if __name__ == "__main__":
    main()
