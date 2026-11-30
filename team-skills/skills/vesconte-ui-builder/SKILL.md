---
name: vesconte-ui-builder
description: Use when building or changing a page, block or state in the Vesconte frontoffice (finance-frontoffice, Next.js). Sets the mode before the style, makes the agent prove reuse before adding any component, routes every invite, locked, error and empty state through PromptPanel, applies the finance data presentation rules and ends with a batched screenshot look-and-fix. Not for reviewing someone else's screens (use a separate critic) or for writing copy alone.
---

# Build Vesconte frontoffice screens

The decision this Skill changes: **the screen comes from our design system and the reader's
task, not from the model's idea of a good website.** The wave rejected by the founder on
2026-11-30 filled app pages with explanatory paragraphs, leaked internal language and invented
a new empty/error pattern while PromptPanel already existed. Every rule below closes one of
those gaps. Evidence and sources: [references/sources.md](references/sources.md).

This Skill guides implementation. It grants no permission to merge, deploy, add a new
design-system pattern or change the visual identity; those stay with the founder.

## 0. Runtime truth wins

Before touching UI, read on the current `origin/main` of finance-frontoffice:

- `docs/design/design-system.md` and `app/globals.css`: colour and type roles,
  components, scoped exceptions. Copy budgets move there once recorded; until then the
  founder-approved list in section 4 is binding, and when both exist the doc wins.
- `docs/design/visual-references.md` (exemplars) and `components/ui/` (primitives).
- `components/ui/PromptPanel.tsx`: the state contract.

Where `visual-references.md` or `synthetic-research.md` disagrees with `design-system.md`
or `app/globals.css` (for example Source Serif headings or `GlassPanel`), the design
system and runtime win; do not reuse that exemplar.

Where any skill, including generic design skills, contradicts these files, the files win.
Known conflicts: "take an aesthetic risk" or a "signature element" (our identity is fixed:
IBM Plex Sans/Mono, solid panels, 1 px `--line` borders, one accent); "shadows over
borders" (we use borders, no soft shadows); Title Case (Vesconte UI uses sentence case).

## 1. Mode before style

Write one line before building: `Mode: Operate | Read | Persuade`.

- **Operate**: company tabs, rankings, watchlist, saved research, Model Lab. The tool
  disappears into the task; ambition shows as precision and restraint.
- **Read**: methodology, FAQ, long-form research. Prose lives in `.reading-copy` only.
- **Persuade**: the homepage hero and marketing surfaces only.

On Operate and Read, use existing vocabulary and components. "Strangeness without purpose"
is the failure. Refinement preserves: keep identity, copy and behaviour outside the scope.

Also write: the reader's question for this screen (start from the job in
`docs/product/decision-register.md`), the one focal element, and the one primary action.

## 2. Reuse ladder, written before any new component

Before adding a component, variant, CSS module style or token, write one line per rung and
why it fails:

1. native element → 2. `components/ui` primitive → 3. an existing exemplar
(`visual-references.md`) → 4. a composition of existing pieces → 5. a variant of an
existing component → 6. a new pattern.

Stop at the first rung that works. "Looks similar" is not evidence that a rung fails. Rung 6
is a design-system change: stop and ask the founder; do not build it to show them. Put the
ladder in the PR description.

## 3. States: PromptPanel only

Founder decision, 2026-11-30. Invite, locked, error and empty are PromptPanel statuses:

| Status | When |
| --- | --- |
| `invite` | An account unlocks it |
| `locked` | A paid plan unlocks it |
| `error` | Something failed; the action is "Try again" |
| `empty` | Nothing is wrong; there is nothing yet (including "not published yet") |

Pick the surface from the trigger, not the mood:

- **dialog**: only right after a user action (pressed the star while signed out, opened a
  locked item). Never on page load.
- **page**: the whole route has nothing to show.
- **inline**: one block failed or is empty; it replaces that block at its own size and the
  rest of the page works.

Rules:

- Render order is loading → error → empty → content. Loading keeps the layout (skeleton at
  the content's size); never flash "No data" while loading.
- A missing value is never shown as `0`. Zero is a real value; missing is "—" with an
  accessible name, or the block's `empty` state.
- Filtered to zero is `empty` with "Clear filters", never a create action.
- Never create a new state component (`*Empty*`, `*Error*`, `*Unavailable*`, `*Unpublished*`,
  dashed boxes, `if (!data) return <p>…</p>`). The wave-1 `EmptyState` redesign,
  `UnpublishedPage` and `AvailableRoutes` were rejected and are being deleted; never
  reintroduce them.
- Check the contract on main before using a surface. Until the page and inline surfaces
  land, PromptPanel is dialog-only and requires `ticker`, `statusLabel` and `description`.
  If the state you need depends on a surface that is not on main, stop and report the
  dependency; never open a dialog on load as a stand-in and never build a substitute.
- `BeingBuilt` (a block whose data has not arrived) is on main; whether it stays is a
  founder question. Do not delete it or extend it; follow `design-system.md` once it says.
- Before building, list every state of every data region, or mark it n/a with a reason.

## 4. Copy you write while building

Apply the founder-approved starting budgets (2026-11-30; binding until tuned values are
recorded in `design-system.md`): page title ≤4 words, no lede by default; sentences ≤20
words; ≤40 words of running prose per viewport; buttons 1–3 words, a verb saying what happens;
PromptPanel status label 1–2 words, title 2–6 words, at most one sentence ≤14 words, one
verb button plus at most one secondary.

Never describe the page, the product's history, how it was built or why data is missing.
No internal terms ("scorecard readings", platform, cron, fixtures, "rebuilt", "bolted",
"rather than", "stand behind", "we do not"). No sorry, please, oops or exclamation marks in
states. Sentence case. When a writer Skill is available, run every visible string through it.

## 5. Finance data presentation

- **Every change shows its base and its period**: "58, was 64 on 1 Oct", "+12% · 1Y".
  Never a bare "−6" or "dropped sharply".
- **Every score shows its scale, its date and a peer reference**: "Quality 58/100 on
  1 Dec · 41st of 120 peers". The method sits behind one link or disclosure, not in a
  paragraph beside the score.
- **Red only for losses and negative changes, always with a sign** (U+2212 minus, or an
  arrow). Not for categories or unrelated warnings. The Financials/Fundamentals terracotta
  for costs is a founder-approved category exception defined in `design-system.md`; do not
  extend it. The PromptPanel `error` status colour is part of the component contract;
  leave it as is. Nothing flashes.
- **Long ranges by default** (e.g. 5Y or Max, not 1D), with the period labelled; show
  returns next to price charts. Show risk as ranges or distributions, not one adjective.
- **Numbers are verifiable**: an as-of date and a followable source; tabular figures in
  tables; bars start at zero; quantities by position and length, not colour intensity.
- **No engagement tricks**: no streaks, confetti, points, leaderboards, flashing prices,
  "top movers" or "trending" as a hero, push of daily score changes, or artificial progress.
  Test: would this make a reader trade more often or take more risk without new information?
  If yes, do not build it.
- Show value before any `invite` or `locked` gate. Model output is never phrased as an
  instruction to trade.

## 6. Look, then fix in batches

1. Capture the changed screens before and after, at 390 px and 1440 px, light and dark,
   plus each forced state (loading, error, empty, content), from the running app.
2. Look at them yourself: focal element obvious? One primary action? Any paragraph,
   caption, badge or card nobody asked for? Delete it.
3. Fix everything one look shows in **one batch**, then take **at most one** confirming
   capture. Do not iterate shot by shot.
4. Put the before/after pairs, the mode line, the state list and the reuse ladder in the PR.
   A separate critic, never you, judges the result.

## Signals you skipped this Skill

A paragraph under a page title; a new component with no ladder; a state that is not a
PromptPanel; a change with no period; a score with no scale; red on something that is not a
loss; a 1D default range; screenshots missing from the PR.
