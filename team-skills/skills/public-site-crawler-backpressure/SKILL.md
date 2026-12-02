---
name: public-site-crawler-backpressure
description: Diagnosticar e conter tráfego automatizado num site público com renderização no servidor (SSR) que chama um backend com limites por visitante, como uma tempestade de 429, páginas com dados em falta ou um crawler que não abranda. Usa quando há volume anormal de pedidos ao backend vindo das páginas públicas; não para ataques DDoS de rede nem para limites de APIs privadas sem frontend.
---

# Crawlers, SSR e contrapressão

Um crawler não precisa de ser malicioso para derrubar um site recém-aberto.
O dano vem da **multiplicação**: cada página gerada no servidor faz várias
chamadas ao backend, e se o site esconder os limites do backend, o crawler
nunca sabe que deve abrandar.

## Reconhecer o padrão

- Muitas chamadas ao backend por minuto, a tickers, produtos ou páginas que
  vão mudando, com uma parte em `429`.
- Os IPs vistos pelo backend são os da plataforma de alojamento (saída
  serverless), não os dos visitantes. Se a prova do IP do visitante falhar,
  todos partilham o mesmo bucket. Confirma isso primeiro: a camada BFF/SSR
  deve reencaminhar o IP do visitante num cabeçalho que o backend só aceita de
  uma origem autenticada (por exemplo, segredo partilhado ou assinatura), e a
  chave do bucket não deve ser o IP de saída da plataforma.
- As páginas devolvem `200` ao cliente com secções vazias ou mensagens como
  "temporarily unavailable", porque o erro do backend foi absorvido no SSR.
- Os logs da plataforma mostram poucos visitantes humanos e um User-Agent de
  crawler dominante. Os crawlers de IA usam frequentemente um User-Agent que
  começa como um browser normal e acrescenta o identificador do bot.

## Acesso e autorização

O diagnóstico começa só em leitura e depende do que consegues realmente ver:
logs do backend, analytics da plataforma, configuração do firewall. Diz o que
não conseguiste ler. Bloquear User-Agents no firewall, alterar `robots.txt`,
ativar modos de desafio, mudar limites ou cache e fazer deploy de alterações
aos códigos de estado das páginas são mudanças de produção: propõe-nas e
aplica-as só com confirmação do operador ou do dono para essa mudança.

## Medir antes de corrigir

1. No backend, contar chamadas por rota e por minuto, e a proporção de `429`.
   Dividir pelo número de páginas geradas dá as **chamadas por página**.
2. Na plataforma (Vercel ou equivalente): rotas mais pedidas, códigos de
   resposta por rota, concentração por cliente (mascarada), User-Agents,
   Referers, e se há ISR, revalidação ou crons. Só agregados.
3. Distinguir três causas, que pedem correções diferentes:
   - **crawler distribuído** (muitos IPs, um User-Agent dominante);
   - **repetição em ciclo** no browser ou no SSR (o mesmo cliente e o mesmo
     recurso a intervalos curtos e regulares);
   - **trabalho da própria plataforma** (revalidação, pré-geração, crons).

## Porque é que os limites por IP não chegam

- Um crawler distribuído fica perto do limite em cada IP e gera milhares de
  pedidos no total.
- Os modos de desafio das plataformas costumam deixar passar **bots
  verificados**; não travam crawlers conhecidos.
- Mesmo quando o backend recusa, a página já foi gerada e as chamadas já
  foram feitas: o custo acontece na mesma.
- Se a página responde `200`, o crawler não recebe sinal para abrandar.

## Defesa por camadas

| Camada | Efeito |
| --- | --- |
| Bloqueio por User-Agent no firewall da plataforma | Os crawlers indesejados não chegam a gerar a página |
| `robots.txt` (e sitemap) | Os crawlers que cumprem as regras param antes de pedir; não é uma barreira de segurança |
| Propagar `429`/`503` com `Retry-After` | Quando o backend limita dados necessários, a página responde com esse código; crawlers legítimos abrandam |
| Repetições com backoff e limite | Sem ciclos: backoff exponencial com jitter, respeito por `Retry-After`, máximo de tentativas, nenhuma repetição automática no SSR depois de `429` |
| Menos chamadas por página e cache curta no servidor | Dados públicos que mudam pouco ficam em cache; secções secundárias carregam a pedido. Nunca guardar respostas autenticadas ou por utilizador |
| Limites no backend calibrados | O limite por visitante cobre uma visita humana normal (medida) e trava um cliente abusivo |

Decidir primeiro a política: que crawlers podem indexar (motores de busca)
e quais não (por exemplo, recolha para treino de IA quando os dados são
confidenciais ou licenciados). Essa decisão é do dono do produto.

## Verificar

- Depois de cada camada, voltar a medir as chamadas por minuto ao backend e a
  proporção de `429`, na mesma janela de comparação.
- Confirmar que um browser normal continua a abrir o site sem desafio
  visível e que as páginas autenticadas não foram afetadas.
- Um modo de desafio ativado sem queda de carga é evidência de que a fonte
  passa por ele (bot verificado ou tráfego interno), não de que funcionou.

## Quando não aplicar

Ataques volumétricos de rede (camadas 3 e 4) são do fornecedor de CDN/DDoS.
APIs sem frontend público usam autenticação e quotas próprias, não esta
receita.

## Evidência

Caso de origem (2026-10), na abertura de um site público com SSR: um crawler
de IA verificado gerou a maior parte do tráfego e dezenas de milhares de
chamadas por hora ao backend; o modo de desafio da plataforma não o travou e
as páginas devolviam `200` com dados em falta. Confirma os nomes das regras geridas e o tratamento de bots
verificados na documentação atual da plataforma.

## Relacionadas (leitura opcional, se disponíveis)

- `clerk-fastapi-trust-boundaries`: prova do IP do visitante entre o BFF e o backend.
- `public-projections-of-confidential-data`: o que expor sem sessão.
