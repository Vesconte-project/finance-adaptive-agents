# Exemplo completo e modelo de investigação

## Exemplo: 58 entidades sem dados desde uma data

Ilustração anonimizada de um caso de origem. Datas relativas ao dia D em que os dados pararam;
as contagens mostram o tipo de coincidência que interessa, não um valor a esperar.

| Passo | O que se fez | Resultado |
|---|---|---|
| 1. Datar | Último valor canónico por entidade afetada | 52 entidades paradas no dia D, em duas origens diferentes |
| 2. O que mudou | Histórico de merges (por exemplo `git log --first-parent`) do repositório de ingestão e recibos de deploy, se existirem, entre D e D+3 | Um merge em D+1 passou a excluir entidades com o estado `rejected` |
| 3. Alcance | Entidades afetadas vs não afetadas; o que têm em comum | As 52 afetadas sem evento de retenção eram **exatamente** as 52 com linhas duplicadas no registo (ativa + rejeitada) |
| 4. Escada de evidência | Contagens, depois a origem das linhas rejeitadas (só códigos estruturados), depois o `updated_at` relativo | As rejeitadas eram supersessions antigas, gravadas microssegundos depois da ativa; o loader escolhe a mais recente |
| 5. Porquê agora | Antes do merge, `rejected` não excluía; depois, a linha errada passou a excluir | Condição latente (meses antes) + gatilho (merge em D+1) |
| 6. Corrigir a causa | Resolução por proveniência e identidade, sem precedência por tempo; exclusões contadas e alertadas | Dryrun com o registo real: 58 entram (6 a mais do que as conhecidas), 0 saem |
| 7. Provar com o real | Depois do deploy, datas canónicas das afetadas | Dias em falta preenchidos pela recuperação automática que esse sistema tinha |

O que **não** se fez: apagar as linhas antigas (o padrão volta e podem ser histórico), voltar
atrás no merge (a exclusão de rejeitadas era correta para remoções reais) ou recuperar os dados
à mão antes de a correção estar instalada.

## Modelo de nota de investigação

```markdown
**Sintoma:** <o que se vê, com números>
**Último bom / primeiro mau:** <data/hora> / <data/hora> (fonte: …)
**Mudanças na janela:** <merges, deploys, config, dados, volume, horário> — fonte de cada uma
**Afetados vs não afetados:** <contagens; característica comum; coincidências exatas>
**Evidência (por degrau):**
1. Contagens: … (consulta ou script usado, com versão ou hash se aplicável)
2. Amostras: … (2–3 casos, só datas e códigos)
3. Origem: … (quem escreveu, quando, com que código)
**Condição latente:** …
**Gatilho:** …
**Porque é que antes não falhava:** …
**Correção da causa:** … (PR, prova contra os dados reais)
**Sintoma/recuperação:** … (operação separada, depois da correção instalada)
**Visibilidade acrescentada:** … (para não voltar a ser silencioso)
**Por provar:** …
```

## Perguntas que desbloqueiam uma investigação parada

- Qual é o último dia em que funcionou, e o que entrou entre esse dia e o seguinte?
- Os afetados têm alguma coisa que os não afetados não têm?
- O que mudou de tamanho (volume, histórico, número de entidades) desde que funcionava?
- A hora de execução mudou, ou o comportamento externo varia com a hora?
- Se a hipótese estiver certa, que outro sinal devia existir, e existe?
