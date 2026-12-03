# Calibration set: founder verdicts

Read these before critiquing. Agreement with past founder verdicts is the critic's test:
before a wave, check your pairwise calls against the entries below; if you would have
passed a rejected screen, tighten your reading before trusting your findings.

Format for new entries: date · screen · verdict (accepted / rejected / adjusted / direction,
as in `founder-verdicts.md`, with its FV number) · the founder's words (verbatim, original
language) · a one-line English gist · rule it produced · where the rule now lives. The
repo-side record of every verdict is finance-frontoffice `docs/design/founder-verdicts.md`;
this file keeps the ones a critic calibrates on. Where a verdict contradicts or confirms a
critic call, say so: that is the calibration.

## Accepted

**2026-10-07 · light theme and homepage network** · accepted (FV-02)
Neutral-paper light mode: white panels on a neutral grey page, near-black ink, one blue
accent. Network: ETF nodes in the accent, light fading along links, no glow (choice H9);
faint universe behind ticker pages (choice B).
Rule: `design-system.md` colour roles and network section.

**2026-11-04 · Financials flow and selected history** · accepted (FV-05, founder-requested)
Sales in the theme accent, positive results `--up`, costs/taxes a soft terracotta derived
from `--down`; terracotta marks a category, not a worsening; negative results keep the full
down colour and their sign; missing inputs neutral and dashed; zero is a value.
Rule: `design-system.md`, scoped exception. Calibration point: colour on marks with a
meaning, never decoration.

**2026-11-09 · Fundamentals measure colours** · accepted, with one rejection inside (FV-07,
recorded there as adjusted)
One colour per chapter, latest year in full, earlier years mixed into mid grey, colour on
marks and hairlines, never on areas, solid panels, hairlines between chapters.
Rejected inside the same review: background washes (they read as haze, per
`design-system.md` wording).
Rule: `design-system.md`, scoped exception. Calibration point: a wash or tinted area is a
regression even when it "adds identity".

**2026-11-30 · states foundation: PromptPanel on dialog, page and inline** · accepted (FV-13)
> concordo contigo em tudo

Gist: yes to the 12 states (4 statuses × 3 surfaces, 7–25 words each against 50–90 in wave 1),
to the shorter watchlist-star copy replacing his earlier wording, to keeping "Being built" only
as an in-block research placeholder, to the new strings, and to a maximum width for wide
inline blocks. Seen on a contact sheet rendered from `/qa/states`.
Rule: `design-system.md` "States" and "Copy", `lib/state-copy.ts`, the copy lint
(finance-frontoffice PR #154).

**2026-12-01 · integrated redesign wave (finance-frontoffice PR #156)** · accepted (FV-17, FV-18)
> está bastante bom. posso dar nitpicking de algumas coisas mas em geral está bastante bom e
> diria queu está pronto para fazermos pr e metermos merge para depois passarmos para outras
> tópicos e páginas

and, after using the merged site:
> testei e honestamente está muito fixe. há coisas que podem ainda melhorar para além do que
> está em aberto que dizes.

Gist: good enough to merge and move on; nitpicks to come; it can still improve.
Screens: watchlist A (segmented sort back, a five-petal rose per company with a key, a strip
per dimension with range, median and "3rd of 11"); the locked ranking as a PromptPanel overlay
over a fake client-side picture; the header menu backdrop (blur and a discreet gradient dim)
with compact Today and account rows; alerts (a timeline by day, tone as ink shapes in the
backend's words, a 30-day pulse, a card per source); `/account` with our Profile · Security ·
Plan tabs and a PromptPanel invite; every state on a PromptPanel surface.
Calibration point: what the accepted screens share is that every reader question is answered
in the first viewport by a visual; the prose is close to zero (labels and numbers); states keep
the constellation; effects are noticed only by looking; nothing is drawn that the contract
does not serve. Critic calls consistent with this acceptance, none ruled on individually: A
over B; the dark dim cut from 46 % to 22 %; tone colours replaced by shapes; the leak test on
the overlay; the 45 % sticky rule on small phones. `founder-verdicts.md` lists direction A and
the other choices under "Orchestrator calls": reversible until he confirms them.
Rules: builder sections 2, 4, 5 and 7; critic sections 0, 1 and 3 D–F.

## Direction

A direction is a request for what to build or change, not a judgement of a finished screen.

**2026-11-30 · target language: Financials, Fundamentals, homepage, Rankings header** ·
direction (FV-08): the model for every other page
> eu diria que as unicas paginas que estão de acordo com o estilo que queremos estão em
> paginas como financials, fundamentals, home page ... pelo menos em cores e organizacao.

> precisamos de mudar compeltamente a versao antiga. tipo mudar para a nova completamente e
> apagar a antiga.

Gist: these pages (and the Rankings header in his screenshots) are the style; move everything
else to it and delete the old version.
Rule: briefs name these exemplars; the card/`PageHeader` language is deleted, not kept beside
the new (`design-system.md`, `visual-references.md`).

**2026-12-01 · header menu backdrop** · direction (FV-15): the open menu sat over a white page
> o que está a branco nao deveria estar a branco. deveria ser a pagina onde estavamos mas a
> baço. estilo transição que quando clicamos para expandir coisas nesse header, o resto nao
> interessa e fica a baço

> e nao é simplesmente escurecida do tipo tudo igual, devia ser em forma de gradiente de cima
> para baixo, do tipo onde temos o header naao nos interessa o fundo entao fica mais
> escurecido. o gradiente acho que é daqueles casos que melhora o design mas tem que ser feito
> de forma discreta de forma a que só notas se tiveres a prestar atençao, e nao ser marcante
> para os olhos de forma a achar estranho para quem vê

Gist: keep the page visible behind the menu, blurred; dim it with a top-to-bottom gradient,
so discreet you notice it only by looking.
Rule: `design-system.md` "Scoped exception — header menu backdrop". Calibration point: the
first dark value cut text contrast by 67 % against 20 % in light; the critic blocked it as not
discreet and it was tuned before the founder saw it. "Discreet" is measured per theme.
Part of the capture lesson: the first screenshot was over an empty test page, which made the
problem look like "tudo a branco".

**2026-12-01 · alerts and Manage account, as they were on main** · direction (FV-16):
redesign both
> gostava que se tiveres tempo e tal também dessem uma vista de olhos na pagina de alertas e
> desenhassem como deverá ficar para o futuro. e também a pagina de manage account. ambas
> estão muito más e precisam de complete overall

Gist: both pages are very bad and need a complete overhaul.
What was there: Clerk's generic account modal (its colours, a purple avatar, covering the
page on phones) and the earlier Model Lab alerts page.
Redesigned in round 3 and accepted with the wave. Calibration point: a vendor's default UI
dropped into the site reads as "muito más"; bring it into our page, tabs and states.
Rule: builder section 5 (a plan table is the gating code; tone in the contract's words);
`design-system.md` "States"; `/account` and `/models/alerts` as shipped in PR #156.

**2026-12-01 · missing values, the whole site** · direction (FV-19): a dashed mark, not "—"
> o C é capaz de ser o melhor. retira todo o tipo de confusoes acho.

Gist: of the options put to him, the dashed empty mark with its reason (the "Being built"
dashed language at the size of one value) removes the confusion between missing, zero and
punctuation. Calibration point: "QAS —" in the accepted watchlist is now a finding; a mark
whose reason shows only on hover fails touch and is a finding too.
Rule: `design-system.md` "Missing values"; `components/ui/MissingValue.tsx`.

**2026-12-01 · dates, the whole site** · direction (FV-20): month first, UTC, everywhere
> podes seguir com o A para deixarmos tudo igual. mas acho que deixa um ponto para o futuro
> que é a forma como as pessoas à volta do mundo lêem. se calhar deveriamos estar a mudar de
> acordo onde estás. mas isso também fica uma situação para o futuro. que podemos mudar as
> linguas e tal

Gist: one format everywhere (`Nov 28, 2026`); locale-aware dates and languages are a later
initiative, recorded and not built. Calibration point: `28 Nov` (en-GB) beside `Nov 28` on
another page, or a day that moves with the reader's zone, is a finding.
Rule: `design-system.md` "Dates"; `lib/format-date.ts`; playbook "Future: locale-aware dates
and languages".

**2026-12-02 · Model Lab top bar, every navigation control** · direction (FV-29)
> não gosto de continuar a ter ai a tab quando não tem significado, tipo nem dá para
> escolher... e depois nem gosto da posição onde está esses guided, advanced,... e para lançar
> novos. tipo fica mal quando fazemos scroll e tudo isso. investiga lá isso

His screenshot: one bar on `/lab` with a single underlined tab, "Theses", on the left, and
Guided/Advanced, the allowance and "New thesis" on the right.
Gist: a tab that cannot be chosen means nothing; Guided/Advanced and New thesis are in the
wrong place; the bar looks bad on scroll. On his delegation the orchestrator chose option A
(controls where they act) and generalised his objection to every navigation control.
Calibration point: a one-option tab row, segmented control or select is a finding even when it
is tidy and labelled; so is a control that changes one block sitting in the section's bar.
Rule: a navigation control with fewer than two options does not render; a control that changes
content sits next to that content. `design-system.md` "Navigation";
`tests/navigation-choice.test.ts`; critic pass H item 6.

## Rejected

**2026-11-30 · redesign wave 1 (states, personal area, markets, signals)** · rejected (FV-10)
> eu gostava que as nossas paginas de erro e warnings e isso tudo fossem oficialmente aqueles
> pop ups que criámos. […] outra coisa que reparei na maior parte das paginas que criaste, tem
> todas muito texto longo. não percebo o porque? ttipo uma pessoa vê isso e pensa
> automaticamente em slop website. um website é suposto ter design, ser fluido,... os teus
> agentes não devem ter as skills necessários para o trabalho profundo que queremos.

Founder's reasons (30/11): pages read as a "slop website", full of explanatory paragraphs;
copy leaked internals and justified itself; a new empty/error pattern was invented instead
of reusing PromptPanel; review was tests and contrast only.
Representative strings a critic must have blocked:
- "Signal monitoring is moving onto the scorecard readings rather than being bolted onto
  the old screener." (H2 internals, self-justification; severity 3)
- "Until it is worth reading, this page shows no numbers we do not stand behind."
  (explains absence; severity 3)
- "Its price and figures did not arrive, so this page shows nothing rather than an
  incomplete company. Try again in a moment." (banned "rather than", repeats the button; 3)
- Watchlist subtitle "The companies you saved, each read on five research dimensions. Open
  one for its full research." (H8, a lede that describes the page; 3)
- `UnpublishedPage` with route rows, the re-skinned `EmptyState` with a new
  `building | unavailable` status, `AvailableRoutes` (H4, a new state pattern beside
  PromptPanel; severity 4, blocks)
Rules produced (founder decisions, 2026-11-30): approved copy budgets and banned terms;
PromptPanel as the only state pattern (dialog/page/inline; loading → error → empty →
content; missing never 0); a site-wide copy lint; this critic and the review loop.
No accepted rewrite of these states exists yet. Proposed rewrites are not calibration data
until the founder rules on them. Any breach of an approved budget or banned term is at
least severity 3.

**2026-12-01 · redesign round 2: watchlist and locked Picks** · rejected (FV-14)
The first screens built under these Skills. Both had passed an independent critic: the
personal-area critic said the new watchlist beat every old screen; the states critic passed
the locked Picks (18 of 19 screens won).
Founder's words (01/12, verbatim; the bracketed image notes are the coordinator's):
> é assim... o watchlist ficou muito mais feio. tipo tiraste coisas como [imagem: o controlo
> de ordenação segmentado] e [imagem: o gráfico por dimensão da ronda 1] que tornam o design
> muito mais engraçado. tipo em termos do que tem que estar lá está lá mas está tao boring...
> tipo um watchlist é suposto me dar certas imformações, né? tens que pensar quais sao e como
> as posso ver. por exemplo o grafico da segunda imagem, em termos de imformação é
> basicamente inutil porque é muito confuso mas pode-se pensar em algo que seja semelhante e
> consiga transmitir bem a imformação. tipo nao basta simplesmente reduzirmos o texto. ao
> reduzirmos o texto conseguimos concentrar os pontos de visualizacao e criar algo mais
> focado. mas algo que ocupa espaço e continua a dar a mesma quantidade se nao mais
> imformação sao graficos e imagens. têm que pensar como ir para além do básico.
>
> em relação aos picks bloqueados nao percebo porque é que está a usar um método diferente do
> que tinhamos dito que era o oficial [imagem: Picks bloqueadas num cartão simples]. se nao
> tens a variante que queres, cria mais variantes. tipo nao tem que ser sempre em pop up. é
> só engraçado usar esse formato porque a imagem é sempre engraçada e bonita de se ver.
> possivelmente até diria que podia fingir que tem coisas escritas nos picks mas estão a
> baço porque temos o "pop up" por cima. ou outra ideia. só no sentido de enriquecermos o
> website visualmente em vez de ser tudo tão blank. mas aviso se fores para fazer isso, não
> podemos de todo chamar a api para este tipo de casos. não queremos tornar num exploit que
> as pessoas manipulam o javascript para poder ver o que está por trás e tal.

What a critic must have blocked:
- the round-2 watchlist without the segmented sort and the per-dimension chart, with no
  better replacement (information inventory: lost visuals; severity 3, loses pairwise);
- the round-1 dot-strip chart was confusing; the right finding was "redesign legible", not
  "remove";
- the locked Picks on a plain card instead of a PromptPanel variant with its constellation
  visual (H4, severity 3).
Calibration point: both critics rewarded cleanliness and word counts. Compliance with the
budgets is necessary, not sufficient; fewer facts or visuals than before is a regression.
Rules produced: questions before words with a visual encoding each; lost visuals are a
regression; budgets limit words, not information; PromptPanel variants instead of plain
cards; locked previews over static fake client-side placeholders, never API data (builder
sections 2 and 4, writer section 1, critic sections 1 and 3).

**2026-12-02 · Model Lab thesis page, information architecture** · rejected (founder verdict
2026-12-02, FV pending: not yet on `founder-verdicts.md` main)
> tem duas vezes secções de tabs. tipo isto é um óbvio flaw que fica mal visualmente. não só
> isso como por exemplo temos uma tab chamada alerts quando já a temos aqui? tipo como user eu
> penso 'temos dois tipos de alertas?' os checks também têm que ser pensados tipo isso vai
> mudar com o tipo de modelo

Gist: two stacked tab rows are an obvious visual flaw; an "Alerts" tab when the site already
has Alerts makes a user ask whether there are two kinds of alerts; the checks must be designed
for what changes with the model type.
What a critic must have blocked: two tab rows on one page (count navigation rows); the same
label for two different things (sweep labels site-wide, one object one home); checks built
for one model kind that will change with the next (design for the variation, not the first
case). Both versions had the flaw, so a pairwise comparison passed the page.
Rule produced: critic pass H (section 3 H). Where the rule now lives: `SKILL.md` section 3 H.

## Critic calls the founder tested

| Date | Critic call | Founder | Lesson |
| --- | --- | --- | --- |
| 2026-12-01 | round-2 watchlist beats every old screen | rejected, "boring" | cleanliness and budgets are not quality; inventory every round |
| 2026-12-01 | round-2 locked Picks on a plain card pass | rejected | a plain card where a PromptPanel variant belonged is H4, 3 |
| 2026-12-01 | round-3 blocks (A1–A3, F1, ≤375 px, dark dim, tone colours, thresholds, plan table) | accepted the fixed wave as a whole, none ruled on individually | consistent with measured blocks being worth the rounds |
| 2026-12-02 | Model Lab thesis page passes (two stacked tab rows; an "Alerts" panel tab holding settings, colliding with the site's Alerts) | rejected the IA: two tab rows, Alerts in five places, checks that must be thought through per model type (words verbatim in the entry above) | a pairwise pass cannot see a flaw both versions share; pass H counts nav rows, sweeps labels site-wide and walks the path from the account menu |

## Gaps

The 2026-12-02 Model Lab IA verdict now carries the founder's verbatim words; its FV number is
still pending (checked 2026-12-03: `founder-verdicts.md` on main runs to FV-29 and has no entry
for it). Replace "FV pending" with the number when finance-frontoffice
`docs/design/founder-verdicts.md` on main records it.

The founder's nitpicks on the accepted wave are still to come; record each with his words and
the verdict `founder-verdicts.md` gives it. No verdict yet on a page designed from scratch
under these Skills outside this wave.
