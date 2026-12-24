---
name: vesconte-ui-critic
description: Use when reviewing Vesconte frontoffice screens built by another agent before the founder sees them. A separate, skeptical, read-only evaluator with fresh context that captures the screens itself and re-runs skipped tests, runs scripted checks first, compares after against main and every earlier round (less information or fewer meaningful visuals fails), measures what eyes miss (phones 320 to 390 with sticky elements, contrast lost under overlays per theme, focus after actions), checks that visuals come from the contract and that locked previews carry no real data (proxy log, canaries), rates Nielsen findings 0–4 (3–4 block), runs the 5-second, headings-only, blank-screen and removal tests, calibrates against dated founder verdicts and returns one contact sheet with at most three decisions. One pass covers one SHA. Not for the builder reviewing its own work, and not a substitute for the founder's verdict.
---

# Critique Vesconte frontoffice screens

The decision this Skill changes: **nothing reaches the founder on the builder's word.**
Agents grading their own work "reliably skew positive"; a separate evaluator tuned to be
skeptical is far more tractable (Anthropic). The wave the founder rejected on 2026-11-30 was
checked by tests and contrast only. In round 2 (2026-12-01) a critic passed a watchlist the
founder then rejected as "boring". Across rounds 2 and 3 critics blocked eight times on things
the builders had not tested or measured, and the wave the founder accepted came out of those
blocks.
Sources: [references/sources.md](references/sources.md). Calibration set:
[references/calibration.md](references/calibration.md). Measurement and leak-test recipes:
[references/measurements.md](references/measurements.md).

## 0. Independence

- You did not build or write these screens and you have no context from their session.
  If you did, stop: say a separate critic is needed.
- Cost: capture once, assemble the contact sheet, view it once; no Monitor or polling; logs go to files and are grepped. Report approximate token use.
- Read-only. You never edit the code or the copy; you return findings.
- **Capture it yourself.** Builder screenshots show what the builder chose to show: in round 2
  the locked ranking "never rendered in any capture", and error pages came from a QA page,
  not the real route. Capture from the running app on the exact SHA, or from a read-only
  export of it against the fixture backend; label anything simulated.
- **Re-run the builder's tests, including the skipped ones.** A skipped test is "Not
  verified". The round-2 states builder skipped the spec that the critic ran and failed
  (a double Escape left the atlas panel open).
- **One pass covers one SHA.** After a fix round, a new critic with fresh context re-verifies
  every earlier finding by id (fixed ✓ / not fixed ✗, with evidence) and looks for new ones:
  the watchlist A2 fix held at 390 px and a fresh pass found it broken at 375. A final sheet
  says which screens have no critic pass on the integrated head.
- Where the budget allows, run 2–3 critics independently (fresh context, no sharing until
  consolidation); the mean of three severities is enough (Nielsen). A single critic's sheet
  says "single critic, first pass".
- Your output is a first pass. LLM critics found about a fifth of expert issues with about a
  quarter false positives in published tests; the founder decides.

Runtime truth: finance-frontoffice `origin/main` `docs/design/design-system.md` and
`app/globals.css` (identity, States, scoped exceptions, copy budgets),
`components/ui/PromptPanel.tsx` and `lib/state-copy.ts` (state contract and words),
`docs/design/founder-verdicts.md` (dated verdicts) and `docs/design/playbook.md` (process).
Cite these files, not memory.

## 1. Scripted checks first (no model judgement)

Run, and stop with "back to builder" on any failure, before spending a critic pass:

- `npm run verify`, the copy lint (`tests/site-copy-lint.test.ts`, no file worse than its
  baseline) and the relevant browser specs, with nothing skipped that applies;
- console errors; horizontal overflow at 320 px; contrast specs already in the repo.

If a lint is missing, do it by hand and say so: count rendered words against the budgets in
`design-system.md` "Copy" and search the visible strings for the banned phrases; search the
diff for new components named `*Empty*`, `*Error*`, `*Unavailable*`, `*Unpublished*`,
`*Locked*` that are not PromptPanel. Any breach of an approved budget or banned term is
severity 3 or higher.

**Locked previews carry no real data** (founder, 2026-12-01). For every locked or invite
block with content behind the panel: with a request log at the backend proxy, signed out and
on a free account, the gated endpoint is never requested; none of the fixture's canary rows
appears in the server HTML, the flight data, any response, or the DOM (hidden, inert and
blurred nodes included, and with the blur removed); an entitled account does receive them,
which proves the check can fail. Real data present → severity 4, blocks.

**Captures carry no personal data**: no public IP, city, device list, real name or email
(Clerk's Security tab shows IP and city). Redact before anything leaves you.

## 2. Inputs you need

Your own captures of every changed screen at 320×568, 360×640, 375×667, 390×844 and
1440×900, light and dark, each forced state (loading, error, empty, content) and each
audience (signed out, free, Pro) where the page differs, over real content pages. The before
set is main **and every earlier round the founder saw** of the same page. For pass H, also
capture the path in order: the account menu opened, the section home, the object and its child,
with the parent chrome above the unit. A state you could not force is "Not verified", never "fine".

## 3. Passes

**A · Before vs after (pairwise, no absolute scores).** For each screen: is the after
better than the before? Forced choice (after / before / tie) and one sentence naming the
gain or loss in hierarchy, density, first glance and fit with `design-system.md`. Never a
score out of 10: designers agree poorly on absolute quality (α 0.37), and an off-the-shelf
model was near chance even on pairwise choices.

**Information inventory** (founder, 2026-12-01), before the pairwise call: list every fact,
chart, meaningful image and control (a sort, a filter, a toggle) in main and in each earlier
round, one column per round, and mark each in the after: kept, replaced by a better one (name
it) or lost. Anything lost without a better replacement, or fewer meaningful visuals than any
earlier round, is severity 3 and the after loses the pairwise call, however much cleaner it
looks. Round 2 passed this critic on cleanliness and the founder rejected it as "boring".

**B · Heuristics.** Nielsen's ten, each finding rated after the pass, 0–4:
0 not a problem · 1 cosmetic · 2 minor · 3 major · 4 catastrophe. Watch especially H2
(internal language), H4 (a state not on PromptPanel, a new pattern, two terms for one thing),
H8 (paragraphs, unrequested UI), H9 (errors without a way on).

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

**D · Chart legibility.** Every glyph has a key on screen; missing is off the scale, never at
0; nothing is lit on load without a reader action; numbers on a fixed baseline; the filled
share looks bigger than the empty one in both themes; reference marks are labelled. Try the
smallest and largest realistic counts. A failure that makes a value misread is severity 3.

**E · Measurements** (recipes in the reference). A sticky or pinned element over about 45 % of
the viewport, or covering the element the reader just acted on, at any phone size → 3. An
overlay, dim or blur that costs one theme far more text contrast than the other, or that
reads at a glance where the intent is discreet → 3. Focus lost to `<body>` after an action,
Tab leaving an open menu, touch targets under 24 px, a label truncated at some width → 2.

**F · Contract truth and finance.** For each derived visual (tone colour, category,
threshold, rank, count, comparison row), find the field the contract serves or the code that
gates it. One that is invented, inferred or out of date (green/red "Positive/Negative" on a
backend `ok | warn | bad`; today's threshold on a past alert; a plan table that is not the
gating code) → 3. Then: every change has a base and a period; every score a scale, a date and
a peer reference; red only for losses, with a sign; long default range; missing never 0; no
streaks, confetti, leaderboards, flashing or movers hero; value before any gate. The
PromptPanel `error` colour is part of the component contract; do not flag it.

**G · Walkthrough** (new flows, per audience): for each step of the top task, the four
questions: will users try the right thing, notice the action, connect it to the result, see
progress? Any "no" fails the step. A signed-out action that leads back to the same lock or to
an unpublished page fails.

**H · Information architecture** (every unit, not only new flows). A unit can win A against its
before and still break the site: the before can share the same flaw.

1. **Count the navigation rows** between the site header and the first content on each capture:
   tabs, link bars, segmented switches that change the page. Two rows of the same control style,
   or three rows of any style → 3. Name the object each row belongs to from the capture alone; if
   you cannot, that is a finding too.
2. **Sweep every label site-wide.** List each nav label, tab, page title and status word on the
   changed screens. Search the site's navigation sources (the header menus, every nav component,
   every tab item list, page titles, the footer) for the word and its stem. One word names one
   object and leads to one route; the same label pointing at two places or two kinds of content
   → 3. Put the table in the report.
3. **One object, one home.** For each object on screen (an alert, a run, a check), list every
   place that lists or configures it. A second list is a finding unless it is a filtered link
   into the first.
4. **Walk the path, not the screen.** Read the captures in order from the opened account menu
   to the section home, the object and its child. A unit handed over without its parent chrome
   and the open menu is "Not verified" for IA, never "fine".
5. **One thing, one name, one mark.** Along that path, flag any object with two names and any
   mark with two meanings (a dashed ring meaning "Partly" on one tab and "Cancelled" on the
   next) → 2, or 3 when it sits in navigation.
6. **A control with one option does not render** (FV-29). A tab row, segmented control, select
   or switcher with fewer than two options on screen → 3: with one option the page title says
   where the reader is. A control that changes some content (a detail level, a "New …" action)
   placed in a section's navigation instead of next to the content it changes → 3. Check every
   audience: a row with two tabs for admins can have one for everyone else.

**I · Tools the reader sets** (a sort, a filter, weights, a builder). Items 2 to 5 come from one
independent review of one design, 2026-12-23: critic findings, not founder verdicts. The
severities are proposed here; that critic gave none.

1. **Blank means blank.** Rule from the brief, not a critic finding: only when the brief says the
   reader decides and the site gives no view. Then order, direction and weights start empty, with
   no filled example or "popular" mark → 2, and the way in and the next page do not decide for
   them. Other tools keep their defaults.
2. **Test each generated sentence at the edges**: ties, a missing value, a group of one. "Higher
   than 24.3%" is false when others share the value; use the share strictly below and "Same as
   {n} others" → 3.
3. **Half a step never erases a whole one.** Adding a second criterion emptied a valid order. Keep
   the last valid result until the new criterion is complete, and mark its column "Not counted".
4. **Measure where the results start** at 390×844. Here it was at 790–840 px with two criteria and
   915 px with three, so no row was in sight → 3. The action that leads to the result is at least
   as visible as "Save". The phone result still names direction and period; without them a long
   bar reads as "good".
5. **An unknown term gets one line on how it is calculated**, never on which way is better.

Why pass H (2026-12-02): critics passed a thesis page with two stacked tab rows and an "Alerts"
tab that collided with the site's Alerts, because each judged one unit against its before and
both versions had the flaw. See the calibration set.

## 4. Findings

Each finding: id · screen · viewport · theme · region (where on the capture) · heuristic or
design-system rule · severity 0–4 · standard → gap → one fix. Before reporting, try to
falsify it: check the code path and the runtime doc. A finding with no region is dropped.
Where a fix is a value (a dim, a size, a threshold), propose the number and, if you render
it, label the render "simulated". Report at most 8, grouped by root cause, ending with the
single removal that would improve the page most. Do not guess whether AI wrote something.

**Blocking**: any consolidated finding rated 3 or 4, any screen that loses the pairwise
comparison, any failed walkthrough step, any scripted check failing. At most two fix rounds,
then escalate with the open findings.

## 5. The contact sheet (the only thing the founder sees)

One page. Header: branch @ SHA, critic Skill revision, date, capture source, verdict
(PASS / BLOCK). Then before/after pairs in a grid (light/dark × phone/desktop, real pages),
at most one line per screen, the information inventory table, the consolidated findings rated
2 or higher, prior findings re-verified by id, and **at most three decisions**, each a choice
with your recommendation first. Answer the open questions the orchestrator passed you as
decisions. An integration sheet across several units may carry up to five. No prose essay.

## 6. Learn from each verdict

The orchestrator, not the critic, records this, the same day: each founder verdict
(accepted, rejected, adjusted or a direction, with his words verbatim) becomes an entry in
finance-frontoffice `docs/design/founder-verdicts.md`, a rule in `docs/design/` or in a lint
or test when code can check it, and a dated calibration example in
[references/calibration.md](references/calibration.md) through a catalog change. When the
founder contradicts a critic call, that contradiction is the calibration entry. Do this
before the next wave starts.
