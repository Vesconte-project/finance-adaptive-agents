# Manutenção após a validação entre empresas (2026-12-02)

Foram corrigidas **33 skills** a partir da validação de 2026-12-02 (Claude em 59/59 skills; Codex em 17/59, até ficar sem créditos). Os IDs e os âmbitos foram preservados, e o conhecimento técnico útil foi mantido. Os pareceres foram tratados como achados a verificar e decisões a justificar, como na [manutenção anterior](SKILL_CROSS_MODEL_MAINTENANCE.md). Não foram alterados o seletor, o avaliador nativo, os contratos de admissão nem os metadados do catálogo.

## Validação das 33 skills alteradas

Cada pacote final foi avaliado pelo comando real do repositório, numa cópia de trabalho de `main` sem remote:

```bash
PYTHONPATH=src .venv/bin/python -m finance_adaptive_agents.team_skills validate SKILL_ID --selector SELECTOR
```

| Seletor | Ready | Needs revision | Pendente |
| --- | ---: | ---: | ---: |
| Claude (Opus 5.5, high) | 33 | 0 | 0 |
| Codex (GPT-6.2 Astra, high) | 0 | 0 | 33 |

Foram feitas 41 avaliações Claude: 33 na primeira ronda, 6 na segunda e 2 na terceira. As rondas extra trataram achados novos que as próprias edições levantaram. Os 33 pareceres finais correspondem exatamente aos digests integrados.

O modelo foi pedido com `--model claude-opus-5-5 --effort high`. O envelope de uso do CLI mostra `claude-opus-5-5` e um pequeno auxiliar `claude-haiku-5-5`; o avaliador nativo não atesta o modelo por resposta.

O Codex não estava disponível. A conta ls devolveu "Your workspace is out of credits" (03:32 UTC) e a conta cf reporta "Not logged in". Nenhum parecer Codex foi produzido, e o avaliador não foi contornado.

## Correções principais

- **Proveniência privada** (agent-operating-agreement, host-mutation-batches, immutable-deploys-single-host, production-faithful-integration-proofs, research-dispatch-transport-boundary, shipping-on-time-with-gates, verify-against-the-host, incident-latent-condition-and-trigger e outras):
  - saíram as ligações a Linear e GitHub, os nomes de organização e repositório, os SHAs e os números datados de incidentes;
  - as lições ficaram como casos de origem anonimizados e delimitados;
  - o plano de migração específico de um repositório foi retirado.
- **Gates de autorização:** os passos que mudam produção ou contas passaram a exigir autorização explícita, com fallback de "parar e reportar":
  - Healthchecks, Vercel/Cloudflare e Clerk/Vercel;
  - credenciais, registos, migrações com estado e crawlers;
  - investigação de incidentes, builders em lote e o broker de autoridade.
- **Contradição em agent-diagnostics-without-data-copies:**
  - proibidas: cópias persistentes e exposição em massa;
  - permitidas: respostas limitadas e auditadas do catálogo, com a fronteira definida pelo dono;
  - os limites contam-se por identidade verificável pelo servidor, com um teto global.
- **Achados técnicos só do Codex:**
  - codex-mcp-project-scope: as credenciais carregam-se numa subshell, sem fuga para a shell interativa, e há avisos sobre daemons partilhados;
  - effective-config-tracing: a hora de um ficheiro não prova drift; o exemplo Prefect exige uma linha com o ID esperado;
  - compatibility-ordered-rollout: a exclusão no exportador prova-se com um registo inócuo que leva o campo;
  - deploy-outcome-visibility, canonical-team-skill-authoring, cloudflare-r2-backups-and-bucket-lock e diagnose-host-failures receberam correções equivalentes.
- **Âmbito:** descrições mais estreitas em jira-data-center-operations, stripe-entitlement-reconciliation e clerk-fastapi-trust-boundaries.
- **vesconte-ui-critic:** novo passe H, de arquitetura de informação:
  - contar as filas de navegação;
  - varrer os rótulos em todo o site;
  - um objeto, uma casa;
  - percorrer o caminho a partir do menu da conta;
  - um nome e uma marca por coisa.

  Motivo: os críticos tinham aprovado uma página de tese com duas filas de tabs e um "Alerts" em colisão.
- **vesconte-model-selection:**
  - `quantitative-analysis` (P) para os modelos Claude, com nota de evidência; `long-horizon` marcado P;
  - regra Fable 5.2: `high`, nunca `xhigh` ou `max` sem uma experiência medida aprovada pelo fundador;
  - custo sem linha medida é "não resolvido", e a escolha do roster mantém-se com razão escrita;
  - tabela de revisores da mesma família para o default interino;
  - M1 registado como observação, não comparação justa: cerca de 5M tokens, BLOCK em `ac5e5b1`, PASS em `ac912d6` após a ronda de copy.
- **vesconte-ui-builder, -writer e -orchestrator:** datas com o mês primeiro (FV-20), exemplos alinhados com o copy enviado, fallbacks quando o ambiente não permite um passo, e um crítico fresco também nas rondas extra.

O detalhe por skill está em `maintenance_changes` no [relatório JSON](SKILL_CROSS_COMPANY_MAINTENANCE_RESULTS.json).

## Provas executadas

A regressão completa passou com **328 testes, zero falhas e zero skips**, com HOME e XDG isolados. Cada PR também passou sozinho sobre `main` (328, 316 e 316 testes). Há casos novos que executam o wrapper do Codex e o filtro Prefect distribuídos nas skills. Foi atualizado um teste que fixava a descrição antiga do Jira; continua a afirmar a exclusão de administração e passa também a afirmar a nova exclusão de configuração. `git diff --check` passou. Os blobs publicados foram comparados com `git hash-object` local, sem diferenças.

Não foram testados hosts reais, DNS, pagamentos, migrações, restarts de produção nem credenciais reais.

## Desacordos preservados e decisão

- **orchestrator-runtime-ops** (Claude, needs_revision): pede renomear o ID para um nome Prefect. Não aceitei. A descrição e o título já restringem o âmbito a Prefect, os consumidores fixam o ID, e um rename exige um desenho de migração de identidade. É a mesma decisão da manutenção anterior. O pacote não foi alterado.
- **agent-authority-broker, pedido 4 do Codex:** aceite em parte. Entraram a evidência redigida primeiro, as leituras ao vivo só com acesso concedido e a distinção entre não verificado e cooperativo. As sondas ativas mantêm-se, sob autorização e só em ambiente próprio ou de teste, porque são o conhecimento útil.
- **vesconte-ui-critic:** a entrada de calibração de 2026-12-02 não tem as palavras literais do fundador nem o número FV; ficam por completar.

## Codex pendente

Ficam **56 skills** por avaliar com o Codex: as 42 nunca avaliadas e as 14 alteradas que o Codex tinha marcado needs_revision. A lista está em `codex_pending` no JSON. Para correr, a partir de uma cópia de `main` sem remote, com créditos na conta ls ou com login feito na cf:

```bash
for id in agent-authority-broker agent-diagnostics-without-data-copies agent-operating-agreement bounded-memory-batch-builders canonical-team-skill-authoring clerk-fastapi-trust-boundaries clerk-vercel-auth-environments cloudflare-r2-backups-and-bucket-lock codex-mcp-project-scope compatibility-ordered-rollout credential-source-cutovers deploy-outcome-visibility diagnose-host-failures effective-config-tracing enforceable-invariants-for-agent-code failure-mode-self-review finance-production-release-channel greenfield-host-setup guards-that-pass-blindly healthchecks-io-job-alerting host-mutation-batches immutable-deploys-single-host incident-latent-condition-and-trigger independent-review-of-agent-work jira-data-center-operations lets-encrypt-dns01-octodns-renewal mcp-api-capability-triage openssh-socket-activation-listeners orchestrator-runtime-ops organization-resource-authorization overnight-agent-orchestration postgres-logical-restore-proofs prefect-self-hosted-operations prior-art-before-design private-research-artifact-access privilege-boundaries-ci-runner production-faithful-integration-proofs public-projections-of-confidential-data public-site-crawler-backpressure registry-selection-changes research-dispatch-transport-boundary research-job-quota-ledger shipping-on-time-with-gates stateful-service-migrations stripe-entitlement-reconciliation systemd-root-units-and-sandbox-pitfalls systemd-service-exit-and-oom-semantics topic-investigation-depth vendor-presentation-first-principles vercel-cloudflare-production-surface verify-against-the-host vesconte-model-selection vesconte-ui-builder vesconte-ui-critic vesconte-ui-orchestrator vesconte-ui-writer ; do
  PYTHONPATH=src .venv/bin/python -m finance_adaptive_agents.team_skills validate "$id" --selector codex
done
```

As outras 19 skills alteradas (incluindo as 5 vesconte-*) já estão entre as 42 nunca avaliadas.

## Uso

Os subprocessos avaliadores Claude fizeram 41 chamadas, que custariam cerca de **$6,07** a preço de lista, segundo a contabilidade do próprio CLI. O detalhe por modelo está no JSON. O Codex fez uma tentativa indisponível, sem tokens.

## Adenda (2026-12-03)

Três skills alteradas sobre `main` (08a2c24):

- **compatibility-ordered-rollout** e **independent-review-of-agent-work:** regra nova, genérica e sem nomes privados. Antes do merge de uma mudança a um payload, configuração ou contrato que outro repositório consome, corre-se o teste de contrato ou de política do consumidor contra a mudança, nomeia-se o consumidor no PR, e "consumidor não testado" fica como pré-condição em aberto. O texto completo está só em compatibility-ordered-rollout (com o caso anonimizado de 2026-12); a revisão independente remete para ele. Motivo: uma mudança de contrato passou revisão independente e CI verde do produtor, mas 25 de 75 testes de política do consumidor falhavam.
- **vesconte-ui-critic:** a entrada de calibração de 2026-12-02 (página de tese do Model Lab) tem agora as palavras literais do fundador. O número FV continua pendente: `founder-verdicts.md` em `main` termina em FV-21 e não tem esta entrada.

Validação Claude (Opus 5.5, high, comando real do repositório): compatibility-ordered-rollout teve uma ronda `needs_revision` (o passo assumia acesso ao repositório do consumidor, impunha um bloqueio de merge e escrevia no PR sem condição; passou a condicional, a recomendação e com alternativa de relatório) e ficou `ready`; as outras duas ficaram `ready`. Codex indisponível (cf sem login; ls sem veredito em 300 s), pelo que as três skills continuam em `codex_pending`. Testes: 328 sem falhas, com HOME e XDG isolados.
