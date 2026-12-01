# Sources and evidence (2026-11-30)

## What happened

On 2026-11-30 the founder rejected a frontoffice redesign wave built by AI agents:

- app pages carried long explanatory paragraphs ("slop website");
- copy leaked internals and justified itself ("rather than bolted onto the old screener",
  "numbers we do not stand behind");
- the agents invented a new empty/error pattern (`EmptyState` redesign, `UnpublishedPage`,
  `AvailableRoutes`) although PromptPanel already covered invite, locked, error and empty;
- the work was reviewed by tests and contrast only.

The founder then decided (2026-11-30): approved copy budgets; PromptPanel as the only state
pattern with dialog/page/inline surfaces and render order loading → error → empty →
content; missing values never shown as 0; a site-wide copy lint; three team Skills
(builder, writer, critic); and a review loop with independent critics before the founder sees
anything. The agents had loaded generic skills that pull the other way: `frontend-design`
("take one real aesthetic risk"), `make-interfaces-feel-better` ("shadows over borders"),
Vercel `web-design-guidelines` (Title Case).

## Round-2 correction (2026-12-01)

Round 2 followed the budgets, and the critic passed it, but the founder found the watchlist
"boring": cutting copy had also removed the segmented sort control and the per-dimension
chart. A confusing chart was deleted instead of being redesigned. The locked Picks used a
plain card although PromptPanel was the agreed pattern. Founder's words (verbatim, Portuguese)
are in the critic's calibration set (`vesconte-ui-critic/references/calibration.md`). Rules
produced: questions before words, a lost visual is a regression, add PromptPanel variants
instead of plain cards, locked previews use fake client-side placeholders.

## Rules and where they come from

| Rule | Source |
| --- | --- |
| Mode before style; Operate/Read vs Persuade; "strangeness without purpose"; refinement preserves | pbakaus/impeccable, `operate.md` and SKILL.md, https://github.com/pbakaus/impeccable |
| Reuse ladder; "visual similarity alone is insufficient evidence" | dammyjay93/interface-design ("Use What Exists"); kemiljk `dxe-design-system-evolution`; jakubkrehel `better-interface` cheaper-fix ladder (via `npx ui-skills get`) |
| Three empties, keep the frame, never `0` for missing, mark stale, no empty before load | raphaelsalaja `states` (userinterface.wiki) |
| No unrequested UI; delete, don't defer | raphaelsalaja `restraint` |
| State anatomy (title, ≤1–2 sentences, one primary + ≤1 secondary) | Atlassian https://atlassian.design/components/empty-state/usage ; Carbon https://carbondesignsystem.com/patterns/empty-states-pattern/ ; Primer https://primer.style/product/ui-patterns/empty-states/ |
| Inline state replaces the element | Carbon empty states pattern |
| Dialogs only after an action, never at launch | Apple HIG alerts https://developer.apple.com/design/human-interface-guidelines/alerts ; NN/g https://www.nngroup.com/articles/error-message-guidelines/ |
| Render order loading → error → empty → content; no create action for filtered-to-zero | Stripe Apps https://docs.stripe.com/stripe-apps/patterns/empty-state |
| No "No records" while loading | NN/g https://www.nngroup.com/articles/empty-state-interface-design/ |
| Red raises risk aversion; red only for losses | Bazley, Cronqvist & Mormann, *Management Science* 2021, https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2992812; summary https://news.ku.edu/news/article/2021/03/29/red-color-impacts-investor-behavior-financial-research-reveals |
| Price charts drive extrapolation from the recent past; return charts use the whole history | Glaser, Iliewa & Weber, *Journal of Finance* 2019, https://ideas.repec.org/a/bla/jfinan/v74y2019i6p2997-3039.html |
| Frequent evaluation raises loss aversion (long default ranges) | Gneezy & Potters 1997, https://rady.ucsd.edu/_files/faculty-research/uri-gneezy/evaluation-periods.pdf |
| Attention-grabbing stocks get bought (no movers hero) | Barber & Odean, *RFS* 2008, https://ideas.repec.org/a/oup/rfinst/v21y2008i2p785-818.html |
| Engagement features raise trading frequency and risk | FCA 2024 experiment https://www.fca.org.uk/publications/research-notes/research-note-digital-engagement-practices-trading-apps-experiment ; FCA 2022 https://www.fca.org.uk/publications/research-articles/gaming-trading-how-trading-apps-could-be-engaging-consumers-worse |
| Quantities by position and length, not colour | NN/g https://www.nngroup.com/articles/dashboards-preattentive/ |
| Verifiable sources, visible dates, value before asking | Stanford Web Credibility Guidelines https://credibility.stanford.edu/guidelines/index.html ; NN/g https://www.nngroup.com/articles/trustworthy-design/ |
| Reader questions get a visual encoding; a lost visual is a regression; redesign a confusing chart, don't delete it; beyond the basic table; PromptPanel variants over plain cards | Founder correction, 2026-12-01 |
| Erase non-data ink, not data: cutting decoration must not cut information | Tufte, *The Visual Display of Quantitative Information* (2nd ed., 2001), data-ink ratio |
| Access control enforced in the browser can be bypassed by editing page state; gated data never reaches an unentitled client | OWASP Top 10 2021 A01 *Broken Access Control*, https://owasp.org/Top10/A01_2021-Broken_Access_Control/ |
| Look at the rendered page; one batched look, one fix batch, one confirming look | impeccable; nutlope/hallmark; Anthropic, *Harness design for long-running application development*, https://www.anthropic.com/engineering/harness-design-long-running-apps |

## Limits

- The score format ("58/100 · 41st of 120 peers · date") is an inference from the
  behavioural-finance evidence, not a tested Vesconte result.
- Bazley's effect sizes come from a university summary, not the paper.
- Budgets are founder-approved starting values, to be tuned after the first review round;
  tuned values go to `docs/design/design-system.md` once recorded.
- No third-party pack is vendored here; rules are restated with links.
