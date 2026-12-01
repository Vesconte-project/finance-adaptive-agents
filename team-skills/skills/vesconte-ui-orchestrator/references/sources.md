# Sources (2026-12-01)

| Rule | Source |
| --- | --- |
| Founder's words, verdicts and working preferences | The orchestration thread of the 2026-11-30 → 2026-12-01 redesign wave; repo-side record finance-frontoffice `docs/design/founder-verdicts.md` |
| Visual review before any PR | Founder, 2026-11-30 ("ver localmente ou por screenshots" before PRs and CI) |
| A separate, skeptical evaluator; self-grading skews positive | Anthropic, *Harness design for long-running application development*, https://www.anthropic.com/engineering/harness-design-long-running-apps |
| Several independent evaluators; one evaluator's severities are unreliable | NN/g, https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/ |
| Silent, independent critique, then consolidation | Figma, *Design critiques at Figma*, https://www.figma.com/blog/design-critiques-at-figma/ |
| Minimise presenting; the founder sees the thing itself on one sheet | Stripe (Katie Dill), https://creatoreconomy.so/p/how-stripe-crafts-quality-products-katie-dill ; founder decision 5, 2026-11-30 |
| Shape the work before building: problem, no-gos, rabbit holes | Basecamp, *Shape Up*, https://basecamp.com/shapeup |
| Corrections become dated rules; a check beats a sentence | emilkowalski `learn-taste`; founder decision 5, 2026-11-30 |
| Retrieved human critiques calibrate an LLM critic | UICrit, https://arxiv.org/abs/2407.08850 |
| At most two fix rounds, then hand off | Station "Deliver and stop" (ENG-248, two-round limit approved by the founder); critic Skill section 4 |
| One owner per shared file; conflict hotspots; integration order | The wave's integration (2026-12-01): three copies of one PromptPanel band, six conflicts in `lib/state-copy.ts`, a duplicated search button |
| Commit often under usage limits | A round-2 fix round lost with nothing committed, 2026-12-01 |
| Merge is not installed | Station agreement, "PR CI and release status" |
| Model, provider and effort per task type, from public benchmarks | Skill `vesconte-model-selection` (its `references/sources.md`), 2026-12-01 |

Limits: one wave on one product. The rules are the team's practice after that wave, not
tested elsewhere. The founder accepted the wave as a whole; his nitpicks are still to come.
