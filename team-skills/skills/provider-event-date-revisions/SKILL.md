---
name: provider-event-date-revisions
description: Decidir que data e que versão de um evento contam quando o fornecedor corrige, repete ou só estima as datas (resultados, pagamentos, divulgações, agendas). Usa quando as datas do fornecedor podem mudar, repetir-se ou não ser confirmadas e o código as agrupa por etiqueta de período, junta datas próximas, soma pagamentos ou responde «como se sabia no dia X»; e quando, por essa causa, um evento desaparece, aparece em dois dias, conta a dobrar ou tem datas diferentes em dois ecrãs. Não para calendários de datas fixas, séries de preços, conversão de fusos horários nem retenções por atraso do fornecedor.
---

# Datas de eventos que o fornecedor corrige, repete ou só estima

A data de um evento é uma afirmação do fornecedor num certo dia, e muda. O código tem de decidir
duas coisas: **que linhas são o mesmo evento** e **que versão conta**. Um erro aqui não falha: um
evento desaparece ou conta duas vezes.

**Evidência.** Três correções numa plataforma de dados, 2026-12, com testes e revisão independente.
Estavam integradas mas ainda não instaladas quando isto foi escrito. Os números vêm só dessa
plataforma.

As regras são as que serviram na origem. Antes de as copiar, confirma como o teu fornecedor etiqueta,
corrige e confirma datas, e mede as distâncias entre elas.

Aqui, `known_at` é o dia em que a plataforma recolheu o que o fornecedor dizia. Uma *observação* é uma
linha: uma data de evento, vista num `known_at`. As *versões* de um evento são todas as observações
dele, com a mesma data ou com outra.

## Que linhas são o mesmo evento

1. **A etiqueta do período não chega.** O fornecedor usava o trimestre civil da divulgação, não o
   período fiscal. Em 33 entidades (98 pares) havia duas divulgações, a 20 dias ou mais, na mesma
   etiqueta. Agrupar pela etiqueta apagava uma; tratar cada data como um evento contava duas vezes
   uma remarcação.
2. **Usa etiqueta e distância à primeira data.** Regra adotada: mesma etiqueta e até 45 dias da
   primeira data (a mais antiga no calendário) é o mesmo evento; mais longe é outro. Conta da
   primeira, não da anterior, para datas próximas não fazerem cadeia. O 45 serve divulgações
   trimestrais: mede as tuas distâncias antes de o copiar. Dois eventos reais a 45 dias ou menos
   ainda contam como um. Só um período fiscal verdadeiro na origem resolve isso.
3. **O mesmo pagamento em duas datas.** 14 pares em 12 entidades: mesma fonte, valores iguais até
   0,5%, 1 a 5 dias de distância. O total somava os dois e o ano seguinte parecia um corte. Conta a
   data de evento mais tardia e *marca* a outra; não a apagues. Estes limites servem pagamentos
   trimestrais ou anuais. Com pagamentos semanais ou mais frequentes podem juntar dois verdadeiros.
   Confirma na fonte que a data mais tardia é a certa: se o fornecedor *antecipou* o pagamento e a
   data antiga ficou guardada, esta regra escolhe a errada.

## Que versão conta

4. **Ganha a última conhecida.** É a de `known_at` maior. Para «como se sabia no dia X», tira
   primeiro as versões conhecidas depois de X. O par repetido da regra 3 é a exceção: em cada uma das
   duas datas ganha a última observação, mas entre as duas conta a mais tardia no calendário, mesmo
   que a outra tenha sido vista depois.
5. **Escolhe a versão antes de aplicar o intervalo.** Uma data remarcada para fora da semana pedida
   continua a substituir a que estava dentro. Filtrar primeiro mostra a data velha.
6. **Desempata sem depender da ordem das linhas.** Como `known_at` é um dia, a mesma recolha pode
   trazer o valor publicado e uma estimativa velha. Ganha o publicado, depois a data de evento mais
   tardia, depois uma chave estável.

## Como usar a marca de repetido

- Fica na linha que não conta. Diz que data conta e em que dia essa data foi conhecida.
- Recalcula-a em cada execução, sobre a última observação de cada data. Sai quando a regra deixa de
  valer.
- Quem lê escolhe primeiro a última observação de cada data e só depois vê a marca. Uma marca só numa
  observação antiga não conta.
- Retira a data inteira, em todas as observações, antes de limites, páginas, janelas e contagens.
- «Como se sabia no dia X»: só vale se a data que conta já era conhecida em X. Uma correção posterior
  pode tirar a marca da observação atual; para o passado não mudar, não reescrevas as observações
  antigas, ou recalcula a marca só com o que se conhecia em X.
- Em totais, a ordem importa. Primeiro corta na data até onde o cálculo lê: a marca só vale se a data
  que conta ficou dentro do corte, senão o pagamento desaparece. Depois retira as datas marcadas. Só
  no fim divide por anos ou outros períodos: ver a marca dentro de cada ano contaria duas vezes um par
  a 30 de dezembro e 2 de janeiro.

## Ausência não é «não houve»

Resposta sem eventos, coluna em falta, resposta que se contradiz e erro são quatro estados.
Regista-os separados. Uma data só estimada que já passou pode ser um evento real que nunca foi
confirmado: não a apagues sem contar quantas são verdadeiras. Uma entidade com linhas contraditórias
é recusada sozinha; antes, uma só derrubava as páginas de todas.

## Uma regra, um sítio, todos os leitores

Lista os leitores antes de mudar a regra: listas, calendários, contagens, resumos, cálculos
periódicos. Na origem eram seis, e dois já tinham regras diferentes. Põe a regra num só sítio por
repositório. Se houver duas implementações, compara as duas com séries aleatórias contra uma versão
simples e independente.

Casos que o teste tem de ter:

- remarcação para dentro e para fora do intervalo pedido;
- duas divulgações reais na mesma etiqueta, e três datas seguidas a 30 dias (a terceira é outro
  evento);
- publicado e estimativa no mesmo dia, com as linhas nas duas ordens;
- par repetido com a data que conta depois do corte, ou conhecida só depois do dia X;
- par repetido a cavalo de dois anos, com o corte depois das duas datas: conta uma vez, no segundo;
- a mesma pergunta «no dia X» antes e depois de uma correção posterior: a resposta não muda;
- pagamento antecipado com a data antiga ainda guardada: o resultado que decidiste, por escrito;
- marca presente só numa observação antiga.

## Limites e quando não usar

Uma plataforma e dois tipos de evento. A data que fica pode estar errada em 1 a 5 dias, e dois
pagamentos legítimos iguais e tão próximos contariam como um (nenhum caso conhecido). Se a origem dá
um identificador estável do evento, usa-o em vez destas regras. Esta Skill não autoriza leituras em
produção nem correções a dados já gravados.
