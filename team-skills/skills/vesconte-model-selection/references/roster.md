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
| Codex sbx | `codex_sbx` ("Codex (sbx)") | Same family; isolated implementer | Shares the limits of the ChatGPT account it is logged in to; confirm which (cf or ls) before launch | Opt-in only, when the founder or the task asks for the sandbox | Counts against that account's cap; if the account is unknown, against the one with less headroom |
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

Until the founder answers, the interim default follows his 2026-12-02 instruction: those reviews
run on Claude as same-family reviews, using the substitute order in SKILL.md section 6 ("Losing a
provider family"), and every affected report states the weaker coverage. A unit uses Codex cf for
the review only when the founder confirms it, or when Claude is out. On 2026-12-02 (03:30 UTC) cf
reported "Not logged in" and ls "out of credits", so no Codex review was possible anyway.

## 3. Today's resolution

These picks combine Layer 1, Layer 2 and this roster. The effort shown is the provider's name for
the row's relative level. Second-family entries apply only under section 2.

**Reviewers under the interim default (section 2), same family.** A different model line at the
same tier or higher (SKILL.md section 6) means, for work written by Opus 5.5, Fable 5.2 high with a
fresh context and only the spec and the diff. An Opus reviewer is the same line and does not count.

| Row | Author | Interim reviewer | Coverage note in the report |
| --- | --- | --- | --- |
| 2 | Fable 5.2 | Opus 5.5 high second opinion, one tier lower | Same family, lower tier; tell the founder |
| 3/4 | Opus 5.5 build | Fable 5.2 high critic | Same family; `vision-judgement` P |
| 5, 6, 9, 12 | Opus 5.5 | Fable 5.2 high | Same family; money and schema diffs also go to the founder |
| 7 | Opus 5.5 first pass | Fable 5.2 high second pass, union of findings | Same family; security diffs also go to the founder |
| 3 fix rounds | Sonnet 5.5 | Opus 5.5 high critic, fresh context | Same family |

**Why these picks, where cost is unresolved** (SKILL.md section 3, step 2). Opus 5.5 and Sonnet
5.5 have cost rows only at `max`, so every comparison with them at `deep` or `standard` is
**unresolved** until M10 (Opus) and M5 (Sonnet) measure it:

- **Opus 5.5 over Fable 5.2** for rows 1, 3, 4, 5, 6, 7, 9, 11 and 12. The reason is the vendor's routing guidance ([evidence.md](evidence.md) section 4): "start
  with Claude Opus 5.5 for most workloads", with Fable for demanding reasoning and long-horizon
  work "or when your evals on Claude Opus 5.5 at higher effort still fall short". Fable stays the
  step-up in Layer 1. If M10 shows Fable `high` cheaper per completed unit, re-resolve these rows.
- **Sonnet 5.5 for rows 8 and 10, Haiku 5.5 for collection.** These rows need only
  `standard-reasoning` or `cheap-reading`, and the vendor routes Sonnet to "well-scoped everyday
  tasks" and Haiku to "narrowly scoped tasks... subagent work". Fable's measured rows are at
  higher tiers of work than these rows need. M5 settles row 8.
- **Astra 6.2 over Sol 6.2** for hard calls and reviews (rows 2, 4, 5, 6, 7, 9, 12): Astra sits in
  the upper band of `strong-reasoning` (AA 60 against 55, CAI 52.3 against 47.5). A second family is
  often the only independent check, so it is paid for. Sol stays the build and mechanical fallback.
- **Rows 5 and 12** need `quantitative-analysis`, which the Claude models meet only at P
  ([placement.md](placement.md) section 2). The methodology review in those rows stays required.

| # | Task | Claude (first) | Second family or fallback (Codex cf, then ls) |
| --- | --- | --- | --- |
| 1 | Orchestrator | Opus 5.5 high; medium while dispatching | Fallback: GPT-6.2 Astra high |
| 2 | One-off hard call | Fable 5.2 high | Second opinion: GPT-6.2 Astra high (one tier lower; no frontier model on Codex today, so tell the founder) |
| 3 | Frontend build | Opus 5.5 high; Sonnet 5.5 high for fix rounds only if M1 passes | Fallback: GPT-6.2 Sol high |
| 4 | Visual critic | Opus 5.5 high on Codex builds | GPT-6.2 Astra high on Claude builds (`vision-judgement` P; M3) |
| 5 | Backend, data, SQL, finance | Opus 5.5 high | Review: GPT-6.2 Astra high. Fallback: GPT-6.2 Sol high for well-specified units |
| 6 | Code review | Opus 5.5 high on Codex-authored code | GPT-6.2 Astra high on Claude-authored code |
| 7 | Security review | Opus 5.5 high, first pass | GPT-6.2 Astra high, second pass; union of findings |
| 8 | Mechanical, CI, PR | Sonnet 5.5 medium | Fallback: GPT-6.2 Sol medium |
| 9 | Long-horizon autonomous | Opus 5.5 high | Final-diff review: GPT-6.2 Astra high |
| 10 | Research | Sonnet 5.5 medium; Haiku 5.5 medium to collect; Opus 5.5 high to synthesize | Fallback: GPT-6.2 Sol medium; GPT-6 Luna medium to collect |
| 11 | UX copy | Opus 5.5 medium | Fallback: GPT-6.2 Astra medium (`concise-writing` unplaced: a trait lowering, so tell the founder when it is used) |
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
- No Codex model has `long-horizon` placed, so rows 9 and 12 lose that trait. Tell the founder,
  and split that work into checkpointed units of under an hour until a measurement places
  `long-horizon` on a Codex model.

**Codex accounts end.**

- Only the Claude family remains. Use the interim reviewer table in section 3: Opus reviews
  Sonnet's work, and Fable reviews Opus's work in every row that requires a second family. Money,
  schema and security diffs also get founder review (SKILL.md section 6, step 3).
- Same-family coverage is stated in every affected report, and those diffs get founder review.

**Grok added.**

- Add a `grok` row above, with its limits and a preference position the founder sets.
- Place `grok-build` in Layer 2 using public benchmarks and a short run on the Agents OS profile
  eval cases. The founder sees the summary before any default changes.
- If it places at `strong-reasoning` or above, it becomes a third family. It can then review Claude
  and Codex work, and keeps a second family if either of them ends.
