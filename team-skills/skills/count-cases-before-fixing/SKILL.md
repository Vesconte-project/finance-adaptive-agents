---
name: count-cases-before-fixing
description: Contar em dados reais, com uma consulta só de leitura, quantos casos existem de cada problema possível antes de começar a corrigi-lo. Usa quando uma auditoria, uma leitura de código ou uma ronda de revisão deu uma lista de problemas de dados ou de comportamento sem se saber quantas vezes acontecem; quando alguém vai abrir trabalho, ou mais uma ronda de revisão, para um caso que ninguém viu; e quando um filtro ou uma exclusão parece obviamente certo mas ninguém contou o que retira. Não para erros já reproduzidos, código ainda sem dados, falhas de segurança, perda de dados ou operações que não se desfazem, onde não se espera pela contagem, nem para decidir se um problema fica registado (contar nunca é razão para não o registar).
---

# Contar os casos antes de corrigir

Ler código mostra o que pode acontecer, não o que acontece. Cada correção de um caso possível traz
revisores, que encontram casos mais raros, que pedem mais código. **Regista todos os problemas.
Propõe trabalho só nos que a contagem justifica.**

**Evidência.** Uma plataforma de dados, 2026-12. A leitura do código deu cerca de 59 problemas
possíveis. Um deles levou oito rondas de revisão e cerca de 3400 linhas, sem aprovação; a contagem
deu zero casos em 32 lotes guardados ao longo de cinco meses. Uma só consulta, de cerca de um
minuto, encontrou três problemas reais (33, 9 e 12 entidades), corrigidos com cerca de 1700 linhas.
Também esses vieram da leitura do código: o erro não é ler, é trabalhar sem contar.

## O que fazer

1. Escreve cada problema como uma condição contável: que linhas provam que aconteceu.
2. Junta as perguntas numa consulta só de leitura. Cada pergunta leva um denominador: em quantas
   entidades o caso se conseguiria ver.
3. Testa-a numa base descartável com casos inventados: tem de apanhar cada um e ignorar os normais.
   Sem essa base, troca as tabelas por `VALUES` ou diz que não foi testada.
4. Em produção, corre-a só quem está autorizado. Se não és tu, entrega-lhe a consulta pronta. A
   saída leva contagens; identificadores e datas de exemplo, só se puderem sair dali.
5. Usa a tabela para decidir, ou para recomendar a quem decide. Regista o número, o denominador, a
   data e o gatilho que reabre o problema.

| A contagem diz | O que fazer |
| --- | --- |
| Há casos e o resultado sai errado | Corrige. O número dá a ordem; os exemplos são os primeiros testes. |
| Há casos, mas não se sabe se o resultado sai errado | Segunda consulta só a esses casos, com datas e valores, se houver autorização para os ver. Numa delas, 112 valores revistos em 18 entidades eram correções legítimas do fornecedor: problema cancelado. |
| Só conta quem *podia* ter o caso | É exposição, não erro. Reescreve a condição. |
| Zero, com denominador grande e dados a entrar | Não comeces nem peças outra ronda, e propõe suspender o que está aberto. Prioridade baixa e gatilho escrito. |
| Zero, com denominador pequeno ou nulo | Não sabes. Conta de outra forma ou deixa «por medir». |
| Zero, porque nada grava esse dado | Resolve antes de ligar essa escrita, não depois. |
| O filtro também retira casos bons | Não o apliques. Procura um sinal que separe os dois lados. |
| Não se consegue contar | Diz isso a quem decide. Não o trates como zero. |

## Como um zero engana

- **Denominador pequeno.** Duas perguntas deram zero, mas só 6 de 346 entidades tinham a segunda
  fonte onde o caso se via.
- **Escrita desligada.** Ninguém gravava aquele tipo de evento há meses. «Já não pode surgir» não é
  o mesmo que «não há casos»: prova-o à parte.
- **Coluna nula.** Uma comparação com `NULL` não devolve linhas, e parece que está tudo igual.
- **Janela.** Zero no lote atual não exclui casos que duraram um dia e desapareceram.
- **Suposição errada.** A pergunta dizia que uma tabela só tinha 8 entidades; o total mostrou 333.

## Um filtro conta-se dos dois lados

Antes de aplicar uma exclusão, conta o que retira bem e o que retira mal. Ignorar datas nunca
confirmadas parecia óbvio, mas o fornecedor só marcava «confirmado» quando tinha o valor final.
Havia cerca de 600 datas passadas por confirmar, sem se saber quantas eram verdadeiras. A mudança
parou.

## Exceções

Segurança, perda de dados e operações que não se desfazem: não esperes pela contagem, porque o
primeiro caso já sai caro. Segue o processo urgente do projeto, com as aprovações dele.

## Consulta reutilizável (PostgreSQL)

```sql
BEGIN TRANSACTION READ ONLY;
SET LOCAL statement_timeout = '90s';  -- exemplo: usa o limite do teu ambiente se for menor; se não chegar, divide
SET LOCAL max_parallel_workers_per_gather = 0;  -- menos carga na base
-- Nomes genéricos. A pergunta Q2 acrescenta (20, observável) e (21, casos) a «linhas» e «achados».
WITH linhas(ordem, linha) AS (      -- lista fixa: sem casos aparece 0, a linha não desaparece
  VALUES (0, 'universo'), (10, 'Q1 observável'), (11, 'Q1 casos')
), q1_obs AS (                      -- denominador: só onde o caso se conseguiria ver
  SELECT entity_id, event_date AS dia, batch_id, amount FROM events WHERE amount IS NOT NULL
), q1_casos AS (                    -- o problema: dois valores no mesmo lote
  SELECT entity_id, dia FROM q1_obs
  GROUP BY entity_id, dia, batch_id HAVING count(DISTINCT amount) > 1
), achados AS (
  SELECT 0 AS ordem, entity_id, NULL::date AS dia FROM entities
  UNION ALL SELECT 10, entity_id, dia FROM q1_obs
  UNION ALL SELECT 11, entity_id, dia FROM q1_casos
)
SELECT l.linha, count(DISTINCT a.entity_id) AS entidades,
       count(a.entity_id) AS n,     -- linhas no «observável», casos nos «casos»: para taxas usa «entidades»
       count(DISTINCT a.entity_id) FILTER (WHERE a.dia >= CURRENT_DATE - 400) AS entidades_400d,  -- só nas Q
       max(a.dia) AS ultimo_dia     -- se existir, usa a data de gravação: antiga, a escrita pode estar desligada
-- Só se os identificadores puderem sair dali:
--     , (array_agg(DISTINCT a.entity_id) FILTER (WHERE a.ordem % 10 = 1))[1:15] AS exemplos
FROM linhas l LEFT JOIN achados a USING (ordem)
GROUP BY l.ordem, l.linha ORDER BY l.ordem;
ROLLBACK;
```

## Limites e quando não usar

Vem de um só projeto. Não se mediu o custo em tokens nem se provou que os casos a zero nunca vão
acontecer. Não uses para um erro já visto e reproduzido, nem para código que ainda não tem dados.
Não autoriza leituras em produção nem dispensa o revisor de dizer tudo o que encontra. Suspender um
trabalho não o aprova, e as regras do teu projeto mandam sobre esta Skill.
