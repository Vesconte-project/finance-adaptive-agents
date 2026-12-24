---
name: overnight-agent-orchestration
description: Coordenar vários agentes de implementação sem o dono presente (por exemplo durante a noite), quando o coordenador delega unidades de trabalho, revê e faz merge dentro de uma autorização explícita, gere contas de modelo que esgotam, a carga da máquina, agentes que parecem parados e recursos órfãos, e deixa um relatório para a manhã. Usa também quando o dono te passa a coordenação de um agente que caiu ou ficou sem créditos. As regras de carga, triagem e órfãos valem também com o dono presente. Não para uma tarefa única feita pelo próprio agente nem para decidir autorizações que o dono não deu.
---

# Orquestrar agentes de implementação na ausência do dono

O coordenador não implementa: transforma um plano em unidades pequenas, escreve pedidos que
um agente sem histórico consegue cumprir, verifica o que volta e mantém o trabalho a andar
quando contas, serviços ou agentes falham. O objetivo é que o dono acorde com trabalho
integrado, decisões registadas e uma lista curta do que só ele pode fazer.

**Evidência.** Uma noite de coordenação (2026-11) com agentes Codex e Claude delegados por um
orquestrador local: 13 PRs integrados num repositório de governança e 11 em repositórios de
produto, duas contas esgotadas e vários agentes mortos a meio. Um dia de vários agentes com o
dono presente (2026-12) deu as regras de carga da máquina, triagem e órfãos, que valem também
com o dono presente. Ver
[references/casos-2026-11.md](references/casos-2026-11.md).

## 1. Fixa a autorização antes de começar

Escreve, num registo durável que sobreviva à compactação do contexto (memória persistente do
agente, página ou issue do projeto, o que o ambiente tiver), exatamente o que o dono delegou: âmbito (que sistemas), o que pode ser decidido sem ele, a regra de merge (por exemplo
"merge com CI verde"; "PRs só de documentação sem esperar pela CI"), a ordem das contas de
modelo e o que continua proibido (produção, credenciais, dinheiro, trabalho de outros agentes).
Autorização dada numa frase solta perde-se na compactação do contexto; escrita, sobrevive.

Quando o dono diz "decide tu" para um âmbito, decide e regista a razão. Quando os critérios que
ele fixou não são todos cumpridos, não decides: preparas opções com recomendação e passas a
outro trabalho. **Nunca pares todo o trabalho por um único bloqueio.**

Um "decide tu" geral cobre as decisões de produto e de gosto que estavam em aberto quando o
dono o disse. Não cobre gastos (compras, licenças, planos pagos), questões jurídicas
(aconselhamento, exibição pública de dados licenciados), instalações em produção, segurança,
credenciais, dados irreversíveis nem o que o dono disse que quer ver: essas continuam com o dono
ou com quem opera o ambiente. Prepara-as com recomendação, regista que esperam por ele e
avança no resto.

**Condições de paragem.**

- Sem âmbito delegado explicitamente (que sistemas e repositórios), não lances agentes nem
  publiques ramos ou PRs. Regista a lacuna e prepara um plano ou opções para o dono.
- Com âmbito autorizado mas sem regra de merge ou sem ordem de contas, podes delegar e
  preparar PRs, mas não fazes merge, não usas contas que o dono não listou e não decides por
  ele. Regista a lacuna no relatório.

## 2. Corta o plano em unidades com dependências explícitas

- Uma unidade = um PR pequeno com critério de conclusão verificável.
- Sequencial quando uma unidade usa o que a anterior cria (esquema antes do serviço que o usa).
- Paralelo só com áreas de ficheiros disjuntas. Diz a cada agente que o outro existe, que
  ficheiros evitar e que faça merge do `main` antes de publicar.
- Um único agente de cada vez usa um serviço local partilhado com estado (uma pilha que se
  liga e desliga). Os outros não lhe tocam.
- Verificações sem código (hipóteses de segurança, leitura de configuração) correm em paralelo
  com a implementação e alimentam os pedidos seguintes.

**Orçamento da máquina.** Numa máquina de desenvolvimento partilhada (um portátil), o limite é
a máquina, não o número de unidades prontas. Fixa o orçamento a partir da memória da máquina e
do limite de tempo que o ambiente impõe a trabalho em segundo plano, e escreve-o nos pedidos:

- por unidade, no máximo um servidor de aplicação e uma execução de testes de browser de cada
  vez, em portas livres;
- provas pesadas (ensaios completos de esquema, bases de dados grandes) que não cabem no
  orçamento vão para a CI ou para quem opera o ambiente que elas provam;
- cada trabalho em segundo plano fica bem abaixo do limite de tempo do ambiente; se não cabe, o
  agente para e reporta. Um ensaio cortado a meio desperdiça a execução inteira (um corte aos
  30 minutos chegou depois de a migração estar aplicada e antes de o resultado ficar escrito);
- poucos agentes em simultâneo. Exemplo de um portátil de 15 GB com corte aos 30 minutos:
  cerca de três agentes, no máximo dois com interface pesada, nenhuma base de dados em
  contentor nem ensaio completo de esquema, nada em segundo plano acima de cerca de 20 minutos;
- antes de qualquer passo que deva demorar mais de cerca de 15 minutos, o agente diz numa
  mensagem visível o que vai correr e quanto tempo espera, para que ninguém o tome por parado.

## 3. Escreve pedidos autossuficientes

O agente delegado não tem o teu histórico. Cada pedido inclui, por esta ordem:

1. Instruções a ler primeiro (acordo do ambiente de trabalho, se existir, e as do repositório)
   e páginas de desenho com as secções relevantes.
2. Estado atual já integrado: números de PR e SHAs de merge. Sem isto o agente refaz ou
   contradiz trabalho feito.
3. Âmbito numerado, testes exigidos e o que fica de fora. Se a unidade cria uma tabela, um job, uma
   agenda, uma flag ou um caminho próprio para um caso, diz também quem já faz isto no código, quem usa
   essa peça e o que o PR apaga. Em cinco de oito casos de caminhos a mais (2026-12), a issue ou o
   desenho já pedia a peça à parte.
4. Regras de coordenação do ambiente. Se houver registo de reservas, checkouts geridos ou
   handoffs, diz qual a chave da unidade e os comandos. Se não houver, pede pelo menos um ramo
   próprio por agente, nada de push para `main`, uma espera pela CI, no máximo duas rondas de
   correção e um relatório final com o estado.
5. Limites: "não fazer merge", nunca imprimir segredos, sem mudanças de credenciais,
   produção ou gastos, não tocar em sessões de outros agentes.
6. Achados de verificações anteriores que o afetam, marcados como "não corrigir aqui salvo se
   trivial; listar como seguimento".
7. Fecho: que linha acrescentar ao registo do projeto e a última linha fixa
   (`PR <url>, head <sha>, checks <state>`), que torna a verificação mecânica.

## 4. Verifica o que volta; não aceites o resumo

Para cada PR entregue:

1. Confirma a CI no SHA exato com uma ferramenta que leia o estado real (não a descrição do
   agente).
2. Lista os ficheiros alterados. Lê o diff de tudo o que é sensível: workflows de CI (segredos,
   gatilhos privilegiados, permissões), funções SQL com privilégios do dono, verificação de
   assinaturas, configurações de rede e montagens.
3. Só se a regra de merge registada no passo 1 o permitir, faz merge. Caso contrário, deixa o
   PR pronto e lista-o no relatório. Se a regra dispensa a CI para PRs só de documentação,
   confirma que nenhum ficheiro é workflow, configuração ou script antes de usar essa exceção.
4. Faz merge fixando o SHA que verificaste (por exemplo `expectedHeadSha`, ou o equivalente da
   tua ferramenta), para não integrar um push posterior não visto.
5. Se o agente morreu depois de abrir o PR, faz tu a verificação e aplica a mesma regra de
   merge. Regista o que ele não chegou a registar ou passa-o ao agente seguinte.

Uma afirmação como "a suite local tem 3 falhas iguais à base" é para confirmar ou anotar, não
para ignorar.

**Travão nas rondas.** Quando cada ronda de revisão traz casos mais raros do que a anterior, pede um
caso real medido antes de abrir a seguinte. Exceções: segurança, perda de dados e operações que não
se desfazem.

**A CI pode ter testado uma junção antiga.** Se um PR falha em testes já corrigidos no `main`, vê o
que foi testado. No GitHub Actions, `pull_request` testa `refs/pull/<n>/merge`, e repetir a execução
mantém o SHA antigo. Se um commit novo anula a aprovação da revisão, faz assim sem commit:

1. `git fetch origin main refs/pull/<n>/merge` e compara o primeiro pai da junção com o `main` atual.
2. Se forem diferentes, fecha e reabre o PR (se a autorização o cobre) e volta a ler.
3. Só com a junção certa lança a CI por um evento que o workflow ouça (na origem, passar de rascunho
   a pronto). Confirma no registo de um job o SHA testado.

Visto num repositório, num dia: passar de rascunho a pronto não refez a junção; fechar e reabrir
refê-la, mas a execução lançada por esse gesto ainda usou a antiga.

Antes de lançar uma unidade que escolhe uma ferramenta, um fornecedor ou um desenho difícil de
desfazer, aplica a Skill `prior-art-before-design` (ou faz tu essa pesquisa e passa o resultado
no pedido). A primeira proposta de um agente que raciocina do zero muda muitas vezes depois de
ver o que os outros já fazem.

## 5. Contas de modelo que esgotam

- Segue a ordem de contas que o dono definiu; muda para a seguinte só com um sinal de
  esgotamento (limite de uso, créditos esgotados) e regista a hora. Os textos exatos variam
  por fornecedor; os observados estão nos casos.
- **Uma conta esgotada fica fora até o dono dizer que voltou.** Regista o esgotamento no
  registo durável e não lhe mandes trabalho novo nem relançamentos, mesmo de unidades que lá
  começaram. Relançar numa conta que já se sabe esgotada gasta uma execução para receber o
  mesmo erro. Não testes a conta "para ver se já voltou" com trabalho real.
- Uma ligação ao fornecedor que fecha logo no arranque pode ser transitória: confirma que o
  agente não reservou nada nem escreveu, e relança uma vez na mesma conta antes de descer.
  Isto vem de um só caso; se repetir, trata como indisponível.
- Quando o dono indica para onde vai o trabalho novo ("volta a usar a conta X"), o trabalho
  quase terminado noutra conta pode acabar lá; diz-lho. Se ele pediu para parar ou cancelar o
  uso dessa conta, ou a instrução é ambígua quanto ao que já está a correr, para ou pergunta:
  não continues a gastar nessa conta por defeito.
- Partilhar a conta do coordenador com os agentes reduz o teu próprio orçamento: lança menos.
- Contas que voltam a ter créditos podem esgotar de novo a meio: um pedido bem escrito deixa
  o trabalho recuperável (PR aberto cedo, registo no fim de cada fase).

## 5.1 Pedidos vindos de outro agente

Alguns agentes recusam começar quando o pedido não vem diretamente do dono, mesmo com a
autorização citada e o registo indicado. Essa verificação é deliberada: não a contornes
(nem com outra conta, nem com texto mais insistente). Avisa o dono ao lançar («confirma no
fio do agente») e, enquanto esperas, passa a outro trabalho.

Escreve o pedido sem pôr em dúvida uma autorização que já foi dada, mas mantém sempre uma
saída estreita: se um passo for além dos limites declarados (produção, credenciais, dinheiro,
trabalho de outros agentes) ou a autorização não for clara, o agente para e reporta.

## 5.2 Plataforma temporária

Se o dono diz que a máquina é temporária, não instales nem extraias software em locais
avulsos. Usa imagens de contentor e o repositório, documenta o que fica no host (caminhos,
imagens, unidades, retenção de cópias) e como desinstalar sem perder cópias.

Pensa além desta instalação: o que montas deve ser reproduzível noutra máquina (instalador
idempotente, versões fixas, verificação, desinstalação), voltar sozinho depois de um
reinício (unidades com arranque automático) e não deixar lixo (limpeza periódica só do que é
teu, identificado por prefixo ou etiqueta).

Ferramentas que gravam estado global da máquina (CLIs de catálogo, de configuração, de
registo de fontes) nunca correm a partir de um clone temporário ou scratch: podem registar
esse diretório como fonte canónica e, quando ele desaparece, todas as chamadas seguintes
falham. Corre-as a partir do repositório de produto ou do checkout que a própria ferramenta
gere.

Pastas temporárias (`/tmp`, scratchpads) desaparecem num reinício. Relatórios de agentes
que vais precisar depois vão para o registo do projeto ou para uma pasta de artefactos
persistente, não para `/tmp`.

Contas usadas pela infraestrutura de agentes são contas próprias (de pipeline), nunca as
contas pessoais do dono nem entradas por «Sign in with GitHub» pessoal: enquanto os agentes
partilham o utilizador do host, leem os tokens de sessão guardados em disco.

## 6. Agentes parados, mortos e recursos órfãos

**Antes de cancelar um agente que "parece parado", faz a triagem.** Lê as últimas atividades
do agente e a árvore de processos (`ps`): uma espera bloqueante pela CI, testes de browser
contra um build de produção ou um ensaio longo de base de dados parecem inatividade e não o
são. Só então decide. O dono tomou duas vezes por parado um agente que estava a trabalhar; um
deles foi parado a meio de um ensaio de esquema relançado depois de um corte aos 30 minutos,
porque não havia forma de ver o que fazia (por isso o aviso de passos longos na secção 2).

**Varredura de órfãos no fim de cada unidade.** Agentes que terminam ou são parados deixam
contentores e processos a correr (um contentor de testes de browser ficou 29 horas ligado; uma
base de dados de prova sobreviveu ao agente parado). Quando uma unidade acaba, lista os
contentores (por exemplo `docker ps`, se o ambiente os usa) e os processos de agentes a que
tens acesso, inspeciona cada um e remove só o que
consegues atribuir, pela etiqueta ou pela sessão registada, a uma unidade terminada. Terminada
quer dizer registada como terminada pelo ambiente (handoff ou resultado) ou parada por ti, nunca
inferida por inatividade ou por um PID ausente. O que não consegues atribuir (sem etiqueta, do
operador, de outro projeto) fica intacto e vai para o relatório. Checkouts, reservas e
concessões (leases) ficam fora da varredura e seguem a recuperação do ambiente. Pede aos agentes
que etiquetem os contentores com a sua sessão ou unidade. A correção estrutural (limpeza feita
pelo próprio ambiente ao fechar a sessão) é trabalho de plataforma; regista-a como tal.

### Agentes mortos e reservas presas

Se o ambiente regista reservas ou checkouts por agente, uma reserva cuja sessão morreu continua
reservada. Não a adoptes nem apagues o checkout sem o procedimento de recuperação do ambiente.
Relança com uma identidade nova (por exemplo `…/r2`) e diz ao novo agente que não toque na
antiga. Se o agente morto deixou trabalho por gravar, o novo pode lê-lo (diff e ficheiros, só
leitura), rever e portar o que estiver bem para o seu próprio checkout. Sem registo, usa pelo menos um ramo novo e não reutilizes o diretório do agente morto.
Lista o que ficou preso no relatório para o dono.

### Assumir a coordenação de um agente que caiu

Só com o papel dado pelo dono. Antes de agir, lê o fio do anterior, as reservas, os PRs e as issues.
Copia as palavras do dono e os limites, e confirma que a autorização dada ao anterior passa para ti. Separa os agentes vivos dos mortos e diz aos vivos quem coordena agora.

**Continuar o plano herdado é uma decisão nova.** Para cada trabalho aberto, responde: que facto
medido o justifica, quantas rondas já leva, o que acontece se parar. Sem facto medido, conta os casos
antes de continuar. Num caso (2026-12) o plano seguiu sem este passo, e só horas depois se viu que
nenhuma contagem justificava o trabalho aberto.

## 7. Relatório para o dono

Mantém atualizado, no registo do projeto, um resumo no topo e um diário por entrada. Quando o
dono pergunta o estado, responde em quatro partes: o que se fez (com PRs e SHAs), o que está a
correr (com ligações), o que decidiste e porquê, e o que precisa dele, ordenado por urgência.
Separa "integrado", "instalado localmente" e "provado de ponta a ponta": não são a mesma coisa.

- **Merge não é instalação.** Depois do merge, reporta o estado da release a partir da
  verificação de deploy do próprio sistema (recibo, check de release no commit integrado). Se
  o coordenador não a consegue ler, diz "integrado; instalação não verificada" em vez de
  deixar entender que já está a correr.
- **Antes de dizer ao dono que algo "funciona"** ou que "os agentes já conseguem fazer X",
  corre-o de ponta a ponta com a identidade e na máquina em que vai ser usado. Um helper com
  testes verdes não está utilizável se as credenciais ou as máquinas de que depende ainda não
  existem; nesse caso diz o que falta e quem o cria.

## Ferramentas que falham de forma previsível

Ver [references/ferramentas.md](references/ferramentas.md) para respostas grandes de MCP
gravadas em ficheiro, 403 em check-runs, atualizações de páginas que exigem texto exato e
outros contornos verificados.

## Quando não aplicar

Uma tarefa que o próprio agente faz de uma vez; trabalho em que o dono está presente para cada
decisão (as secções 2, sobre a carga da máquina, e 6 continuam a aplicar-se); qualquer passo
de produção, credenciais ou dinheiro, que esta Skill não autoriza.
