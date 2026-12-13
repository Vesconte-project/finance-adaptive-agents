# Agent investigation lessons (2026-12)

## What this is

Eight procedural lessons about how coding and research agents investigate a topic,
drawn from real work and from measurements: the open-goal, closed-question and
ledger-only measurements ran on 2026-12-02, and the sliced fact ledger and the synthesis on
2026-12-03. Each
lesson states when it applies, the evidence behind it, its limits, and the canonical
Skill in `team-skills/skills/` that now carries it.

This line of research is evidence for team Skills. It is not evidence about the product
direction recorded in the other research folders, and it does not change the
architecture described in `../README.md`.

The questions, the agents' answers, the per-item scores, the pooled reference lists,
and the fact ledger stay in the organization's private knowledge repository. They were
not copied here. Only aggregate numbers are recorded, in [RESULTS.json](RESULTS.json);
the designs are in [METHODOLOGY.md](METHODOLOGY.md).

## How to read the numbers

- "Recall" is the share of a pooled reference list that reached the agent's first
  answer. The reference was never complete, so every recall is an upper bound.
- Most cells have two runs. Differences below about 20 points are noise unless the two
  runs of each arm do not overlap.
- One scorer scored everything, with half points for partial coverage.
- The free-brief arm ran only with the earlier model and the mechanical-closure arm only
  with the newer model. Comparisons across those arms mix an arm effect with a model
  effect.
- Each lesson separates what was **measured** from what is **recommended**. A
  recommendation is a practice that worked in this work, not a measured effect.

## 1. Investigating from a one-sentence goal

**When it applies.** The owner gives a goal in one sentence ("see what we have to do on
topic X") and does not say which issues, pages, or files to read.

**Evidence (measured).** On two open "what is left to do" goals, the newer model with the
goal alone reached 40% and 52% of the pooled reference; with eight fixed investigation
rules it reached 65% and 77%. The earlier model showed a gap in the same direction (51%
and 48% without rules, 67% and 73% with them). Goal B figures carry a contamination
caveat: both earlier goal-only runs opened a previous measurement's results (about 46%
instead of 51% without the items those results revealed), and in the newer round one
goal B rules run reported seeing measurement lines through an unfiltered search, so its
influence on the newer 65% cannot be excluded. Goal-only answers looked complete because
they named almost every topic heading; what was missing were the items inside the topics.
Wrong statements were rare: the losses were omissions. The largest loss class was "read
and not reported": the item was extracted into a working file and dropped while
summarising, or silently judged out of scope. A rule in prose asking the agent to walk
its working file line by line did not fix this: on goal A none of the dropped lines
appeared in the agents' "read and left out" lists (0 of 21 with the earlier model, 0 of
12 with the newer one), and on goal B most did not. The newer model, without rules, opened fewer
sources on its own (on goal B, unopened-source failures rose from 4.5 to 16 per run); the
rules restored that enumeration.

**Recommended.** Enumerate sources before reading (topic issues, their children, issues
they point to, issues cited by commits on the branch in question, unmerged remote
branches, the most recent synthesis pages); open each issue with its comments; read
central files in full; discard a source only after reading it; let a later correction win
and state both sides; extract before summarising; answer by theme with what depends on
the owner first, and close with what was read in full, in part, and not at all. Never
claim completeness. Distinguish an owner's explicit decision from a practice that an agent
recorded as decided: in the decision records reviewed, only 8 of 77 carried the owner's
own words at the source.

**Limits.** Two runs per cell on two goals in one organization. Telling a reader to
ignore a previous agent's triage did not work in the ledger-only test: the reader
inherited the exclusions.

**Canonical Skill.** `topic-investigation-depth`, reference `goal-surveys.md`.

## 2. Auditing documentation against code

**When it applies.** "Check whether the tracker and the wiki are up to date with the code
for this component."

**Evidence (measured).** On goal C (pool of 49 verified divergences), the newer model
reached 28% with the goal alone and 38% with the generic rules. A free brief written by an
orchestrating agent, which fixed the component, the refs to compare, and the scope,
reached 72%, measured with the earlier model only. The rules gained mostly on stale
statements and barely on the reverse direction (behaviour in the code that no document
describes). There was no false alarm in the goal, rules, and brief runs (ten runs); in
the mechanical-closure arm one run had 1 false alarm among 12 new claims and the other
none. Recurrent errors were "matches" verdicts without a code-side citation, and the
repository README accepted as "written" when the question was about the tracker and the
wiki.

**Recommended.** The orchestrator fixes the component, the refs, and whether the whole
branch is in scope, and the answer always names the ref it compared against. Work in both
directions: every factual statement in the documents gets a verdict; every code behaviour
(commands, configuration keys, states, credentials read) gets "where it is written".
Inventory behaviour from the code, not from the README. Run an absence test: for each
credential and configuration file the code reads, name the page where the owner would
look and confirm it is there. A "matches" verdict needs the code-side quote. Before passing
a decision to the owner, check its premise against the current state.

**Limits.** One goal, two runs per cell, and the 72% brief result comes from the other
model. The absence test was exercised only inside the mechanical-closure brief, where both
runs found a high-severity gap that the ten earlier runs had found at most half of.

**Canonical Skill.** `documentation-code-drift-audit`.

## 3. Reading a large source by slices into a fact ledger

**When it applies.** An issue with dozens or hundreds of comments, a page above roughly
60 thousand characters, or a whole topic that does not fit in one reading, with
subagents available.

**Evidence (measured).** The largest issue in topic A (197 comments, about 457 thousand
characters of body summed over its export slices, about 526 thousand in the JSON export)
cost items in every single-agent reading; those agents read between 12 and 133 of its
comments in full. In a sliced pass, 29 readers left 54 coverage records (51 parts read in
full, 3 in part) and extracted 6363 facts, 6318 of them dated. Of the 2349 items that had at some point been open,
reconciliation found 33% done, 16% duplicate, 4% superseded, 32% open, and 14% uncertain.
The 1092 open or uncertain items were consolidated into 984 canonical items in 321
topics, and a script confirmed that every input row landed in exactly one output item.
In a separate test, a fresh agent answering only from a ledger recovered 93% and 96% of
what the ledger contained on goal A, and on goal B reproduced the original answer (79% in
both runs, against 76% and 79%), in about 12 thousand characters and at roughly a fifth
to two fifths of the tokens of the run that built the ledger.

**Recommended.** Export the source, cut it at comment or heading boundaries into slices
of about 40 thousand characters, and give each slice to one extract-only reader: one
atomic fact per row with date, type, literal quote, dependency, and links, no opinion
fields, and a coverage line per reader. Reconcile only with a later closing row that
shares identifiers, and use "uncertain" when in doubt. Consolidate with membership checked
by a script. Answer from the consolidated state and the coverage, not from the sources.

**Limits.** The ledger-only answers above used ledgers built by mechanical-closure runs,
not the 29-reader ledger; answers from the 29-reader consolidated state were never
scored. The ledger is filtered by topic: readers were given a topic and told not to judge
what is on topic, and at least two declared that they extracted only the on-topic parts.
Answer quality is bounded by the ledger: without coverage inside the ledger the
answer does not warn about what is missing, and without date and state per row, items
already done pass as open, which is what happened in the ledger-only test. Types and
states are agent judgement. Consolidation merged only within a batch, so topics repeat
across batches. Two large sources and the product code were not read. A two-phase
maintenance test was started and not finished.

**Canonical Skill.** `fact-ledger-from-large-sources`.

## 4. Mechanical closure: when to use it and when not

**When it applies.** Something must happen every time (for example, every extracted line
gets a destination) and can be guaranteed by code instead of requested of the model.

**Evidence (measured, newer model).** A checker that the run had to pass before returning,
requiring every ledger line to reach the answer or a "left out" list, removed silent
per-line losses (none
in either run on goal B, against 12 across the two newer-model rules runs). Recall moved
from 65% to 78% on goal B, from 77% to 60% on goal A, and from 38% to 35% on goal C. On
goal A both runs read 12 of the 197 comments of the largest issue. That accounting for
every segment of the central sources consumed the budget is a hypothesis: the closure brief
also made that issue non-central, accepted a partial read of it with no minimum, and dropped
the rules' sweep of every comment plus the 30 most recent. Answers grew to between 31
and 68 thousand characters.

**Recommended.** Put the rigour where the losses are (volume read, sources enumerated and
not opened). A checker guarantees that a verdict exists, not that it is right. Deliver in
two parts: a short summary for the owner and a verifiable annex. Show what was excluded
by scope to the owner, with its text, in a short "maybe in scope" list.

**Limits.** Two runs per goal, one model. The closure briefs also changed scope and
wording, so the effect of the checker alone is not isolated.

**Canonical Skill.** `delegating-to-subagents`, reference `fecho-mecanico.md`.

## 5. Measuring whether agents investigate well

**When it applies.** Comparing briefs, rules, closure mechanisms, or models on an
investigation task.

**Evidence (measured).** Closed questions on topic B gave 93% item recall without rules
and 97% with scope rules (one run per cell): the question carries the definition of done.
Open goals on the same topic gave 40% to 51% without rules. Pooled references were
incomplete every time (for goal A, 10 of the 64 items were not in the exhaustive agent's
reference). Hygiene failed in three ways: two earlier runs opened a previous measurement's
results, an unfiltered repository search returned measurement material to a later run
despite an instruction not to open it, and a source page was corrected between rounds.

**Recommended.** Measure with goals written the way the owner writes them. Build the
reference by pooling and verify every item at the source; treat percentages as ceilings.
Classify every failure (never found, seen and not opened, read and not reported, volume,
wrong verdict); the class tells which fix makes sense. Use two runs per arm and a
same-model baseline. Keep questions, answers, and scores where the measured agents cannot
search, and do not correct sources while still measuring on them. Treat declared coverage
as self-report and check it against the call log when there is one.

**Limits.** One scorer, who knew which arm each answer came from. The 20-point noise
threshold is an estimate from the spread between pairs of runs, not a computed interval.

**Canonical Skill.** `measuring-agent-investigations`.

## 6. Delegating to subagents

**When it applies.** A coordinating session launches subagents for parallel
implementation, mass reading or extraction, or independent review followed by fixes.

**Evidence.** Practice in the same sessions, not a measured comparison: parallel
implementation with one worktree per agent, independent review followed by a fix pass,
29 parallel slice readers, and a limit of 20 concurrent agents in that session.

**Recommended.** One worktree per agent with explicit, non-overlapping file ownership;
local commits; the coordinator merges, runs the full suite, and pushes. Review
independently, then have a fixing agent confirm each finding before fixing it. Always ask
for "what was not verified", and reopen the three or four sources behind a conclusion
before building on a subagent report. For mass reading, put the instructions in a file,
keep each request short, write the output to a file, and answer in one line. Launch in
waves within the concurrency limit, slowest (connector-bound) first. A subagent does not
launch subagents.

**Limits.** No controlled measurement; the concurrency limit belongs to the environment
where it was observed.

**Canonical Skill.** `delegating-to-subagents`.

## 7. Tracker and wiki connector pitfalls

**When it applies.** Reading, auditing, counting, comparing, or cleaning up tracker issues
or wiki pages through their connectors.

**Evidence.** Connector behaviour observed during the work, not a measured comparison:
fetching an issue does not return its comments; listings paginate and truncate
descriptions; there is no delete or archive action for issues; the tracker rewrites
Markdown, so titles and descriptions cannot be compared byte for byte; wiki search
returns a bounded page of results without a total; large pages come back truncated;
database queries hit a workspace usage limit (reported in 10 of 12 runs of one arm; that
measurement did not record concurrency, and the link to many agents running at once is an
observation, not a measured cause). In an agent-made cleanup audit, only 16 of 52 issues proposed
as deletable could be deleted without first extracting unique content.

**Recommended.** Read comments separately, page to the end, compare by identity, and
check each candidate for unique content, preserving it elsewhere, before deleting or
merging.

**Limits.** Connector behaviour and plan limits are volatile and must be re-checked. The
16-of-52 figure and the connector observations without a measurement come from a lessons
write-up kept in the organization's private knowledge repository, not archived here; the
16-of-52 figure was not re-verified for this write-up.

**Canonical Skill.** `linear-notion-connector-pitfalls`.

## 8. Recording knowledge for agents (not canonized)

**What it said.** Record knowledge by type (procedure, current fact with date and
"superseded by", immutable decision with state and decider, append-only event; only the
first is a Skill); mark what matters at writing time; give each record its coverage,
date, and state per row and links between rows; keep no opinion fields; distinguish
explicit decisions from practices an agent took as decided.

**Why it is not a Skill.** Only part of it was measured, and that part is already carried
elsewhere: coverage, date, and state per row and the absence of opinion fields are in
`fact-ledger-from-large-sources`; decision provenance (8 of 77 decisions with the owner's
words) is in `topic-investigation-depth` (`goal-surveys.md`). The record typology is a
design without corroborating measurement and partly overlaps `agent-operating-agreement`.
It stays here as research only. The draft Skill was removed before it reached the main
branch, so no consumer can have materialized it.

## What is not a Skill

- **Facts about a topic**: what is open on topics A, B, or C, the state of a component,
  the ledger itself. Those are dated records that go stale; they belong in the
  organization's knowledge records, not in a Skill.
- **The owner's decisions**: merges, production, credentials, spend, scope. Those are
  decision records with provenance. A Skill may say how to recognise and report them; it
  must not contain them.

Only the "how it is done" became a Skill.
