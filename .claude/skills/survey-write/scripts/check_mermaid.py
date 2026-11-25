#!/usr/bin/env python3
"""Readability check for the Mermaid blocks in a survey entry.

Renders every ```mermaid block of a Markdown file in headless Chrome with Mermaid 11.4.1
at GitHub page width (~880 px), then:
  - reports syntax / render errors per block,
  - prints each block's scale at page width (rendered / natural width; 15 px text x scale = what the
    reader sees; below ~0.72 the text drops under ~11 px),
  - writes one PNG per block (block-NN.png) for visual review,
  - for flowcharts with row-tag nodes (ids starting with "lbl"), prints the tags' top-to-bottom
    order and their x positions, so the row order and tag alignment can be checked.

Optional row-order search for one flowchart block:
  --search-order N --target ACTOR,HARNESS,ROBOT,NARRATOR [--samples 300]
tries random combinations of subgraph declaration order and pin-link lengths (lines like
"lblX ~~~ node") and prints the combinations that render in the target order, best tag
alignment first. It does not modify the file.

Usage:
  python3 check_mermaid.py survey/harnesses/<entry>.md --out <dir>
Needs Google Chrome (set CHROME=/path/to/chrome if not at the macOS default) and network
access to cdn.jsdelivr.net for mermaid.min.js.
"""
import argparse, html, itertools, json, os, pathlib, random, re, subprocess, sys

MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.min.js"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
WIDTH = 880


def blocks_of(md_text):
    return re.findall(r"```mermaid\n(.*?)\n```", md_text, re.S)


def run_chrome(args, timeout=300):
    return subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", *args],
                          capture_output=True, text=True, timeout=timeout)


def probe(sources, out_dir, budget_ms):
    """Render all sources in one page; return per-source {ok, error, tags:[(id, top, left)], height}."""
    page = f"""<!doctype html><meta charset="utf-8"><script src="{MERMAID}"></script>
<div id="box" style="width:{WIDTH}px"></div><pre id="res"></pre>
<script>const S={json.dumps(sources)};mermaid.initialize({{startOnLoad:false}});
(async()=>{{const out=[];const box=document.getElementById("box");
for(let i=0;i<S.length;i++){{try{{const {{svg}}=await mermaid.render("g"+i,S[i]);box.innerHTML=svg;
const tags=[...box.querySelectorAll('g.node[id*="-lbl"]')].map(n=>{{const r=n.getBoundingClientRect();
return [n.id.replace(/^.*?-(lbl[^-]+)-.*$/,"$1"),Math.round(r.top),Math.round(r.left)]}});
const sv=box.querySelector("svg");const vw=sv.viewBox.baseVal.width;
out.push({{ok:true,tags:tags,height:Math.round(box.getBoundingClientRect().height),scale:vw?Math.min(1,sv.getBoundingClientRect().width/vw):1}})}}
catch(e){{out.push({{ok:false,error:String(e.message||e).slice(0,200)}})}}}}
document.getElementById("res").textContent="RES"+JSON.stringify(out)}})();</script>"""
    p = pathlib.Path(out_dir) / "_probe.html"
    p.write_text(page)
    r = run_chrome([f"--virtual-time-budget={budget_ms}", "--dump-dom", p.resolve().as_uri()])
    m = re.search(r"RES(.*?)</pre>", r.stdout, re.S)
    if not m:
        sys.exit("render page did not finish; check network access to cdn.jsdelivr.net and CHROME path")
    return json.loads(html.unescape(m.group(1)))


def screenshot(src, path, height):
    page = f"""<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:#fff}}#c{{width:{WIDTH}px;padding:8px}}</style>
<script src="{MERMAID}"></script><div id="c"><pre class="mermaid">{html.escape(src)}</pre></div>
<script>mermaid.initialize({{startOnLoad:false}});mermaid.run();</script>"""
    hp = path.with_suffix(".html")
    hp.write_text(page)
    run_chrome([f"--screenshot={path}", f"--window-size={WIDTH + 16},{max(300, height + 40)}",
                "--virtual-time-budget=8000", hp.resolve().as_uri()], timeout=90)
    hp.unlink()


def tag_summary(tags):
    if not tags:
        return ""
    order = " > ".join(t[0][3:] for t in sorted(tags, key=lambda t: t[1]))
    xs = [t[2] for t in tags]
    return f"rows: {order} | tag x spread {max(xs) - min(xs)} px"


def variants(src, samples, seed=0):
    """Random combinations of subgraph declaration order and pin-link lengths."""
    lines = src.split("\n")
    sub_starts = [i for i, l in enumerate(lines) if re.match(r"\s*subgraph\b", l)]
    blocks, i = [], 0
    for s in sub_starts:
        depth, j = 0, s
        while True:
            if re.match(r"\s*subgraph\b", lines[j]): depth += 1
            if re.match(r"\s*end\s*$", lines[j]): depth -= 1
            if depth == 0: break
            j += 1
        blocks.append((s, j))
    if not blocks:
        sys.exit("no subgraphs in this block")
    head = lines[:blocks[0][0]]
    tail = lines[blocks[-1][1] + 1:]
    subs = ["\n".join(lines[s:e + 1]) for s, e in blocks]
    pin_idx = [k for k, l in enumerate(tail) if re.match(r"\s*lbl\w+\s+~{3,}\s+\w+", l)]
    rnd = random.Random(seed)
    perms = list(itertools.permutations(range(len(subs))))
    seen, out = set(), []
    # the current source first, so "0 hits" means the current layout is also off-target
    cur = (tuple(range(len(subs))), tuple(len(re.search(r"~{3,}", tail[k]).group(0)) for k in pin_idx))
    seen.add(cur); out.append((cur, src))
    for _ in range(samples * 3):
        perm = rnd.choice(perms)
        lens = tuple(rnd.randint(3, 7) for _ in pin_idx)
        if (perm, lens) in seen: continue
        seen.add((perm, lens))
        t = list(tail)
        for k, n in zip(pin_idx, lens):
            t[k] = re.sub(r"~{3,}", "~" * n, t[k])
        out.append(((perm, lens), "\n".join(head + [subs[p] for p in perm] + t)))
        if len(out) >= samples: break
    names = [re.match(r"\s*subgraph\s+(\w+)", s).group(1) for s in subs]
    return out, names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("md")
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-png", action="store_true")
    ap.add_argument("--search-order", type=int, metavar="N")
    ap.add_argument("--target", help="comma-separated row ids (subgraph ids), top to bottom")
    ap.add_argument("--samples", type=int, default=300)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    srcs = blocks_of(pathlib.Path(a.md).read_text())
    if not srcs:
        sys.exit("no mermaid blocks found")

    if a.search_order is not None:
        if not a.target: sys.exit("--target is required with --search-order")
        target = a.target.split(",")
        vs, names = variants(srcs[a.search_order], a.samples)
        res = probe([s for _, s in vs], out, budget_ms=1000 * max(60, a.samples))
        hits, seen_orders = [], {}
        for idx, (((perm, lens), _), r) in enumerate(zip(vs, res)):
            if not r.get("ok") or not r["tags"]: continue
            order = [t[0][3:] for t in sorted(r["tags"], key=lambda t: t[1])]
            seen_orders[" > ".join(order)] = seen_orders.get(" > ".join(order), 0) + 1
            if idx == 0: print("current source renders as:", " > ".join(order))
            if order == target:
                xs = [t[2] for t in r["tags"]]
                hits.append((max(xs) - min(xs), [names[p] for p in perm], lens))
        hits.sort()
        print(f"{len(hits)} of {len(vs)} combinations give {' > '.join(target)}")
        print("orders seen:", ", ".join(f"{k} ({v})" for k, v in sorted(seen_orders.items(), key=lambda kv: -kv[1])[:6]))
        for spread, decl, lens in hits[:10]:
            print(f"  declare {','.join(decl)} | pin lengths {lens} (in source order) | tag x spread {spread} px")
        return

    res = probe(srcs, out, budget_ms=20000 + 1500 * len(srcs))
    bad = 0
    for i, (src, r) in enumerate(zip(srcs, res)):
        kind = src.split("\n")[1 if src.startswith("%%") else 0].split()[0]
        if not r.get("ok"):
            bad += 1
            print(f"block {i:02d} {kind:16s} ERROR {r.get('error')}")
            continue
        sc = r.get("scale", 1)
        warn = "  << text below ~11 px, shrink the diagram" if sc < 0.72 else ""
        print(f"block {i:02d} {kind:16s} ok  scale {sc:.2f}{warn}  {tag_summary(r['tags'])}")
        if not a.no_png:
            screenshot(src, out / f"block-{i:02d}.png", r.get("height", 1200))
    print(f"{len(srcs)} blocks, {bad} errors" + ("" if a.no_png else f", PNGs in {out}"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
