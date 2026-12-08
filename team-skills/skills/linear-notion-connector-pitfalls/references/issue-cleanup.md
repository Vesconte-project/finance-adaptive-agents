# Before deleting, archiving, or merging issues

Use this reference when an audit, triage, or plan proposes removing or merging Linear issues.
It describes the reading that must come first. It grants no authority: deleting, archiving,
merging, moving content, or writing anywhere needs the owner's explicit approval of the
concrete list, and an operation that the connector or another authorized path actually
exposes.

## Why item by item

An issue that looks obsolete from its title or status can hold the only record of a decision,
a correction, or an acceptance criterion. In one agent-run audit, 52 issues were proposed as
deletable; on item-by-item review only 16 could be deleted without first extracting content.
That figure was observed once and has no archived measurement behind it; treat it as a
warning that batch triage is unreliable, not as an expected rate.

In the observed workspace, content of issues that had already been deleted was no longer
readable through the connector. Treat deletion as irreversible for reading purposes unless
the current product and plan show otherwise.

## Per-issue check

For each candidate, read with the full-reading rules in the parent Skill:

1. The full description, retrieved per issue rather than from a listing.
2. Every comment, following pagination to the end, including attachments listed with the
   comments.
3. Relations and links: parent, sub-issues, blocking, duplicates, and issues or pages that
   cite it.

Record whether it contains unique content not preserved elsewhere:

- decisions, or who decided and when;
- corrections to earlier text or to other sources;
- acceptance criteria, open questions, or pending work;
- evidence such as logs, measurements, attachments, or links found nowhere else.

Do not inherit an earlier triage, including your own or another agent's. Re-read each item.

## Classify and preserve

Classify each issue as:

- **Delete-safe:** description and all comments read; no unique content found.
- **Extract first:** unique content exists; preserve it, then re-classify.
- **Keep:** still open, still referenced as the record of a decision, or uncertain.

Preserve extracted content where the owner designates, before any removal. Keep a mapping
from each issue identifier to the location that now holds its content, and quote the
original text rather than paraphrasing it. When the evidence is incomplete (truncated
comments, a page not reached, an attachment not opened), classify as **Keep** with the
reason.

For a merge, do not assume the product carries comments, attachments, or relations from the
merged issue to the surviving one. Verify on one authorized item before relying on it.

## Report

Return the three lists with issue identifiers, the coverage for each (comments read *N of
M*), and for extracted items the preserved location. A batch total without per-item status is
not a basis for deletion.
