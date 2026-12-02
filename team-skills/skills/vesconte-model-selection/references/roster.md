# Layer 3: provider roster and capacity (2026-12-02)

This file changes when a subscription or account changes. It records which accounts exist, the
founder's preference order, the parallel caps and the limits we have observed.

It is **not a plan table.** Real capacity is checked at run time with the capacity self-check in
[SKILL.md](../SKILL.md) section 3: what is enabled, what has hit a limit and when it resets, and what
is already running. The founder decided on 2026-12-02 that agents reason from what they observe, not
from stored plan tiers.

## 1. Accounts

| Account | T3 provider instance | Models it gives (placed in Layer 2) | Known limits | Preference | Heavy-agent cap |
| --- | --- | --- | --- | --- | --- |
| Claude subscription | `claudeAgent` ("Claude") | Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5, plus 10 older models (omitted) | One shared 5-hour window and one weekly limit across all agents on the account, including the founder's own chats | 1 while it has quota | 3 |
| Codex cf | `codex_3912f50c-c019-4b85-898d-78fc26307d3c` ("ChatGPT - Francisco") | GPT-6.2 Sol and Astra, GPT-6.1 Terra, GPT-6 Luna, plus older ids | Usage limit or out-of-credit errors (seen 28–30/11). After one, do not retry the account until its reset | 2 | 3 |
| Codex ls | `codex` ("luis sub") | Same family as cf | As cf | 3 | 3 |
| Codex sbx | `codex_sbx` ("Codex (sbx)") | Same family; isolated implementer | Shares a ChatGPT account's limits | Opt-in only, when the founder or the task asks for the sandbox | Counts against that account's cap |
| Grok | `grok` (disabled) | `grok-build` (not placed) | Unknown | Not in use | — |
| Cursor, OpenCode, Antigravity, fx, Kiro, Muse Code, Pi | Disabled in T3 | None placed | Unknown | Not in use | — |

**Heavy agents.** A heavy agent is any builder, critic, reviewer, orchestrator or long-horizon
agent, or any `strong-reasoning` or `frontier-reasoning` model at `deep` effort or above. Keep **at
most 3 heavy agents per account at once.**

**Light agents.** These are `cheap-reading` agents, or `standard` effort agents with a short
context. Allow up to 2 more per account.

**Why the cap is 3.** On 2026-12-01, five parallel Claude agents hit the 5-hour limit together and
three units failed. That day the 5-hour limit was hit twice and the weekly budget jumped.

## 2. Preference order

**Founder, 2026-12-02:** "podes continuar tudo com o claude". Claude comes first while it has
quota. Codex is used only when Claude is out, or when the founder asks; cf comes before ls. This
replaces the Codex-first order of 28–30/11.

**Open question for the founder:** whether the second-family reviews that Layer 1 requires may use
Codex while Claude still has quota. These are rows 4, 6 and 7, and the required reviews in rows 2,
5, 9 and 12. The orchestrator asks.

Until the founder answers, those reviews run on Codex cf, because they are short and they are the
only independent check. Everything else stays on Claude.

## 3. Today's resolution

These picks combine Layer 1, Layer 2 and this roster. The effort shown is the provider's name for
the row's relative level.

| # | Task | Claude (first) | Second family or fallback (Codex cf, then ls) |
| --- | --- | --- | --- |
| 1 | Orchestrator | Opus 5.5 high; medium while dispatching | Fallback: GPT-6.2 Astra high |
| 2 | One-off hard call | Fable 5.2 high | Second opinion: GPT-6.2 Astra high (one tier lower; no frontier model on Codex today) |
| 3 | Frontend build | Opus 5.5 high; Sonnet 5.5 high for fix rounds only if M1 passes | Fallback: GPT-6.2 Sol high |
| 4 | Visual critic | Opus 5.5 high on Codex builds | GPT-6.2 Astra high on Claude builds (`vision-judgement` P; M3) |
| 5 | Backend, data, SQL, finance | Opus 5.5 high | Review: GPT-6.2 Astra high. Fallback: GPT-6.2 Sol high for well-specified units |
| 6 | Code review | Opus 5.5 high on Codex-authored code | GPT-6.2 Astra high on Claude-authored code |
| 7 | Security review | Opus 5.5 high, first pass | GPT-6.2 Astra high, second pass; union of findings |
| 8 | Mechanical, CI, PR | Sonnet 5.5 medium | Fallback: GPT-6.2 Sol medium |
| 9 | Long-horizon autonomous | Opus 5.5 high | Final-diff review: GPT-6.2 Astra high |
| 10 | Research | Sonnet 5.5 medium; Haiku 5.5 medium to collect; Opus 5.5 high to synthesize | Fallback: GPT-6.2 Sol medium; GPT-6 Luna medium to collect |
| 11 | UX copy | Opus 5.5 medium | Fallback: GPT-6.2 Astra medium (`concise-writing` unplaced) |
| 12 | Quant and ML | Opus 5.5 high; Fable 5.2 high to step up | Methodology critic: GPT-6.2 Astra high (small-N preprint lead, P) |
| 13 | Cheap reads | Haiku 5.5 medium | Fallback: GPT-6 Luna medium |

## 4. Losing a provider: today's two cases

**Claude subscription ends.**

- Only the Codex family remains. Everything resolves to cf, then ls.
- Builds go to GPT-6.2 Sol high, and hard calls to GPT-6.2 Astra high. There is no frontier model,
  so the founder is told for every row 2 call.
- The rows that require a second family (2, 3/4, 5, 6, 7, 9 and 12) lose it. Astra reviews Sol's
  work, using a different model line, a fresh context and only the spec and the diff.
- `vision-judgement` drops to P (Terra or Astra), so M3 becomes urgent. Raise adding another
  family, such as Grok, with the founder.

**Codex accounts end.**

- Only the Claude family remains. Opus reviews Sonnet's work, and Fable reviews Opus's work on
  money, schema and security diffs.
- Same-family coverage is stated in every affected report, and those diffs get founder review.

**Grok added.**

- Add a `grok` row above, with its limits and a preference position the founder sets.
- Place `grok-build` in Layer 2 using public benchmarks and a short run on the Agents OS profile
  eval cases. The founder sees the summary before any default changes.
- If it places at `strong-reasoning` or above, it becomes a third family. It can then review Claude
  and Codex work, and keeps a second family if either of them ends.
