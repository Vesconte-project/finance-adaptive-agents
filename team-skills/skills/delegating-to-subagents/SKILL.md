---
name: delegating-to-subagents
description: Delegar trabalho em subagentes a partir de uma sessão coordenadora com o dono presente ou contactável, sobretudo leitura ou extração em massa, receção de uma investigação delegada (o que tornar mecânico e onde pôr o rigor) e revisão independente seguida de correção; também implementação em paralelo acompanhada pelo dono. Usa quando é preciso escrever pedidos curtos com instruções em ficheiro e resposta de uma linha, lançar por vagas dentro do limite de agentes simultâneos e aceitar o que volta sem confiar no auto-relato. Não para uma tarefa que o próprio agente faz de uma vez, nem para coordenar implementação, merges ou contas de modelo na ausência do dono (overnight-agent-orchestration).
---

# Delegar em subagentes e aceitar o que volta

A decisão que esta Skill muda: **o relatório de um subagente é auto-relato.** «Testes verdes»,
«li tudo», «nada por fazer» são afirmações a conferir, não factos. O coordenador fica com a
integração, com a verificação e com o que tem de acontecer sempre, e garante isso por código
em vez de o pedir ao modelo.

Esta Skill organiza a delegação dentro da autorização que já existe. Não autoriza push,
merge, deploy, gastos nem escrita em sistemas externos; essas decisões continuam com o dono.
Para coordenação sem o dono, com merges e contas de modelo, há a Skill
`overnight-agent-orchestration`, opcional, se estiver disponível.

**Evidência.** Dois dias de trabalho com dezenas de subagentes por sessão (2026-12): leitura
de um tema por 29 leitores e implementação em worktrees paralelos, sem medição comparativa.
Observações e limites em [references/evidencia.md](references/evidencia.md); as medições do
fecho mecânico estão em [references/fecho-mecanico.md](references/fecho-mecanico.md).

## Procedimento

1. **Divide com posse explícita.** Um worktree e um ramo por agente que escreve, criados da
   mesma base; ficheiros atribuídos sem sobreposição e escritos no pedido; commits locais. O
   coordenador junta os ramos, corre a suite completa e só depois publica, se estiver
   autorizado. Um agente só de leitura não precisa de worktree: escreve só o seu ficheiro.
   Aqui fica só o mínimo para uma sessão que o dono acompanha; para cortar um plano em
   unidades com dependências e integrar sem o dono, usa `overnight-agent-orchestration`, se
   estiver disponível.
2. **Escreve pedidos que se cumprem sem o teu histórico:** estado atual (refs, SHAs), âmbito,
   ficheiros que pode tocar, o que não fazer, como validar, e sempre «diz o que não foi
   verificado». Para trabalho em massa, as instruções vão num ficheiro e cada agente recebe
   um pedido curto com caminhos; a saída vai para ficheiro e a resposta é uma linha (estado,
   contagens), para não encher o teu contexto.
3. **Lança por vagas.** Há um limite de agentes simultâneos (20 numa sessão observada;
   depende do ambiente, confirma o teu) e limites de uso nos conectores. Primeiro os mais
   lentos, que são os que leem por conectores. Quem orquestra és tu: diz a cada subagente que
   não lance subagentes (se o ambiente o impede ou só o desaconselha, varia).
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
   rejeitou e porquê. Para o método de revisão em si, `independent-review-of-agent-work`,
   se estiver disponível.
7. **Integra e reporta estados separados:** implementado, revisto, integrado localmente,
   suite completa verde, publicado. Não digas mais do que o último estado que verificaste.

## Quando recebes uma investigação delegada

Se o subagente leu fontes e volta com «o que há por fazer» ou «o que está desatualizado»,
garante por código que cada linha extraída chega ao dono ou a uma lista visível do que ficou
de fora, e põe o rigor no volume lido e nas fontes enumeradas e não abertas. O que verificar,
onde isso saiu pela culatra e o que foi medido: [references/fecho-mecanico.md](references/fecho-mecanico.md).

## Sinais de que a delegação falhou

- Dois agentes editaram o mesmo ficheiro, ou um agente fez push sem ser pedido.
- A conclusão final cita o relatório do subagente e nenhuma fonte.
- O contexto do coordenador encheu com respostas longas dos subagentes.
- Um achado da revisão foi corrigido sem ser confirmado, ou rejeitado sem razão escrita.
- A verificação mecânica passa e o resumo tem dezenas de milhares de caracteres.

## Quando não aplicar

Uma tarefa curta que o próprio agente faz de uma vez; trabalho em que dividir custa mais do
que fazer; qualquer passo de produção, credenciais ou dinheiro, que esta Skill não autoriza.
