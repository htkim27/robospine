---
name: survey-trend
description: Second search pool for the robospine survey. Runs the same search as the trend-monitor repo (~/dev/trend-monitor — arXiv cs.RO and harness queries, lab and vendor blogs, robot-company GitHub orgs, YouTube, press, HN), reads its daily archive of already judged events, and turns what the survey does not know yet into candidates. Use together with survey-watch on every survey update ("survey 갱신", "서베이 업데이트", "anything new?"), or alone when the user asks for trends, "트렌드 모니터로 찾아줘", a wider or second search, or what survey-watch may have missed.
---

# survey-trend

`survey-watch` starts from what we already have (citations of archived papers, GitHub keywords, two awesome lists), so it misses work that does not cite us. This skill starts from **sources**: everything a fixed set of feeds published, whoever it cites. The two pools overlap little, so a survey update runs both.

The evidence bar does not change. `CLAUDE.md`, the criteria table in `survey/candidates.md` and the evidence rules in `survey-watch` §3 all apply.

## How it relates to trend-monitor

| trend-monitor step (`RUN.md`) | here |
|---|---|
| collect, prefilter (`scripts/vt.py`) | `live` runs that same code with that repo's `config/`, on a temporary copy of its state |
| relevance and significance judging, event merging (Gemini, daily) | `archive` reuses the stored result as a **lead** |
| topics, trends, page, Google Workspace, commit | not done; the output is `survey/` |

Sources and keywords are therefore edited in trend-monitor (`config/sources.yaml`, `config/keywords.yaml`), never copied here. **This skill never writes to that repo**, apart from the fast-forward pull below.

## 1. Collect

Needs the repo at `~/dev/trend-monitor` (or `$TREND_MONITOR_DIR`). If it is missing, tell the user and run `survey-watch` alone; do not imitate it from memory. Run from the robospine root:

```bash
git -C ~/dev/trend-monitor pull --ff-only     # only if its working tree is clean; otherwise read it as it is
T=.claude/skills/survey-trend/scripts/trend_pool.py
O=<scratch dir>
uv run $T archive --json > $O/archive.json &   # judged events since the last sweep
uv run $T live    --json > $O/live.json &      # since the monitor's last run, until now
wait
```

- `archive` starts after the newest `- trend-cursor:` line in `survey/watch-log.md` (none → everything). `--since-run`, `--domain all` (adds `ai_frontier`) and `--min-sig` change the range.
- `live` covers the gap to now. Feeds reach back only about a day, so it also runs trend-monitor's arXiv query over the missing days.
- Read `errors` in the JSON. A failed source goes in the log, not into silence.

Put both searches into one list. `found_by` says which pool found each item:

```bash
python3 .claude/skills/survey-watch/scripts/survey_watch.py citations --json > $O/citations.json
python3 .claude/skills/survey-watch/scripts/survey_watch.py ecosystem --json > $O/ecosystem.json
uv run $T pool $O/{archive,live,citations,ecosystem}.json          # --json to process further
```

## 2. Screen

1. **Get the primary text.** `uv run $T abstracts <ids…>` (or ids on stdin) prints arXiv abstracts, 50 per request. Headlines, details and `significance` in the archive were written by another model: use them for ordering, never quote them or take a number from them.
2. **Filter the abstracts, not the headlines.** First pass: a frontier model or off-the-shelf agent controls the robot, and a harness choice is described. Then a second pass over titles with harness / RUA / agent wording but no model name, because many abstracts leave the model out. High `significance` is not enough: trend-monitor also rates trained agents and hardware news highly.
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
