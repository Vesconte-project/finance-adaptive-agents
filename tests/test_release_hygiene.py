from __future__ import annotations

import re
import tomllib
from pathlib import Path

from finance_adaptive_agents import __version__
from finance_adaptive_agents.team_skills.canonical import load_canonical_catalog
from finance_adaptive_agents.team_skills.skill_quality import assessment_prompt
from finance_adaptive_agents.team_skills.skill_validation import load_candidate


ROOT = Path(__file__).resolve().parents[1]


def test_distribution_version_and_product_metadata_are_consistent():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]

    assert project["name"] == "finance-adaptive-agents"
    assert project["version"] == __version__ == "0.22.1"
    assert project["readme"] == "README.md"
    assert project["scripts"]["team-skills"] == (
        "finance_adaptive_agents.team_skills.cli:main"
    )


def test_bundled_agent_skills_are_declared_as_wheel_package_data():
    configuration = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))

    assert configuration["tool"]["setuptools"]["package-data"][
        "finance_adaptive_agents.team_skills"
    ] == ["skill_template/*/SKILL.md"]


def test_canonical_skill_catalog_is_safe_and_portable():
    catalog = load_canonical_catalog(
        ROOT / "team-skills",
        "test-source-commit",
        lambda _path: "test-skill-revision",
    )

    assert [(skill.id, skill.name, skill.state) for skill in catalog.skills] == [
        ("agent-authority-broker", "agent-authority-broker", "active"),
        (
            "agent-diagnostics-without-data-copies",
            "agent-diagnostics-without-data-copies",
            "active",
        ),
        ("agent-operating-agreement", "agent-operating-agreement", "active"),
        (
            "availability-holds-from-provider-signals",
            "availability-holds-from-provider-signals",
            "active",
        ),
        ("bounded-memory-batch-builders", "bounded-memory-batch-builders", "active"),
        ("canonical-team-skill-authoring", "canonical-team-skill-authoring", "active"),
        (
            "ci-cost-and-duration-under-agent-load",
            "ci-cost-and-duration-under-agent-load",
            "active",
        ),
        ("clerk-fastapi-trust-boundaries", "clerk-fastapi-trust-boundaries", "active"),
        ("clerk-vercel-auth-environments", "clerk-vercel-auth-environments", "active"),
        (
            "cloudflare-r2-backups-and-bucket-lock",
            "cloudflare-r2-backups-and-bucket-lock",
            "active",
        ),
        ("codex-mcp-project-scope", "codex-mcp-project-scope", "active"),
        ("compatibility-ordered-rollout", "compatibility-ordered-rollout", "active"),
        ("count-cases-before-fixing", "count-cases-before-fixing", "active"),
        ("credential-source-cutovers", "credential-source-cutovers", "active"),
        ("delegating-to-subagents", "delegating-to-subagents", "active"),
        ("deploy-outcome-visibility", "deploy-outcome-visibility", "active"),
        ("diagnose-host-failures", "diagnose-host-failures", "active"),
        ("dify-workflow-operations", "dify-workflow-operations", "active"),
        ("documentation-code-drift-audit", "documentation-code-drift-audit", "active"),
        ("effective-config-tracing", "effective-config-tracing", "active"),
        (
            "enforceable-invariants-for-agent-code",
            "enforceable-invariants-for-agent-code",
            "active",
        ),
        ("fact-ledger-from-large-sources", "fact-ledger-from-large-sources", "active"),
        ("failure-mode-self-review", "failure-mode-self-review", "active"),
        ("finance-production-release-channel", "finance-production-release-channel", "active"),
        ("first-install-from-a-copy", "first-install-from-a-copy", "active"),
        ("greenfield-host-setup", "greenfield-host-setup", "active"),
        ("grow-the-existing-path", "grow-the-existing-path", "active"),
        ("guards-that-pass-blindly", "guards-that-pass-blindly", "active"),
        ("guiding-a-non-specialist", "guiding-a-non-specialist", "active"),
        ("healthchecks-io-job-alerting", "healthchecks-io-job-alerting", "active"),
        ("heavy-read-query-rewrites", "heavy-read-query-rewrites", "active"),
        ("host-mutation-batches", "host-mutation-batches", "active"),
        ("immutable-deploys-single-host", "immutable-deploys-single-host", "active"),
        (
            "incident-latent-condition-and-trigger",
            "incident-latent-condition-and-trigger",
            "active",
        ),
        ("independent-review-of-agent-work", "independent-review-of-agent-work", "active"),
        ("jira-data-center-operations", "jira-data-center-operations", "active"),
        ("legal-pages-true-to-the-code", "legal-pages-true-to-the-code", "active"),
        ("legal-questions-without-a-lawyer", "legal-questions-without-a-lawyer", "active"),
        ("lets-encrypt-dns01-octodns-renewal", "lets-encrypt-dns01-octodns-renewal", "active"),
        ("linear-notion-connector-pitfalls", "linear-notion-connector-pitfalls", "active"),
        ("mcp-api-capability-triage", "mcp-api-capability-triage", "active"),
        ("measuring-agent-investigations", "measuring-agent-investigations", "active"),
        ("openssh-socket-activation-listeners", "openssh-socket-activation-listeners", "active"),
        ("opposing-agents-panel", "opposing-agents-panel", "active"),
        ("orchestrator-runtime-ops", "orchestrator-runtime-ops", "active"),
        ("organization-resource-authorization", "organization-resource-authorization", "active"),
        ("overnight-agent-orchestration", "overnight-agent-orchestration", "active"),
        ("pilot-pipeline-retirement", "pilot-pipeline-retirement", "active"),
        (
            "postgres-logical-restore-proofs",
            "postgres-logical-restore-proofs",
            "active",
        ),
        ("prefect-self-hosted-operations", "prefect-self-hosted-operations", "active"),
        ("prior-art-before-design", "prior-art-before-design", "active"),
        ("private-facts-in-agent-work", "private-facts-in-agent-work", "active"),
        ("private-research-artifact-access", "private-research-artifact-access", "active"),
        ("privilege-boundaries-ci-runner", "privilege-boundaries-ci-runner", "active"),
        (
            "production-faithful-integration-proofs",
            "production-faithful-integration-proofs",
            "active",
        ),
        ("provider-event-date-revisions", "provider-event-date-revisions", "active"),
        (
            "public-projections-of-confidential-data",
            "public-projections-of-confidential-data",
            "active",
        ),
        ("public-site-crawler-backpressure", "public-site-crawler-backpressure", "active"),
        ("purchase-decision-research", "purchase-decision-research", "active"),
        ("registry-selection-changes", "registry-selection-changes", "active"),
        ("research-dispatch-transport-boundary", "research-dispatch-transport-boundary", "active"),
        ("research-job-quota-ledger", "research-job-quota-ledger", "active"),
        ("root-git-in-untrusted-checkouts", "root-git-in-untrusted-checkouts", "active"),
        ("shipping-on-time-with-gates", "shipping-on-time-with-gates", "active"),
        ("stateful-service-migrations", "stateful-service-migrations", "active"),
        ("stripe-entitlement-reconciliation", "stripe-entitlement-reconciliation", "active"),
        (
            "systemd-root-units-and-sandbox-pitfalls",
            "systemd-root-units-and-sandbox-pitfalls",
            "active",
        ),
        (
            "systemd-service-exit-and-oom-semantics",
            "systemd-service-exit-and-oom-semantics",
            "active",
        ),
        ("topic-investigation-depth", "topic-investigation-depth", "active"),
        (
            "vendor-presentation-first-principles",
            "vendor-presentation-first-principles",
            "active",
        ),
        (
            "vercel-cloudflare-production-surface",
            "vercel-cloudflare-production-surface",
            "active",
        ),
        ("verify-against-the-host", "verify-against-the-host", "active"),
        ("vesconte-model-selection", "vesconte-model-selection", "active"),
        ("vesconte-ui-builder", "vesconte-ui-builder", "active"),
        ("vesconte-ui-critic", "vesconte-ui-critic", "active"),
        ("vesconte-ui-orchestrator", "vesconte-ui-orchestrator", "active"),
        ("vesconte-ui-writer", "vesconte-ui-writer", "active"),
    ]
    skills = {skill.name: skill for skill in catalog.skills}
    assert catalog.descriptor.organization == "Vesconte-project"
    assert catalog.descriptor.organization_default_skill_ids == (
        "finance-production-release-channel",
    )
    assert catalog.descriptor.organization_only_skill_ids == (
        "finance-production-release-channel",
        "vesconte-model-selection",
        "vesconte-ui-builder",
        "vesconte-ui-critic",
        "vesconte-ui-orchestrator",
        "vesconte-ui-writer",
    )
    assert catalog.by_id()["finance-production-release-channel"].organization_scope == "Vesconte-project"
    finance_candidate = load_candidate(
        ROOT / "team-skills/skills/finance-production-release-channel",
        organization_scope="Vesconte-project",
    )
    finance_assessment = assessment_prompt(finance_candidate)
    assert '"intended_audience":"organization-only for Vesconte-project"' in finance_assessment
    assert "do not require generic applicability outside that organization" in finance_assessment
    renewal = skills["lets-encrypt-dns01-octodns-renewal"]
    assert "Let's Encrypt" in renewal.description
    assert "private key" in renewal.skill_text.lower()
    for skill in catalog.skills:
        assert "CLOUDFLARE_TOKEN" not in skill.skill_text
        assert "/home/user/" not in skill.skill_text
        assert "BEGIN PRIVATE KEY" not in skill.skill_text
    authoring = skills["canonical-team-skill-authoring"]
    assert "progressive references" in authoring.skill_text
    assert "revocation" in authoring.skill_text
    assert "research-and-refresh.md" in authoring.skill_text
    authoring_contract = (
        ROOT
        / "team-skills/skills/canonical-team-skill-authoring/references/evidence-and-lifecycle.md"
    ).read_text(encoding="utf-8")
    assert "schema_version" in authoring_contract
    assert "package digest" in authoring_contract
    ui_skill_dir = ROOT / "team-skills/skills"

    def flat(text: str) -> str:
        return " ".join(text.split())

    ui_builder = flat(skills["vesconte-ui-builder"].skill_text)
    assert "Questions before words" in ui_builder
    assert "Removing a visual or control that carried information is a regression" in ui_builder
    assert "every earlier round the founder saw" in ui_builder
    assert "add a PromptPanel variant" in ui_builder
    assert "**Locked previews are static and fake, generated client-side**" in ui_builder
    assert "| `overlay` |" in ui_builder and "| `inline` |" in ui_builder
    assert "## 5. Only what the contract serves" in ui_builder
    assert "**No tone colour that reads as advice.**" in ui_builder
    assert "**No inferred values.**" in ui_builder
    assert "320×568, 360×640, 375×667, 390×844" in ui_builder
    assert "Tune each theme separately" in ui_builder
    assert "never `<body>`" in ui_builder
    assert "**Privacy**: no public IP, city" in ui_builder
    assert "**A missing value is the dashed mark with its reason**" in ui_builder
    assert "**Dates are month first, in UTC, from `lib/format-date.ts` only**" in ui_builder
    for reference in ("encodings-and-contract-truth.md", "capture-and-checks.md"):
        assert reference in ui_builder
        assert (ui_skill_dir / "vesconte-ui-builder/references" / reference).is_file()
    ui_writer = flat(skills["vesconte-ui-writer"].skill_text)
    assert "Budgets limit words, not information" in ui_writer
    assert "**each audience that can reach it**" in ui_writer
    assert "**One term per thing**" in ui_writer
    assert '"OK", "Warning", "Problem", never "Positive" or "Negative"' in ui_writer
    assert (ui_skill_dir / "vesconte-ui-writer/references/shipped-2026-12-01.md").is_file()
    assert "**One date format on the whole site, month first, in UTC**" in ui_writer
    assert '"—" is never a value' in ui_writer
    ui_critic = flat(skills["vesconte-ui-critic"].skill_text)
    assert "**Information inventory**" in ui_critic
    assert "**and every earlier round the founder saw**" in ui_critic
    assert "**Blank screen**" in ui_critic
    assert "**Locked previews carry no real data**" in ui_critic
    assert "**Capture it yourself.**" in ui_critic
    assert "**Re-run the builder's tests, including the skipped ones.**" in ui_critic
    assert "**One pass covers one SHA.**" in ui_critic
    assert "**E · Measurements**" in ui_critic
    assert "**F · Contract truth and finance.**" in ui_critic
    assert "**Captures carry no personal data**" in ui_critic
    assert (ui_skill_dir / "vesconte-ui-critic/references/measurements.md").is_file()
    ui_calibration = flat(
        (ui_skill_dir / "vesconte-ui-critic/references/calibration.md").read_text(encoding="utf-8")
    )
    assert "**2026-12-01 · redesign round 2: watchlist and locked Picks** · rejected (FV-14)" in ui_calibration
    assert "nao basta simplesmente reduzirmos o texto" in ui_calibration
    assert "**2026-12-01 · integrated redesign wave (finance-frontoffice PR #156)** · accepted (FV-17, FV-18)" in ui_calibration
    assert "está bastante bom" in ui_calibration
    assert "testei e honestamente está muito fixe" in ui_calibration
    assert "**2026-12-01 · header menu backdrop** · direction (FV-15)" in ui_calibration
    assert "## Direction" in ui_calibration
    assert "none ruled on individually" in ui_calibration
    assert "só notas se tiveres a prestar atençao" in ui_calibration
    assert "## Critic calls the founder tested" in ui_calibration
    assert "o C é capaz de ser o melhor" in ui_calibration
    assert "podes seguir com o A para deixarmos tudo igual" in ui_calibration
    ui_orchestrator = flat(skills["vesconte-ui-orchestrator"].skill_text)
    assert "## 3. Split units, one owner per shared thing" in ui_orchestrator
    assert "launch a new critic with fresh context" in ui_orchestrator
    assert "At most **two fix rounds** per unit" in ui_orchestrator
    assert "**at most three decisions**" in ui_orchestrator
    assert "**at most five decisions**" in ui_orchestrator
    assert "## 8. The learning loop" in ui_orchestrator
    assert "docs/design/founder-verdicts.md" in ui_orchestrator
    assert "## 9. The founder's working preferences" in ui_orchestrator
    assert "**Visual review before any PR**" in ui_orchestrator
    assert "This Skill grants nothing." in ui_orchestrator
    assert "**Never work around a station or tool guard.**" in ui_orchestrator
    assert "`docs/design/brief-template.md`" in ui_orchestrator
    assert "docs/design/research/brief-template.md" not in ui_orchestrator
    assert "Locked rankings only for now" in ui_builder
    assert '"No data" is not a label' in ui_writer
    for reference in ("wave-2026-11-30.md", "learning-loop.md", "sources.md"):
        assert reference in ui_orchestrator
        assert (ui_skill_dir / "vesconte-ui-orchestrator/references" / reference).is_file()
    assert "`vesconte-model-selection`" in ui_orchestrator
    model_selection_text = skills["vesconte-model-selection"].skill_text
    model_selection = flat(model_selection_text)
    model_selection_dir = ui_skill_dir / "vesconte-model-selection/references"
    assert "## 2. Layer 1: task → capability requirements" in model_selection
    assert "## 3. Capacity self-check, then the selection rule" in model_selection
    assert "## 4. Effort: default, escalate, step down" in model_selection
    assert "## 6. Procedures" in model_selection
    assert "## 7. Our measurements" in model_selection
    assert "**Never switch a tier silently:**" in model_selection
    assert "**Always pass the model, account and effort explicitly**" in model_selection
    assert "Monthly refresh: not scheduled yet (founder, 2026-12-02)." in model_selection
    assert "**company-os should adopt the same five names**" in model_selection
    for term in (
        "`frontier-reasoning`",
        "`strong-reasoning`",
        "`standard-reasoning`",
        "`cheap-reading`",
        "`vision-judgement`",
        "`long-horizon`",
    ):
        assert term in model_selection
    # Layer 1 and the rules are provider-neutral: no model, vendor or account names.
    vendor_names = re.compile(
        r"\b(Claude|Anthropic|OpenAI|Codex|GPT|Grok|xAI|Gemini|Fable|Opus|Sonnet|Haiku|"
        r"Astra|Sol|Terra|Luna)\b"
    )
    assert vendor_names.search(model_selection_text) is None
    table_rows = [
        line
        for line in model_selection_text.splitlines()
        if line.startswith("| ") and line.split("|")[1].strip().isdigit()
    ]
    assert 1 <= len(table_rows) <= 15
    for reference in (
        "placement.md",
        "roster.md",
        "evidence.md",
        "sources.md",
        "measurements.md",
        "update-procedure.md",
    ):
        assert reference in model_selection
        assert (model_selection_dir / reference).is_file()
    placement = flat((model_selection_dir / "placement.md").read_text(encoding="utf-8"))
    assert "Valid until 2027-01-02 or until a new model appears, whichever is first." in placement
    roster = flat((model_selection_dir / "roster.md").read_text(encoding="utf-8"))
    assert "capacity self-check" in roster
    measurements = (model_selection_dir / "measurements.md").read_text(encoding="utf-8")
    assert "| M1 |" in measurements and "**observed once**" in measurements
    assert "not a fair comparison" in measurements
    assert "**Fable 5.2:** use `high`; never `xhigh` or `max` unless the founder approves a measured experiment." in placement
    assert catalog.by_id()["vesconte-ui-orchestrator"].organization_scope == "Vesconte-project"
    for ui_skill_id in (
        "vesconte-model-selection",
        "vesconte-ui-builder",
        "vesconte-ui-critic",
        "vesconte-ui-orchestrator",
        "vesconte-ui-writer",
    ):
        ui_candidate = load_candidate(
            ui_skill_dir / ui_skill_id,
            organization_scope="Vesconte-project",
        )
        assert ui_candidate.name == ui_skill_id
        assert len(skills[ui_skill_id].skill_text.splitlines()) <= 260
    root_git = flat(skills["root-git-in-untrusted-checkouts"].skill_text)
    assert "`safe.directory` over another account's checkout is a privilege escalation" in root_git
    assert "`-c protocol.allow=never` alone is not enough" in root_git
    assert "Do not pin `GIT_DIR`, which switches the ownership check off." in root_git
    assert "**Before the first Git call, check every component and every entry under `.git`, files included.**" in root_git
    for reference in ("attack-paths-and-git-behaviour.md", "checks-invocation-and-tests.md"):
        assert reference in root_git
        assert (ui_skill_dir / "root-git-in-untrusted-checkouts/references" / reference).is_file()
    systemd_root = flat(skills["systemd-root-units-and-sandbox-pitfalls"].skill_text)
    assert "host-inputs-beyond-the-unit-file.md" in systemd_root
    assert "byte-identical to the reviewed file for the same unit and path" in systemd_root
    assert (
        ui_skill_dir / "systemd-root-units-and-sandbox-pitfalls/references/host-inputs-beyond-the-unit-file.md"
    ).is_file()
    dify = skills["dify-workflow-operations"]
    assert "Workspace-dependent" in dify.skill_text
    assert "trace-repair.md" in dify.skill_text
    assert "structured-output-and-effects.md" in dify.skill_text
    assert "unknown outcome" in dify.skill_text
    jira = skills["jira-data-center-operations"]
    assert "unknown outcome" in jira.skill_text
    assert "workflow-transitions.md" in jira.skill_text
    for agent_practice_id in (
        "delegating-to-subagents",
        "documentation-code-drift-audit",
        "fact-ledger-from-large-sources",
        "linear-notion-connector-pitfalls",
        "measuring-agent-investigations",
    ):
        practice_dir = ui_skill_dir / agent_practice_id
        cited = set(re.findall(r"references/([A-Za-z0-9_-]+\.md)", skills[agent_practice_id].skill_text))
        assert cited, agent_practice_id
        for reference in cited:
            assert (practice_dir / "references" / reference).is_file(), (agent_practice_id, reference)
    local_marker = re.compile(
        r"192\.168\.|/home/|/tmp/|/root/|claude\.ai/code/session|\bsession_0"
    )
    for skill in catalog.skills:
        for relative_path, content in skill.files:
            if relative_path.endswith(".md"):
                match = local_marker.search(content.decode("utf-8"))
                assert match is None, (skill.id, relative_path, match and match.group(0))
