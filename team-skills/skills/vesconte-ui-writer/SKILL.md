---
name: vesconte-ui-writer
description: Use when writing or reviewing any visible string in the Vesconte frontoffice (titles, headings, buttons, labels, PromptPanel invite, locked, error and empty states, captions, tooltips). Applies the founder-approved word budgets (which limit words, never information or the labels that make a chart legible), the banned-phrase list, the state message structure, front-loading and sentence case, with before→after rewrites from the rejected 2026-11-30 wave. Not for long-form research prose, PR text or Notion pages.
---

# Write Vesconte interface copy

The decision this Skill changes: **default to no words.** Data, labels and controls explain
the screen; a sentence earns its place only if removing it loses a fact. People scan: on an
average page they read about 20–28% of the words, and concise, scannable, objective text
tested 124% more usable (NN/g). The wave the founder rejected on 2026-11-30 failed on words
first. Round 2 then over-corrected and the founder rejected it too (2026-12-01): "não basta
simplesmente reduzirmos o texto". Fewer words should focus the eye on the data, not empty the
screen. Rewrites from the first wave: [references/rewrites-2026-11-30.md](references/rewrites-2026-11-30.md).
Sources: [references/sources.md](references/sources.md).

## 0. Where the numbers live

The budgets below are the founder's approved starting values (2026-11-30). They move to
finance-frontoffice `docs/design/design-system.md` once recorded there, with any tuned
values and budgets for other elements; read it on `origin/main` before writing. Until then
this list is binding; when both exist, the doc wins. Where a copy lint exists (the
site-wide extension of `tests/ticker-reader-copy.test.ts`), run it; it is the referee.

## 1. Approved budgets

| Element | Budget |
| --- | --- |
| Page title | ≤4 words. No lede or intro paragraph by default |
| Any sentence | ≤20 words |
| Running prose per screen (viewport) | ≤40 words (labels, data and table cells excluded) |
| Button | 1–3 words; a verb that says what happens |
| PromptPanel status label | 1–2 words |
| PromptPanel title | 2–6 words |
| PromptPanel description | at most one sentence, ≤14 words; leave it out if it adds nothing (the prop is required on main until the surface change lands) |
| PromptPanel actions | one verb button, plus at most one secondary |

Count words in the rendered text, not the source. Over budget means cut, not shrink type.

**Budgets limit words, not information.** Chart labels, legends, axis titles, units, periods,
scales and control labels (a segmented sort's options) are labels, outside the prose budget.
Never cut one to save words: a chart without them is illegible. If a sentence over budget
carries a fact, hand the fact to a visual (with the builder) instead of dropping it.

## 2. Banned

Never write, in any visible string:

- **About the page or product**: what the page shows ("this page shows", "below" or
  "above" meaning page layout, "at a glance", "here you can", "welcome to"), the product's
  history ("new" about the product, "redesigned", "the old screener"), how it was built, or
  why data is missing.
- **Self-justification**, arguing with an option the reader never saw: "rather than",
  "we do not", "stand behind", "holds up", "on purpose", "by design"; "instead of" and "in
  case" when they justify.
- **Internal terms**: "scorecard readings", platform, cron, fixtures, "rebuilt", "bolted",
  pipeline, backend, endpoint, dataset, payload, canonical, ticket ids. Use the reader's
  words.
- **In states**: sorry, please, oops, unfortunately, "something went wrong" alone, error
  codes as the message, exclamation marks, promises ("soon", dates).
- **Overconfidence about markets**: will rise, guaranteed, proven.

Flag, and keep only with a stated reason:

- **Puffery and AI tells**: delve, showcase, seamless, robust, powerful, leverage, insights,
  crucial, comprehensive, "AI-powered". A flag list, not proof of anything.
- **Hedges where a number belongs**: may, potentially, somewhat. Use the range instead.

## 3. State structure: one fact, one action

Every invite, locked, error and empty state is a PromptPanel. Write it in this order:

1. **Status label** (1–2 words): the category. "Error", "Free account", "Pro feature",
   "Being built", "No data".
2. **Title** (2–6 words): the situation in the reader's words, no final period.
   Error: what failed ("AAPL didn't load"). Empty: what is missing ("No companies saved
   yet"). Invite/locked: what they get ("See all 13 ties").
3. **Description** (optional, ≤14 words): how to continue, never why internally. Never
   repeats the title. If you do not know the reason, do not invent one.
4. **Action**: a verb matching the title. Error → "Try again". Empty → the way to fill it
   ("Find a company"). Filtered to zero → "Clear filters". Name the destination; never a
   bare "Learn more".

`points` (a short list of what an account or plan gives) belong only in invite and locked.

## 4. Front-load and case

- The first two words carry the meaning of every heading, link, button, list item and
  column header. People see about two words of each.
- Headings alone must give the gist of the screen.
- No two sibling list items start with the same word.
- Sentence case everywhere. No period in titles, headings, buttons or tooltips' titles.
- Use digits, contractions ("didn't"), the U+2212 minus sign and "—" only as the
  missing-value glyph. No "&", "e.g.", "etc." or emoji. No em dash inside sentences
  (proposal, not yet founder-approved).
- One term per thing, the same verb for the same action everywhere.

## 5. Procedure

1. Inventory every visible string on the changed screens, rendered, in a table: place,
   element, text, word count, budget.
2. Cut first: for each sentence, delete it and ask what fact was lost. No fact lost, it goes.
   A fact lost means it stays, or it moves into a chart, mark or label; it is never dropped.
3. Rewrite what remains to budget and structure; check the banned list.
4. Read it aloud: would a person say this to a colleague? Could it be pasted onto any other
   product unchanged? Then it is filler.
5. Put the table (before → after, counts) in the PR.

## Signals you skipped this Skill

A subtitle under a page title; "rather than" anywhere; a state that explains why data is
missing; a button that is not a verb; Title Case; "please"; a description repeating its
title; a sentence over 20 words; a chart that lost its legend, axis or units in a copy cut.
