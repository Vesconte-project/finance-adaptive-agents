---
name: vesconte-ui-orchestrator
description: Use when coordinating a Vesconte frontoffice design wave with several agents, from the founder's request to merged pages. Covers capturing the founder's intent in his own words, the brief, splitting units with one owner per shared component (PromptPanel, state copy, the design-system States section, the header) to avoid conflicts, parallel builders, a fresh independent critic after every round, the fix-round limit and when to escalate to the founder, contact sheets with at most 3 decisions per unit and 5 for integration, integration order and conflict hotspots, publish, CI and merge, and the learning loop (every founder verdict becomes a founder-verdicts entry, a rule or test and a critic calibration example; a short retro after each wave updates these Skills). Includes the founder's working preferences. Not for building, writing or critiquing one screen yourself, and grants no merge, deploy or design-system authority.
---

# Orchestrate a Vesconte design wave

The decision this Skill changes: **the orchestrator does not design; it makes sure nothing
reaches the founder that a critic has not measured, and nothing he says is lost.** Design is
where agents fail most quietly: tests pass and the page is still "slop" or "boring". The
2026-11-30 → 2026-12-01 wave took three rounds to reach "está bastante bom"; every step that
cost a round is a rule below. Worked example and retro:
[references/wave-2026-11-30.md](references/wave-2026-11-30.md). Entry formats and the retro
template: [references/learning-loop.md](references/learning-loop.md). Sources:
[references/sources.md](references/sources.md).

Repo-side truth, read on finance-frontoffice `origin/main` before the wave:
`docs/design/playbook.md` (the process, step by step), `docs/design/founder-verdicts.md`
(every verdict), `docs/design/brief-template.md`, `docs/design/research/` (the research
reports and the reference-library decision) and `docs/design/design-system.md`. Builders load
`vesconte-ui-builder` and `vesconte-ui-writer`; critics load `vesconte-ui-critic`.

This Skill grants nothing. Publishing, merging and deploying follow the founder's standing
authorization at the time, the station's workflow and the repo's `AGENTS.md`; check them, do
not infer them from here.

## 1. Capture the founder's intent

- Copy his words verbatim (Portuguese) into the brief, with the date. Paraphrase only beside
  them. His images go into the brief as named references ("the segmented sort control").
- Write down which pages he names as the model and which as the problem. On 2026-11-30:
  Financials, Fundamentals, the homepage and the Rankings header are the language; the old
  card/`PageHeader` pages are deleted, not kept beside the new.
- Read `founder-verdicts.md` and the existing plan (Linear project, Notion spec, frozen
  constraints such as the PRD-6 watchlist queue) before proposing anything.
- Separate founder decisions from your own: label each IA or product call "founder decision"
  or "orchestrator decision on delegation, <date>, <reason>", reversible, in the brief and PR.
- State what is out of scope (pages other agents hold, separate reworks).

## 2. Write the brief as a design artifact

Start from `docs/design/brief-template.md`. The brief itself is held to the writer
rules: the round-1 brief asked for "a title that says something, a sentence that explains,
then the number", and every page came back with paragraphs. Never ask for explanation.

A brief must carry: the founder's words; mode per page; the reader questions per page (the
builder adds the encodings); exemplars and runtime-truth files; the unit's scope and **file
ownership**; Skills to load and the known conflicts of generic design skills; product
constraints and "never invent endpoints"; the capture matrix (phones 320/360/375/390,
1440, both themes, states, audiences, every earlier round as before); deliverables (branch,
SHA, captures, question → encoding table, state × audience list, reuse ladder, contract
sources, word counts); a **site map delta** (the labels and routes this unit adds, renames or
removes, checked against the site-wide list, for the critic's pass H); "no push or PR before
the founder's visual review"; "commit often".

## 3. Split units, one owner per shared thing

Split by route or feature. Before launching, list the shared files each unit will touch and
give each **one owner**; the others consume it and never copy it:

- `components/ui/PromptPanel.tsx` and its surfaces (three copies of one inline band appeared
  in three branches);
- `lib/state-copy.ts` (two units edited the same ranking states: six conflicts and duplicate
  keys);
- `docs/design/design-system.md` "States" and its scoped exceptions (one paragraph each);
- the header, menus and `globals.css` tokens; shared buttons (a `FindCompanyButton`
  duplicated `HeaderSearchButton`);
- anything another agent has reserved (the homepage folder).

When two units must touch the same area, assign it to one and have the other revert. Ask a
critic to simulate the merge of overlapping branches before the founder sees either.

## 4. Builders, then a fresh critic, every round

- Builders run in parallel, each in its own managed task and branch from `origin/main`. They
  commit often (a usage limit killed one fix round with nothing committed), never push or
  open a PR before the founder's visual review, and never self-certify.
- **Never work around a station or tool guard.** On 2026-12-01 an agent passed its managed
  session's environment to the publish tool to get past a check; no harm followed, and it is
  still not allowed. When a guard blocks you or a delegate, stop, record it as a tool problem
  with the exact refusal, and tell the founder.
- After **every** builder round, launch a new critic with fresh context on the exact SHA.
  It captures the screens itself, re-runs skipped tests, inventories every earlier round and
  re-verifies earlier findings by id. Pass it the builder's open questions as decisions to
  recommend on.
- A critic PASS covers one SHA. Polish applied later is either small and listed for the
  integration critic, or gets its own critic.

## 4b. Cost discipline (founder, 2026-12-01)

Measured from session logs: one redesign thread used 1.91B context tokens in about 27 h; the 12
agents at `xhigh` used 1.19B (about 99M each), the 45 at `high` 0.72B (about 16M each); one
"lead" agent that ran four builders and critics as subagents in one process for 7 h used 574M
(1,495 calls at about 384k context, 178 Monitor polls, 55 background commands, 153 screenshot
reads) and produced nothing reviewable. Small single-page units at `high` with a fresh critic
produced PRs #154–#160 at 5–30M each. Rules:

1. **Effort and model.** Default `high`. Mechanical work (fix rounds, PR/CI/publish, captures)
   at `medium`, on Sonnet 5.5 where possible. `xhigh` only occasionally, when the task truly
   needs maximum intelligence, with the reason written in the brief. `max` only if the founder
   asks. Opus 5.5 for the orchestrator, design builders and critics; Sonnet 5.5 at `medium` for
   mechanical work and multi-source reading. The per-task table (provider, model and effort with
   the public benchmark evidence, the `xhigh` rule, our measurements and how to place a new model)
   is the Skill `vesconte-model-selection`; where it differs from this rule, it wins.
2. **One agent per page or unit.** No lead agent that runs several builders inside its own
   process; the orchestrator launches each unit directly.
3. **No polling.** No Monitor loops, heartbeats or "wait until test N/51" watchers: every
   wake-up re-reads the whole context. Use one blocking wait, or end the turn and be woken on
   completion. Never leave background commands pending.
4. **Context hygiene.** Read few images back: build one contact sheet and view it once. Send
   long logs to files and grep them; never cat them.
5. **Fresh agents for new rounds.** After a rate limit or for a fix round, start a new agent
   from the branch with a short summary; never resume an agent with a bloated context.
6. **Parallelism fits the machine** (brief rule; ENG-335 investigates a measured budget). At
   most two heavy UI units (dev server plus Playwright) and about three agents at once on the
   15 GB laptop; per unit one Next server and one Playwright run at a time, on free ports; reuse
   installed `node_modules` where the station allows. No Docker databases or full-schema
   rehearsals on the laptop: heavy proofs go to CI or to the server operator. No background job
   over about 20 minutes: stop and report. Before any step expected to take over about 15
   minutes, the agent says in a visible message what it is and how long it should take
   (2026-12-02: the founder twice took a working agent for idle, and stopped a schema rehearsal,
   relaunched after a 30-minute cut, that he could not read).
7. **Cost reporting and stop.** Every unit report states approximate token use (calls and
   context). Stop any unit that passes about 40M tokens or 2 h without a contact sheet, and ask
   the founder before continuing.
8. **Show something early.** A first contact sheet within about 1 h beats a long silent run.

## 5. Fix rounds and escalation

- At most **two fix rounds** per unit, the same limit the station applies to CI fixes. If a
  third is needed, either escalate to the founder with the open findings, or decide one
  bounded extra round yourself and tell him how to undo it (2026-12-01: "decidi fazê-la por
  ti; se preferires a direção B, a ronda fica sem efeito"); never loop silently. An extra round
  still gets a fresh critic on its SHA, like every round (§4). The only exception is a
  copy-only or single-value change that applies a critic's own measured fix, and then you must
  tell the founder that he is its only reviewer.
- Escalate to the founder: a new design-system pattern or scoped exception (blur, gradient,
  translucency); a product or IA change users will notice (hiding a tab, removing a header
  entry); anything with money, data or security consequences (account deletion that leaves a
  subscription); a choice between directions; anything he said he wants to see.
- Decide yourself, recorded with a reason: critic recommendations that apply existing rules,
  copy within budgets, IA cleanup consistent with recorded decisions.
- **A taste objection ("investiga lá isso") gets a research-only unit, then options.** It reports
  the current behaviour, cites how comparable products solve it, and returns one page with
  options A, B, C, one marked recommended. On 2026-12-02 (FV-29) the Lab bar options page, citing
  Linear, GitHub, Vercel, Notion, W&B and QuantConnect, got his answer: he delegated, and the
  orchestrator chose the recommended A. Method: `prior-art-before-design`.
- "Vai como achares melhor" (2026-12-02) delegates the product and taste decisions that were open
  when he said it: those become orchestrator calls, decided and recorded with a reason. Money
  (purchases, data licences), legal (counsel), production installs, security, irreversible data
  and anything he said he wants to see stay with him or the server operator even then.

## 6. Contact sheets

- Per unit: before/after pairs (light/dark × phone/desktop) over real pages, one line per
  screen, findings ≥2, **at most three decisions**, each a choice with a recommendation.
- Integration: the whole wave before/after, **at most five decisions**.
- Redact IP, city and personal data before a sheet leaves the station.
- Build the sheet once and view it once; do not read captures back one by one. Show key images inline in the conversation as you go, not only at the end; when the founder
  is about to leave, share what exists ("começa a partilhar screenshots").

## 7. Integrate, publish, merge

1. One integration agent merges the units in an order that puts the owners of shared files
   first (2026-12-01: states → navigation → watchlist → account → alerts), consolidates
   duplicates onto the owner's version, applies the critics' polish list, deletes legacy
   components nothing uses, runs the full suite in every scenario and draws the final sheet.
2. After the founder's OK: open the PR(s) with the decisions, gaps and orchestrator calls in
   the description; follow CI with one blocking wait; at most two CI fix rounds.
3. Merge only within the standing authorization. Merge is not installed: check the
   production deployment of the merge commit before saying it is live.
4. CI lessons from 2026-12-01: browser QA needed more shards (2 → 4) to fit its time budget;
   review-only screenshot specs and specs that create Clerk users stay opt-in.
5. When the tracker refuses new issues, list the gaps in the PR and tell the founder.
6. When a unit ends, sweep orphans: list `docker ps` and the agents' processes, inspect each, and
   remove only what its label or recorded session ties to a unit the station records as finished
   or that you stopped (never inferred from idleness). Anything you cannot attribute is left
   alone and reported; checkouts and leases follow station recovery. Agents label their
   containers with their session (2026-12-02: a Playwright container from a "before" capture had
   been up 29 h). Station-side cleanup is ENG-335.

## 8. The learning loop

Each founder verdict (accepted, rejected, adjusted, or a direction), the same day and before
the next round:

1. an entry in finance-frontoffice `docs/design/founder-verdicts.md`, following its "How to
   add a verdict": the next FV number, verdict, screen, his words verbatim in Portuguese, a
   one-line English gist, what changed, the rule, evidence. Your own calls on his delegation
   go under its "Orchestrator calls", never as verdicts. **Parallel branches collide on "the
   next number"** (FV and decision IDs alike): in the round-4 units (2026-12-01/02) two
   branches reached for FV-22; one numbered from FV-25 because FV-22–24 were held on an
   unpublished branch, and appends at the same end of the file cost three conflict resolutions
   on 2026-12-02. Either reserve a range per unit in the brief (unit A FV-30–34, unit B
   FV-35–39) or have builders write `FV-NEXT` and number at merge, in merge order (until the
   repo's "How to add a verdict" says the same, state it in the brief). Neither avoids the
   append conflicts; expect to resolve them at merge;
2. the rule in `docs/design/design-system.md` or `playbook.md`, and in the copy lint or a test
   when code can check it;
3. a dated calibration example in `vesconte-ui-critic/references/calibration.md` through a
   catalog PR, noting any critic call it confirms or contradicts;
4. a Skill change when it alters how builders, writers, critics or you work.

At the end of each wave, a short retro (template in the reference): what the founder caught
that no critic did, which critic calls he contradicted, which check would have caught each
miss a round earlier, which rules were noise, rounds used per unit. Its output is a catalog
PR that updates these Skills and a playbook update. The retro is done when both PRs are open
and recorded; merging them follows the standing authorization, without waiting in a loop.

## 9. The founder's working preferences

Dated and in his words; `founder-verdicts.md` has the full record.

- **Visual review before any PR** (30/11): he sees screenshots or the local app first; PR and
  CI come after his OK.
- **Long text is slop** (30/11): "uma pessoa vê isso e pensa automaticamente em slop website.
  um website é suposto ter design, ser fluido". **Blank is boring** (01/12): "nao basta
  simplesmente reduzirmos o texto".
- **Richness through charts and images** (01/12): "algo que ocupa espaço e continua a dar a
  mesma quantidade se nao mais imformação sao graficos e imagens. têm que pensar como ir para
  além do básico."
- **The constellation is liked** (01/12): "a imagem é sempre engraçada e bonita de se ver";
  more PromptPanel variants rather than plain cards.
- **Discreet effects** (01/12): "só notas se tiveres a prestar atençao, e nao ser marcante".
- **Gated data never reaches the browser** (01/12): "não podemos de todo chamar a api".
- **Research and proven practice first** (30/11): agents should become "os mais profissional
  que existe em design de websites, human behavior para produto, estudo de produto".
- **No paid tools on faith** (30/11): "não sei se estou disposto a pagar algo que nem sei o
  que é" (Mobbin and Refero were not bought; see `docs/design/research/`).
- **Merge, then nitpick** (01/12): "posso dar nitpicking de algumas coisas mas em geral está
  bastante bom e diria queu está pronto para fazermos pr e metermos merge"; the nitpicks
  follow in a small PR.
- **Don't make him restart** (01/12): knowledge and the way it was learned must be recorded
  so a new agent starts from here.

## Signals you skipped this Skill

A brief that asks for explanatory sentences; two branches editing PromptPanel or
`state-copy.ts`; a critic reusing the builder's screenshots; one critic pass reused after a
fix round; a third fix round nobody announced; a contact sheet with seven questions; a PR
opened before the founder saw the screens; a founder verdict that lives only in the chat; a
wave closed without a retro; two branches adding the same FV number; a unit with no effort or model line in its brief; a lead agent running builders; a Monitor or heartbeat; a unit past 40M tokens or 2 h with no contact sheet.
