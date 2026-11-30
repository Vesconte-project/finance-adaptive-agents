# Calibration set: founder verdicts

Read these before critiquing. Agreement with past founder verdicts is the critic's test:
before a wave, check your pairwise calls against the entries below; if you would have
passed a rejected screen, tighten your reading before trusting your findings.

Format for new entries: date · screen · verdict · founder's reason (verbatim, original
language) · rule it produced · where the rule now lives.

## Accepted

**2026-10-07 · light theme and homepage network** · accepted
Neutral-paper light mode: white panels on a neutral grey page, near-black ink, one blue
accent. Network: ETF nodes in the accent, light fading along links, no glow (choice H9);
faint universe behind ticker pages (choice B).
Rule: `design-system.md` colour roles and network section.

**2026-11-04 · Financials flow and selected history** · accepted (founder-requested)
Sales in the theme accent, positive results `--up`, costs/taxes a soft terracotta derived
from `--down`; terracotta marks a category, not a worsening; negative results keep the full
down colour and their sign; missing inputs neutral and dashed; zero is a value.
Rule: `design-system.md`, scoped exception. Calibration point: colour on marks with a
meaning, never decoration.

**2026-11-09 · Fundamentals measure colours** · accepted, with one rejection inside
One colour per chapter, latest year in full, earlier years mixed into mid grey, colour on
marks and hairlines, never on areas, solid panels, hairlines between chapters.
Rejected inside the same review: background washes (they read as haze, per
`design-system.md` wording).
Rule: `design-system.md`, scoped exception. Calibration point: a wash or tinted area is a
regression even when it "adds identity".

## Rejected

**2026-11-30 · redesign wave 1 (states, personal area, markets, signals)** · rejected
Founder's reasons (30/11): pages read as a "slop website", full of explanatory paragraphs;
copy leaked internals and justified itself; a new empty/error pattern was invented instead
of reusing PromptPanel; review was tests and contrast only.
Representative strings a critic must have blocked:
- "Signal monitoring is moving onto the scorecard readings rather than being bolted onto
  the old screener." (H2 internals, self-justification; severity 3)
- "Until it is worth reading, this page shows no numbers we do not stand behind."
  (explains absence; severity 3)
- "Its price and figures did not arrive, so this page shows nothing rather than an
  incomplete company. Try again in a moment." (banned "rather than", repeats the button; 3)
- Watchlist subtitle "The companies you saved, each read on five research dimensions. Open
  one for its full research." (H8, a lede that describes the page; 3)
- `UnpublishedPage` with route rows, the re-skinned `EmptyState` with a new
  `building | unavailable` status, `AvailableRoutes` (H4, a new state pattern beside
  PromptPanel; severity 4, blocks)
Rules produced (founder decisions, 2026-11-30): approved copy budgets and banned terms;
PromptPanel as the only state pattern (dialog/page/inline; loading → error → empty →
content; missing never 0); a site-wide copy lint; this critic and the review loop.
No accepted rewrite of these states exists yet. Proposed rewrites are not calibration data
until the founder rules on them. Any breach of an approved budget or banned term is at
least severity 3.

## Gaps

No founder verdict yet on a screen built under these Skills. The first contact sheet's
verdicts are the next entries.
