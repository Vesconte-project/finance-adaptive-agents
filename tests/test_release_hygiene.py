from __future__ import annotations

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
        ("credential-source-cutovers", "credential-source-cutovers", "active"),
        ("deploy-outcome-visibility", "deploy-outcome-visibility", "active"),
        ("diagnose-host-failures", "diagnose-host-failures", "active"),
        ("dify-workflow-operations", "dify-workflow-operations", "active"),
        ("effective-config-tracing", "effective-config-tracing", "active"),
        (
            "enforceable-invariants-for-agent-code",
            "enforceable-invariants-for-agent-code",
            "active",
        ),
        ("failure-mode-self-review", "failure-mode-self-review", "active"),
        ("finance-production-release-channel", "finance-production-release-channel", "active"),
        ("greenfield-host-setup", "greenfield-host-setup", "active"),
        ("guards-that-pass-blindly", "guards-that-pass-blindly", "active"),
        ("healthchecks-io-job-alerting", "healthchecks-io-job-alerting", "active"),
        ("host-mutation-batches", "host-mutation-batches", "active"),
        ("immutable-deploys-single-host", "immutable-deploys-single-host", "active"),
        (
            "incident-latent-condition-and-trigger",
            "incident-latent-condition-and-trigger",
            "active",
        ),
        ("independent-review-of-agent-work", "independent-review-of-agent-work", "active"),
        ("jira-data-center-operations", "jira-data-center-operations", "active"),
        ("lets-encrypt-dns01-octodns-renewal", "lets-encrypt-dns01-octodns-renewal", "active"),
        ("mcp-api-capability-triage", "mcp-api-capability-triage", "active"),
        ("openssh-socket-activation-listeners", "openssh-socket-activation-listeners", "active"),
        ("orchestrator-runtime-ops", "orchestrator-runtime-ops", "active"),
        ("organization-resource-authorization", "organization-resource-authorization", "active"),
        ("overnight-agent-orchestration", "overnight-agent-orchestration", "active"),
        (
            "postgres-logical-restore-proofs",
            "postgres-logical-restore-proofs",
            "active",
        ),
        ("prefect-self-hosted-operations", "prefect-self-hosted-operations", "active"),
        ("prior-art-before-design", "prior-art-before-design", "active"),
        ("private-research-artifact-access", "private-research-artifact-access", "active"),
        ("privilege-boundaries-ci-runner", "privilege-boundaries-ci-runner", "active"),
        (
            "production-faithful-integration-proofs",
            "production-faithful-integration-proofs",
            "active",
        ),
        (
            "public-projections-of-confidential-data",
            "public-projections-of-confidential-data",
            "active",
        ),
        ("public-site-crawler-backpressure", "public-site-crawler-backpressure", "active"),
        ("registry-selection-changes", "registry-selection-changes", "active"),
        ("research-dispatch-transport-boundary", "research-dispatch-transport-boundary", "active"),
        ("research-job-quota-ledger", "research-job-quota-ledger", "active"),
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
        ("vesconte-ui-builder", "vesconte-ui-builder", "active"),
        ("vesconte-ui-critic", "vesconte-ui-critic", "active"),
        ("vesconte-ui-writer", "vesconte-ui-writer", "active"),
    ]
    skills = {skill.name: skill for skill in catalog.skills}
    assert catalog.descriptor.organization == "Vesconte-project"
    assert catalog.descriptor.organization_default_skill_ids == (
        "finance-production-release-channel",
    )
    assert catalog.descriptor.organization_only_skill_ids == (
        "finance-production-release-channel",
        "vesconte-ui-builder",
        "vesconte-ui-critic",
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
    ui_builder = skills["vesconte-ui-builder"].skill_text
    assert "Questions before words" in ui_builder
    assert "Removing a visual or control that carried information is a regression" in ui_builder
    assert "add a PromptPanel\n  variant" in ui_builder
    assert "static and fake, generated\n  client-side" in ui_builder
    assert "Budgets limit words, not information" in skills["vesconte-ui-writer"].skill_text
    ui_critic = skills["vesconte-ui-critic"].skill_text
    assert "**Information inventory**" in ui_critic
    assert "**Blank screen**" in ui_critic
    assert "**Locked previews carry no real data**" in ui_critic
    ui_calibration = (
        ROOT / "team-skills/skills/vesconte-ui-critic/references/calibration.md"
    ).read_text(encoding="utf-8")
    assert "**2026-12-01 · redesign round 2: watchlist and locked Picks** · rejected" in ui_calibration
    assert "nao basta simplesmente reduzirmos o texto" in ui_calibration
    dify = skills["dify-workflow-operations"]
    assert "Workspace-dependent" in dify.skill_text
    assert "trace-repair.md" in dify.skill_text
    assert "structured-output-and-effects.md" in dify.skill_text
    assert "unknown outcome" in dify.skill_text
    jira = skills["jira-data-center-operations"]
    assert "unknown outcome" in jira.skill_text
    assert "workflow-transitions.md" in jira.skill_text
