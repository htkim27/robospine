#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["feedparser>=6.0.10", "pyyaml>=6.0", "requests>=2.31.0", "beautifulsoup4>=4.12.0"]
# ///
"""Second search pool for the robospine survey: the trend-monitor repo's sources and archive.

Subcommands (run from the robospine repo root with `uv run`; --json for raw data):
  archive    events trend-monitor already collected and judged, not yet in survey/
  live       arXiv papers matching HARNESS_QUERY since the cursor, plus harness items from
             trend-monitor's other feeds (run on a temporary copy; never written to)
  pool       merge JSON reports of survey_watch.py and this script into one list
  abstracts  print arXiv title, date and abstract for ids (primary text for screening)

trend-monitor is found at $TREND_MONITOR_DIR, default ~/dev/trend-monitor.
Both aim at robot harnesses by default; --wide restores trend-monitor's full robotics scope.
Everything `archive` prints (headline, significance) was written by another model: a lead, not evidence.
"""
import argparse, contextlib, datetime as dt, importlib.util, json, os, re, shutil, signal, subprocess, sys, tempfile, time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "survey-watch" / "scripts"))
import survey_watch as sw  # inventory, GitHub/arXiv patterns, HTTP

TM = Path(os.environ.get("TREND_MONITOR_DIR", "~/dev/trend-monitor")).expanduser()
RUN_RE = re.compile(r"\d{4}-\d{2}-\d{2}-(?:am|pm)")
CURSOR_RE = re.compile(r"^- trend-cursor: (\d{4}-\d{2}-\d{2}-(?:am|pm))", re.M)
ROBOT_DOMAINS = ["harnesses", "embodied_models", "hardware_sdk"]
# What a frontier-model robot harness paper says about itself. Deliberately without
# "vision-language-action" and "long-horizon", which mostly return policy training.
# Change it only after `query-check` shows better recall for the volume.
HARNESS_QUERY = (
    '(cat:cs.RO AND (abs:harness OR abs:"coding agent" OR abs:"coding agents" OR abs:"code as policy"'
    ' OR abs:"code-as-policy" OR abs:"training-free" OR abs:"LLM agent" OR abs:"LLM agents" OR abs:"VLM agent"'
    ' OR abs:"language model agents" OR abs:RoboDojo'
    ' OR abs:Astra OR abs:Claude OR abs:Gemini OR abs:Codex OR abs:Opus))'
    ' OR abs:"robot-use"'
    ' OR ((cat:cs.RO OR abs:robot) AND (abs:"frontier model" OR abs:"frontier models" OR abs:"frontier agents"))')
# For ordering only (one point each); nothing is dropped by it.
HARNESS_SIGNS = [r"robot[- ]use|RUAs?\b", r"harness|scaffold", r"\bagents?\b|agentic", r"code[- ]as[- ]polic|coding agent|tool[- ]call",
                 r"GPT|Astra|Claude|Opus|Fable|Gemini|Codex|frontier", r"training-free|zero-shot|off-the-shelf|frozen"]
HARNESS_KEYWORDS = {"robot harness", "RoboDojo", "RoboCurve", "training-free", "Frontier Robot-Use"}
NS = {"a": "http://www.w3.org/2005/Atom"}


def jsonl(path):
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()] if path.exists() else []


def cursor():
    """Last trend-monitor run already swept, from the newest watch-log entry that has one."""
    m = CURSOR_RE.search(sw.LOG.read_text(encoding="utf-8")) if sw.LOG.exists() else None
    return m.group(1) if m else None


def refs(urls):
    text = " ".join(urls)
    ax = sorted(set(sw.ARXIV_LINK_RE.findall(text)))
    rp = sorted({f"{o}/{n}" for o, n in sw.GH_RE.findall(text) if o.lower() not in sw.GH_SKIP_OWNERS})
    return ax, rp


def known():
    arxiv, repos = sw.inventory()
    return set(arxiv), {r.lower() for r in repos}


def behind_origin():
    r = subprocess.run(["git", "-C", str(TM), "rev-list", "--count", "HEAD..@{u}"], capture_output=True, text=True)
    return int(r.stdout) if r.returncode == 0 and r.stdout.strip().isdigit() else None


def last_monitor_run():
    runs = jsonl(TM / "state" / "runs.jsonl")
    return max(runs, key=lambda r: r["run_id"]) if runs else None


# ---------------------------------------------------------------- archive
def cmd_archive(a):
    since, (kax, krp) = a.since_run or cursor(), known()
    domains = None if "all" in (a.domain or []) else (a.domain or (ROBOT_DOMAINS if a.wide else ["harnesses"]))
    rows, n_seen, n_known = [], 0, 0
    for e in jsonl(TM / "state" / "events.jsonl"):
        if since and e["run_id"] <= since or domains and e["domain"] not in domains or e["significance"] < a.min_sig:
            continue
        n_seen += 1
        ax, rp = refs(e["urls"])
        new_ax, new_rp = [i for i in ax if i not in kax], [r for r in rp if r.lower() not in krp]
        if (ax or rp) and not (new_ax or new_rp):
            n_known += 1; continue
        rows.append({"arxiv": new_ax, "repos": new_rp, "urls": e["urls"], "title": e["headline_en"],
                     "detail": e["detail_en"], "date": e["occurred_at"][:10], "domain": e["domain"],
                     "significance": e["significance"], "keywords": e["keywords_hit"], "run_id": e["run_id"]})
    rows.sort(key=lambda r: (ROBOT_DOMAINS + ["ai_frontier"]).index(r["domain"]) * 10 - r["significance"])
    last, behind = last_monitor_run(), behind_origin()
    data = {"since_run": since, "last_run": last and last["run_id"], "behind_origin": behind,
            "events": n_seen, "already_known": n_known, "new": rows}
    if a.json: return print(json.dumps(data, indent=1, ensure_ascii=False))
    print(f"# trend archive (runs after {since or 'the beginning'}, last run {data['last_run']})\n")
    if behind: print(f"> trend-monitor is {behind} commits behind origin: pull it first\n")
    print(f"Events: {n_seen}, already in survey: {n_known}, new: {len(rows)}\n")
    print("| sig | domain | date | source | headline (lead, not evidence) |\n|---|---|---|---|---|")
    for r in rows:
        src = ", ".join(r["arxiv"] + r["repos"]) or r["urls"][0]
        print(f"| {r['significance']} | {r['domain']} | {r['date']} | {src} | {r['title'].replace('|', '/')[:160]} |")


# ---------------------------------------------------------------- live
def load_vt(tmp):
    """Import trend-monitor's vt.py with its state redirected to a temporary copy."""
    spec = importlib.util.spec_from_file_location("vt", TM / "scripts" / "vt.py")
    vt = importlib.util.module_from_spec(spec)
    sys.modules["vt"] = vt
    spec.loader.exec_module(vt)
    shutil.copytree(TM / "state", tmp / "state")
    vt.STATE_DIR = tmp / "state"
    return vt


def prefetch(vt, skip_arxiv):
    """Fetch all feeds at once and let cmd_collect read the results. A blocked source (403/429)
    fails at once and is reported: trend-monitor's own 90 s wait per source is for its nightly run."""
    http, fetch, load = vt.http_get, vt.fetch_source, vt.load_yaml
    vt.http_get = lambda *a, **k: http(*a, **{**k, "allow_retry": False})

    def load_yaml(path):
        d = load(path)
        if path.name == "sources.yaml" and skip_arxiv:
            d["sources"] = [s for s in d["sources"] if "arxiv.org" not in s["url"]]
        return d
    vt.load_yaml = load_yaml
    settings, cfg = load_yaml(vt.CONFIG_DIR / "settings.yaml"), load_yaml(vt.CONFIG_DIR / "sources.yaml")
    health = vt.load_json(vt.STATE_DIR / "source_health.json", {})

    def one(src):
        try: return fetch(vt.make_session(settings), src, health.get(src["id"], {}), settings, cfg.get("defaults") or {})
        except Exception as e: return e
    todo = [s for s in cfg["sources"] if s.get("status") in ("active", "standby")]
    with ThreadPoolExecutor(8) as ex: done = dict(zip([s["id"] for s in todo], ex.map(one, todo)))

    def cached(session, src, *a, **k):
        if isinstance(done[src["id"]], Exception): raise done[src["id"]]
        return done[src["id"]]
    vt.fetch_source = cached


def arxiv_entries(params):
    xml = sw.get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(params))
    out = []
    for e in ET.fromstring(xml).findall("a:entry", NS):
        m = re.search(r"abs/(\d{4}\.\d{4,5})", e.findtext("a:id", "", NS))
        if m:
            text = lambda k: " ".join(e.findtext(f"a:{k}", "", NS).split())
            out.append({"id": m.group(1), "title": text("title"), "summary": text("summary"), "published": text("published")[:10]})
    return out


def search_arxiv(query, start, end, max_pages=15):
    """All arXiv papers for a query submitted between two dates; second value: hit the page limit."""
    q, out = f"({query}) AND submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]", []
    for page in range(max_pages):
        got = arxiv_entries({"search_query": q, "sortBy": "submittedDate", "sortOrder": "descending",
                             "start": page * 100, "max_results": 100})
        out += got
        if len(got) < 100: return out, False
        time.sleep(3)
    return out, True


def feed_query(vt):
    """trend-monitor's own arXiv query (wide)."""
    src = next(s for s in vt.load_yaml(vt.CONFIG_DIR / "sources.yaml")["sources"] if s["id"] == "arxiv_robot_harness")
    return urllib.parse.parse_qs(urllib.parse.urlsplit(src["url"]).query)["search_query"][0]


def cmd_live(a):
    kax, krp = known()
    last, errors, run = last_monitor_run(), [], cursor()
    run = run or (last and last["run_id"])
    # two extra days: arXiv announces papers a day or more after submission
    start = (dt.date.fromisoformat(a.since or run[:10]) if a.since or run else dt.date.today()) - dt.timedelta(days=2)
    with tempfile.TemporaryDirectory() as t:
        vt = load_vt(Path(t))
        prefetch(vt, skip_arxiv=not a.wide)
        with contextlib.redirect_stdout(sys.stderr):
            vt.cmd_collect(argparse.Namespace(include_standby=True, source=None))
        for sid, h in vt.load_json(vt.STATE_DIR / "source_health.json", {}).items():
            if h.get("consecutive_failures"): errors.append(f"{sid}: {h.get('last_error', '')[:120]}")
        # papers come from the dated query below, which does not depend on what the feeds still show
        items = [{**r, "via": r["source_id"]} for r in jsonl(vt.STATE_DIR / "pending.jsonl")
                 if a.wide or not refs([r["url"]])[0]]
        have = {i for r in items for i in refs([r["url"]])[0]}
        try:
            query = f"({HARNESS_QUERY}) OR ({feed_query(vt)})" if a.wide else HARNESS_QUERY
            papers, cut = search_arxiv(query, start, dt.datetime.now(dt.timezone.utc))
            if cut: errors.append("arXiv query hit the page limit; older papers are missing")
        except Exception as e:
            papers = []; errors.append(f"arXiv query: {e}")
        items += [{"url": f"https://arxiv.org/abs/{x['id']}", "title": x["title"], "summary": x["summary"],
                   "published_at": x["published"], "via": "arxiv_query"} for x in papers if x["id"] not in have]
        interests, kws = (vt.load_yaml(vt.CONFIG_DIR / f"{n}.yaml") for n in ("interests", "keywords"))
        in_harness = lambda e: interests["entities"].get(e, {}).get("domain") == "harnesses"
        rows, dropped = [], 0
        for r in items:
            ax, rp = refs([r["url"]])
            if any(i in kax for i in ax) or any(x.lower() in krp for x in rp): continue
            km = vt.prefilter_item(r["title"], r["summary"], interests, kws)
            hits = sorted(set(km["keywords"]) | ({km["fixed"]} if km["fixed"] else set()) | set(km["candidates"]))
            keep = r["via"] == "arxiv_query" or (hits if a.wide else [h for h in hits if h in HARNESS_KEYWORDS or in_harness(h)])
            if not keep: dropped += 1; continue
            rows.append({"arxiv": ax, "repos": rp, "urls": [r["url"]], "title": r["title"], "detail": r["summary"],
                         "date": (r.get("published_at") or "")[:10], "keywords": hits, "via": r["via"],
                         "signs": sum(bool(re.search(p, r["title"] + " " + r["summary"], re.I)) for p in HARNESS_SIGNS)})
    rows.sort(key=lambda r: (r["signs"], r["date"]), reverse=True)
    data = {"since": start.isoformat(), "last_run": last and last["run_id"], "wide": a.wide, "collected": len(items),
            "off_target": dropped, "new": rows, "errors": errors}
    if a.json: return print(json.dumps(data, indent=1, ensure_ascii=False))
    print(f"# trend live (since {data['since']}, last monitor run {data['last_run']})\n")
    print(f"Collected: {len(items)}, off target: {dropped}, new: {len(rows)}\n")
    print("| signs | hits | date | via | source | title |\n|---|---|---|---|---|---|")
    for r in rows:
        src = ", ".join(r["arxiv"] + r["repos"]) or r["urls"][0]
        print(f"| {r['signs']} | {', '.join(r['keywords'])} | {r['date']} | {r['via']} | {src} | {r['title'].replace('|', '/')[:140]} |")
    for e in errors: print(f"\n> error: {e}")


# ---------------------------------------------------------------- query-check
def cmd_query_check(a):
    """Recall of a query on papers we already placed in candidates.md / harnesses/, against its volume."""
    text = (sw.SURVEY / "candidates.md").read_text(encoding="utf-8")
    sections = {h.split("\n")[0]: h for h in text.split("\n## ")[1:]}
    pick = lambda word: {i for k, v in sections.items() if word in k for i in sw.ARXIV_LINK_RE.findall(v)}
    full = pick("전체 검토") | {i for i, e in sw.inventory()[0].items() if e["tier"] == "archived"}
    screened = pick("스크리닝") - full
    papers, cut = search_arxiv(a.query or HARNESS_QUERY, dt.date.fromisoformat(a.since), dt.date.fromisoformat(a.until))
    dates = {x["id"]: x["published"] for x in arxiv_entries({"id_list": ",".join(sorted(full | screened)), "max_results": 500})}
    got, inside = {x["id"] for x in papers}, lambda s: {i for i in s if a.since <= dates.get(i, "") <= a.until}
    f, s = inside(full), inside(screened)
    print(f"{a.since}..{a.until}: {len(got)} papers{' (page limit hit)' if cut else ''}, "
          f"full review/archived {len(got & f)}/{len(f)}, screened {len(got & s)}/{len(s)}")
    print("missed (full review/archived):", ", ".join(sorted(f - got)) or "none")


# ---------------------------------------------------------------- pool
def pool_rows(path):
    """Normalise one JSON report to (key, title, date, label, extra)."""
    d, name = json.loads(Path(path).read_text(encoding="utf-8")), Path(path).stem
    for r in d.get("new_citing", []):
        yield r["arxiv"] or r["doi"], r["title"], r["date"], "watch:citations", {"cites": len(r["cites_ours"])}
    for r in d.get("awesome_new", []):
        for k in r["arxiv"] or r["repos"]:
            yield k, r["line"], "", "watch:awesome", {}
    if "awesome_new" in d:
        for r in d["repos"]:
            yield r["repo"], r["desc"], r["pushed"], "watch:github", {"stars": r["stars"]}
    if "new" in d:
        label = "trend:archive" if "events" in d else "trend:live"
        for r in d["new"]:
            for k in r["arxiv"] or r["repos"] or r["urls"][:1]:
                yield k, r["title"], r["date"], label, {"sig": r.get("significance"), "domain": r.get("domain")}
    if not {"new_citing", "awesome_new", "new"} & set(d):
        sys.exit(f"{name}: not a citations, ecosystem, archive or live JSON report")


def cmd_pool(a):
    pool = {}
    for path in a.reports:
        for k, title, date, label, extra in pool_rows(path):
            if not k: continue
            e = pool.setdefault(k.lower(), {"key": k, "title": title or "", "date": date or "", "found_by": []})
            if label not in e["found_by"]: e["found_by"].append(label)
            e.update({x: v for x, v in extra.items() if v is not None})
    rows = sorted(pool.values(), key=lambda r: (len({f.split(":")[0] for f in r["found_by"]}), r.get("sig") or 0,
                                                r.get("cites") or 0, r["date"]), reverse=True)
    if a.json: return print(json.dumps(rows, indent=1, ensure_ascii=False))
    side = lambda r: {f.split(":")[0] for f in r["found_by"]}
    both, watch, trend = (sum(side(r) == s for r in rows) for s in ({"watch", "trend"}, {"watch"}, {"trend"}))
    print(f"# pool\n\nBoth searches: {both}, survey-watch only: {watch}, trend only: {trend}\n")
    print("| source | date | found by | sig | #cites ours | title |\n|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['key']} | {r['date']} | {', '.join(r['found_by'])} | {r.get('sig', '')} | {r.get('cites', '')} | {r['title'].replace('|', '/')[:140]} |")


# ---------------------------------------------------------------- abstracts
def cmd_abstracts(a):
    ids = a.ids or [m for m in sys.stdin.read().split()]
    got = {}
    for k in range(0, len(ids), 50):
        if k: time.sleep(3)
        for x in arxiv_entries({"id_list": ",".join(ids[k:k + 50]), "max_results": 50}): got[x["id"]] = x
    if a.json: return print(json.dumps([got[i] for i in ids if i in got], indent=1, ensure_ascii=False))
    for i in ids:
        x = got.get(i)
        print(f"## {i} · {x['published']} · {x['title']}\n{x['summary']}\n" if x else f"## {i} · NOT FOUND\n")


def main():
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # so `| head` ends quietly
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = {n: sub.add_parser(n) for n in ("archive", "live", "pool", "abstracts", "query-check")}
    for x in s.values(): x.add_argument("--json", action="store_true")
    s["archive"].add_argument("--since-run", help="only runs after this run_id; default = trend-cursor in survey/watch-log.md")
    s["archive"].add_argument("--domain", action="append", help="repeatable, or 'all'; default = harnesses")
    s["archive"].add_argument("--min-sig", type=float, default=0.0, help="drop events below this trend-monitor significance")
    for n in ("archive", "live"): s[n].add_argument("--wide", action="store_true", help="all robotics, not only harnesses")
    s["live"].add_argument("--since", help="YYYY-MM-DD; default = date of the trend-cursor")
    s["query-check"].add_argument("--query", help="arXiv query to test; default = HARNESS_QUERY")
    s["query-check"].add_argument("--since", required=True)
    s["query-check"].add_argument("--until", required=True)
    s["pool"].add_argument("reports", nargs="+", help="JSON files from survey_watch.py citations/ecosystem and archive/live")
    s["abstracts"].add_argument("ids", nargs="*", help="arXiv ids; read from stdin when omitted")
    a = p.parse_args()
    if not sw.SURVEY.is_dir(): sys.exit("run from the robospine repo root (survey/ not found)")
    if a.cmd == "archive" and a.since_run and not RUN_RE.fullmatch(a.since_run):
        sys.exit("--since-run must look like 2026-12-28-am")
    if a.cmd in ("archive", "live") and not (TM / "scripts" / "vt.py").exists():
        sys.exit(f"trend-monitor not found at {TM}: clone it or set TREND_MONITOR_DIR")
    {"archive": cmd_archive, "live": cmd_live, "pool": cmd_pool, "abstracts": cmd_abstracts,
     "query-check": cmd_query_check}[a.cmd](a)


if __name__ == "__main__":
    main()
