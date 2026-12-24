# Fecho mecânico de uma investigação delegada

Lê isto quando és o coordenador e recebes de um subagente uma investigação feita a partir de
fontes: um levantamento («o que temos para fazer no tema X»), a preparação de uma
implementação, ou uma auditoria de documentação contra código. O objetivo é garantir por
código que nada do que o agente leu se perde entre o ficheiro de trabalho dele e o texto que
o dono lê, sem gastar o orçamento do agente no sítio errado.

Princípio: o que tem de acontecer sempre é garantido por código, não pedido ao modelo. Pedir
em prosa «percorre linha a linha» não chega; a verificação corre na receção, fora do agente.

## O que garantir por código

Recomendação, tirada das falhas medidas (ver «Evidência»). Pede ao agente um registo com um
facto por linha, um manifesto das fontes e a resposta, e confere na receção:

- **Cada linha extraída tem destino visível:** aparece na resposta ou numa lista «li e deixei
  de fora» com o texto da linha e o motivo. Uma lista só com identificadores e motivos é
  opaca: o dono não vê o que foi excluído.
- **Cada fonte enumerada tem estado:** lida por inteiro, lida em parte com contagem (N de M e
  critério), não lida com motivo tipado, ou posta de lado depois de lida. «Falta de tempo» ou
  «orçamento» não podem ser motivo sem limite.
- **Cada fonte grande** (por exemplo, acima de cerca de 60 mil caracteres, ou uma issue com
  centenas de comentários) **foi fatiada e lida por vários leitores, ou lida em parte acima de
  um mínimo** (por exemplo, as N partes mais recentes, com N fixado por ti). Abaixo disso, só
  passa com uma dispensa escrita por ti.
- **Cada veredicto traz prova do outro lado:** um «confere» ou «desatualizado» cita o texto
  do código (ou da outra fonte) com que foi comparado; um «está escrito em» cita o alvo.
- **O executor não se dispensa a si próprio.** Corre tu a verificação, com a tua
  configuração (limiares, mínimos, dispensas). A frase «o check passou» no relatório do
  agente é auto-relato.

## Onde pôr o rigor

Põe o rigor onde se perde mais, que foi **no volume lido e nas fontes enumeradas e não
abertas**, e não em dar conta de cada frase das fontes centrais. Nas duas execuções de fecho
mecânico (mechanical closure) do objetivo A, que contavam cada segmento das fontes centrais
(cerca de 1 200 segmentos por execução), a maior issue ficou em 12 de 197 comentários lidos,
quando as execuções só com regras em prosa leram 122 e 133.

A causa não está isolada. Uma explicação é o orçamento: o agente gastou-o a contar segmentos.
É hipótese. A outra explicação é igualmente plausível: o brief dessas execuções tirou a maior
issue das fontes centrais e deixou-a passar como «lida em parte» sem mínimo, em vez da regra
medida nas regras em prosa (percorrer todos os comentários, ler os que acertam nas frases de
pendência e os 30 mais recentes). Por isso o mínimo de volume abaixo é exigido por código e
não deixado à escolha do agente.

## O que a verificação não garante

**Uma verificação garante que há veredicto, não que está certo.** Na auditoria, todos os
enunciados tiveram veredicto, mas o veredicto errado foi a maior classe de falha. Também
garante que cada linha tem destino, não que o texto da linha diz o item: houve itens
absorvidos em linhas que juntavam muitos segmentos e itens escondidos atrás de marcadores
agrupados. Por isso:

- amostra veredictos e confere-os tu contra a fonte, sobretudo os «confere»;
- limita os segmentos por linha e os marcadores por frase (por exemplo, até 3);
- uma correção mais recente também se confere contra o código antes de prevalecer.

Para outros casos de verificações que passam sem ter lido o que deviam, há a Skill
`guards-that-pass-blindly`, opcional, se estiver disponível.

## Saída e exclusões

- **Saída em duas partes.** Um resumo curto para o dono, só com o que pede ação, primeiro o
  que depende dele, cada linha com frase própria e não só marcadores; e um anexo verificável
  à parte (contexto, o que confere, o que ficou de fora agrupado por motivo, cobertura). Uma
  resposta de dezenas de milhares de caracteres não é resposta.
- **O que o agente exclui por âmbito aparece ao dono** no resumo, numa lista curta «talvez do
  tema», com o texto de cada item. O dono decide o âmbito; o agente não.
- A cobertura nomeia as fontes lidas em parte (com contagem) e as não lidas; as postas de
  lado depois de lidas podem ir só como contagem, com remissão para o manifesto.

## Sinais de que o fecho está a falhar

- A verificação passa e a resposta tem dezenas de milhares de caracteres.
- A cobertura declara «lida em parte» numa fonte grande com uma fração pequena, ou uma lista
  longa de fontes enumeradas «não lidas».
- A maior parte das linhas da resposta são «confere» sem citação do outro lado.
- A lista do que ficou de fora mostra só identificadores, ou junta muitos segmentos numa
  linha com um motivo genérico.

## Evidência

**Medido** (2026-12-02): três objetivos escritos como o dono os escreve, duas execuções por
variante, o mesmo modelo nas três variantes, um avaliador. Recall contra uma referência
reunida por pooling e verificada na fonte (é um teto: nenhuma referência leu tudo). A unidade
muda por objetivo: em A, os 64 itens acionáveis da referência (sem os itens de contexto); em
B, itens acionáveis centrais (63); em C, divergências entre documentação e código (49).

| Objetivo | Só o objetivo | Regras em prosa | Fecho mecânico (média; execuções) |
| --- | --- | --- | --- |
| A, «trabalha na implementação de A e volta com os tópicos que temos para fazer» | 52% | 77% | 60% (64% e 55,5%) |
| B, «vê o que temos para fazer no tema B» | 40% | 65% | 78% (76% e 79%) |
| C, «verifica se o gestor de tarefas e a wiki estão em dia com o código» | 28% | 38% | 35% (17,5 e 17 de 49) |

- **A:** abaixo das regras nas duas execuções, por 13 a 22 pontos: sinal. As perdas vieram do
  volume (12 de 197 comentários e 2 de 70 noutra issue, nada fatiado: 20 itens nas duas
  execuções) e de fontes enumeradas e não abertas (16 itens; uma execução deixou 71 fontes do
  manifesto por abrir, a outra 77). A verificação desta versão aceitava «lida em parte» com
  qualquer contagem e «não lida» com motivo.
- **B:** acima das regras por cerca de 13 pontos, quatro vezes a dispersão entre execuções
  (3 pontos): sinal. Custou cerca de 1,6 vezes os tokens das regras por item central. Ressalva:
  o material da medição anterior estava ao alcance de uma pesquisa no repositório, uma das
  execuções com regras disse ter visto linhas dele e o avaliador não pôde excluir influência;
  os 65% das regras podem estar inflacionados, o que encurtaria a vantagem do fecho.
- **C:** total ao nível das regras (diferença dentro do ruído), com outra composição: mais
  itens em falta encontrados (9 e 9,5 de 21, contra 3,5 a 5) e menos desatualizações (7,5 e
  8,5 de 28, contra 13,75 a 16,25). Dois terços a três quartos das linhas da resposta eram
  «confere» ou «não verificável», sem ação. O veredicto errado foi a maior classe de falha
  no núcleo (8,5 e 10,5 pontos).
- **Perdas silenciosas:** em A e B (quatro execuções), o avaliador conferiu por script que
  nenhuma linha extraída ficou sem destino visível. O relatório de C não reconfere este ponto.
  Abaixo da linha continuou a haver perdas: itens absorvidos em linhas largas, marcadores
  agrupados e exclusões por âmbito com motivo quase sempre discutível (5 e 6 itens nas duas
  execuções de B).
- **Tamanho:** respostas de 31 a 68 mil caracteres (A: 67,5 e 41,9 mil; B: 42,4 e 38,5 mil;
  C: cerca de 31 mil). Em B, todo o conteúdo pontuável cabia em 9,7 e 17,1 mil caracteres; o
  resto era a lista do que ficou de fora e a cobertura.

**Não medido.** Uma segunda versão do verificador passou o rigor para o volume e para as
fontes enumeradas, exigiu citação do outro lado em cada veredicto, separou resumo e anexo e
acrescentou «talvez do tema». Essa versão não foi medida. As regras das secções acima que vão
além da primeira versão (mínimos de volume, motivos tipados com limite, dispensa só pelo
coordenador, citação obrigatória, saída em duas partes) são desenho a partir das falhas
medidas, não resultado.

**Limites.** Duas execuções por variante e um avaliador, com margem de 1,5 a 3 itens por
execução: diferenças abaixo de cerca de 20 pontos são ruído, salvo se os intervalos não se
tocarem. Três objetivos de uma só empresa, em português, com fontes num gestor de issues, num
wiki e em Git. Não generalizes os valores; usa-os para saber onde as perdas costumam estar.
