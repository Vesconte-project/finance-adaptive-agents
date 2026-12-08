# Handoffs e evidência entre agentes

Lê ao coordenar implementação, observação do host e revisão por pessoas ou agentes
com acessos diferentes. Complementa o acordo adotado; não cria autoridade para
aceitar, fazer merge, operar produção ou delegar trabalho sem autorização.

## Uma mensagem que outro agente consegue executar

Inclui objetivo e decisão pedida, âmbito e exclusões, código revisto e baseline
instalada, observações com data UTC e origem, o que falta provar, autorização já
dada e próximo passo. Distingue:

- **confirmado no alvo**, com data, versão e prova;
- **lido no código**, fixado à versão, sem alegar execução;
- **hipótese**, com a observação mínima que a confirmaria ou recusaria.

Fecha com condição de sucesso, STOP, janela e recuperação aplicáveis. Não dependas
de "como ontem", do histórico do chat nem de alguém voltar a explicar o caso.
Uma referência a evidência só serve se o destinatário a conseguir ler; quando não
consegue, entrega um resumo sanitizado suficiente e a sua proveniência. Deixa os
originais privados no alvo. Não peças logs ou bases inteiras quando datas,
contagens e códigos permitem decidir. Uma saída grande pode ficar num relatório
sanitizado, com nome único e hash; a consola mostra estado e localização.

O agente de implementação recebe contratos e um pedido de PR; o agente com acesso
ao host recebe perguntas de leitura e critérios de prova; o revisor recebe o
delta concreto, evidência e limitações. Esses papéis são responsabilidades, não
identidades com privilégios implícitos. Uma descoberta do host não autoriza uma
correção manual, e uma sugestão do revisor não equivale a execução pelo operador.

## A prova tem um âmbito

Regista separadamente proposto, revisto, testado, integrado, instalado e verificado
para o objetivo concreto. Usa os estados do workflow existente, sem inventar
etapas obrigatórias para tarefas simples. "Aceite" pode significar pedido em fila
ou aprovação humana: escreve qual. Se o ambiente já tem um protocolo de resultados
de deploy, segue-o e não cries outro no handoff. Se não tem, regista no handoff qual
etapa a evidência disponível prova (por exemplo, recibo de instalação); o que falta
provar (por exemplo, verificação funcional) é um item novo ligado.

CI verde prova os checks que correram. Se o workflow já espera e valida o deploy,
usa esse resultado e recibo; não peças uma nova bateria manual por rotina. Uma
verificação funcional adicional só é necessária quando cobre um critério ainda
não observado ou um incidente concreto. Local verde sem CI remoto consultável
continua a ser prova local, não CI verde inferida.

Também distingue sucesso do flow de cobertura dos dados e de disponibilidade do
produto. Uma correção pode recuperar seleção sem reparar dados antigos; mudar um
filtro pode voltar a selecionar dados desatualizados. Reporta universo antes/depois,
exclusões e frescura no ponto de consumo quando essa for a decisão. Se a equipa
tiver contratos próprios de seleção, cobertura ou disponibilidade, aplica-os; este
acordo só exige que o handoff não esconda a lacuna entre essas provas.

## Registos duráveis sem duplicar estado

Segue o fluxo de registo que a equipa já usa e para o qual tens autorização de
escrita. Se existir um gestor de tarefas (por exemplo, Linear ou Jira), usa o item
existente para ação, responsável, dependências, estado e resultado curto, ligado
ao PR ou à alteração revista e à evidência; o merge do PR que cumpre o seu
critério fecha-o. Achado, seguimento ou resíduo é um item novo ligado, não
comentário no existente; não cries um segundo item para a mesma ação. Se existir
uma base de conhecimento (por exemplo, Notion ou uma wiki), usa a página existente
para contexto, razões, decisões e interpretação histórica. Se nenhum destino
puder ser escrito, entrega o texto do handoff e identifica o que falta registar e
onde. Não dupliques o diário nos dois. Corrige uma afirmação antiga indicando
data e âmbito da substituição; um comentário novo não torna toda a página atual.

No handoff final, indica o que foi realmente gravado e onde. Prosa nesta conversa
não significa ficheiro criado, PR aberto, issue atualizada ou skill distribuída.
Se a escrita não estava autorizada ou a ferramenta falhou, entrega a proposta e
identifica essa lacuna, sem declarar persistência. Conhecimento reutilizável vai
para a skill canónica; estado operacional e dados privados continuam nas suas
fontes. Não materializes novas versões nos consumidores implicitamente.

## Origem e limites

Estas práticas vêm de revisões de operação de produção num projeto, onde páginas
de contexto já separavam fases instaladas de fases propostas e provas sintéticas
de cenários reais não exercitados, e onde auxiliares de verificação quase iguais
se acumularam ao longo de várias janelas. Daí a regra de transferir contratos e
evidência delimitada em vez de perpetuar scripts por janela. Exemplo genérico: um
recibo de deploy prova a instalação, enquanto a verificação funcional continua
pendente; o handoff diz as duas coisas e não trata um relatório de leitura como
trabalho publicado.

São exemplos de coordenação de uma origem, não prova de que todas as equipas devam
usar os mesmos sistemas nem de que um teste substitua aceitação humana onde esta
for exigida.
