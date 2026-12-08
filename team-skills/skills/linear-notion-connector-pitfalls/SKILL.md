---
name: linear-notion-connector-pitfalls
description: Use when reading, auditing, counting, comparing, or preparing a cleanup of Linear issues or Notion pages and databases through their MCP connectors, so that discussions, long descriptions, large pages, and full result sets are read completely and compared by identity rather than by text. Covers comment and cursor pagination, truncated listings and pages, search without totals, workspace query limits under parallel agents, Markdown rewriting, and stable identifiers. Not for choosing another access path when a connector lacks the needed operation, not for connector setup, and it grants no permission to write, delete, archive, or merge.
---

# Linear and Notion connector pitfalls

A connector response that looks complete is often a first page, a truncated field, or a
search sample; a stored value that looks different may be the same record. The decision
this Skill changes: **read each source to its end, record what stayed partial, and compare
by identifier, never by exact text.** It applies to read-only work and to the reading that
must precede any proposed cleanup.

## Status of these assumptions

Connector behavior is volatile and may depend on the workspace, its plan, and the connector
version. Two points also appear in the Linear MCP server's published instructions (checked
2026-12): `get_issue` does not include the discussion, so read it with `list_comments`; and
list results are paginated with a cursor. Every other point below was **observed in 2026-12
in one organization's workspaces and is not verified in vendor documentation**. Before
relying on a point, inspect the live tool inventory and schemas and the response itself; a
remembered tool list is not evidence. Sources and limits are in
[references/evidence.md](references/evidence.md).

## Linear

**The discussion is not in the issue.** `get_issue` returns the issue without its comments.
Call `list_comments` for every issue you read and follow its pagination until the response
says there is no next page. Decisions, corrections, and acceptance criteria often live only
in comments.
- Failure signal: a summary built from titles or descriptions; no comment count per issue in
  the coverage report; a stated fact later contradicted by a recent comment.
- Verify: for each issue, record comments read *N of M* and that the last page was reached.
  If the discussion does not fit one reading, say how much was read; do not imply full
  coverage.

**Listings paginate and truncate descriptions (observed: 500 characters).** A list call
returns one page and, in the observed connector, a shortened description.
- Failure signal: `hasNextPage` (or an equivalent cursor field) is true and was not followed;
  descriptions that stop abruptly near the same length; a count that equals the page size.
- Verify: follow the cursor to the last page and report the total enumerated. Retrieve each
  issue whose description matters with `get_issue`; never quote or compare a listing's
  description as the full text.

**Linear rewrites stored Markdown (observed: square brackets escaped).** Text read back can
differ from the text written, and a human may edit it afterwards.
- Failure signal: an exact-match lookup, duplicate check, or write reconciliation fails for
  an issue that exists; backslashes appear before brackets or other Markdown characters.
- Verify: match records by issue identifier or internal ID. Never compare a title or
  description byte for byte; if a text marker must be matched, state the normalization used
  and confirm the match by identifier.

**No delete or archive operation (observed connector).** The observed tool set exposed no
action to delete or archive an issue.
- Failure signal: a cleanup plan that assumes the agent can delete or archive; a status or
  label change used as a silent substitute.
- Verify: inspect the current tool inventory. If the operation is absent, report the gap.
  Choosing another access path is a separate decision that needs its own authorization.

**Plan limit on active issues (observed: 250 non-archived issues on the free plan).** The
limit depends on the plan and can change.
- Failure signal: issue creation rejected for a plan limit; cleanup proposed only to make
  room under a limit.
- Verify: confirm the workspace's current plan and limit before acting on it, and state
  whether archived issues were included in any count you report.

## Notion

**Search is a sample, not an enumeration (observed: 10 to 50 results, no total).**
- Failure signal: a conclusion that something does not exist based on search alone; a result
  count that equals a round page size; no total in the response.
- Verify: enumerate from structure as well: fetch the parent page, its child pages, and its
  child databases, then query those databases. Use search to find candidates, never to
  exclude a source you did not open.

**Large pages arrive truncated.** In the observed connector a large fetch was marked
`truncated`.
- Failure signal: the truncation marker in the response; content ending mid-section; linked
  blocks that are referenced but absent.
- Verify: check every fetch for the marker. Retrieve the remainder where the tool allows it
  (for example, child pages or blocks fetched separately); otherwise mark the source as
  *partial* with the last section read.

**Database queries hit a workspace usage limit under parallel agents.** In one measurement,
the database query was reported blocked by the workspace limit in 10 of 12 runs that were
asked to query databases. That measurement did not record how many runs were concurrent; the
link to many agents at once is an observation from the same sessions, not a measured cause.
- Failure signal: query errors that cite a usage or rate limit; agents silently substituting
  search results for a database query.
- Verify: launch connector-heavy agents in waves rather than all at once; fall back to
  fetching the database and its pages individually; report each failed query and what was
  substituted. A search substitute is not equivalent coverage. Do not retry in a tight loop.

**Moving or renaming keeps identifiers (observed).** Titles change; page and database IDs
did not.
- Failure signal: citations by title that no longer resolve; two pages with the same title.
- Verify: cite page and database IDs (title only as a label) and re-fetch by ID.

## Report coverage with the result

For each source give: identifier, read in full / read in part (*N of M* comments, pages, or
sections, and where reading stopped) / not read, and the reason (truncated, usage limit,
pagination not followed, access). Never state that a set is complete beyond what was
enumerated and read.

## Cleanup and merging

Before proposing to delete, archive, or merge Linear issues, read
[references/issue-cleanup.md](references/issue-cleanup.md). This Skill never authorizes
deleting, archiving, merging, or writing anything; those need the owner's explicit approval
of the concrete items and an operation the connector actually exposes.

## Boundaries

Out of scope: diagnosing which access path to use when an MCP lacks the needed operation or
a call fails ambiguously; configuring or scoping MCP servers; general investigation depth
for topics that span many systems. This Skill covers only the read behavior of these two
connectors and the checks above. Keep issue, page, and workspace content out of canonical
Skills and logs.
