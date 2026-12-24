# Claim table, bands and answer skeleton

The example is invented: a small shop, an invented rule, no real law. Use it for the shape only.

## Claim table

One row for each statement on which the answer depends. Cap the list (25 worked) so that the
important ones get checked.

| Field | Content |
| --- | --- |
| id | Stable, with the author's prefix: `A-07` |
| claim | One sentence that can be false |
| quote | The exact words, in the original language |
| source | Act, article, **paragraph**, link, version date |
| grade | P, S or M |
| conditions | What the same passage, or the facts of the decided case, demand before the claim holds. Write "none" if there are none |
| against | The best argument against it |
| verdict | Filled in by someone else, or in a separate pass marked "self-checked": one of the five below |
| right statement | The replacement. Required for overstated, false and unproven |

| Verdict | Meaning |
| --- | --- |
| confirmed | The source says it, for this person, with its conditions, in the version in force |
| overstated | A condition, a person or a version is missing |
| false | The source says otherwise |
| unproven | The source was opened and does not say it |
| not opened | The source could not be read. A fact about the tool, not about the claim |

Example:

| id | claim | quote | source | grade | conditions | against | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A-07 | The shop may refuse returns on engraved mugs | "goods made to the buyer's order" | Invented Act, art. 9(2)(c), text of 2026-03-01 | P | Only if the buyer was told before paying (art. 9(3)) | Engraving a name on a stock item may not be "made to order" | overstated: the claim drops the condition in 9(3) |

Right statement: "The shop may refuse returns on engraved mugs if it told the buyer before paying."

The quote is exact and the claim is still wrong. That is the usual error, and the `conditions`
column is where it shows.

## Bands

Words and numbers together, always labelled "our judgement".

| Band | Probability |
| --- | --- |
| Very likely | above 85% |
| Likely | from 60% to 85% |
| Open | from 35% to below 60% |
| Unlikely | from 10% to below 35% |
| Very unlikely | below 10% |

- State what the probability is of: "that the rule applies to this act", not "that you are fined".
  They are two bands.
- Use "open" when good readers disagree. Do not average two opposed views into "likely".
- Bands go on acts and options, not on each claim: a claim has a grade and a verdict.
- Next to each band, name the fact or decision that would move it.

## Status of a text

`in force on <date>` · `repealed` · `proposal` · `approved, not published` · `published, applies
from <date>` · `guidance, updated to <date>` · `about a repealed law`. Amounts and deadlines also carry
the year they are valid for and when they are next revised.

## Answer skeleton

```text
(In the language of the person who asked.)
Research, not legal advice. Law of <countries>. Texts read on <date>. Checked by <who, or nobody else>.

1. Short answer. <One paragraph. The verdict, what it depends on, what to do now.>

2. Each act
   | Act | Does the rule apply? (band) | Why | What would change it |

3. Both sides
   For: <strongest argument, source>   Against: <strongest argument, source>
   Where our reviewers still disagree: <who says what>

4. What is required if it applies: <duty, article, deadline, cost>

5. Open points
   | Point | Safest action without a professional | What it costs you | What would settle it |

6. Until then: <interim step>. Look again on <date> or if <event>.

7. Not found, not opened, not verified: <list>

8. Texts to read again before acting later: <act, article, link, version read>
```

Example of an open point: "Whether engraving counts as made to order is open. Safest: accept the
return and refund it. Cost: some returns. A decision on engraved stock items would settle it."

## The page for a professional

Facts with dates, then numbered questions. No names, no opinion on who is right, no guess about
fault, and a note to the person on who may receive it. It is useful even if they never send it:
questions that cannot be written neutrally usually hide a fact nobody has checked.
