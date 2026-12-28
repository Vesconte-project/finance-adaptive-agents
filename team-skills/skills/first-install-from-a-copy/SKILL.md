---
name: first-install-from-a-copy
description: Planear, ensaiar ou rever a primeira instalação de um sistema num destino vazio, ou a mudança para outra máquina, fornecedor ou plataforma, quando os dados vêm de uma cópia e as ferramentas existentes assumem um sistema já a funcionar. Cobre proteger e abrir a cópia, ensaio a partir do zero na versão exata, trabalho automático parado, ordem dos primeiros arranques, passos destrutivos sem vigia e manter o caminho antigo até o novo estar provado. Não para releases num sistema que já corre, migrações de schema isoladas nem reposição de um ficheiro.
---

# Primeira instalação a partir de uma cópia

A decisão que esta Skill muda: **instalar num destino vazio não é uma atualização grande.** As
ferramentas do dia a dia foram escritas para um sistema que já corre: esperam uma versão anterior, um
recibo, uma conta, uma cópia recente. A cópia, por sua vez, só traz o que alguém se lembrou de copiar.
As duas faltas só aparecem quando alguém percorre o caminho todo a partir do zero.

A Skill orienta o plano, o ensaio e a revisão. Não autoriza instalar, apagar, criar chaves, gastar, nem
usar dados reais. Os passos no imperativo pressupõem essa autorização, dada por quem decide; sem ela, o
resultado é o plano e a lista do que falta autorizar.

**Evidência.** Um projeto, poucos dias de dezembro de 2026: três ensaios do percurso em contentores, com
base sintética e serviços externos a fingir, um ensaio do suporte de instalação num emulador, e a revisão
dos planos e das páginas. A instalação na máquina final e a abertura da cópia real não tinham sido vistas
quando isto foi escrito. Para uma mudança de fornecedor só se escreveu o plano de um caso inventado; ninguém
o executou.

## 1. Proteger a cópia, depois abri-la cedo

1. **Protege a única cópia antes de dar uma chave a qualquer máquina nova**: bloqueio contra apagar, ou uma
   segunda cópia noutro sítio.
2. **Descobre o nível a que a chave se pode limitar.** Pode ser só o espaço de armazenamento inteiro (o
   «bucket») e não a pasta; nesse caso as cópias novas vão para outro espaço.
3. **Usa uma chave que só lê, e testa a recusa.** Com a cópia já protegida, tenta criar um objeto novo e sem
   valor, ou abrir o que lhe está vedado; nunca testes a apagar ou a substituir. Exige a recusa certa: um erro
   de rede ou de endereço não prova nada. Confirma que a ferramenta trabalha com essa chave: uma ferramenta de
   backup falhava em todos os comandos normais, porque queria escrever um bloqueio.
4. **Prova já, noutro computador, que palavra-passe, chave e cópia funcionam juntas.** Se uma delas estiver
   errada, o destino novo não serve e o prazo de devolução ou de contrato já está a contar. No fim, apaga desse
   computador os dados abertos e a chave.
5. **Escreve o que a cópia não traz.** O habitual: palavras-passe, configuração do servidor, uma segunda base
   de dados, ficheiros fora da base, chaves de terceiros, o estado do agendador. Se traz dados de
   pessoas, o acordo com quem os vai receber vem antes da primeira importação verdadeira, ensaio incluído.

## 2. Ensaiar do zero, na versão exata

6. **Percorre tudo a partir de um destino vazio**, com as ferramentas reais. Num serviço de um fornecedor:
   importar, apagar tudo e importar outra vez, sem arranjos à mão. Num ensaio, as ferramentas de
   release recusaram a máquina vazia em quatro pontos que a leitura do código não tinha mostrado. Resolveu-se
   com um primeiro passo pequeno e próprio, sem afrouxar as verificações, e o percurso chegou ao fim em 564
   segundos com uma base vazia. Esse tempo não prevê o de uma máquina com dados. O ensaio não usa o endereço
   público, o destino verdadeiro das cópias nem a identidade de produção perante terceiros: uma revisão viu que
   os passos, seguidos como estavam escritos, usariam os três.
7. **Lê a versão na própria cópia e parte dela**, não da atual. Um ensaio partiu de uma base 18 migrações
   atrás; pela hora da cópia, a revisão concluiu que faltavam 19, e o ensaio tinha de ser repetido. Dias
   depois o alvo voltou a avançar. Escreve na verificação a versão de partida e a de chegada.
8. **Lê a ferramenta de reposição à procura do sítio antigo.** Uma só ferramenta tinha oito suposições dessas:
   caminhos e contas fixos, recusa de cópias com mais de 48 horas, necessidade de uma chave que escreve, e
   apagar no fim a base reposta. Provava a cópia e não deixava nada utilizável.
9. **Compara a lista de passos quando adaptas o plano a outro destino.** Ao passar de um destino para outro,
   desapareceram em silêncio uma chave, o carregamento inicial de dados e as credenciais do ambiente de
   teste. Cada passo e cada entrada do plano antigo fica no novo ou sai com uma razão escrita.
10. **Corre as margens:** sem rede, corte a meio, disco cheio, palavra-passe errada, segunda execução, suporte
    de instalação esquecido na máquina, janela fechada. A folha está em
    [references/ensaio-de-raiz.md](references/ensaio-de-raiz.md).

## 3. Trabalho automático parado até uma ordem

11. **Trava-o numa camada que os comandos normais não reabrem.** Num ensaio, o comando normal de release ligou
    as 10 agendas, com 69 execuções à espera, e saltou as verificações dos dados. Uma frase no guia não chega.
12. **Uma só ordem explícita de arranque**, que confirme as condições: dados completos, cópia nova feita **e
    reposta**, reinício provado. Se uma condição não é verificada pelo programa, a página diz isso.
13. **Dá ordem às primeiras recuperações.** Procura o passo que não se repete e a hora a partir da qual já não
    pode começar. Um plano de um dia dependia de uma hora limite com quatro ou cinco esperas antes dela.
14. **Mensagens para fora** (clientes, famílias, fornecedores) contam como trabalho automático. Pergunta se uma
    mensagem travada é apagada ou fica em fila e sai quando se destrava. Se o automatismo protege alguém (o aviso
    de uma falta, um alarme), escreve quem faz esse trabalho à mão enquanto está parado.
15. **Dá uma hora ao corte, se o sistema antigo ainda existe.** Nunca ficam os dois a decidir ou a enviar. Por
    esta ordem: trava as escritas, as agendas e as mensagens do antigo e confirma que pararam; faz a cópia final
    depois disso, ou escreve o que entrou desde a cópia usada; só então dá a ordem de arranque. Diz até que ponto
    se pode voltar atrás e o que acontece ao que já foi escrito no novo. Se os dois correrem em paralelo só para
    comparar resultados, diz qual é a fonte de verdade e confirma que o outro não envia nem paga. Esta regra vem
    de raciocínio e de uma revisão, não de uma passagem que se tenha visto.

## 4. Passos que destroem

16. **Um passo sem vigia recusa primeiro, pergunta uma vez e identifica a máquina.** Verifica modelo, número de
    discos e modo de arranque antes de tocar em nada; por omissão, não faz nada. Se o equipamento mudar, lê a
    identidade na máquina e atualiza a verificação; não a retires.
17. **A prova é sobre o ficheiro final.** Uma diferença pequena depois do ensaio obriga a repetir o passo que
    ela toca.
18. **Um programa com privilégio alto não corre a partir de um caminho que uma conta menor possa mudar**, e isso
    inclui os comandos que o guia manda colar e as pastas acima do ficheiro.
19. **Sair também tem ordem.** O que os outros passos usam para entrar sai no fim. Só se apaga o destino depois
    de a última cópia estar feita, reposta e aberta noutro computador, com a palavra-passe de quem a vai usar.

## 5. O dia, e o que fica depois

20. **Corre hoje os primeiros comandos do guia**, os que só leem ou descarregam, ou todos num sítio
    descartável. O primeiro comando de um guia dava 404: o código ainda não tinha sido integrado. Fixa também
    a versão a instalar e o que acontece se ela for má: um instalador guardava a primeira escolha e não
    aceitava a correção.
21. **Planeia do fim para o princípio**, com três colunas: minutos da pessoa, espera, observação. Escreve o que
    cai primeiro se o dia se atrasar.
22. **Soma o que as partes partilham**: memória, disco, alertas, ligações, horas. Duas partes prontas em
    separado não encaixaram, porque uma precisava de ficheiros que o instalador da outra recusava. Um plano de
    20 alertas chegava para o sistema e não para o sistema mais o ambiente de teste.
23. **Um passo que só lança outro não prova o outro.** Uma reposição de teste ficou lançada em segundo plano, o
    passo saiu com êxito, e nenhum registo dizia que a reposição acabara.
24. **Mantém o caminho antigo até o novo ter sido usado**, e não só instalado: pronto para voltar e parado,
    salvo uma comparação em paralelo com uma só fonte de verdade. Um alarme sempre vermelho por uma razão
    conhecida esconde o seguinte: corrige-o ou tira-o. Quando a entrada não se consegue ler, o resultado é «sem
    veredicto», não «bom» nem «falhou».

## Sinais de que o plano não está pronto

- O ensaio começou numa máquina onde o sistema já tinha corrido.
- Ninguém abriu a cópia fora do sítio onde foi feita.
- «Testado» sem dizer se foi num contentor, num emulador ou na máquina final.
- A lista do que a cópia não traz está vazia.
- O plano não diz a que horas o sistema antigo deixa de aceitar escritas, nem de onde vem a última cópia.
- O guia tem um passo que apaga antes da prova de que depende.
- As agendas estão paradas porque alguém escreveu que não se deve ligá-las.

## Quando não aplicar

A reconstrução numa máquina nova a partir de um backup cabe aqui. Não cabem: um sistema que já corre e
recebe uma versão nova; uma migração de schema com o serviço no mesmo sítio; a reposição de um ficheiro.
Para mudar estado de pasta na mesma máquina, ou para desenhar um host cujo deploy apagaria os dados, há
outras Skills no catálogo, se disponíveis (`stateful-service-migrations`, `greenfield-host-setup`).
