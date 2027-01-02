#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools==4.60.1", "brotli==1.1.0", "tiktoken==0.12.0", "pyyaml==6.0.3"]
# ///
"""Writes report_4/index.html from report_4/template.html. Run analyse_main.py first.

    experiments/E01_trace_methodology_261228/make_report_4.py
"""
import csv, glob, html, json, math, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "common"))
from compress_cards import first_cards, markdown, size  # noqa: E402

OUT, RUNS = HERE / "report_4", HERE.parents[1] / "runs" / HERE.name
D = json.loads((HERE / "report_3_data.json").read_text())
C, T = D["conditions"], D["tasks"]
L = json.loads((HERE / "retrieval_labels" / "result.json").read_text())["at_least_2"]["mean"]
POOL = [r for r in csv.DictReader((HERE / "pool" / "pool.csv").open()) if r["chosen"] == "True"]

A, B, CC = "#94a3b8", "#e11d48", "#2563eb"
INK, MUT, HAIR = "#0f172a", "#64748b", "#e2e8f0"
OK, WARN, BAD = "#16a34a", "#eab308", "#475569"

COND = [
    ("A_none", "경험 없음", "추가 입력 없음", A),
    ("B_raw", "원본검색", "입력 약 14–16k 토큰", B),
    ("C2_contrast", "계층요약", "입력 약 18k 토큰", "#1d4ed8"),
]
# The appendix (Sub RQ): the three summaries, with the best one being the one of the main text
VARIANTS = [
    ("C1_round2", "2차 압축", "실패대조 없음 · 23.8k 토큰", "#93b4f5"),
    ("C1_round3", "3차 압축", "실패대조 없음 · 17.7k 토큰", "#93b4f5"),
    ("C2_contrast", "3차 압축 + 실패대조", "본문의 계층요약 · 18.1k 토큰", "#1d4ed8"),
]
INKS = {"원본검색": B, "계층요약": "#1d4ed8"}  # the two terms in the drawings
esc = html.escape


def text(x, y, s, size_=14, fill=INK, anchor="start", weight=400, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size_}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{s}</text>'


def svg(w, h, body, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">{body}</svg>'


def bars(conds=COND, ref=None):
    """Success rates of some conditions; ref draws a dashed line at the rate of one more."""
    x0, y0, ph, step = 54, 262, 236, 930 / len(conds)
    out = []
    for g in (0, 25, 50, 75, 100):
        gy = y0 - ph * g / 100
        out.append(f'<line x1="{x0}" x2="984" y1="{gy:.1f}" y2="{gy:.1f}" stroke="{INK if g == 0 else HAIR}" stroke-width="{1.5 if g == 0 else 1}" stroke-dasharray="{"" if g in (0, 100) else "4 4"}"/>')
        out.append(text(x0 - 10, gy + 4.5, f"{g}%", 12.5, MUT, "end", 500))
    if ref:
        pct = 100 * C[ref]["success"] / C[ref]["runs"]
        ry = y0 - ph * pct / 100
        out += [f'<line x1="{x0}" x2="984" y1="{ry:.1f}" y2="{ry:.1f}" stroke="{B}" stroke-width="1.8" stroke-dasharray="6 5"/>', text(x0 + 6, ry - 7, f"원본검색 {pct:.0f}%", 13, B, weight=700)]
    for i, (c, name, tok, col) in enumerate(conds):
        k, n = C[c]["success"], C[c]["runs"]
        pct = 100 * k / n
        x = x0 + i * step + step / 2 - 70
        top = y0 - ph * pct / 100
        mid = x + 70
        out.append(
            f'<g><title>{name}: {k}/{n} ({pct:.0f}%)</title>'
            f'<rect x="{x:.1f}" y="{top:.1f}" width="140" height="{y0 - top:.1f}" rx="7" fill="{col}"/></g>'
        )
        out += [
            text(mid, top - 10, f"{pct:.0f}%", 22, "#475569" if c == "A_none" else "#1d4ed8" if c.startswith("C") else col, "middle", 800),
            text(mid, top + 24, f"{k}/{n}", 13.5, INK if col == "#93b4f5" else "#fff", "middle", 700),
            text(mid, y0 + 24, name, 14.5, INKS.get(name, INK), "middle", 700),
            text(mid, y0 + 43, tok, 12.5, MUT, "middle", 500),
        ]
    return svg(1000, 318, "".join(out), "조건별 성공률: " + ", ".join(f"{n} {C[c]['success']}/50" for c, n, *_ in conds))


def ends():
    out, y = [], 36
    parts = (("성공", OK, 128), ("스텝 부족", WARN, 194), ("되돌릴 수 없는 실수", BAD, 288))
    for name, col, lx in parts:
        out += [f'<rect x="{lx}" y="4" width="12" height="12" rx="3" fill="{col}"/>', text(lx + 17, 14.5, name, 12, INK, weight=600)]
    for c, name, *_ in COND:
        e = C[c]["ends"]
        vals = (e["success"], e.get("no_budget", 0) + e.get("steps_out", 0), e["stuck"])
        assert sum(vals) == 50
        x = 128
        out.append(text(120, y + 19, name, 12.5, INKS.get(name, INK), "end", 600))
        for v, col in zip(vals, (OK, WARN, BAD)):
            w = v * 7.4
            out += [
                f'<rect x="{x:.1f}" y="{y}" width="{max(0, w - 2):.1f}" height="29" rx="4" fill="{col}" fill-opacity=".9"><title>{v}회</title></rect>',
                text(x + w / 2 - 1, y + 19, f"{v}", 12.5, INK if col == WARN else "#fff", "middle", 700),
            ]
            x += w
        y += 40
    return svg(500, y + 2, "".join(out), "조건별 50회 에피소드 종료 유형")


def distance():
    button = (0.323, -0.3025, 1.166)
    X, Y = (lambda s: 38 + s * 0.98), (lambda d: 222 - d * 5.5)
    out = [f'<line x1="38" x2="484" y1="{Y(g):.1f}" y2="{Y(g):.1f}" stroke="{HAIR if g else INK}"/>' + text(30, Y(g) + 4, g, 11.5, MUT, "end") for g in (0, 10, 20, 30)]
    out += [text(38, 15, "그리퍼–버튼 거리 (cm)", 12, MUT, weight=600)] + [text(X(s), 242, s, 11.5, MUT, "middle") for s in (0, 100, 200, 300, 400)] + [text(484, 242, "스텝", 11.5, MUT, "end", 600)]
    out += [
        f'<rect x="38" y="{Y(30):.1f}" width="446" height="{Y(15) - Y(30):.1f}" fill="{OK}" fill-opacity=".06"/>',
        f'<line x1="38" x2="484" y1="{Y(15):.1f}" y2="{Y(15):.1f}" stroke="{OK}" stroke-width="1.6" stroke-dasharray="5 4"/>',
        text(480, Y(15) - 6, "성공 기준: 15cm 넘게 물러남", 11.5, OK, "end", 700),
    ]
    for exp, col in (("E01_03_collect", A), ("E01_12_same_task_neon", B)):
        f = glob.glob(str(RUNS / exp / "*TurnOnMicrowave_s0" / "record" / "*" / "states.jsonl"))[0]
        pts = [(r["step"], 100 * math.dist(r["tcp"], button)) for r in map(json.loads, open(f))]
        out.append(f'<polyline points="{" ".join(f"{X(s):.1f},{Y(d):.1f}" for s, d in pts)}" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/>')
        if col == B:
            out += [
                f'<circle cx="{X(pts[-1][0]):.1f}" cy="{Y(pts[-1][1]):.1f}" r="5.5" fill="{B}" stroke="#fff" stroke-width="1.8"/>',
                text(X(pts[-1][0]) + 10, Y(pts[-1][1]) - 10, f"성공 로그 1개: {pts[-1][0]}스텝에 성공", 12, B, weight=700),
            ]
        else:
            first = next(i for i, (_, d) in enumerate(pts) if d < 3)
            far = max(pts[first:], key=lambda p: p[1])
            out += [text(X(275), Y(10.8), f"경험 없음: 최대 {far[1]:.1f}cm 물러남 (실패)", 11.5, "#475569", "middle", 600)]
    return svg(500, 252, "".join(out), "스텝에 따른 그리퍼와 버튼 거리 궤적")


SIGNAL, NOISE = "#f59e0b", "#cbd5e1"


def doc(x, y, w, h, rows, hot, col, fade=1.0, dash=""):
    gap = (h - 10) / rows
    lines = "".join(
        f'<rect x="{x + 5}" y="{y + 5 + gap * (i + .5) - min(2, gap * .3):.1f}" width="{(w - 10) * (1, .82, .93, .7)[i % 4]:.1f}" height="{min(4, gap * .6):.1f}" rx="1" fill="{SIGNAL if i in hot else NOISE}"/>'
        for i in range(rows))
    return f'<g opacity="{fade}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#fff" stroke="{col}" stroke-width="1.6" stroke-dasharray="{dash}"/>{lines}</g>'


def flow():
    """The experiment in three steps, without the details of the two ways (those are in the appendix)."""
    heads = "<defs>" + "".join(f'<marker id="f{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for c in (A, B, CC)) + "</defs>"
    box = lambda x, y, w, h, col, bg: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{bg}" stroke="{col}" stroke-width="1.8"/>'  # noqa: E731
    path = lambda d, col: f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.2" class="flow" marker-end="url(#f{col[1:]})"/>'  # noqa: E731
    o = [heads] + [text(x, 18, t, 15, INK, "middle", 700) for x, t in ((130, "1. 경험 모으기"), (500, "2. 경험 전달하기"), (870, "3. 평가하기"))]
    o.append(box(10, 36, 240, 204, HAIR, "#f8fafc"))
    for i in range(12):
        o.append(doc(37 + (i % 6) * 32, 62 + (i // 6) * 44, 26, 34, 4, {i * 7 % 4}, A))
    o += [
        text(130, 184, f"성공 로그 {len(POOL)}개", 17, INK, "middle", 800),
        text(130, 208, "기본 동작 18종 × 주방 5곳", 13.5, MUT, "middle", 500),
    ]
    rows = ((36, A, "#f8fafc", "#475569", "경험 없음", "로그를 주지 않음"),
            (108, B, "#fff1f2", B, "원본검색", "3–5개를 골라 원본 그대로"),
            (180, CC, "#eff6ff", "#1d4ed8", "계층요약", "전체를 문서 하나로"))
    for y, col, bg, ink, name, sub in rows:
        o += [box(340, y, 320, 60, col, bg), text(360, y + 36, name, 16, ink, weight=700), text(642, y + 36, sub, 13.5, "#475569", "end", 500)]
        o.append(path(f"M664 {y + 30}C706 {y + 30} 700 {138 + (y - 108) / 5:.0f} 744 {138 + (y - 108) / 5:.0f}", col))
    o += [path("M254 138H334", B), path("M254 160C296 160 292 210 334 210", CC)]
    o += [
        box(750, 36, 240, 204, INK, "#fff"),
        text(870, 92, "처음 보는 복합 동작", 17, INK, "middle", 800),
        text(870, 117, "10종 × 새로운 주방 5곳", 13.5, MUT, "middle", 500),
        f'<line x1="780" x2="960" y1="140" y2="140" stroke="{HAIR}"/>',
        text(870, 172, "방식마다 50회씩", 13.5, MUT, "middle", 500),
        text(870, 200, "성공률 비교", 17, INK, "middle", 800),
    ]
    return svg(1000, 246, "".join(o), "실험 과정: 기본 동작의 성공 로그를 모아 세 방식으로 전달하고, 처음 보는 복합 동작의 성공률을 비교한다")


def concept():
    """Two drawings of the idea, side by side: a few records as they are, or all of them rewritten until they fit."""
    def link(x1, y1, x2, y2, col, head=""):
        m = (y1 + y2) / 2
        return f'<path d="M{x1} {y1}C{x1} {m} {x2} {m} {x2} {y2}" fill="none" stroke="{col}" stroke-width="1.8" class="flow" {head}/>'

    def head(name, col):
        return f'<defs><marker id="{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{col}"/></marker></defs>', f'marker-end="url(#{name})"'

    xs = [31 + 36 * i for i in range(12)]
    hots = [{i * 7 % 4} for i in range(12)]
    top = text(245, 14, "쌓인 경험 로그", 12.5, MUT, "middle", 600)

    # left: search takes three, one that was needed stays behind
    defs, end = head("cb", B)
    took, missed = (2, 5, 10), 7
    o = [defs, top]
    for i, x in enumerate(xs):
        col, fade, dash = (B, 1, "") if i in took else (BAD, 1, "4 3") if i == missed else (A, .45, "")
        o.append(doc(x, 24, 26, 34, 4, hots[i], col, fade, dash))
    o.append(text(xs[missed] + 13, 74, "놓친 경험", 11.5, BAD, "middle", 700))
    o += [link(xs[i] + 13, 60, 245 + d, 102, B, end) for i, d in zip(took, (-34, 0, 34))]
    o += [f'<rect x="185" y="105" width="120" height="32" rx="8" fill="#fff1f2" stroke="{B}" stroke-width="1.6"/>', text(245, 126, "검색기", 14, B, "middle", 700)]
    for n, x in enumerate((99, 203, 307)):
        o += [link(245 + (n - 1) * 34, 138, x + 42, 177, B, end), doc(x, 180, 84, 100, 9, ({1, 6}, {3, 4}, {2, 7})[n], B)]
    o.append(text(245, 302, "고른 로그를 원본 그대로", 13, B, "middle", 700))
    left = svg(490, 310, "".join(o), "원본검색 개념도: 쌓인 로그 중 일부를 검색기로 골라 원본 그대로 모델에 준다")

    # right: every record, summarized in groups and merged again
    col = "#1d4ed8"
    defs, end = head("cc", CC)
    o = [defs, top] + [doc(x, 24, 26, 34, 4, hots[i], CC) for i, x in enumerate(xs)]
    mid, low = [xs[3 * g + 1] + 13 for g in range(4)], (134, 350)
    for g, c in enumerate(mid):
        o += [link(xs[3 * g + k] + 13, 60, c + (k - 1) * 8, 89, CC) for k in range(3)]
        o += [doc(c - 17, 90, 34, 40, 5, {1, 3}, CC), link(c, 131, low[g // 2] + (-8, 8)[g % 2], 156, CC)]
    for n, c in enumerate(low):
        o += [doc(c - 20, 157, 40, 44, 5, {0, 2, 3}, CC), link(c, 202, 245 + (-12, 12)[n], 223, CC, end)]
    o += [
        text(242, 115, "나눠서 요약", 12, col, "middle", 600),
        text(242, 184, "합쳐서 다시 압축", 12, col, "middle", 600),
        doc(203, 226, 84, 58, 6, {0, 1, 2, 4, 5}, CC),
        text(245, 302, "전체를 담은 문서 하나", 13, col, "middle", 700),
    ]
    return left, svg(490, 310, "".join(o), "계층요약 개념도: 모든 로그를 나눠 요약하고 합쳐 다시 압축해 하나의 문서로 만든다")


def retrieval():
    """One scene of condition B, step by step: the action, what the search ranked first, what the model picked, what went in."""
    notes = HERE / "E01_15_main_api/notes/raw"
    d = json.loads((notes / "PrepareCoffee_s20.json").read_text())
    ko = {"Open the cabinet door.": "수납장 문 열기",
          "Pick the mug from the counter and place it under the coffee machine dispenser.": "머그를 커피머신에 놓기",
          "Navigate to the coffee machine.": "커피머신 앞으로 이동하기",
          "OpenCabinet": "수납장 문 열기", "CoffeeSetupMug": "머그를 커피머신에 놓기", "TurnOnMicrowave": "전자레인지 버튼 누르기"}
    act = ("수납장 문 열기", "머그를 커피머신에 놓기", "커피머신 버튼 누르기")
    use = ('<span class="bad">필요 없음</span><br><small>수납장이 이미 열려 있음</small>', '<span class="ok">필요함</span><br><small>같은 동작</small>',
           '<span class="ok">필요함</span><br><small>기계는 달라도 누르는 동작이 같음</small>')
    out = "<tr><th>1. 나눈 동작</th><th>2. 검색 1순위</th><th>3. LLM이 고른 것</th><th>4. 넣은 로그</th><th>이 작업에는</th></tr>"
    total = sum(int(t["md_tokens"]) for t in d["taken"])
    assert len(d["actions"]) == 3
    for a, name, why in zip(d["actions"], act, use):
        (task,), first = a["tasks"], ko[a["candidates"][0]]
        sizes = [int(t["md_tokens"]) for t in d["taken"] if t["task"] == task]
        pick = ko[task] if ko[task] == first else f"<b>{ko[task]}</b>"
        out += f"<tr><td>{name}</td><td>{first}</td><td>{pick}</td><td>{len(sizes)}개 <small>({sum(sizes):,} 토큰)</small></td><td>{why}</td></tr>"
    waste = sum(int(t["md_tokens"]) for t in d["taken"] if t["task"] == "OpenCabinet") / total
    records = re.findall(r'<record number="\d+">\n(.*?)\n</record>', (notes / "PrepareCoffee_s20.md").read_text(), re.S)
    assert len(records) == len(d["taken"])
    button = next(r for r, t in zip(records, d["taken"]) if t["task"] == "TurnOnMicrowave")
    return out, f"{100 * waste:.0f}", esc(button, quote=False)


def rounds(contrast):
    """The cards of every stage of a summary: first the cards of the records, then those after each round."""
    notes = HERE / ("E01_16_contrast_api/notes/contrast" if contrast else "E01_15_main_api/notes/nexussum")
    read = lambda n: [c for p in sorted((notes / f"rounds/{n}").glob("*.json")) for c in json.loads(p.read_text())["cards"]]  # noqa: E731
    return [first_cards(HERE / "pool", contrast)] + [read(n) for n in (1, 2, 3)]


HOT = [
    r"robot\.goto\(\(0\.12, sy, sz\), pitch=0, yaw=0, roll=0\)",
    r"pull(?:ed)? (?:it )?straight back (?:to )?16(?: to |-)22 cm",
    r"back (?:straight )?out",
    r"[Ss]uccess came only during (?:the retreat|that long retreat)",
    r"backed straight out",
    r"success (?:came )?during the (?:long )?retreat",
    r"pulled the hand back clear of the panel",
    r"retreat 16-22 cm, not 4-10(?: cm)?",
    r"(?:the )?failures retreated only about 5-8 cm",
]


def paint(s):
    return re.sub("|".join(HOT), lambda m: f"<mark>{m[0]}</mark>", esc(s, quote=False))


def shrink():
    skill = "TurnOnMicrowave"
    raw = next(r for r in POOL if r["task"] == skill and r["seed"] == "0")
    full = (RUNS / raw["experiment"] / raw["run"] / "trace.md").read_text()
    sizes = [sum(int(r["md_tokens"]) for r in POOL if r["task"] == skill)]
    stages = rounds(contrast=True)
    docs, totals = ["[5개 중 1개]\n\n" + full], [sum(int(r["md_tokens"]) for r in POOL)]
    held = []
    for cards in stages:
        mine = [c for c in cards if skill in c["tasks"]]
        held.append(len(mine))
        totals.append(size("\n".join(map(markdown, cards))))
        sizes.append(sum(size(markdown(c)) for c in mine))
        docs.append("\n".join(map(markdown, mine)))
    names = ["원본 로그 5개", "카드 5장 + 실패대조", "1차 압축", "2차 압축", "3차 압축 (실험에 사용)"]
    top = 128 / math.sqrt(sizes[0])
    btn = "".join(
        f'<button aria-pressed="false"><span class="bar-wrap"><i style="height:{max(8, top * math.sqrt(s)):.0f}px;width:{max(16, 74 * math.sqrt(s / sizes[0])) if s else 0:.0f}%"></i></span><b>{n}</b><span>{s:,} 토큰</span></button>'
        for n, s in zip(names, sizes)
    )
    return btn, [paint(d) for d in docs], sizes, totals, [len(c) for c in stages], held


KO = {
    "KettleBoiling": "주전자 불에 올리기",
    "GetToastedBread": "토스트 구워 접시에 놓기",
    "PreSoakPan": "팬 담그고 물 틀기",
    "PrepareCoffee": "커피 내리기",
    "ArrangeTea": "차 쟁반 차리기",
    "DeliverStraw": "빨대를 컵에 꽂기",
    "LoadDishwasher": "식기세척기 넣고 닫기",
    "WashLettuce": "상추 씻기",
    "WaffleReheat": "와플 데우기 (전자레인지)",
    "SteamInMicrowave": "채소 데우기 (전자레인지)",
}


TERM = {"원본검색": "tb", "계층요약": "tc"}  # the color of the two terms


def heat(conds=COND):
    out = "<tr><th>복합 동작</th>" + "".join(f'<th class="n {TERM.get(n, "")}">{n}</th>' for _, n, *_ in conds) + "</tr>"
    for t, n in KO.items():
        cells = ""
        for c, *_ in conds:
            k = sum(T[t][c].values())
            win = conds is COND and c != "A_none" and k >= 2 + sum(T[t]["B_raw" if c == "C2_contrast" else "C2_contrast"].values())
            cells += f'<td class="n{" win " + ("wb" if c == "B_raw" else "wc") if win else ""}" style="background:rgba(22,163,74,{k * .085:.3f});color:{INK}">{k}/5</td>'
        out += f"<tr><td>{f'<b>{n}</b>' if " win " in cells else n}</td>{cells}</tr>"
    return out + '<tr class="sum"><td><b>합계 (성공률)</b></td>' + "".join(f'<td class="n"><b>{C[c]["success"]}/50</b> <small>({100*C[c]["success"]/50:.0f}%)</small></td>' for c, *_ in conds) + "</tr>"


# The three tasks looked at closely: their two stages. When the first one was done is read by hand from the traces
# (report_4/phases.csv: the last reply of that stage); the step comes from the trace, the rest from results.csv.
PHASES = {
    "ArrangeTea": ("쟁반에 옮기기", "수납장 문 닫기"),
    "PrepareCoffee": ("머그를 커피머신에 놓기", "버튼 누르기"),
    "LoadDishwasher": ("컵·그릇 담기", "선반 넣고 문 닫기"),
}


def stages():
    out = {}
    rows = {(r["condition"], r["task"], r["seed"]): (e, r) for e in ("E01_15_main_api", "E01_16_contrast_api") for r in csv.DictReader((HERE / e / "results.csv").open()) if r["status"] == "ok" and r["draft"] != "True"}
    for p in csv.DictReader((OUT / "phases.csv").open()):
        e, r = rows[p["condition"], p["task"], p["seed"]]
        placed = None
        if p["placed_reply"]:
            replies = re.split(r"\n(?=## Reply \d)", (RUNS / e / r["run"] / "trace.md").read_text())
            placed = int(re.findall(r"step (\d+) of", replies[int(p["placed_reply"])])[-1])
            assert placed < int(r["step"])
        out.setdefault((p["task"], p["condition"]), []).append((placed, int(r["step"]), int(r["step_limit"]), r["success"] == "True"))
    assert len(out) == 6 and all(len(v) == 5 for v in out.values())
    return out


def phases(runs):
    """Where the failed runs of the three tasks ended: before or after their first stage was done."""
    out = '<tr><th rowspan="2">복합 동작</th><th rowspan="2">앞 단계 → 뒤 단계</th><th class="n tb" colspan="2">원본검색의 실패</th><th class="n tc" colspan="2">계층요약의 실패</th></tr>'
    out += "<tr>" + '<th class="n">앞 단계</th><th class="n">뒤 단계</th>' * 2 + "</tr>"
    early = late = 0
    for task, (one, two) in PHASES.items():
        cells = ""
        for c, rgb in (("B_raw", "225,29,72"), ("C2_contrast", "37,99,235")):
            rows = runs[task, c]
            assert sum(ok for *_, ok in rows) == sum(T[task][c].values())
            k = [sum(not ok and placed is None for placed, *_, ok in rows), sum(not ok and placed is not None for placed, *_, ok in rows)]
            early, late = early + k[0], late + k[1]
            cells += "".join(f'<td class="n" style="background:rgba({rgb},{v * .1:.2f})">{f"{v}번" if v else "–"}</td>' for v in k)
        out += f"<tr><td>{KO[task]}</td><td>{one} → {two}</td>{cells}</tr>"
    assert (early, late) == (2, 8)
    return out


def meter(name, pct, col, cls="", note=""):
    return (f'<div class="meter-row"><div class="meter-hd"><span class="{cls}">{name}</span><span><b>{pct}%</b>{f" <small>{note}</small>" if note else ""}</span></div>'
            f'<div class="meter-track"><div class="meter-fill" style="width:{pct}%;background:{col}"></div></div></div>')


def quality():
    pct = lambda v: math.floor(100 * v + .5)  # noqa: E731
    rows = lambda chance, got: meter("무작위로 골랐을 때", pct(chance), A) + meter("원본검색", pct(got), B, "tb")  # noqa: E731
    return (rows(L["random"][0], L["coverage"]) + meter("같은 길이로 가장 잘 골랐을 때", pct(L["in_budget"]), "#475569"),
            rows(L["random"][1], L["precision"]))


def covered():
    """Successes over the tasks for which the retrieval found a record for every needed action (2 points or more), and over the rest."""
    best = {}
    for r in csv.DictReader((HERE / "retrieval_labels" / "scores.csv").open()):
        k = r["scene"].rsplit("_s", 1)[0], r["scene"], r["need"]
        best[k] = max(best.get(k, 0), int(r["score"]))
    full = {t for t in T if all(v >= 2 for (u, *_), v in best.items() if u == t)}
    assert full == {"PrepareCoffee", "GetToastedBread"} and len(T) == 10
    won = lambda c, ts: f"{sum(sum(T[t][c].values()) for t in ts)}/{5 * len(ts)}"  # noqa: E731
    diff = [sum(T[t]["C2_contrast"].values()) - sum(T[t]["B_raw"].values()) for t in set(T) - full]
    assert (sum(d > 0 for d in diff), diff.count(0), sum(d < 0 for d in diff)) == (4, 3, 1)
    assert [t for t in T if sum(T[t]["A_none"].values()) > min(sum(T[t][c].values()) for c in ("B_raw", "C2_contrast"))] == ["ArrangeTea"]
    def meters(ts):
        out = ""
        for name, c, col, cls in (("경험 없음", "A_none", A, ""), ("원본검색", "B_raw", B, "tb"), ("계층요약", "C2_contrast", CC, "tc")):
            k, n = map(int, won(c, ts).split("/"))
            pct = math.floor(100 * k / n + .5)
            out += meter(name, pct, col, cls, f"{k}/{n}")
        return out

    return {"FULLBARS": meters(full), "MISSBARS": meters(set(T) - full)} | {f"{n}{x}": won(c, ts) for n, ts in (("FULL", full), ("MISS", set(T) - full)) for x, c in (("A", "A_none"), ("B", "B_raw"), ("C", "C2_contrast"))}


# The scenes shown first: in each of the four tasks that the summary did best, a kitchen where only the summary succeeded.
# The captions are read by hand from the ends of the traces.
REEL = (
    ("LoadDishwasher", "20", "dish_A", "dish_B", "dish_C2", "컵과 그릇을 담고, 선반을 밀어 넣고, 문을 닫는 작업",
     "선반까지 넣었지만 문을 닫기 전에 스텝 부족", "문을 닫다가 스텝 부족", "선반을 넣고 문까지 닫음"),
    ("WashLettuce", "20", "lettuce_A", "lettuce_B", "lettuce_C2", "상추를 집어 물줄기 아래에 놓고, 물을 트는 작업",
     "상추는 옮겼지만 물을 틀지 못함", "물은 틀었지만 상추가 물줄기에서 벗어남", "상추를 물이 닿는 곳으로 옮김"),
    ("DeliverStraw", "24", "straw_A", "straw_B", "straw_C2", "서랍에서 빨대를 꺼내 유리컵에 꽂는 작업",
     "서랍에서 빨대를 집다가 놓침", "빨대를 집지 못하고 서랍을 닫아 버림", "빨대를 꺼내 컵에 꽂음"),
    ("GetToastedBread", "22", "toast22_A", "toast22_B", "toast22_C2", "빵을 구워 접시에 옮기는 작업",
     "빵을 옮기다 바닥에 떨어뜨림", "토스터에서 빵을 꺼내지 못함", "빵을 꺼내 접시에 놓음"),
)


def reel():
    won = {}
    for e in ("E01_15_main_api", "E01_16_contrast_api"):
        for r in csv.DictReader((HERE / e / "results.csv").open()):
            if r["status"] == "ok" and r["draft"] != "True":
                won[r["task"], r["seed"], r["condition"]] = r["success"] == "True"
    best = {t for t in T if sum(T[t]["C2_contrast"].values()) > max(sum(T[t][c].values()) for c in ("A_none", "B_raw"))}
    assert best == {x[0] for x in REEL}
    out = ""
    for i, (task, seed, *clips, what, a, b, c) in enumerate(REEL, 1):
        assert [won[task, seed, k] for k, *_ in COND] == [False, False, True]
        figs = ""
        for clip, (k, name, *_), cls, say in zip(clips, COND, ("bad", "b", "c"), (a, b, c)):
            ok = k == "C2_contrast"
            n = sum(T[task][k].values())
            tally = {0: "5번 모두 실패", 5: "5번 모두 성공"}.get(n, f"5번 중 {n}번 성공")
            figs += (f'<figure><div class="clip"><video src="media/{clip}.mp4" poster="media/{clip}.jpg" muted playsinline preload="none" aria-label="{KO[task]}, {name}: {say}"></video>'
                     f'<span class="mark {"y" if ok else "n"}">{"성공" if ok else "실패"}</span></div>'
                     f'<figcaption><span class="pill {cls}">{name}</span> <small>{tally}</small><p>{say}</p></figcaption></figure>')
        out += f'<div class="slide" role="group" aria-label="{i} / {len(REEL)}"><div class="card-hd"><h3>{KO[task]}</h3><span>{what}</span></div><div class="g3">{figs}</div></div>'
    return out


def dots():
    rows = [r for r in csv.DictReader((HERE / "E01_12_same_task_neon/results.csv").open()) if r["draft"] != "True"]
    before = {(r["task"], r["seed"]): r["success"] == "True" for r in csv.DictReader((HERE / "E01_03_collect/results.csv").open()) if r["status"] == "ok" and r["draft"] != "True"}
    out, tot = "", [0, 0, 0]
    for t, n in (("TurnOnMicrowave", "전자레인지 버튼 누르기"), ("CoffeeSetupMug", "머그를 커피머신에 놓기"), ("OpenCabinet", "수납장 열기"), ("", "합계")):
        r = [x for x in rows if x["task"] == t]
        a = [before[t, x["seed"]] for x in r]
        b = sorted((x["success"] == "True" for x in r), reverse=True)
        if t:
            tot = [tot[0] + sum(a), tot[1] + sum(b), tot[2] + len(r)]
            line = lambda v: "".join(f'<i class="{"y" if s else ""}"></i>' for s in v) + f'<span class="f">{sum(v)}/{len(v)}</span>'  # noqa: E731
            out += f'<div class="t">{n}</div><div class="r">{line(a)}</div><div class="r">{line(b)}</div>'
        else:
            assert tot == [0, 12, 13]
            out += f'<div class="t"><b>{n}</b></div><div class="r">{tot[0]}/{tot[2]}</div><div class="r" style="color:{B};font-weight:800">{tot[1]}/{tot[2]} (92%)</div>'
    return out


def faucet():
    """The two kitchens where nobody had turned on the faucet, by the record that was given."""
    def won(*names):
        rows = [r for e in names for r in csv.DictReader((HERE / e / "results.csv").open())
                if r["task"] == "TurnOnSinkFaucet" and r["seed"] in ("0", "2") and r["status"] == "ok" and r["draft"] != "True"]
        assert len(rows) == 4
        return [r["success"] == "True" for r in rows]
    given = (("이유가 틀리게 적힌 로그", "앞으로 돌려서 켰다고 적힘 (실제로는 바깥쪽으로 기울임)", won("E01_08_faucet_neon", "E01_09_faucet_opus")),
             ("같은 로그에서 보고서만 뺀 것", "이유가 적혀 있지 않음", won("E01_10_faucet_neon_no_report", "E01_11_faucet_opus_no_report")),
             ("이유가 맞게 적힌 다른 로그", "이유와 방법이 정확히 적힘", won("E01_13_last_six_neon", "E01_14_last_six_opus")))
    assert [sum(w) for *_, w in given] == [0, 0, 4]
    return "".join(f'<div class="t">{n}</div><div>{what}</div><div class="r">{"".join(f"""<i class="{"y" if x else ""}"></i>""" for x in w)}<span class="f">{sum(w)}/4</span></div>' for n, what, w in given)


def collected():
    """How the pool came about: runs and successes without experience, the retries with a record, and the scenes each solved."""
    alone, retry, first = {}, [0, 0], set()
    for e in (HERE / "pool/experiments.txt").read_text().split():
        for r in csv.DictReader((HERE / e / "results.csv").open()):
            if r["status"] != "ok" or r["draft"] == "True":
                continue
            won = r["success"] == "True"
            if r["condition"] == "none":
                n = alone.setdefault("PNEON" if "gemini" in r["model"] else "POPUS", [0, 0])
                if won:
                    first.add((r["task"], r["seed"]))
            else:
                n = retry
            n[0] += won
            n[1] += 1
    assert [n for _, n in alone.values()] == [90, 90]
    wins = sum(k for k, _ in alone.values()) + retry[0]
    assert wins == sum(1 for _ in csv.DictReader((HERE / "pool/pool.csv").open()))
    return {k: f"{a}/{b}" for k, (a, b) in alone.items()} | {
        "PRUNS": retry[1], "PWINS": retry[0], "PFIRST": len(first), "PMORE": len(POOL) - len(first), "PCAND": wins}


DEMO = [
    {
        "say": "버튼이 작게 보여 카메라 사진을 확대합니다.",
        "from": 0,
        "to": 0,
        "pics": 1,
        "code": ["robot.look('right', …, zoom=6, grid=True)", "robot.look('left', …, zoom=6, grid=True)"],
        "res": "[picture attached] ×2",
    },
    {
        "say": "두 사진에서 시작 버튼의 3차원 위치를 계산합니다.",
        "from": 0,
        "to": 0,
        "code": ["S = robot.to_world('right', (312, 278), pair=('left', (441, 252.5)))", "…"],
        "res": "START: Spot (0.325, -0.302, 1.167) …",
    },
    {
        "say": "손을 닫고 버튼 앞 12cm에 맞춥니다.",
        "from": 0,
        "to": 35,
        "marks": [[36, 0]],
        "code": ["m = robot.goto((sx - 0.12, sy, sz), …, grip='close')"],
        "res": "Move: at (0.208, -0.294, 1.162) …",
    },
    {
        "say": "다가가 천천히 누른 뒤 20cm 물러나자 성공으로 끝납니다.",
        "from": 35,
        "to": 88,
        "marks": [[46, 0], [73, 1], [99, 2]],
        "hold": 4200,
        "code": ["robot.goto((0.28, sy, sz), …)", "robot.goto((0.345, sy, sz), …, speed=0.08)", "robot.goto((0.12, sy, sz), …)"],
        "res": "EpisodeOver: the environment reports SUCCESS",
    },
]


def tint(page):
    """Colors the words wherever they stand: the two kinds of task, and the two methods.

    The methods are left alone in drawings and where the template has already given them a color."""
    a, b = page.index("<body>"), page.index("<script>", page.index("<body>"))
    nav = page.index("</nav>", a)
    out, drawing, tag_before = [], False, ""
    for part in re.split(r"(<[^>]+>)", page[nav:b]):
        if part.startswith("<"):
            drawing = part.startswith("<svg") or (drawing and part != "</svg>")
            tag_before = part
        else:
            tag = "tspan" if drawing else "span"
            part = re.sub(r"(기본|복합) 동작(\((?:Atomic|Composite)\))?",
                          lambda m: f'<{tag} class="{"t1" if m[1] == "기본" else "t2"}">{m[0]}</{tag}>', part)
            if not drawing and not re.search(r'class="[^"]*\b(tb|tc|pill|b|c)\b', tag_before):
                part = re.sub("|".join(TERM), lambda m: f'<span class="{TERM[m[0]]}">{m[0]}</span>', part)
        out.append(part)
    return page[:nav] + "".join(out) + page[b:]


def main():
    trace = (RUNS / "E01_12_same_task_neon/20261230_223258_trace_TurnOnMicrowave_s0/trace.md").read_text()
    for r in DEMO:
        for part in re.split(r"…|\n| ×\d", "\n".join(r["code"]) + "\n" + r["res"]):
            assert re.sub(r"\s+", "", part) in re.sub(r"\s+", "", trace) or part.strip().startswith("[picture"), part
    btn, docs, sizes, totals, counts, mine = shrink()
    js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")  # noqa: E731
    k = lambda i: f"{totals[i] / 1000:.0f}k"  # noqa: E731
    notes = [
        f"LLM의 생각, 코드, 실행 결과가 모두 남아 있는 로그입니다. 5개 중 1개를 보여 줍니다. 전체 로그 {len(POOL)}개는 {k(0)} 토큰입니다.",
        f"로그마다 장면, 성공의 핵심, 단계별 코드만 남기고, 실패 로그와 비교한 내용(Decided, Evidence)을 더했습니다. 전체로는 카드 {counts[0]}장, {k(1)} 토큰입니다.",
        f"주방마다 따로 있던 카드를 합치기 시작했습니다. 5장이던 전자레인지 카드는 {mine[1]}장이 되었습니다. 전체로는 카드 {counts[1]}장, {k(2)} 토큰입니다.",
        f"남은 카드를 다시 묶어 더 짧게 썼습니다. 전체로는 카드 {counts[2]}장, {k(3)} 토큰입니다.",
        f"실험에서 로봇에게 준 내용입니다. ‘누른 뒤 16–22cm 물러나라’는 핵심과, 실패한 로그는 5–8cm만 물러났다는 근거가 남아 있습니다. 전체로는 카드 {counts[3]}장, {k(4)} 토큰입니다.",
    ]
    print("microwave cards:", mine)
    put = {
        "NREC": len(POOL),
        "FLOW": flow(),
        "CONCEPTB": concept()[0],
        "CONCEPTC": concept()[1],
        "RETR": retrieval()[0],
        "WASTE": retrieval()[1],
        "RECORD": retrieval()[2],
        **{f"{n}{x}": C[c]["ends"]["stuck"] if n == "STUCK" else C[c]["ends"].get("no_budget", 0) + C[c]["ends"].get("steps_out", 0)
           for n in ("OUT", "STUCK") for x, (c, *_) in zip("ABC", COND)},
        "SHRINK": btn,
        "S0": f"{sizes[0]:,}",
        "S4": sizes[-1],
        "CUT": f"{100 * (1 - sizes[-1] / sizes[0]):.0f}",
        "NNEON": sum("gemini" in r["model"] for r in POOL),
        "NRETRY": sum(r["condition"] != "none" for r in POOL),
        "NOPUS": sum("opus" in r["model"] for r in POOL),
        "DOTS": dots(),
        "FAUCET": faucet(),
        **collected(),
        "DIST": distance(),
        "BARS": bars(),
        "HEAT": heat(),
        "REEL": reel(),
        **covered(),
        "PHASES": phases(stages()),
        "QCOV": quality()[0],
        "QPREC": quality()[1],
        "VBARS": bars(VARIANTS, "B_raw"),
        "ENDS": ends(),
        "MICRO": sum(sum(T[t][c].values()) for t in ("WaffleReheat", "SteamInMicrowave") for c, *_ in COND),
        "COV": f'{100 * L["coverage"]:.0f}',
        "PREC": f'{math.floor(100 * L["precision"] + .5)}',
        "ORA": f'{100 * L["in_budget"]:.0f}',
        "DEMOJS": js(DEMO),
        "DOCSJS": js(docs),
        "NOTESJS": js(notes),
    }
    page = (OUT / "template.html").read_text()
    for k, v in put.items():
        page = page.replace(f"@@{k}@@", str(v))
    assert "@@" not in page, re.findall(r"@@\w+@@", page)
    (OUT / "index.html").write_text(tint(page))
    print("Generated index.html — sizes:", sizes, "totals:", totals)


if __name__ == "__main__":
    main()
