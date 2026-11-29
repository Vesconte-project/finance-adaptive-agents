---
name: agent-authority-broker
description: Desenhar, implementar ou rever o controlo do que agentes de IA podem fazer (mandatos, permissões por operação, aprovações humanas, credenciais) numa plataforma de agentes com contentores, quando é preciso distinguir uma garantia imposta de uma cooperativa. Não para permissões de utilizadores humanos numa aplicação nem para escolher um fornecedor de modelos.
---

# Autoridade de agentes: um broker sem modelo, não um prompt

A pergunta que esta Skill muda: "um agente com instruções injetadas consegue fazer isto?". A
resposta só é "não" quando o agente não chega à credencial nem ao efeito por outro caminho. Um
prompt, um perfil ou um botão de aprovação não são fronteiras.

**Evidência.** Desenho e implementação em onze fases numa plataforma de agentes local
(Paperclip, PostgreSQL, Docker no WSL), 2026-11, com cinco hipóteses de segurança testadas.
Ver [references/achados-2026-11.md](references/achados-2026-11.md).

## Princípios

1. **Um broker sem modelo fica com as credenciais e executa.** O agente pede; nunca recebe a
   credencial nem um "sim" reutilizável. Cada capacidade tem um ponto de aplicação declarado
   (montagem, rede, ferramenta do broker, executor). Capacidade sem ponto de aplicação é
   recusada; capacidade sem ferramenta (merge, produção, pagamentos) é `never` por ausência de
   caminho, além da regra.
2. **Identidade do chamador nunca vem do agente.** Numa arquitetura com lançador no host (a que
   foi provada), o lançador pede ao broker um
   token por execução ligado a espaço, agente, perfil@versão, modelo, tarefa, repositório e
   validade; guarda-se só o hash. Revogar os tokens no arranque do broker.
3. **Decisão efetiva = o mais restritivo** entre perfil (teto versionado em Git), mandato
   assinado e âmbito da atribuição. Sem regra, recusa. `never` ganha sempre. Um mandato aperta,
   nunca alarga.
4. **A ação é canónica e com digest.** JSON ordenado e SHA-256. O broker guarda o conteúdo
   exato (bundle Git, corpo da mensagem) e executa a partir dessa cópia; depois da aprovação,
   o agente não volta a fornecer parâmetros.
5. **Aprovação humana = assinatura sobre o digest**, com validade, epoch e namespace próprios,
   consumida uma vez (chave primária na tabela de consumos). O texto que o humano revê é gerado
   da própria declaração, nunca da descrição do agente. O botão "Aprovar" da plataforma é um
   espelho: não autoriza nada; "Rejeitar" pode cancelar, porque só restringe.
6. **Revalidar na execução.** Mandato relido com bloqueio dentro da transação que passa a
   operação a `executing`. Uma revogação entre decisão e execução tem de ganhar.
7. **Epoch fora da base** (uma opção; o requisito é que um restauro não reative aprovações).
   Restaurar uma cópia antiga "desconsome" aprovações. Incrementa o
   epoch depois de restaurar ou migrar; tudo o que estava pendente expira.
8. **Falha fecha.** Broker ou base parados: `unavailable`, sem cache de permissões. Execução
   sem recibo passa a `unknown` e reconcilia-se lendo o fornecedor; nunca repetir às cegas.

## Separa "imposto" de "cooperativo"

Antes de chamar a uma garantia "imposta", verifica no ambiente real, com as sondas ativas só sob autorização explícita (ver o checklist em
[references/verificacoes.md](references/verificacoes.md)):

- Agentes no host com o mesmo UID dos segredos, ou no grupo `docker`, são só **cooperativos**:
  o grupo `docker` equivale a root. Diz isso nos recibos (`enforcement: cooperative`).
- A credencial de subscrição montada num contentor pode trazer tokens OAuth de outros serviços.
  Monta um ficheiro derivado mínimo, gerado no host com modo 0600.
- A conta de máquina que publica PRs pode também fazer merge se as regras do ramo não o
  impedirem. Confirma. Em repositórios privados, as regras do ramo podem exigir um plano pago
  do fornecedor; sem elas, o merge só fica impedido para quem não tem ferramenta de merge
  (agentes em contentor) e é cooperativo para quem tem o token.
- Workflows de CI podem expor segredos a PRs de ramos internos: um push do agente corre código
  com esses segredos. Alterações à definição da CI (no GitHub, `.github/**`) passam a exigir aprovação.
- A chave de assinatura do humano não pode estar ao alcance dos agentes (não reutilizar a chave
  SSH pessoal). Sem verificador configurado, as operações que pedem aprovação ficam em espera
  com um erro claro. Ver «Aprovação humana» abaixo antes de pedir hardware.

## Aprovação humana: pergunta onde está o verificador

A pergunta útil não é «quem tem a chave», é «onde corre a verificação e quem a consegue
alterar». No mesmo host, um agente com o UID do dono consegue trocar a lista de chaves aceites,
por isso uma chave de hardware não fecha esse buraco. Contra agentes em contentor, qualquer
verificador fora do contentor chega.

- Preferir um canal fora de banda que o dono já usa (padrão CIBA: o pedido chega ao telemóvel e
  é aprovado lá) a comprar hardware.
- **Nenhum modelo pode transportar a aprovação.** Se um assistente com IA envia a notificação e
  lê a resposta, um assistente manipulado repete o código. A prova tem de ser o evento
  autenticado pelo fornecedor (por exemplo um webhook assinado), verificado por código sem
  modelo, do remetente esperado.
- A resposta leva um código curto derivado do digest, do id da operação e do epoch, com
  validade e uso único. «Sim» sem código não conta.
- Um canal ligado à conta pessoal do dono (sessão tipo QR) permite ao assistente responder
  como o dono: retira esse acesso ou usa outro número como aprovador.

## Custódia: o cofre não é a fronteira

- Quem se autentica no cofre lê os segredos. O broker é o **único** cliente do cofre; os agentes
  recebem capacidades, nunca segredos. Exceção: uma credencial de curta duração e âmbito mínimo
  para uma execução concreta, emitida e registada pelo broker.
- Preferir um cofre alojado a um que a equipa tem de manter. Verificar a região da conta (um
  servidor por omissão errado devolve `invalid_client`).
- Nunca passar valores secretos em argumentos de comandos: outros processos do mesmo
  utilizador leem-nos. Passa por nome de variável de ambiente ou stdin.
- Para o que é grave (banco, produção), a última barreira deve ser do fornecedor: tokens só de
  leitura, confirmação forte no próprio serviço.

## Um broker, dois tipos de cliente

Agentes interativos (pedidos diretos do dono num harness) e agentes de uma pipeline são o mesmo
problema. O broker serve ambos como proxy MCP: emite um token de sessão ligado a um perfil e a
um mandato, aplica uma lista fechada de ferramentas por ligação e encaminha as escritas pelos
executores existentes. O que muda entre eles é o perfil, não o mecanismo. Enquanto os agentes
interativos correrem com o UID do dono (ou no grupo `docker`), continuam cooperativos: o passo
seguinte é corrê-los em contentor e, por fim, dar as credenciais a outro utilizador ou máquina.

## Onde corre o agente: uma VM com Docker próprio

Agentes que implementam precisam de Docker (testes com bases de dados descartáveis, `compose`).
Dar-lhes o Docker do host é dar-lhes o host; tirar-lhes o Docker parte os testes dos
projetos. A saída provada (2026-11) é uma **microVM por agente com Docker Engine próprio**
(por exemplo Docker Sandboxes, `sbx`): os scripts dos projetos correm sem alterações e o
agente não vê o disco nem o Docker do host.

- **Credenciais por proxy, não por cópia.** Logins por subscrição (OAuth) rodam o token de
  renovação: dois clientes com a mesma sessão invalidam-se. Copiar o ficheiro de sessão para
  um contentor também põe o token ao alcance do agente. Preferir um proxy no host que injeta
  a credencial e renova-a; a VM vê só um valor sentinela. Um login por máquina e por conta.
- **Git sem o `.git` canónico.** Um worktree aponta para o `.git` do clone principal; montá-lo
  com escrita deixa o agente plantar hooks ou configuração que correm no host. Dá à VM um
  clone autónomo do commit (`--no-local`, sem template, hooks, config nem remotos) e recebe o
  resultado por bundle validado pelo broker. O host não corre Git nem scripts nessa cópia.
- **Retira ao agente as ferramentas de orquestração do harness.** Se o implementador na VM
  conseguir pedir ao harness para lançar outro agente fora da VM, a VM deixa de servir.
  Ferramentas de lançar e controlar agentes, merge e pedidos de segredos ficam fora; as de
  trabalho vêm do broker, com o mandato da tarefa.
- **Rede negada por omissão, recusas explícitas por cima das permissões dos kits.** Os kits
  dos agentes trazem permissões implícitas (por exemplo o GitHub); recusa-as por sandbox e
  revê a lista a cada versão. Um serviço do host só é alcançável com regra por porta.
- **Limites e limpeza.** Fixa CPU e memória por VM e o número de VMs simultâneas para a
  máquina; limpa só sandboxes e imagens com o teu prefixo.
- A fronteira é o hipervisor: dentro da VM o agente pode ser root. Domínios largos na lista
  de permitidos continuam a ser canais de exfiltração.

O isolamento é uma escolha de modo, não uma obrigação: o dono pode manter chats sem sandbox
para o seu próprio fluxo e usar a VM quando quer isolamento ou para agentes da pipeline.

## Ordem de implementação que funcionou

Recomendação a partir de um caso, não sequência obrigatória.

1. Núcleo puro `evaluate()` com tabela de decisão sobre os perfis reais.
2. Esquema SQL com papéis separados (dono, broker só por funções, leitor); concorrência com um
   só vencedor testada num PostgreSQL real na CI.
3. Broker com token por execução; só leituras; escritas em modo sombra (avaliadas e
   registadas, nunca executadas).
4. Primeira escrita real: publicação de um ramo a partir de um bundle validado (repositório,
   prefixo do ramo, base esperada, caminhos, tamanho), sem correr hooks nem código do bundle no
   host; recibo com o SHA remoto verificado.
5. Aprovações assinadas. 6. Fechar a passagem direta (gateway só para o broker, lista de rotas,
   credenciais mínimas, testes de fuga). 7. Outras escritas. 8. Migração com epoch.
9. Aprovação por canal fora de banda autenticado pelo fornecedor. 10. Proxy MCP para sessões
   interativas. 11. Credenciais do broker vindas de um cofre alojado.

Cada fase entrega algo verificável e não alarga a confiança antes de a anterior estar provada.

## Quando não aplicar

Permissões de utilizadores humanos numa aplicação; agentes sem efeitos externos; escolha de
modelos. Esta Skill não concede acesso nem substitui as regras do fornecedor (proteção de
ramos, âmbito dos tokens).
