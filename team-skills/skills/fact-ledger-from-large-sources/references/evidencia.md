# Evidência e limites

Medições de 2026-12-02 e 2026-12-03 numa empresa, sobre temas planeados num gestor de
tarefas e numa wiki, com agentes do mesmo fornecedor. Os identificadores abaixo são
exemplos desse caso.

## Leitura de um só agente numa fonte grande

Uma issue com 197 comentários e ≈526 mil caracteres (exemplo: a issue principal de uma
integração de dados). Em todas as execuções com um só agente faltaram itens: as leituras
foram de 12 a 133 comentários. A execução que leu 12 tinha uma regra que a obrigava a dar
conta de cada frase das fontes centrais e gastou o orçamento nisso. Num caso medido, o
comentário 11 remetia para o 14, que tinha o item em falta e não foi lido.

## Leitura por fatias

- 29 leitores leram 54 fontes ou partes de fonte por inteiro em cerca de 10 minutos, em
  fatias de ≈40 mil caracteres cortadas na fronteira de comentário. Saíram 6 363 factos.
- Dos 2 349 itens que em algum momento estiveram por fazer, por decidir ou em falta, a
  reconciliação deu: 33% feitos, 16% duplicados, 4% ultrapassados, 32% abertos e 14%
  incertos. Os abertos e incertos foram consolidados em 984 itens canónicos.
- Ler isto ao contrário: sem reconciliação, cerca de metade do que uma leitura completa
  devolve como «por fazer» já estava feito, repetido ou sem objeto.
- Duas fontes enumeradas (issues de 231 e 45 comentários) e o código dos repositórios não
  foram lidos nesta passagem e ficaram declarados na cobertura.
- Não encontrei uma pontuação do registo fatiado contra uma referência independente: a
  medição é de volume lido e de estados, não de recall.

## Responder só a partir de um registo

Medido noutro desenho (registos feitos por um só agente com fecho mecânico, não pelo registo
fatiado): um agente novo que só via o registo recuperou 93% e 96% do que o registo continha,
numa resposta de ≈12 mil caracteres, contra 42 a 68 mil caracteres das respostas originais.
Custou 148 mil tokens contra 383 a ≈450 mil da execução que fez o registo (entre um quarto e
um terço). A qualidade passou a depender só do registo:

- o que não entrou no registo não voltou;
- sem cobertura no registo, nenhuma resposta avisou que só se tinham lido 12 de 197
  comentários;
- sem data e estado por linha, três itens já feitos apareceram como por fazer nas duas
  respostas.

## Limites

Duas execuções por variante, um único avaliador, referência construída por pooling (um
teto, não a verdade: nenhuma referência leu tudo). Um só tema por medição. Os números servem
para escolher o método, não como expectativa de recall noutro tema ou com outro modelo.
