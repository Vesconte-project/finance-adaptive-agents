---
name: pilot-pipeline-retirement
description: Retirar por ordem um piloto, uma pipeline duplicada ou um processo agendado antigo quando outra pipeline já deve fazer o trabalho, sem perder dados, provas nem cobertura. Usa ao planear desligar ou apagar um piloto; ao rever um PR que remove uma agenda, um flow ou um deployment (por exemplo em Prefect); ao decidir o que fazer às linhas que só o piloto gravou; ou quando a pipeline que fica muda de comportamento dias depois de o piloto parar. Não para experimentar algo novo, migrar um esquema nem retirar um serviço sem dados nem leitores.
---

# Retirar um piloto por ordem

Um piloto que corre ao lado da pipeline definitiva raramente está isolado. Outros processos leem as
tabelas dele, contam com as execuções dele e partilham as chaves dele. Apagar o código é a parte
fácil. O risco está no que muda em silêncio na pipeline que fica.

**Evidência.** Um piloto de 8 entidades ao lado de uma pipeline diária com centenas, 2026-12, em
Prefect e PostgreSQL. **A retirada ainda não acabou.** Os passos 1 e 2 foram feitos e instalados. Os
restantes são plano ou preparação, como diz a tabela. Trata-os como proposta, não como prática
provada.

## Procura primeiro o que depende do piloto

- **Cadência partilhada.** A diária fazia uma passagem integral quando passavam 7 dias desde a
  última integral *de qualquer processo*. O piloto fazia uma por dia, por isso a diária ficava
  sempre em modo incremental. Desligar o piloto muda isto uma semana depois, não no dia. Procura
  cada condição «desde a última vez» que não diga de quem. Limita-a à própria pipeline, ou espera
  pela integral dela antes de avançar.
- **Mesma chave.** Uma linha do piloto impedia a diária de gravar a sua confirmação. Apagá-la
  apagaria a única prova. Medido: 152 documentos nas duas recolhas, 2714 só no piloto. Garante que se sabe a
  origem de cada linha (na chave ou noutro registo de proveniência) e reconcilia antes de excluir ou
  apagar.
- **Autoria.** A hora de escrita e «a execução terminou bem» não dizem quem escreveu. Atribui pelo
  ID da execução, commit instalado, âmbito, modo (integral ou incremental) e contagens.
- **Pontas soltas.** Leitores escondidos, rotas administrativas, comandos manuais, nomes no monitor
  e nas previsões, credenciais que só o piloto usa, e processos que descobrem o seu trabalho nas
  tabelas do piloto.

Antes do passo 2, cada dependência encontrada tem um destino decidido.

## A ordem

«Definitiva» é a pipeline que fica. «Inerte» é existir sem fazer nada. «Integral» é reler tudo, e
não só o que mudou.

| Passo | Avança só quando | Estado na origem |
| --- | --- | --- |
| 1. Provar que a definitiva cobre todo o universo | Leituras em produção, por alguém autorizado, antes do merge | Feito |
| 2. Desligar a agenda e deixar o corpo inerte: os nomes ficam, e uma chamada antiga ou manual devolve «saltado» sem contactar fontes nem escrever. Apagar o código que mais ninguém usa | A versão inerte está instalada, não só integrada | Feito (cerca de 7500 linhas apagadas) |
| 3. Observar | Um ciclo agendado completo: agenda inativa, nada por terminar, nenhuma escrita antiga, a definitiva continuou. Se ela tiver uma cadência mais longa, também a primeira integral sem o piloto: compara entidades e linhas com a última dele e explica cada falta (apagada, filtrada, duplicada) | Marcado, sem resultado (uma noite, e a integral 7 dias depois) |
| 4. Os leitores deixam de ver as linhas que só o piloto gravou | Origem gravada e linhas reconciliadas | Só a parte da origem |
| 5. Retirar os nomes dos deployments | O nome já esteve inerte em releases verificadas, em cada componente que o publica | Preparado e revisto |
| 6. Retirar credenciais, monitores e listas de nomes | Nada os lê | Preparado em parte |
| 7. Tratar os dados históricos | Autorização própria e restauro ensaiado | Não começou |

No passo 5, vê o que o teu motor de releases exige. O da origem pedia duas releases seguidas
verificadas, com commits diferentes, em que o nome existia mas estava inerte. Uma release recusada
não contava.

## Regras que evitam surpresas

- **O destino do rollback é uma versão já inerte.** Voltar a uma release anterior pode reativar a
  agenda.
- **«Concluída» com «saltado» não prova dados frescos.** Verifica a data dos dados da definitiva.
- **Restos temporários têm prazo e responsável.** Se o repositório tem um registo de prazos que a CI
  verifica, usa-o. Uma reversão depois do prazo pode ter de o prolongar.
- **Defeitos da definitiva corrigem-se nela.** Uma exceção para o piloto dá-lhe mais um dependente.

## Limites e quando não usar

Um só caso, com um só motor de releases. A primeira integral sem o piloto ainda não tinha sido
vista. Se o piloto não tem agenda, linhas próprias, leitores, chamadas manuais nem estado partilhado, estes
passos são demais: segue as regras do repositório.

Esta Skill só ensina a sair. Um registo de prazos serve para retirar, não para autorizar outro piloto.
Para experimentar algo novo, usa o caminho oficial: num ramo por integrar, ou integrado e aberto só em QA.
Método em `grow-the-existing-path`, se estiver disponível.

Esta Skill não autoriza leituras em produção, instalações, revogação de credenciais nem apagar dados.
