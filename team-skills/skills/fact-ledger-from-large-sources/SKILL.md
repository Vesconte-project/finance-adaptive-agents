---
name: fact-ledger-from-large-sources
description: Ler uma fonte ou um tema demasiado grande para uma só leitura (uma issue com dezenas ou centenas de comentários, uma página acima de cerca de 60 mil caracteres, todas as issues e páginas de um tema) cortando-o em fatias para leitores paralelos que só extraem factos para um registo, reconciliando depois o estado de cada pendência, juntando duplicados e respondendo só a partir do estado consolidado e da cobertura. Usa quando há subagentes disponíveis e a pergunta é o que está por fazer, por decidir ou em falta. Não para fontes que cabem numa leitura nem para perguntas fechadas sobre um facto.
---

# Ler por fatias para um registo de factos

A decisão que esta Skill muda: **quando a fonte não cabe numa leitura, não a leias tu.** Um
agente sozinho lê uma parte, nem sempre diz qual, e responde como se tivesse lido tudo. Por
fatias, cada parte é lida por inteiro por um leitor que só extrai; a resposta sai depois, só
do registo, e o registo diz o que ficou por ler.

Esta Skill organiza leitura e extração dentro dos acessos que já tens. Não autoriza escrever
nas fontes. Leitores, reconciliadores e consolidadores só escrevem o seu ficheiro de saída.

**Evidência.** Um tema com uma issue de 197 comentários (≈457 mil caracteres de corpo na
exportação por fatias; ≈526 mil na exportação JSON): leituras de um só agente leram entre 12
e 133 comentários e perderam itens em todas as execuções. Por fatias, 29 leitores deixaram 54
registos de cobertura (51 partes lidas por inteiro e 3 em parte) e extraíram 6 363 factos,
6 318 com data. O que se mediu é volume lido e estados; o registo fatiado ainda não foi
pontuado contra uma referência, e os leitores filtraram pelo tema mais do que esta Skill
pede. Números e limites em [references/evidencia.md](references/evidencia.md).

## Quando usar

- Uma issue com dezenas ou centenas de comentários, uma página acima de ≈60 mil caracteres,
  ou um tema cujas fontes juntas não cabem numa leitura.
- A pergunta é «o que está por fazer / por decidir / em falta», e itens antigos podem já
  ter sido fechados, corrigidos ou repetidos noutro sítio.
- Há subagentes disponíveis. Sem eles, esta Skill não se aplica: lê por partes, regista o
  que leste e o que ficou por ler, e não afirmes completude.

Não usar numa fonte que cabe numa leitura: lê-a por inteiro. Nem para uma pergunta fechada
sobre um facto concreto: procura-o e confirma-o.

## Procedimento

1. **Enumera e exporta.** Lista as fontes do tema (issues com todos os comentários, seguindo
   a paginação até ao fim; páginas e as suas filhas). Exporta cada uma para ficheiro, com a
   data de cada comentário, e mede o tamanho em caracteres. Guarda a lista enumerada: é
   com ela que a cobertura final diz o que ficou por ler.
2. **Fatia** em partes de ≈40 mil caracteres, sempre na fronteira de um comentário ou de um
   título, nunca a meio. Um bloco maior fica sozinho numa fatia marcada como excedente.
   Guarda um índice: id da fatia, fonte, alcance (comentários *a* a *b*, linhas), primeira
   e última data, tamanho.
3. **Um leitor por fatia.** O leitor só extrai: não resume, não responde, não decide o que é
   importante nem o que está «no tema». Uma linha por facto atómico, com fonte, parte, data,
   tipo, texto autónomo com identificadores, citação literal, de quem depende e ligações
   («fecha», «corrige», «substitui», «bloqueia») com o alvo descrito. Nenhum campo de
   opinião. Termina com uma linha de cobertura. Instruções completas dos três papéis em
   [references/papeis.md](references/papeis.md).
4. **Confere a receção e junta, por guião**, não pela resposta do leitor: JSONL válido,
   linhas inválidas contadas, ids únicos, uma linha de cobertura por fatia do índice com
   `lida_por_inteiro`, contagem por tipo. Relança a fatia que falhe. Junta tudo num registo
   ordenado por data. Guião «juntar» em
   [references/verificacoes.md](references/verificacoes.md).
5. **Reconcilia por lotes.** Candidatos são as pendências, decisões por tomar e lacunas;
   fechos são os feitos, correções e decisões. Um guião corta lotes de ≈110 candidatos e
   junta a cada lote os fechos com data igual ou posterior ao candidato mais antigo do lote,
   e os fechos sem data, numa forma compacta. Cada candidato recebe aberto, feito,
   ultrapassado, duplicado ou incerto, com a prova. «Feito» só com um fecho de data igual ou
   posterior e identificadores coincidentes; na dúvida, «incerto» com a razão. Nunca por
   semelhança de palavras. Depois, o guião «estado final» segue as cadeias de duplicados até
   à raiz e exporta os abertos e incertos com a cobertura. Ver
   [references/verificacoes.md](references/verificacoes.md).
6. **Consolida.** Um guião corta os abertos e incertos em lotes de ≈170, ordenados por fonte
   e data; o consolidador junta, dentro do lote, o que é a mesma ação sobre o mesmo objeto
   sob um nome comum, com a lista de membros. A conferência final confirma por guião que a
   união dos membros é igual ao conjunto de ids de entrada, sem repetições. Ver
   [references/verificacoes.md](references/verificacoes.md).
7. **Responde a partir do estado consolidado e da cobertura**, não das fontes. Forma abaixo.

## Forma da resposta (passo 7)

Quem escreve a resposta recebe o estado consolidado (pode ser uma forma leve: id, tópico,
item, tipo, estado, de quem depende, última data) e o resumo de cobertura. Não reabre as
fontes. Uma só resposta, por esta ordem:

1. **Depende de ti.** Primeiro, tudo o que o registo marca como dependente do dono:
   decisões, confirmações, credenciais, ações. Uma linha por item, com o identificador
   concreto e o id do item canónico. Se um item está «incerto», diz numa oração o que falta.
2. **Por frente de trabalho.** Agrupa os tópicos do registo em poucas frentes (o registo
   medido tinha 321 tópicos para 984 itens; tópicos não servem de títulos). Em cada frente,
   os itens abertos e, à parte, os incertos com a razão. Quando duas formulações divergem,
   diz qual é a mais recente.
3. **Cobertura**, no fim: o que foi lido por inteiro; as fontes enumeradas e não lidas; as
   partes citadas em `remete_para` que nenhuma fatia cobriu; quantos itens foram dados como
   feitos, duplicados, ultrapassados, abertos e incertos; e, por frente, quantos itens do
   estado consolidado não aparecem no texto, com o caminho do ficheiro onde estão.

**Teto de tamanho: 14 mil caracteres**, contados antes de entregar. Um estado consolidado
com centenas de itens não cabe: o que não entra fica no ficheiro, contado por frente na
cobertura, e não desaparece em silêncio. Quem responde decide o que mostra, à vista; o
registo não decide por ele. Saída em duas partes: o texto curto para o dono e o estado
consolidado como anexo verificável. Nunca afirmes completude.

O que está medido e o que não está: respostas de ≈12 mil caracteres escritas só a partir de
um registo recuperaram 93% e 96% do que esse registo continha, mas esse registo era de outro
desenho. As respostas a partir do estado consolidado do registo fatiado perderam-se antes de
serem pontuadas. O teto de 14 mil e esta ordem são recomendação, não resultado medido.

## Armadilhas

- **Um leitor que filtra apaga.** Um campo de importância ou de «fora do tema» no leitor
  transforma uma omissão numa decisão invisível. Quem decide o âmbito é quem responde, à vista.
  A instrução sozinha não chega: no registo medido, o leitor recebia um tema e a ordem de não
  julgar o tema, e pelo menos dois leitores deixaram itens de fora por não serem do tema.
  Dar um tema convida a filtrar; se o deres, diz que só orienta onde procurar, e confere nas
  linhas de cobertura se algum leitor declarou exclusões.
- **Sem data e estado por linha, o feito passa por fazer.** Quem responde só a partir de um
  registo sem estado repete pendências fechadas há semanas.
- **Sem cobertura no registo, a resposta não avisa do que falta.** O registo é o teto: o que
  não entrou não volta, e quem lê só o registo não o pode saber.
- **Cortar a meio de um comentário** parte um facto em dois e tira-lhe a data.
- **Pedidos e respostas grandes enchem o coordenador.** Instruções num ficheiro, pedido curto
  com os caminhos, saída para ficheiro e resposta de uma linha (contagens).
- **Lotes separados não veem os duplicados uns dos outros.** A consolidação só junta dentro
  de cada lote: diz na cobertura que pode restar repetição entre lotes.
- **Uma cadeia de duplicados com ciclo** deixa itens sem estado final. O guião tem de a
  cortar e listar esses itens, não os largar.
- **Muitos leitores de uma vez.** Há limite de agentes simultâneos e de uso dos conectores:
  lança por vagas, primeiro os que leem por conectores, que são os mais lentos. Os
  subagentes não lançam subagentes: quem orquestra é o coordenador.
