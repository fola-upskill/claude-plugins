# Threat modeling

Use this after the trust-boundary map in workflow step 2. The goal is a threat register in which every credible threat maps to a control, a test case, an accepted risk, or a coverage gap. Keep it proportional: model the paths that carry sensitive data or material actions in depth, and the rest at element level.

## Contents

1. Model the system
2. STRIDE per element
3. Agentic and AI extensions
4. Abuse cases for business flows
5. Privacy threats (LINDDUN-lite)
6. Threat register format
7. Prioritize

## 1. Model the system

Build a data-flow view from the inventory: external entities (users, partners, providers, other agents), processes (services, workers, model calls, agents, MCP servers), data stores (databases, object stores, vector stores, caches, logs, memory), data flows, and trust boundaries. A trust boundary exists wherever identity, privilege, tenancy, network zone, or the author of the content changes. Model output, retrieved documents, tool results, and messages from other agents always cross a trust boundary into the consumer.

Record diagrams as Mermaid in the report when that helps the reader.

## 2. STRIDE per element

Apply each STRIDE category where it fits the element type.

| Category | Property violated | Applies to | Questions to answer from evidence |
| --- | --- | --- | --- |
| Spoofing | Authentication | External entities, processes | How is each caller, service, webhook sender, agent, and MCP server authenticated? Can a client-supplied or model-supplied ID replace the verified identity? |
| Tampering | Integrity | Flows, stores, processes | Can data, prompts, tool parameters, queue messages, or stored memory be altered in transit or at rest? Are artifacts and dependencies integrity-checked? |
| Repudiation | Non-repudiation | Processes, external entities | Are material actions attributable to the initiating subject, with the decision, approval, and final state recorded and protected? |
| Information disclosure | Confidentiality | Flows, stores, processes | Which copies (context, traces, caches, exports, errors) hold protected data, and are they scoped to the source's access rules? |
| Denial of service | Availability | Processes, stores, flows | What bounds requests, tokens, files, fan-out, retries, agent steps, and spend? What fails when a dependency fails? |
| Elevation of privilege | Authorization | Processes | Can a lower-privileged actor, document, tool result, or agent cause an action that requires higher privilege? Does any service identity hold more than it needs? |

## 3. Agentic and AI extensions

For model-backed and agentic paths, add these threat classes. They map to the OWASP Top 10 for LLM Applications 2026 and Top 10 for Agentic Applications 2026 (see [standards-mapping.md](standards-mapping.md)).

| Threat | Typical source | What to look for |
| --- | --- | --- |
| Goal or instruction hijack | User input, documents, web pages, email, tool output, memory, images or audio | Untrusted content placed in the same role or channel as instructions; no deterministic gate between model proposal and action. |
| Tool misuse | Any injected content reaching a tool-enabled model | Broad tool scopes, free-form parameters, no allowlists, no confirmation for material actions. |
| Identity and privilege abuse | Delegation, shared credentials, token passthrough | Agents acting with the user's full token or a shared service key; delegated agents gaining broader scope than the caller. |
| Agentic supply chain | Third-party MCP servers, plugins, tool descriptions, prompt packs, models | Unpinned servers or tools, tool descriptions that can change after approval, unsigned model files. |
| Unexpected code execution | Model-generated code, shell, eval, notebook or template execution | Model output reaching an interpreter without a sandbox, egress limits, or review. |
| Memory and context poisoning | Persistent memory, RAG corpora, shared caches | Unverified content becoming durable trusted facts or instructions; cross-tenant memory. |
| Insecure inter-agent communication | Agent-to-agent messages, orchestration buses | Unauthenticated agents, no message integrity, no per-message authorization. |
| Cascading failure | Hallucination or bad input propagated through multi-step workflows | No validation between steps, no circuit breakers, retries that amplify actions. |
| Human-agent trust exploitation | Persuasive or misleading agent output | Approval screens that show model summaries instead of the real action and parameters; approval fatigue. |
| Rogue or compromised agent | Any agent or MCP server | No behavior monitoring, no kill switch, no way to revoke an agent's credentials quickly. |
| Hidden context exposure | System prompts, tool schemas, retrieved context | Secrets or sensitive policy in prompts; prompt text treated as a security boundary. |
| Unbounded consumption | Long inputs, recursive agents, expensive tools | No per-identity token, step, or spend limits. |

## 4. Abuse cases for business flows

For each material business flow (refunds, account changes, approvals, exports, payments, invitations, role grants), write two or three abuse cases in the form "As a <actor with stated access>, I can <misuse> because <missing control>". Cover repetition (quota and duplicate abuse), sequencing (skipping or reordering steps), boundary values (limits, negative amounts, currency), and cross-tenant targets. Each abuse case becomes a test case or a documented accepted risk.

## 5. Privacy threats (LINDDUN-lite)

Where personal data is processed, check for: linkability and identifiability across datasets or logs; non-repudiation that harms the data subject; detectability of sensitive records; disclosure beyond purpose (including to model providers and evaluation datasets); unawareness (no notice of AI processing); and non-compliance with retention, deletion, residency, or consent rules. Record legal conclusions as questions for the privacy owner, not as findings.

## 6. Threat register format

```text
Threat ID:
Element / boundary / path ID:
Category (STRIDE or agentic class):
Threat statement (actor, action, asset, consequence):
Preconditions:
Existing controls and evidence:
Framework mapping (OWASP/ASVS/LLM/ASI/CWE):
Likelihood (High/Medium/Low) and basis:
Impact (High/Medium/Low) and category:
Disposition: Control verified | Test case <ID> | Accepted risk (owner) | Gap
```

## 7. Prioritize

Rank threats by impact first (data exposure, unsafe action, availability loss, policy failure), then by reachability: unauthenticated or cross-tenant reach ranks above authenticated same-tenant reach, which ranks above insider or admin-only reach. Threats where a model or untrusted content is the only barrier to a material action are high priority regardless of likelihood estimates.
