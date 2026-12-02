---
name: bounded-memory-batch-builders
description: Corrigir ou rever um builder/ETL noturno ou um passo de publicação cuja memória cresce com o histórico total (leitura de tabelas inteiras, comparações por janela min/max, upserts de listas completas) e chega ao limite do cgroup ou é morto por OOM. Usa para desenhar a versão em streaming e a prova de memória antes do merge; não para escolher MemoryMax.
---

# Builders em lote com memória limitada

Um builder que funcionava quando o histórico era pequeno passa a ser morto por OOM
quando os dados crescem, sem nenhuma alteração de código. Subir o limite de memória adia
o problema; a correção é a memória depender do tamanho do lote, não do histórico.

**Caso de origem (2026-10).** Um worker com cgroup de 2 GiB e 256 MiB de swap:
- um builder de eventos de resultados lia duas tabelas inteiras com `mappings().all()`,
  copiava tudo para dicts, agrupava e ordenava em memória e fazia upsert da lista
  completa. Foi morto por OOM 39 s depois de arrancar, a seguir a outra fase pesada;
- a versão em streaming manteve resultados idênticos e baixou o pico para cerca de
  160 MiB com 1,6 M observações;
- noutro worker, uma comparação de preços antes da publicação lia "todas as entidades do
  lote entre a data mínima e a máxima do lote". Um lote misturava uma linha antiga de uma
  entidade com as de hoje de centenas, e essa janela retangular puxava quase a tabela
  inteira (1,6 M linhas para 6 históricos). Pedir só as chaves exatas do lote baixou o pico
  de 2,4 GiB para 0,4 GiB.

## Padrões que crescem com o histórico

- `fetchall()`/`.all()`/`read_table()` de uma tabela ou cache inteira para filtrar depois.
- Uma janela de comparação construída com o min/max de um lote heterogéneo: um retângulo
  `entidades × [data mínima, data máxima]` em vez das chaves `(entidade, data)` do lote.
- Agrupar, deduplicar ou ordenar coleções inteiras em Python quando a base podia ordenar.
- Upsert de uma lista completa numa chamada.
- Ler um ficheiro colunar inteiro para obter resumos (máximos, contagens, presença).

## Desenho em streaming

1. **Cursor do lado do servidor** com partições limitadas (por exemplo, 500–5 000 linhas).
   Num driver que precisa de transação para cursores com nome, abre-a explicitamente.
2. **Ordena na base pela identidade de deduplicação**, de forma que todas as linhas da mesma
   identidade cheguem contíguas. Depois reduz em streaming (`groupby`) com a mesma regra de
   escolha do código antigo, mantendo em memória só o grupo atual (um grupo pode ser maior
   do que um lote de leitura; o que importa é o tamanho do grupo, não o do lote). Atenção à
   normalização: se a identidade em Python usa `strip()`/`upper()`, ordena pelo mesmo valor
   normalizado e com uma ordenação binária (em PostgreSQL, por exemplo, `COLLATE "C"`), ou
   os grupos partem-se.
3. **Escreve em lotes fixos** dentro da mesma transação que o código antigo usava. O
   streaming não pode mudar a atomicidade nem a semântica de "último escritor" quando duas
   identidades colidem.
4. **Comparações por chave exata:** junta com `unnest(chaves[])`, ou equivalente, em vez de
   janelas retangulares; limita o número de chaves por pedido.
5. **Resumos colunares em lotes** (`iter_batches`), guardando só o agregado por entidade.
   Um agregado por entidade também cresce com o número de entidades: demonstra um limite
   para o estado retido, ou usa redução em streaming, agregação na base ou spill para
   disco.
6. **Uma interrupção nunca fecha como sucesso.** Para interrupções que o processo apanha,
   captura `BaseException` para marcar o build como falhado e volta a lançá-la. Um OOM kill
   ou `SIGKILL` não corre nenhum handler: aí, o estado durável tem de ficar "em curso" ou
   ser decidido por quem supervisiona (supervisor, ledger ou transação que nunca chegou a
   commit), conforme a semântica real da aplicação.

## Prova antes do merge

- **Equivalência:** os mesmos resultados que o código antigo (fingerprint de linhas
  completas) em dados sintéticos com os padrões difíceis: duplicados entre fronteiras de
  lote, empates, normalização de identificadores e colisões entre fontes.
- **Volume proporcional à produção**, não um exemplo pequeno. Se tiveres acesso autorizado de
  leitura, ou se o utilizador te der os números, calibra as contagens com a produção (só
  contagens). Não consultes a produção por iniciativa própria. Sem esses números, usa
  históricos sintéticos progressivamente maiores e regista que escala de produção fica por
  verificar.
- **Pico a cardinalidade crescente:** com o tamanho de lote fixo, mede o pico de memória a
  números crescentes de entidades e de linhas por grupo. Um pico que cresce com eles não
  está limitado.
- **No mesmo processo e depois da fase anterior:** mede o RSS máximo do processo que
  executa e, se houver uma fase pesada que o precede, corre-a antes, porque a memória retida
  soma. Define a meta com folga face ao limite (por exemplo, < 50% do cgroup).
- **Base real descartável**, quando o ambiente a tiver e o utilizador a permitir: um backend
  com o mesmo comportamento de cursores e transações (por exemplo, PostgreSQL em contentor,
  sem rede). Sem ela, diz que garantias (cursores, transações, rollback numa interrupção)
  continuam por provar e não marques a prova de memória como completa.
- **Morte abrupta:** se a aplicação tiver um ledger ou estado de build durável e houver um
  ambiente de teste local ou descartável que tu próprio arrancaste, e o utilizador o
  permitir, mata lá o worker a meio (`SIGKILL`) e confirma esse estado a partir de fora do
  processo morto. Nunca mates workers ou processos partilhados, de staging ou de produção.
  Sem esse ambiente, regista a verificação do estado após morte abrupta como não provada.

## Sinais de alerta

- OOM sem traceback, ou um erro de pipe "worker saiu sem resultado" num subprocesso.
- Um pico de memória do cgroup numa fase que processou poucas entidades (amplificação).
- Memória a crescer de semana para semana com o mesmo número de entidades.

## Quando não aplicar

Tabelas pequenas e limitadas por desenho, ou passos em que a carga completa é exigida pelo
algoritmo e cabe com folga medida. Nesses casos, documenta o limite e mede-o.
