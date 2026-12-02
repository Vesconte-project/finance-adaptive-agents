# Caso: contrato do consumidor não testado (2026-12)

Contexto: um repositório de aplicação compila o payload de um job; um segundo repositório
(o worker) recebe esse payload, reconstrói o job a partir do seu próprio modelo fixado e
recusa qualquer payload que difira. Os nomes estão generalizados.

| Passo | O que aconteceu |
| --- | --- |
| Mudança | O produtor passou a incluir no payload compilado campos novos (factos da execução e uma semente explícita). Foi revisto de forma independente, a CI do produtor ficou verde e foi integrado. O merge do produtor não instalou o worker: o consumidor é instalado à parte, por isso o problema apareceu antes de qualquer execução real. |
| Consumidor | Os testes de política do worker, corridos depois contra o `main` do produtor, falharam em 25 de 75. Depois de instalado, o worker recusaria todas as execuções novas. |
| Causa | A revisão e a CI cobriam o repositório do produtor. Ninguém correu os testes de quem consome e recusa. |
| Regra | Correr os testes de contrato ou de política do consumidor contra a mudança antes do merge, quando houver acesso e autorização; nomear o consumidor no PR; tratar "consumidor não testado" como pré-condição em aberto que um responsável decide. |

## Limites desta evidência

Um caso, dois componentes, descoberto antes da instalação, por isso sem efeito em produção.
Mostra que a revisão e a CI do produtor não bastam quando o consumidor é estrito; não mede com
que frequência isto acontece. A correção concreta (alargar o modelo do consumidor ou retirar
os campos) é uma decisão de cada projeto e não faz parte desta skill.
