---
name: survey-watch
description: Keep the robospine survey archive current. (1) refresh known sources — new arXiv versions, code releases, repo changes, re-review triggers; (2) screen new papers/artifacts that cite our archived sources as candidates; (3) scan GitHub and curated lists for ecosystem signals about frontier-model robot harnesses. A full survey update also runs survey-trend, a second search pool. Use whenever the user asks to update, refresh, sweep, or check for new work in the survey, find new candidates or citing papers, see what changed in archived papers/repos, or check the GitHub/ecosystem — even if they just say "anything new?" or "survey 갱신".
---

# survey-watch

Keeps `survey/` current without lowering its evidence bar. The survey exists to ground a training-free, frontier-API robot harness (see `CLAUDE.md`), so every finding is judged by one question: **does it change what we know about how a harness should be built, with evidence we can verify?**

## 0. Load context first

Read `CLAUDE.md`, `HANDOFF.md` (§1 state, §4 next tasks, §5 working notes) and the criteria table at the top of `survey/candidates.md`. Without them you cannot tell a `core` candidate from noise.

## Two search pools

A survey update ("survey 갱신", "anything new?", no mode named) runs **this skill and `survey-trend`**. This one follows citations, GitHub keywords and awesome lists; `survey-trend` follows the feeds of the trend-monitor repo and finds work that does not cite us. Collect both at the same time, merge them with `trend_pool.py pool`, screen the merged list once, and write one log entry. Run this skill alone only when the user asks for a single mode (e.g. only refresh).

## 1. Collect signals (script)

Run from the repo root; each subcommand prints a Markdown report. `--since` defaults to the newest `## YYYY-MM-DD` heading in `survey/watch-log.md` (no log → refresh/citations use all time, ecosystem uses 30 days).

```bash
S=.claude/skills/survey-watch/scripts/survey_watch.py
python3 $S refresh      # arXiv versions newer than recorded; repo push/release activity (★ = since last run)
python3 $S citations    # OpenAlex works citing archived + candidate-note papers, not yet in survey/
python3 $S ecosystem    # GitHub repo search + lines newly added to awesome lists   (~90 s, rate-limited)
python3 $S inventory    # what the survey already knows (debugging)
```

Run only the modes the user asked for; default is all three, plus `survey-trend`. Options: `--since`, `--all` (include sources only mentioned in passing), `ecosystem --query "<q>"` / `--awesome owner/repo`. Optional env vars `GITHUB_TOKEN`, `OPENALEX_API_KEY` raise rate limits. Never send the user's email or other personal data to these services (OpenAlex suggests requesting a key by email — don't, unless the user does it themselves).

The script only finds signals. Every claim you write still comes from reading the primary source (§3).

## 2. Act on each mode

### Mode 1 — Refresh existing sources
- **New arXiv version** of an archived paper: read what changed (abstract comments, changed tables/sections) and compare with the numbers in the harness file. Update the `날짜` row (`v1: …, vN: …`), any changed numbers, and the verification scope. If a number used in `README.md` insights, `synthesis.md` or `axis-memory.md` changed, propagate it and say so in the report.
- **Repo activity (★ / new release)**: check commits/releases since the last run (`https://api.github.com/repos/<o>/<r>/commits?since=<date>` or web-fetch) for harness-relevant changes: code released where the file says "미공개 / upon publication", new tools/prompts/limits, new configs or reported results, license changes. Ignore cosmetic commits.
- **Re-review triggers** in `candidates.md` (e.g. "논문이 나오면 재검토", "재검토 후보") and `full*` entries with unread appendices: search arXiv / the project page for the missing paper or now-readable sections.

### Mode 2 — Citing works as candidates
The table is ranked by how many of our sources a work cites (strong relevance signal). For each plausible row, read the abstract (and skim method/experiments if the abstract is ambiguous) and place it:
- Looks `core` (frontier API model as top-level controller, training-free) **with measured harness-axis evidence** (same-model comparison, ablation, cost/latency) → add to `candidates.md` with the evidence noted, and flag it to the user as **"full review recommended"**. Do not write a `harnesses/` file inside this skill; the archive decision belongs to the `survey-triage` skill.
- Below the bar → "스크리닝" table with the reason; existence-only → "미검증 (`found`)"; benchmarks/surveys → "Context".
- Clearly off-scope (training VLAs, non-robot agents) → skip; just count them in the log.

OpenAlex lags arXiv by days to weeks and misses some papers (the report lists unresolved seeds). Complement it with one arXiv/WebSearch pass for the last ~2 weeks (e.g. "frontier model robot harness", "GPT-6 Astra robot", "RoboDojo").

### Mode 3 — Ecosystem (GitHub, lists, leaderboards)
GitHub search is noisy; most hits are unrelated MCP servers or toys. Keep only items that tell us how practitioners actually wire frontier models to robots: robot MCP servers/SDKs, `SKILL.md`/agent-skill packs for robots, coding-agent runtimes driving hardware, vendor integrations, new benchmarks/leaderboard entries (check the RoboDojo leaderboard for new top entries). Also note trends across items (e.g. "simulate-before-execute MCP servers appearing", "skills packs from vendors").
- Has a paper or a real eval → treat as a Mode 2 candidate.
- No paper, but a concrete harness mechanism worth keeping (safety interlock, skill contract, tool schema, concurrency trick) → add to `candidates.md` "미검증" with a `repo`/`vendor` note; the `survey-triage` skill decides and usually moves the idea to `survey/design-notes.md`.
- Pure trend → `survey/ecosystem.md`: dated bullets `- YYYY-MM-DD · [name](link) · axis · one-line what/why it matters · stars`, plus a short "trends" list at the top. Create the file on first use (Korean, like the other survey docs) and add it to the file list in `survey/README.md`. Ecosystem notes are **signals, never evidence**: no numbers from them reach `README.md` or `synthesis.md`.

## 3. Evidence rules (from CLAUDE.md, applied here)
- Only primary sources: arXiv text, official repos, official project pages. Vendor material is tagged `vendor`; secondary articles, blogs, and LLM summaries are not evidence.
- Tag what you actually read: `found` / `abs` / `abs+` / `full*` / `full`. A screening pass is `abs` at most.
- Read papers through the `web-fetch` agent; put several calls in one message for parallel reads. arXiv HTML (`https://arxiv.org/html/<id>`) truncates around 40k chars, so ask for offset reads to the end, and ask for "VERIFIED (seen in source) vs UNVERIFIED" labels: tool summaries often wrongly claim a section doesn't exist.
- Write into each file in its existing language and format (survey docs are Korean; follow `candidates.md` table columns exactly).

## 4. Finish
1. Prepend an entry to `survey/watch-log.md` (create with a `# Survey watch log` title if missing). The date heading is what sets the next `--since`:
   ```
   ## YYYY-MM-DD
   - modes: refresh, citations, ecosystem, trend
   - refresh: <updated entries / "no changes">
   - candidates: <added: names → section> · skipped N off-scope
   - ecosystem: <n notes added; key trend>
   - trend, trend-cursor: <see survey-trend §3>
   - follow-ups: <full reviews recommended, re-checks>
   ```
2. If something changes the plan (a strong new `core` candidate, a changed headline number), add it to `HANDOFF.md` §4.
3. Report to the user: what changed, new candidates ranked by priority with one-line reasons, ecosystem trends. Then show the diff summary and **ask before committing**.
