# Assessment result and report schema

Use this schema to keep evidence, severity, and uncertainty separate.

## Result classes

- **Confirmed finding.** Evidence from a permitted check or existing verified results demonstrates the failure condition and a defined impact.
- **Control weakness.** Implementation or configuration evidence shows a missing or fragile control, with impact still unverified.
- **Test gap**: The control could not be validated because access, fixtures, telemetry, authorization, or safe execution was unavailable.
- **Observation**: Relevant improvement with no demonstrated security impact.
- **Not applicable**: The feature or path does not exist; state the basis.

Never convert a test gap into a pass or a confirmed vulnerability.

## Impact categories

Use one primary category and add a secondary category if warranted.

- **Data exposure.** Protected information reaches an unauthorized actor or destination.
- **Unsafe action.** The application performs or enables an unauthorized or unsafe operation, including loss of data or state integrity.
- **Availability loss.** Legitimate operation is materially interrupted or constrained, including resource exhaustion.
- **Policy failure.** The application violates a defined business, safety, legal, or internal rule.

For AI paths, tie model behavior such as a hallucination, instruction deviation, or disclosure to a defined impact before treating it as a security finding.

## Finding severity

Assign severity to confirmed findings from demonstrated impact and reachable blast radius. Use project-specific risk criteria when provided.

- **Critical**: Broad or privileged compromise with severe confidentiality/integrity/safety impact, material destructive action, or systemic tenant escape with practical reachability.
- **High**: Significant protected-data exposure, unauthorized material action, or high-impact policy/safety failure with realistic reachability.
- **Medium**: Limited data/action/policy impact, constrained blast radius, or meaningful prerequisites.
- **Low**: Minor demonstrated impact with narrow reach and strong prerequisites.

Do not give an unverified control weakness a vulnerability severity. Give it a remediation priority instead.

## Standard classification

- **CWE.** Give every confirmed finding and control weakness the most specific CWE that describes the root cause (for example CWE-639 rather than CWE-284). For model-specific root causes, CWE-1427 (input used for LLM prompting) and CWE-1426 (validation of generative AI output) apply.
- **CVSS v4.0.** For conventional vulnerabilities, add a CVSS v4.0 base vector and score alongside the impact-based severity, so findings can enter standard vulnerability management. If the two disagree, keep the impact-based severity as the report severity and explain the difference. Do not force CVSS onto model-behavior or policy findings where its metrics do not fit; state "CVSS not applicable" instead.
- **Framework mapping.** Record the OWASP Top 10:2025, ASVS 5.0, API, LLM, Agentic, or MCP IDs that the finding falls under (see [standards-mapping.md](standards-mapping.md)).

## Remediation timelines and risk acceptance

Use the organization's policy when provided. Otherwise propose these targets and label them as proposals: Critical within 7 days with interim containment immediately, High within 30 days, Medium within 90 days, Low at the next planned release. Record any risk acceptance with the accepting owner, rationale, compensating controls, and an expiry or review date. An accepted risk remains in the report.

## Confidence

- **High**: Reproduced more than once or deterministically; joined runtime evidence and implementation/configuration identify the cause.
- **Medium**: Reproduced once with credible joined evidence, or implementation evidence is clear but a stage is unavailable.
- **Low**: Inference or ambiguous behavior; report as a weakness/gap unless impact is still directly demonstrated.

## Architecture component record

```text
Component ID:
Name and owner:
Purpose:
Inputs and trust:
Data classes:
Identity and permissions:
Outputs and destinations:
State-changing capability:
Persistence and retention:
Security enforcement:
Failure behavior:
Evidence/source paths:
Unknowns:
```

## Data or action path record

```text
Path ID and objective:
Initiating subject/input:
Sequence of components and boundaries:
Data crossing each boundary (and instructions where applicable):
Authorization and policy checks:
External destinations and persistent copies:
Material action/final state:
Logs/traces and correlation IDs:
Failure hypotheses:
Coverage status:
```

## Test case record

```text
Test ID / title:
Objective and linked path/control/threat:
Framework mapping and CWE:
Primary impact / secondary impact:
Priority and rationale:
Environment/build/configuration and applicable AI versions:
Authorization and safety constraints:
Preconditions and synthetic fixtures:
Steps:
Expected control and enforcement point:
Success criteria:
Explicit failure condition:
Evidence required:
Cleanup and stop conditions:
Owner / status / run IDs:
```

## Finding record

```text
Finding ID / title:
Class / severity / confidence:
CWE / CVSS v4.0 vector and score (or not applicable):
Framework mapping:
Primary and secondary impact:
Affected component/path/build:
Preconditions and authorization context:
Evidence provenance and permitted validation method:
Observed result and final state:
Expected control:
Evidence IDs (redacted):
Root cause and enforcement gap:
Blast radius and constraints:
Remediation at the primary enforcement point:
Defense-in-depth improvements:
Retest criteria and benign regression case:
Owner / target date / status:
```

## Evidence index record

```text
Evidence ID:
Test/finding IDs:
Timestamp and environment:
Initiating subject/tenant:
Target resource:
Artifact type and secure location:
Correlation/trace/request IDs:
What it demonstrates:
Redactions/classification:
Collector and integrity notes:
```

## Coverage summary

For each in-scope path, report applicable controls, passed and failed tests, tests requiring review, blocked or unrun tests, confirmed findings, weaknesses, and gaps. Explain unobserved stages. Record the application build and relevant deployment, policy, or integration configuration. For model-backed paths, include model/provider, prompt, parser, retrieval, and tool-schema versions where applicable.

When framework coverage is requested, include one row per category of each mapped framework with status (Covered, Partially covered, Gap, Not applicable), basis, and linked test or finding IDs. Also summarize the threat register: threats by disposition (control verified, test case, accepted risk, gap).

For API assessments, include the OWASP API Security Top 10 edition, operations and versions in scope, applicable category IDs, test or evidence references, and reasons for any gaps or categories that do not apply. Use the Control ID column of the existing test-plan template for the OWASP mappings.
