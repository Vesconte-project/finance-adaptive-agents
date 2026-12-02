# Update procedure and fetch recipes

Run for any procedure in SKILL.md section 6: provider added, new model shipped, or the monthly
refresh (not scheduled yet; founder, 2026-12-02). Use scratch space (`TMPDIR`), not the repository. All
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
- A provider not listed here (for example xAI for Grok, `https://docs.x.ai`): its model, pricing and
  rate-limit pages, read the same way and tagged vendor-reported.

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

For each candidate model, compute four figures: the score at the effort we would run, the cost per
task, the minutes per task and the tokens per task.

Which source to prefer depends on the Layer 1 row:

- Rows 3, 5, 8, 9 and 12 (code): the Coding Agent Index and Terminal-Bench.
- Rows 1, 2 and 10 (reasoning): the Intelligence Index.
- Row 3, as a tie-breaker on cost only: Design Arena.
- Row 4 (vision): vendor tables, until an independent source exists.

For each number, write down the effort, the harness, the date, and whether it is vendor-reported or
independent.

## 4. Placement run on our own cases

Public numbers do not measure our critic loop, our design system or our finance data. Before a new
model or provider changes a default, run a short placement on the **Agents OS profile eval cases**
(company-os, being written by another agent). Use the cases for the tiers the model would take.

- **Budget:** about 10M tokens per model, and one agent per case.
- **Comparison:** the current holder of the tier on the same case, at the same relative effort.
- **Judge:** a fresh critic from another family.
- **Record:** add the result to [measurements.md](measurements.md) as a new comparison.

Until those cases exist, a real unit from the station serves as the run, chosen as a measurement
(M-row) with a stated hypothesis.

## 5. Place the model

Use the rule in [placement.md](placement.md) section 1. A new model replaces the current pick for a
row only in one of two cases:

- on at least two independent sources it is at least as good, at a lower or equal cost per task;
- it is clearly better, at a cost the founder accepts.

Otherwise it enters [measurements.md](measurements.md) as a challenger, with a hypothesis.

The typical outcomes are:

- a new tier holder;
- a challenger;
- a cheaper model for a `cheap-reading` or `standard-reasoning` row;
- no change, with the reason recorded in the change log.

If a vendor deprecates a placed model, move it to "Listed but not placed" in the same PR.

## 6. Write and publish

1. **Edit the right files:**
   - `placement.md`: the tables, the snapshot date and the "valid until" date, one month out;
   - `evidence.md`: the numbers and a change-log row;
   - `sources.md`;
   - `roster.md`, only when accounts changed.

   Layer 1 in SKILL.md changes only when our kind of work changes.
2. **Open a catalog PR.** Its description is the **founder's change summary**:
   - the old and new tier per model, and the old and new resolved pick per row;
   - the evidence, in three lines each;
   - the expected cost effect;
   - the rows still provisional;
   - the comparisons added or closed.
3. **Do not merge it yourself.** The founder sees the summary first. Running units keep their model
   until their next round.
4. **Test it** with the isolated-HOME recipe: `pytest` with HOME and XDG_* in scratch.

## 7. Monthly refresh brief (not scheduled yet; founder, 2026-12-02)

When the founder schedules it, the brief is:

- **Agent:** one agent at the `standard-reasoning` tier at `standard` effort, with a budget of about
  10M tokens and no polling.
- **Read:** `orchestrator_capabilities`, then sections 1 and 2 above.
- **Fetch:** to files, then grep them.
- **Deliver:** follow sections 3, 5 and 6, and stop after opening the PR.

A placement run (section 4) is not part of the refresh. It is proposed in the PR when a tier holder
would change.
