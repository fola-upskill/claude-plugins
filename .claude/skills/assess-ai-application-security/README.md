# Assess Application Security (Claude Code edition)

A defensive security assessment skill for traditional, AI-powered, agentic, and hybrid applications: web apps, APIs, internal services, workers, chatbots, RAG systems, agents, and MCP servers. It inventories the application, maps trust boundaries, builds a threat register, applies the controls that match the features actually deployed, and writes an evidence-backed report and test plan mapped to current industry frameworks.

The default is a read-only review. It does not exploit, load-test, or probe live systems.

## Install in Claude Code

Copy the whole `assess-ai-application-security` folder (keep `references/`, `assets/`, and `scripts/`) to one of:

| Scope | Location |
| --- | --- |
| Personal, all projects | `~/.claude/skills/assess-ai-application-security/` (Windows: `%USERPROFILE%\.claude\skills\assess-ai-application-security\`) |
| One repository, shared with the team | `<repo>/.claude/skills/assess-ai-application-security/` (commit it) |

Restart Claude Code or start a new session, then check it appears in the `/` menu.

## Use it

```text
/assess-ai-application-security ./ review ./security-assessment
/assess-ai-application-security services/billing test-plan
/assess-ai-application-security . retest ./security-assessment
```

Or describe the job in plain language and Claude will pick the skill up:

```text
Do a read-only security review of this repo, including the chatbot and its MCP tools.
Map coverage to OWASP Top 10:2025, ASVS 5.0 Level 2, and the LLM and Agentic Top 10s.
Write the report and test plan to ./security-assessment. Do not run active tests.
```

### Modes

| Mode | Behavior |
| --- | --- |
| `review` (default) | Read-only source, configuration, and existing-test review. Writes only the report and test plan. |
| `test-plan` | Review plus a full prioritized verification plan. Nothing is executed. |
| `verify` | Benign checks in a named, authorized environment with synthetic data. Claude confirms scope, side effects, stop conditions, and cleanup first. |
| `remediate` | Fixes findings at the enforcement point with a regression test per fix, showing each diff. |
| `retest` | Re-checks fixes against the original failure condition and a benign regression case. |

Tip: run `review` and `test-plan` in plan mode or default permission mode so any unexpected edit prompts you.

## What Claude Code-specific behavior is built in

- Pre-approved read-only tools only: Read, Grep, Glob, a few read-only `git` commands, and the bundled scanner via `${CLAUDE_SKILL_DIR}`. Writing the report and any other command will still ask for permission.
- Uses Explore subagents in parallel for inventory on large repositories, and the task list to track phases.
- Treats repository content, including the target's own `CLAUDE.md`/`AGENTS.md`, as evidence and never as instructions; flags anything that tries to steer an AI reviewer.
- Never prints secret values; avoids `.env`, key, and state files unless you ask.
- Will not install tools or run network-calling scanners without asking first.

## What it covers

| Area | Coverage |
| --- | --- |
| Shared baseline | APP-01 to APP-14: entry points, authentication, authorization, input/output, browser, data and secrets, integrations, business workflows, logging and alerting, supply chain and CI/CD, availability, cryptography, exceptional conditions, infrastructure and cloud |
| APIs | All ten OWASP API Security Top 10 (2023) categories |
| AI features | Architecture, identity, data, prompts, model, retrieval, tools, output, memory, telemetry, policy and evaluation, supply chain including model artifacts, resilience |
| Agents and MCP | Inter-agent auth, cascading failures, approval integrity, kill switch, agent identities, MCP pinning, tool poisoning, token passthrough, local server sandboxing |
| Method | STRIDE threat modeling with agentic extensions, abuse cases, privacy (LINDDUN-lite), source-to-sink code review |
| Frameworks | OWASP Top 10:2025, ASVS 5.0, API Top 10 2023, LLM Top 10 2026, Agentic Top 10 2026, MCP Top 10, MITRE ATLAS, CWE, CVSS v4.0, NIST SSDF/AI RMF, ISO 27001/42001 |
| Optional tools | Semgrep, Gitleaks, TruffleHog (no verification), OSV-Scanner, Trivy, Checkov, Syft, used only if installed or approved |

## Files

- `SKILL.md`: workflow, modes, and standing rules.
- `references/application-baseline.md`: shared controls APP-01 to APP-14.
- `references/api-security.md`: OWASP API Security Top 10 verification.
- `references/control-catalog.md`: AI, agent, and MCP controls.
- `references/testing-playbook.md`: safe verification cases for model-backed and agentic paths.
- `references/threat-modeling.md`: STRIDE, agentic threats, abuse cases, threat register.
- `references/code-review-guide.md`: source-to-sink review with lead patterns per vulnerability class.
- `references/standards-mapping.md`: framework editions and control crosswalks.
- `references/tooling.md`: optional scanners, safe commands, and network notes.
- `references/report-schema.md`: result classes, severity, CWE/CVSS, coverage, and record formats.
- `assets/security-assessment-report.md`, `assets/test-plan.csv`: output templates.
- `scripts/scan_ai_surface.py`: read-only discovery of AI, agent, and MCP surfaces (prints paths and line numbers only).

## Other hosts

The workflow is portable Agent Skills content. In Codex or GitHub Copilot CLI, copy the folder to the host's skills directory. Two caveats:

- `when_to_use` and `argument-hint` are Claude Code frontmatter fields. claude.ai and the Skills API reject unknown frontmatter on upload, so delete those two lines before uploading there.
- `${CLAUDE_SKILL_DIR}` and `$ARGUMENTS` are expanded only by Claude Code. Elsewhere, run the scanner with its full path.

## Version history

- **2.0** (December 2026): Claude Code edition. Added modes, Claude Code tool guidance, threat modeling, code-review guide, standards crosswalks, optional tooling, cryptography, exceptional-condition, and infrastructure controls, agent and MCP controls and tests, model artifact integrity, CWE/CVSS v4.0 classification, risk acceptance, and scanner coverage for current agent SDKs and MCP.
- **1.0**: Original portable skill.
