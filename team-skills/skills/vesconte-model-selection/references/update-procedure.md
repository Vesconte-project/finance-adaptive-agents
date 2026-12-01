# Update procedure and fetch recipes

Run when section 6 of SKILL.md triggers. Use scratch space (`TMPDIR`), not the repository. All
sources are public; no credentials are needed or allowed. Do not paste pages into context: fetch to
a file, then grep or parse.

## 1. Find what changed

- Models available to the station: `orchestrator_capabilities` (T3). Note new model ids, effort
  options and per-provider defaults.
- Anthropic: `https://platform.claude.com/docs/en/models/overview.md` (append `.md` for plain
  text), the new model's `…/models/<id>/overview.md`, and
  `…/build-with-claude/effort.md` (per-model effort advice) and the model's prompting page.
- OpenAI: `https://learn.chatgpt.com/docs/model-selection`, `…/docs/models`, and
  `https://developers.openai.com/api/docs/models/<id>.md` for prices.
- Launch posts: `https://www.anthropic.com/<model-slug>` (benchmark table and cost-per-task charts;
  footnotes say which effort and which model each number is; vendor-reported).

## 2. Independent evidence, in order

1. **Artificial Analysis model page** `https://artificialanalysis.ai/models/<slug>`: the table
   "Model Name | … | Intelligence | … | Time per Task" lists every effort level. The leaderboard
   page gives cost per index task at the best level.
2. **Artificial Analysis Coding Agent Index** `https://artificialanalysis.ai/agents/coding`: the
   page embeds JSON. Fetch the HTML with a browser User-Agent, replace `\"` with `"`, split on
   `{"id":"<32 hex>","isDefault"`, and read per entry `displayLabel`, `indexScore`, and in `mean`
   `costUsd`, `agentWallTimeSec`, `steps`, `totalTokens`, plus each eval's `mean.reward`. Compare
   rows with the same agent harness. Check which efforts exist for the model; a missing level is a
   gap, not a zero.
3. **Terminal-Bench** `https://www.tbench.ai/leaderboard`: table rows of model (effort), agent,
   resolution rate ±, tokens, cost. Check the benchmark version in the header.
4. **Design Arena** `https://www.designarena.ai/leaderboard/code`: the page embeds the board as
   JSON (`"arenaType":"models","category":"allcategories"` then rows with `modelId`, `elo`,
   `battles`, `avgGenerationTimeMs`, `avgCostUsd`). Ignore models with few battles.
5. **Epoch** `https://epoch.ai/benchmarks` (Capabilities Index; "top ECI").
6. Task-specific, when the row needs it: new arXiv papers on agentic debugging or code review;
   independent code-review and security benchmarks that name the model; METR or Scale only if the
   page says it is updated after the model's release.
7. Sites that block scripts (lmarena.ai, arena.ai return 403) are not scraped around; note them as
   gaps or use a browser the station provides.

A script is not stored here (this catalog allows no `scripts/`); the recipe above is about 30 lines
of Python with `urllib`, `re` and `html`. Run Python with `-I`, in a directory that is not the
download directory.

## 3. Compare

For each candidate row compute: score at the effort you would run, cost per task, minutes per
task, tokens per task. Prefer the Coding Agent Index and Terminal-Bench for rows 3, 5, 8, 9 and 12;
the Intelligence Index for rows 1, 2, 10; Design Arena for row 3 only as a tie-breaker on cost;
vendor tables for vision (row 4) until an independent source exists. Write down for each number:
effort, harness, date, vendor or independent.

## 4. Place the model

Use the rule in SKILL.md section 6 step 4. Typical outcomes: new default (two independent sources
at lower or equal cost), challenger (add to section 5 with a hypothesis), cheaper tier for a row
(for example a new small model for row 13), or no change (record why in the change log). If a
vendor deprecates a model in the table, replace it in the same PR.

## 5. Write and publish

Edit the table, section 2 numbers, `evidence.md` (tables, gaps, change log row), `sources.md` and
the last-reviewed date. Open a catalog PR whose description is the **founder's change summary**:
old and new default per row, the evidence in three lines each, expected cost effect, rows still
provisional, comparisons added or closed. The founder sees the summary before the merge; running
units keep their model until their next round. Test with the isolated-HOME
recipe in the repository's AGENTS.md workflow (`pytest` with HOME and XDG_* in scratch).
