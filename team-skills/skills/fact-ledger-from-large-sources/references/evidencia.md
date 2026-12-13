# Evidência e limites

Medições de 2026-12-02 e 2026-12-03 numa empresa, sobre temas planeados num gestor de
tarefas e numa wiki, com agentes do mesmo fornecedor. Os identificadores abaixo são
exemplos desse caso.

O que está aqui separa três coisas: o que se mediu (volume lido, estados, recall de uma
resposta contra um registo), o que não se mediu (a qualidade do registo fatiado e das
respostas tiradas dele) e o que a Skill recomenda a partir disso.

## Leitura de um só agente numa fonte grande

Uma issue com 197 comentários, ≈457 mil caracteres de corpo somando as 12 fatias da
exportação (≈526 mil na exportação JSON, com metadados) (exemplo: a issue principal de uma
integração de dados). Em todas as execuções com um só agente faltaram itens: as leituras
foram de 12 a 133 comentários. As duas execuções que leram 12 tinham uma regra que as
obrigava a dar conta de cada frase das fontes centrais. Que tenham gastado o orçamento nisso
é hipótese, não está isolado: o brief delas também tirou esta issue das fontes centrais e
aceitava «lida em parte» sem mínimo, em vez da regra de volume das outras execuções (percorrer
todos os comentários e ler os que acertam nas frases de pendência e os 30 mais recentes).
Ambas pararam no 12.º comentário mais recente; um comentário lido remetia para outro, logo a
seguir aos lidos, que tinha quatro itens da referência e ninguém abriu.

## Leitura por fatias (medido: volume e estados)

- 29 leitores, em fatias de ≈40 mil caracteres cortadas na fronteira de comentário,
  deixaram 54 registos de cobertura: 51 partes lidas por inteiro e 3 lidas em parte (numa
  fonte de síntese da wiki, o corpo de duas linhas de uma base não foi aberto e várias
  páginas encontradas por pesquisa ficaram por abrir). Saíram 6 363 factos, 6 318 com data,
  cada um com citação literal.
- **O registo está filtrado pelo tema.** O leitor recebia um «tema do registo» e, ao mesmo
  tempo, a ordem de não decidir o que está dentro do tema. Pelo menos dois leitores
  excluíram itens fora do tema e disseram-no na cobertura: num registo longo, «extraídas só
  as partes que tocam o tema», ficando de fora itens de outro produto; numa base da wiki,
  34 linhas lidas e «extraídas as que tocam o tema». Os 6 363 factos vêm depois desse filtro,
  e não se sabe quanto ficou de fora. A tensão está no próprio desenho: dar um tema ao
  leitor e proibi-lo de julgar o tema.
- Dos 2 349 itens que em algum momento estiveram por fazer, por decidir ou em falta, a
  reconciliação deu: 33% feitos, 16% duplicados, 4% ultrapassados, 32% abertos e 14%
  incertos (774, 382, 101, 756 e 336). Os 1 092 abertos e incertos foram consolidados em
  984 itens canónicos, em 321 tópicos; 126 dependem do dono. A conferência por guião não
  encontrou nenhum item perdido na consolidação.
- Leitura possível: dos itens que um registo completo dá como alguma vez por fazer, 37% já
  estavam feitos ou ultrapassados segundo a reconciliação, e outros 16% eram duplicados (um
  duplicado não está fechado: a raiz pode continuar aberta). Sem esse passo, uma resposta
  tirada do registo repetiria os feitos como por fazer e contaria os duplicados várias vezes.
- Duas fontes enumeradas (issues de 231 e 45 comentários) e o código dos repositórios não
  foram lidos nesta passagem e ficaram declarados na cobertura.

**O registo fatiado ainda não foi pontuado contra uma referência.** Não há medida de recall
dos 6 363 factos nem dos 984 itens. Duas respostas escritas a partir do estado consolidado
(com teto de 14 mil caracteres, «Depende de ti» primeiro, por frente de trabalho,
«Cobertura» no fim) perderam-se antes de serem pontuadas. A forma da resposta no passo 7 é
por isso recomendação.

## Responder só a partir de um registo (medido noutro desenho)

O registo aqui não era o fatiado: eram registos feitos por um só agente com fecho mecânico.
Num tema, um agente novo que só via o registo recuperou 93% e 96% do que o registo continha,
em respostas de ≈12 mil caracteres, contra 42 a 68 mil caracteres das respostas originais.
Custou 148 mil tokens contra 383 a ≈450 mil da execução que fez o registo. Noutro tema, as
respostas só a partir do registo tiveram ≈12 mil caracteres contra ≈40 mil, com 117 a 126 mil
tokens contra 524 a 623 mil, e reproduziram o recall das respostas originais sem o
ultrapassar. As lições resumem o custo como cerca de um quarto; nos números vai de cerca de
um quinto a cerca de dois quintos.

A qualidade passou a depender só do registo:

- o que não entrou no registo não voltou;
- sem cobertura no registo, nenhuma resposta avisou que só se tinham lido 12 de 197
  comentários;
- sem data e estado por linha, três itens obsoletos ou provavelmente obsoletos apareceram
  como por fazer nas duas respostas;
- quando o registo tinha uma marca de triagem («fora»), as respostas herdaram-na mesmo com
  instrução para a ignorar.

Daqui vem a parte do registo que esta Skill exige: cobertura, data e estado por linha,
ligações entre linhas, e nenhum campo de opinião.

## Medição do método completo (dezembro de 2026)

Mesmo tema e mesmo registo (6363 factos, 2349 decisões de reconciliação, 984 itens
consolidados), um só modelo:

- **Precisão da reconciliação.** Numa amostra estratificada de 170 decisões, com segunda
  opinião independente nas contestadas: 158 certas, 5 erradas, 7 discutíveis. Ponderado
  pela população, cerca de 3% de decisões erradas. Os duplicados estavam todos certos
  (25 em 25). O erro mais caro, fechar o que está aberto, apareceu em 2 de 50 «feito». A
  classe mais fraca foi «incerto» (7 de 30 contestadas), quase sempre por cautela a mais.
- **Funil.** Dos 72 itens da referência, 66 chegaram ao estado consolidado ou foram bem
  fechados, 4 já estavam feitos (referência desatualizada) e 2 nunca entraram no registo:
  um porque nenhuma fonte formulava a tarefa, outro porque a fonte estava fora do âmbito
  lido. A reconciliação e a consolidação não perderam nenhum.
- **Resposta só a partir do estado consolidado.** Três respostas, dois avaliadores cada:
  cerca de 70% da referência (65,6% a 73,4%), contra 77% das regras fixas sem registo
  (diferença dentro do ruído). A perda estava toda no último passo: centenas de itens não
  cabem numa resposta curta e muitos ficam reduzidos a um identificador. Cada resposta
  repetiu 2 a 3 itens já fechados, vindos dos erros de reconciliação.
- **Manutenção em dois tempos.** Reconstituir o estado numa data e depois atualizá-lo só
  com os fechos posteriores, aplicado aos itens ainda abertos, concordou 87% com a
  reconciliação de uma só vez; duas corridas de uma só vez concordaram 92% entre si. Nos 64
  itens em que as duas corridas de uma vez concordavam e a manutenção não, dois árbitros
  cegos deram razão à manutenção em 29, à corrida de uma vez em 26, e não chegaram a acordo
  em 9. A manutenção trabalhou 354 candidatos contra 765.

Consequências para o método: o registo serve de memória fiável e pode ser mantido aos
poucos; o ponto fraco é a resposta final, que precisa de ordenar ou repartir por frente de
trabalho em vez de comprimir tudo. Esta última parte não está medida.

## Limites

- Duas execuções por variante, um único avaliador, referência construída por pooling (um
  teto, não a verdade: nenhuma referência leu tudo). Diferenças abaixo de cerca de 20
  pontos entre variantes são ruído.
- Um só tema por medição do registo fatiado.
- A consolidação só junta dentro de cada lote, por isso há repetição entre lotes: os 984
  itens canónicos são um teto do número de coisas distintas, não uma contagem exata.
- Os tipos e os estados são juízo de agentes. «Incerto» quer dizer fecho parcial ou
  ambíguo. Nenhum estado foi conferido por uma pessoa.
- Os números servem para escolher o método, não como expectativa de recall noutro tema ou
  com outro modelo.
