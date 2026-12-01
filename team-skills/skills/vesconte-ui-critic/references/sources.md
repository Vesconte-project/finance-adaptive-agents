# Sources (2026-11-30)

| Rule | Source |
| --- | --- |
| Self-grading skews positive; a separate skeptical evaluator that navigates and screenshots the page, with written criteria and few-shot calibration; criteria wording steers results | Anthropic, *Harness design for long-running application development*, https://www.anthropic.com/engineering/harness-design-long-running-apps |
| Two isolated assessments (design review + deterministic detector); be direct, no "consider exploring" | pbakaus/impeccable `critique`, https://github.com/pbakaus/impeccable |
| Falsify each finding before reporting; few findings, each with one correction | ibelick `improve-ui` (via `npx ui-skills get`) |
| Ten heuristics | NN/g https://www.nngroup.com/articles/ten-usability-heuristics/ |
| Severity 0–4; rate after the evaluation; one evaluator unreliable, mean of three enough | NN/g https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/ ; https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/ |
| LLM heuristic evaluation: ~21% overlap with experts, ~24% false positives | Guerino et al. 2025, https://arxiv.org/abs/2506.16345 |
| LLM precision 0.60 vs experts 0.83; misses global/visual issues | Duan et al., CHI 2024, https://arxiv.org/abs/2403.13139 |
| Retrieved few-shot human critiques and region cues improve LLM critique (+55%); unlocalised critiques hide hallucinations | UICrit, https://arxiv.org/abs/2407.08850 |
| Low designer agreement on absolute quality (α 0.37); GPT-4V near chance on pairwise choices; a pairwise-trained model did better | https://arxiv.org/abs/2404.12500 |
| Compare to the baseline, not the ideal | Basecamp, *Shape Up*, https://basecamp.com/shapeup/3.5-chapter-14 |
| 5-second / 10-second value test | NN/g https://www.nngroup.com/articles/how-long-do-users-stay-on-web-pages/ |
| Headings-only (layer-cake) scanning | NN/g https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/ |
| Removal test; do not guess AI authorship | mengto `audit-ai-design-slop` (via `npx ui-skills get`); Wikipedia *Signs of AI writing* |
| Cognitive walkthrough four questions | NN/g https://www.nngroup.com/articles/cognitive-walkthroughs/ |
| Attractive design hides usability problems: test tasks, not looks | NN/g https://www.nngroup.com/articles/aesthetic-usability-effect/ |
| Silent, independent critique, then consolidation | Figma, *Design critiques at Figma*, https://www.figma.com/blog/design-critiques-at-figma/ |
| Minimise presenting; review the thing itself | Stripe (Katie Dill), https://creatoreconomy.so/p/how-stripe-crafts-quality-products-katie-dill |
| Corrections become dated rules; a check beats a sentence | emilkowalski `learn-taste` |
| Finance presentation checks (red, ranges, engagement) | Bazley et al. 2021; Glaser et al. 2019; FCA 2024 https://www.fca.org.uk/publications/research-notes/research-note-digital-engagement-practices-trading-apps-experiment |
| Review loop, contact sheet ≤3 decisions, verdicts become dated rules | Founder decision 5, 2026-11-30 |
| Information inventory and blank-screen test; locked previews carry no real data | Founder correction, 2026-12-01 (calibration set) |
| Client-side gating can be bypassed by editing page state | OWASP Top 10 2021 A01, https://owasp.org/Top10/A01_2021-Broken_Access_Control/ |
| Capture yourself; re-run skipped tests; one pass covers one SHA, a fresh critic per fix round | Round-2 states and navigation critiques and round-3 watchlist A2/A3 critiques, 2026-12-01 (a skipped spec hid a double-Escape bug; a fix held at 390 px and failed at 375) |
| Information inventory against every earlier round, not only main | Watchlist round-3 critiques (R1, R2, A, B columns), 2026-12-01 |
| Measurements: sticky share of viewport, contrast lost under overlays per theme, focus after actions, touch targets | Round-3 watchlist, header backdrop and alerts critiques, 2026-12-01; WCAG 2.2 SC 2.4.3 and 2.5.8, https://www.w3.org/TR/WCAG22/ |
| Contract truth: tone, thresholds and plan tables must come from served fields or gating code | Round-3 alerts and account critiques, 2026-12-01 |
| Leak test with proxy log, canaries and a positive control | Round-3 states-overlay critique, 2026-12-01 |
| Sheet header with SHA, Skill revision and capture source; ≤3 decisions per unit, ≤5 on an integration sheet | Round-3 contact sheets and the integration sheet, 2026-12-01 |
| Accepted, rejected, adjusted and direction verdicts with the founder's words and FV numbers | Orchestration thread 2026-11-30 → 2026-12-01; finance-frontoffice `docs/design/founder-verdicts.md` |

Limits: none of the LLM-critique studies used current frontier models or data-dense finance
screens; treat recall as setup-dependent. No third-party pack is vendored.
