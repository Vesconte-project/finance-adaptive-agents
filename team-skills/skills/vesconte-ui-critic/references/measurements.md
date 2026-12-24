# Measurements and leak test for a critic

Capture and measure on the exact SHA you review. Write each number on the sheet with the
viewport and theme it came from. The repo's harness and specs are runtime truth
(finance-frontoffice `AGENTS.md`, `docs/design/playbook.md`, `e2e/`); this file says what to
measure and when it fails.

## Where captures come from

In order of preference: the running app on the branch against the fixture backend; a
read-only export of the branch (the real page and components, with auth bypassed for the
fixture only); the builder's e2e run, re-run by you. Label each capture with its source. A
simulation (for example a proposed dim value drawn over a capture) is labelled "simulated".
`/qa/states` reviews the state catalog only; a state on a real route is captured on that route.
Effects that sit over a page (the header backdrop, an overlay) are captured over a real
content page, never an empty test page.

## Sticky, pinned and fixed elements

At 320×568, 360×640, 375×667 and 390×844, activate the element (pin, open, scroll) and read:

```js
const panel = document.querySelector('<sticky selector>').getBoundingClientRect();
const row = document.querySelector('<the element the reader acted on>').getBoundingClientRect();
({ share: panel.height / innerHeight, rowVisible: row.top >= panel.bottom && row.top < innerHeight });
```

Severity 3 when the share is above about 0.45 or `rowVisible` is false at any of the four
sizes. Also check: the header returns on scroll-up; there is a visible way to undo (unpin);
the panel's height does not jump on activation; rows passing under it do not show at the
gutters. Round 3 history: the builder measured at 390 only; at 375 the strips covered 85 %.

## Overlays, dims and blurs

Pick body text under the effect at the top and at the bottom of its gradient. Compute the WCAG
contrast ratio of the text on its background with and without the effect and report the drop
in percent, per theme. Severity 3 when the intent is "discreet" and the effect reads at a
glance, or when one theme loses far more than the other: the first dark backdrop cut the top
text's contrast by 67 % against 20 % in light. A light-theme blur can read as grey haze; say
so (calibration 2026-11-09, washes read as haze). Check reduced motion, reduced transparency,
forced colours, weak-device fallbacks and the frame cost over a canvas that keeps animating.

## Keyboard and touch

For each action on the screen, record `document.activeElement` afterwards. `<body>` is
severity 2 (WCAG 2.4.3). Tab past the last item of an open menu must close it; Escape closes
without acting on the page. Touch targets under 24 px are severity 2 (WCAG 2.5.8); 44 is
preferred. A control that only works on tap needs a visible cue on touch.

## Leak test for a locked or invite preview

1. Confirm the fixture backend holds canary rows for the gated endpoint (values found
   nowhere else). If not, ask the builder to add them; without canaries the check is
   "Not verified".
2. Put a request log at the backend proxy. Signed out and on a free account: the gated
   endpoint is never requested; only what the reader is entitled to (a count, a summary).
   If an audience cannot run in a browser (the specs do not run Clerk), mark it "Not
   verified" in the browser and name the test that covers it instead.
3. Search for every canary in the server HTML, the flight data (`self.__next_f`), every
   response body and the DOM, including `aria-hidden`, `inert` and blurred nodes; then remove
   the blur and mask in devtools and look.
4. On an entitled account, every canary arrives. If not, the test cannot fail and proves
   nothing.
5. Check that the fake picture never puts invented values beside a real identifier.

Any canary found, or the gated endpoint requested for an unentitled reader: severity 4.

## Columns of values

Draw the column with the longest real values, in the site's own font, at 390 and 320 px: a
six-digit price (`$716,097.32`), a two-letter currency prefix (`HK$1,629.94`), a currency in
millions. Neighbouring cells that touch cannot be read → 3. In one board these overlapped by 4 px
at 390 and 10 px at 320, while the author had tested only short currencies (critic finding,
2026-12-23). Also check the smallest values: two decimals can round a real difference to zero.
The two ends of a scale printed under a column title read as values of the table; label them or
move them to the axis.

For each empty cell, ask whether any item can ever fill it. A reason such as "needs more days" on
a cell that no item can fill is false → 3.

## Contract truth

For each derived visual, write the source: the response field, or the file and line of the
gating code. A colour or word the backend does not send (green "Positive" for `ok`), a value
from another moment (today's threshold on an old alert), a count over a list that is paged,
or a table that is not the gating code: severity 3.

## Privacy of captures

Before a capture leaves you, look for a public IP, a city, a device list, a real name or an
email. Clerk's Security tab lists active devices with IP and city. Redact, or capture with a
fixture account.
