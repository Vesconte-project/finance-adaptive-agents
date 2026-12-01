# Capture matrix, measurements and leak test

Use with section 7 of the Skill. The repo's own harness, fixtures and specs are the
runtime truth (`npm run test:e2e:screenshots`, `e2e/fixtures`, `e2e/picks-gate.spec.ts`,
`tests/locked-preview.test.ts`, `tests/site-copy-lint.test.ts`); follow finance-frontoffice
`AGENTS.md` and `docs/design/playbook.md` for how to run them on this station.

## Matrix

| Axis | Values |
| --- | --- |
| Viewport | 320×568, 360×640, 375×667, 390×844 phones; 1440×900 desktop; 820 when the header or a breakpoint changes |
| Theme | light and dark, each judged on its own |
| State | loading, error, empty, content, and each gated state |
| Audience | signed out, free, entitled (Pro) where the page differs |
| Count | smallest and largest realistic data (e.g. 4 and 12 companies), one missing value |
| Baseline | main, and every earlier round of this page that the founder saw |
| Page | a real route with real-looking content; `/qa/states` only for reviewing the state catalog |

Name files so a critic can pair them: `<page>-<state>-<viewport>-<theme>.png`, before and
after in separate folders.

## Sticky, pinned and fixed elements

At each phone size, with the element active:

```js
const panel = document.querySelector('<sticky selector>').getBoundingClientRect();
const row = document.querySelector('<the element the reader acted on>').getBoundingClientRect();
({ share: panel.height / innerHeight, rowVisible: row.top >= panel.bottom && row.top < innerHeight });
```

Fail when the share is above about 0.45 or the acted-on element is hidden. Check that the site
header comes back on scroll-up, that there is a way to unpin, and that the panel's height does
not jump when it activates.

## Overlays, dims and blurs

Sample one body-text element under the effect, at the top and the bottom of the effect's
gradient, with and without the effect. Compute the WCAG contrast ratio of text against its
background each time and report the drop as a percentage, per theme. Both themes must look
equally discreet: noticed only by someone looking for the effect. 2026-12-01 example: the
first dark dim cut the top text's contrast by 67 % against 20 % in light and was blocked; the
critic's proposed dark value (about −34 %, from a simulated render) was adopted, and nobody
re-measured it after the fix. Also check: reduced motion (no transition), reduced
transparency and forced colours (no blur), weak devices (dim only), and a canvas that animates
under the effect (pause it, or measure the frame cost).

## Keyboard and touch

For each action (open, close, pin, unpin, mark read, apply or remove a filter, retry):
`document.activeElement` afterwards is the control, its result or the next logical control,
never `<body>`. Tab out of a menu closes it; Escape closes it without acting on the page.
Touch targets are at least 24 px (44 preferred) on a coarse pointer; a tap-only control
shows it can be pressed (a ring, a disc, a two-word hint on touch only).

## Leak test for a locked preview

1. Put canary rows in the fixture backend's gated response: values that appear nowhere else
   (distinct tickers, prices, dates).
2. For signed out and free: load the page; assert no canary in the server HTML, the flight
   data (`self.__next_f` payloads), any network response body, or the DOM, including
   `aria-hidden`, `inert` and blurred nodes.
3. For an entitled account: assert every canary arrives. Without this positive control a
   broken test passes.
4. Read the backend or proxy request log: the gated endpoint is never requested for an
   unentitled reader.
5. Remove the blur and mask in devtools: only placeholders show.

## Captures you hand on

- No public IP, city, device list, real name or email. Clerk's Security tab lists active
  devices with IP and city; redact before a contact sheet or PR, or use a fixture account.
- Say where each capture came from: the running app, a read-only export, an e2e run, or a
  simulation (and label simulations).

## Specs and CI

- A spec that only captures screenshots for review is opt-in, not part of CI.
- A signed-in spec that creates a Clerk user on every run is opt-in; CI keeps the
  signed-out checks. A cancelled shard leaks the users it created.
- Browser QA runs in shards against a time budget; adding specs can push it over. Check the
  slowest shard's time in the PR.
