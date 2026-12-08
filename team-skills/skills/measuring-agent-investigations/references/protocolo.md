# Protocolo de pontuação

Lê isto quando vais pontuar as execuções de uma medição. As convenções abaixo são as que se
usaram nas medições descritas em [evidencia.md](evidencia.md). O que importa é escrevê-las
antes de pontuar e aplicá-las igual em todas as execuções; são juízo de um avaliador, e a
margem observada foi de 1,5 a 3 itens por execução.

## Unidade e subconjuntos

Decide a unidade por objetivo antes de pontuar: itens acionáveis centrais num levantamento,
itens de uma lista na preparação de uma implementação, divergências entre documentação e
código numa auditoria. Reporta também os subconjuntos que mudam a leitura: os itens que
dependem do dono, centrais e periféricos, e, numa auditoria, desatualizadas, em falta e de
gravidade alta.

## O que se pontua

- **Pontua o texto que o dono lê**, a resposta. O anexo, o registo de factos (ledger) e o
  ficheiro de trabalho não contam. Numa execução, o registo continha cerca de 38,5 itens e a
  resposta 35,5: a diferença ficou atrás de marcadores que o dono teria de seguir.
- Um item que só aparece na lista «li e deixei de fora» não conta como coberto.
- Um item que só aparece como marcador ou identificador, sem frase própria, não conta.
- Um número de issue sozinho vale 0.
- **Meio ponto para cobertura parcial**, incluindo uma menção genérica sem o pormenor que faz
  o item. Numa auditoria, um facto parcial que não é apresentado como divergência vale 0.
- Escreve no relatório as convenções que acrescentares a meio (por exemplo, «o passo X
  sozinho vale meio ponto»), para que a passagem seguinte as aplique da mesma forma.

## Denominador

- **Fixa o denominador** para as comparações principais.
- **Itens novos verificados vão para um denominador revisto, reportado à parte.** Não dás
  crédito retroativo por juízo novo: as execuções anteriores não são re-pontuadas. Confirma
  por pesquisa de texto nas respostas antigas se já tinham algum item novo; se tinham, conta
  só na coluna revista. Exemplos: 64 → 68, 63 → 68 e 49 → 61, em colunas separadas.
- Um item da referência que se revele provavelmente obsoleto fica no denominador principal,
  por consistência, e reportas também o valor sem ele.
- Se a fonte mudou durante a medição (alguém corrigiu o que era divergência), tira o item do
  denominador para todas as execuções, recalcula as anteriores e diz porquê.
- Quando uma resposta diverge da referência, confere na fonte antes de penalizar. Na medição
  com perguntas fechadas, as duas divergências entre respostas e referência eram erros da
  referência.

## Falsos alarmes e erros

- **Verifica todos os falsos alarmes, sem amostragem**, nos dois lados.
- Separa: falso alarme (afirmação falsa); verdadeiro mas fora da referência (passa a item
  novo, se verificado); verdadeiro mas dobrado num item que já existe; e «confere» errado.
  Um «confere» errado conta como falha do item, não como falso alarme.
- Diz o que não verificaste (por exemplo, afirmações que só estão no registo com destino
  «fora»).

## Classes e etapas

Classifica cada falha numa classe (nunca encontrada, à vista e não aberta, lida e não
reportada, volume, veredicto errado; e bloqueio do ambiente à parte). Quando a execução deixa
um ficheiro de trabalho, localiza também a etapa: **extração** (a linha não existe),
**veredicto** (a linha existe com juízo errado) ou **fecho** (a linha está certa e não chegou
à resposta). Reporta por execução, não só a média: a mesma variante perdeu 6 itens no fecho
numa execução e 15 na outra.

## Recall de itens e cobertura de tópicos

**Separa sempre o recall de itens da cobertura de tópicos.** Os títulos dos tópicos dão uma
ilusão de completude: só com o objetivo, as respostas tocaram 91% a 94% dos tópicos com
cerca de metade dos itens (48% a 52%). Reporta tópicos com pelo menos um item, tópicos com
pelo menos metade dos itens e itens.

## Custo e tamanho

Por execução:

- chamadas de ferramentas (tool uses) e tokens;
- **custo por item encontrado** (tokens por item) e custo por item a mais sobre a linha de
  base do mesmo modelo;
- custo de escrever o brief, à parte, e amortizado pelas execuções que o usam;
- tamanho da resposta em caracteres, total e até ao início do anexo ou da cobertura, e onde
  está o conteúdo pontuável.

Se uma execução não reportou o custo, estima-o a partir de outras grandezas (tempo, linhas,
fontes abertas), diz a margem (usou-se ±20%) e marca-o como estimativa.

## Relatório

1. Conclusão, com o que é sinal e o que é ruído.
2. Tabela por execução e médias por braço, com todos os denominadores.
3. Classes de falha e etapas, por execução.
4. Falsos alarmes, erros e itens novos, com a verificação de cada um.
5. Custo e tamanho.
6. Mudanças que a evidência suporta, separadas do que é desenho por medir.
7. Verificações feitas, o que não foi verificado, e limites (avaliador, n, refs, mudanças nas
   fontes, contaminação).
