---
name: canonical-team-skill-authoring
description: Use when proposing, creating, restructuring, validating, or retiring canonical shared team Skills in a Git-backed team-skills catalog.
---

# Canonical team Skill authoring

Use this Skill for the shared catalog, not for a one-off prompt, private helper, or generated
local Agent Skill. The goal is durable knowledge that materially changes another engineer's
decisions without accumulating a vague operational manual.

## Start with the catalog boundary

Confirm the target is canonical Git-backed team skills and inspect its catalog rules,
existing Skill descriptions, lifecycle model, and tests before editing. Preserve required
portable structure and safety constraints. Never add credentials, tokens or other secrets,
personal paths, or private endpoints to canonical packages. Add source archives, binaries or
executable helpers only when the target catalog's rules expressly allow that resource type;
if the rules are silent, leave them out and say so.

## Choose the right shape

For a proposed capability family or a catalogue restructuring, read
[references/catalog-design.md](references/catalog-design.md). For evidence quality, change
discipline, lifecycle/revocation, and validation, read
[references/evidence-and-lifecycle.md](references/evidence-and-lifecycle.md).
For a new, changing, or version-sensitive technology, read
[references/research-and-refresh.md](references/research-and-refresh.md).

Prefer one coherent Skill with progressive references over many near-duplicate Skills. Split a
reference into an independent Skill only when it has a distinct discovery trigger, materially
different authority or failure semantics, and its own evidence/test lifecycle.

## Preserve learned practice

Before drafting, state what decision this Skill improves beyond generally available product
documentation. Prefer non-obvious practice learned by operating, maintaining, debugging, or
comparing methods. Capture why the practice is preferred, when it applies, when it does not,
recognizable failure signals, and how to verify the result. Record the evidence and its version
or workspace scope when relevant. A single incident may justify a narrow safety lesson, but do
not present it as a universal rule without corroboration. If the Skill adds no meaningful
decision value beyond current documentation, do not canonize it as team knowledge.

Separate the transferable decision from technology-specific mechanisms and project policy.
Keep concrete mechanisms when they carry the learning; generic wording alone is not reuse.
A project-specific package is legitimate when its intended audience and applicability are clear.

Each selected package must work within its declared scope using its own instructions and
included references. Do not require another Skill to complete a necessary step: it may not have
been selected or installed. Put necessary detail in this package, state boundaries directly,
and keep cross-Skill mentions optional. This does not call for copying adjacent Skills or
adding automatic dependency resolution.

## Author and validate

Keep `name` and `description` narrow enough for reliable discovery. Put shared purpose,
boundaries, and reference routing in `SKILL.md`; place conditional procedures in references.
State what is confirmed, workspace-dependent, or not established when that distinction affects
an operation. A Skill can explain how to verify access and when to stop, but it never grants
permission.

Validate the canonical format, relevant repository tests, safety scans, and diff before
proposing a commit. Report the difference between authored, validated, committed, published,
materialized, and observed-in-use states accurately.
