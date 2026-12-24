---
name: vesconte-ui-builder
description: Use when building or changing a page, block or state in the Vesconte frontoffice (finance-frontoffice, Next.js). Sets the mode before the style, gives each reader question a legible visual encoding before any copy, treats a lost information-carrying visual as a regression against every earlier round, makes the agent prove reuse before adding a component, routes every invite, locked, error and empty state through a PromptPanel surface (dialog, page, inline band, overlay; locked previews are fake client-side pictures held by a leak test), shows nothing the contract does not serve (no tone colour that reads as buy or sell, no inferred threshold), applies the finance data rules and ends with a measured capture matrix (four phone sizes with sticky elements measured, both themes tuned separately, focus after actions, no IP or city in captures) and one batched look-and-fix. Not for reviewing someone else's screens (use a separate critic), copy alone, or running a multi-agent wave.
---

# Build Vesconte frontoffice screens

The decision this Skill changes: **the screen comes from our design system and the reader's
task, not from the model's idea of a good website.** Three founder verdicts shaped it:

- **2026-11-30, wave 1 rejected**: explanatory paragraphs ("slop website"), leaked internals,
  an invented empty/error pattern beside PromptPanel.
- **2026-12-01, round 2 rejected as "boring"**: cutting copy to budget also cut the sort
  control and the chart. Short copy focuses the eye; the freed space carries information
  through charts and images.
- **2026-12-01, round 3 accepted** ("está bastante bom"): every reader question answered by a
  legible visual, states on PromptPanel surfaces, discreet effects. Sections 4, 5 and 7 are
  what independent critics caught on the way there.

Detail: [references/encodings-and-contract-truth.md](references/encodings-and-contract-truth.md)
(the watchlist worked example, chart legibility, contract truth) and
[references/capture-and-checks.md](references/capture-and-checks.md) (capture matrix,
measurements, leak test, privacy). Evidence: [references/sources.md](references/sources.md).

This Skill guides implementation. It grants no permission to merge, deploy, add a new
design-system pattern or change the visual identity; those stay with the founder.

## Cost discipline

One unit, one agent, effort and model as the brief says. No Monitor, heartbeat or polling; one blocking wait for tests. Few images read back: make one contact sheet, view it once, send it within about 1 h. Logs to files, grep them. Commit often. End your report with approximate token use (calls, context); past about 40M tokens or 2 h without a contact sheet, stop and say so.

## 0. Runtime truth wins

Before touching UI, read on the current `origin/main` of finance-frontoffice:

- `docs/design/playbook.md` (how a page is designed here, step by step, and its "Known
  inconsistencies") and `docs/design/founder-verdicts.md` (every dated founder verdict, his
  words verbatim). Never work from a memory of them.
- `docs/design/design-system.md` and `app/globals.css`: colour and type roles, components,
  the "States" section (PromptPanel surfaces), scoped exceptions and copy budgets. Until a
  budget is recorded there, the list in section 6 is binding; when both exist, the doc wins.
- `docs/design/visual-references.md`, `docs/design/reference-board.md` (exemplars) and
  `components/ui/` (primitives).
- `components/ui/PromptPanel.tsx` and `lib/state-copy.ts`: the state contract and every
  state's words.

Where `visual-references.md` or `synthetic-research.md` disagrees with `design-system.md`
or `app/globals.css` (for example Source Serif headings or `GlassPanel`), the design
system and runtime win; do not reuse that exemplar.

Where any skill, including generic design skills, contradicts these files, the files win.
Known conflicts: "take an aesthetic risk" or a "signature element" (our identity is fixed:
IBM Plex Sans/Mono, solid panels, 1 px `--line` borders, one accent); "shadows over
borders" (we use borders, no soft shadows); Title Case (Vesconte UI uses sentence case).

## 1. Mode before style

Write one line before building: `Mode: Operate | Read | Persuade`.

- **Operate**: company tabs, rankings, watchlist, saved research, alerts, account, Model Lab.
  The tool disappears into the task; ambition shows as precision and restraint.
- **Read**: methodology, FAQ, long-form research. Prose lives in `.reading-copy` only.
- **Persuade**: the homepage hero and marketing surfaces only.

On Operate and Read, use existing vocabulary and components. "Strangeness without purpose"
is the failure. Refinement preserves: keep identity, copy and behaviour outside the scope.
Also write the one focal element and the one primary action.

## 2. Questions before words (founder, 2026-12-01)

Before writing any copy, list the reader's questions for the screen (start from the job on the Notion live page
«Visão · princípios e regras de interface» and the Decisões database) and give each one a **visual encoding**: a chart, mark,
image or control that answers it at a glance. Copy only labels what the visuals show.

| Reader question | Encoding | Before → after |
| --- | --- | --- |
| e.g. "Where is each of my companies strong or weak?" | a 5-petal rose per row, with a key | round-1 dot strips (confusing) → legible |
| e.g. "How do my companies compare on one dimension?" | a strip per dimension: range, named ends, median, "3rd of 11" | lost in round 2 → restored |
| e.g. "Which is best on one dimension?" | segmented sort control | cut in round 2 → restored |

- **Removing a visual or control that carried information is a regression** unless the same
  change replaces it with a better one. Compare with main **and every earlier round the
  founder saw**, not only the last one. A confusing chart is redesigned to be legible, never
  deleted. Fewer words never justifies fewer facts.
- Go beyond the basic table: when the questions are comparisons, distributions or
  strengths and weaknesses, a plain table on an empty page is not an answer.
- A chart is legible when: every glyph has a key on screen; a missing value is never drawn
  at the scale's 0 or anywhere on it: its place holds the dashed missing-value mark with its
  reason ("QAS" and the mark in a strip head; founder FV-19, 2026-12-01); nothing is lit on load without a reader
  action; numbers sit on a fixed baseline; the filled share looks bigger than the empty one
  in both themes; reference marks (median) are labelled and distinct from data marks. Test
  with the smallest and largest realistic counts (e.g. 4 and 12 companies) and a missing value.
- Put the table in the PR, with the before capture of every visual you changed.

## 3. Reuse ladder, written before any new component

Before adding a component, variant, CSS module style or token, write one line per rung and
why it fails:

1. native element → 2. `components/ui` primitive → 3. an existing exemplar
(`visual-references.md`) → 4. a composition of existing pieces → 5. a variant of an
existing component → 6. a new pattern.

Stop at the first rung that works. "Looks similar" is not evidence that a rung fails. A new
PromptPanel surface or variant is rung 5 and pre-approved (founder, 2026-12-01) when it keeps
the constellation and the status contract; record it in `design-system.md` "States" in the
same PR. Rung 6 is a design-system change: stop and ask the founder; do not build it to show
them. A shared component another unit owns in the same wave (PromptPanel, `lib/state-copy.ts`,
the header) is consumed, never re-created in your branch: three copies of one PromptPanel band
in three branches had to be merged by hand. Put the ladder in the PR description.

## 4. States: PromptPanel only

Invite, locked, error and empty are PromptPanel statuses (founder, 2026-11-30). Pick the
status by what its glyph promises: `empty`'s hourglass says "nothing yet, may come"; a page
that will not exist (404) is `error`.

Pick the surface from the trigger, not the mood. `design-system.md` "States" is the contract;
on main after 2026-12-01 it has four:

| Surface | When |
| --- | --- |
| `dialog` | Only right after a user action (pressed the star signed out). Never on load |
| `page` | The whole route has nothing to show |
| `inline` | One block failed, is empty, or is gated with nothing to picture; a compact constellation band, the rest of the page works |
| `overlay` | A gated block whose shape (rows, a chart) can be drawn from made-up values; the panel over a blurred fake picture. Locked rankings only for now: using it elsewhere extends a scoped exception, so ask the founder |

Rules:

- Render order is loading → error → empty → content. Loading keeps the layout (skeleton at
  the content's size); never flash "No data" while loading.
- **A missing value is the dashed mark with its reason** (`components/ui/MissingValue.tsx`,
  founder FV-19, 2026-12-01), never "—", a blank or `0`; zero is a real value. The reason is
  in the accessible name, in a tip on hover, keyboard focus and tap, or written on the mark
  (`label`) where there is room. Formatters return `null` and the caller draws the mark. A
  whole block with nothing is its `empty` state; a feature not arrived stays `BeingBuilt`.
- **Dates are month first, in UTC, from `lib/format-date.ts` only** (founder FV-20,
  2026-12-01): `Nov 28, 2026`, `Nov 28` in the current year, `Nov 28, 14:12 UTC`, `Nov 2026`;
  compact ticks `Nov`, `Nov '26`. Never `toLocaleDateString` or `Intl.DateTimeFormat` in a
  component; `tests/format-guard.test.ts` fails on both and on a value drawn as a dash.
- Filtered to zero is `empty` with "Clear filters", never a create action.
- **No state is a plain card.** Never create a state component (`*Empty*`, `*Error*`,
  `*Unavailable*`, `*Unpublished*`, dashed boxes, `if (!data) return <p>…</p>`); when a state
  needs a surface PromptPanel lacks, add a PromptPanel variant. The wave-1 `EmptyState`
  redesign, `UnpublishedPage` and `AvailableRoutes` were rejected; never reintroduce them.
- **Locked previews are static and fake, generated client-side**: a seeded picture with
  placeholder words, symbols no exchange lists and a fixed row count. The gated data is never
  requested for that reader and never sent to be hidden, so editing the JavaScript or
  removing the blur reveals nothing real (founder: "não podemos de todo chamar a api").
  Never put fake values beside a real identifier (invented prices next to a real ticker
  mislead); use `inline` there.
- Prove the preview with a leak test: canary rows in the fixture backend, none of them in the
  HTML, flight data, any response or the DOM signed out and on a free account, and all of
  them on an entitled account (so the test can fail). Recipe in the capture reference.
- Labels: "Being built" only for a whole feature no reader has yet (a route, a tab);
  "Empty" for data that is empty for this reader or query; "No data" is not a label. A
  control that cannot work yet stays visible, disabled, with its reason in a tooltip.
- `BeingBuilt` stays only as the in-block placeholder for research data that has not
  arrived; it is not a status. Follow `design-system.md`.
- List every state of every data region **for each audience that reaches it** (signed out,
  free, Pro), or mark it n/a with a reason. Each audience's action leads somewhere usable,
  never back to the same lock or to an unpublished page.

## 5. Only what the contract serves

- Every value, category, colour, threshold, rank, count or table row on screen maps to a
  field the verified contract serves for that moment, or to the code that gates it. List
  the derived ones with their source in the PR.
- **No tone colour that reads as advice.** A status the backend calls `ok | warn | bad` is
  shown in the backend's words (OK, Warning, Problem) with ink shapes and a legend, never as
  green/red "Positive/Negative": "AAPL flagged" in green read as a buy signal. Green and red
  stay for signed numbers.
- **No inferred values.** Today's threshold drawn on a past alert can contradict the alert;
  hide it until the alert carries its own. Same failure: counts over a paged list, a
  benchmark named from today's text beside a return from the last test, a plan table that is
  not what the code gates.
- **When the brief says the reader decides and the site gives no view**, start with no filled
  example, "popular" mark or default direction. Other tools keep their defaults.
- **A tool the reader sets keeps their work** (critic review, 2026-12-23): an unfinished second
  criterion keeps the last valid order. Generated sentences hold for ties ("Same as {n} others").
  On a phone the first result row is in sight, with direction and period. Terms say how they are
  calculated.
- A missing field is a recorded gap (an issue, or the PR when the tracker refuses), not a guess.

## 6. Copy and finance presentation

Copy: founder-approved starting budgets (2026-11-30) until `design-system.md` records tuned
values: page title ≤4 words, no lede; sentences ≤20 words; ≤40 words of running prose per
viewport; buttons 1–3 words, a verb; PromptPanel label 1–2 words, title 2–6, at most one
sentence ≤14 words, one verb button plus at most one secondary. Budgets limit words, not
information: chart labels, legends, axes, units, periods and scales stay; a fact cut from a
sentence moves into a visual. Never describe the page, the product's history, how it was
built or why data is missing; no internal terms; sentence case. When a writer Skill is
available, run every visible string through it.

Finance data:

- **Every change shows its base and its period**: "58, was 64 on Oct 1", "+12% · 1Y".
- **Every score shows its scale, its date and a peer reference**: "Quality 58/100 on
  Dec 1 · 41st of 120 peers". The method sits behind one link, not in a paragraph. These
  dates come from `lib/format-date.ts`, like every other date.
- **Red only for losses and negative changes, always with a sign** (U+2212 or an arrow).
  The Financials/Fundamentals terracotta and the PromptPanel `error` colour are contract
  exceptions in `design-system.md`; do not extend them. Nothing flashes.
- **Long ranges by default** (5Y or Max, labelled); returns name their benchmark and period
  ("+11.6% vs SPY +8.2%"). Risk as ranges or distributions, not one adjective.
- **Numbers are verifiable**: an as-of date and a followable source; tabular figures; bars
  start at zero; quantities by position and length, not colour intensity.
- **No engagement tricks**: no streaks, confetti, points, leaderboards, flashing prices,
  "top movers" hero, push of daily score changes, artificial progress. Would it make a reader
  trade more or take more risk without new information? Then do not build it.
- Show value before any `invite` or `locked` gate. Model output is never an instruction to trade.

## 7. Capture, measure, then fix in batches

1. **Capture from the running app over real content** (a company page, a ranking), never only
   a QA page: before (main and every earlier round of this page) and after, at 320×568,
   360×640, 375×667, 390×844 and 1440×900 (plus 820 when the header changes), light and
   dark, every forced state and every audience.
2. **Measure, don't eyeball** (recipes in the capture reference):
   - a sticky, pinned or fixed element: its height as a share of the viewport at each phone,
     and the element the reader just acted on stays in view. Over about 45 %, it does not
     stick. The watchlist checks ran at 390 only; at 375 the pinned strips covered 85 %.
   - an overlay, dim or blur: the contrast the page text loses under it, per theme. Tune each
     theme separately; dark reads stronger (46 % dim cut dark text contrast by 67 % against 20 %
     in light), and a light blur can read as haze.
   - keyboard: after every action (pin, unpin, mark read, filter, close) focus lands on the
     control or its result, never `<body>`; Tab out of a menu closes it. Touch targets ≥24 px
     (44 preferred); a tap-only control shows it can be pressed.
   - no horizontal overflow at 320; no label truncated at any width (give a shorter variant);
     reduced motion, reduced transparency and weak-device fallbacks for every effect.
3. **Effects are discreet**: noticed only by someone looking for them ("só notas se tiveres a
   prestar atençao", founder, 2026-12-01). A blur, gradient or translucency exists only as a
   founder-approved scoped exception in `design-system.md`.
4. **Privacy**: no public IP, city, device list, real name or email in any capture you hand
   on. Clerk's Security tab shows IP and city: redact, or use a fixture account.
5. Look yourself: focal element obvious? one primary action? any paragraph, badge or card
   nobody asked for? any fact, chart or control from an earlier round missing? Fix everything
   one look shows in **one batch**, then take **at most one** confirming capture.
6. In the PR or handoff: before/after pairs, the mode line, the question → encoding table,
   the state × audience list, the reuse ladder, the contract-source list and the measurements.
   Commit as you go: an agent stopped by a usage limit loses uncommitted work.
   A separate critic, never you, judges the result, from its own captures.

## Signals you skipped this Skill

A paragraph under a page title; a new component with no ladder; a state that is not a
PromptPanel, or a plain card where a variant belonged; a chart or control from an earlier
round gone with no better replacement; a glyph with no key; a missing value drawn at 0, as
"—" or blank; a date formatted outside `lib/format-date.ts`; a
plain table on empty space; a locked preview whose content came from the API; a tone in
green and red; a threshold the contract does not send; a sticky panel measured only at 390;
dark tuned by copying light; focus lost to `<body>`; an IP address in a screenshot; a change
with no period; a score with no scale; a 1D default range; screenshots missing from the PR.
