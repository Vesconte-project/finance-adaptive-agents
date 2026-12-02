---
name: compatibility-ordered-rollout
description: Ordenar a instalação de uma mudança que atravessa componentes que se validam ou leem uns aos outros (validadores estritos, inventários que recusam chaves desconhecidas, exportadores, consumidores fixados a uma release, repositórios com deploy no merge e infraestrutura instalada à mão). Usa ao planear ou rever a sequência de merge e instalação de uma chave, campo ou versão de política nova. Não para uma mudança contida num só componente nem para escolher a janela de instalação.
---

# Primeiro quem lê, depois quem escreve

Uma mudança pode estar certa em cada repositório e mesmo assim partir produção pela ordem em
que chega lá. Quando um componente valida, inventaria ou exporta o que outro escreve, a versão
nova do **leitor** tem de estar instalada antes de qualquer **escritor** produzir o formato
novo. É o padrão conhecido como *expand/contract* (ou *parallel change*): primeiro alarga quem
aceita, depois muda quem produz, por fim retira o formato antigo se for preciso.

A decisão que esta Skill muda: **em que ordem fazes merge e instalas**, e o que verificas entre
passos. Não concede autorização para fazer merge, instalar ou mudar credenciais.

**Evidência.** Uma ronda de alterações num host de produção único com vários componentes
(monitor do host, inventário de segredos, publicador de dados, feature store, release engine),
2026-11. Todos os casos foram observados ou evitados nessa ronda; ver
[references/casos-2026-11.md](references/casos-2026-11.md). É um único ambiente: os mecanismos
repetem-se noutros sistemas, as ferramentas concretas não.

## 1. Mapeia quem lê o que vais escrever

Antes de ordenar, lista cada componente que toca no dado novo (chave, campo, ficheiro, versão
de política) e o que faz com algo que não conhece:

- **Recusa** (validador estrito, esquema fechado, inventário que exige classificar cada chave).
  Um valor novo antes do leitor novo é uma falha, um alerta ou uma recuperação que deixa de
  funcionar.
- **Deixa passar** (exportador, cópia, projeção pública). Um campo novo antes da exclusão é uma
  fuga silenciosa: nada falha.
- **Ignora** (leitor tolerante). Aqui a ordem pesa menos, mas confirma que "ignora" é o
  comportamento instalado e não o do repositório.

Inclui caminhos raros: backups, restauro, verificação de recuperação, relatórios e exportações
noturnas. São os que falham dias depois.

## 2. A ordem

1. **Leitor primeiro.** Instala a versão que entende o formato novo e continua a aceitar o
   antigo. Uma chave declarada no leitor mas ainda ausente nos dados deve ser aceite; testa isso.
2. **Exclusão antes do escritor.** Se o campo novo não deve sair por um exportador existente,
   faz a exclusão, instala-a e **prova-a** antes de o escritor começar a produzi-lo. Enquanto o
   escritor não emite o campo, a ausência dele na saída normal não prova nada sobre a
   exclusão. A prova é um teste autorizado que passa pelo exportador instalado um registo
   inócuo com o campo e confirma que o registo chega à saída sem o campo (por exemplo, num
   destino de teste ou num modo de dryrun do exportador). Sem essa evidência ou equivalente,
   o escritor fica pendente.
3. **Escritor depois.** Só quando os passos anteriores estão instalados e verificados.
4. **Interruptor único.** Se a mudança ativa um comportamento (política v2 → v3), faz com que o
   interruptor seja só um ficheiro ou valor, e que os binários novos aceitem as duas versões.
   O rollback pode então ser repor o ficheiro anterior, sem reinstalar binários nem refazer
   passos, mas só depois de verificares que a política anterior lida com segurança com o
   estado já escrito e os efeitos já disparados sob a nova. Quando repor um valor não chega
   (dados no formato novo, mensagens enviadas, migrações aplicadas), documenta os passos de
   recuperação antes da ativação.
5. **Retirar o antigo** só quando nenhum produtor nem dado retido usa o formato anterior,
   incluindo cópias de segurança que um restauro ainda vai ler.

## 3. Verifica cada pré-condição no estado instalado

"Está em `main`" não é "está instalado". Antes de cada passo, confirma o anterior no alvo:
versão, digest ou recibo do componente instalado, ou o comportamento observado (o validador
instalado aceita a chave nova num teste autorizado e sem efeitos). Se não consegues ler o
estado instalado, o passo seguinte espera, e o relatório diz que a pré-condição está por
confirmar.

## 4. Quando o merge instala e a infraestrutura não

Repositórios com deploy automático no merge e infraestrutura instalada à mão (ou por um
caminho selado com janela) avançam a ritmos diferentes. Um PR de aplicação que depende de
código de infraestrutura ainda não instalado **fica por integrar**, mesmo com CI verde: o
merge seria a instalação. Integra-o logo depois de confirmares a instalação da
infraestrutura. Escreve a dependência no PR, para quem fizer merge.

## 5. Consumidores fixados a uma release

Um consumidor que aponta para um diretório de release explícito (em vez do ponteiro
`current`) não acompanha o deploy automático do produtor: continua no código antigo sem erro.
Inventaria esses consumidores e identifica a política de fixação do projeto: uma fixação pode
ser intencional (reprodução exata, aprovação por release) ou só antiga. Quando a
compatibilidade o exige, atualiza a fixação no mesmo plano, pelo caminho que a política
prevê, e verifica o alvo efetivo. Seguir um ponteiro móvel (ou receber a release por
configuração revista) é uma opção só onde a política o permite; aí evita que o próximo deploy
dependa de alguém se lembrar.

## Sinais de que a ordem falhou

- Um monitor ou validador começa a falhar logo depois de uma alteração de configuração, com o
  código "novo" já em `main`.
- Backups ou verificação de recuperação recusam depois de uma chave nova num ficheiro de
  ambiente.
- Um campo interno aparece numa exportação ou projeção sem nenhum erro.
- O produtor tem release nova e um consumidor continua a reportar o SHA antigo.
- O rollback de uma ativação exige reinstalar binários ou reverter vários repositórios.

## Quando não aplicar

Uma mudança contida num só componente, sem leitores noutros; leitores comprovadamente
tolerantes, quando o campo novo também não é sensível; ambientes descartáveis recriados de uma
vez. Esta Skill não decide janelas de instalação nem autoriza merges: segue as regras do
projeto para isso.

## Relacionadas opcionais

Se estiverem disponíveis: `host-mutation-batches` (lotes com rollback para o passo
privilegiado), `verify-against-the-host` (comparar a proposta com o instalado),
`public-projections-of-confidential-data` (o que um exportador pode deixar sair). Este pacote
não depende delas.
