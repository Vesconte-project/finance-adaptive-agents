# A escada da prova: dizer quão forte é um «testado»

**Decisão:** até onde um resultado verde autoriza a avançar, e o que fica por provar no degrau seguinte.
Lê isto ao escrever o relatório de uma prova, ao juntar resultados de várias, ou quando alguém vai decidir
com base na palavra «testado».

**Evidência.** Ensaios de uma instalação, num só projeto, em dezembro de 2026, com base sintética, serviços a
fingir e um emulador. A máquina final e os dias de uso não tinham sido vistos quando isto foi escrito.

## Marca cada afirmação

- **LIDO**: alguém abriu o código, o manual ou o registo.
- **CORRIDO**: alguém executou, com data e saída guardada.
- **SUPOSTO**: nem uma coisa nem outra. Uma suposição pode ficar, com esse nome.

Um CORRIDO leva sempre o degrau:

| Degrau | O que mostra | O que não mostra |
| --- | --- | --- |
| Teste unitário | A lógica, para as formas usadas | Contratos com o que está instalado |
| Contentor | Ordem, ficheiros, permissões dentro dele | Arranque, disco, núcleo, hardware |
| Emulador | Arranque e decisões do instalador | Tempo real, periféricos, por vezes o fim do percurso |
| Máquina alugada | Hardware e rede verdadeiros | A máquina final, a rede do sítio |
| Máquina final | O caso | As noites, a carga e as falhas que ainda não vieram |
| Dias de uso | O comportamento repetido | O que nunca aconteceu nesses dias |

Verde num degrau não é verde no seguinte. Reposição, corte de energia e trabalho noturno só fecham nos dois
últimos.

## Regras

1. **A diferença fica ao lado da afirmação que enfraquece**, não numa secção de limites no fim. Exemplo que
   funcionou: «do zero até tudo a correr em 564 segundos; contentor em vez de máquina virtual, servidor de
   código local, base vazia». Quem lê só essa linha não conclui demais. Conta também o remendo do laboratório:
   uma reserva de disco reduzida ou uma janela de horas mudada fazem parte do resultado.
2. **Um serviço a fingir prova a ordem, as recusas e as mensagens do teu lado.** Escreve o que cada um supõe
   sobre o verdadeiro e quem o pode confirmar com uma só chamada real autorizada.
3. **«Não vazou nada» precisa de valores plantados.** Põe valores a fingir únicos e procura-os em todos os
   sítios: registos, diário do sistema, argumentos de processos, ficheiros temporários, saída no ecrã. Num
   ensaio procuraram-se 15 valores em 17 sítios: apareceram só dois nomes inofensivos e uma linha colada, e a
   procura mostrou ainda uma chave a fingir deixada no diário pelo próprio laboratório. Limpa no fim.
4. **«Não aconteceu nada» precisa de uma oportunidade para acontecer.** Para provar que as agendas estão
   paradas, põe uma a vencer a cada minuto e espera.
5. **Um teste conta depois de falhar por uma avaria feita de propósito.** Numa verificação, 18 de 19 avarias
   foram notadas, e só depois de se taparem duas falhas dos testes que a própria verificação encontrou. Diz qual
   escapou e porque é aceitável.
6. **«Não visto» não é «funciona» nem «falha».** Um sistema convidado nunca acabou de arrancar no emulador, por
   lentidão. O relatório certo diz isso e nomeia o degrau onde se vai ver.
7. **Mantém uma lista única do que não foi provado**, com o degrau que a fecha e quem o faz. Uma linha sai
   quando esse degrau é corrido, não quando deixa de ser falada.

## Sinais

- O relatório diz «testado de ponta a ponta» e a lista do não provado está vazia.
- As diferenças do laboratório aparecem longe dos resultados.
- Um serviço a fingir foi escrito por quem escreveu o código que o chama, e ninguém o comparou com o real.
- Um resultado de um degrau aparece noutro documento sem o degrau.
