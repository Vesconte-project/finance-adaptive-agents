---
name: vesconte-ui-critic
description: Use when reviewing Vesconte frontoffice screens built by another agent before the founder sees them. A separate, skeptical, read-only evaluator with fresh context runs scripted checks first, then compares before against after (including an information and visual-richness inventory: less information or fewer meaningful visuals than before fails), checks that locked previews carry no real data, rates Nielsen heuristic findings 0–4 (3–4 block), runs the 5-second, headings-only, blank-screen and removal tests, calibrates against founder-accepted and founder-rejected screens, and returns one contact sheet with at most three decisions. Not for the builder reviewing its own work, and not a substitute for the founder's verdict.
---

# Critique Vesconte frontoffice screens

The decision this Skill changes: **nothing reaches the founder on the builder's word.**
Agents grading their own work "reliably skew positive"; a separate evaluator tuned to be
skeptical is far more tractable (Anthropic). The wave the founder rejected on 2026-11-30 was
checked by tests and contrast only. Sources: [references/sources.md](references/sources.md).
Calibration set: [references/calibration.md](references/calibration.md).

## 0. Independence

- You did not build or write these screens and you have no context from their session.
  If you did, stop: say a separate critic is needed.
- Read-only. You never edit the code or the copy; you return findings.
- Run 2–3 critics independently (fresh context each, no sharing until consolidation). One
  evaluator's severities are unreliable; the mean of three is enough (Nielsen).
- Your output is a first pass. LLM critics found about a fifth of expert issues with about a
  quarter false positives in published tests; the founder decides.

Runtime truth: finance-frontoffice `origin/main` `docs/design/design-system.md` and
`app/globals.css` (identity, exceptions) and `components/ui/PromptPanel.tsx` (state
contract). Copy budgets move to `design-system.md` once recorded there; until then the
founder-approved list in section 1 is binding, and when both exist the doc wins. Cite
these files, not memory.

## 1. Scripted checks first (no model judgement)

Run, and stop with "back to builder" on any failure, before spending a critic pass:

- the copy lint (site-wide extension of `tests/ticker-reader-copy.test.ts`): budgets,
  banned phrases, and any error/empty state not built on PromptPanel;
- contrast and layout e2e already in the repo; console errors; overflow at 320 px.

If the lint does not exist yet, do it by hand and say so: count words in the rendered text
against the approved budgets (page title ≤4 words, no lede; sentences ≤20 words; ≤40 words
of prose per viewport; buttons 1–3 words, a verb; PromptPanel label 1–2, title 2–6, one
sentence ≤14 words, one verb button + ≤1 secondary) and search the visible strings for:
"rather than", "instead of", "we do not", "stand behind", "bolted", "rebuilt", "scorecard
reading", platform, cron, fixtures, `this (page|view|section) (shows|lets|is|helps|gives)`,
sorry, please, oops and exclamation marks; search the diff for new components named
`*Empty*`, `*Error*`, `*Unavailable*`, `*Unpublished*`, `*Locked*` that are not PromptPanel.
Any breach of an approved budget or banned term is severity 3 or higher.

**Locked previews carry no real data** (founder, 2026-12-01). For every locked or invite
block with content behind the panel, load it signed out and on a free account with the
network log open: no request to the gated data's endpoint, and nothing in any response, the
DOM (hidden and blurred nodes included) or inline page data matches what an entitled account
sees (compare tickers, values and dates). Real data present → severity 4, blocks.

## 2. Inputs you need

Before and after captures of every changed screen at 390 px and 1440 px, light and dark,
plus each forced state (loading, error, empty, content). Capture them yourself from the
running app when possible. A state you could not force is "Not verified", never "fine".

## 3. Passes

**A · Before vs after (pairwise, no absolute scores).** For each screen: is the after
better than the before? Forced choice (after / before / tie) and one sentence naming the
gain or loss in hierarchy, density, first glance and fit with `design-system.md`. Never a
score out of 10: designers agree poorly on absolute quality (α 0.37), and an off-the-shelf
model was near chance even on pairwise choices. So make a forced call against the baseline
with a named reason, and treat it as a first pass.

**Information inventory** (founder, 2026-12-01), before the pairwise call: list every fact,
chart, meaningful image and control (a sort, a filter, a toggle) in the before capture, and
mark each in the after: kept, replaced by a better one (name it) or lost. Anything lost
without a better replacement, or fewer meaningful visuals than before, is severity 3 and the
after loses the pairwise call, however much cleaner it looks. Fewer words is not a gain by
itself; round 2 passed this critic on cleanliness and the founder rejected it as "boring".

**B · Heuristics.** Nielsen's ten, each finding rated after the pass, 0–4:
0 not a problem · 1 cosmetic · 2 minor · 3 major · 4 catastrophe. Watch especially H2
(internal language), H4 (a state not on PromptPanel, a new pattern), H8 (paragraphs,
unrequested UI), H9 (errors without a way on).

**C · Fast-read tests** on the 1440 px light capture:
- **5-second**: from the first viewport, say what the page is and its primary action. If
  you cannot, severity ≥3.
- **Headings-only**: read only headings and first words; the gist must survive.
- **Blank screen**: list the screen's reader questions; for each, point to the visual that
  answers it in the first viewport. A question answered only by a plain table or text, or
  large empty regions where a visual could answer one, → severity 3. A state on a plain card
  where a PromptPanel variant belonged → H4, severity 3.
- **Removal**: for each lede, caption, badge, pill, card, icon tile and paragraph, name its
  job and delete it mentally. Clarity improves or nothing is lost → finding "remove".
  Never "remove" a chart, legend, axis or control that carries information: a confusing
  chart gets "redesign legible".

**D · Finance and behaviour.** Every change has a base and a period; every score has a
scale, a date and a peer reference; red only for losses, with a sign; long default range;
missing never shown as 0; no streaks, confetti, leaderboards, flashing or movers hero; value
shown before any invite or locked gate. The PromptPanel `error` status colour is part of
the component contract; do not flag it.

**E · Walkthrough** (new flows only): for each step of the top task, the four questions:
will users try the right thing, notice the action, connect it to the result, see progress?
Any "no" fails the step.

## 4. Findings

Each finding: id · screen · viewport · theme · region (where on the capture) · heuristic or
design-system rule · severity 0–4 · standard → gap → one fix. Before reporting, try to
falsify it: check the code path and the runtime doc. A finding with no region is dropped.
Report at most 8, grouped by root cause, ending with the single removal that would improve
the page most. Do not guess whether AI wrote something; judge the screen.

**Blocking**: any consolidated finding rated 3 or 4, any screen that loses the pairwise
comparison, any failed walkthrough step, any scripted check failing. At most two fix rounds,
then escalate with the open findings.

## 5. The contact sheet (the only thing the founder sees)

One page: before/after pairs in a grid (light/dark × mobile/desktop), at most one line per
screen, the consolidated findings rated 2 or higher, and **at most three decisions**,
each phrased as a choice with your recommendation. No prose essay.

## 6. Learn from each verdict

The coordinator, not the critic, records this. Each founder verdict (accept, change,
reject, with the one-line reason, verbatim) becomes a **dated** entry: a rule in
finance-frontoffice `docs/design/`, or in the copy lint when code can check it, and a
calibration example in [references/calibration.md](references/calibration.md) through a
catalog change. Do this before the next wave starts.
