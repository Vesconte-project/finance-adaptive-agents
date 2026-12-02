---
name: agent-diagnostics-without-data-copies
description: Desenhar ou rever o acesso limitado e auditado de agentes de IA a dados de produção para diagnosticar e depurar, quando não pode haver cópias, extrações ou réplicas fora do servidor e o risco é a soma de muitos acessos pequenos. Usa ao desenhar ou rever esse acesso, incluindo o catálogo de leituras, os limites, o detalhe por entidade, a verificação de regras novas e a identidade com que os agentes chamam o servidor. Não para acesso de utilizadores humanos a um produto nem para a vista pública de um dataset.
---

# Diagnóstico por agentes sem cópias dos dados

Os agentes precisam de ver o suficiente para perceber porque é que um build retém uma entidade
ou porque é que uma contagem caiu. O pedido mais fácil é "dá-me uma cópia" ou "dá-me SQL só de
leitura". O perigo não é um acesso grande e visível: é **muitos acessos pequenos que somados
põem metade da base fora do servidor**. O desenho tem de limitar essa soma, não só cada pedido.

A decisão que esta Skill muda: **que caminho de leitura propor** e com que limites. Não concede
acesso a dados, credenciais ou ao servidor.

**Caso de origem.** Modelo decidido pelo dono de uma plataforma de dados financeiros num host
único, 2026-11, depois de várias recusas de expor produção. A entrada de estado periódico
estava em uso; a entrada de diagnóstico a pedido, os limites e a verificação em sombra estavam
em desenho. É uma decisão de desenho com razões, ainda não um histórico de operação. Ver
[references/modelo-2026-11.md](references/modelo-2026-11.md).

## Regras de base

- **Nenhuma cópia persistente fora do servidor.** Nem cópia local, extração, túnel, réplica,
  dump "só para testar", cache de respostas, nem exposição em massa. O que pode sair são
  respostas limitadas e auditadas do catálogo abaixo, e só os campos que o dono definiu.
- **O dono define a fronteira de cada resposta:** que agregados, identificadores e campos de
  caso podem sair do servidor, e se quem os recebe os pode guardar. Se o dono decidir que nada
  sai, a inspeção fica no servidor (por exemplo, um agente ou job que corre lá e só devolve o
  veredito).
- **Fontes públicas: por omissão, sem exceção.** Recomenda tratar também dados públicos na
  origem (registos regulatórios, cotações) como dados que não saem: a curadoria, o histórico e
  a ligação entre fontes podem torná-los sensíveis ou licenciados, mesmo quando cada valor é
  público. No caso de origem, o dono fixou esta regra sem exceções; noutro ambiente, a decisão
  é do dono.
- **Nunca correr código de um PR não integrado contra produção**, mesmo só de leitura. Uma
  transação READ ONLY não contém código hostil nem um erro que lê demais. O código que lê
  produção é o integrado, revisto e lançado pelo caminho normal.
- **Sem SQL genérico.** Um catálogo de leituras fechado e revisto substitui o acesso livre.
  Cada leitura tem um propósito, uma forma de saída e um limite.

## Um catálogo, duas entradas

1. **Estado periódico.** Um retrato do estado operacional (builds, contagens, retenções,
   frescura) que o servidor produz e qualquer agente autorizado lê. Responde à maior parte das
   perguntas sem tocar em entidades.
2. **Diagnóstico a pedido.** Leituras do mesmo catálogo com parâmetros limitados, para um caso
   concreto. Passam pelos limites abaixo e ficam auditadas.

Uma leitura nova entra no catálogo por revisão e merge, como código. Um agente não acrescenta
leituras em tempo de execução.

## O que sai em cada resposta

- **Agregados com célula mínima.** Uma contagem ou média só sai se a célula tiver pelo menos
  k entidades (k=5 no caso de origem); abaixo disso a resposta diz `<k`, com o valor de k
  configurado (no caso de origem, "<5"). Escolhe k com o dono;
  confirma também que diferenças entre respostas (totais menos subtotais) não reabrem a célula.
- **Detalhe por entidade só para casos sinalizados.** A entidade aparece com valores reais só
  quando um critério **revisto, integrado e lançado** a sinalizou. E só as linhas e os períodos
  desse caso, não o histórico inteiro da entidade.
- **Limites por identidade do lado do servidor**, com alerta ao aproximar e recusa ao passar:
  casos por resposta, pedidos por hora e entidades distintas numa janela móvel (no caso de
  origem: 50 casos por resposta, 20 pedidos por hora, 50 entidades distintas em 7 dias). A
  janela de entidades distintas é a que trava a soma; as outras travam rajadas. O servidor só
  aplica limites ao nível que consegue distinguir: se vários agentes partilham uma credencial,
  o limite é partilhado por eles.
- **Teto global de entidades distintas**, somado entre todas as identidades e definido pelo
  dono. Sem ele, acrescentar fornecedores ou identidades multiplica o total, que é exatamente o
  risco a limitar.
- **Auditoria completa:** quem pediu, que leitura, que parâmetros, que entidades saíram.

## Regras novas verificadas em sombra

Para saber o efeito de um critério novo sem o correr contra produção a partir de um PR, corre-o
**em sombra**, depois de integrado. Se já corre no servidor um build ou job periódico, revisto
e aprovado (no caso de origem, o build noturno), calcula lá o critério novo ao lado do atual.
Se não houver nenhum, uma opção é um job agendado no servidor, lançado pelo caminho normal de
release. Em ambos os casos escreve só agregados da diferença (quantas entidades entram,
saem, por motivo), sujeitos à mesma célula mínima. Só depois de lido o resultado é que o
critério passa a decidir, e só então as suas entidades podem ser detalhe.

## Identidade dos agentes

- Uma identidade de máquina verificável pelo servidor ao nível em que os limites são
  contados (nunca a pessoal do dono), com token de curta duração e revogável. No caso de
  origem, escolheu-se uma por fornecedor de agentes; se precisares de limites por agente,
  cada agente precisa da sua identidade.
- Um helper faz a chamada e devolve só a resposta: o agente nunca vê o token.
- **Diz a verdade sobre a fronteira.** Se o agente corre na estação com o mesmo utilizador do
  helper, as guardas locais são cooperativas: um agente determinado lê o que o helper lê. A
  fronteira real é o que o servidor aceita (catálogo, limites, células mínimas) e a revogação
  rápida do token. Desenha os limites no servidor.

## Sinais de que o desenho está a falhar

- Um pedido de "uma cópia pequena só para testar" aceite como exceção.
- Um agente que corre um script de um ramo contra a base "porque é só SELECT".
- Uma leitura do catálogo cujos parâmetros permitem percorrer todas as entidades.
- Limites só por pedido, sem janela de entidades distintas.
- Agregados sem célula mínima, ou células que se reconstroem por diferença.
- Limites aplicados só no helper local.

## Quando não aplicar

Dados sem valor nem sensibilidade fora do servidor; ambientes de desenvolvimento com dados
sintéticos; acesso de utilizadores humanos a um produto (usa o modelo de autorização do
produto). Esta Skill não autoriza ler produção: o acesso continua a ser decisão do dono.

## Relacionadas opcionais

Se estiverem disponíveis: `agent-authority-broker` (onde vive a credencial e o que é imposto
ou cooperativo), `public-projections-of-confidential-data` (fugas por agregação e percurso numa
vista pública), `production-faithful-integration-proofs` (dryruns de leitura). Este pacote não
depende delas.
