# Retenção: referências executáveis e espaço físico

Lê antes de transformar um inventário em plano de remoção. Aplica-se a releases
locais imutáveis, com política autorizada de retenção; não autoriza remoções,
não define uma quantidade universal e não substitui backups.

## Distinguir auditoria de recuperação

Protege a atual, os predecessores verificados exigidos pela política e qualquer
release ainda necessária a processos, units, timers, pedidos pendentes, passos de
um orquestrador que faça pull de código a partir da release, observadores e
recuperação executável. Inclui todos os ambientes do host (por exemplo,
não-produção): um ambiente ainda não migrado pode ter registos e layout anteriores
ao mecanismo de deploy atual.
Configuração nova ausente não demonstra que a instalação antiga não existe.

Uma referência histórica a um SHA não obriga por si só a conservar os binários.
Classifica cada documento pela semântica e pelos consumidores do seu formato:

- **Recuperação executável:** um mecanismo ainda pode escolher aquele alvo,
  restaurar a partir dele ou executar código nele. Conserva-o enquanto esse
  compromisso existir, mesmo que o documento seja antigo.
- **Auditoria:** regista uma tentativa ou resultado passado e nenhum consumidor
  operacional depende do conteúdo da release. Preserva o recibo, hashes e
  proveniência segundo a política de auditoria; os binários seguem a retenção.
- **Desconhecido:** falta provar qual dos casos se aplica. Protege provisoriamente
  o âmbito que pode depender dele e pede classificação, sem chamar-lhe auditoria.

Verifica código e configuração dos mecanismos de rollback e recuperação, das
ferramentas de previsão de capacidade ou de espaço (se existirem) e dos
verificadores que leem o histórico de releases.
Um histórico que é percorrido para selecionar recuperação tem efeito operacional;
um histórico apenas apresentado num relatório não tem o mesmo efeito. Não
altera nem apaga recibos para conseguir candidatos.

Conta proteções por motivo e também motivos exclusivos: uma release pode estar
em várias categorias. Para cada bloqueio, distingue releases diretamente afetadas
do limite superior de dependências desconhecidas; não somes sobreposições. Resolve
indireções por fontes declaradas, com extrator autorizado de caminhos e saída
sanitizada. Só listar nomes de EnvironmentFiles não prova ausência de referências
nos seus conteúdos. Scripts e gestores de utilizador exigem o mesmo cuidado.

## Medir o que pode efetivamente ser libertado

1. Fixa o conjunto exato de caminhos candidatos e o instante do inventário.
2. Conta blocos alocados uma vez por `(st_dev, st_ino)`, usando a unidade de
   `st_blocks` do sistema. Não uses tamanho lógico nem a soma de `du` independente
   por pasta como ganho do conjunto: hard links podem atravessar releases.
3. Para inodes partilhados, compara links encontrados no conjunto com `st_nlink`.
   Links fora dele conservam o conteúdo. Verifica também descritores abertos e
   mapas de processos: unlink pode não libertar os blocos enquanto estão em uso.
   Falta de acesso a essa inspeção é incerteza, não zero referências.
4. Mede a união e os grupos; não somes grupos com inodes comuns. Limita memória,
   disco e duração do próprio medidor. É possível guardar só os inodes de link
   múltiplo, com contadores agregados para os restantes, se a estabilidade do
   inventário e a correção desse algoritmo forem verificadas.
5. Volta a verificar identidade, links e referências antes de qualquer remoção.
   Mudança durante a medição invalida a estimativa afetada.

Reflinks, compressão, snapshots e contabilidade do filesystem podem alterar o
reclaim real. Chama ao resultado uma estimativa e mede espaço disponível antes e
depois da operação autorizada. Um plano com caminhos e bytes não é autorização.

## Origem e limites

Ilustração anonimizada de um caso de origem num host Linux com releases locais:

- proteger todo o histórico de recibos deixou zero candidatos à remoção em todos os
  componentes de produção;
- releases protegidas só por histórico e releases de outro ambiente ainda sem
  identidade resolvida tiveram de ser classificadas antes de qualquer plano;
- a medição de espaço e inodes não encontrou links externos nem retenções por
  processos, mas espaço medido não era espaço aprovado para apagar;
- documentos de manutenção ainda por classificar bloquearam o plano de remoção,
  que reportou explicitamente zero remoções;
- a primeira versão do medidor excedeu o orçamento da sua base auxiliar; a
  seguinte limitou o índice aos inodes partilhados. Mede o custo do próprio
  inventário.

É uma amostra de um host, não uma política nem uma previsão para outro.
