---
name: opposing-agents-panel
description: Use when one question has real arguments on both sides, the answer rests on written sources, and acting on a wrong answer is costly or hard to undo, so that several agents should research, attack from opposite sides and check sources separately. Covers who to launch, what each may see, how they report and how to merge. Not for questions with one checkable answer, for reviewing a code change, or for splitting implementation work among builders.
---

# Run a panel of opposing agents

Several agents with the same prompt tend to share the same blind spot. A panel helps when each
agent has a different job and two of them argue for one side only. This Skill says when that is
worth it, whom to launch, what each may see, and how to merge without voting.

**Evidence.** One disputed question with written sources. Five researchers wrote 124 claims; two
attackers and a source checker then worked without seeing each other. 34 claims were challenged, 5
by all three roles and 21 by one only. Each attacker ruled on about half of the claims. The source
checker ruled on all, and confirmed as written the 15 claims that only an attacker had challenged.
So the roles raise different objections; how many of the single ones were right was not settled.
Blindness was partial: the researchers shared one folder and one of them cited the others' memos.
In a second piece of work, after the author's last pass, three new readers with one lens each still
reported 72 findings. Tokens, time and the gain over a single strong agent were **not** measured.

## When to use it, and when to stop

Use it when all three hold: good readers could disagree; the sources are texts someone can open;
the decision is expensive to reverse. "Does this licence allow resale of the output?" fits, and so
does "do these studies support replacing our test method?". Otherwise use one agent and one
independent reviewer. The panel does not replace a professional where one is needed.

Stop when the two sides repeat arguments already answered, or when what is left depends on a fact
only the owner knows or on a decision nobody has taken yet. Another round will not find it. Write
the open point with the safest action and end.

## Before launching

A full panel is 9 to 12 agents. Say the number and that the cost is unknown, and get agreement
unless the owner already asked for a panel this size. It needs separate agents with separate
context and sources they may open. Give each run its own folder, and each role only its block of
[references/role-prompts.md](references/role-prompts.md); this page is for whoever launches. With
one agent only, play the roles in separate passes, source check last, and say in the answer that
they were not independent.

## Whom to launch

| Role | Number | Sees | Must return |
| --- | --- | --- | --- |
| Researcher | 3 to 5, one angle each | The brief only, not each other | At most 25 claims and up to 5 options, in the shape below |
| Attacker, one per side | 2 | All claims, not the other attacker | What falls, and **what it tried and could not break** |
| Source checker | 1 | All claims, not the attackers | A verdict for each claim after opening its source |
| Author | 1 | Everything | The answer, with disagreements left visible |
| Final reader, one lens each | 2 or 3 | The finished text and the sources | Quoted sentence, problem, replacement |

- **The attackers are one-sided on purpose.** Tell each to make the best case for its side. A
  "balanced" attacker returns a summary. Its list of what it could not break tells the author
  which points are safe to lean on.
- **The source checker takes no side.** It asks whether the source says that, for those people,
  under that condition, in the version in force. In the first case above 14 of its 16 objections
  were "overstated", two "unproven" and none "false": a search for false statements would have
  found nothing.
- **The author is never the last reader.** Choose final lenses that differ: consistency between
  files, harm to the reader who follows the text, truth of each fact.
- With less budget, drop the third final reader first, then the fourth and fifth researcher, then
  one attacker, and then say in the answer that one side was not argued. Keep the source checker.
  This order is our judgement; it was not tested.

## The brief

Every brief carries:

1. The question, split so that each part can be answered.
2. **Facts, each with date and how it was checked**, followed by "these are claims; you may refute
   them". Two premises in that case were wrong. Agents found one; the owner's own material showed
   the other.
3. What decision depends on it, and what would change that decision.
4. Privacy limits and what must not be put in searches.
5. The output shape. For each claim: id, exact quote, source with version, grade (who read it:
   primary text, secondary source, memory), the conditions the same passage requires, best
   argument against. For the answer and each option: a band, from very likely to very unlikely.
   Then two lists: *not found* and *not verified*.
6. One set of verdict words for attackers and checker, or their reports cannot be merged.

Pass results by file path, or whole. In another job, a script cut the earlier editors' reports at
14,000 characters before handing them on. A reader who gets a cut text may not know it.

## Merge without voting

- **Better evidence wins, not more agents.** Three agents that read the same summary are one source.
- For each challenged claim write the new sentence, not only the verdict, then **search every
  output for the old one**. Corrected claims survive in summaries, tables and the short answer.
- Two readings that both stand stay open. Report who holds which, what would settle it, and the
  action that is safe under both.
- A finding by one agent alone gets checked, neither discounted nor taken as proven.
- When a new fact arrives, run again only the attacks it touches and mark the older conclusion as
  superseded, with date. Leaving both in the folder makes the next agent quote the wrong one.

## Signs that it failed

- The attackers' reports could be swapped.
- Nobody lists what they could not break or could not open.
- The final text is more certain than the claims under it.
- The report is finished, and the owner still does not know what to do next.
