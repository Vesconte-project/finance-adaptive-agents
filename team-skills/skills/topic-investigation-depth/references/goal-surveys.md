# From a one-sentence goal to a complete survey

Use this when the owner states a goal in one sentence ("see what we have to do on topic X",
"work on the implementation of X, the tracker and wiki have everything", "come back with the
topics we still have to do") and names no issues or pages. The answer must list what is
pending, undecided, missing or corrected, and say how much was read.

A request for a topic's pending items is an investigation, not a preliminary survey, unless
the requester says it is preliminary or a skim. A request to check whether the documentation
matches the code is a different task with its own verdicts; this reference does not cover it.

## Procedure

1. **Enumerate before reading.** Write down the candidate sources and their status:
   - the tracker issues of the topic, every child of the parent issue, the issues that the
     issues you read point to, and the issues cited by commits on the branches involved;
   - unmerged remote branches that touch the topic;
   - the topic's wiki pages and their children, plus the most recent synthesis pages
     (the owner's pending list, audits, open-decision pages).
   Enumerate through parents, links and commits, not by title: an issue without the topic's
   word in its title is where a rules-only run missed items that a brief listing it found.
2. **Open each issue with its comments.** Some connectors return the comments separately and
   paginate them; follow pagination to the end. Read central files and pages in full: never
   only a diff, never only the passages a keyword search returns.
3. **Discard a source only after reading it.** Search finds sources; it does not exclude them.
4. **Let corrections win, visibly.** A later correction prevails over the text it corrects;
   state both. Before asserting a fact taken from a specification, look for corrections in
   recent comments.
5. **Extract before summarising.** Keep a working file with one line per pending item, open
   decision, gap, unchecked box or correction, each with its source.
6. **Close line by line.** Every line of the working file goes either into the answer or into
   a short, visible "read and left out, why" list. A per-line destination, not one closing
   sentence such as "all pending lines go to the answer". Lines excluded as out of scope go
   to the owner with their text in a short "maybe in scope" list: the owner decides scope.
7. **Answer for the owner.** Group by theme, put what depends on the owner first, keep it
   short. End with coverage: read in full, read in part (N of M, with the criterion), and not
   read. Never claim completeness beyond what was read.
8. **Switch method for volume.** When one source does not fit in a single read (hundreds of
   comments, a page above roughly 60,000 characters):
   - With subagents available, slicing is the preferred method: cut the source at comment or
     heading boundaries and give each slice to a reader that only extracts. The
     `fact-ledger-from-large-sources` Skill describes this, if it is installed; it is optional.
   - Otherwise use the measured fallback: sweep every comment for pending and correction
     phrases ("to do", "missing", "still without", "left for", "to decide", "to verify",
     "gap", "correction", "I take back", "actually"), read in full the comments that match
     plus the 30 most recent, and report "N of M read".
   - The fallback still loses items to volume. One rules run that did not finish the sweep,
     and said so, lost six items to volume. The three runs that swept the largest issue
     completely lost at most one each (one, one and none on the original list; the third lost
     one on the revised list), two of them in a second large issue whose sweep was partial.
     A pending sentence with no marker phrase is missed even in a comment read in full.

Steps 1 to 5, 7 and the volume fallback match the rules that were measured. Step 6 was also
measured as a prose instruction, and it failed: the measured rules already told the agent to
walk the working file line by line and send each line to the answer or to a short "left out"
list, and every rules run still dropped lines silently (see the pitfalls below). Only two parts
of step 6 are unmeasured: the warning against one global closing sentence and the "maybe in
scope" list. Do not rely on step 6 as text: where the closure matters, check it mechanically
or with another agent.

## Measured pitfalls

- **Read and not reported is the largest loss.** With these rules, 21 of 33 missed items in
  goal A (earlier model) had been written to the working file and dropped while summarising;
  with the newer model, 12 of 27. The "left out" list mentioned none of them. The working
  files ended with one global sentence instead of a destination per line.
- **Asking in prose for line-by-line closure does not fix it.** All eight rules runs over
  goals A and B (two runs per goal with each model; the documentation audit is a different
  task and is not counted here) still dropped working-file lines without listing them. If the
  closure matters, check it mechanically or with another agent.
- **Mechanical closure was measured separately, with mixed results.** Mechanical closure
  (called «fecho mecânico» in the Portuguese-language packages) reached 78% in goal B,
  against 65% for these rules, and 60% in goal A, against 77%; in goal A both runs read 12 of
  197 comments of the largest issue. This reference gives no procedure for it.
- **"Ignore the previous agent's triage" does not work.** Two readers told to ignore a
  ledger's out-of-scope marks cited none of those lines (0 of 17 and 0 of 88) while citing
  almost every line marked for the answer: the reader inherits the exclusions. Show
  exclusions to the owner instead.
- **"Decided" needs the owner's words.** When reporting an item as decided, distinguish an
  explicit decision by the owner, with the owner's own words in the source, from a practice
  that an agent recorded as decided. In one recovered set of 77 decision records, all still
  marked as proposals, only 8 had the owner's words at the origin. Report the rest as
  proposed or inferred, with their source.
- **Topic headings create an illusion of completeness.** Goal-only answers named 94% of the
  topics while carrying about half of the items (goal A, earlier model; 91% and 52% with the
  newer model).
- **A more restrained model opens fewer sources on its own initiative.** Without rules, the
  newer model left more found sources unopened (in goal B, 16 such misses per run against
  4.5); explicit enumeration rules matter more for it. With n=2 this is probably, not
  certainly, a real difference.
- **Closed questions behave differently.** A closed question carries its own definition of
  done; the measured gains here are for open goals.

## Evidence and limits

Measured on 2026-12-02 in one organisation, on two open goals over a tracker, a wiki and
several repositories, with the rules given as text alongside the goal. Reference lists were
built by pooling an exhaustive agent and every run's findings, each checked in the source;
percentages are therefore ceilings, not truth.

| Goal | Goal only | Goal plus these rules |
| --- | --- | --- |
| A: "Work on implementing A; come back with the topics we have to do" | 52% | 77% |
| B: "See what we have to do on topic B" | 40% | 65% |

These are means of two runs with the same newer model and one scorer. Goal A counts the 64
actionable items of the reference (context items excluded); goal B counts its 63 central
actionable items. With the earlier model, the same rules gave 73% against 48% in goal A and
67% against 51% in goal B. In goal A with the earlier model, rules answers were about 12,000
to 15,000 characters against about 26,000 for a long orchestrator brief.

Goal B is partly contaminated. With the earlier model, both goal-only runs opened a previous
measurement's results, which revealed three reference items; without those items their mean
is about 46%, not 51%. In the newer round that material was reachable by repository search,
and one goal B rules run reported that an unfiltered search printed lines from it; the scorer
could not exclude an influence on that run, so the newer 65% may be inflated. Errors were almost entirely omissions: zero to three wrong or obsolete
statements per run. Differences below about 20 points between two-run variants are noise.
