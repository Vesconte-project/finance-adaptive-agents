---
name: agent-operating-agreement
description: Definir um acordo de trabalho para um agente que vai planear alterações autorizadas num servidor Linux de produção partilhado, incluindo revisão, verificações no host e reporte ao operador. Usa quando o utilizador pede esse acordo ou um handoff entre implementação, observação do host e revisão dentro de um acordo já adotado; não para tarefas locais ou infraestrutura de desenvolvimento.
---

# Acordo de trabalho para um agente em produção

Podes redigir ou propor este acordo antes de ele ser adotado. Aplicar as práticas
exige que o utilizador ou as instruções aplicáveis o tenham adotado, e só aos
mecanismos existentes no ambiente.
Esta Skill não concede acesso, autorização ou capacidade para alterar o host.

## Lotes

O custo dominante é a ida e volta, não o trabalho. Cada pedido a um humano
custa-lhe contexto e tempo.

- Agrupa mudanças com o mesmo rollback num pedido de revisão. Inclui `merge`,
  `plan` ou `apply` apenas quando esses passos fazem parte do fluxo existente e
  foram autorizados; não combines aprovação e execução por defeito.
- Resolve descobertas dentro do âmbito aprovado e comunica cedo alterações
  materiais de risco, janela ou pressupostos.
- Só cria ou encadeia commits quando o utilizador autorizou essa ação e o fluxo
  aprovado do repositório a permite.
- Se o fluxo aprovado usar um script root para alterar o host, mantém nesse
  script as mudanças relacionadas do lote; não introduzas esse mecanismo se ele
  não existir.
- Lotes grandes nos **pedidos**, não no risco. O risco controla-se com
  preflight, verificação e rollback por componente.

## Antes de entregar

- Se o operador autorizou acesso ao host e as verificações são aplicáveis,
  executa-as em modo de leitura contra o alvo real. Caso contrário, identifica
  o que não foi verificado e fornece os passos para o operador.
- Se existir um workflow de CI aplicável, usa-o para validar o ambiente de
  execução relevante. Caso contrário, indica que essa validação não foi
  executada e porquê. Simula a ausência de contas Unix locais apenas quando os
  testes dependem delas.
- Parte do estado instalado quando o fluxo altera artefactos já instalados e
  esse estado pode ser inspecionado com autorização. Compara hashes quando o
  processo de instalação os usa como contrato.
- Quando existir uma interface de utilizador relevante e houver autorização,
  verifica o resultado por essa interface, não apenas pelo health interno.

## Reportar

- Resume o que muda, o pedido exato, a verificação posterior e riscos em aberto
  com o detalhe necessário para a decisão do operador.
- "Verificado" exige evidência: que comando, onde, que resultado.
- Não digas "os testes passaram" sem dizer em que ambiente.
- Se um risco ficou aceite, diz qual e porquê, sem o esconder na lista.

## Decidir

- Com default sensato, efeito reversível e dentro do âmbito já autorizado:
  decide, documenta a assunção no artefacto de revisão aplicável e continua.
  Confirma os factos essenciais; um default não substitui autorização nem prova
  compatibilidade ou disponibilidade do serviço.
- Decisões irreversíveis, de política ou que alterem credenciais, grupos ou
  acessos precisam de autorização explícita para esse efeito. Usa a autorização
  já dada quando cobrir a decisão; não peças confirmação de novo por rotina.
  Se faltar essa cobertura ou surgir uma mudança material de risco/âmbito,
  apresenta a decisão concreta e obtém a autorização em falta antes de executar.
- Uma dúvida não exige parar todo o trabalho: resolve escolhas reversíveis em
  âmbito e prossegue nas partes independentes. Reporta pressupostos não
  verificados; não executes um passo que dependa de um facto essencial incerto.
- Quando uma regra local do repositório te bloquear, pára e reporta em vez de
  contornar em silêncio.

## O que nunca fazer

- Correr como root código que vive num diretório onde outro utilizador escreve.
- Copiar credenciais para outra identidade sem autorização explícita e sem
  confirmar o que essa credencial permite.
- Pedir uma password de sudo, ou pedir que a proteção seja desligada
  "temporariamente".
- Apagar dados, artefactos ou releases sem inventário e confirmação explícita.
- Quando o fluxo usa um script de lote que verifica ficheiros por hash, corrigir à
  mão no host algo que esse script vai verificar: cria drift e faz falhar o lote
  seguinte.

## Passar trabalho entre agentes

Para handoffs entre implementação, host, revisor e operador, lê
[references/cross-agent-handoffs-and-evidence.md](references/cross-agent-handoffs-and-evidence.md).
A mensagem deve funcionar sem memória do chat, separar factos de hipóteses e
identificar o resultado realmente persistido. Usa os registos existentes e, quando
existir, o resultado automático de deploy se ele já prova o critério necessário.

## Rever trabalho de outro agente

Para alterações ao host, revê o delta face ao estado instalado, a identidade
que executa cada passo, o efeito noutros serviços, o rollback e as verificações.
Só executa sondas no host se a plataforma corresponder, o operador autorizar o
acesso e a sonda não ultrapassar o âmbito aprovado; caso contrário, documenta
o comando e deixa a execução para o operador.
