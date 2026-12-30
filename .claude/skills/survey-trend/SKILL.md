---
name: survey-trend
description: Second search pool for the robospine survey, aimed at robot harnesses. Searches arXiv with a harness query, reads the harness events and feeds of the trend-monitor repo (~/dev/trend-monitor — lab and vendor blogs, robot-company GitHub orgs, YouTube, press, HN), and turns what the survey does not know yet into candidates. Use together with survey-watch on every survey update ("survey 갱신", "서베이 업데이트", "anything new?"), or alone when the user asks for trends, "트렌드 모니터로 찾아줘", a wider or second search, or what survey-watch may have missed.
---

# survey-trend

`survey-watch` starts from what we already have (citations of archived papers, GitHub keywords, two awesome lists), so it misses work that does not cite us. This skill starts from **sources**: everything on robot harnesses that arXiv and a fixed set of feeds published, whoever it cites. The two pools overlap little, so a survey update runs both.

The evidence bar does not change. `CLAUDE.md`, the criteria table in `survey/candidates.md` and the evidence rules in `survey-watch` §3 all apply.

## How it relates to trend-monitor

| trend-monitor step (`RUN.md`) | here |
|---|---|
| collect, prefilter (`scripts/vt.py`) | `live` runs that code with that repo's `config/` on a temporary copy of its state, and keeps harness items. Papers come from our own `HARNESS_QUERY` instead of its arXiv feeds |
| relevance and significance judging, event merging (Gemini, daily) | `archive` reuses the stored result as a **lead**, `harnesses` domain only |
| topics, trends, page, Google Workspace, commit | not done; the output is `survey/` |

Feeds and keywords are edited in trend-monitor (`config/sources.yaml`, `config/keywords.yaml`), never copied here; the paper query is ours, in `scripts/trend_pool.py`. **This skill never writes to that repo**, apart from the fast-forward pull below.

## 1. Collect

Needs the repo at `~/dev/trend-monitor` (or `$TREND_MONITOR_DIR`). If it is missing, tell the user and run `survey-watch` alone; do not imitate it from memory. Run from the robospine root:

```bash
git -C ~/dev/trend-monitor pull --ff-only     # only if its working tree is clean; otherwise read it as it is
T=.claude/skills/survey-trend/scripts/trend_pool.py
O=<scratch dir>
uv run $T archive --json > $O/archive.json &   # judged events since the last sweep
uv run $T live    --json > $O/live.json &      # arXiv harness query since the cursor + new feed items
wait
```

- `archive` starts after the newest `- trend-cursor:` line in `survey/watch-log.md` (none → everything). `--since-run` and `--min-sig` change the range.
- `live` orders papers by harness signs in title and abstract (`signs`); it drops none of them.
- `--wide` on either command restores trend-monitor's full robotics scope (VLA training, hardware SDKs). Use it only when the user asks for broader trends.
- GitHub allows 60 anonymous requests an hour, and `survey-watch` uses most of them. If `errors` shows 403, set `GITHUB_TOKEN` and rerun.
- Read `errors` in the JSON. A failed source goes in the log, not into silence.

Put both searches into one list. `found_by` says which pool found each item:

```bash
python3 .claude/skills/survey-watch/scripts/survey_watch.py citations --json > $O/citations.json
python3 .claude/skills/survey-watch/scripts/survey_watch.py ecosystem --json > $O/ecosystem.json
uv run $T pool $O/{archive,live,citations,ecosystem}.json          # --json to process further
```

### Changing the paper query

`HARNESS_QUERY` leaves out `vision-language-action` and `long-horizon` on purpose: they mostly return policy training. Terms age (new model names, new benchmarks), so when a good paper was found only by `survey-watch`, test a wider query before editing it:

```bash
uv run $T query-check --since 2026-11-25 --until 2026-12-29 [--query '<arXiv query>']
```

It reports volume against recall on papers we already archived, recommended or screened. Baseline for that period (2026-12-30): 478 papers, 26 of 29 archived/recommended, 47 of 53 screened; trend-monitor's own query returned 831 papers and 21 of 29. Those papers were partly found by earlier searches and one term was added after seeing the misses, so compare queries with it; do not read it as true coverage.

## 2. Screen

1. **Get the primary text.** `uv run $T abstracts <ids…>` (or ids on stdin) prints arXiv abstracts, 50 per request. Headlines, details and `significance` in the archive were written by another model: use them for ordering, never quote them or take a number from them.
2. **Filter the abstracts, not the headlines.** Start from the top of `signs`. First pass: a frontier model or off-the-shelf agent controls the robot, and a harness choice is described. Then a second pass over titles with harness / RUA / agent wording but no model name, because many abstracts leave the model out. High `significance` is not enough: trend-monitor also rates trained agents and hardware news highly.
3. **Read the body of the likely "full review" items** far enough to name the controller model and find the controlled comparison and the practice budget. Mark these `abs+`.
4. **Place each item** as in `survey-watch` §2 (modes 2 and 3): full review recommended / 스크리닝 / 미검증 / Context in `candidates.md`, repos and vendor posts in `ecosystem.md` after opening the original page. The archive decision stays with `survey-triage`.

A first or long-overdue sweep has hundreds of items. Screen in the order above, and write down how many were only filtered by pattern or title: "not read" must not look like "read and rejected".

## 3. Finish

Follow `survey-watch` §4 with **one shared log entry** for both skills. Add to it:

```
- modes: refresh, citations, ecosystem, trend
- trend: archive <n> events + live <n> · both pools <n>, watch only <n>, trend only <n> · <added from trend only> · failed sources <…>
- trend-cursor: <last_run printed by archive, e.g. 2026-12-28-am>
```

The cursor is a trend-monitor `run_id`, not today's date: runs published later are then still picked up. When this skill ran alone, write `- modes: trend`; `survey_watch.py` ignores such entries when it looks for its own last run.
