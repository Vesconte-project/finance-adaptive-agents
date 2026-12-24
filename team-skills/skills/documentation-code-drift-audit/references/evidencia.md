# Evidência e limites

Medição de 2026-12-02 numa empresa: «verifica se o gestor de tarefas e a wiki estão em dia
com o código» para uma integração entre dois sistemas internos, com código no ramo principal
e num ramo por fundir. Referência construída por pooling: 50 divergências (28 afirmações
desatualizadas, 22 comportamentos em falta, 22 de gravidade alta), revista depois com as
divergências novas que as execuções acharam e que foram verificadas dos dois lados.

**Denominador.** Durante a medição, um item (um passo de ativação sem configuração nem
credenciais) foi corrigido na própria wiki. Saiu da referência, que passou a **49**
divergências: 28 desatualizadas, 21 em falta, 21 de gravidade alta. As execuções anteriores
foram recalculadas em 49. Todas as percentagens abaixo e na Skill estão em 49 (em falta e
gravidade alta, em 21).

## Recall por variante (duas execuções cada)

Valores por execução; a média do braço entre parênteses.

| Variante | Modelo | Total /49 | Em falta /21 | Gravidade alta /21 |
| --- | --- | --- | --- | --- |
| Só o objetivo | anterior | 28% e 28% (13,5) | 7% e 12% | 6 e 8,5 (7,25) |
| Só o objetivo | novo | 29% e 28% (13,75) | 14% e 2% | 7 e 7,5 (7,25) |
| Objetivo e oito regras genéricas | anterior | 43% e 38% (19,75; 40%) | 12% e 21% | 8 e 7 (7,5) |
| Objetivo e oito regras genéricas | novo | 42% e 35% (18,75; 38%) | 24% e 24% | 7,5 e 6 (6,75) |
| Brief do orquestrador com âmbito e direção | anterior | 65% e 79% (35,25; 72%) | 48% e 69% | 17 e 17 |
| Brief com fecho mecânico | novo | 36% e 35% (17,25; 35%) | 43% e 45% | 10,5 e 8 (9,25) |

O brief do orquestrador não voltou a correr com o modelo novo. Pediu o ramo inteiro como
âmbito; o brief com fecho mecânico pediu só o núcleo do componente. Por isso os 72% misturam
modelo, âmbito e método, e não se comparam diretamente com as linhas do modelo novo. A troca
de modelo não mexeu nas linhas de base (diferenças dentro da dispersão entre execuções).

## Custo

| Variante | Tokens por execução | Tokens por divergência achada |
| --- | --- | --- |
| Só o objetivo | 211 mil (anterior); 180 mil (novo) | 15,6 mil (anterior); 13,1 e 13,2 mil (novo) |
| Regras genéricas | 312 mil (anterior); 294 mil (novo) | 15,4 mil (anterior); 14,6 e 16,9 mil (novo) |
| Brief do orquestrador | 405,5 mil, mais 214 mil para escrever o brief | 11,5 mil sem o brief; 14,5 mil com o brief repartido por duas execuções; 17,6 mil com o brief inteiro numa |
| Brief com fecho mecânico | 472,5 mil, mais 238 mil para escrever o brief | 25,5 e 29,3 mil sem o brief; 39 e 43 mil com o brief inteiro |

Escrever o brief custa perto de uma execução só com o objetivo. A leitura sobre quando vale
a pena (na Skill) é recomendação tirada destes números, não uma medição própria.

## Onde se perdeu

- **Extração (59% a 74% das falhas com regras):** a afirmação ou o comportamento nunca foi
  escrito no ficheiro de trabalho. Cerca de metade porque a fonte não foi lida (código
  periférico lido por pesquisa), o resto com os dois lados lidos: as descrições das issues
  foram extraídas por alto, os comentários frase a frase. Uma frase de critério na descrição
  («a mesma issue nunca cria duas tarefas») falhou em dez execuções seguidas; só a extração
  frase a frase dessa descrição a achou (uma execução inteira, outra a meio e pela razão
  errada).
- **Veredicto (22% a 31%):** quase sempre «onde está escrito? no README», aceite como
  resposta, em quatro execuções com regras em quatro. Uma execução que separou colunas
  (README, gestor de tarefas, wiki) achou mais três.
- **Fecho (o resto):** linhas certas que não chegaram à resposta ou ficaram de fora como
  «adjacentes».
- **Ausência:** a página de acessos foi lida por inteiro e julgada «sem afirmações sobre o
  tema». Só o teste de ausência com a página nomeada (que credenciais deviam lá estar) achou
  que faltavam as credenciais da integração: nas duas execuções com fecho mecânico, contra
  meio ponto nas dez anteriores.
- **Com fecho mecânico:** acabou o README como «escrito», mas o inventário de comportamentos
  ficou curto (39 por execução, escolhidos pelo modelo) e os comportamentos que o README
  descreve, marcados «confere», nunca foram procurados nos alvos. Uma execução aplicou «a
  correção prevalece» sem conferir a correção contra o código e inverteu um critério que as
  dez anteriores tinham acertado. Dois terços a três quartos das linhas da resposta eram
  «confere» ou «não verificável».

## Falsos alarmes

Zero nas dez execuções só com o objetivo, com regras e com o brief do orquestrador; uma
afirmação errada em doze numa execução com fecho mecânico, zero em onze na outra. Todas
verificadas dos dois lados, sem amostragem.

## Limites

- Um tema, um avaliador, duas execuções por variante: diferenças abaixo de cerca de 20 pontos
  são ruído, salvo se os intervalos das execuções não se tocarem.
- A referência é um teto: nenhuma execução nem o avaliador leu tudo.
- A referência favorece o brief: a maior parte dos itens acrescentados na primeira ronda veio
  das execuções com brief. Restringindo aos 30 itens da referência original, o brief achou 16
  e 20,5, as regras 13 e 12,5, o objetivo 10,5 e 10,5. A ordem mantém-se; a distância encolhe.
- Meios pontos, gravidade e a fronteira entre extração e veredicto são juízo do avaliador.
- Os exemplos de divergência são do caso medido e só ilustram o tipo.
- A reescrita de Markdown pelo gestor de tarefas é observação de uso, não foi medida.
