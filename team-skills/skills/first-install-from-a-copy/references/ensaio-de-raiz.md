# Folha do ensaio a partir do zero

Lê isto ao preparar o ensaio, ao escrevê-lo ou ao rever o de outra pessoa. Uma página por ensaio. O que
fica em branco é um resultado: diz que ninguém viu.

## Antes de começar

| Campo | O que escrever |
| --- | --- |
| Pergunta | O que este ensaio decide (por exemplo: «as ferramentas aceitam uma máquina vazia?») |
| Ponto de partida | Sistema e versão, o que já estava instalado, como se confirmou que estava vazio |
| Cópia usada | Real ou sintética, versão em que está, tamanho, como foi feita |
| Versão instalada | Identificador exato do código e das imagens; o ficheiro final ou uma variante |
| Alvo | Versão a que a base tem de chegar |
| Serviços a fingir | Um por linha, com o que cada um supõe sobre o verdadeiro |
| Diferenças do laboratório | Contentor em vez de máquina, horas mudadas, limites cortados, privilégios a mais |

Um ensaio com um remendo só do laboratório (janela de horas alargada, reserva de disco reduzida) prova o
percurso com esse remendo. Escreve-o ao lado do resultado.

## Percurso

Para cada passo: comando exato, hora de início e de fim, saída, e o que ficou no sítio. Se paraste para
arranjar alguma coisa à mão, o passo **falhou**, mesmo que tenha acabado bem. Numa instalação por suporte
externo num emulador, o instalador parou antes de tocar no disco porque um passo de rede tinha um limite de
25 segundos e a máquina era lenta; ao recomeçar o serviço à mão, acabou sozinho. O resultado certo é «não
correu sem ajuda».

## Margens

Só num laboratório descartável, com dados a fingir. Cortar a energia, encher o disco ou trocar bytes não se faz
na máquina em uso nem na única cópia.

| Margem | O que tem de acontecer |
| --- | --- |
| Palavra-passe ou chave errada | Recusa clara, nova tentativa possível, nada escrito |
| Ligação cortada a meio, curta e longa | A curta é absorvida; a longa acaba em falha e limpa a metade |
| Cópia cortada num ponto limpo, ou um byte trocado | Falha. Uma verificação rápida pode não ver o byte trocado: lê tudo |
| Disco cheio, antes e a meio | Recusa antes de começar, ou falha com a causa e limpeza |
| Interrupção (teclado, janela fechada, corte de energia) | Retoma ou recusa; nunca aceita a metade como boa |
| Segunda execução depois de acabar | Não muda nada |
| Duas execuções ao mesmo tempo | A segunda é recusada |
| Máquina errada, dois discos, arranque noutro modo | Recusa antes de tocar no disco |
| Suporte esquecido na máquina | Arranca o sistema instalado, não o instalador |
| Reinício no fim, e corte de energia | Volta sozinho, com o trabalho automático no estado em que estava |

Escolhe as margens pelo dano. Marca as que não correste.

## Fecho

- **Provado**, com o degrau: leitura, contentor, emulador, máquina alugada, máquina final, dias de uso.
- **Não provado**: uma linha por coisa, com quem a pode fechar e quando.
- **Tempos medidos** e o tamanho com que foram medidos. Não os apresentes como previsão.
- **Recusas encontradas** e como se passou por cada uma. Se foi preciso afrouxar uma verificação, isso é uma
  decisão de quem responde por ela, não um detalhe do ensaio.
- **Limpeza** do laboratório, incluindo os valores a fingir que ficaram em registos.
- **O que mudou desde o ensaio.** Se o código ou o alvo avançarem, diz que passos têm de ser repetidos.
