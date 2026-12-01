# Learning loop: entry formats and the retro

Every founder verdict on a screen is the most valuable design data Vesconte has: it is the
only ground truth for "what humans like to see and feel" on this product. It is recorded the
same day, in four places, before the next round starts. Chat and agent memory are not
records: a new agent will not see them.

## 1. finance-frontoffice `docs/design/founder-verdicts.md`

The repo-side record. Follow its "How to add a verdict"; the file's own rules win over this
summary. The shape on 2026-12-01:

```markdown
**FV-NN · 2026-12-01 · <accepted | rejected | adjusted | direction> · <screen>**
- **Words:** <the founder's words, verbatim, original language, typos included>
- **Gist:** <one line in English>
- **Changed:** <what was done in response, with PR links>
- **Rule:** <the rule, and where it now lives: design-system.md section, lint, test, Skill>
- **Evidence:** <PR, commit; station artifact paths are local and not durable>
```

Take the next FV number; never rewrite an old entry (a reversal says so in the new one and
marks the old one "Superseded by FV-NN"). Name the images he attached ("[image: the segmented
sort control]"). Calls you took on his delegation go under "Orchestrator calls", never as
verdicts: they stay reversible until he confirms them.

## 2. The rule where agents will meet it

- A rule about the product's look or states: `docs/design/design-system.md` (runtime truth),
  with the date and "founder decision" or "orchestrator decision".
- A rule about process: `docs/design/playbook.md`.
- A rule code can check: the copy lint (`tests/site-copy-lint.test.ts`), a unit test or a
  browser spec. A check beats a sentence.

## 3. The critic's calibration set

A catalog PR adding a dated entry to `vesconte-ui-critic/references/calibration.md`, in its
format, under Accepted, Direction or Rejected, with the FV number. Add a row to "Critic calls
the founder tested" when the verdict confirms or contradicts a critic's call. Proposed
rewrites are not calibration data until he rules on them.

## 4. The Skills

When the verdict changes how agents work, update the builder, writer, critic or this Skill in
the same catalog PR. Keep each `SKILL.md` short and checkable; worked examples go to
`references/`. The catalog has no CI: run its suite locally on the exact head, and get one
fresh-context review before merging.

## Retro template (end of every wave)

```markdown
## Retro · <wave>, <dates>
Verdicts: <n accepted / rejected / adjusted / direction>, FV numbers
Caught by the founder, missed by every critic: <item → check added where>
Critic calls he contradicted: <item → calibration entry>
Critic calls consistent with what he accepted (say if he ruled on them individually): <item>
Caught by critics, missed by builders: <item → builder check>
Rules that were noise or cost a round for nothing: <item → loosened or removed>
Rounds per unit; escalations; integration conflicts; CI rounds:
Open after the wave: <item → owner, durable reference>
Changes: catalog PR <url>; playbook PR <url>
```

The retro is done when both PRs are open and recorded; merging follows the standing
authorization, with no waiting loop. The first retro is in
[wave-2026-11-30.md](wave-2026-11-30.md).

## Before the next wave

- The critic runs its pairwise calls on the calibration set; if it would have passed a
  rejected screen, it tightens its reading first.
- The orchestrator reads the latest verdicts and the open items of the last retro, and puts
  the relevant ones in the brief.
