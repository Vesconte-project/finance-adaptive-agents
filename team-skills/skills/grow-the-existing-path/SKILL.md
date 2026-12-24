---
name: grow-the-existing-path
description: Decidir a forma de uma mudança numa plataforma que já existe, antes da primeira tabela, job, fila, worker, flow, agenda, flag, rota ou exceção. Usa ao escrever a issue ou o desenho, ou ao começar o código, para servir mais um caso (um plano, um fornecedor, um tipo de cliente, a equipa, os testes automáticos) parecido com outro que já existe, mesmo que a issue peça uma peça só para ele; quando se quer experimentar algo novo, ou alguém propõe um piloto, um modo sombra, uma v2 ou algo «temporário»; quando uma regra ia ganhar o id de uma conta, uma lista ou uma data mantida à mão; e quando se ia pôr mais um remendo ou guarda no mesmo sítio. Faz procurar quem já faz isto, escolher entre alargar, substituir e separar, e dizer o que se apaga. Não para um erro contido num caminho único, descobrir porque é que algo deixou de funcionar, escolher um fornecedor nem retirar um piloto que já corre.
---

# Fazer crescer o caminho que existe

**A diferença do teu caso é quase sempre um valor (uma linha, uma origem, uma ordem, um estado), não
um mecanismo novo.** Se a issue já pede a peça à parte, escreve lá a alternativa antes do código:

- Quem decide mantém o pedido: segue e regista a razão.
- Ainda não respondeu: faz a alternativa se for reversível e cumprir o que a issue pede, e di-lo no PR.
  Se não for, pára nesta parte e deixa a pergunta.

**Evidência.** Oito [casos](references/casos-2026-12.md) de uma plataforma. Na maioria, o autor viu o
caminho que existia e fez outro. Dois testes pequenos não mostraram que a Skill melhora os planos: sem
ela, também alargaram o que existia, e três regras curtas tiveram a mesma nota. O que falhou veio
depois de encontrar o caminho: secção 3.

## 1. Quem já faz isto

Procura pelo nome que o dono usaria («abrir o mês de uma conta»), não pelo da tua peça:

- **Quem escreve o mesmo dado:** tabela, objeto que a representa no código, views, funções, permissões
  de escrita.
- **Quem mais abre, concede, agenda, repete ou cancela isto,** também noutros repositórios.
- **Quem mais tem o mesmo defeito.**

Dois caminhos repetidos não são precedente para um terceiro.

## 2. Que forma

| A diferença | Forma |
| --- | --- |
| Cabe num valor, ou num passo novo dentro do mesmo caminho | **Alarga:** a mesma regra passa a ler esse valor |
| O caminho atual não serve este caso nem o próximo | **Substitui:** mudam os chamadores e apaga-se o antigo |

**Separa** só para:

- segurança, credenciais ou falhas que um limite não isola;
- uma migração em que dois formatos coexistem, com o passo da remoção marcado;
- duas coisas só parecidas, que mudam por razões diferentes;
- código que responde a uma pergunta, nunca é instalado e se apaga.

«Ainda não temos a certeza» não está na lista. Uma peça separada que se instala usa o mesmo processo de
release. Se trata um dado que já existe, escreve no estado que existe e não cria uma cópia.

O próximo caso que **aparece sozinho** entra por uma regra sobre dados existentes. O que **alguém
decide** entra por um registo na tabela ou na configuração que já existe. Preenche o valor nos casos
atuais; um caso novo sem valor dá um erro visível. Se ias escrever o id de uma conta numa regra, muda a forma.

## 3. Antes de mexer no que existe

Vale também para uma peça separada que escreve num estado existente. Confirma no código:

- **O que o valor quer dizer.** O nome do campo não chega: abre o código que o escreve. Confirma também
  as razões que dás contra o pedido.
- **Todos os que usam a peça,** também noutros repositórios: chamadores, listas fechadas de nomes,
  validações, contagens mostradas ao lado. O que ficar de fora continua à maneira antiga, sem dar erro.
- **O que ela já garante** quando só uma parte falha, quando se repete e quando é cancelada.
- **Quem mais escreve o mesmo estado.** Diz qual manda. Uma origem não desfaz o que outra decidiu.
- **Quem aprova hoje.** Tornar automático o que uma pessoa aprova de cada vez é decisão do dono.
- **O que tem de estar pronto primeiro** noutro sítio (configuração, permissão, versão). É um passo com
  ordem e responsável, não um ponto em aberto.

## 4. Raiz antes do remendo

- Lê os registos antes de dizer a causa. Até lá, a correção duradoura fica condicional.
- À segunda falha do mesmo passo, lê as correções anteriores. A nova retira a guarda que substitui.
- Só remenda se há dano agora, ou se o prazo acaba antes de a raiz estar pronta. Deixa um teste com o caso real e a
  issue da raiz.

## 5. Experimentar sem piloto

Antes do código, escreve a **pergunta**, o que conta como «sim» e «não», e a data da resposta.

- **O mesmo caminho:** num ramo por integrar, ou integrado e aberto só em QA. Uma peça à parte só em QA
  também é um segundo caminho.
- **Para limitar os casos,** usa uma lista pequena com data de fim e escreve já a regra que a substitui.
- **O que só a produção mostra** corre no caminho oficial sem publicar, com autorização e fim marcado.
- **Sim:** a regra substitui a lista e o antigo deixa de servir esses casos. **Não:** apaga o código e deixa a resposta na issue.

## 6. O que sai e o que fica à mão

Apaga nos mesmos PRs o caminho antigo e o que só ele usava. Se tem dados ou leitores, a remoção é um
passo numerado, com condição e responsável.

Procura no plano o que uma pessoa terá de manter ou repetir: datas, listas, limites, verificações.
Calcula-o, ou responde à linha «À mão» da prova. Convidados, tokens e chaves têm fim de propósito:
tirá-lo é decisão do dono.

## 7. A prova, na issue ou no PR

Se crias uma peça ou mexes numa que existe, as quatro primeiras linhas são obrigatórias. O revisor repete as procuras.

```text
Já faz isto: <ficheiro:função, ...> | nada. Procurei: <comandos>
Forma: alargo | substituo | separo | é a primeira, porque <o valor que muda | razão da secção 2>
Usam a peça: <chamadores, listas, contagens, quem mais escreve o estado>
Continua garantido: <o quê>, provado por <teste>
Apago: <o quê> aqui | no passo <n>, quando <condição>
À mão: <o quê>, <quem>, <até quando>, <o que avisa se faltar>
Experiência: <pergunta>; sim se ...; não se ...; até <data>; depois do sim, a regra é ...
```

Se a forma certa é muito maior do que o pedido: quando alargar chega, alarga e propõe o resto; quando não
chega, propõe a substituição por passos, com a remoção marcada, antes do código.
As regras do projeto mandam. Esta Skill não autoriza merges, produção nem apagar dados.
