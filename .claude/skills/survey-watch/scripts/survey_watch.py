#!/usr/bin/env python3
"""Deterministic signal collection for the robospine survey (stdlib only).

Subcommands (all print a Markdown report to stdout; add --json for raw data):
  inventory  arXiv IDs and GitHub repos already known to the survey
  refresh    new arXiv versions and repo activity for known sources
  citations  works citing our archived sources that the survey does not know yet
  ecosystem  new/active GitHub repos and new links in awesome lists

Run from the repo root. Optional env: GITHUB_TOKEN, OPENALEX_API_KEY (raise rate limits).
Never pass personal data (e.g. an email) to these services.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys, time, urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path.cwd()
SURVEY = ROOT / "survey"
LOG = SURVEY / "watch-log.md"
UA = "robospine-survey-watch/1.0"
ARXIV_RE = re.compile(r"(?<![\d.])(\d{4}\.\d{4,5})(?:v(\d+))?(?![\d])")
ARXIV_LINK_RE = re.compile(r"arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d{4,5})")
GH_RE = re.compile(r"github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?(?=[/)\s#?\"'>]|$)")
VER_RE = re.compile(r"\bv(\d+)\b")
GH_SKIP_OWNERS = {"orgs", "topics", "search", "features", "sponsors", "settings", "apps", "marketplace"}
AWESOME_DEFAULT = ["liuxjerry/awesome-frontier-models-as-robot-policies", "chonghanqin/Awesome-Agentic-Robots"]
QUERIES_DEFAULT = [
    "robot agent harness", "llm robot mcp", "robot mcp server", "claude code robot",
    "codex robot arm", "frontier model robot manipulation agent", "embodied agent harness",
    "RoboDojo", "robot skills SKILL.md", "vlm robot tool calling",
]


# ---------------------------------------------------------------- http
class HTTPError(Exception):
    def __init__(self, code, url):
        super().__init__(f"HTTP {code} for {url.split('?')[0]}"); self.code = code


def get(url, headers=None, tries=3):
    """GET via curl (avoids Python SSL-cert issues on macOS); retries on 429/5xx."""
    h = {"User-Agent": UA, **(headers or {})}
    cmd = ["curl", "-sSL", "--max-time", "40", "-w", "\n%{http_code}"]
    for k, v in h.items():
        cmd += ["-H", f"{k}: {v}"]
    for i in range(tries):
        p = subprocess.run(cmd + [url], capture_output=True, text=True)
        body, _, code = p.stdout.rpartition("\n")
        code = int(code) if code.isdigit() else 0
        if code == 200:
            return body
        if code in (0, 429, 500, 502, 503) and i < tries - 1:
            time.sleep(5 * (i + 1)); continue
        raise HTTPError(code, url)


def gh(path):
    h = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    return json.loads(get("https://api.github.com/" + path.lstrip("/"), h))


def openalex(path, params):
    if os.environ.get("OPENALEX_API_KEY"):
        params = {**params, "api_key": os.environ["OPENALEX_API_KEY"]}
    return json.loads(get(f"https://api.openalex.org/{path}?" + urllib.parse.urlencode(params, safe=":|,")))


# ---------------------------------------------------------------- inventory
def md_files():
    files = sorted(SURVEY.rglob("*.md")) + [ROOT / "README.md", ROOT / "HANDOFF.md"]
    return [f for f in files if f.exists() and f.name not in ("_template.md", "watch-log.md")]


def rel(p):
    return str(p.relative_to(ROOT))


def tier_of(path):
    s = rel(path)
    if s.startswith("survey/harnesses/"): return "archived"
    if s.startswith("survey/candidate-notes/"): return "candidate-note"
    return "mentioned"


def inventory():
    """arxiv: id -> {files, recorded_version, primary_of}; repos: 'owner/name' -> {files}."""
    arxiv, repos = {}, {}
    rank = {"archived": 0, "candidate-note": 1, "mentioned": 2}
    for f in md_files():
        text = f.read_text(encoding="utf-8")
        tier = tier_of(f)
        primary = None
        if tier != "mentioned":  # main paper = first arXiv link in the header table
            m = ARXIV_LINK_RE.search(text)
            primary = m.group(1) if m else None
        for line in text.splitlines():
            ids = {m.group(1) for m in ARXIV_LINK_RE.finditer(line)} | {
                m.group(1) for m in ARXIV_RE.finditer(line) if "arxiv" in line.lower() or "[" in line}
            if primary and line.startswith("| 날짜"):
                ids.add(primary)
            vers = [int(v) for v in VER_RE.findall(line)]
            for i in ids:
                e = arxiv.setdefault(i, {"files": set(), "recorded_version": 1, "tier": "mentioned"})
                e["files"].add(rel(f))
                if rank[tier] < rank[e["tier"]] and i == primary:
                    e["tier"] = tier
                # a version on a line only counts for that paper if it is the only id there
                if vers and (len(ids) == 1 or (i == primary and line.startswith("| 날짜"))):
                    e["recorded_version"] = max(e["recorded_version"], max(vers))
            for m in GH_RE.finditer(line):
                owner, name = m.group(1), m.group(2)
                if owner.lower() in GH_SKIP_OWNERS: continue
                key = f"{owner}/{name}"
                r = repos.setdefault(key, {"files": set(), "tier": "mentioned"})
                r["files"].add(rel(f))
                if rank[tier] < rank[r["tier"]]:
                    r["tier"] = tier
    return arxiv, repos


def last_run_date():
    if LOG.exists():
        for m in re.finditer(r"^## (\d{4}-\d{2}-\d{2})(.*?)(?=^## |\Z)", LOG.read_text(encoding="utf-8"), re.M | re.S):
            if not re.search(r"^- modes: trend\s*$", m.group(2), re.M):  # survey-trend alone: not our run
                return m.group(1)
    return None


# ---------------------------------------------------------------- refresh
def arxiv_versions(ids):
    out, ns = {}, {"a": "http://www.w3.org/2005/Atom"}
    ids = sorted(ids)
    for k in range(0, len(ids), 50):
        chunk = ids[k:k + 50]
        xml = get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"id_list": ",".join(chunk), "max_results": len(chunk)}))
        for e in ET.fromstring(xml).findall("a:entry", ns):
            m = re.search(r"abs/(\d{4}\.\d{4,5})v(\d+)", e.findtext("a:id", "", ns))
            if not m: continue
            out[m.group(1)] = {"latest": int(m.group(2)), "updated": e.findtext("a:updated", "", ns)[:10],
                               "title": " ".join(e.findtext("a:title", "", ns).split())}
        time.sleep(3)  # arXiv API etiquette
    return out


def cmd_refresh(a):
    arxiv, repos = inventory()
    since = a.since
    rows_ax, rows_gh, errors = [], [], []
    try:
        vers = arxiv_versions(arxiv)
    except Exception as e:
        vers = {}; errors.append(f"arXiv API: {e}")
    for i, e in sorted(arxiv.items()):
        v = vers.get(i)
        if v and v["latest"] > e["recorded_version"] and (a.all or e["tier"] != "mentioned"):
            rows_ax.append({"id": i, "tier": e["tier"], "recorded": e["recorded_version"], **v,
                            "files": sorted(e["files"])})
    for key, r in sorted(repos.items()):
        if not a.all and r["tier"] == "mentioned" and not any("candidates.md" in f for f in r["files"]):
            continue
        try:
            d = gh(f"repos/{key}")
            rel_ = None
            try:
                rel_ = gh(f"repos/{key}/releases/latest")
            except HTTPError:
                pass
            row = {"repo": key, "tier": r["tier"], "pushed_at": d.get("pushed_at", "")[:10],
                   "stars": d.get("stargazers_count"), "archived": d.get("archived"),
                   "release": (rel_ or {}).get("tag_name"), "release_at": ((rel_ or {}).get("published_at") or "")[:10],
                   "files": sorted(r["files"])}
            row["active_since"] = bool(since and row["pushed_at"] >= since)
            rows_gh.append(row)
        except Exception as e:
            errors.append(f"GitHub {key}: {e}")
    data = {"since": since, "arxiv_new_versions": rows_ax, "repos": rows_gh, "errors": errors}
    if a.json: return print(json.dumps(data, indent=1))
    print(f"# refresh (since {since or 'n/a'})\n\n## arXiv: newer version than recorded\n")
    print("| id | tier | recorded | latest | updated | title | files |\n|---|---|---|---|---|---|---|")
    for r in rows_ax:
        print(f"| {r['id']} | {r['tier']} | v{r['recorded']} | v{r['latest']} | {r['updated']} | {r['title'][:70]} | {', '.join(r['files'])} |")
    print("\n## GitHub repos (★ = pushed since last run)\n")
    print("| repo | tier | pushed | release | stars | files |\n|---|---|---|---|---|---|")
    for r in sorted(rows_gh, key=lambda r: r["pushed_at"], reverse=True):
        mark = "★ " if r["active_since"] else ""
        relx = f"{r['release']} ({r['release_at']})" if r["release"] else "-"
        print(f"| {mark}{r['repo']} | {r['tier']} | {r['pushed_at']} | {relx} | {r['stars']} | {', '.join(r['files'])} |")
    for e in errors: print(f"\n> error: {e}")


# ---------------------------------------------------------------- citations
def arxiv_of(work):
    doi = (work.get("doi") or "").lower()
    m = re.search(r"arxiv\.(\d{4}\.\d{4,5})", doi)
    if m: return m.group(1)
    for loc in work.get("locations") or []:
        m = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", (loc or {}).get("landing_page_url") or "")
        if m: return m.group(1)
    return None


def cmd_citations(a):
    arxiv, _ = inventory()
    seeds = sorted(i for i, e in arxiv.items() if e["tier"] in ("archived", "candidate-note") or a.all)
    known = set(arxiv)
    errors, oa = [], {}
    for k in range(0, len(seeds), 40):
        chunk = seeds[k:k + 40]
        try:
            res = openalex("works", {"filter": "doi:" + "|".join(f"10.48550/arxiv.{i}" for i in chunk),
                                     "per-page": 50, "select": "id,doi"})
            for w in res.get("results", []):
                i = arxiv_of(w)
                if i: oa[w["id"].rsplit("/", 1)[-1]] = i
        except Exception as e:
            errors.append(f"OpenAlex lookup: {e}")
    missing = sorted(set(seeds) - set(oa.values()))
    found = {}
    wids = sorted(oa)
    for k in range(0, len(wids), 40):
        flt = "cites:" + "|".join(wids[k:k + 40])
        if a.since: flt += f",from_publication_date:{a.since}"
        page = 1  # cursor= paging needs an API key; page= works without one up to 10,000 results
        while page:
            try:
                res = openalex("works", {"filter": flt, "per-page": 200, "page": page,
                                         "select": "id,doi,title,publication_date,locations,referenced_works"})
            except Exception as e:
                errors.append(f"OpenAlex cites: {e}"); break
            for w in res.get("results", []):
                cited = sorted({oa[r.rsplit('/', 1)[-1]] for r in w.get("referenced_works") or []
                                if r.rsplit('/', 1)[-1] in oa})
                ax = arxiv_of(w)
                if ax and ax in known: continue
                found[w["id"]] = {"arxiv": ax, "title": w.get("title"), "date": w.get("publication_date"),
                                  "doi": w.get("doi"), "cites_ours": cited}
            page = page + 1 if len(res.get("results", [])) == 200 else 0
            time.sleep(1)
    rows = sorted(found.values(), key=lambda r: (len(r["cites_ours"]), r["date"] or ""), reverse=True)
    data = {"since": a.since, "seeds": len(seeds), "seeds_not_in_openalex": missing, "new_citing": rows, "errors": errors}
    if a.json: return print(json.dumps(data, indent=1))
    print(f"# citations (since {a.since or 'all time'})\n\nSeeds: {len(seeds)}, resolved in OpenAlex: {len(oa)}.")
    if missing: print(f"Not indexed (check by hand / Semantic Scholar / Google Scholar): {', '.join(missing)}")
    print("\n| #ours | date | arXiv | title | cites |\n|---|---|---|---|---|")
    for r in rows:
        link = r["arxiv"] or r["doi"] or "-"
        print(f"| {len(r['cites_ours'])} | {r['date']} | {link} | {(r['title'] or '')[:90]} | {', '.join(r['cites_ours'])} |")
    for e in errors: print(f"\n> error: {e}")


# ---------------------------------------------------------------- ecosystem
def cmd_ecosystem(a):
    arxiv, repos = inventory()
    known_repos = {k.lower() for k in repos}
    since = a.since or (dt.date.today() - dt.timedelta(days=30)).isoformat()
    errors, hits = [], {}
    for q in a.query or QUERIES_DEFAULT:
        try:
            res = gh("search/repositories?" + urllib.parse.urlencode(
                {"q": f"{q} pushed:>={since}", "sort": "updated", "per_page": a.per_query}))
        except Exception as e:
            errors.append(f"search '{q}': {e}"); continue
        for r in res.get("items", []):
            k = r["full_name"]
            if k.lower() in known_repos: continue
            h = hits.setdefault(k, {"repo": k, "stars": r["stargazers_count"], "created": r["created_at"][:10],
                                    "pushed": r["pushed_at"][:10], "desc": (r.get("description") or "")[:120],
                                    "queries": []})
            h["queries"].append(q)
        time.sleep(7)  # search API: 10 req/min unauthenticated
    new_links = []
    for lst in a.awesome or AWESOME_DEFAULT:
        try:
            text = get(f"https://raw.githubusercontent.com/{lst}/HEAD/README.md")
            # only lines added since `since`: diff against the last README commit before it
            base = gh(f"repos/{lst}/commits?" + urllib.parse.urlencode(
                {"path": "README.md", "until": since + "T00:00:00Z", "per_page": 1}))
            old = set(get(f"https://raw.githubusercontent.com/{lst}/{base[0]['sha']}/README.md").splitlines()) if base else set()
        except Exception as e:
            errors.append(f"awesome {lst}: {e}"); continue
        for line in text.splitlines():
            if line in old: continue
            ids = [i for i in ARXIV_LINK_RE.findall(line) if i not in arxiv]
            rps = [f"{o}/{n}" for o, n in GH_RE.findall(line)
                   if f"{o}/{n}".lower() not in known_repos and o.lower() not in GH_SKIP_OWNERS and f"{o}/{n}" != lst]
            if ids or rps:
                new_links.append({"list": lst, "arxiv": sorted(set(ids)), "repos": sorted(set(rps)),
                                  "line": re.sub(r"\s+", " ", line.strip())[:200]})
    rows = sorted(hits.values(), key=lambda r: (len(r["queries"]), r["stars"]), reverse=True)
    data = {"since": since, "repos": rows, "awesome_new": new_links, "errors": errors}
    if a.json: return print(json.dumps(data, indent=1))
    print(f"# ecosystem (pushed since {since})\n\n## GitHub search hits not in survey\n")
    print("| repo | stars | created | pushed | description | queries |\n|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['repo']} | {r['stars']} | {r['created']} | {r['pushed']} | {r['desc']} | {'; '.join(r['queries'])} |")
    print("\n## Awesome-list entries not in survey\n")
    for r in new_links:
        print(f"- [{r['list'].split('/')[1]}] {r['line']}")
    for e in errors: print(f"\n> error: {e}")


def cmd_inventory(a):
    arxiv, repos = inventory()
    if a.json:
        conv = lambda d: {k: {**v, "files": sorted(v["files"])} for k, v in d.items()}
        return print(json.dumps({"arxiv": conv(arxiv), "repos": conv(repos), "last_run": last_run_date()}, indent=1))
    print(f"last run: {last_run_date()}  arXiv ids: {len(arxiv)}  repos: {len(repos)}\n")
    for i, e in sorted(arxiv.items(), key=lambda x: (x[1]["tier"], x[0])):
        print(f"{e['tier']:15} {i} v{e['recorded_version']}  {', '.join(sorted(e['files']))[:100]}")
    for k, r in sorted(repos.items()):
        print(f"{r['tier']:15} {k}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("inventory", "refresh", "citations", "ecosystem"):
        s = sub.add_parser(name)
        s.add_argument("--json", action="store_true")
        s.add_argument("--since", default=None, help="YYYY-MM-DD; default = last date in survey/watch-log.md")
        s.add_argument("--all", action="store_true", help="also include sources only mentioned in passing")
        if name == "ecosystem":
            s.add_argument("--query", action="append", help="GitHub search query (repeatable)")
            s.add_argument("--awesome", action="append", help="owner/repo of an awesome list (repeatable)")
            s.add_argument("--per-query", type=int, default=10)
    a = p.parse_args()
    if not SURVEY.is_dir():
        sys.exit("run from the robospine repo root (survey/ not found)")
    if a.since is None:
        a.since = last_run_date()
    {"inventory": cmd_inventory, "refresh": cmd_refresh, "citations": cmd_citations, "ecosystem": cmd_ecosystem}[a.cmd](a)


if __name__ == "__main__":
    main()
