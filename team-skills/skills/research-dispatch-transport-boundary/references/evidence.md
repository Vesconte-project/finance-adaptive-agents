# Origin case, primary documentation and epistemic status

Read for the reasoning behind the recommended path and its limits. This file describes
one anonymized source design (recorded 2026-10) as provenance, not as requirements for
another workspace. Its source observations were not reproduced by later reviews.

## The source design, anonymized

- A FastAPI backend already owned the durable job, quota reservation and lease state.
  It published job references through a transactional outbox to Celery on RabbitMQ
  quorum queues, using `SKIP LOCKED` with send/confirm inside the open DB transaction.
- The worker API offered authenticated claim-by-job-ID, heartbeat, events, variants,
  complete and fail. It had no claim-next endpoint.
- Scheduler recovery re-published fresh job references through the outbox. Removing the
  broker therefore also meant replacing that recovery path, not only the consumer.
- Unrelated billing reconciliation tasks shared the same broker. A migration cannot
  delete the broker and forget those consumers.
- The worker supervisor received an ID and then called claim. Accepting a lease grant
  from a pull endpoint needs an explicit boundary change so it does not claim twice.
- The local compose file declared container memory limits. A declared limit is not
  measured RSS, and production installed state was not examined.

These were Git-source observations, not proof of running deployments, functional
workload or end-to-end testing.

## Primary documentation and what it actually proves

- PostgreSQL 16 `FOR UPDATE SKIP LOCKED` explicitly permits queue-like use but yields an inconsistent view, not strict FIFO: https://www.postgresql.org/docs/16/sql-select.html
- PostgreSQL 16 LISTEN has an initialization race and is a signal, not a durable work record: https://www.postgresql.org/docs/16/sql-listen.html
- Celery 5.6 quorum support (introduced in 5.5) requires confirmation publishing and QoS care; this **does not certify** a given Celery + RabbitMQ combination in the target environment: https://docs.celeryq.dev/en/v5.6.3/userguide/configuration.html
- Cloudflare Queues supports HTTP pull consumers external to Workers, but that is a **different managed product** from in-house FastAPI HTTPS pull: https://developers.cloudflare.com/queues/configuration/pull-consumers/
- Quorum queues provide node-failure tolerance only with sufficient replicas/nodes; a single-node configuration does not create HA: https://www.rabbitmq.com/docs/quorum-queues

## Decision rationale and falsification

In the source case, the PostgreSQL + HTTPS pull path was driven by an **existing** lease
authority, low expected demand, no external clients to migrate, limited host resources
and optional future remote workers. A broker may be justified later, but the trigger is
**observed bottlenecks or delivery requirements**, not organisation size or a planned
worker count alone. Worker count, network topology and DB read/write load need
representative measurements before asserting safe scale.

Verify with independent tests and authorized production-like runs. Revisit this Skill if
schema/SDK versions, requirements, queue semantics or real traffic contradict these
assumptions. Do not repeat vendor performance examples as your own measurements.

PostgreSQL 16 SELECT/LISTEN documentation rechecked 2026-10-19. Other vendor/version
claims above remain historical pointers requiring refresh for the chosen implementation.
