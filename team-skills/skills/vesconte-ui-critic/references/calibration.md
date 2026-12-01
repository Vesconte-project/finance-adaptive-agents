# Calibration set: founder verdicts

Read these before critiquing. Agreement with past founder verdicts is the critic's test:
before a wave, check your pairwise calls against the entries below; if you would have
passed a rejected screen, tighten your reading before trusting your findings.

Format for new entries: date · screen · verdict · founder's reason (verbatim, original
language) · rule it produced · where the rule now lives.

## Accepted

**2026-10-07 · light theme and homepage network** · accepted
Neutral-paper light mode: white panels on a neutral grey page, near-black ink, one blue
accent. Network: ETF nodes in the accent, light fading along links, no glow (choice H9);
faint universe behind ticker pages (choice B).
Rule: `design-system.md` colour roles and network section.

**2026-11-04 · Financials flow and selected history** · accepted (founder-requested)
Sales in the theme accent, positive results `--up`, costs/taxes a soft terracotta derived
from `--down`; terracotta marks a category, not a worsening; negative results keep the full
down colour and their sign; missing inputs neutral and dashed; zero is a value.
Rule: `design-system.md`, scoped exception. Calibration point: colour on marks with a
meaning, never decoration.

**2026-11-09 · Fundamentals measure colours** · accepted, with one rejection inside
One colour per chapter, latest year in full, earlier years mixed into mid grey, colour on
marks and hairlines, never on areas, solid panels, hairlines between chapters.
Rejected inside the same review: background washes (they read as haze, per
`design-system.md` wording).
Rule: `design-system.md`, scoped exception. Calibration point: a wash or tinted area is a
regression even when it "adds identity".

## Rejected

**2026-11-30 · redesign wave 1 (states, personal area, markets, signals)** · rejected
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

**2026-12-01 · redesign round 2: watchlist and locked Picks** · rejected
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
section 1 and 3, writer section 1, critic sections 1 and 3).

## Gaps

No founder-accepted screen built under these Skills yet. Round 3 (watchlist directions,
locked Picks variant) is the next entry.
