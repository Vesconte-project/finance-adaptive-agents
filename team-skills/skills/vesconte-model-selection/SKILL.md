---
name: vesconte-model-selection
description: Use when choosing or changing the model, provider and effort level for a Vesconte agent or delegate, or when a new model ships and the choice must be updated. Gives a benchmark-based decision table from task type (orchestration, frontend build, visual critic, backend/data/finance code, code and security review, mechanical fixes and CI, long-horizon autonomous work, research, UX copy, quant/ML research, cheap reads) to a default among Claude (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5) and Codex (GPT-6.2 Astra and Sol, 6.1 Terra, 6 Luna), when xhigh is justified and must carry a written reason, when to step down, cost and context rules, the station's own measurements, and the procedure to place a new model. Not for prompt wording, and it grants no spending, account or merge authority.
---

# Choose the model, provider and effort

The decision this Skill changes: **pick the cheapest model and effort that clears the unit's
check, and pay more only for a stated reason.** Cost per completed unit decides, not price per
token and not the vendor's top benchmark number. The founder's rule (2026-12-01): start from public
evaluations, not from our own trials, then measure on real units. Evidence with sources and dates:
[references/evidence.md](references/evidence.md) and [references/sources.md](references/sources.md).
Our own comparisons: [references/measurements.md](references/measurements.md). Last reviewed:
**2026-12-01**; if this is more than 90 days old or a new model is listed by
`orchestrator_capabilities`, run section 6 first.

This Skill grants nothing. Spending, provider accounts, merging and deploying follow the founder's
standing authorization and the station workflow. **Never switch a tier silently:** when you pick a
different model or effort than the table says, say so and why in the brief and the report.

## 1. Decision table

"Codex" is the station's ChatGPT accounts (cf, then ls) used through T3; "Claude" is `claudeAgent`.
Station order (founder, 28–30/11): Codex while it has tokens; when it reports a usage limit or out
of credits, use the Claude column for new and retried work and do not retry Codex that day. The
order is a budget rule, not a quality claim. Bold marks the pick with the strongest evidence when you
may choose either provider. Effort is `high` unless the row says otherwise.
Confidence: **H** two independent sources agree; **M** one independent or consistent vendor
evidence; **P** provisional, vendor numbers or station experience only, and a measurement in
section 5 will settle it.

| # | Task | Codex has tokens | Claude (Codex out) | Step up, reason required | Step down or avoid | Conf. |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Orchestrator: briefs, splitting units, integration, talking to the founder | Astra 6.2 medium | **Opus 5.5 high** (medium while only dispatching or waiting) | Fable 5.2 high for one hard decision turn | No lead that runs builders in its own process; not Sonnet or Haiku | P |
| 2 | One-off hard call: architecture, correctness proof, bug two attempts failed | Astra 6.2 high (xhigh only measured) | **Fable 5.2 high** | none above this; never `max` | Do not keep the session; hand the result to a cheaper agent | M |
| 3 | Frontend build, one page or unit | **Sol 6.2 high** | Opus 5.5 high | Astra 6.2 high or Fable high when the critic found the same structural miss twice | Sonnet 5.5 high is being measured (M1); not Haiku, Luna or Terra | P |
| 4 | Visual critic: screenshots, contact sheet, fresh per round, on the exact SHA | Astra 6.2 high, only when the builder was Claude | **Opus 5.5 high**, the usual case: the builder is Codex | Fable 5.2 high for the integration critic only | Other family than the builder; Sonnet or Terra only after M3 | P |
| 5 | Backend, data pipelines, SQL, finance logic with tests | **Sol 6.2 high**; Astra 6.2 high when money, schema or several services are involved | Opus 5.5 high; Sonnet 5.5 high only for a well-scoped unit | Fable 5.2 high after one failed fresh attempt | Sol medium for scripted edits; not Haiku or Luna | M |
| 6 | Code review (correctness) | Astra 6.2 high on Claude-authored code | **Opus 5.5 high** on Codex-authored code | Second family for finance or schema diffs | Sol medium for a first triage; never the author's own family alone | M |
| 7 | Security review | Astra 6.2 high, second pass | **Opus 5.5 high**, first pass; union of both, each finding reproduced | Fable 5.2 high for a whole-repo audit, founder aware of the cost | Not Haiku or Luna; see cyber fallback in section 2 | P |
| 8 | Mechanical: fix rounds, CI, PR, publish, captures | **Sol 6.2 medium** | Sonnet 5.5 medium | Raise one level only if the check shows a skipped step | Sol low for pure renames; never Haiku or Luna for writes | M |
| 9 | Long-horizon autonomous work (over 1 h) | Astra 6.2 high | **Opus 5.5 high** | Fable 5.2 high when Opus failed twice; xhigh only per section 3 | Stop at about 40M tokens or 2 h without a deliverable | M |
| 10 | Research: read many sources, compare, extract | Sol 6.2 medium; Luna for lookups | **Sonnet 5.5 medium**; Haiku 5.5 medium for lookups; synthesis on Opus 5.5 high | Fable 5.2 high for open-ended synthesis | Fan-out of several agents costs about 15× a chat: only when the answer is worth it | M |
| 11 | UX copy and microcopy under word budgets | Astra 6.2 low | **Opus 5.5 medium** | none; the copy lint and critic decide | Sonnet 5.5 medium; not Luna | P |
| 12 | Quant and ML research, data debugging | **Astra 6.2 high** | Fable 5.2 high; Opus 5.5 high | More wall-clock time before more effort | Not Sonnet or Haiku; seeds and scripts committed | M |
| 13 | Cheap high-volume reads: logs, grep summaries, classification, compaction | **Luna 6 medium** | Haiku 5.5 medium | none | Read-only, bounded output; never a decision or a write | M |

Per-token prices ($ input/output per million): Fable 5.2 8/40, Opus 5.5 4/20, Sonnet 5.5 2/10,
Haiku 5.5 0.10/0.50, Astra 6.2 8/40, Sol 6.2 2/10, Terra 6.1 1/5, Luna 6 0.10/0.50. On the
independent coding sets Sol and Astra finish a task for a tenth to a sixth of the cost of the best
Claude row (evidence section 2); on Design Arena the top four builders are within noise.

## 2. Why these defaults, in one screen

- **Quality ceiling is Fable 5.2, value is Opus 5.5 or Sol 6.2.** Artificial Analysis: Fable
  `high` 62 equals `xhigh` 62 at 61% of the time; Opus `medium` 48, `high` 52, `xhigh` 58;
  Astra `high` 60; Sol `high` 55. Coding-agent index with real cost per task: Fable `high` 58.2
  at $7.51 matches Opus `max` 58.2 at $12.61; Sol `high` 47.5 at $0.76; Astra `high` 52.3 at $2.37.
- **Sonnet 5.5 `high` is a real step down** on the general index (41, below Opus `medium` 48). The
  vendor says it matches Opus on benchmarks at `max` and is strongest on well-scoped work, so use
  it where the unit is well specified and measure it (M1).
- **Haiku 5.5 and Luna are for reading.** Coding-agent index 29.6 and 25.9; Anthropic says Haiku
  skips searches and checks at `low` in long prompts.
- **Different family reviews.** One review pass by a single model misses defects that independent
  families find (single preprint, models unnamed); the builder is never its own critic. Use the
  other provider where the table has one.
- **Security.** Claude's cyber safeguards can hand a task to an older Claude model; Artificial
  Analysis logged about 10% such fallbacks on one eval. Treat a review that looks shallow as
  possibly a fallback, ask for the model used, and require a reproduction for every finding
  (independent papers show high false-positive rates for LLM detectors).
- **Benchmarks that do not match our work** (frontend, visual critique, orchestration, SQL and
  finance, copy): [references/evidence.md](references/evidence.md) section 3 lists each gap. Rows
  marked P rest on vendor numbers or station experience.

## 3. Effort: default, escalate, step down

- **Default `high`; `medium` for mechanical work, scripted edits and reading.** Vendor docs agree:
  Fable and Opus "start with high" or the model default; Sonnet "medium for well-specified tasks";
  Haiku "medium"; Codex "Sol at medium". Founder default: `high`; `medium` for mechanical work.
  Defaults differ by surface (Opus 5.5 API `medium`, Sonnet 5.5 `high`; T3 Codex 6.2 Astra defaults to
  `low`, Sol to `low` on cf and `medium` on ls): **write the model and effort in every delegate brief and
  pass them explicitly in `delegate_task`.**
- **`xhigh` only when all of these hold, written in the brief:** (a) the task is hard and long
  (Anthropic: over 30 minutes, token budgets in the millions) or a one-off hard decision; (b) a
  fresh attempt at `high` already failed the unit's check, or a measurement shows a gain; (c) a
  test, critic or reproduction will verify the result, so the extra tokens buy checked work;
  (d) a token budget and a stop condition are named; (e) it is one agent, never a batch (12
  `xhigh` agents used 1.19B tokens on 2026-12-01 without a clearly better verdict). Brief line:
  `effort: xhigh because <reason>; budget <N>M tokens; stop if <condition>`.
- **Never `max`, Codex `ultra`, `ultracode`, `ultrathink` or fast mode** unless the founder asks.
  Fable 5.2 `max` scored below Fable `high` on the coding index at 5.9× the cost; Codex `ultra`
  spawns subagents; fast mode is 2× the price.
- **Raise effort or raise the model?** Anthropic: if the agent skipped a file, a test or half a
  refactor, raise effort; if it had all context, tried, and was wrong, raise the model. Lower
  effort is not always cheaper per task (Fable `low` $2.49 against `medium` $2.89).
- **Step down** after two consecutive units at a level pass the critic or tests in round 1 with
  only minor findings and under half the token budget: try one level lower (or the cheaper model)
  on the next unit and record it in section 5. Step back up on the first skipped check.
- **Time beats effort for research problems.** On ML debugging, more wall-clock time moved results
  far more than effort did; give the agent time and a checkpointed budget before raising effort.

## 4. Cost and context rules

Cost per task is roughly context size × number of calls × cache-read price, plus output. Station
measurement 2026-12-01: 1.19B context tokens in 12 `xhigh` sessions (about 99M each), 0.72B in 45
`high` sessions (about 16M each), one lead with 1,495 calls at about 384k context.

1. **One agent per unit.** No lead that runs builders as subagents in its own process. The
   orchestrator launches each unit directly with its own model and effort line in the brief.
2. **No polling.** No Monitor loops, heartbeats or sleep-checks: each wake-up re-sends the whole
   context. One blocking wait (`ci wait`, `t3_background_wait`) or end the turn. Stop background
   commands you do not need; idle check-ins also resend the full context.
3. **Keep context small.** Logs to files and grep; never cat them. Build one contact sheet and
   read it once (a 1920×1080 screenshot is about 2,700 tokens, re-read on every later call). Read
   only the file ranges you need. Delegate verbose reads to a cheap read-only agent (row 13).
4. **Fresh agent per round.** After a rate limit or for a fix round, start a new agent from the
   branch with a short summary; never resume a bloated one. `/clear` is free; compaction is a large
   request.
5. **Parallelism has a price.** Several agents resend their own contexts; a multi-agent fan-out
   costs about 15× a chat. Fan out only when units are independent and the value justifies it.
6. **Report cost.** Every unit report states approximate tokens (calls and typical context), the
   model, effort and rounds used. Stop a unit at about 40M tokens or 2 hours without something to
   show, and tell the founder.
7. **Set `max_tokens` generously at `xhigh`** and use the prompt, not effort, to control reply
   length (Anthropic: effort barely changes reply length).

## 5. Our measurements

Public benchmarks set the starting table; each row below is a comparison to run on a real unit and
write into [references/measurements.md](references/measurements.md) (date, unit, models and
efforts, calls and context, tokens, rounds, critic verdict, cost). A result changes the table only
through section 6 and with the founder seeing the change. One run is an observation, not a rule;
two agreeing runs on different units justify a change.

| ID | Comparison | Metric | Status |
| --- | --- | --- | --- |
| M1 | Frontend fix unit, Sonnet 5.5 high against Opus 5.5 high (listing-states round-3 fix) | fresh critic verdict, rounds, tokens | **running**; prediction recorded in the log |
| M2 | Frontend build of one page: Sol 6.2 high against Opus 5.5 high, same brief, critic from the other family | critic findings, founder verdict, tokens | to run |
| M3 | Visual critic on one SHA: Opus 5.5 high against Sonnet 5.5 high, Astra 6.2 high and Terra 6.1 medium, against the calibration set | agreement with recorded founder verdicts, false alarms | to run |
| M4 | Code review: Opus 5.5 high against Astra 6.2 high on the same diff with known defects | defects found, false positives | to run |
| M5 | Mechanical fix round: Sol 6.2 medium against Sonnet 5.5 medium against Haiku 5.5 medium | pass on first CI run, tokens | to run |
| M6 | One declared hard unit at `high` against `xhigh` | critic verdict, tokens | to run, only with a stated reason |
| M7 | Backend unit: Sol 6.2 high against Astra 6.2 high on finance-data-ops | tests, review findings, tokens | to run |
| M8 | Copy pass: Opus 5.5 medium against Sonnet 5.5 medium against Astra 6.2 low | lint pass, founder acceptance | to run |
| M9 | Cheap read: Luna 6 medium against Haiku 5.5 medium on log triage with planted facts | facts recovered, tokens | to run |
| M10 | Opus 5.5 medium against Fable 5.2 high against Astra 6.2 high on one coding unit (no public Opus row below max) | tokens, rounds | to run |

## 6. Updating this skill

Trigger: a model appears in `orchestrator_capabilities` or a vendor release, a price or default
effort changes, a row's measurement finishes, or the last-reviewed date is over 90 days old.
Fetch recipes and the exact pages: [references/update-procedure.md](references/update-procedure.md).

1. **Vendor facts first** (price, context, default and recommended effort, retirement): Anthropic
   models overview and effort pages; OpenAI model-selection page and the model's API page. Record
   them in the evidence file with the fetch date. Tag every figure vendor-reported.
2. **Independent evidence in this order:** Artificial Analysis model page (index by effort,
   minutes) and Coding Agent Index (cost per task by agent and effort); Terminal-Bench leaderboard;
   Design Arena; Epoch Capabilities Index; then the task-specific sources in the update procedure.
   Skip any board that says it is no longer updated or lists only older models; note that.
3. **Compare like with like:** same effort, same harness, and cost per task, not per token. Note
   when the vendor's number is at `max` and ours would run at `high`.
4. **Place the model.** It replaces a default only if on at least two independent sources it is at
   least as good as the current default at lower or equal cost per task, or clearly better at a
   cost the founder accepts. Otherwise it enters as a challenger in section 5. A cheaper tier of
   an existing model line is judged on the same rule against the current row.
5. **Edit:** table, section 2 numbers, evidence file, sources, the last-reviewed date, and add a
   dated line to the change log in the evidence file. Keep the table at or under 15 rows.
6. **Founder sees the change.** The PR description carries a change summary (old default, new
   default, evidence, expected cost effect, rows still provisional). Do not merge a table change
   without the founder having seen it; never switch a running unit's model silently.
7. **Check the tests:** the catalog tests assert the skill's structure; run them (isolated HOME).

## 7. Signals you skipped this Skill

A brief with no model and effort line; `xhigh` or `max` with no written reason; the same family as
builder and reviewer; a lead agent running builders; a Monitor, heartbeat or sleep-poll; a Haiku or
Luna agent writing to a repository; a resumed agent with a huge context after a rate limit; a unit
past 40M tokens or 2 hours with nothing shown; a new model used by default before section 6; a
cost figure quoted per token instead of per completed unit.
