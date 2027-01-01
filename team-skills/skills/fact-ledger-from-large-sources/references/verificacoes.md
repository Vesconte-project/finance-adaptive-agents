# Guiões de verificação e de corte

Descrição dos cinco guiões que acompanharam o registo medido (2026-12). O catálogo não aceita
ficheiros executáveis nem uma pasta de guiões, por isso ficam aqui em prosa e pseudo-código:
escreve-os na linguagem que tiveres, na pasta de trabalho, e corre-os tu, o coordenador.
Os nomes de ficheiros são os do caso medido; troca-os à vontade.

Onde está «recomendado», é um passo que o guião medido não fazia e que se acrescenta aqui
porque a sua falta deixava uma perda silenciosa possível. Não foi medido.

Regras comuns: lê JSONL linha a linha, ignora linhas vazias, conta (não ignores) as que não
são JSON válido, e imprime sempre as contagens. Uma contagem que não bate é motivo para
relançar o lote ou a fatia, não para seguir em frente.

## 1. Juntar (passo 4)

Entrada: os ficheiros dos leitores (`ledger-<fatia>.jsonl`). Saída: `registo.jsonl`
ordenado por data e `cobertura.json`.

```text
para cada ficheiro ledger-*.jsonl, por ordem de nome:
    para cada linha não vazia:
        tenta ler JSON; se falhar: invalidas += 1; continua
        se tem "cobertura": guarda-a em cobertura, com o nome do ficheiro
        senão, se tem "id" e "tipo": guarda-a em linhas
        senão: sem_id += 1                      # recomendado; o guião medido largava-as
ordena linhas por (data ou "9999", id)          # as sem data ficam no fim
escreve registo.jsonl e cobertura.json
imprime: ficheiros, linhas, linhas de cobertura, invalidas, sem_id,
         contagem por tipo, total de caracteres do registo
```

Conferência da receção (recomendado; no caso medido fez-se à mão):

- ids únicos em todo o registo;
- cada fatia do índice tem o seu ficheiro e exatamente uma linha de cobertura;
- as fatias com `lida_por_inteiro: false` ou com `nao_lido` preenchido são relançadas ou
  ficam declaradas na cobertura final;
- um ficheiro com zero linhas de facto é suspeito: abre-o antes de o aceitar.

## 2. Lotes de reconciliação (passo 5)

Entrada: `registo.jsonl`. Saída: pares `cand-NN.jsonl` e `fechos-NN.jsonl`.

- Candidatos: tipo `pendencia`, `decisao_por_tomar` ou `lacuna`, pela ordem do registo
  (por data).
- Fechos: tipo `feito`, `correcao` ou `decisao`.
- Forma compacta de cada linha, para caber: `id`, `data` cortada ao minuto, `tipo`, `fonte`
  (a `parte` se existir, senão a fonte), `texto`, e `refere` só quando não está vazio. Sem
  `citacao`.

```text
lote = 110 candidatos seguidos
para cada lote:
    mais_antiga = menor data entre os candidatos do lote que têm data
    fechos_do_lote = fechos sem data
                   + fechos com dia(data) >= dia(mais_antiga)
    escreve cand-NN.jsonl e fechos-NN.jsonl na forma compacta
    imprime: n.º do lote, candidatos, fechos, caracteres dos fechos, mais_antiga
imprime: lotes, candidatos, fechos
```

Lê os caracteres impressos: os primeiros lotes, os mais antigos, recebem quase todos os
fechos. Se um par não cabe no contexto de um reconciliador, reduz o lote. A comparação é
por dia, por isso um fecho do mesmo dia mas de hora anterior entra no lote; o reconciliador
decide pela data completa.

Receção de cada lote (recomendado, além da verificação que o próprio reconciliador faz): o
conjunto de ids de saída é igual ao conjunto de ids do `cand-NN.jsonl`, uma linha por id, e
cada `estado` é um dos cinco.

Variante não medida: para reconstituir o estado numa data passada, corta os candidatos e os
fechos anteriores a essa data. Foi tentado e interrompido a meio; não há resultado.

## 3. Estado final (depois da reconciliação)

Entrada: `registo.jsonl`, as saídas dos reconciliadores (`estado-NN.jsonl`) e
`cobertura.json`. Saída: `estado-atual.jsonl` e `cobertura-resumo.txt`.

```text
registo = mapa id -> linha
estado  = mapa id -> linha de estado (a última lida para cada id)

raiz(i, vistos):
    e = estado[i]; se não existe: devolve ("sem_estado", i)
    se e.estado = "duplicado" e e.duplicado_de existe
       e e.duplicado_de não está em vistos e é diferente de i:
        devolve raiz(e.duplicado_de, vistos + {i})
    devolve (e.estado, i)              # ciclo, auto-referência ou fim da cadeia

candidatos = linhas do registo de tipo pendencia, decisao_por_tomar ou lacuna
para cada candidato c:
    conta estado[c].estado (ou "sem_estado")
    se estado[c].estado = "duplicado": repeticoes[raiz(c)].junta(c)
para cada candidato c com estado próprio "aberto" ou "incerto":
    exporta id, estado, tipo, tema, data (ao minuto), fonte (parte), depende_de, texto,
            porque (só se incerto), repetido_em = tamanho de repeticoes[c]
    omite os campos vazios ou zero
ordena por (tema, data); escreve estado-atual.jsonl
imprime: candidatos, com estado, contagem por estado, abertos + incertos,
         caracteres, n.º de temas
```

Recomendado: lista à parte os candidatos `sem_estado` e os duplicados cuja cadeia acaba num
ciclo ou num item sem estado. No guião medido, esses itens não eram exportados nem listados:
os sem estado só se viam na diferença entre duas contagens impressas, e os de cadeia em
ciclo nem isso. Trata-os como «incerto» com a razão, ou relança o lote.

Resumo de cobertura, uma linha por linha de cobertura dos leitores:

```text
fonte | partes lidas | total | lida por inteiro | não lido | remete para
```

e, no fim, uma linha com as **fontes enumeradas e não lidas**. No caso medido essa linha
foi escrita à mão (duas issues e o código dos repositórios). Recomendado: calcula-a como a
lista enumerada no passo 1 menos as fontes com fatia no índice, e acrescenta as partes
citadas em `remete_para` que nenhuma fatia cobriu.

## 4. Lotes de consolidação (passo 6)

Entrada: `estado-atual.jsonl`. Saída: `entrada-NN.jsonl`.

```text
fonte_do_id(id) = id sem o sufixo "-fNN-NNN" ou "-NNN"
ordena as linhas por (fonte_do_id, data, id)
apaga os entrada-*.jsonl de uma corrida anterior     # senão ficam lotes velhos
escreve lotes de 170 linhas seguidas
imprime: abertos + incertos, n.º de lotes
```

A consolidação só junta dentro de cada lote. Ordenar por fonte e data põe juntos os itens
da mesma conversa, mas a mesma coisa dita em fontes diferentes cai em lotes diferentes e
fica repetida. Ordenar pelo `tema` do reconciliador talvez reduza isto; não foi medido.

## 5. Conferência final (depois da consolidação)

Entrada: os `entrada-NN.jsonl` e as saídas dos consolidadores. Corre por lote e no total.

```text
entrada = conjunto dos ids de todas as linhas de entrada
membros = lista de todos os ids em "membros" de todas as linhas de saída
falha se: alguma linha de saída não é JSON válido
          algum id aparece mais de uma vez em membros         # repetido
          entrada - conjunto(membros) não é vazio              # perdido
          conjunto(membros) - entrada não é vazio              # inventado
imprime: itens de entrada, itens canónicos, tópicos, itens canónicos que dependem do dono,
         e a lista de perdidos, repetidos e inventados
```

Só depois de esta conferência passar é que o estado consolidado serve de entrada à
resposta. Junta-lhe o resumo de cobertura e as contagens do guião 3.
