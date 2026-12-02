# Sources (fetched 2026-12-01; station rows to 2026-12-02)

Type: **V** vendor-reported, **I** independent, **L** public leaderboard (submitter not verified),
**S** station data, **P** preprint. A source that says it is no longer updated is listed under
"Checked and not used".

## Used

| Claim | Source | Type |
| --- | --- | --- |
| Prices, context, default effort, release dates for Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 | https://platform.claude.com/docs/en/models/overview and each model's `…/models/<id>/overview` | V |
| Effort levels and per-model recommendations; `xhigh` is for work over 30 minutes; start at `high`; sweep on your own evals | https://platform.claude.com/docs/en/build-with-claude/effort | V |
| Model and effort in Claude Code: defaults, "skipped a file means more effort, wrong with full context means a bigger model", Fable as specialist | https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code | V |
| Context resends, idle check-ins, subagent cost, smaller model for subagents | https://code.claude.com/docs/en/costs | V |
| Agents about 4× and multi-agent about 15× the tokens of chat; tokens explain 80% of BrowseComp variance | https://www.anthropic.com/engineering/multi-agent-research-system | V |
| Screenshot token cost (28×28 patches; about 2,700 tokens for 1920×1080) | https://platform.claude.com/docs/en/build-with-claude/vision | V |
| Opus 5.5 benchmarks and "default medium" claims (2026-09-22) | https://www.anthropic.com/claude-opus-5-5 | V |
| Sonnet 5.5 benchmarks, "well-scoped", "sharp eye for design" (2026-09-28) | https://www.anthropic.com/claude-sonnet-5-5 | V |
| Haiku 5.5 benchmarks and scope (2026-10-07) | https://www.anthropic.com/claude-haiku-5-5 | V |
| Fable 5.2 benchmarks, fast mode, "start with Opus 5.5" (2026-11-09) | https://www.anthropic.com/claude-fable-and-mythos-5-2 | V |
| OpenAI model roles and effort hints (Sol, Astra, Terra, Luna) | https://learn.chatgpt.com/docs/model-selection and https://learn.chatgpt.com/docs/models | V |
| Codex effort advice for GPT-6.2 | https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra | V |
| OpenAI prices and context | https://developers.openai.com/api/docs/models/gpt-6.2-astra.md (and `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna`) | V |
| Intelligence Index by effort, minutes per task, tokens per task | https://artificialanalysis.ai/models/<slug> and https://artificialanalysis.ai/leaderboards/models | I |
| Coding Agent Index: cost per task, wall time, steps and tokens by agent, model and effort | https://artificialanalysis.ai/agents/coding (data embedded in the page) | I |
| Terminal-Bench 4.1: resolution, tokens, cost by model and agent | https://www.tbench.ai/leaderboard | L |
| Human-preference Elo, cost and time per build for website generation | https://www.designarena.ai/leaderboard/code (data embedded in the page) | I |
| Same board, aggregated (ordering agrees) | https://benchlm.ai/benchmarks/designarenawebsite (2026-11-27) | secondary |
| ML debugging by model; time matters more than effort | https://arxiv.org/html/2611.37936 | P |
| Epoch Capabilities Index: Fable 5.2 record | https://epoch.ai/benchmarks | I |
| Single-family review misses defects found by several families | June 2026 single-author preprint reported in a search result (not read in full) | P |
| LLM vulnerability detectors have high false-discovery rates | https://arxiv.org/html/2604.13764 (RealVuln) and https://arxiv.org/html/2601.19239 | P |
| Separate, skeptical evaluator | https://www.anthropic.com/engineering/harness-design-long-running-apps | V |
| 12 `xhigh` and 45 `high` sessions, lead agent, polling, screenshots | the redesign thread 2026-11-30 → 2026-12-01 (thread 551b9be0); founder's memory note `delegate-effort-high-not-xhigh` | S |
| Claude first while it has quota, Codex when Claude is out or asked (replaces Codex-first of 28–30/11); high not xhigh by default; no Monitor | founder, 2026-11-28 → 2026-12-02 | S |
| Provider-neutral layers; plans are not stored, agents run a capacity self-check; monthly refresh not scheduled yet | founder, 2026-12-02 | S |
| Five parallel Claude agents hit the 5-hour limit together, three units failed | station, 2026-12-01 | S |
| Accounts, models, effort options and surface defaults | T3 `orchestrator_capabilities`, 2026-12-02 | S |
| Capability vocabulary (`model_requirements`, `acceptable_models`) | company-os `agents/profiles/README.md` at 72b1410 | S |

## Checked and not used

| Source | Why |
| --- | --- |
| https://metr.org/time-horizons/ | "no longer actively updated" (September 2026); no Fable 5.2, Opus 5.5 or GPT-6.2 |
| https://labs.scale.com/leaderboard/swe_bench_pro_public | snapshot from the GPT-5 / Opus 4 era; Epoch rates the benchmark "Flawed" (search result) |
| https://aider.chat/docs/leaderboards/ | lists GPT-5 era models only |
| https://taubench.com/ | no results for these models found |
| https://lmarena.ai/leaderboard/webdev and https://arena.ai/… | HTTP 403 to scripts; search snippets (October) not verified |
| Public code-review benchmarks (Martian, CR-Bench, ReviewBench, Qodo) | do not list these models |
| OpenAI's GPT-6.2 launch post | URL tried returned 404; OpenAI-reported numbers appear only inside Anthropic's tables |
| Third-party blogs on pricing and benchmarks | used only to find primary pages; they disagree with each other and with the vendor pages |

Limits: the evidence is three weeks to three months old for the Claude 5.5 models and two weeks for
GPT-6.2 and Fable 5.2. Leaderboards move. Most "independent" rows are about coding agents in
terminals; none measures our critic loop, our design system or our finance data.
