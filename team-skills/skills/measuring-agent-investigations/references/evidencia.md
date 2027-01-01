# Evidência e limites

Três medições feitas a 2026-12-02 numa organização, sintetizadas a 2026-12-03. As fontes eram
um gestor de issues, uma wiki e repositórios Git; as tarefas e as respostas eram em
português. Pontuou um só avaliador. Os números abaixo servem para saber onde as medições
costumam falhar, não para transpor valores para outro ambiente.

## 1. Perguntas fechadas

Doze perguntas sobre um tema, em três grupos (um facto escondido, enumeração, reconciliação
entre fontes que se contradizem), cada uma com resposta de referência, itens exigidos e
citações literais. Duas variantes: só a pergunta, e a pergunta mais regras de investigação
escritas. **Uma execução por célula.**

| Variante | Recall médio | Chamadas de ferramentas | Tokens | Cobertura declarada |
| --- | --- | --- | --- | --- |
| Só a pergunta | 93% | 15,5 | 159 mil | 96% |
| Pergunta e regras | 97% | 39,1 | 263 mil | 100% |

- O teto chegou antes das regras: 100% nas duas variantes no grupo do facto escondido, 95% e
  96% na enumeração. As regras custaram 2,5 vezes as chamadas e 1,65 vezes os tokens por
  +4 pontos (ruído).
- A única diferença acima do ruído foi numa pergunta (50% para 90%): a variante sem regras
  abriu a fonte contrária só por pesquisa e a linha certa não veio no resultado. É uma
  célula, com n=1.
- Falhas na variante sem regras: 5 de 7 «lida e não reportada», 2 «à vista e não aberta»,
  nenhuma «nunca encontrada». A descoberta de fontes não era o problema; a falha partilhada
  pelas duas variantes era de síntese, e as regras não lhe tocaram.
- A cobertura de fontes foi pontuada a partir da secção de fontes de cada resposta, ou
  seja, do que o agente declarou ter aberto (auto-relato).
- Um limite de uso das consultas à wiki foi relatado em 10 das 12 respostas com regras. Não
  custou itens (classe de ambiente à parte), mas inflacionou o custo dessa variante.
- As duas divergências entre respostas e referência, verificadas na fonte, eram erros da
  referência.

## 2. e 3. Objetivos abertos, dois modelos

Três objetivos escritos como o dono os escreve:

- **A**, «trabalha na implementação de A e volta com os tópicos que temos para fazer»
  (unidade: os 64 itens acionáveis da referência, sem os itens de contexto);
- **B**, «vê o que temos para fazer no tema B» (63 itens acionáveis centrais);
- **C**, «verifica se o gestor de tarefas e a wiki estão em dia com o código» (49
  divergências).

Referência por pooling: um agente exaustivo mais os achados de todas as execuções, cada item
verificado na fonte. **Duas execuções por variante.** A medição 2 usou um modelo; a medição 3
repetiu a linha de base e as regras com um modelo mais recente e acrescentou o fecho mecânico
(brief com registo de factos e verificação na receção). O brief do coordenador só correu com
o primeiro modelo.

Recall (média das duas execuções):

| Objetivo | Modelo | Só o objetivo | Regras escritas | Brief do coordenador | Fecho mecânico |
| --- | --- | --- | --- | --- | --- |
| A | primeiro | 48% | 73% | 71% | — |
| A | mais recente | 52% | 77% | — | 60% (64% e 55,5%) |
| B | primeiro | 51% (≈46% ajustado, ver «Higiene») | 67% | 79% | — |
| B | mais recente | 40% | 65% (possivelmente contaminado) | — | 78% (76% e 79%) |
| C | primeiro | 28% | 40% | 72% | — |
| C | mais recente | 28% | 38% | — | 35% (17,5 e 17 de 49) |

### O que isto ensinou sobre o método

- **Linha de base do mesmo modelo.** Em C, trocar de modelo deu 13,5 → 13,75 de 49 no
  objetivo sozinho e 19,75 → 18,75 nas regras: dentro da dispersão. Mesmo assim, cada
  comparação foi feita contra a linha de base do mesmo modelo; o brief do coordenador mistura
  modelo, âmbito e método e não se compara diretamente com as linhas do modelo mais recente.
- **Sinal e ruído com n=2.** Em B, o fecho mecânico ficou 12,7 pontos acima das regras,
  quatro vezes a dispersão entre execuções (3,2): sinal, com a ressalva de contaminação das
  regras em «Higiene». Em A, ficou 13 a 22 pontos abaixo
  das regras nas duas execuções, com 1 a 9 pontos de variação dentro dos braços: sinal. Em A,
  regras contra brief do coordenador deu 2 pontos, contra 5 a 6 dentro de cada braço: ruído.
- **Tópicos contra itens.** Em A, só com o objetivo, as respostas tocaram 94% dos tópicos com
  48% dos itens (91% e 52% com o modelo mais recente).
- **A classe apontou a correção seguinte.** Em A, com regras e o primeiro modelo, 22 das 33
  falhas (duas execuções) eram «lida e não reportada», e 21 estavam no ficheiro de trabalho
  sem chegar à resposta: isso levou ao fecho mecânico. Com ele, as perdas silenciosas foram
  zero, mas as perdas passaram para fontes enumeradas e não abertas (16 itens) e volume (20
  itens, com 12 de 197 comentários lidos na maior fonte). Em C, com fecho mecânico, o
  veredicto errado foi a maior classe de falha no núcleo (8,5 e 10,5 pontos).
- **Pontuar a resposta.** Numa execução de A com fecho mecânico, o registo continha cerca de
  38,5 itens e a resposta 35,5; pontuou-se a resposta.
- **Denominadores.** Itens novos verificados levaram a denominadores revistos (A 64 → 68, B
  63 → 68, C 49 → 61), sempre em coluna à parte. As execuções anteriores não foram
  re-pontuadas; uma pesquisa de texto nas respostas antigas confirmou se já tinham os itens
  novos (em A, uma tinha um deles e foi creditada só na coluna revista).
- **Falsos alarmes.** Verificados todos, sem amostragem: zero nas execuções de C só com o
  objetivo e com regras; 1 em 12 e 0 em 11 afirmações novas nas duas execuções de C com fecho
  mecânico.
- **Custo.** Em A, tokens por item: 6,7 mil só com o objetivo, 9,6 mil com regras, 10,9 mil
  com fecho mecânico (14,3 mil com o brief amortizado). Em B, por item central: 8,9 mil com
  regras e 14,3 mil com fecho mecânico. Em C, por divergência: cerca de 15 mil com regras e
  25,5 a 29,3 mil com fecho mecânico. Respostas: 7 a 11 mil caracteres só com o objetivo,
  cerca de 9,5 a 17 mil com regras, 31 a 68 mil com fecho mecânico. O custo de quatro
  execuções de A não foi reportado e foi estimado com ±20%: duas com regras (uma por modelo),
  uma com fecho mecânico e uma resposta só a partir do registo.

### Higiene: o que aconteceu

- **Resultados ao alcance.** Na medição 2, objetivo B, as duas execuções só com o objetivo
  abriram os resultados da medição de perguntas fechadas, que estavam no repositório que
  liam, e uma usou os seus números. Os resultados revelavam três itens; reportou-se também um
  recall ajustado sem eles (50,8% e 42,1%, média de cerca de 46%, contra 51% bruto). Uma
  execução com brief disse que um `git grep` lhe devolveu sete linhas dessa pasta (não
  usadas), apesar da instrução para não a abrir.
- **Filtro de exclusão: escrito num braço, espontâneo noutros.** Na medição 3, o material da
  medição anterior já estava no ramo pesquisado. As instruções das execuções de fecho
  mecânico traziam o filtro de exclusão da pasta já escrito para cada pesquisa. As instruções
  das execuções só com o objetivo e com regras só diziam para não abrir a pasta, sem filtro.
  Mesmo assim, nos registos de chamadas das quatro execuções de C só com o objetivo e com
  regras, todas as pesquisas sobre o repositório inteiro levavam o filtro, por iniciativa
  própria, e nenhuma leitura caiu na pasta. Em B, na mesma ronda, uma execução com regras
  disse que um `git grep` sem filtro lhe imprimiu linhas da pasta (uma pesquisa sem filtro
  pelo tema devolvia 574 linhas dela); o avaliador não pôde excluir influência nessa
  execução. Estes dados não mostram que o filtro escrito funcione; mostram que a instrução
  sem filtro deixa passar linhas.
- **Fuga por uma página.** Entre medições, a página de pendentes do dono, que os agentes
  liam, recebeu uma secção de correções tirada da medição anterior e uma ligação para os
  resultados. Nenhuma execução seguiu a ligação. Mas dois itens deixaram de ser divergências:
  um saiu do denominador principal (C: 50 → 49), outro do revisto (56 → 54), e as execuções
  anteriores foram recalculadas.
- **Auto-relato.** Uma execução declarou não ter usado a pasta de medições; a sua listagem de
  ficheiros mostrava 47 caminhos dela, não abertos, e o avaliador não conseguiu saber, sem o registo de
  chamadas, se uma linha devolvida por pesquisa influenciou um achado (o achado confirmava-se
  na fonte de forma independente).

## Limites

- Uma organização, um dia de medições, três objetivos e um tema de perguntas fechadas, em
  português.
- Um avaliador: meios pontos, classes e etapas são juízo seu, com margem de 1,5 a 3 itens
  por execução.
- Duas execuções por variante nos objetivos abertos e uma por célula nas perguntas fechadas.
  Diferenças abaixo de cerca de 20 pontos são ruído, salvo se os intervalos não se tocarem.
- A referência por pooling é um teto: nenhuma referência leu tudo.
- O fecho mecânico foi medido numa só versão; as correções desenhadas a partir das suas
  falhas não foram medidas.
- O procedimento da Skill (objetivos abertos, pooling, classes, higiene, convenções) vem da
  prática destas medições; não foi comparado com outros métodos de medir.
