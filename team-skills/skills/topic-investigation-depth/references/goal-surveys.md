# From a one-sentence goal to a complete survey

Use this when the owner states a goal in one sentence ("see what we have to do on topic X",
"work on the implementation of X, the tracker and wiki have everything", "come back with the
topics we still have to do") and names no issues or pages. The answer must list what is
pending, undecided, missing or corrected, and say how much was read.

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
   comments, a page above roughly 60,000 characters), slice it for parallel extractors
   (the `fact-ledger-from-large-sources` Skill describes this, if it is available) or read
   at least the most recent half plus every part that a read part points to, and report the
   count.

## Measured pitfalls

- **Read and not reported is the largest loss.** With these rules, 21 of 33 missed items in
  one goal had been written to the working file and dropped while summarising; the "left out"
  list mentioned none of them. The working files ended with one global sentence instead of a
  destination per line.
- **Asking in prose for line-by-line closure does not fix it.** In the measurement summary it
  worked in zero of ten runs. If the closure matters, check it mechanically or with another
  agent.
- **"Ignore the previous agent's triage" does not work.** An agent reading a ledger with lines
  marked out of scope cited none of them (0 of 17 and 0 of 88): the reader inherits the
  exclusions. Show exclusions to the owner instead.
- **Topic headings create an illusion of completeness.** Goal-only answers named 94% of the
  topics while carrying about half of the items.
- **A more restrained model opens fewer sources on its own initiative**; explicit enumeration
  rules matter more for it.
- **Closed questions behave differently.** A closed question carries its own definition of
  done; the measured gains here are for open goals.

## Evidence and limits

Measured on 2026-12-02 in one organisation, on two open goals over a tracker, a wiki and
several repositories. Reference lists were built by pooling an exhaustive agent and every
run's findings, each checked in the source; percentages are therefore ceilings, not truth.

| Goal | Goal only | Goal plus these rules |
| --- | --- | --- |
| "What do we have to do on topic A" | 40% | 65% |
| "Work on implementing B; come back with the topics" | 52% | 77% |

These are means of two runs with the same newer model and one scorer. With the earlier model,
the same rules gave 73% against 48% for the goal alone, with answers of about 12,000 to
15,000 characters against 26,000 for a long orchestrator brief. Errors were almost entirely
omissions: zero to two wrong or obsolete items per run. Differences below about 20 points
between two-run variants are noise.
