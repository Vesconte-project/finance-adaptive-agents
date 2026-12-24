# Testes que guardam uma regra

**Decisão:** antes de confiar num teste que impede o regresso de uma palavra, cor, forma ou
incoerência, prova que ele recusa formas diferentes do erro e que leu tudo o que diz ler.

**Evidência (2026-12, um projeto web, revisão independente).** Os quatro padrões abaixo passavam a
verde. Foram encontrados por mutação e leitura do guarda, não por falhas em uso. Um só projeto.

| Padrão | O que aconteceu | O que fazer |
| --- | --- | --- |
| **Formas em que ninguém pensou** | O guarda recusava uma lista de palavras. Cinco outras formas da mesma ideia passavam: uma palavra vizinha, um número, a mesma palavra noutra construção, uma metáfora e um sinal visual sem texto | Lista as formas do erro antes de escrever o padrão. Prova pelo menos uma mutação por forma. Onde o vocabulário é pequeno, permite só uma lista em vez de proibir palavras. O que o texto não deteta fica para revisão humana, e di-lo |
| **Âmbito declarado maior do que o lido** | A descrição dizia «todo o site»; a lista de pastas deixava uma de fora | Deriva a lista da árvore do repositório e enumera as exclusões com razão. Põe uma mutação numa pasta de cada tipo |
| **Ciclo sobre um conjunto vazio** | Verificações corriam sobre itens num certo estado, e ainda nenhum estava nesse estado. O teste passava sem verificar nada | Afirma o número esperado, ou reporta «nada a verificar» como resultado próprio. Corre as mesmas regras sobre os itens que já existem noutro estado |
| **Mesma forma não é mesmo valor** | A paridade entre duas línguas comparava secções e ligações; uma frase tinha uma ressalva só numa língua. Noutro teste, quatro cálculos eram comparados só pela forma do resultado: estragar cada fórmula não o fazia falhar | Para números, um valor esperado obtido por outro caminho. Para significado, um leitor. Não chames «paridade» ao que só mede estrutura |

## Verificar em minutos

1. Lê o que o teste **enumera**, não o seu nome, e imprime a contagem.
2. Estraga a regra de uma forma que o autor não usou nos seus exemplos.
3. Estraga-a na pasta mais improvável dentro do âmbito declarado.
4. Repõe tudo e confirma o verde. Faz isto numa cópia descartável, não na árvore onde outros editam.

**Não aplicar** a testes que comparam um resultado com um valor esperado independente: esses já
falham quando a regra se parte.
