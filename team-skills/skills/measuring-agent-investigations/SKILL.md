---
name: measuring-agent-investigations
description: Medir se agentes de investigação ou de leitura encontram o que há nas fontes, ao comparar briefs, regras escritas, fecho mecânico na receção ou modelos numa tarefa de investigação (levantamento de pendências, preparação de uma implementação, auditoria de documentação contra código). Cobre a escolha das tarefas de medição, a referência por pooling, o número de execuções e o ruído, a classificação de cada falha pela correção que pede, a higiene para que os agentes medidos não vejam perguntas nem resultados, e as convenções de pontuação e de custo. Não para escolher o modelo de uma unidade de código, nem para rever um PR ou o relatório de um agente.
---

# Medir se os agentes investigam bem

A decisão que esta Skill muda: **mede-se com objetivos como o dono os escreve, não com
perguntas fechadas.** Uma pergunta fechada traz consigo o critério de «feito»: diz o que
procurar e quando parar. Numa medição com doze perguntas fechadas, o agente só com a pergunta
acertou 93% dos itens; as regras de investigação custaram 2,5 vezes as chamadas de
ferramentas e acrescentaram 4 pontos, dentro do ruído. Não sobrou espaço para medir nada. Com
objetivos abertos («vê o que temos para fazer no tema X»), o objetivo sozinho ficou entre 28%
e 52% da referência e as variantes separaram-se.

Esta Skill orienta uma medição. Não autoriza gastar orçamento de execuções, nem escrever nas
fontes que os agentes medidos leem; essas decisões continuam com o dono.

**Evidência.** Três medições numa organização (2026-12-02), com um avaliador e duas
execuções por variante nos objetivos abertos. O que se mediu e os limites estão em
[references/evidencia.md](references/evidencia.md). As convenções de pontuação e de custo
estão em [references/protocolo.md](references/protocolo.md).

## Quando aplicar

- Comparar formas de pedir a mesma investigação: objetivo sozinho, regras escritas, brief do
  coordenador, verificação mecânica na receção.
- Saber se trocar de modelo muda o resultado de uma tarefa de investigação ou de leitura.
- Decidir se uma regra nova de investigação vale o que custa em chamadas e tokens.

## Procedimento

1. **Escolhe objetivos reais, escritos numa frase, como o dono os escreve**: sem lista de
   fontes e sem critério de fim. Usa pelo menos dois tipos de tarefa (levantamento de
   pendências, preparação de uma implementação, auditoria de documentação contra código),
   porque o mesmo tratamento subiu o recall num objetivo e baixou-o noutro. Perguntas
   fechadas servem para confirmar que um facto se encontra, não para comparar métodos.
2. **Constrói a referência por pooling**: um agente com instrução para ser exaustivo, mais os
   achados de todas as execuções, cada item verificado na fonte (numa divergência, nos dois
   lados). Trata a referência como teto, não como verdade: nenhuma referência leu tudo, e as
   execuções acham itens que ela não tinha. Fixa o denominador antes de comparar e trata os
   itens novos à parte (ver o protocolo).
3. **Duas execuções por variante, e linha de base do mesmo modelo.** Cada variante corre pelo
   menos duas vezes com o mesmo modelo e a mesma configuração, e há sempre uma variante «só o
   objetivo» com esse modelo. Comparar com a linha de base de outro modelo mistura efeitos.
   Com duas execuções e um avaliador, **diferenças abaixo de cerca de 20 pontos são ruído**,
   salvo se os intervalos das execuções não se tocarem. Compara sempre a diferença com a
   dispersão entre execuções do mesmo braço.
4. **Classifica cada falha.** A classe diz que correção faz sentido; a média não diz.

   | Classe | O que aconteceu | Correção que aponta |
   | --- | --- | --- |
   | Nunca encontrada | a fonte não foi enumerada | enumerar por relações (issues citadas, filhas, ramos), não só por título |
   | À vista e não aberta | enumerada, lida só por pesquisa ou não aberta | abrir antes de descartar; ler as fontes pequenas enumeradas |
   | Lida e não reportada | fonte lida, item ausente da resposta | ver no ficheiro de trabalho se falhou a extração ou o fecho |
   | Volume | a parte com o item não foi lida | fatiar a fonte grande ou impor um mínimo de leitura |
   | Veredicto errado | o item está lá com o juízo errado | exigir a citação do outro lado e conferir veredictos |

   Classifica também os bloqueios do ambiente (por exemplo, limites de uso de um conector) à
   parte, para não os confundir com falhas do agente. Corrigir uma classe costuma mover a
   perda para outra: volta a medir depois de cada correção.
5. **Higiene.**
   - Não guardes perguntas, referência, respostas e pontuações onde os agentes medidos
     pesquisam (o repositório, a wiki, o gestor de tarefas que leem). Um `git grep` devolve
     linhas dessas pastas mesmo com instrução para não as abrir. Se não as puderes tirar
     dali, dá o filtro de exclusão já escrito em cada comando de pesquisa e confere depois no
     registo de chamadas (que o filtro escrito baste não foi medido).
   - Nenhuma fonte lida pode apontar para os resultados. Houve uma fuga através de uma página
     do dono que passou a ter correções tiradas da medição e uma ligação para os resultados.
   - Não corrijas as fontes enquanto ainda medes sobre elas. Uma correção a meio obrigou a
     tirar itens do denominador e a recalcular as execuções anteriores. Corrige depois da
     última execução, ou regista a correção como mudança de ambiente.
   - Regista os refs, a data e a hora de cada execução e o que mudou nas fontes entre elas.
6. **A cobertura declarada pelo agente é auto-relato.** «Li por inteiro» ou «não abri a pasta
   excluída» conferem-se contra o registo de chamadas de ferramentas quando existir. Sem
   registo, diz no relatório que a cobertura vem do próprio agente.
7. **Pontua com convenções escritas e reporta o custo**, como está no
   [protocolo](references/protocolo.md): o texto que o dono lê, meio ponto para cobertura
   parcial, denominador fixo, todos os falsos alarmes verificados, recall de itens separado
   da cobertura de tópicos, chamadas, tokens, custo por item e tamanho da resposta.
8. **Separa o medido do desenhado.** Uma regra nova tirada das falhas de uma medição é
   desenho até ser medida. Diz qual é qual no relatório e na regra que daí sair.

## Sinais de que a medição não está a medir

- A linha de base já está acima de cerca de 90%.
- A variante ganha menos do que a dispersão entre execuções e o relatório chama-lhe ganho.
- Os títulos dos tópicos estão quase todos na resposta e ninguém contou os itens.
- Uma resposta cita números ou achados que só existem nos resultados de uma medição anterior.
- O denominador mudou a meio sem nota, ou execuções antigas ganharam crédito retroativo.
- O relatório diz «o agente leu tudo» e a fonte dessa frase é o próprio agente.

## Quando não aplicar

- Escolher o modelo, a conta ou o esforço para uma unidade de código: isso mede-se em
  unidades de código. Usa a Skill de seleção de modelos da tua organização, se existir.
- Rever um PR ou o relatório de um agente: isso é revisão, não medição. Há a Skill
  `independent-review-of-agent-work`, opcional, se estiver disponível.
- Avaliar uma resposta isolada, sem variantes a comparar.

As Skills `topic-investigation-depth`, `documentation-code-drift-audit` e
`delegating-to-subagents`, se estiverem disponíveis, trazem números destas medições para as
respetivas tarefas; esta Skill trata só do método de medir.
