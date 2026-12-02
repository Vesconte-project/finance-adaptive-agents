# Our measurements

One entry per comparison on a real unit. Add the entry the day the unit closes, from the unit's
report and the critic's verdict, not from memory. Fields: date, unit and repo, which model, provider
and effort ran each arm, calls and typical context (tokens), total tokens, fix rounds, critic or
check verdict, cost estimate, caveats (what differed between arms: brief, scope, critic, time of
day). A single run is an observation; do not change the table on one entry.

Cost estimate = input tokens at the cache-read price + fresh input + output, at the model's list
price ([evidence.md](evidence.md) section 1); say so when it is an estimate.

| ID | Comparison | Metric | Status |
| --- | --- | --- | --- |
| M1 | Frontend fix unit (listing-states round-3 fix): Sonnet 5.5 high (`standard-reasoning`) against Opus 5.5 high (`strong-reasoning`) | Fresh critic verdict, rounds, tokens | **observed once** (2026-12-02), not a fair comparison; see below |
| M2 | Frontend build of one page: Sol 6.2 high against Opus 5.5 high, same brief, critic from the other family | Critic findings, founder verdict, tokens | To run |
| M3 | Visual critic on one SHA, against the calibration set: Opus 5.5 high against Sonnet 5.5 high, Astra 6.2 high and Terra 6.1 medium | Agreement with recorded founder verdicts, false alarms; settles `vision-judgement` | To run |
| M4 | Code review on the same diff with known defects: Opus 5.5 high against Astra 6.2 high | Defects found, false positives | To run |
| M5 | Mechanical fix round: Sol 6.2 medium against Sonnet 5.5 medium against Haiku 5.5 medium | Passes on the first CI run, tokens | To run |
| M6 | One declared hard unit at `deep` against `extended` | Critic verdict, tokens | To run, only with a stated reason |
| M7 | Backend unit on finance-data-ops: Sol 6.2 high against Astra 6.2 high | Tests, review findings, tokens | To run |
| M8 | Copy pass: Opus 5.5 medium against Sonnet 5.5 medium against Astra 6.2 low | Lint pass, founder acceptance; settles `concise-writing` | To run |
| M9 | Cheap read on log triage with planted facts: Luna 6 medium against Haiku 5.5 medium | Facts recovered, tokens | To run |
| M10 | One coding unit: Opus 5.5 medium against Fable 5.2 high against Astra 6.2 high (there is no public Opus row below max) | Tokens, rounds | To run |

These comparisons name today's models because they test Layer 2. When a model is replaced, keep the
row and its result, and add the successor as a new arm.

## M1: listing-states round-3 fix, Sonnet 5.5 high instead of Opus 5.5 high (observed once)

Started 2026-12-01 by the orchestrator at the founder's request. Recorded 2026-12-02 from the
orchestrator's report and the critic files.

Recorded before the result, so it can be falsified:

- Public evidence for Sonnet: Anthropic says Sonnet 5.5 is "strongest at well-scoped everyday
  tasks, fixing bugs" and "a sharp eye for design", and scores within 2 to 3 points of Opus 5.5 at
  `max` on CursorBench, OSWorld and GDPval-AA.
- Public evidence against: on FrontierCode 1.1 (would a maintainer merge the change) Sonnet 5.5 at
  `max` scores 46.2 against Opus 5.5's 54.4, an 8-point gap; on the Artificial Analysis index at
  `high`, Sonnet 5.5 scores 41 and Opus 5.5 52 (Opus at `medium` 48); in the Coding Agent Index Sonnet is only listed at `max`
  (56.3, $11.40, 87 minutes, 26M tokens).
- Prediction: the fix is well scoped, so Sonnet 5.5 high passes the critic in at most the same
  number of rounds as the Opus 5.5 high baseline, at up to 50% lower list-price cost if token counts
  are equal. If Sonnet needs one more round or uses more tokens, the saving disappears (at `max`
  Sonnet used 26M tokens per task against Opus's 16M in the coding index).
- Decision rule: Sonnet 5.5 high becomes the default for row 3 fix rounds (not new builds) only if
  two units in a row match the Opus baseline on rounds and verdict.

| Arm | Model · effort | Rounds | Critic verdict (SHA) | Tokens (calls × context) | Cost estimate | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| A | Sonnet 5.5 · high | 1 fix round, then one copy-only round | BLOCK on `ac5e5b1` (fresh critic): V1 severity 3, "today" wording for last-session figures on Valuation (FV-22), plus V3 and V4 at severity 2. All three were on surfaces the fix brief never specced. After the copy round, PASS on `ac912d6` | About 5M for the fix round (orchestrator's figure) | Not computed | Most of the code already existed from earlier Opus rounds, so the round was small |
| baseline | Opus 5.5 · high (earlier rounds of the same unit, or the closest comparable unit) | Earlier rounds of the same unit | Not re-measured | Not comparable: those rounds built the code | — | — |

**Reading.** This is one observation and not a fair comparison: the Sonnet arm patched code that
earlier Opus rounds had written, so 5M tokens is not comparable with a build round. The critic's
BLOCK came from wording on surfaces outside the fix brief, not from a defect in the patched code,
so it neither confirms nor refutes the prediction. Per the decision rule, the row 3 default does not
change. The next listing-type fix unit should run both arms on the same brief.

## Other comparisons

M2 to M10 are listed in the table at the top. Copy the entry template above, one heading per
comparison, when they run.
