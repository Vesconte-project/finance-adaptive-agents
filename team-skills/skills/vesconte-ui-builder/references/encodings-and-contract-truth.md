# Encodings and contract truth: worked examples (2026-11-30 → 2026-12-01)

These are the cases from the redesign wave that shipped in finance-frontoffice PR #156 and
that the founder accepted on 2026-12-01. The repo-side record is finance-frontoffice
`docs/design/founder-verdicts.md` (his words) and `docs/design/playbook.md` (method); this file
keeps the design reasoning a builder needs. Values (dims, blur, sizes) live in
`docs/design/design-system.md`; read them there.

## Watchlist: from a table to a legible picture

Reader questions the builder wrote down (round 3):

1. Where is each of my companies strong or weak?
2. How do my companies compare on each dimension?
3. Which is best and worst on each dimension?
4. Is the list balanced?
5. How does one company compare with the rest?

| Round | What it showed | Verdict / finding | Lesson |
| --- | --- | --- | --- |
| R1 (30/11) | five scores with bars, segmented sort, per-dimension dot strips, a how-to-read paragraph | founder liked the sort and the panel; the dot strips were "muito confuso" | keep the idea, redesign the chart |
| R2 (01/12) | copy at budget, sortable column headers, no chart, no segmented sort | rejected: "tao boring"; its critic had passed it | lost visuals are a regression |
| R3 A "Profiles" | segmented sort back; a 5-petal rose per row; a strip per dimension with range and named ends | critic BLOCK: A1 missing score drawn at 0; A2 rose without a key; A3 first row lit on load | a glyph needs a key; missing is off the scale; nothing lit without an action |
| R3 B "Matrix" | tiles filled by score, median row | critic BLOCK: B1 the white unfilled share made 22 look bigger than 88; B2 numbers rode the fill edge and zig-zagged; B3 the range was 10 px text, below the fold at 12 | figure and ground; fixed baseline; the founder-named chart must be in the default view |
| A2 | A plus B's median tick and "3rd of 11"; key rose V P H I M; strips above the list on phones, sticky when pinned | critic BLOCK F1: on a phone the pinned panel covered the tapped row and hid the header for good, with no unpin | measure what a sticky element covers |
| A3 | row scrolls below the panel, unpin chip, header returns on scroll-up, 44 px links, tap hint | critic BLOCK: fine at 390, but under ~380 px the stacked strips grew to 510 px and covered 85–100 % of the screen | test 320/360/375/390, not 390 only |
| A4 | one-line strips at every phone width; not sticky when taller than 45 % of the viewport; focus back on the rose after unpin | no critic (fix rounds used up); shipped, founder accepted the wave | escalate or bound the extra round explicitly |

What made A work: every question is answered in the first viewport by a mark, not a
sentence; the five numbers stay readable; the strip per dimension carries range, median and
rank; nothing is highlighted until the reader points, focuses or pins; a missing score was
shipped as "QAS —" and, after the founder chose the dashed mark (FV-19, 2026-12-01), is the
`MissingValue` mark with "Not scored" in its name, its tip and on a tap.

## Locked ranking: an overlay, not a card

The founder (01/12):

> possivelmente até diria que podia fingir que tem coisas escritas nos picks mas estão a
> baço porque temos o "pop up" por cima. […] mas aviso se fores para fazer isso, não podemos
> de todo chamar a api para este tipo de casos.

- The picture is generated in the browser from a fixed seed: six rows always, Latin
  placeholder words, symbols with a middle dot that no exchange lists ("KP·ZR").
- Signed out, the server asks only for the ranking's summary; the full ranking is never
  requested. The critic confirmed this with a request log at the backend proxy and 25 canary
  rows that never reached the HTML, flight data, responses or DOM, even unblurred. The
  signed-in free reader was covered by unit tests only, because the browser specs do not run
  Clerk: "Not verified" in a browser.
- The visited-companies limit did not get a fake picture: invented prices beside a real
  ticker would mislead anyone who removed the blur. It stays `inline`.
- The light theme needed more contrast in the picture so it did not read as haze.

## Header menu backdrop: discreet means measured

The founder (01/12): the page behind an open header menu should stay visible, blurred, with a
top-to-bottom gradient dim, "de forma discreta de forma a que só notas se tiveres a prestar
atençao". The first build used the same intent per theme and got very different results: the
dark dim cut the page text's contrast by two thirds, against a fifth in light. The critic
measured it and proposed a dark value with a similar perceived effect; the tuned values are in
`design-system.md` "Scoped exception — header menu backdrop". The screenshots had to be taken
over a real company page: the first ones over an empty test page showed "tudo a branco".

## Alerts: the colours said more than the backend knows

Questions: what fired, on which thesis or company, how strong against its rule, since when,
what to do. Encodings that held: a timeline by day; tone as ink shapes (✓ – ✕) with a legend
line "✓ 4 OK · – 4 Warning · ✕ 1 Problem"; a card per source with its 30-day rhythm; a 30-day
pulse of read against unread, which read faster than tone colour.

What the critic blocked (all severity 3):

- the backend's undocumented `ok | warn | bad` translated into "Positive / Mixed / Negative"
  in green and red, so "AAPL became flagged" looked like a buy signal;
- each alert drawn against the panel's current threshold, which an edit after the alert
  makes wrong; hidden until the alert carries its own;
- a source filter applied while the control still said "All".

Smaller ones: counts and a 7-day meter that assumed an unpaged inbox; a benchmark name taken
from today's thesis text beside a return from the last test.

## Account: the table must be the gating code

The first `/account` listed plan features from intuition: it missed AI research and Model Lab
(what Pro unlocks) and listed rankings that do not depend on the plan. The fix read each gate
in the code and made the Free vs Pro rows match it and `/pricing`. The Free upgrade became a
PromptPanel invite with the constellation and points, not a bare button over a table.
"Pro has no checkout yet." was dropped: it explained an absence that `/pricing` already states.

## Navigation: dead ends and audiences

- Signed-out locked ranking: "Sign in to open them with your plan." assumed a plan; a new
  visitor signed in and met the same lock. The approved free-weekly line came back with
  [See plans] [Sign in]; it shipped as "The weekly ranking stays free." once "ranking"
  became the one term.
- Links to unpublished pages (Signals) were hidden until the page is published, and old
  addresses redirect to the company page, instead of leading to a dead end.
- A menu with two items for the same place became a direct link.
