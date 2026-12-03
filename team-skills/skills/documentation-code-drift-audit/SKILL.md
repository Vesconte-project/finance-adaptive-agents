---
name: documentation-code-drift-audit
description: Verificar se a documentação de um tema num gestor de tarefas ou numa wiki (issues, critérios de aceitação, páginas de arquitetura, runbooks, páginas de acessos) está em dia com o código, quando o pedido é do género «vê se o Linear e o Notion estão em dia com o código que temos». Usa para fixar componente e refs antes de ler, dar a cada afirmação dos documentos um veredicto com citação do código e procurar o que o código faz e ninguém escreveu onde o dono vai procurar. Não para rever um PR, nem para comparar código com o estado instalado num host, nem para levantar pendências de um tema.
---

# Auditar documentação contra código

A decisão que esta Skill muda: **uma auditoria tem duas direções e só uma aparece sozinha.**
Quem lê os documentos e confere frase a frase encontra afirmações desatualizadas; quase nunca
encontra o que o código faz e não está escrito em lado nenhum, porque ler uma página não
mostra o que lá falta. E «confere» sem citação do código é a maior fonte de erro.

Esta Skill orienta uma leitura. Não autoriza corrigir os documentos nem o código; propõe
as correções e diz quem as faz.

**Evidência.** Uma auditoria repetida sobre o mesmo tema (2026-12, duas execuções por
variante): só com o objetivo, 28% das divergências da referência; com regras genéricas, 38%;
com um brief que fixava âmbito e direção, 72%. Falsos alarmes quase nulos em todas as
variantes: o erro é omitir ou dar «confere» a mais.
Números e limites em [references/evidencia.md](references/evidencia.md).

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
   inteiro; a pesquisa por palavras serve para encontrar, não para excluir.
2. **Direção documentos → código.** Cada afirmação factual dos alvos recebe um veredicto:
   confere, desatualizada ou não verificável, com a citação literal do lado do código (ficheiro
   e linhas, no ref indicado). Lê as descrições das issues frase a frase: perdem para os
   comentários mais recentes, e uma frase de critério enterrada numa descrição é onde mais
   se falha.
3. **Direção código → documentos.** Cada comportamento do inventário recebe «onde está
   escrito», com a citação do alvo, ou «em lado nenhum».
4. **Teste de ausência.** Para cada credencial, ficheiro de configuração e passo de
   ativação que o código exige, nomeia a página onde o dono iria procurar e confirma se lá
   está. Leva a lista do que devia lá estar; não basta ler a página.
5. **Correções primeiro.** Antes de dar um facto como certo a partir de uma especificação,
   procura correções nos comentários recentes; uma correção posterior prevalece, e diz-se as
   duas.
6. **Verifica a premissa antes de passar uma decisão ao dono.** «Falta decidir X» só vai ao
   dono depois de confirmar, no código atual, que X ainda está por decidir.
7. **Responde curto:** primeiro o que o dono tem de fazer ou decidir; depois as divergências
   por gravidade (o que leva alguém a executar um passo errado vem antes de pormenores); por
   fim a cobertura e os refs. Os «confere» vão para um anexo, não para a resposta.

## Armadilhas

- **«Confere» barato.** Com muitas frases para despachar, o veredicto sem citação do código
  passa por certo. Exige a citação, e desconfia de «confere» em critérios que pedem
  comportamento (uma opção, um botão, uma ordem com pré-requisitos).
- **O README como «está escrito».** Responde a outra pergunta; marca à parte.
- **Uma lista longa de «confere» enterra as divergências.** Dois terços a três quartos das
  linhas de uma resposta exaustiva eram «confere»; o dono não encontra o que pede ação.
- **Âmbito ambíguo do ramo.** Sem dizer se o ramo por fundir conta, as execuções só com o
  objetivo não acharam nenhuma das 10 divergências medidas na periferia do ramo.
- **Pesquisa em vez de leitura** no código periférico (vigias, métricas, fecho de execuções)
  é onde ficam os comportamentos por documentar.
