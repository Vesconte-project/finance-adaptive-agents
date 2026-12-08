# Evidência e limites

Sessões de 2026-12-02 e 2026-12-03 numa empresa, com um coordenador e dezenas de subagentes
do mesmo fornecedor por sessão. As medições do fecho mecânico estão em
[fecho-mecanico.md](fecho-mecanico.md), com os seus próprios limites.

## Observações

- **Leitura em massa sem encher o contexto do coordenador.** 29 leitores deixaram 54 registos
  de cobertura (51 partes lidas por inteiro e 3 em parte) e extraíram 6 363 factos para um
  registo. Cada um
  recebeu um pedido curto com caminhos; as instruções (papel, formato de saída, «não lances
  subagentes» e, para os agentes de lotes, «confirma por script as contagens») estavam em
  ficheiro, e a saída ia para ficheiro. Seguiram-se reconciliadores e consolidadores por lotes; um script conferiu que
  cada item de entrada aparecia em exatamente um item de saída.
- **Agentes simultâneos.** Numa sessão observada, o limite foi de 20 agentes em simultâneo.
  *Dependente do ambiente:* o número varia com o produto, o plano e a configuração; confirma
  o teu antes de planear as vagas.
- **Conectores.** Os leitores que liam por conectores foram os mais lentos, e as consultas
  aos conectores bateram nos limites de uso do workspace com muitos agentes ao mesmo tempo.
  Por isso as vagas começam por eles. Os limites de uso dependem do serviço e do plano.
- **Subagente que não lança subagentes.** Nas sessões observadas, quem orquestrou foi sempre
  o coordenador, e as instruções em ficheiro diziam a cada subagente que não lançasse
  subagentes. *Dependente do ambiente:* se lançar subagentes a partir de um subagente é
  impossível ou só desaconselhado depende da ferramenta; a regra de o coordenador orquestrar
  mantém-se porque é ele que controla as vagas, os limites de uso e o seu próprio contexto.

## Limites

- Worktree e posse por agente, revisão independente seguida de correção confirmada, reabrir
  as três ou quatro fontes de uma conclusão e o pedido de «o que não foi verificado» vêm da
  prática dessas sessões, sem medição comparativa.
- As observações acima são de uma empresa, em dois dias, com um só fornecedor de agentes;
  os números de agentes, tempos e limites não se transferem sem confirmar no teu ambiente.
- As medições do fecho mecânico têm duas execuções por variante e um avaliador: diferenças
  abaixo de cerca de 20 pontos são ruído, salvo se os intervalos não se tocarem.
