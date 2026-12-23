---
name: heavy-read-query-rewrites
description: Reescrever uma consulta de leitura pesada sobre uma tabela com várias versões por chave (calendário, lista, resumo) e verificar que devolve exatamente o mesmo e que o plano novo não traz riscos conhecidos. Usa quando uma consulta dessas percorre ou ordena toda a história em cada pedido, escreve blocos temporários em disco ou demora segundos; ao rever um PR que promete a mesma resposta dela mais depressa; ou quando um teste que lê o `EXPLAIN` dessa consulta em PostgreSQL falha só às vezes. Não para criar um índice isolado, para processos em lote que esgotam a memória, nem para mudar de propósito o que a consulta responde.
---

# Reescrever uma consulta pesada sem mudar a resposta

São duas perguntas diferentes: **a resposta é a mesma?** e **o plano traz riscos novos?** A primeira
não responde à segunda. No caso de origem, uma versão que respondia o mesmo podia falhar em produção
numa época cheia. Foi a revisão do plano que o apanhou, antes do merge.

**Evidência.** Um calendário que ordenava toda a tabela em cada pedido, 2026-12, PostgreSQL 16,
dados sintéticos num portátil carregado. Com 1,92 milhões de linhas: de 11,7 s para 3,7 s, e de 294
442 blocos temporários para 0. Os tempos são só indicativos; os blocos dizem mais.

## A técnica

Primeiro as chaves tocadas pelo intervalo. Depois a versão em vigor, entre **todas** as versões
dessas chaves. Só no fim o intervalo.

```sql
WITH chaves AS (
  SELECT DISTINCT entity_id, event_key FROM events
  WHERE event_date BETWEEN :de AND :ate
), em_vigor AS (          -- todas as versões destas chaves, não só as do intervalo
  SELECT DISTINCT ON (e.entity_id, e.event_key) e.id, e.event_date
  FROM events e JOIN chaves USING (entity_id, event_key)
  ORDER BY e.entity_id, e.event_key, e.known_at DESC, e.id DESC
)
SELECT id, event_date FROM em_vigor
WHERE event_date BETWEEN :de AND :ate
ORDER BY event_date, id;  -- ordena só chaves; junta as colunas largas depois
```

Não se perde nada: se a versão em vigor cai no intervalo, a chave tem lá pelo menos uma versão. Isto
só vale se `chaves` for o grupo inteiro de que a escolha depende (se a regra compara várias datas, a
chave é esse grupo) e se nenhuma coluna da chave for nula, porque o `JOIN` perde essas linhas. Mantém
a ordem dos nulos e os desempates da consulta antiga: em PostgreSQL, `known_at DESC` põe os nulos
primeiro.

## Provar que a resposta é a mesma

1. Compara a consulta antiga com a nova em dados aleatórios, com empates, nulos e versões que entram
   e saem do intervalo. Na origem: 24 000 consultas em SQLite e 12 000 em PostgreSQL, zero
   diferenças.
2. Usa um árbitro: a regra escrita de forma simples noutra linguagem. Sem ele, podes comparar um
   erro consigo mesmo.
3. Tira cada proteção da consulta e confirma que um teste falha. Se nenhum falha, falta esse teste.
4. Uma resposta sai de uma só instrução SQL. Em `READ COMMITTED`, duas instruções podem ver dados
   diferentes; se precisas de duas, usa `REPEATABLE READ`.

## Procurar riscos no plano

Tudo isto corre numa base de testes. Verde quer dizer que estes riscos não apareceram ali, não que o
plano aguenta em produção: escreve no PR o que ficou por verificar.

Os dois primeiros pontos só se aplicam se a base alvo permite planos paralelos e tem pouca memória
partilhada. Vê `SHOW dynamic_shared_memory_type` (com `posix`, em Linux, é `/dev/shm`) e o tamanho no
contentor (`df -h /dev/shm`). Com memória de sobra, um hash paralelo não é defeito.

- **Hash partilhado entre workers.** Um `Parallel Hash` guarda a tabela nessa memória, que num
  contentor Docker tem 64 MB por omissão. Com poucos dados passa; numa época cheia a consulta pode
  falhar por falta de espaço. Na origem, o `SELECT DISTINCT` em `chaves` tirou-o do plano. Não é regra
  geral: o teste seguinte vigia-o, mas só `SET LOCAL enable_parallel_hash = off` o exclui de vez.
- **Teste do plano.** Numa transação, põe a zero `parallel_setup_cost`, `parallel_tuple_cost`,
  `min_parallel_table_scan_size` e `min_parallel_index_scan_size`. Lê o `EXPLAIN (FORMAT JSON)`.
  Exige um nó `Gather` ou `Gather Merge`, senão o teste não provou nada (vê se
  `max_parallel_workers_per_gather` é maior do que 0). Recusa qualquer nó `Hash` com `"Parallel
  Aware": true`.
- **Teste que falha às vezes.** Causa a verificar primeiro: o plano depende de o autovacuum já ter
  passado (`last_autoanalyze` em `pg_stat_user_tables`). Se for isso, corre `ANALYZE` depois de
  inserir e antes do `EXPLAIN`, com um papel que o possa fazer na tua versão. Sem permissão, a tabela
  é saltada só com um aviso: confirma que `last_analyze` mudou.

## Medir e dizer o que piora

Mede com `EXPLAIN (ANALYZE, BUFFERS)`, com volume próximo do real, e escreve no PR também o que
ficou pior. Na origem:

- sem limite de intervalo, uma tabela pequena passou de 1,2 s para 2,6 s;
- com quase tudo dentro do intervalo, até 2,9 vezes mais lento;
- com estatísticas muito desatualizadas, o plano podia ficar quadrático até ao `ANALYZE` seguinte.

Mede todos os leitores da mesma função, não só o que querias melhorar.

## Limites e quando não usar

Um só caso, sem medição em produção. Se um índice resolve, começa por ele. Se a resposta antiga está
errada, corrige-a primeiro, à parte: uma reescrita que também corrige não tem com que se comparar.
Os nomes de nós e os custos são do PostgreSQL 16; confirma na tua versão. Esta Skill não autoriza
correr `EXPLAIN ANALYZE` em produção, porque executa mesmo a consulta.
