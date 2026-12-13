# Evidence, scope, and limits

## Origin and scope

These points come from agent investigation and measurement sessions on 2026-12-02 and
2026-12-03 in one organization, using the hosted Linear and Notion MCP connectors against
that organization's workspaces. Agents read issues, comments, pages, and databases at
volume, often many in parallel. The lessons were written up afterwards as a list of
procedure candidates. Only read operations were exercised in the measured runs. This
package was authored without calling either connector to re-check the points.

All observations are dated **2026-12** and depend on the workspace, its plan, permissions,
and the connector version in use at that time.

## What each point rests on

| Point | Basis | Status |
| --- | --- | --- |
| `get_issue` omits the discussion; read it with `list_comments` | Linear MCP server's published instructions (read 2026-12); also a written investigation rule used in the measurements | Vendor-documented |
| Listings are paginated by cursor | Linear MCP server's published instructions; measured runs followed `hasNextPage` across pages | Vendor-documented |
| Listings truncate descriptions at 500 characters | Lessons write-up | Observed, not verified in vendor docs |
| Stored Markdown is rewritten (square brackets escaped) | Lessons write-up; one internal design note found during a measurement, where a byte-for-byte description comparison left a created issue's write outcome unknown | Observed, not verified in vendor docs |
| No action to delete or archive issues | Lessons write-up; the tool names listed in the authoring session (2026-12-03) also showed none, inspected without calling | Observed, connector-version dependent |
| Free plan limit of 250 non-archived issues | Lessons write-up | Observed, plan dependent, not verified in vendor docs |
| Notion search returns 10 to 50 results with no total | Lessons write-up | Observed, not verified in vendor docs |
| Large Notion pages are marked `truncated` | Lessons write-up; measured runs reported checking each fetch for the marker | Observed, not verified in vendor docs |
| Database queries hit a workspace usage limit under parallel agents | One measurement for the limit, below; the link to parallel agents comes from the lessons write-up | Limit measured once; parallel cause observed, not measured |
| Moving or renaming keeps page identifiers | Lessons write-up | Observed, not verified in vendor docs |
| Deleted issues were no longer readable through the connector | A measurement's source ledger noted numbering gaps for issues deleted the same day, with no readable content | Observed once |
| Only 16 of 52 issues proposed as deletable were deletable without extraction | Lessons write-up only; no archived measurement | Observed once |

## The database-query limit measurement

In a coverage measurement on 2026-12-02, one arm of twelve runs had a written rule to query
the relevant databases. The database query was reported blocked by the workspace usage
limit in 10 of those 12 runs; the other 2 completed their queries. There was one run per
question (n=1 per cell). The measurement did not record how many runs were concurrent; the
link between the limit and many agents running at once is an observation from the lessons
write-up, not part of this measurement. No reference item in that
measurement depended on a database, so the limit cost failed calls and substitution by
search rather than missed items, and it prevented evaluating the database-query rule itself.
This supports "expect the limit and report it"; waves under parallel load are a precaution
from the observation, not a measured fix, and there is no threshold for how many agents are
safe.

## Limits

- One organization, two days, read-heavy use. Behavior on other plans, workspaces, or
  connector versions is not established.
- Except for the two vendor-documented points, nothing here was checked against vendor
  documentation, and the observed numbers (500 characters, 250 issues, 10 to 50 results)
  may change without notice.
- The 16-of-52 figure is a single reported audit outcome, not a measured rate.
- Whether this Skill changes agent behavior has not been measured.

## Review triggers

Revise a point when the live tool inventory or schema differs (for example a delete or
archive operation appears, a listing returns full descriptions, or a search returns a
total), when a vendor document confirms or contradicts it, or when a run hits a limit or a
truncation this package does not describe. Record the observation date and workspace scope
of any change.
