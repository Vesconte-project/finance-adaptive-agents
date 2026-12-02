# Exemplos e modelo de planeamento de trás para a frente

Os exemplos são ilustrativos. As horas, durações e regras de gate são de um ambiente de
origem; substitui-as pelas que leres na fonte do teu ambiente (por exemplo,
`<margem mínima antes de uma run, se existir>`). Nunca as copies como regra.

## Exemplo 1: correção que tem de chegar antes de uma run noturna

Meta (ilustrativa): "os registos afetados recuperam na run noturna das 22:30 UTC".

| Passo (de trás para a frente) | Duração/regra | Hora-limite |
|---|---|---|
| Primeira run que usa a correção | Run US agendada | 22:30 |
| Gate do deploy, se existir | `<margem mínima antes de uma run>` (aqui, 45 min) e janelas proibidas | O deploy tem de começar até às 21:45 |
| Deploy (build, ativação, verificação) | Até 30 min | — |
| CI no main depois do merge | ~10–15 min | Merge até às ~21:15 |
| Run das 20:00 a decorrer | O gate adia qualquer pedido feito antes das ~20:10 | Merge a partir das ~20:15 |
| Dryrun com dados reais do head final | ~20 min, em paralelo com o CI do PR | Até às ~20:00 |
| Revisão do head final | — | Até às ~19:30 |

Resultado: merge às 20:50 pelo dono (que tinha autorizado o merge), deploy verificado, registos
recuperados na run das 22:30. Um merge às 19:42 teria ficado adiado até à manhã seguinte.

## Exemplo 2: instalação bloqueada por inputs inexistentes

O instalador exigia vários inputs que o host ainda não tinha (por exemplo, orçamentos de
espaço por componente e um registo de referências). Em vez de "fica para outro dia":
- os orçamentos foram derivados de medições reais (2× a maior release guardada, medida na hora),
  rotulados como derivados e aceites pelo dono antes do uso, porque o gate pedia um limite
  operacional e não um valor autoritativo externo;
- o ledger ficou vazio só depois de confirmar na API que não havia intenções a adotar;
- o registo foi gerado a partir de documentos e recibos atuais;
- o `plan` correu a mesma admissão do `apply` e apanhou dois defeitos do host, que foram
  corrigidos num PR revisto. A instalação passou à segunda tentativa, no mesmo dia.

## Exemplo 3: o que fica preparado quando o prazo é amanhã

Quando um passo só pode correr amanhã (fim de semana, outra janela), deixa hoje: o leitor ou o
dryrun selado e revisto, com o SHA256 e a janela recomendada; a mensagem para o próximo agente;
os critérios de aprovação; e a lista do dia com as horas. Amanhã o trabalho começa às 08:30 com
a execução, não com a preparação. Se o passo exige autorização, a lista diz quem a dá e
quando.

## Modelo

```markdown
**Meta:** <efeito> até <hh:mm UTC> porque <razão>.
**Caminho até ao efeito (de trás para a frente):**
- <primeira run/uso> — <hh:mm>
- <gate/janela> — regra — <hh:mm limite>
- <deploy> — duração — <hh:mm>
- <CI> — duração — merge até <hh:mm>
- <revisão/prova> — até <hh:mm>
**Em paralelo agora:** <provas, mensagens, instruções ao humano>
**Autorização:** <quem autoriza merge/deploy/rollback> | **Sem autorização:** <instruções com hora para o humano>
**Inputs em falta e como os obter hoje:** <derivado de… (aceite por <quem>) / versão menor / prova em leitura>
**Fatia mínima:** <o que entra> | **Depois:** <melhorias, com prazo>
**Se falhar:** <rollback existente, ou risco reportado se não houver> → <nova tentativa até hh:mm> → <senão: nova hora e o que fica pronto>
```
