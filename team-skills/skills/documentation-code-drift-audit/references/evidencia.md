# Evidência e limites

Medição de 2026-12-02 numa empresa: «verifica se o gestor de tarefas e a wiki estão em dia
com o código» para uma integração entre dois sistemas internos, com código no ramo principal
e num ramo por fundir. Referência construída por pooling (50 divergências; 28 afirmações
desatualizadas e 22 comportamentos em falta; 22 de gravidade alta), revista depois com as
divergências novas que as execuções acharam e que foram verificadas dos dois lados.

## Recall por variante (duas execuções cada)

| Variante | Modelo | Divergências achadas | Em falta (código → documentos) |
| --- | --- | --- | --- |
| Só o objetivo | anterior | 27% e 27% | 7% e 11% |
| Objetivo e oito regras genéricas | anterior | 44% e 37% | 16% e 20% |
| Brief do orquestrador com âmbito e direção | anterior | 64% e 77% | 45% e 66% |
| Só o objetivo | novo | 28% (média) | — |
| Regras genéricas | novo | 38% (média) | — |
| Brief com fecho mecânico | novo | 35% (média) | 43% e 45% |

O valor de 72% citado na Skill é a média do brief do orquestrador; mistura modelo, âmbito
(o ramo inteiro) e método, e não se compara diretamente com as linhas do modelo novo.

## Onde se perdeu

- **Extração (≈60%):** a afirmação ou o comportamento nunca foi escrito no ficheiro de
  trabalho. Metade porque a fonte não foi lida (código periférico lido por pesquisa), metade
  com os dois lados lidos: as descrições das issues foram extraídas por alto, os comentários
  frase a frase. Uma frase de critério na descrição («a mesma issue nunca cria duas tarefas»)
  falhou em todas as execuções até haver extração frase a frase dessa descrição.
- **Veredicto (≈25%):** quase sempre «onde está escrito? no README», aceite como resposta.
  Uma execução que separou colunas (README, gestor de tarefas, wiki) achou mais três.
- **Fecho (o resto):** linhas certas que não chegaram à resposta ou ficaram de fora como
  «adjacentes».
- **Ausência:** a página de acessos foi lida por inteiro e julgada «sem afirmações sobre o
  tema». Só o teste de ausência com a página nomeada (que credenciais deviam lá estar) achou
  que faltavam as credenciais da integração.

## Falsos alarmes

Zero nas variantes do modelo anterior; uma afirmação errada em doze numa execução do modelo
novo, zero na outra. Todas verificadas, sem amostragem.

## Limites

Um tema, um avaliador, duas execuções por variante: diferenças abaixo de ≈20 pontos são
ruído. A referência é um teto: nenhuma execução nem o avaliador leu tudo. Os exemplos de
divergência são do caso medido e só ilustram o tipo.
