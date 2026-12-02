---
name: vesconte-model-selection
description: Use when choosing or changing the model, provider account and effort for a Vesconte coding, review or research agent or delegate, when a subscription or provider is added or dropped, when a usage limit is hit, or when a new model ships. Three layers - a provider-neutral task-to-capability table (tier, traits, effort, escalation, second-family review), a dated placement of today's models with benchmark evidence, and the roster of accounts, preference order and parallel caps - plus the selection rule and the procedures for provider changes and new models. Not for prompt wording, and not for choosing which model a Vesconte product feature calls at runtime. Grants no spending, account or merge authority.
---

# Choose the model, provider and effort

**The decision:** pick the cheapest available model and effort that meets the task's capability
requirement. Take it from the highest-preference account that still has quota. Pay more only for a
stated reason. Cost per completed unit decides, not price per token or a vendor's best benchmark.

This Skill grants nothing; spending, accounts, merging and deploying follow the station workflow.
**Never switch a tier silently:** if you pick a different model, account or effort than this Skill
gives, say so and why in the brief and in the report.

## 1. Three layers, three change rates

| Layer | What it says | Changes when | Where |
| --- | --- | --- | --- |
| Layer 1 | Task → capability tier, traits, relative effort, escalation, second-family rule | Our kind of work changes (rarely) | This file, section 2 |
| Layer 2 | Each available model → tier and traits, with evidence and confidence | A model ships or a benchmark moves; it carries an expiry date | [references/placement.md](references/placement.md) |
| Layer 3 | Paid accounts → models, limits, preference, parallel cap; today's resolved picks | A plan or subscription changes | [references/roster.md](references/roster.md) |

This file names no model, vendor or account. If one appears here, move it to Layer 2 or 3.

Evidence: [references/evidence.md](references/evidence.md), [references/sources.md](references/sources.md).
Our comparisons: [references/measurements.md](references/measurements.md).

**Check that Layer 2 is current before you choose.** It is stale when its expiry date has passed or
`orchestrator_capabilities` lists a model id it does not. If stale, run section 6 first; meanwhile
use the old placement and say so in the brief.

## 2. Layer 1: task → capability requirements

### Capability vocabulary

These are the same names as `model_requirements` in company-os `agents/profiles`. That file
already has `strong-reasoning`, `code`, `cheap-reading`, `tool-use`, `quantitative-analysis` and
`conversation-continuity`. This Skill adds five names: `frontier-reasoning`, `standard-reasoning`,
`vision-judgement`, `long-horizon` and `concise-writing`. **company-os should adopt the same five
names**, so that a profile's requirements and this table mean the same thing.

**Tiers.** Each task needs the lowest tier that meets it. A higher tier always satisfies a lower one.

- `frontier-reasoning` (new) is the top band of the current market. Use it when a wrong answer is
  expensive and either two fresh attempts failed or the decision is irreversible.
- `strong-reasoning` handles open-ended, multi-file work that needs judgement and little guidance.
  It is the daily driver.
- `standard-reasoning` (new) is reliable on well-specified, well-scoped work, provided a check
  catches its mistakes.
- `cheap-reading` covers bounded reading, extraction, summaries and classification. It never writes
  to a repository and never decides.

The numeric bands that place a model in a tier are in Layer 2.

**Traits.** A task lists the traits it needs, and the model must have all of them.

- `code`: edits and runs code in an agent harness, and passes the tests.
- `tool-use`: reliable multi-step tool calls.
- `vision-judgement` (new): judges screenshots and rendered UI against a brief and a calibration
  set. Describing them is not enough.
- `long-horizon` (new): works autonomously for over an hour without drifting, skipping checks or
  stopping early.
- `concise-writing` (new): short UI copy under word budgets, in Portuguese and in English.
- `quantitative-analysis`: statistics, finance and ML reasoning on data.
- `conversation-continuity`: keeps a long relationship context. Only personal agents use it, not the
  rows below.

**Relative effort** runs `light` < `standard` < `deep` < `extended` < `ceiling`. Layer 2 maps each
level to the names each provider uses.

**Second family.** A second family means a reviewer from another vendor's model lineage. A smaller
or newer model from the same vendor does not count. The reviewer starts fresh from the diff and the
spec. "Required" means the unit is not done without that review. When only one family is available,
section 6 says what replaces it.

### The table

| # | Task | Requirement | Effort | Step up (reason in the brief) | Step down, or never | Second family |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Orchestrator: briefs, splitting units, integration, talking to the founder | `strong-reasoning`, `tool-use` | `deep`; `standard` while it only dispatches or waits | `frontier-reasoning` for one hard decision turn, then hand back | Never below `strong-reasoning`. It never runs builders inside its own process | No; the founder sees its plans |
| 2 | One-off hard call: architecture, correctness proof, a bug that two fresh attempts failed | `frontier-reasoning` | `deep`; `extended` only under section 4 | Nothing above; never `ceiling` | Do not keep the session; hand the result to a cheaper agent | Required when irreversible (schema, money, security) |
| 3 | Frontend build, one page or unit | `strong-reasoning`, `code` (visual judgement is the critic's, row 4) | `deep` | `frontier-reasoning` when the critic finds the same structural miss twice | `standard-reasoning` for fix rounds only after M1 passes; never `cheap-reading` | The critic (row 4) is from the other family |
| 4 | Visual critic: screenshots, contact sheet, fresh per round, on the exact SHA | `strong-reasoning`, `vision-judgement` | `deep` | `frontier-reasoning` for the integration critic only | No step down until M3 calibrates one | Required: never the builder's family |
| 5 | Backend, data pipelines, SQL, finance logic with tests | `strong-reasoning`, `code`; add `quantitative-analysis` for finance | `deep` | `frontier-reasoning` after one failed fresh attempt | `standard-reasoning` at `standard` for scripted edits; never `cheap-reading` | Required for money, schema or multi-service diffs |
| 6 | Code review (correctness) | `strong-reasoning`, `code` | `deep` | Add a `frontier-reasoning` second reviewer for finance or schema diffs | `standard-reasoning` only for a first triage pass | Required: never the author's family alone |
| 7 | Security review | `strong-reasoning`, `code` | `deep` | `frontier-reasoning` for a whole-repo audit, with the founder aware of the cost | Never `cheap-reading`; reproduce every finding | Required: two families, union of their findings |
| 8 | Mechanical: fix rounds, CI, PR, publish, captures | `standard-reasoning`, `code`, `tool-use` | `standard` | One level up only if the check shows a skipped step | `light` for pure renames; never `cheap-reading` for writes | No; CI and the check decide |
| 9 | Long-horizon autonomous work (over 1 h) | `strong-reasoning`, `code`, `long-horizon` | `deep` | `frontier-reasoning` after two failures; `extended` only under section 4 | Stop at about 40M tokens or 2 h without a deliverable | Required on the final diff |
| 10 | Research: read many sources, compare, extract | `standard-reasoning` (collection may use `cheap-reading`); `strong-reasoning` for synthesis | `standard`; `deep` for synthesis | `frontier-reasoning` for open-ended synthesis that sets a decision | Fan out only when the answer is worth about 15× a chat | No; every claim carries its source |
| 11 | UX copy and microcopy under word budgets | `strong-reasoning`, `concise-writing` | `standard` | None; the copy lint and the critic decide | `standard-reasoning` only after M8 | No |
| 12 | Quant and ML research, data debugging | `strong-reasoning`, `code`, `quantitative-analysis`, `long-horizon` | `deep` | Give it more wall-clock time before more effort, then `frontier-reasoning` | Never below `strong-reasoning`; commit seeds and scripts | Required for the methodology critic |
| 13 | Cheap high-volume reads: logs, grep summaries, classification, compaction | `cheap-reading` | `standard` (at `light`, small models skip checks) | None | Read-only with bounded output; never a decision or a write | No |

## 3. Capacity self-check, then the selection rule

**Capacity self-check.** Every orchestrator or agent runs this before it chooses a model, and again
before it launches parallel units. Reason from what you observe now. Do not rely on a stored table
of plans or limits.

1. **What is available?** List the providers and accounts that are enabled right now, using
   `orchestrator_capabilities` or the environment's equivalent.
2. **What has hit a limit?** Look at recent usage-limit or out-of-credit errors in this thread, the
   child reports and the delegate results. Note for each account when it resets. An account that
   has hit its limit is unavailable until then.
3. **What is already running?** Agents per account, and how many are heavy, against Layer 3's cap.
4. **What does this run need?** Units, how many are heavy, expected tokens and hours.
5. **What does each unit need?** Take its tier and traits from Layer 1, then find which available
   account has a model in Layer 2 that meets them.
6. **Is there a cheaper fit?** For mechanical or reading units, check whether a lower tier still
   meets the row.

Write the answers in two or three lines of the brief or the plan. Ask the human only when no
available option meets a requirement, or when the run would exceed every account's cap.

**Selection rule.**

1. Take the requirement (tier and traits) and the effort from the task's row in section 2.
2. Go through the accounts in Layer 3's preference order. Take the first account that:
   - is enabled;
   - has quota left now, according to the self-check;
   - offers a model that Layer 2 places at or above the tier, with every required trait.

   On that account, choose the qualifying model with the lowest cost per completed task at the
   effort you would run. If a model has no measured row at that effort, the comparison is
   unresolved: the `roster.md` section 3 pick stands, with its stated reason, until a measurement
   settles it. Never extrapolate from a `ceiling` row. If two tie, take the higher confidence.
3. If the row requires a second family, repeat step 2 using only accounts whose models are from
   another family than the builder or author. If none is usable now (limit, login or the founder's
   preference order), use section 6 "Losing a provider family" for that unit and say so.
4. Map the relative effort to the provider's name using Layer 2. **Always pass the model, account
   and effort explicitly**, both in the brief and in `delegate_task`. Never rely on a surface's
   default: defaults differ per account and per model.
5. Respect the account's parallel cap in Layer 3. If the cap is full, queue the unit. Do not
   overflow to a less-preferred account unless the founder's preference allows it.
6. **When the weekly budget is tight, step down mechanical and reading work first.** The budget is
   tight when a limit warning appears, when the founder says so, or when the short window was hit
   twice this week. Step down rows 13 and 10 (collection) and then row 8 to the cheapest model that
   still meets their tier. Never step down critic or design work first (rows 3, 4, 6 and 7).
7. **When a limit is hit mid-unit,** commit what exists and record where the unit stopped. Resume it
   after the reset, with a fresh agent on the same account. Do not switch provider mid-unit unless
   the founder says otherwise.
8. **If no account meets the requirement,** for example because a family is gone, follow section 6
   "Losing a provider" and tell the founder. Never lower the tier silently.

Today's resolved picks, from Layer 1 × Layer 2 × Layer 3, are in
[references/roster.md](references/roster.md) section 3.

## 4. Effort: default, escalate, step down

- **Defaults.** Use `deep` for judgement work. Use `standard` for mechanical work, scripted edits and
  reading. Vendor guidance at this snapshot agrees; Layer 2 section 4 lists it.
- **Use `extended` only when all five conditions hold, and write them in the brief:**
  - (a) the task is hard and long (over 30 minutes, with a budget in the millions of tokens), or it
    is a one-off hard decision;
  - (b) a fresh attempt at `deep` already failed the unit's check, or a measurement shows a gain;
  - (c) a test, a critic or a reproduction will verify the result;
  - (d) a token budget and a stop condition are named;
  - (e) it is one agent, never a batch. On 2026-12-01, 12 agents at the `extended` level used 1.19B
    tokens without a clearly better verdict.

  Brief line: `effort: extended (<provider's name for it>) because <reason>; budget <N>M tokens; stop if <condition>`.
- **Use `ceiling`, and every fan-out or speed mode, only when the founder asks.** Layer 2 section 4
  names today's modes and any per-model effort pin; a pin there overrides this section. Fan-out
  modes spawn subagents, and speed modes double the price.
- **Raise the effort or raise the tier?** If the agent skipped a file, a test or half a refactor,
  raise the effort. If it had all the context, tried, and was still wrong, raise the tier. Lower
  effort is not always cheaper per task.
- **Step down** after two consecutive units at a level pass the critic or the tests in round 1, with
  only minor findings and under half the token budget. Try one level lower, or a cheaper model of the
  same tier, on the next unit, and record it in the measurements. Step back up at the first skipped
  check.
- **For research problems, time beats effort.** In ML debugging, more wall-clock time moved results
  far more than effort did. Give the agent time and a checkpointed budget before you raise effort.

## 5. Cost and context rules

Cost per task is roughly context size × number of calls × the cache-read price, plus output. On
2026-12-01, 12 sessions at the `extended` level used 1.19B context tokens, about 99M each. 45
sessions at `deep` used 0.72B, about 16M each. One lead made 1,495 calls at about 384k context.

1. **One agent per unit.** No lead runs builders as subagents inside its own process. The
   orchestrator launches each unit directly, with a model and effort line in its brief.
2. **No polling.** No Monitor loops, heartbeats or sleep-checks: each wake-up re-sends the whole
   context. Use one blocking wait (`ci wait`, `t3_background_wait`) or end the turn.
3. **Keep context small.** Write logs to files and grep them. Build one contact sheet and read it
   once: a full-HD screenshot is about 2,700 tokens, and every later call re-reads it. Delegate
   verbose reads to a row 13 agent.
4. **Fresh agent per round.** After a rate limit, or for a fix round, start a new agent from the
   branch with a short summary. Never resume a bloated agent.
5. **Parallelism has a price.** A multi-agent fan-out costs about 15× a chat. Keep within the
   account's parallel cap in Layer 3.
6. **Report the cost.** Every unit report states approximate tokens, the model, the account, the
   effort and the rounds used. Stop a unit at about 40M tokens or 2 hours without something to show,
   and tell the founder.

## 6. Procedures

**Provider added** (a new subscription or API key, or a disabled provider turned on):

1. Add the account to Layer 3: models, limits, preference position and cap. Layer 1 does not change.
2. Place its models in Layer 2 using the rule in `placement.md` section 1. Use three sources:
   - public benchmarks, from the sources in [references/update-procedure.md](references/update-procedure.md);
   - a short placement run on the **Agents OS profile eval cases** (company-os);
   - the founder's review of a one-screen summary. **Defaults change only after the founder sees it.**
3. Until it is placed, the provider is used only as a labelled challenger in a measurement.

**Provider dropped**, for example a subscription ends:

- Update only Layer 3: remove the account or mark it ended, with the date.
- Keep its models in Layer 2, marked "not available", so that the placement history stays.
- Re-resolve `roster.md` section 3.
- Then check the next procedure.

**Losing a provider family:** when only one family remains, the rows that require a second family
lose their independent reviewer. These are rows 2 (irreversible calls), 3 and 4 (the critic), 5
(money and schema), 6, 7, 9 (the final diff) and 12. Replace that reviewer, in this order:

1. a different model line of the remaining vendor (another model name, not a version or size of the
   author's model), at the same tier or higher, with a fresh context and only the spec and the diff;
2. stronger deterministic checks: tests, property tests and the critic calibration set;
3. founder review of every money, schema or security diff.

Same-family reviewers share blind spots, so state this weaker coverage in every affected unit
report. Adding a provider from another family becomes a founder decision to raise. `roster.md`
section 4 spells out both of today's cases.

**New model shipped.** If `orchestrator_capabilities` shows a model id that Layer 2 does not list,
either as placed or as unplaced or superseded, the table is stale. The orchestrator flags this to
the founder and starts a placement. The new model is not a default until it is placed.

**Monthly refresh: not scheduled yet (founder, 2026-12-02).** This is a recorded future item, not an
active pipeline. Until it runs, an expired Layer 2 is handled like a new model: the orchestrator
flags the stale placement. When the refresh runs, one agent does the work:

- It runs at the `standard-reasoning` tier at `standard` effort, with a budget of about 10M tokens.
- It re-checks the sources named in `update-procedure.md` section 2 and `orchestrator_capabilities`.
- It opens a catalog PR with the diff and a short "what changed" summary: old and new tier per
  model, new or removed models, changed prices or defaults, and rows still provisional.
- **It never merges its own PR.** The founder sees the summary first.

## 7. Our measurements

Public benchmarks set the starting placement. Real units then test it.

- The comparisons are M1–M10 in [references/measurements.md](references/measurements.md).
- M1 has one observation, not a fair comparison: a fix unit at `standard-reasoning`.
- A result changes Layer 2, or a row's step-down, only through section 6, with the founder seeing the
  change. One run is an observation. Two agreeing runs on different units justify a change.

## 8. Signals you skipped this Skill

A brief with no model, account and effort line, or no capacity self-check. `extended` or `ceiling`
with no written reason. Builder and reviewer from one family when a second was available. A lead
running builders. A Monitor, heartbeat or sleep-poll. A `cheap-reading` agent writing to a repo. A
resumed, bloated agent after a rate limit. More heavy agents on one account than its cap. A
provider switched mid-unit after a limit. An unplaced model used by default. A model or vendor
name in this file. A cost quoted per token instead of per completed unit.
