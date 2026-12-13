---
name: documentation-code-drift-audit
description: Verificar se a documentação de um tema num gestor de tarefas ou numa wiki (issues, critérios de aceitação, páginas de arquitetura, runbooks, páginas de acessos) está em dia com o código, quando o pedido é do género «vê se o Linear e o Notion estão em dia com o código que temos». Usa para fixar componente, refs e âmbito do ramo antes de ler, dar a cada afirmação dos documentos um veredicto com citação do código e procurar o que o código faz e ninguém escreveu onde o dono vai procurar. Não para rever um PR (independent-review-of-agent-work), nem para comparar código com o estado instalado num host (verify-against-the-host), nem para levantar as pendências de um tema (topic-investigation-depth).
---

# Auditar documentação contra código

A decisão que esta Skill muda: **uma auditoria tem duas direções e só uma aparece sozinha.**
Quem lê os documentos e confere frase a frase encontra afirmações desatualizadas; quase nunca
encontra o que o código faz e não está escrito em lado nenhum, porque ler uma página não
mostra o que lá falta. E «confere» sem citação do código é a maior fonte de erro.

Esta Skill orienta uma leitura. Não autoriza corrigir os documentos nem o código; propõe
as correções e diz quem as faz.

**Evidência.** Uma auditoria repetida sobre o mesmo tema (2026-12, duas execuções por
variante, 49 divergências na referência): só com o objetivo, 28% das divergências; com regras
genéricas, 38% a 40%; com um brief que fixava âmbito (o ramo inteiro) e as duas direções, 72%
(35,25 de 49). Na gravidade alta, o brief achou 17 de 21 nas duas execuções; as outras
variantes, 6 a 10,5. Falsos alarmes quase nulos (1 em 12 afirmações numa execução, 0 nas
restantes): o erro é omitir ou dar «confere» a mais. O resultado do brief não é um efeito
isolado: só correu com o modelo anterior, com o ramo inteiro como âmbito, e parte da
referência veio das próprias execuções com brief. Nos 30 itens da referência original a
distância encolhe (brief 16 e 20,5, regras 13 e 12,5, objetivo 10,5 e 10,5), mas a ordem
mantém-se. Com duas execuções por variante, diferenças abaixo de cerca de 20 pontos são ruído. Números, custos e limites em
[references/evidencia.md](references/evidencia.md).

## Antes de ler: fixa o objeto

Se és o orquestrador, fixa isto no pedido; se o recebeste sem isto, fixa-o tu e diz-o:

1. **O componente** (diretórios, serviços) e o que fica de fora.
2. **Os refs a comparar:** o que está no ramo principal e o que só está num ramo por fundir,
   e se esse ramo conta inteiro ou só nos ficheiros do componente. Todo o veredicto diz
   contra que ref foi dado.
3. **Os alvos de documentação:** as issues do tema (com comentários), as páginas da wiki e
   as páginas onde o dono procura acessos, configuração e passos de instalação. O README do
   próprio repositório não é um alvo quando a pergunta é sobre a wiki ou o gestor de tarefas.

## Procedimento

1. **Inventaria os comportamentos a partir do código**, não do README: comandos e opções,
   chaves de configuração, estados e transições, credenciais e ficheiros que o código lê,
   efeitos externos, códigos de saída, temporizadores. Lê os ficheiros do componente por
   inteiro; a pesquisa por palavras serve para encontrar, não para excluir. Um comportamento
   que o README descreve e que «confere» continua a precisar da direção código → documentos.
2. **Direção documentos → código.** Cada afirmação factual dos alvos recebe um veredicto:
   confere, desatualizada ou não verificável, com a citação literal do lado do código (ficheiro
   e linhas, no ref indicado). Parte as descrições das issues em frases e dá veredicto a cada
   uma: tendem a ser lidas por alto enquanto os comentários recentes são lidos frase a frase,
   e uma frase de critério enterrada numa descrição é onde mais se falha.
3. **Direção código → documentos.** Cada comportamento do inventário recebe «onde está
   escrito», com a citação do alvo, ou «em lado nenhum». Um alvo que só menciona o tema não
   conta como «escrito».
4. **Teste de ausência.** Para cada credencial, ficheiro de configuração e passo de
   ativação que o código exige, nomeia a página onde o dono iria procurar e confirma se lá
   está. Leva a lista do que devia lá estar; não basta ler a página.
5. **Correções, conferidas.** Antes de dar um facto como certo a partir de uma especificação,
   procura correções nos comentários recentes; diz as duas. Uma correção posterior não
   prevalece por ser posterior: confere-a também contra o código. Uma descrição que é critério
   de conclusão e que ninguém corrigiu continua a valer.
6. **Verifica a premissa antes de passar uma decisão ao dono.** «Falta decidir X» só vai ao
   dono depois de confirmar, no código atual, que X ainda está por decidir.
7. **Responde curto:** primeiro o que o dono tem de fazer ou decidir; depois as divergências
   por gravidade (o que leva alguém a executar um passo errado vem antes de pormenores); por
   fim a cobertura e os refs. Os «confere» vão para um anexo, com citação, não para a resposta.

## Quando vale a pena escrever o brief

Medido num tema: escrever o brief custou cerca de 214 mil tokens, perto de uma execução só
com o objetivo. Mesmo contando o brief inteiro numa só execução, o custo por divergência
achada (cerca de 17,6 mil tokens) fica perto do das regras genéricas (cerca de 15 mil), e o
brief achou mais do dobro das divergências de gravidade alta (17 contra 6,75 a 7,5 de média
com regras). O fecho mecânico medido (inventário e veredicto impostos por verificação) custou
25 a 29 mil tokens por divergência sem contar o brief e não subiu o total, mas subiu os
comportamentos em falta e achou as credenciais ausentes nas duas execuções.

Recomendação, não medição: escreve o brief quando a resposta vai levar alguém a executar
passos (ativar, instalar, dar acessos); para uma verificação rápida de coerência, este
procedimento sem brief chega. O fecho mecânico só parece compensar quando o que interessa é
a direção código → documentos e o teste de ausência.

## Armadilhas

- **«Confere» barato.** Com muitas frases para despachar, o veredicto sem citação do código
  passa por certo. Exige a citação, e desconfia de «confere» em critérios que pedem
  comportamento (uma opção, um botão, uma ordem com pré-requisitos).
- **O README como «está escrito».** Responde a outra pergunta; marca à parte.
- **Uma lista longa de «confere» enterra as divergências.** Numa resposta exaustiva, dois
  terços a três quartos das linhas eram «confere» ou «não verificável», sem ação; o dono não
  encontra o que pede ação, e os «confere» errados ficam escondidos na lista.
- **Âmbito ambíguo do ramo.** Sem dizer que o ramo por fundir conta inteiro, as execuções só
  com o objetivo ou com regras acharam 0 a 3 das 10 divergências medidas na periferia do
  ramo; o brief que o dizia achou 8 e 9. Um âmbito estreito também corta contradições dentro
  da própria página de pendentes do dono; essas vão sempre para a resposta.
- **Pesquisa em vez de leitura** no código periférico (vigias, métricas, fecho de execuções)
  é onde ficam os comportamentos por documentar.
- **Markdown reescrito pelo gestor de tarefas.** Um gestor de tarefas pode reescrever o
  Markdown que lá se grava, por exemplo escapando parênteses retos. Ao comparar texto de
  issues com o repositório ou com outra cópia, compara o conteúdo, não os bytes; uma diferença
  só de escape não é divergência. Outras armadilhas de conectores, se estiver disponível, em
  `linear-notion-connector-pitfalls`.
