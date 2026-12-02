---
name: shipping-on-time-with-gates
description: Planear e executar uma entrega com prazo explícito (antes da próxima run, até ao fim do dia, antes de uma janela fechar) quando uma alteração de código ou configuração tem de passar gates de entrega (revisão, CI, janelas de deploy, runs ou jobs agendados) antes de ter efeito, sem adiar por defeito e sem cortar salvaguardas. Não se aplica a prazos que não dependem de gates de entrega nem a trabalho exploratório.
---

# Entregar a tempo sem cortar nas salvaguardas

Qualidade e velocidade não são opostas quando o trabalho é planeado a partir do prazo. O erro
comum de um agente cuidadoso é **adiar por defeito**: um input em falta, uma revisão pendente ou
uma janela apertada viram "amanhã", e amanhã aparece outro motivo. O erro oposto é cortar uma
salvaguarda para cumprir a hora. O objetivo é cumprir a meta mantendo os gates: prova, revisão,
rollback e janelas.

**Autoridade.** Um prazo nunca alarga a autoridade do agente. Faz merge, deploy,
instalação, reversão ou nova tentativa só quando o utilizador ou o dono autorizou
explicitamente essa ação neste ambiente. Sem essa autorização, prepara tudo e entrega ao
humano instruções com hora para cada passo.

**Origem.** Este método vem de um dia de operação num projeto em que o dono pediu para não
adiar: uma instalação bloqueada por inputs em falta, dois defeitos só visíveis no host
apanhados pela verificação do instalador e um merge feito depois de uma run em curso, em vez
de ficar para o dia seguinte. É provenance ilustrativa; as horas, regras de gate e volumes
desse dia não se aplicam a outro ambiente.

## Método

1. **Escreve a meta com hora e o porquê.** Por exemplo: "instalado antes da run US das 22:30,
   para as empresas recuperarem esta noite". Uma meta sem hora não orienta decisões.
2. **Planeia de trás para a frente.** A partir da meta, subtrai o caminho até ao efeito: a
   primeira run que usa a mudança e, se existirem, o gate (janelas, margem antes de runs,
   supervisão), o deploy, o CI e a revisão. O resultado é a hora-limite de cada passo (por
   exemplo, "merge até às <hora>"). Lê o calendário real de runs e as regras do gate na fonte
   do ambiente; não as adivinhes nem as copies de outro ambiente. Se não conseguires ler o
   calendário ou as regras, diz isso e trata a hora-limite como não confirmada.
3. **Encontra o caminho crítico e paraleliza o resto.** Enquanto o código está a ser escrito,
   prepara a prova (o leitor, o dryrun, a medição), a mensagem para o próximo agente e as
   instruções para o humano. Nada que possa correr em paralelo deve esperar em série.
4. **Quando falta um input, procura uma forma legítima de o obter hoje.** Às vezes pode ser
   substituído por uma versão mais pequena da mudança, provado em leitura ou derivado de
   observações reais. Um valor derivado tem de ser declarado como derivado, com o método, e
   aceite pelo dono ou pela autoridade do gate antes de ser usado. Se o gate existe para obter
   um valor autoritativo, um valor derivado não conta e o passo fica bloqueado. Nunca inventes
   valores para passar um gate. Se não houver forma legítima, diz exatamente o que falta e quem
   o desbloqueia.
5. **Entrega a fatia mais pequena que produz o efeito.** Separa o que é preciso para a meta do
   que é melhoria. A melhoria entra a seguir, com o seu próprio prazo, e não fica esquecida.
6. **Mantém os gates e torna-os rápidos.** Revisão com um veredito claro, prova fixada à
   revisão exata (por exemplo, o SHA) quando o fluxo o permite, rollback e janelas respeitados.
   O que acelera é preparar tudo para que o gate passe à primeira, não saltá-lo. Se não existe
   rollback automático, não contes com ele: reporta-o como risco e, perto do prazo, trata-o como
   bloqueio até haver um caminho de reversão revisto.
7. **Quando algo falha perto do prazo, decide depressa.** Com autorização para isso, reverte
   pelo caminho de rollback existente, corrige a causa se couber no tempo e volta a tentar. Sem
   autorização, entrega ao dono a decisão e os comandos preparados. Se não couber no tempo,
   declara a nova hora-limite (por exemplo, "amanhã, na próxima janela, preparado de véspera") e
   o que fica pronto entretanto.
8. **Diz a hora em cada mensagem que depende dela**, com o fuso horário. Por exemplo: "faz merge
   entre as <início> e as <fim> UTC". O dono não deve ter de calcular janelas.

Para exemplos ilustrativos (uma correção antes de uma run noturna, uma instalação com inputs
em falta, a preparação de véspera) e um modelo de planeamento, lê
[references/exemplos-e-modelo.md](references/exemplos-e-modelo.md).

## O que não é aceitável

- "Fica para amanhã" sem a hora nova, o motivo concreto e o que fica preparado hoje.
- Cortar uma prova, uma revisão ou um rollback para caber no prazo.
- Esperar por um passo que podia correr em paralelo.
- Propor um merge sem verificar o calendário de runs e as janelas do gate, quando existem.
- Usar o prazo como razão para agir sem autorização.

## Quando não aplicar

Trabalho exploratório sem meta temporal, ou mudanças que, por decisão do dono, só entram numa
janela de manutenção marcada. Mesmo aí, prepara tudo antes da janela.
