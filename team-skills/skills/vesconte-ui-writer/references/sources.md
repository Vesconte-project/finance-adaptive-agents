# Sources (2026-11-30)

| Rule | Source |
| --- | --- |
| Users read ≤28% of words, ~20% likely; 79% scan | NN/g https://www.nngroup.com/articles/how-little-do-users-read/ , https://www.nngroup.com/articles/how-users-read-on-the-web/ |
| Concise +58%, scannable +47%, objective +27%, together +124% usability | NN/g, *How users read on the web* (1997 study) |
| First two words; headings-only (layer-cake) scanning; bypassing repeated first words | NN/g https://www.nngroup.com/articles/first-2-words-a-signal-for-scanning/ , https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/ |
| Messages: short title, 1–2 sentences, 1–2 word CTA; don't repeat the title; sentence case | Atlassian https://atlassian.design/foundations/content/designing-messages/error-messages , https://atlassian.design/foundations/content/language-and-grammar |
| Sentences under 14 words in empty states; title states what's missing; action matches the title; no create action for filtered results | Stripe Apps https://docs.stripe.com/stripe-apps/patterns/empty-state |
| Avoid "oops" and "we"; informative text only if it adds value; buttons 1–2 words | Apple HIG https://developer.apple.com/design/human-interface-guidelines/writing , …/alerts |
| No jargon, no "technical difficulties", say what happened to saved data | GOV.UK https://design-system.service.gov.uk/patterns/problem-with-the-service-pages/ ; https://design-system.service.gov.uk/components/error-message/ |
| Errors: what happened, how to fix; no please/sorry/invalid; don't invent a reason | GOV.UK; Atlassian; NN/g https://www.nngroup.com/articles/error-message-guidelines/ |
| Empty state = status + learning cue + pathway | NN/g https://www.nngroup.com/articles/empty-state-interface-design/ |
| Verb-first buttons, same verb for the same action | Shopify Polaris https://polaris.shopify.com/patterns/common-actions/best-practices ; jakubkrehel `better-writing` |
| One fact → next action → context only if it changes the decision; say each idea once | pbakaus/impeccable `clarify` |
| One line of description or none; plain names; true symbols (U+2212) | raphaelsalaja `copy` (userinterface.wiki) |
| Self-justification ("arguing with no one"), writing about the document, heading restated | blader/humanizer patterns 5, 24, 25, built on Wikipedia *Signs of AI writing* https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing |
| AI style vocabulary as a flag list (not proof of authorship) | Kobak et al. https://arxiv.org/abs/2406.07016 ; Wikipedia list above |
| Approved budgets and banned terms | Founder decision 1, 2026-11-30 |
| Budgets limit words, not information; never cut a label that makes a chart legible | Founder correction, 2026-12-01 (verbatim in `vesconte-ui-critic/references/calibration.md`) |
| Copy per audience, no dead ends; "Pro has no checkout yet." cut; one term ("ranking"); contract words for tone (OK, Warning, Problem); shorter variant instead of a truncated placeholder | Round-3 critiques (navigation, account, alerts), 2026-12-01; shipped in finance-frontoffice PR #156, accepted by the founder 2026-12-01 ([shipped-2026-12-01.md](shipped-2026-12-01.md)) |
| Budgets, note ≤5 words, the reader's own words kept in a heading, the copy lint and its baseline | finance-frontoffice `docs/design/design-system.md` "Copy" on main after PR #156 |

Limits: the reading studies date from 1997–2011 (direction still holds per NN/g). Budgets are
starting values; tuned values live in finance-frontoffice `docs/design/design-system.md`.
Prose-oriented anti-slop skills (stop-slop and similar) are not followed for UI: their
absolute rules conflict with UI conventions. No third-party pack is vendored.
