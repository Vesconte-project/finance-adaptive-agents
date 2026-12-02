# Evidence (2026-12-01)

Compact tables behind the Layer 2 placement ([placement.md](placement.md)); vendor statements that
route are in section 4.
Tags: **[V]** vendor-reported, **[I]** independent,
**[L]** public leaderboard, submitter not verified, **[S]** station data. Every number is as fetched
on 2026-12-01; re-fetch before reuse (see [update-procedure.md](update-procedure.md)).

## 1. Availability and prices

Which accounts and models the station has, and the preference order, are in
[roster.md](roster.md); placement into tiers is in [placement.md](placement.md). This file keeps the
numbers behind them.

Prices per million tokens (input / output; cache read):

| Model | Input / output | Cache read | Source |
| --- | --- | --- | --- |
| Claude Fable 5.2 | $8 / $40 | $0.20 | [V] platform.claude.com/docs/en/models/overview |
| Claude Opus 5.5 | $4 / $20 | $0.20 | same |
| Claude Sonnet 5.5 | $2 / $10 | $0.10 | same |
| Claude Haiku 5.5 | $0.10 / $0.50 up to 100k prompt, $0.50 / $2.50 above | $0.01 / $0.05 | same |
| GPT-6.2 Astra | $8 / $40 | $0.40 | [V] developers.openai.com/api/docs/models/gpt-6.2-astra.md |
| GPT-6.2 Sol | $2 / $10 | $0.10 | …/gpt-6.2-sol.md |
| GPT-6.1 Terra | $1 / $5 | $0.05 | …/gpt-6.1-terra.md |
| GPT-6 Luna | $0.10 / $0.50 | $0.01 | …/gpt-6-luna.md |

Per-token price is not cost per task (section 2.2): the cheapest-per-token model is often not the
cheapest per finished unit, and the dearest is not always the dearest.

## 2.1 Artificial Analysis Intelligence Index v5.0.2, by effort [I]
https://artificialanalysis.ai/leaderboards/models and `/models/<slug>` pages, fetched 2026-12-01.
Index score / minutes per index task. (Index = AA-Briefcase, AutomationBench, Terminal-Bench 4.1,
FrontierCode-AA 2.0, AA-Omniscience, GDP.pdf, HLE-Diamond, CritPt, Terminal-Bench-Science.)

| Model | max | xhigh | high | medium | low |
| --- | --- | --- | --- | --- | --- |
| Fable 5.2 | 65 / 41.7 | 62 / 24.9 | 62 / 15.2 | 56 / 6.7 | 54 / 5.6 |
| Opus 5.5 | 59 / 25.2 | 58 / 16.1 | 52 / 9.7 | 48 / 7.2 | 35 / 3.1 |
| Sonnet 5.5 | 55 / 31.6 | 50 / 14.4 | 41 / 7.4 | 31 / 3.8 | 26 / 2.6 |
| Haiku 5.5 | 37 / 15.3 | 35 / 10.1 | 30 / 6.8 | 25 / 4.2 | 19 / 2.3 |
| GPT-6.2 Astra | 62 / 17.3 | 62 / 9.6 | 60 / 7.5 | 57 / 5.6 | 46 / 2.3 |
| GPT-6.2 Sol | 57 / 10.7 | 56 / 6.5 | 55 / 5.7 | 52 / 3.7 | 41 / 1.7 |
| GPT-6 Luna | 28 / 9.1 | 23 / 5.9 | 21 / 4.6 | 18 / 2.8 | 10 / 0.5 |

Cost to run the index at max effort: Fable 5.2 $26.54, Opus 5.5 $10.04, Sonnet 5.5 $10.02,
Haiku 5.5 $0.41, Astra $4.00, Sol $1.01, Luna $0.15. Output tokens for the index: Opus 5.5 218M,
Haiku 5.5 298M, Astra 65.8M, Sol 60.9M: the Claude models are far more verbose per task.

Readings: (a) Fable 5.2 `high` = `xhigh` (62) at 61% of the time; only `max` adds 3 points for 2.7×
the time of `high`. (b) Opus 5.5 gains +6 from high to xhigh; Sonnet 5.5 gains +9; so the "xhigh is not worth
it" finding is model-specific, not universal. (c) Sonnet 5.5 at `high` (41) sits below Opus 5.5 at
`medium` (48) and below Sol at `medium` (52): on general reasoning the Sonnet step-down is a real
step down, not a free one. (d) Astra `high` (60) ≈ Fable `high` (62) at about half the time.

## 2.2 Artificial Analysis Coding Agent Index v2.1: real harness, cost per task [I]
https://artificialanalysis.ai/agents/coding — data embedded in the page, materialised 2026-12-01.
Composite of FrontierCode-AA 2.0, Terminal-Bench 4.1, SWE-Atlas-QnA-AA; agents run in their own
harness (Claude Code, Codex). Cost = average pay-per-token API cost per task.

| Agent · model · effort | Index | $/task | wall min | tokens (M) |
| --- | --- | --- | --- | --- |
| Claude Code · Fable 5.2 xhigh | 58.5 | 15.47 | 53 | 9.8 |
| Claude Code · Fable 5.2 high | 58.2 | 7.51 | 31 | 5.1 |
| Claude Code · Opus 5.5 max | 58.2 | 12.61 | 65 | 15.9 |
| Claude Code · Sonnet 5.5 max | 56.3 | 11.40 | 87 | 26.4 |
| Claude Code · Fable 5.2 max | 55.7 | 44.22 | 129 | 24.0 |
| Claude Code · Fable 5.2 medium | 53.0 | 2.89 | 15 | 1.9 |
| Claude Code · Fable 5.2 low | 48.0 | 2.49 | 13 | 1.6 |
| Claude Code · Haiku 5.5 max | 29.6 | 2.25 | 77 | 12.4 |
| Codex · Astra 6.2 max / xhigh / high / medium | 53.5 / 53.1 / 52.3 / 49.1 | 5.12 / 3.20 / 2.37 / 1.20 | 25 / 17 / 16 / 12 | 4.7 / 3.1 / 2.3 / 1.0 |
| Codex · Sol 6.2 max / xhigh / high / medium / low | 48.6 / 49.8 / 47.5 / 45.4 / 37.2 | 1.22 / 0.90 / 0.76 / 0.57 / 0.33 | 18 / 13 / 11 / 8 / 7 | 4.3 / 3.3 / 3.0 / 2.3 / 1.3 |
| Codex · Terra 6.1 max | 48.6 | 1.53 | 28 | 14.4 |
| Codex · Luna 6 max | 25.9 | 0.19 | 24 | 10.1 |
| Devin Fusion CLI · Opus 5.5 max + Luna high | 58.4 | 8.75 | 55 | 12.4 |

Readings: `max` is dominated (Fable max scores 2.5 below Fable high at 5.9× the cost). Fable high
buys Opus-max quality for 60% of the cost. Sol high costs $0.76 for 47.5; the top Claude rows cost
10–20× more for about +10 points. No Opus 5.5 row below `max` and no Sonnet row below `max` exists, so the
vendor claim "Opus at medium is competitive" is untested here. **Gap, recorded as a measurement.**
Fable low costs nearly as much as medium ($2.49 vs $2.89) for 5 points less: lower effort is not
always cheaper per task.

## 2.3 Terminal-Bench 4.1 public leaderboard [L]
https://www.tbench.ai/leaderboard (fetched 2026-12-01; 66 tasks; cost and tokens are run totals).

| Model (effort) · agent | Resolved | Tokens | Cost |
| --- | --- | --- | --- |
| Opus 5.5 (max) · Claude Code | 65.8% ±3.1 | 8.0B | $4.7k |
| Fable 5.2 (max) · Claude Code | 65.8% ±2.8 | 15.7B | $16.5k |
| Sonnet 5.5 (max) · Claude Code | 63.9% ±3.0 | 19.4B | $7.3k |
| GPT-6.2 Astra (max) · Codex | 62.1% ±2.3 | 1.1B | $1.4k |
| GPT-6.2 Sol (max) · Codex | 61.5% ±2.8 | 1.1B | $0.3k |
| GPT-6.1 Terra (max) · Codex | 53.3% ±3.1 | 8.5B | $0.9k |

Sol resolves 61.5% for $0.3k against Opus's 65.8% for $4.7k: 15× cheaper per run for a gap of about
1.5 standard errors. Same pattern as 2.2.

## 2.4 Design Arena (human preference, one-shot website generation) [I]
https://www.designarena.ai/leaderboard/code — data embedded in the page, 2026-12-01, `allcategories`.
Bradley–Terry Elo; `avgCostUsd` and generation time per build.

| Model | Elo | battles | $ / build | seconds |
| --- | --- | --- | --- | --- |
| GPT-6.2 Sol | 1462 | 2,026 | 0.19 | 246 |
| Claude Fable 5.2 | 1460 | 2,848 | 3.51 | 703 |
| GPT-6.2 Astra | 1455 | 2,497 | 0.88 | 360 |
| Claude Opus 5.5 | 1444 | 10,732 | 0.68 | 352 |
| Claude Sonnet 5.5 | 1417 | 8,220 | 0.46 | 364 |
| GPT-6.1 Terra | 1352 | 7,746 | 0.06 | 129 |
| Claude Haiku 5.5 | 1336 | 11,851 | 0.02 | 165 |
| GPT-6 Luna | 1311 | 9,708 | 0.01 | 92 |

A 20-point Elo gap is a 53% preference rate: the top four are within noise of each other; Sonnet
5.5 is 27 behind Opus; the small models are clearly lower. The cost column favours Sol by 3.6×
over Opus and 18× over Fable. **Does not match our task**: one-shot HTML from a prompt, no design
system, no repo, no screenshots read back, no critic loop.
Secondary aggregator (BenchLM, 2026-11-27, "carried from an upstream page"): website board has
Meta Muse Wonder 1427, Fable 5.2 1404, Opus 5.5 1376, Sonnet 5.5 1359, Haiku 1304; the ordering
Fable > Opus > Sonnet > Haiku agrees with the primary data. LMArena WebDev could not be fetched
(HTTP 403 to scripts); search snippets (October) put Opus 5.5 (max) first at about 1807, GPT-6 Astra
second; not verified.

## 2.5 Quant / ML debugging: "Bench the Weights" [I, preprint]
arXiv 2611.37936, https://arxiv.org/html/2611.37936 (2026-11): 19 models fixing injected bugs in
neural networks, 42 problems, 25 minutes. GPT-6.2 Astra recovers 80% of lost performance and solves
30–31 of 42, "about twice as many as the second-best model"; the next six models land between 28%
and 38%. Time is the lever: Gemini 4 Neon goes from 25% to 83% with two hours instead of 25 minutes,
"whereas reasoning effort and the harness have no consistent effect". In the effort table (9
problems, 2 trials) Sol 6.2 gets 49/35/46/50% at low/medium/high/xhigh, Opus 5.5 28/23/29/27%,
Sonnet 5.5 12/12/20/24%. Small N, one lab; direction is clear, magnitudes are not.

## 2.6 Fable 5.2: `high` against `xhigh` (fetched 2026-12-02)

| Measure | `high` | `xhigh` | Source |
| --- | --- | --- | --- |
| AA Intelligence Index v5.0.2 | 62 | 62 | [I] artificialanalysis.ai/models (section 2.1) |
| AA Coding Agent Index v2.1 | 58.2 | 58.5 | [I] artificialanalysis.ai/agents/coding |
| FrontierCode 2.0 | 45.3% | 49.1% | [V] vendor chart via a secondary summary |
| Coding Agent Index cost, time, tokens per task | $7.51, 31 min, 5.1M | $15.47, 53 min, 9.8M | [I] |

Anthropic's effort page: `xhigh` "raised scores slightly on internal coding evaluations and used
many more tokens"; above `high`, "gains are uneven and task-dependent". "Bench the Weights" found
effort had no consistent effect on ML debugging (section 2.5; Fable not tested). Station data
[S]: on 2026-11-30/12-01, 12 Opus `xhigh` sessions used about 99M context tokens each against about
16M for 45 `high` sessions, without clearly better critic verdicts (not controlled; not Fable).
Conclusion: about 0–1 index points for 1.6–2.1× cost and 1.5–1.7× time. A proposed experiment, if
the founder wants one: rerun five past units where `high` fell short at `xhigh`, same brief and
critic (about 5 × 15M tokens).

## 3. Where benchmarks do not match our tasks

| Task | Why the public numbers mislead | What was used instead |
| --- | --- | --- |
| Frontend building | Design Arena is one-shot HTML with no design system, repo, Playwright or critic loop | Elo ties as "no quality reason to pay more"; our three-round wave remains the only repo-level evidence → measurement M2 |
| Visual critique | No independent screenshot-judgement benchmark found; Chartography and OSWorld are vendor-reported and about charts and desktop control | Opus 5.5 default on vendor vision numbers; Sonnet/Terra step-down as measurement M3 |
| Orchestration | No benchmark measures coordinating agents; Terminal-Bench measures one agent | Station cost data plus vendor "daily driver" statement |
| Finance logic, SQL | No independent SQL or finance-code benchmark for these models found; GDPval-AA and AA-Briefcase are business-work proxies | Coding-agent index as proxy; independent review rule |
| Code review | Public code-review benchmarks (Martian, CR-Bench, GitHub ReviewBench, Qodo) do not list these models; vendor numbers are testimonials | Different-family rule; measure M4 |
| Security review | No independent model-level result; independent papers show high false positives; Claude safeguards can route cyber tasks to Opus 4.8 and AA logged about 10% fallbacks on one eval | Require a reproduction per finding; two families |
| UX copy | Writing leaderboards test long English prose; ours is short Portuguese/English UI copy under word budgets and a lint | Arena creative-writing (secondary report, October: Opus 5.5 first) as weak prior; the lint and critic decide |
| Long horizon | METR time-horizon page is "no longer actively updated" (September 2026); Scale's SWE-bench Pro and Aider leaderboards fetched here are stale (GPT-5 / Opus 4.x era); Epoch rates SWE-bench Pro as "Flawed" (30%+ broken tasks, search result) | Terminal-Bench 4.1 and AA Coding Agent Index are current |
| τ-bench, SWE-bench Verified, Aider polyglot | No current results for these models found (τ³ results are on taubench.com and not populated for them; Aider page lists GPT-5) | Not used |

## 4. Vendor statements that route (all [V], fetched 2026-12-01)

- Anthropic effort page (https://platform.claude.com/docs/en/build-with-claude/effort): Fable 5.2,
  "Start with `high`. Most of the gain in capability is already present at `high`, and above it,
  gains are uneven and depend on the task. Step up to `xhigh` for your hardest long-running coding
  and agentic work, where you've measured a gain. Step down to `medium` or `low` where your evals
  show quality holds. Reserve `max` for measuring the model's ceiling." Opus 5.5: default `medium`,
  sweep on your own evals. Sonnet 5.5: "start with `medium` for well-specified tasks and move to
  `high` for harder or longer ones; `xhigh` or `max` only where your evals show a quality gain".
  Haiku 5.5: "Start with `medium`"; at `low` in long agent prompts it "is more likely to skip a
  search, stop early, or skip a check". `xhigh` is for "long-running agentic and coding tasks (over
  30 minutes) with token budgets in the millions"; `low` for "subagents".
- Anthropic model overview: "start with Claude Opus 5.5 for most workloads. Use Claude Fable 5.2
  for demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.5 at
  higher effort still fall short." Fable 5.2 launch: Fable "best for the most ambitious,
  open-ended technical work"; "for most coding and knowledge tasks…start with Claude Opus 5.5".
- Claude Code article (https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code):
  use the default effort; "If Claude has all the pertinent context, clearly tried, and still got it
  wrong, that's a signal to pick a more capable model. If Claude got it wrong by skipping a file,
  not running the tests, or bailing on a refactor partway through, pick a higher effort level."
  Effort "shapes token consumption but doesn't limit it".
- Sonnet 5.5 launch: "Opus 5.5 remains clearly stronger at complex, open-ended work requiring
  sustained judgment"; Sonnet is "strongest at well-scoped everyday tasks, fixing bugs, and
  creating polished documents, slides, and spreadsheets". Haiku 5.5 launch: best for "narrowly
  scoped tasks…like compaction, summarization, or subagent work"; Sonnet and Opus "remain better
  choices for complex agentic coding".
- Vendor benchmark values worth keeping (Anthropic posts, effort as stated there): Terminal-Bench
  4.0 Opus 5.5 66.4 (xhigh), Sonnet 5.5 70.6 (max), Haiku 5.5 39.2; FrontierCode 1.1 Opus 54.4,
  Sonnet 46.2 (max); OSWorld 2.1 Fable 5.2 89.3, Opus 81.8, Sonnet 80.1, Haiku 72.4; Chartography
  Fable 66.4 (medium), Opus 64.4, Sonnet 61.6, Haiku 46.4; GDPval-AA Opus 1846, Sonnet 1844.
- OpenAI (https://learn.chatgpt.com/docs/model-selection, `/docs/models`): "For most API
  workflows, start with GPT-6.2 Sol at medium reasoning effort. Choose GPT-6.2 Astra for demanding
  engineering or analysis. Use GPT-6 Luna for small, repeatable tasks. Choose GPT-6.1 Terra to
  interpret visual information, such as charts and screenshots." "Most tasks do not need Max or
  Ultra." Ultra "uses subagents to handle separate parts of a complex task in parallel". Keep "the
  lightest setting that meets your quality bar" and revisit settings when a model ships.
- Costs: https://code.claude.com/docs/en/costs (each request resends the conversation; idle
  check-ins, scheduled tasks and subagents each add requests); agents use about 4× and multi-agent
  systems about 15× the tokens of chat (https://www.anthropic.com/engineering/multi-agent-research-system);
  a 1920×1080 screenshot is about 2,700 tokens on current Claude models
  (https://platform.claude.com/docs/en/build-with-claude/vision).

## 5. Change log

| Date | Change | Evidence | Founder saw it |
| --- | --- | --- | --- |
| 2026-12-01 | First version of the table | this file | on the PR that adds the Skill |
| 2026-12-02 | Restructured into three layers: provider-neutral capability table (SKILL.md), dated model placement (placement.md), provider roster and capacity self-check (roster.md); Claude first while it has quota; Astra placed `strong-reasoning`, not frontier; monthly refresh recorded, not scheduled | founder feedback 2026-12-01/02; sections 2.1–2.5 | on PR #31 |
