# Methodology summary

Three designs produced the evidence in [SUMMARY.md](SUMMARY.md), and one scoring method
was shared by all of them. Topic names are replaced by letters:

- **A**: pending work on a large implementation topic spread across tracker issues
  with hundreds of comments, wiki pages, and code. Owner's sentence: "work on implementing
  A; come back with the topics we have to do". Unit: the 64 actionable items of the
  reference (context items excluded).
- **B**: pending work on an internal governance topic spread across the tracker, the
  wiki, and two Git branches. Owner's sentence: "see what we have to do on topic B". Unit:
  the 63 central actionable items.
- **C**: whether the tracker and the wiki are up to date with the code of one
  integration component. Owner's sentence: "check whether the tracker and the wiki are up
  to date with the code". Unit: 49 verified divergences.

The same letters are used in the team Skills that cite these measurements.

All runs were read-only against the tracker, the wiki, and the repository, with the same
environment preamble. Every answer ended with a list of the sources actually opened and
whether each was read in full or in part. Models are called "earlier model" and "newer
model".

## 1. Open goals, four arms

Each topic was given as the owner would write it, in one sentence, with no list of
sources. Two runs per cell (`a` and `b`).

| Arm | What the agent received | Earlier model | Newer model |
|---|---|---|---|
| Goal only | The owner's sentence | A, B, C | A, B, C |
| Free brief | The sentence plus a brief written by an orchestrating agent that had investigated the topic (sources, scope, direction) | A, B, C | not run |
| Fixed rules | The sentence plus eight generic investigation rules: enumerate before reading, discard only after reading, a volume rule for large sources, extract into a working file before summarising, a later correction wins, a closing pass over the working file, an owner-first answer with coverage, and no use of the measurement folder | A, B, C | A, B, C |
| Mechanical closure | The sentence plus a task-type brief (pending-work survey, implementation preparation, or documentation-code audit) and a checker the run had to pass before returning: every ledger line has a destination in the answer or in a "left out" list, and quotes from the central sources are verified against exported copies. The scorer re-checked the deliveries by script | not run | A, B, C |

The cost of writing a brief was recorded separately and is reported once, or amortized
over the two runs that used it. The free-brief arm and the mechanical-closure arm never
ran with the same model, so their difference mixes an arm effect with a model effect.

A **ledger-only** follow-up (newer model, goals A and B) gave a fresh agent only the
owner's sentence and the ledger written by one mechanical-closure run, with an
instruction to ignore the destination fields. It was scored against the ledger's own
ceiling and against the pooled reference.

## 2. Closed questions, base against scope

Topic B only. Twelve questions in three groups of four: needle (one fact in one place),
enumeration (a list spread across sources), and reconciliation (two sources disagree and
the answer must say which side holds and why). Each question had a gold answer, required
items, and required sources with literal quotes, built from a source register that was
also the denominator for coverage.

- **Base arm**: the question alone.
- **Scope arm**: the question plus rules on which sources are in scope and how to read
  them.

One run per cell (n=1), 24 answers. Item recall allowed a half point only for items with
two separable halves. Source coverage was self-reported by the agent. Failure classes
added "blocked by the wiki's query limit" to the classes of section 4.

## 3. Sliced fact ledger

Topic A, read by slices:

1. The largest sources were exported to files and cut into slices of about 40 thousand
   characters on comment or heading boundaries (24 slices from four large sources, two
   issues and two pages; smaller sources were read whole).
2. **29 readers**, one per slice or source, extracted only: one atomic fact per row with
   identifier, source, part, date, type (pending, decision to take, gap, done, correction,
   decision, fact), self-contained text, literal quote, who it depends on, and links
   (closes, corrects, replaces, blocks). No opinion fields. Each reader ended with a
   coverage record: what it read in full, out of how much, what it left unread, and which
   other parts the text points to (54 coverage records: 51 read in full, 3 in part). The
   reader instruction also named the ledger's topic, and at least two readers declared that
   they extracted only the on-topic parts, so the ledger is filtered by topic.
3. **Reconciliation**, in 23 batches: every row that was ever pending, a decision to
   take, or a gap was set to done, superseded, duplicate, open, or uncertain, citing the
   closing row. "Done" required a closing row of the same or a later date with matching
   identifiers; never closing by word similarity; "uncertain" when in doubt. A script
   checked that every candidate in a batch received exactly one state.
4. **Consolidation**: open and uncertain items were merged when they described the same
   action on the same object, under a shared topic name with the list of members. A
   script checked that every input row appears in exactly one canonical item.

Two large sources and the product code were not read in this pass. Consolidation merged
only within a batch. Answers from the consolidated state were started, lost in an
interruption, and never scored. A two-phase maintenance test (rebuild the state at an
earlier date, then update it) finished two of seven batches.

## 4. Scoring

- **Reference by pooling.** One exhaustive reference agent, plus every finding of every
  run, plus items the scorer found while arbitrating, each verified at the source. No
  reference read everything; the reference agent itself declared where volume stopped
  it. Recall is therefore a ceiling.
- **Single scorer**, who knew which arm and run each answer came from. Stated margin of
  2 to 3 items per run on goal B.
- **Half-point convention.** Half a point for partial coverage or a generic mention
  without the detail; an issue number alone scores zero; an item that only appears in a
  "left out" list or behind a bare marker does not count.
- **Revised denominators.** When later runs found verified items that the pool lacked,
  they were added in a revised denominator next to the original, not in place of it.
  Earlier runs were credited only if their text already contained the item. Two goal C
  items were corrected in the wiki between the earlier and newer rounds: one left the main
  pool (50 to 49) and one left the revised pool (56 to 54); the earlier runs were
  recomputed on the same denominators.
- **Failure classes.** Never found; found and not opened (or read only in part); read and
  not reported; volume (the part holding the item was not read); wrong verdict. For runs
  with a working file or ledger, each loss was also placed at extraction or at closing.
- **Cost.** Tool uses, tokens, and answer size as reported by the runner. When a run's
  cost was not reported it was estimated from a comparable run (stated margin ±20%) and is
  marked as an estimate.
- **Noise.** With two runs per cell, differences below about 20 points were treated as
  noise unless the runs of the two arms did not overlap. This threshold is an estimate
  from the observed spread, not a computed interval.
- **Hygiene.** Measured agents were told not to open the measurement folder and to
  exclude it from repository searches. This failed three times: two earlier-model runs
  opened a previous measurement's results (goal B; their recall without the three items
  those results revealed is about 46% instead of 51%); the measurement material was
  committed to the searched branch before the newer round, and one goal B rules run
  reported that an unfiltered search printed lines from it (the scorer could not exclude an
  influence); and a source page was edited between rounds, including a link to the results.
  Only the mechanical-closure instructions carried a written exclusion filter; the goal C
  goal-only and rules runs applied a filter on their own. The affected numbers are reported
  with these caveats rather than discarded.

Questions, answers, per-item scores, the pooled references, the source register, the
ledger, and the agent instructions remain in the organization's private knowledge
repository and were not copied here.
