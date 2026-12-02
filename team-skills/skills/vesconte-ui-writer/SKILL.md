---
name: vesconte-ui-writer
description: Use when writing or reviewing any visible string in the Vesconte frontoffice (titles, headings, buttons, labels, PromptPanel invite, locked, error and empty states, captions, tooltips, chart labels, menu lines). Applies the founder-approved word budgets (which limit words, never information or the labels that make a chart legible), the banned-phrase list, the state message structure written for each audience (signed out, free, Pro) with no dead ends, the contract's own words for statuses, one term per thing, front-loading and sentence case, a rendered check at every width, with before→after rewrites from the rejected 2026-11-30 wave and strings from the accepted 2026-12-01 wave. Not for long-form research prose, PR text or Notion pages.
---

# Write Vesconte interface copy

The decision this Skill changes: **default to no words.** Data, labels and controls explain
the screen; a sentence earns its place only if removing it loses a fact. People scan: on an
average page they read about 20–28% of the words, and concise, scannable, objective text
tested 124% more usable (NN/g). The wave the founder rejected on 2026-11-30 failed on words
first. Round 2 then over-corrected and the founder rejected it too (2026-12-01): "nao basta
simplesmente reduzirmos o texto". Fewer words should focus the eye on the data, not empty the
screen. Round 3 got the balance he accepted (2026-12-01): labels and numbers, almost no prose.

Rewrites from the first wave: [references/rewrites-2026-11-30.md](references/rewrites-2026-11-30.md).
Strings that shipped in the accepted wave: [references/shipped-2026-12-01.md](references/shipped-2026-12-01.md).
Sources: [references/sources.md](references/sources.md).

## 0. Where the numbers live

The budgets below are the founder's approved starting values (2026-11-30). They are recorded
in finance-frontoffice `docs/design/design-system.md` ("Copy"), with any tuned values and
budgets for other elements; read it on `origin/main` before writing. When both exist, the doc
wins; if you cannot read it, use the §1 budgets and say in the output that the doc was not
checked. Every state's words live in `lib/state-copy.ts`; with `lib/missing-value.ts` and
`lib/format-date.ts`, follow what is on `origin/main` and flag any difference from this Skill. Run
the copy lint (`tests/site-copy-lint.test.ts`); it is the referee, and a file may never get worse
than its baseline. If you cannot run it, say so; the copy is then not passed.

## 1. Approved budgets

| Element | Budget |
| --- | --- |
| Page title | ≤4 words. No lede or intro paragraph by default. A heading that shows the reader's own words (a saved question) keeps them |
| Any sentence | ≤20 words |
| Running prose per screen (viewport) | ≤40 words (labels, data and table cells excluded) |
| Button | 1–3 words; a verb that says what happens |
| PromptPanel status label | 1–2 words |
| PromptPanel title | 2–6 words |
| PromptPanel description | at most one sentence, ≤14 words; leave it out if it adds nothing |
| PromptPanel actions | one verb button, plus at most one secondary |
| PromptPanel note | ≤5 words |
| Menu destination line | ≤4 words saying what it holds |

Count words in the rendered text, not the source. Over budget means cut, not shrink type.

**Budgets limit words, not information.** Chart labels, legends, axis titles, units, periods,
scales and control labels (a segmented sort's options) are labels, outside the prose budget.
Never cut one to save words: a chart without them is illegible. If a sentence over budget
carries a fact, hand the fact to a visual (with the builder) instead of dropping it.

A budget counts words, not lines: a 14-word line may wrap to two lines at 390 px. Never cut a
fact to make it fit one line.

## 2. Banned

Never write, in any visible string:

- **About the page or product**: what the page shows ("this page shows", "below" or
  "above" meaning page layout, "at a glance", "here you can", "welcome to"), the product's
  history ("new" about the product, "redesigned", "the old screener"), how it was built, or
  why data is missing.
- **Self-justification**, arguing with an option the reader never saw: "rather than",
  "we do not", "stand behind", "holds up", "on purpose", "by design"; "instead of" and "in
  case" when they justify.
- **Explaining an absence or promising**: "Pro has no checkout yet.", "soon", dates. If
  another page already states it (`/pricing`), link there.
- **Internal terms**: "scorecard readings", platform, cron, fixtures, "rebuilt", "bolted",
  pipeline, backend, endpoint, dataset, payload, canonical, ticket ids. Use the reader's
  words.
- **In states**: sorry, please, oops, unfortunately, "something went wrong" alone, error
  codes as the message, exclamation marks.
- **Overconfidence about markets**: will rise, guaranteed, proven.
- **Judgements the data does not make**: a status the backend calls `ok | warn | bad` is
  "OK", "Warning", "Problem", never "Positive" or "Negative" (they read as buy or sell).

Flag, and keep only with a stated reason:

- **Puffery and AI tells**: delve, showcase, seamless, robust, powerful, leverage, insights,
  crucial, comprehensive, "AI-powered". A flag list, not proof of anything.
- **Hedges where a number belongs**: may, potentially, somewhat. Use the range instead.

## 3. State structure: one fact, one action, for each audience

Every invite, locked, error and empty state is a PromptPanel. Write it in this order:

1. **Status label** (1–2 words): the category. "Error", "Free account", "Pro feature",
   "Being built", "Empty", "Not found". "Being built" only for a whole feature no reader has
   yet (a route, a tab); "Empty" for data that is empty for this reader or query; "No data"
   is not a label (`design-system.md` "States").
2. **Title** (2–6 words): the situation in the reader's words, no final period.
   Error: what failed ("AAPL didn't load"). Empty: what is missing ("No companies saved
   yet"). Invite/locked: what they get ("See all 13 ties").
3. **Description** (optional, ≤14 words): how to continue, never why internally. Never
   repeats the title. If you do not know the reason, do not invent one.
4. **Action**: a verb matching the title. Error → "Try again". Empty → the way to fill it
   ("Find a company"). Filtered to zero → "Clear filters". Name the destination; never a
   bare "Learn more".

`points` (a short list of what an account or plan gives) belong only in invite and locked.

Write the state once for **each audience that can reach it** (signed out, free, Pro) and
follow each action: it must lead somewhere usable for that reader. "Sign in to open them
with your plan." assumed a plan; a new visitor signed in and met the same lock (severity 3).
What shipped: "The weekly ranking stays free." with [See plans] [Sign in].

## 4. Labels that make visuals legible

- A scale once per screen ("Scores 0–100"), not on every cell.
- A rank with its base: "3rd of 11". A reference mark named once: "median 61".
- A missing value is the dashed mark with its reason, never "—", a blank or 0 (founder FV-19,
  2026-12-01). The reason is 1–3 words in the reader's terms, one term per reason: "Not
  scored", "Not reported", "Not calculated", "Not known" (`lib/missing-value.ts`), with the
  source's own hint as the detail. Its accessible name starts with what is missing: "Income:
  Not scored". Write the reason, never why it is missing internally.
- A return names its benchmark and period: "+11.6% vs SPY +8.2%". A total names its window:
  "Last 30 days shown", once, not twice beside each other.
- A glyph legend in one line, in the data's own words: "✓ 4 OK · – 4 Warning · ✕ 1 Problem".
- A hint only where the interaction is otherwise invisible, on that input only: "Tap a rose"
  on touch, hidden with a mouse.

## 5. Front-load, case and consistency

- The first two words carry the meaning of every heading, link, button, list item and
  column header. People see about two words of each.
- Headings alone must give the gist of the screen.
- No two sibling list items start with the same word.
- Sentence case everywhere. No period in titles, headings, buttons or tooltips' titles.
- Use digits, contractions ("didn't") and the U+2212 minus sign. "—" is never a value. No
  "&", "e.g.", "etc." or emoji. No em dash inside sentences (proposal, not yet
  founder-approved).
- **One term per thing** on a page and across pages: "picks", "ranking" and "rankings" on one
  screen became "ranking". The same verb for the same action everywhere.
- **One date format on the whole site, month first, in UTC** (founder FV-20, 2026-12-01):
  `Nov 28, 2026`; `Nov 28` in the current year where the surface omits the year; `Nov 28,
  14:12 UTC` with a time; `Nov 2026` for a month; `14:12` only beside a once-stated "Times in
  UTC". All from `lib/format-date.ts`. Reading dates in each reader's locale and language is
  a recorded future initiative; do not build it.

## 6. Procedure

1. Inventory every visible string on the changed screens, rendered, in a table: place,
   element, text, word count, budget, audience.
2. Cut first: for each sentence, delete it and ask what fact was lost. No fact lost, it goes.
   A fact lost means it stays, or it moves into a chart, mark or label; it is never dropped.
3. Rewrite what remains to budget and structure; check the banned list.
4. Check the rendered text at every width (320 to 1440): nothing truncated ("Search tickers
   or com" got a shorter variant, "Search tickers", below 1100 px), nothing wrapped mid-word.
   If you cannot render it, report the check as not done, never as passed.
5. Read it aloud: would a person say this to a colleague? Could it be pasted onto any other
   product unchanged? Then it is filler.
6. Put the table (before → after, counts) in the PR.

## Signals you skipped this Skill

A subtitle under a page title; "rather than" anywhere; a state that explains why data is
missing; a button that is not a verb; Title Case; "please"; a description repeating its
title; a sentence over 20 words; a chart that lost its legend, axis or units in a copy cut;
"Positive" or "Negative" on a status; a sign-in that leads back to the same lock; two terms
for one thing; a placeholder cut off at a tablet width; "—" for a missing value; a date
written day first.
