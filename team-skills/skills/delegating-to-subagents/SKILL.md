---
name: delegating-to-subagents
description: Delegar trabalho em subagentes a partir de uma sessão coordenadora (implementação em paralelo, leitura ou extração em massa, revisão independente seguida de correção), quando é preciso dividir a posse de ficheiros, escrever pedidos curtos, lançar por vagas dentro do limite de agentes simultâneos e aceitar o que volta sem confiar no auto-relato. Inclui o que tornar mecânico na receção de uma investigação delegada e onde pôr esse rigor. Não para uma tarefa que o próprio agente faz de uma vez, nem para decidir merges, contas de modelo ou autorizações na ausência do dono.
---

# Delegar em subagentes e aceitar o que volta

A decisão que esta Skill muda: **o relatório de um subagente é auto-relato.** «Testes verdes»,
«li tudo», «nada por fazer» são afirmações a conferir, não factos. O coordenador fica com a
integração, com a verificação e com o que tem de acontecer sempre, e garante isso por código
em vez de o pedir ao modelo.

Esta Skill organiza a delegação dentro da autorização que já existe. Não autoriza push,
merge, deploy, gastos nem escrita em sistemas externos; essas decisões continuam com o dono.
Para coordenação sem o dono, com merges e contas de modelo, há a Skill
`overnight-agent-orchestration`; para rever um PR ou relatório entregue,
`independent-review-of-agent-work`; ambas opcionais, se estiverem disponíveis.

**Evidência.** Dois dias de trabalho com dezenas de subagentes por sessão (2026-12): leitura
de um tema por 29 leitores, implementação em worktrees paralelos e medições de fecho mecânico.
Números e limites em [references/evidencia.md](references/evidencia.md).

## Procedimento

1. **Divide com posse explícita.** Um worktree e um ramo por agente que escreve, criados da
   mesma base; ficheiros atribuídos sem sobreposição e escritos no pedido; commits locais. O
   coordenador junta os ramos, corre a suite completa e só depois publica, se estiver
   autorizado. Um agente só de leitura não precisa de worktree: escreve só o seu ficheiro.
2. **Escreve pedidos que se cumprem sem o teu histórico:** estado atual (refs, SHAs), âmbito,
   ficheiros que pode tocar, o que não fazer, como validar, e sempre «diz o que não foi
   verificado». Para trabalho em massa, as instruções vão num ficheiro e cada agente recebe
   um pedido curto com caminhos; a saída vai para ficheiro e a resposta é uma linha (estado,
   contagens), para não encher o teu contexto.
3. **Lança por vagas.** Há um limite de agentes simultâneos (20 numa sessão observada; varia
   com o ambiente) e limites de uso nos conectores. Primeiro os mais lentos, que são os que
   leem por conectores. Um subagente não lança subagentes: diz-lho, e orquestra tu.
4. **Confere a receção por script.** Ficheiro presente, formato válido, contagens iguais às
   da entrada, cada id de entrada presente uma vez, linha de cobertura presente. Relança o
   que falhe. A frase de resposta do agente não é a prova.
5. **Antes de assentar uma conclusão num relatório, reabre as três ou quatro fontes que a
   sustentam.** A cobertura declarada também é auto-relato: confere-a contra o registo de
   chamadas de ferramentas, quando houver.
6. **Revisão independente, depois correção confirmada.** Depois de implementar, um revisor
   com contexto limpo, instruído a formar opinião a partir do código e não da descrição do
   autor, classifica os achados por gravidade com um cenário concreto. Depois, um agente de
   correção confirma cada achado (reproduz ou lê o código) antes de o corrigir e diz quais
   rejeitou e porquê.
7. **Integra e reporta estados separados:** implementado, revisto, integrado localmente,
   suite completa verde, publicado. Não digas mais do que o último estado que verificaste.

## O que tornar mecânico numa investigação delegada

- **Garante por código o que tem de acontecer sempre:** cada linha extraída tem destino
  visível (resposta ou lista do que ficou de fora, com o texto); cada fonte enumerada e não
  lida tem motivo; cada fonte grande foi fatiada ou lida acima de um mínimo; cada veredicto
  traz citação do outro lado. Corre tu a verificação na receção, com a tua configuração: o
  executor não se dispensa a si próprio.
- **Põe o rigor onde se perde mais:** volume lido e fontes enumeradas que ninguém abriu.
  O orçamento do agente é fixo; exaustividade num sítio tira atenção dos outros. Obrigar a
  dar conta de cada frase das fontes centrais levou a ler 12 de 197 comentários.
- **Uma verificação garante que há veredicto, não que está certo.** Amostra e confere.
- **Saída em duas partes:** um resumo curto para o dono, só com o que pede ação, e um anexo
  verificável à parte. Uma resposta de 40 a 69 mil caracteres não é resposta.
- **O que o agente exclui por âmbito aparece ao dono** numa lista curta «talvez do tema», com
  o texto de cada item. O dono decide o âmbito.

## Sinais de que a delegação falhou

- Dois agentes editaram o mesmo ficheiro, ou um agente fez push sem ser pedido.
- A conclusão final cita o relatório do subagente e nenhuma fonte.
- O contexto do coordenador encheu com respostas longas dos subagentes.
- Um achado da revisão foi corrigido sem ser confirmado, ou rejeitado sem razão escrita.
- A verificação mecânica passa e o resumo tem dezenas de milhares de caracteres.

## Quando não aplicar

Uma tarefa curta que o próprio agente faz de uma vez; trabalho em que dividir custa mais do
que fazer; qualquer passo de produção, credenciais ou dinheiro, que esta Skill não autoriza.
