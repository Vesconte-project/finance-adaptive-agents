# Evidência e limites

Sessões de 2026-12-02 e 2026-12-03 numa empresa, com um coordenador e subagentes do mesmo
fornecedor.

## Fecho mecânico de investigações delegadas

Um verificador sem modelo (só biblioteca padrão) recusava a entrega enquanto houvesse linhas
extraídas sem destino visível, fontes grandes lidas de menos, fontes enumeradas postas de
lado sem motivo tipado ou veredictos sem prova. Três objetivos, duas execuções por variante,
o mesmo modelo, um avaliador. Recall contra uma referência por pooling:

| Objetivo | Só o objetivo | Regras em prosa | Fecho mecânico |
| --- | --- | --- | --- |
| «O que temos para fazer no tema A» | 40% | 65% | 78% |
| «Prepara a implementação de B» | 52% | 77% | 60% |
| «A documentação está em dia com o código?» | 28% | 38% | 35% |

- O que funcionou: **zero linhas perdidas em silêncio em seis execuções.** Toda a linha
  extraída chegou à resposta ou à lista do que ficou de fora.
- O que saiu pela culatra: no objetivo B, a regra de dar conta de cada frase das fontes
  centrais consumiu o orçamento (≈1 200 segmentos contados) e a issue maior foi lida em 12 de
  197 comentários, contra 122 a 133 nas execuções com regras em prosa. Sete fontes pequenas
  enumeradas ficaram por abrir.
- Na auditoria, todo o enunciado teve veredicto, mas «confere» saiu barato e muitas vezes
  errado; dois terços a três quartos das linhas da resposta eram «confere».
- As respostas tinham 40 a 69 mil caracteres; o conteúdo útil eram 10 a 17 mil.

A versão seguinte do verificador passou o rigor para o volume e para as fontes enumeradas,
exigiu citação do outro lado em cada veredicto e separou resumo e anexo. Essa versão não foi
medida nestes ficheiros.

## Outras observações

- Limite de 20 agentes simultâneos numa sessão; depende do ambiente e do plano.
- Os leitores por conector foram os mais lentos; os conectores bateram em limites de uso do
  workspace com muitos agentes em simultâneo.
- Leitura em massa com instruções em ficheiro e resposta de uma linha: 29 leitores e dezenas
  de reconciliadores e consolidadores sem encher o contexto do coordenador.

## Limites

Duas execuções por variante e um avaliador: diferenças abaixo de ≈20 pontos são ruído, salvo
se os intervalos não se tocarem. O padrão de revisão seguida de correção confirmada e o de
worktrees por agente vêm da prática dessas sessões, sem medição comparativa.
