---
name: healthchecks-io-job-alerting
description: Use when wiring scheduled jobs, backups, restore tests, or deploy events to Healthchecks.io pings, or diagnosing Healthchecks notifications that were missing, unexpected, or never delivered.
---

# Healthchecks.io job alerting

Behaviour learned wiring backups, restore tests, a source-backup job, and a deploy-event channel
to Healthchecks.io. The ping URL is a credential: store it where only the job's identity can read
it (for example a protected environment file, secret manager, or CI secret scoped to the
relevant job and authorised identities). Masking only affects log presentation; it does not
restrict which jobs or identities can read the value. Existing authorisation applies within
its scope; obtain it when missing before changing protected paths. Never put the URL in a
repository, log, ticket, or chat.

**Evidence scope.** One Healthchecks.io account: five checks wired in 2026-09; an alert-noise
investigation and new checks in 2026-11. Confirm plan limits and current API behaviour for your
account.

## Two different kinds of check

- **Dead man's switch** — the job pings on success; a missed ping past period plus grace alerts.
  Good for scheduled jobs: a job that never runs is itself the alarm. Send a `/start` ping so the
  grace is measured from the real start, then success or `/fail`.
- **Explicit alarm** — pings arrive only when something happens (a failed deploy, a prolonged
  deferral), so silence is the normal state, not a signal. With a normal period such a check
  goes "down" on its own for lack of pings. One account used the largest allowed period and
  grace in the recorded setup. That is
  historical evidence, not a reliable permanent event-only mode: finite values only postpone
  silence-based alerts. Before using Healthchecks for event-only delivery, establish the
  account’s documented behaviour and test silence, explicit failure, recovery and repeated
  events in a disposable authorised check. If no suitable configuration is established,
  report that limitation and propose an appropriate event channel; do not claim a verified
  account configuration or change scheduling/pausing to silence alerts by assumption.
- **Never make one check do both.** If you need to know that a sender is alive *and* receive
  its events, give it a dead man's switch with a real period plus a separate explicit-alarm
  check.

## Delivery traps (observed; confirm against current docs)

- **Validate the documented response, not HTTP success alone.** In the recorded account, a
  rejected/rate-limited ping returned HTTP 200; current hosted Pinging API documentation
  instead lists HTTP 429 for rate limiting and HTTP 200 with body `OK` for success. Implement
  the contract for the actual service/version, including status and expected body, and test
  rejected responses. Do not generalise the older account observation to every instance.
  For a best-effort signal, logging the rejection may be enough; if
  losing the event matters, keep it in a local outbox and retry, delivering entries in order,
  under a lock, and quarantining malformed entries instead of retrying them forever. The outbox
  location, format, and retry cadence are workspace decisions — confirm them with the user
  rather than inventing them.
- **Only state transitions notify.** A success ping on an already-green check produces no
  notification; so does a second failure on an already-red check. If people need to know an
  action *completed*, send a success ping on completion and check the event log. The log can be
  read from outside the host through the dashboard or the API, but only with an account or API
  key that has access to the project; confirm who holds that access before relying on it.
- **Grace does not delay an explicit `/fail`.** A monitor that sends `/fail` when its own
  observation fails (API unavailable, timeout) alerts at once, however long the grace. Decide
  whether an unavailable observation is an immediate failure or only counts when repeated, and
  test that behaviour.
- **Orphaned checks.** When a monitor or job is retired, pause its check in the same piece of
  work if you are authorised to change the Healthchecks project; otherwise propose the pause to
  whoever is. Record why; a red check with no sender trains people to ignore alerts. Also confirm
  whether what it covered is now left without any check.
- **Ping URLs pasted into a chat or ticket are exposed.** Anyone holding one can send false
  success or failure. A check's UUID cannot be changed: rotation means a new check and an
  updated sender. Plan the rotation, carry it out only with authorisation to change the project
  and the sender, and do not copy the URL anywhere else.
- Signal completion as well as failure. A channel that only reports failures leaves the operator
  unable to tell "done" from "silently stuck".

## Locate noise from the provider's history first

When people complain about noisy or flapping alerts, find *which* check flips before changing
any code. Reasoning from the code first pointed at the wrong check in the recorded case: the
deploy check everyone suspected had 2 flips in two weeks, while two host-monitor checks with a
1-minute period had more than 130 each.

- A **read-only API key** is enough: list the checks (`GET /api/v3/checks/`) and, for each,
  its state changes (`GET /api/v3/checks/<unique_key>/flips/`). With a read-only key the list
  returns a `unique_key` instead of the UUID and ping URL. Count flips per check and per day.
- A read-only key **cannot read ping bodies**: the pings endpoint needs the full-access key.
  Decide whether the bodies are needed before asking for that key; flip counts and timing
  usually locate the noisy check.
- Keep the read-only key in the same kind of protected store as other credentials; it still
  reveals check names, schedules and history.

## Monitors that hold back transient observation failures

A monitor that tolerates a few failed observations (API timeout, probe error) before alerting
must, for each held-back cycle, send **neither `/fail` nor a success ping**. A success would
clear a real DOWN that another cycle reported; a `/fail` alerts at once (see above).

Silence is then measured by the check: the longest run of held-back cycles times the monitor
interval must stay **below the check's period plus grace**. Otherwise the check goes down from
silence before the monitor decides, and the hold-back threshold is meaningless. Test the
boundary: N−1 held cycles stay green, the next real failure sends `/fail`, recovery sends
success.

## Creating checks

Create, pause or rotate checks only when you have explicit authorisation to change the
Healthchecks project and a full-access key has already been provided for that work. Then use the
Management API, writing the returned ping URL straight into the sender's protected configuration
without printing it.

Without that authorisation or key, do not ask for the full-access key or broaden your own access
just to create a check. Hand the authorised person the check specification (name, schedule,
grace, channels) and ask them to create it through the API or dashboard and write the ping URL
directly into the sender's protected store. Do not create a check in the dashboard and paste its
URL into a chat or ticket to hand it over.

## Failure bodies

A `/fail` ping can carry a diagnostic body. Build it from a whitelist of safe fields (component,
revision, state, sanitized error code), cap its size, and never include environment dumps,
connection strings, or raw stderr that could contain secrets.

## Ownership

Every alert needs an owned response path. If all checks deliver to one person, record that as an
explicit single point of failure and decide on a second recipient or channel; a detector whose
signal nobody reads is indistinguishable from no detector.

## Current references

Checked 2026-10-20 (Management API endpoints for checks and flips used 2026-11): [Management API](https://healthchecks.io/docs/api/), [Pinging API](https://healthchecks.io/docs/http_api/),
[check schedules](https://healthchecks.io/docs/configuring_checks/), and
[reliability tips](https://healthchecks.io/docs/reliability_tips/). Self-hosted versions and
account settings may differ; no account was accessed or configuration verified for this revision.
