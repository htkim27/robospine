#!/usr/bin/env python3
"""Writes report_3.html. Run analyse_main.py first: every result number comes from its report_3_data.json.

    experiments/E01_trace_methodology_261228/make_report_3.py
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / "report_3_data.json").read_text())
C = D["conditions"]
NAMES = {"A_none": ("A", "경험 없음"), "B_raw": ("B", "원본 기록 검색"), "C1_round2": ("C1", "요약, 2번 압축"),
         "C1_round3": ("C1", "요약, 3번 압축"), "C2_contrast": ("C2", "요약 + 실패와 대조")}
TOKENS = {"A_none": "0", "B_raw": "13,608–15,919", "C1_round2": "23,825", "C1_round3": "17,664", "C2_contrast": "18,074"}
TASKS = {"KettleBoiling": "주전자를 불에 올려 끓이기", "GetToastedBread": "토스트를 구워 접시에 놓기",
         "PreSoakPan": "팬과 스펀지를 싱크대에 넣고 물 틀기", "ArrangeTea": "주전자와 머그를 쟁반에 놓고 찬장 닫기",
         "DeliverStraw": "서랍에서 빨대를 꺼내 컵에 꽂기", "PrepareCoffee": "머그를 놓고 커피 내리기",
         "LoadDishwasher": "컵과 그릇을 식기세척기에 넣고 닫기", "WashLettuce": "상추를 물에 씻기",
         "WaffleReheat": "와플 그릇을 전자레인지에 데우기", "SteamInMicrowave": "채소를 그릇에 담아 전자레인지에 돌리기"}
MICROWAVE = ("WaffleReheat", "SteamInMicrowave")
PAIRS = {**D["main"], **D["side"]["E01_15"], **D["side"]["E01_16"]}


def label(c: str) -> str:
    return f"{NAMES[c][0]} · {NAMES[c][1]}"


def bars() -> str:
    out = []
    for c, x in C.items():
        pct = 100 * x["success"] / x["runs"]
        out.append(f'<div class="bar" title="{label(c)}: {x["success"]}/{x["runs"]}"><span class="name"><b>{NAMES[c][0]}</b> '
                   f'{NAMES[c][1]}</span><span class="track"><i style="width:{pct:.0f}%"></i></span>'
                   f'<span class="val"><b>{pct:.0f}%</b> {x["success"]}/{x["runs"]}</span></div>')
    return "\n".join(out)


def task_table() -> str:
    head = "".join(f"<th>{NAMES[c][0]}<br><small>{NAMES[c][1]}</small></th>" for c in C)
    rows = []
    for t, name in TASKS.items():
        cells = "".join(f'<td class="h" style="--n:{(n := sum(D["tasks"][t][c].values()))}">{n}</td>' for c in C)
        rows.append(f"<tr><td>{name}<br><small>{t}</small></td>{cells}</tr>")
    return f'<table class="num"><tr><th>태스크 (5회씩)</th>{head}</tr>{"".join(rows)}</table>'


def p_text(p: float) -> str:
    return f"{p:.4f}" if p < 0.001 else f"{p:.3f}" if p < 0.05 else f"{p:.2f}"


def pair_row(key: str, note: str) -> str:
    x = PAIRS[key]
    a, b = key.split(" - ")
    lo, hi = x["ci_tasks"]
    sign = lambda v: f"{v:+.0f}".replace("-", "−")  # noqa: E731
    p = x.get("p_holm", x["p"])
    mark = ' class="yes"' if p < 0.05 else ""
    return (f"<tr{mark}><td>{label(a)}<br><small>대 {label(b)}</small></td><td>{x['only_first']} : {x['only_second']}</td>"
            f"<td>{sign(x['diff_pp'])}%p<br><small>{sign(lo)} ~ {sign(hi)}</small></td><td>{p_text(p)}</td><td>{note}</td></tr>")


def end_table() -> str:
    rows = []
    for c, x in C.items():
        e = x["ends"]
        rows.append(f"<tr><td>{label(c)}</td><td>{x['success']}</td><td>{e.get('no_budget', 0) + e.get('steps_out', 0)}</td>"
                    f"<td>{e.get('stuck', 0)}</td></tr>")
    return ('<table class="num"><tr><th>조건 (50회씩)</th><th>성공</th><th>스텝이 모자람</th><th>되돌릴 수 없음</th></tr>'
            + "".join(rows) + "</table>")


def cost_table() -> str:
    rows = [f"<tr><td>{label(c)}</td><td>{TOKENS[c]}</td><td>{x['steps_median']:,.0f}</td><td>{x['seconds_median']:.0f}초</td>"
            f"<td>${x['usd']:.1f}</td></tr>" for c, x in C.items()]
    return ('<table class="num"><tr><th>조건</th><th>넣은 글 (토큰)</th><th>스텝 중앙값</th><th>시간 중앙값</th><th>50회 비용</th></tr>'
            + "".join(rows) + "</table>")


def video(exp: str, run: str, good: bool, text: str) -> str:
    base = f"{exp}/videos/{run}"
    for suffix in (".mp4", ".jpg"):
        assert (HERE / f"{base}{suffix}").exists(), base
    state = '<b class="good">성공</b>' if good else '<b class="bad">실패</b>'
    return (f'<figure><video controls muted playsinline preload="none" poster="{base}.jpg" src="{base}.mp4"></video>'
            f"<figcaption>{state} · {text}</figcaption></figure>")


def water(c: str) -> str:
    w = C[c]["water"].values()
    return f"{sum(a for a, _ in w)}/{sum(b for _, b in w)}"


def main() -> None:
    a, best = C["A_none"], C["C2_contrast"]
    wins = {c: sum(sum(D["tasks"][t][c].values()) for t in TASKS if t not in MICROWAVE) for c in C}
    micro = sum(sum(D["tasks"][t][c].values()) for t in MICROWAVE for c in C)
    lettuce = {c: sum(D["tasks"]["WashLettuce"][c].values()) for c in C}
    tea = {c: sum(D["tasks"]["ArrangeTea"][c].values()) for c in C}
    short = {c: C[c]["ends"].get("no_budget", 0) + C[c]["ends"].get("steps_out", 0) for c in C}
    stuck = {c: C[c]["ends"].get("stuck", 0) for c in C}
    others = [c for c in C if c != "A_none"]
    span = lambda d: f"{min(d[c] for c in others)}–{max(d[c] for c in others)}"  # noqa: E731
    e15, e16 = "E01_15_main_api", "E01_16_contrast_api"
    html = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>성공 기록의 요약은 긴 태스크에서도 통하는가</title>
<style>
:root{{color-scheme:light dark;--bg:#fff;--ink:#1d2329;--dim:#5c6670;--line:#e1e5e9;--fill:#257de0;--track:#eef1f4;--good:#1c7a45;--bad:#b3372b;--soft:#f3f8fe}}
@media(prefers-color-scheme:dark){{:root{{--bg:#16191d;--ink:#e6e9ed;--dim:#9aa4ae;--line:#2e343b;--fill:#338ced;--track:#23282e;--good:#5cc98a;--bad:#ef8a72;--soft:#1a2633}}}}
body{{max-width:960px;margin:48px auto;padding:0 20px;font:17px/1.75 system-ui,"Noto Sans KR",sans-serif;color:var(--ink);background:var(--bg)}}
h1{{font-size:28px;line-height:1.35}}h2{{font-size:21px;margin-top:52px}}h3{{font-size:17px;margin:32px 0 4px}}
small,.note{{color:var(--dim);font-size:14px}}
.bar{{display:grid;grid-template-columns:210px 1fr 110px;gap:14px;align-items:center;margin:10px 0}}
.track{{background:var(--track);border-radius:0 4px 4px 0;height:20px}}.track i{{display:block;height:100%;background:var(--fill);border-radius:0 4px 4px 0}}
.val{{font-variant-numeric:tabular-nums}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:15px;line-height:1.5;margin:14px 0}}
th,td{{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}th{{font-weight:600}}
.num td:not(:first-child),.num th:not(:first-child){{text-align:center;font-variant-numeric:tabular-nums}}
td.h{{background:color-mix(in srgb,var(--fill) calc(var(--n)*9%),transparent)}}tr.yes td{{background:var(--soft)}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:14px 0}}
figure{{margin:0}}video{{width:100%;border-radius:8px;background:#000}}figcaption{{font-size:15px;margin-top:6px}}
.bad{{color:var(--bad)}}.good{{color:var(--good)}}
@media(max-width:640px){{.pair{{grid-template-columns:1fr}}.bar{{grid-template-columns:1fr 90px}}.bar .name{{grid-column:1/-1}}}}
</style></head><body>
<h1>성공 기록을 요약해 넣자, 긴 태스크의 성공률이 {100 * a["success"] / a["runs"]:.0f}%에서 {100 * C["C1_round3"]["success"] / 50:.0f}–{100 * best["success"] / 50:.0f}%로 올랐습니다</h1>
<p>짧은 동작(수도꼭지 틀기, 머그 놓기 등)에서 모은 성공 기록 89개를, 그 동작들을 이어 붙여야 풀리는 긴 태스크에 넣어 보았습니다. 원본 기록을 검색해 넣는 방법보다 요약해 넣는 방법이 더 높게 나왔지만, <b>요약이 원본보다 낫다고 말하기에는 아직 횟수가 모자랍니다.</b></p>

<h2>결과</h2>
<p>태스크 10개를 주방 5곳씩, 조건마다 같은 50장면에서 한 번씩 돌렸습니다. 실행한 모델은 모두 Neon(effort low)입니다.</p>
{bars()}
<ul>
<li><b>A</b>: 아무 기록도 넣지 않습니다.</li>
<li><b>B</b>: 지시문에 맞는 원본 기록을 찾아 넣습니다. 장면마다 넣는 기록이 다릅니다.</li>
<li><b>C1</b>: 기록 89개를 카드로 바꾸고 NexusSum 방식으로 여러 번 압축한 문서 하나를 모든 장면에 넣습니다. 2번 압축한 것과 3번 압축한 것을 따로 시험했습니다.</li>
<li><b>C2</b>: C1에 "같은 장면에서 성공과 실패를 가른 것"을 더해 3번 압축합니다.</li>
</ul>

<h3>차이를 믿어도 되는가</h3>
<p>같은 장면끼리 짝지어, 한쪽만 성공한 횟수를 견주었습니다. 색을 칠한 줄만 우연으로 보기 어려운 차이입니다.</p>
<div class="scroll"><table><tr><th>비교</th><th>앞만 : 뒤만 성공</th><th>차이 (95% 구간)</th><th>p</th><th>해석</th></tr>
{pair_row("C2_contrast - A_none", "도움이 됨")}
{pair_row("C1_round3 - A_none", "도움이 됨")}
{pair_row("C1_round2 - A_none", "높게 나왔으나 확인 안 됨")}
{pair_row("B_raw - A_none", "높게 나왔으나 확인 안 됨")}
{pair_row("C1_round3 - B_raw", "<b>주 비교.</b> 요약이 낫다고 할 수 없음")}
{pair_row("C2_contrast - C1_round3", "<b>주 비교.</b> 대조가 낫다고 할 수 없음")}
{pair_row("C2_contrast - B_raw", "확인 안 됨")}
{pair_row("C1_round2 - C1_round3", "한 번 더 압축해도 나빠진 흔적 없음")}
</table></div>
<p class="note">p는 정확 McNemar 검정이고, 주 비교 두 개를 뺀 나머지는 실험별로 Holm 보정한 값입니다. 구간은 태스크 단위 bootstrap입니다. 이 크기의 실험은 20%p 차이는 대체로 찾지만 10%p 차이는 다섯 번에 한 번꼴로만 찾습니다. 그래서 "확인 안 됨"은 "차이가 없음"이 아닙니다.</p>

<h3>태스크별 성공 횟수</h3>
<div class="scroll">{task_table()}</div>

<h2>알게 된 점</h2>
<p class="note">여기부터는 결과를 본 뒤 기록을 읽으며 찾은 것입니다. 다음 실험에서 확인할 가설로 보아 주세요.</p>

<h3>1. 배운 동작은 긴 태스크로 옮겨 갑니다</h3>
<p>수도를 틀어야 하는 두 태스크에서 물이 실제로 나온 실행은 A {water("A_none")}, B {water("B_raw")}, C1은 두 가지 모두 {water("C1_round3")}, C2 {water("C2_contrast")}입니다. 기록 속 좌표를 그대로 베낀 실행은 없었습니다. 위치는 새로 재고 방법만 가져다 썼습니다.</p>
<div class="pair">
{video(e15, "20261231_004006_A_none_PreSoakPan_s22", False, "A · 팬과 스펀지는 넣었지만 물을 틀지 못함")}
{video(e15, "20261231_084912_C1_round3_PreSoakPan_s22", True, "C1(3번 압축) · 같은 주방")}
</div>

<h3>2. 기록은 헤매는 시간을 줄이지만, 떨어뜨리는 실수는 막지 못합니다</h3>
<p>스텝이 모자라 끝난 실행은 A {short["A_none"]}회에서 나머지 조건 {span(short)}회로 줄었습니다. 물건을 바닥에 떨어뜨리는 등 되돌릴 수 없게 된 실행은 {stuck["A_none"]}회에서 {span(stuck)}회로 거의 그대로입니다.</p>
{end_table()}
<p class="note">모델이 끝내면서 스스로 적은 상태를 센 것입니다.</p>
<div class="pair">
{video(e15, "20261231_024156_B_raw_LoadDishwasher_s20", False, "B · 문을 닫다가 스텝을 다 씀")}
{video(e16, "20261231_092848_C2_contrast_LoadDishwasher_s20", True, "C2 · 같은 주방")}
</div>

<h3>3. 재료에 없는 동작이 전체 성공률의 천장이 됩니다</h3>
<p>전자레인지 태스크 두 개는 다섯 조건을 합쳐 50회 중 {micro}회만 성공했습니다. 대부분 음식이 든 그릇을 옮기거나 넣다가 놓쳤고, 이 로봇은 바닥에 떨어진 물건을 집지 못합니다. 그릇을 들고 옮기는 기록은 89개 중에 하나도 없습니다. 이 두 태스크를 빼면 A {wins["A_none"]}/40, B {wins["B_raw"]}/40, C1 {wins["C1_round2"]}/40과 {wins["C1_round3"]}/40, C2 {wins["C2_contrast"]}/40입니다.</p>
<div class="pair">
{video(e15, "20261231_083855_C1_round3_SteamInMicrowave_s21", False, "C1(3번 압축) · 그릇이 전자레인지에 걸려 떨어짐")}
{video(e16, "20261231_093712_C2_contrast_WaffleReheat_s21", True, "C2 · 다른 태스크(와플). 성공한 드문 경우")}
</div>

<h3>4. 동작 하나를 배워도 그 앞뒤가 풀리지는 않습니다</h3>
<p>상추 씻기에서 B는 5회 중 {C["B_raw"]["water"]["WashLettuce"][0]}회 물을 틀었지만 성공은 {lettuce["B_raw"]}회였습니다. 물을 튼 뒤 상추를 물줄기 아래에 두는 단계가 남기 때문입니다. C1은 {lettuce["C1_round2"]}회와 {lettuce["C1_round3"]}회, C2는 {lettuce["C2_contrast"]}회 성공했습니다.</p>

<h3>5. 검색은 필요한 기록을 빠뜨릴 수 있습니다</h3>
<p>식기세척기 태스크에서 "선반 밀어 넣기" 기록은 검색 후보에는 올랐지만, 지시문에 선반이라는 말이 없어 뽑히지 않았습니다. 요약은 모든 동작을 담고 있어 이런 일이 없습니다. 다만 B는 선반은 밀어 넣고 문을 닫지 못해 실패했으므로, 이 누락을 점수 차이의 이유로 보기는 어렵습니다.</p>

<h3>6. 넣은 글이 방해가 됐을 수도 있습니다</h3>
<p>차 준비 태스크는 A가 5회 모두 성공했는데 B와 C1(2번 압축)은 {tea["B_raw"]}회씩만 성공했습니다. 주전자를 떨어뜨리거나 문을 닫을 스텝이 모자랐습니다. C1(3번 압축)은 {tea["C1_round3"]}회, C2는 {tea["C2_contrast"]}회라, 글 때문인지 우연인지는 아직 모릅니다. 전체로 보면 A는 성공했는데 실패로 바뀐 장면은 B {PAIRS["B_raw - A_none"]["only_second"]}개, C1 {PAIRS["C1_round2 - A_none"]["only_second"]}개와 {PAIRS["C1_round3 - A_none"]["only_second"]}개, C2 {PAIRS["C2_contrast - A_none"]["only_second"]}개입니다.</p>
<div class="pair">
{video(e15, "20261231_003458_A_none_ArrangeTea_s21", True, "A · 경험 없이도 성공")}
{video(e15, "20261231_025615_B_raw_ArrangeTea_s21", False, "B · 같은 주방에서 주전자를 떨어뜨림")}
</div>

<h3>7. 실패와 견준 교훈은 제대로 시험되지 못했습니다</h3>
<p>C2가 가장 기대를 건 교훈은 전자레인지 버튼을 누른 뒤 충분히 물러나라는 것이었습니다. 그런데 C2의 전자레인지 실행 10회 중 버튼까지 간 것은 1회뿐입니다. 그 1회는 교훈대로 22cm 물러나는 코드로 성공했지만, C1에도 비슷한 말이 있고 B는 더 짧게 물러나고도 성공한 적이 있어 대조의 효과로 볼 수는 없습니다.</p>

<h2>예상과 비교</h2>
<table><tr><th>돌리기 전에 적은 예상</th><th>결과</th></tr>
<tr><td>B가 C1과 같거나 조금 높다</td><td>반대로 나옴 (확인 안 됨)</td></tr>
<tr><td>C1은 2번 압축이 3번 압축보다 조금 높다</td><td>반대로 나옴 (확인 안 됨)</td></tr>
<tr><td>C2가 C1보다 조금 높다</td><td>방향은 맞음 (확인 안 됨)</td></tr>
<tr><td>C2의 이득은 특히 전자레인지 태스크에서 나온다</td><td>아님</td></tr></table>

<h2>비용</h2>
<div class="scroll">{cost_table()}</div>
<p>본 실험 250회에 ${sum(x["usd"] for x in C.values()):.0f}가 들었습니다. 이와 별도로 재료를 모으는 데 짧은 태스크 실행 223회, 카드를 쓰고 압축하고 대조하는 데 정가로 약 $33어치의 Opus 5.6을 썼습니다. 요약은 한 번 만들면 모든 태스크에 다시 씁니다.</p>

<h2>한계</h2>
<ul>
<li><b>요약이 더 깁니다.</b> B는 16,000토큰 이하인데 압축이 그만큼 줄지 않아 C1과 C2는 그보다 10–49% 깁니다. 가장 긴 2번 압축이 가장 높지는 않았지만, 길이의 영향을 따로 재지는 않았습니다.</li>
<li><b>NexusSum의 계층 구조 덕분인지는 모릅니다.</b> 한 번에 줄인 단순한 요약과 비교하지 않았습니다.</li>
<li><b>조건마다 돌린 시각이 다릅니다.</b> 그사이 제공사가 모델을 바꿨다면 차이에 섞입니다.</li>
<li><b>장면마다 한 번씩만 돌렸습니다.</b> 같은 장면도 다시 돌리면 결과가 바뀔 수 있습니다.</li>
<li><b>C1을 두 가지로 나누고 C2를 설계할 때 A와 B의 결과를 이미 보았습니다.</b> 방법과 예상은 각 조건을 돌리기 전에 적어 두었습니다.</li>
<li>모델 하나, 시뮬레이터 하나의 결과입니다.</li>
</ul>

<h2>다음에 해 볼 것</h2>
<ol>
<li><b>그릇을 옮기는 기록을 재료에 더하기.</b> 전자레인지 태스크가 풀리면 "재료에 없는 동작이 천장"이라는 가설에 힘이 실립니다. 새 재료이므로 새 시드로 시험해야 합니다.</li>
<li><b>단순한 요약과 비교하기.</b> 같은 재료, 같은 길이로 한 번에 줄인 글과 견주면 계층 구조의 몫을 알 수 있습니다.</li>
<li><b>B와 C2를 새 장면에서 더 돌리기.</b> 이번에 나온 14%p가 진짜인지 가리려면 짝을 더 모아야 합니다.</li>
</ol>
<p class="note">방법과 전체 표: <a href="{e15}/EXPERIMENTS.md">E01_15</a>, <a href="{e16}/EXPERIMENTS.md">E01_16</a>. 이 페이지의 결과 수치는 <a href="report_3_data.json">report_3_data.json</a>에서 가져왔습니다. 영상에는 모델이 생각한 시간이 빠져 있습니다.</p>
</body></html>
"""
    (HERE / "report_3.html").write_text(html)
    print("report_3.html", len(html))


if __name__ == "__main__":
    main()
