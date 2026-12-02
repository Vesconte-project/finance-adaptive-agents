# Layer 2: model placement (snapshot 2026-12-02)

**Valid until 2027-01-02 or until a new model appears, whichever is first.** A new model is one
that `orchestrator_capabilities` lists by an id that this file does not mention. After that, the
placement is stale, and [SKILL.md](../SKILL.md) section 6 applies.

The numbers come from [evidence.md](evidence.md), fetched on 2026-12-01. Tags: [I] independent,
[L] public leaderboard, [V] vendor-reported, [P] preprint, [S] station data.

## 1. Placement rule

A **family** is a vendor's model lineage. Today these are Anthropic (Claude), OpenAI (GPT, used
through Codex) and xAI (Grok, disabled). A second-family reviewer must come from another lineage.

**Primary index.** Use the Artificial Analysis Intelligence Index at the effort we would run, which
is usually `deep`. Every effort level is listed there. Compare each model with the best row at the
same effort:

| Tier | Within … points of the best row |
| --- | --- |
| `frontier-reasoning` | 3 |
| `strong-reasoning` | 12 |
| `standard-reasoning` | 25 |
| `cheap-reading` | more than 25 |

**Agentic coding check.** Use the AA Coding Agent Index, or Terminal-Bench 4.1, at the nearest
measured effort:

- A model more than 3 points behind the best agentic row is not `frontier-reasoning`.
- A model more than 12 points behind does not have the `code` trait at `strong-reasoning`.

**Missing primary row.** Place the model one tier below what the secondary sources suggest, at
confidence P.

**Traits without an independent benchmark.** These are `vision-judgement`, `concise-writing` and
`long-horizon`. Use vendor numbers and station data, at confidence P. A measurement settles each
one.

**Confidence:**

- **H**: two independent sources agree.
- **M**: one independent source, or consistent vendor evidence.
- **P**: provisional.

The bands are calibrated on this snapshot. Revisit them if a whole generation moves.

## 2. Placement table

Index points are at `deep` (today `high`) unless stated otherwise. CAI is the Coding Agent Index;
$ is the average API cost per CAI task.

| Model (family) | Tier | Traits | Key evidence | Cost per task | Conf. |
| --- | --- | --- | --- | --- | --- |
| Claude Fable 5.2 (Anthropic) | `frontier-reasoning` | `code`, `tool-use`; `long-horizon` (P), `quantitative-analysis` (P), `vision-judgement` (P) | AA 62, the best row, equal to `extended`. CAI 58.2, the best `high` row. TB max 65.8% [I][L]. OSWorld 89.3 [V] | $7.51 | H |
| Claude Opus 5.5 (Anthropic) | `strong-reasoning` | `code`, `tool-use`; `long-horizon` (P), `quantitative-analysis` (P), `vision-judgement` (P), `concise-writing` (P) | AA 52 (xhigh 58). CAI max 58.2, with no `high` row. TB max 65.8% [I][L]. OSWorld 81.8, Chartography 64.4 [V] | $12.61 at max | H |
| Claude Sonnet 5.5 (Anthropic) | `standard-reasoning` | `code`, `tool-use`, `concise-writing` (P) | AA 41, below Opus `medium` 48. CAI only at max: 56.3, with 26M tokens per task. FrontierCode 1.1: 46.2 against Opus's 54.4 [V]. "Strongest at well-scoped tasks" [V]. M1 tests it on fix rounds | $11.40 at max | M |
| Claude Haiku 5.5 (Anthropic) | `cheap-reading` | — | AA 30. CAI max 29.6 [I] | $2.25 at max | H |
| GPT-6.2 Astra (OpenAI) | `strong-reasoning` (not frontier for agentic coding) | `code`, `tool-use`; `quantitative-analysis` (P), `vision-judgement` (P) | AA 60, but CAI 52.3 against Fable 58.2. TB max 62.1% against 65.8% [I][L]. See section 3 | $2.37 | M |
| GPT-6.2 Sol (OpenAI) | `strong-reasoning`, lower band; best value | `code`, `tool-use`; `quantitative-analysis` (P) | AA 55, CAI 47.5, TB max 61.5% [I][L]. Design Arena 1462, tied first [I] | $0.76 | M |
| GPT-6.1 Terra (OpenAI) | `standard-reasoning` | `code`; `vision-judgement` (P, vendor claim only) | No AA row. CAI max 48.6, TB max 53.3% [I][L]. OpenAI: "interpret charts and screenshots" [V] | $1.53 at max | P |
| GPT-6 Luna (OpenAI) | `cheap-reading` | — | AA 21. CAI max 25.9 [I] | $0.19 at max | H |

**Within a tier, for agentic coding quality:** Fable > Opus > Astra > Sol. **For cost per task:**
Sol < Astra < Fable < Opus at max. Opus has no CAI row at `high`, and M10 is meant to fill that gap.

**Quantitative analysis.** No independent finance or statistics benchmark lists these models
([evidence.md](evidence.md) section 3). The trait is placed at P from the general index, which
includes maths and reasoning evals, for every model at `strong-reasoning` or above. The only
quant-specific independent result is one small-N preprint (section 3 below), where Opus 5.5 trails
Astra and Sol and Fable is not tested. So a Claude pick for rows 5 and 12 meets the trait only
provisionally: those rows keep their second-family methodology review, and M7 plus a quant arm
settle it.

**Vision on Codex.** No Codex model has `vision-judgement` above P today. A Codex critic therefore
runs only as the second family, on a Claude build, and M3 calibrates it. A trait marked (P) counts
as met, but the brief names it as provisional.

## 3. GPT-6.2 Astra, honestly

The founder doubts Astra. The report's own numbers support that doubt for our main work, agentic
coding, even though Astra scores high on the general index (AA 60 against Fable's 62):

- **Coding Agent Index at high:** Astra 52.3. Fable high 58.2, Opus max 58.2, Sol high 47.5 [I].
- **Terminal-Bench 4.1 at max:** Astra 62.1%, Opus 65.8% [L].
- **GDPval-AA:** GPT-6 Astra 1542, Opus 1846 [V]. This is the older GPT-6 Astra, as quoted in
  Anthropic's table.
- **ML debugging:** Astra's lead comes from one small-N preprint (42 problems, one lab, short time
  limit). The direction is plausible, but the size of the lead is not established [P].

**Conclusion:** Astra is competent, not top tier, for our agentic coding. It is useful as the
second-family reviewer on Claude-authored work, and as the fallback strong model when Claude has no
quota. It is not the default for any row while Claude is available. It costs about a third of
Fable `high` per coding task.

## 4. Effort names per provider

| Relative | Claude (`claudeAgent`) | Codex accounts (cf, ls, sbx) | Grok Build |
| --- | --- | --- | --- |
| `light` | `low` | `low` | No effort option is exposed |
| `standard` | `medium` | `medium` | — |
| `deep` | `high` | `high` | — |
| `extended` | `xhigh` | `xhigh` | — |
| `ceiling` | `max` (founder only) | `max` (founder only) | — |
| Outside the ladder, founder only | `ultrathink`, `ultracode`, `fastMode` | `ultra` (subagent fan-out), `serviceTier: priority` | — |

**Surface defaults** on 2026-12-02 vary per account and model, which is why the model and effort
are always passed explicitly:

- **Claude:** Opus `medium`, Sonnet `high`, Fable `medium`, Haiku `medium`.
- **Codex:** GPT-6.2 Sol `low` on cf and `medium` on ls; GPT-6.2 Astra `low`; GPT-6.1 Terra `low`;
  GPT-6 Luna `medium`.

**Per-model effort pins** (they override SKILL.md section 4 for that model):

- **Fable 5.2:** use `high`; never `xhigh` or `max` unless the founder approves a measured
  experiment. Independent data shows `xhigh` adds about 0–1 index points for 1.6–2× the cost and
  time ([evidence.md](evidence.md) section 2.6). This pin is specific to Fable: Opus 5.5 and Sonnet
  5.5 gain more from `xhigh` on the general index, and their `extended` use stays under SKILL.md
  section 4.

**Vendor effort guidance** is in [evidence.md](evidence.md) section 4. In short: start at `high`, or
`medium` for well-specified work; use `xhigh` only for long, measured gains; `max` is for measuring
the ceiling. At this snapshot Fable 5.2 at `max` scored below `high` on the Coding Agent Index
(55.7 against 58.2); Astra and Sol score higher at `max` than at `high`, so that finding is not
general.

## 5. Listed but not placed

| Model id | Why not placed | Use |
| --- | --- | --- |
| `gpt-6-astra`, `gpt-6-sol`, `gpt-6.1-sol`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-5.6-luna` | Superseded by the 6.2 / 6.1 / 6 rows above | Never by default |
| The 10 older Claude models omitted from `orchestrator_capabilities` | Superseded | Never by default |
| `grok-build` (Grok, disabled) | No placement run yet; the provider is disabled | Only after the "Provider added" procedure |
| Cursor, OpenCode, Antigravity, fx, Kiro, Muse Code, Pi | Disabled; no models, or only a default id | Only after the "Provider added" procedure |
