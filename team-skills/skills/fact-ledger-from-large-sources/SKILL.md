---
name: fact-ledger-from-large-sources
description: Ler uma fonte ou um tema demasiado grande para uma só leitura (uma issue com dezenas ou centenas de comentários, uma página acima de cerca de 60 mil caracteres, todas as issues e páginas de um tema) cortando-o em fatias para leitores paralelos que só extraem factos para um registo, reconciliando depois o estado de cada pendência e juntando duplicados antes de responder. Usa quando há subagentes disponíveis e a pergunta é o que está por fazer, por decidir ou em falta. Não para fontes que cabem numa leitura nem para perguntas fechadas sobre um facto.
---

# Ler por fatias para um registo de factos

A decisão que esta Skill muda: **quando a fonte não cabe numa leitura, não a leias tu.** Um
agente sozinho lê uma parte, nem sempre diz qual, e responde como se tivesse lido tudo. Por
fatias, cada parte é lida por inteiro por um leitor que só extrai; a resposta sai depois, só
do registo, e o registo diz o que ficou por ler.

Esta Skill organiza leitura e extração dentro dos acessos que já tens. Não autoriza escrever
nas fontes. Leitores, reconciliadores e consolidadores só escrevem o seu ficheiro de saída.

**Evidência.** Um tema com uma issue de 197 comentários (≈526 mil caracteres): leituras de um
só agente leram entre 12 e 133 comentários e perderam itens em todas as execuções. Por fatias,
29 leitores leram 54 fontes ou partes por inteiro em cerca de 10 minutos e extraíram 6 363
factos. Números e limites em [references/evidencia.md](references/evidencia.md).

## Quando usar

- Uma issue com dezenas ou centenas de comentários, uma página acima de ≈60 mil caracteres,
  ou um tema cujas fontes juntas não cabem numa leitura.
- A pergunta é «o que está por fazer / por decidir / em falta», e itens antigos podem já
  ter sido fechados, corrigidos ou repetidos noutro sítio.

Não usar numa fonte que cabe numa leitura: lê-a por inteiro. Nem para uma pergunta fechada
sobre um facto concreto: procura-o e confirma-o.

## Procedimento

1. **Enumera e exporta.** Lista as fontes do tema (issues com todos os comentários, seguindo
   a paginação até ao fim; páginas e as suas filhas). Exporta cada uma para ficheiro, com a
   data de cada comentário, e mede o tamanho em caracteres.
2. **Fatia** em partes de ≈40 mil caracteres, sempre na fronteira de um comentário ou de um
   título, nunca a meio. Um bloco maior fica sozinho numa fatia marcada como excedente.
   Guarda um índice: id da fatia, fonte, alcance (comentários *a* a *b*, linhas), primeira
   e última data, tamanho.
3. **Um leitor por fatia.** O leitor só extrai: não resume, não responde, não decide o que é
   importante nem o que está «no tema». Uma linha por facto atómico, com fonte, parte, data,
   tipo, texto autónomo com identificadores, citação literal, de quem depende e ligações
   («fecha», «corrige», «substitui», «bloqueia») com o alvo descrito. Termina com uma linha
   de cobertura. Instruções completas em [references/papeis.md](references/papeis.md).
4. **Confere a receção por script**, não pela resposta do leitor: JSONL válido, ids únicos,
   uma linha de cobertura por fatia com `lida_por_inteiro`, e cada fatia do índice com o
   seu ficheiro. Relança a fatia que falhe. Junta os ficheiros num registo ordenado por data.
5. **Reconcilia por lotes.** Candidatos são as pendências, decisões por tomar e lacunas;
   fechos são os feitos, correções e decisões de data igual ou posterior ao candidato mais
   antigo do lote. Cada candidato recebe aberto, feito, ultrapassado, duplicado ou incerto,
   com a prova. «Feito» só com um fecho posterior e identificadores coincidentes; na dúvida,
   «incerto» com a razão. Nunca por semelhança de palavras.
6. **Consolida.** Ordena os abertos e incertos por tema, junta o que é a mesma ação sobre o
   mesmo objeto sob um nome comum, com a lista de membros. Confirma por script que cada id de
   entrada está em exatamente um item de saída.
7. **Responde a partir do estado consolidado e da cobertura**, não das fontes: o que depende
   do dono primeiro, depois por tema; no fim, o que foi lido por inteiro, o que ficou por ler
   (fontes enumeradas e não exportadas, partes citadas em `remete_para` que nenhuma fatia
   cobriu) e quantos itens foram dados como feitos, duplicados e incertos.

## Armadilhas

- **Um leitor que filtra apaga.** Um campo de importância ou de «fora do tema» no leitor
  transforma uma omissão numa decisão invisível. Quem decide o âmbito é quem responde, à vista.
- **Sem data e estado por linha, o feito passa por fazer.** Quem responde só a partir de um
  registo sem estado repete pendências fechadas há semanas.
- **Sem cobertura no registo, a resposta não avisa do que falta.** O registo é o teto: o que
  não entrou não volta, e quem lê só o registo não o pode saber.
- **Cortar a meio de um comentário** parte um facto em dois e tira-lhe a data.
- **Pedidos e respostas grandes enchem o coordenador.** Instruções num ficheiro, pedido curto
  com os caminhos, saída para ficheiro e resposta de uma linha (contagens).
- **Lotes separados não veem os duplicados uns dos outros.** Ordenar por tema antes de cortar
  os lotes reduz isto; diz que pode restar repetição entre lotes.
- **Muitos leitores de uma vez.** Há limite de agentes simultâneos e de uso dos conectores:
  lança por vagas, primeiro os que leem por conectores, que são os mais lentos.
