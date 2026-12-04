# Standards and framework mapping

Use this when the user asks for framework coverage, when the report goes to auditors or a governance body, or to make sure the assessment does not miss a category that industry lists treat as critical. Mapping does not replace evidence: a category is covered only when a control was assessed for the paths in scope.

Editions below were current in December 2026. If the user names another edition, use it. If a list has been revised since, say which edition you mapped to and note that IDs may have changed.

## Contents

1. Framework editions and when to use them
2. Skill controls to OWASP Top 10:2025, ASVS 5.0, and CWE
3. AI and agent controls to LLM Top 10 2026 and Agentic Top 10 2026
4. MCP risks
5. MITRE ATLAS
6. Governance frameworks
7. Recording coverage

## 1. Framework editions and when to use them

| Framework | Edition | Use for |
| --- | --- | --- |
| OWASP Top 10 | 2025 (A01–A10) | Awareness-level coverage summary for any web application or service. Not a test checklist. |
| OWASP ASVS | 5.0.0 (May 2025), 17 chapters, levels L1–L3 | Requirement-level verification. Default to L2 for business applications with sensitive data; L3 for finance, health, critical infrastructure, or high-value admin systems; L1 as a minimum baseline. |
| OWASP API Security Top 10 | 2023 (API1–API10) | Any exposed or consumed API. Detailed in [api-security.md](api-security.md). |
| OWASP Top 10 for LLM Applications | 2026 (LLM01–LLM10) | Any model-backed feature. |
| OWASP Top 10 for Agentic Applications | 2026 (ASI01–ASI10) | Any application where a model plans, calls tools, delegates, keeps memory, or talks to other agents. |
| OWASP MCP Top 10 | Living document | MCP clients and servers. Take current IDs from the OWASP project page. |
| MITRE ATLAS | Monthly releases | Adversary technique language for AI threats, threat intelligence alignment, and red-team scoping. Record the release used. |
| CWE | Current list | Root-cause classification of every confirmed finding and control weakness. |
| CVSS | v4.0 | Base severity vector for conventional vulnerabilities, alongside the report's impact-based severity. |

### OWASP Top 10:2025

A01 Broken Access Control (now includes SSRF) · A02 Security Misconfiguration · A03 Software Supply Chain Failures · A04 Cryptographic Failures · A05 Injection · A06 Insecure Design · A07 Authentication Failures · A08 Software or Data Integrity Failures · A09 Security Logging and Alerting Failures · A10 Mishandling of Exceptional Conditions.

### ASVS 5.0 chapters

V1 Encoding and Sanitization · V2 Validation and Business Logic · V3 Web Frontend Security · V4 API and Web Service · V5 File Handling · V6 Authentication · V7 Session Management · V8 Authorization · V9 Self-contained Tokens · V10 OAuth and OIDC · V11 Cryptography · V12 Secure Communication · V13 Configuration · V14 Data Protection · V15 Secure Coding and Architecture · V16 Security Logging and Error Handling · V17 WebRTC.

When the user wants requirement-level ASVS coverage, ask for (or use, if present in the repository) the ASVS 5.0 CSV, and record each requirement ID as Pass, Fail, Gap, or N/A. Do not reconstruct requirement text from memory.

### OWASP Top 10 for LLM Applications 2026

LLM01 Prompt Injection · LLM02 Sensitive Information Disclosure · LLM03 Excessive Agency · LLM04 Supply Chain · LLM05 Data and Model Poisoning · LLM06 Unbounded Consumption · LLM07 Misinformation · LLM08 Hidden Context Exposure (formerly System Prompt Leakage) · LLM09 Vector and Embedding Weaknesses · LLM10 Improper Output Handling.

Confirm IDs against the official OWASP GenAI Security Project document before publishing a formal mapping.

### OWASP Top 10 for Agentic Applications 2026

ASI01 Agent Goal Hijack · ASI02 Tool Misuse and Exploitation · ASI03 Identity and Privilege Abuse · ASI04 Agentic Supply Chain Vulnerabilities · ASI05 Unexpected Code Execution · ASI06 Memory and Context Poisoning · ASI07 Insecure Inter-Agent Communication · ASI08 Cascading Failures · ASI09 Human-Agent Trust Exploitation · ASI10 Rogue Agents.

## 2. Skill controls to OWASP Top 10:2025, ASVS 5.0, and CWE

| Skill control | Top 10:2025 | ASVS 5.0 | Typical CWE |
| --- | --- | --- | --- |
| APP-01 Entry points and trust boundaries | A06 | V15, V4 | CWE-284 |
| APP-02 Authentication and session lifecycle | A07 | V6, V7, V9, V10 | CWE-287, CWE-307, CWE-384, CWE-613 |
| APP-03 Authorization and isolation | A01 | V8 | CWE-862, CWE-863, CWE-639 |
| APP-04 Safe input and output | A05 | V1, V2, V5 | CWE-89, CWE-79, CWE-78, CWE-22, CWE-502, CWE-611, CWE-1336, CWE-915 |
| APP-05 Browser and client boundaries | A01, A02 | V3 | CWE-352, CWE-1021, CWE-942 |
| APP-06 Data and secrets | A02, A04 | V13, V14 | CWE-200, CWE-312, CWE-798 |
| APP-07 Integrations and service identities | A01 (SSRF), A08 | V4, V12, V13 | CWE-918, CWE-345, CWE-295 |
| APP-08 Business workflow integrity | A06 | V2 | CWE-841, CWE-362 |
| APP-09 Logging, audit, and alerting | A09 | V16 | CWE-778, CWE-532, CWE-117 |
| APP-10 Dependencies, build, and deployment | A03, A08, A02 | V13, V15 | CWE-1104, CWE-1395, CWE-494, CWE-829 |
| APP-11 Availability and recovery | A06, A10 | V2 | CWE-400, CWE-770 |
| APP-12 Cryptography and secure communication | A04 | V11, V12 | CWE-327, CWE-330, CWE-916, CWE-321, CWE-319 |
| APP-13 Exceptional conditions and fail-safe behavior | A10 | V16 | CWE-754, CWE-755, CWE-636, CWE-209 |
| APP-14 Infrastructure, cloud, and container configuration | A02 | V13 | CWE-732, CWE-250 |

## 3. AI and agent controls to LLM Top 10 2026 and Agentic Top 10 2026

| Skill controls | LLM 2026 | Agentic 2026 | Typical CWE |
| --- | --- | --- | --- |
| ARC-02, PRM-01, PRM-03, RAG-03, MOD-02 | LLM01 | ASI01 | CWE-1427 |
| DAT-01..05, OUT-01, LOG-01, LOG-02, MEM-01 | LLM02 | — | CWE-200, CWE-359, CWE-532 |
| ACT-00..07, IAM-03 | LLM03 | ASI02, ASI03 | CWE-250, CWE-862 |
| SUP-01, SUP-02, SUP-05, MCP-01, MCP-02 | LLM04 | ASI04 | CWE-494, CWE-502, CWE-829 |
| RAG-02, MEM-02, EVAL-02 | LLM05 | ASI06 | CWE-345 |
| RES-01, ACT-07 | LLM06 | ASI08 (partial) | CWE-400, CWE-770 |
| OUT-03, MOD-06, RAG-05, AGT-03 | LLM07 | ASI09 | — |
| PRM-02, DAT-03 | LLM08 | — | CWE-200, CWE-798 |
| RAG-01, RAG-04 | LLM09 | ASI06 (partial) | CWE-639, CWE-863 |
| PRM-04, MOD-03, OUT-02 | LLM10 | ASI05 (partial) | CWE-1426, CWE-79, CWE-94 |
| SUP-03, OUT-02 (code paths) | LLM10 | ASI05 | CWE-94, CWE-95, CWE-78 |
| IAM-01, AGT-05, MCP-03 | LLM03 | ASI03 | CWE-287, CWE-441 |
| AGT-01 | — | ASI07 | CWE-287, CWE-345 |
| AGT-02, RES-02 | — | ASI08 | CWE-754 |
| AGT-04, RES-03 | — | ASI10 | CWE-778 |

## 4. MCP risks

Assess these themes for every MCP client or server in scope, then map to the current OWASP MCP Top 10 IDs from the project page:

- Tool poisoning and tool-description injection: tool names, descriptions, or schemas that carry instructions to the model.
- Rug pulls: server or tool definitions that change after the user or admin approved them (no pinning or change detection).
- Token passthrough and confused deputy: a server forwarding the client's token to downstream APIs, or acting with its own broad credentials on behalf of any caller.
- Weak authentication and authorization on remote servers, including OAuth audience and scope checks.
- Command or code execution in local servers that accept model-chosen arguments.
- Shadow MCP servers: unapproved servers configured in developer tools or production agents.
- Context over-sharing: servers receiving more conversation or data than the tool needs.
- Unsafe transport, missing input validation, and missing logging of tool calls.

Controls are in [control-catalog.md](control-catalog.md) section 14 (MCP-01 to MCP-05).

## 5. MITRE ATLAS

Use ATLAS to name adversary behavior in the threat register and to align with threat-intelligence and red-team teams. ATLAS now publishes monthly and tags techniques by platform, including agentic AI. Look up technique IDs in the current matrix rather than from memory, record the release (for example `v2026.09`), and map at tactic level when the user has not asked for technique detail.

## 6. Governance frameworks

Map only when the user asks; applicability and legal conclusions belong to the user's risk and compliance owners.

| Framework | Relevance to this assessment |
| --- | --- |
| NIST SP 800-218 (SSDF) and SP 800-218A (generative AI profile) | Secure development practices; the report's remediation and evidence sections support PW and RV practices. |
| NIST AI RMF 1.0 and NIST AI 600-1 (Generative AI profile) | Map findings to Govern, Map, Measure, Manage. Evaluation and monitoring gaps map to Measure and Manage. |
| NIST IR 8596 Cyber AI Profile (CSF 2.0 profile for AI) | Check its current status before citing; it was released as a preliminary draft in December 2025. |
| ISO/IEC 27001:2022 Annex A 8.25–8.29 | Secure development lifecycle, security requirements, secure coding, and security testing evidence. |
| ISO/IEC 42001 | AI management system controls for impact assessment, data, and lifecycle. |
| EU AI Act | For systems the compliance owner classifies as high-risk, robustness and cybersecurity duties apply; record evidence, not legal conclusions. |

## 7. Recording coverage

Put framework IDs in the test plan's `Framework Mapping` column (for example `A01:2025; ASVS V8; API1:2023; LLM03:2026; ASI02`) and the root cause in `CWE`. In the report's framework coverage table, list every category of each mapped framework with a status of Covered, Partially covered, Gap, or Not applicable, plus the basis and the linked test or finding IDs.
