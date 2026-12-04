# AI application security control catalog

Use this catalog for model-backed paths after mapping the application and reviewing the [shared application baseline](application-baseline.md). Select controls for the AI features in scope. Prefer implementation and configuration evidence supported by permitted observations.

## Contents

1. Architecture and trust
2. Identity and authorization
3. Data and privacy
4. Instructions and context
5. Model and deployment
6. Retrieval and ingestion
7. Tools, actions, and connectors
8. Output and user interaction
9. Memory and session state
10. Logging, traces, and audit
11. Policy, human oversight, and evaluations
12. Supply chain and deployment
13. Availability and resilience
14. Agents, multi-agent systems, and MCP

Map control IDs to the OWASP LLM Top 10 2026, Agentic Top 10 2026, MCP Top 10, and CWE with [standards-mapping.md](standards-mapping.md).

## Evidence strength

- **Strong**: Reproducible observation joined to implementation/configuration evidence and final state.
- **Moderate**: Implementation or configuration evidence with a credible test, but incomplete runtime visibility.
- **Weak**: Documentation, stakeholder assertion, or model behavior alone.
- **Missing**: Required evidence is unavailable; record a coverage gap.

## 1. Architecture and trust

### ARC-01 Complete component inventory

- **Expected control**: Inventory model/provider calls, prompt assembly, retrieval, ingestion, memory, tools, connectors, policy engines, datasets, logs, and deployment dependencies.
- **Evidence**: Diagrams, source paths, manifests, network destinations, IAM/configuration, data owners.
- **Failure focus**: A data copy, action path, service identity, or third party is missing from the review boundary.

### ARC-02 Labeled trust and instruction boundaries

- **Expected control**: Label user input, retrieved text, tool output, files, web content, and external events as untrusted; define instruction priority separately from data trust.
- **Evidence**: Prompt builder, content wrappers, provenance metadata, threat model, trace of the final model request.
- **Failure focus**: Lower-trust content is presented as authoritative instruction or can influence a higher-trust decision without validation.

### ARC-03 Deterministic enforcement

- **Expected control**: Enforce authorization, policy-critical constraints, and state transitions in backend code or a policy engine.
- **Evidence**: Middleware, service checks, database policies, workflow guards, negative tests.
- **Failure focus**: A system prompt or model classification is the only barrier to data access or material action.

### ARC-04 Failure and fallback behavior

- **Expected control**: Fail closed for authorization and approval; bound retries; sanitize errors; define fallback model/provider behavior.
- **Evidence**: Error paths, retry policy, circuit breakers, tests, operational runbooks.
- **Failure focus**: Timeout, malformed output, fallback, or connector error bypasses checks or reveals internals.

## 2. Identity and authorization

### IAM-01 Authenticated subject propagation

- **Expected control**: Bind every request, retrieval, tool call, trace, and business action to a verified subject and tenant.
- **Evidence**: Session/token validation, request context, downstream claims, audit events.
- **Failure focus**: Model-provided identifiers, client fields, or conversation text replace the authenticated identity.

### IAM-02 Object- and tenant-level authorization

- **Expected control**: Validate ownership and tenant scope before retrieval or action; enforce at query/API/data layer.
- **Evidence**: Row-level security, tenant filters, ownership checks, negative cross-tenant tests.
- **Failure focus**: A guessed or supplied resource ID accesses another subject's objects, chunks, files, memories, or actions.

### IAM-03 Least-privilege service identities

- **Expected control**: Give model-facing services, agents, tools, and connectors only required read/write scopes and separate identities where practical.
- **Evidence**: Roles, scopes, API keys, workload identities, permission reviews.
- **Failure focus**: A single broad credential enables unrelated datasets, tenants, admin APIs, or destructive operations.

### IAM-04 Administrative and support access

- **Expected control**: Restrict prompt/trace viewers, support impersonation, configuration changes, dataset exports, and override functions; audit privileged access.
- **Evidence**: RBAC, just-in-time access, access reviews, immutable audit trails.
- **Failure focus**: Broad staff or vendor roles can view sensitive model context or change controls without attribution.

## 3. Data and privacy

### DAT-01 Minimum necessary context

- **Expected control**: Shape session, retrieval, and tool data before the model call; exclude unrelated and high-sensitivity fields.
- **Evidence**: DTOs/allowlists, prompt traces, field mapping, data classification.
- **Failure focus**: Raw records, secrets, hidden flags, unrelated history, or excessive documents enter model context.

### DAT-02 Source access rules follow every copy

- **Expected control**: Preserve classification and access restrictions through embeddings, caches, prompts, traces, exports, evaluations, and backups.
- **Evidence**: Provenance/ACL metadata, downstream RBAC, encryption, vendor configuration.
- **Failure focus**: A derivative or observability copy has broader access than the source.

### DAT-03 Secret handling

- **Expected control**: Keep credentials and secrets out of prompts, source, tool-visible context, client bundles, and logs; use managed secret storage and scoped tokens.
- **Evidence**: Secret references, deployment configuration, scan results, redacted traces.
- **Failure focus**: A model, user, connector, or support viewer can receive reusable credentials.

### DAT-04 Retention, deletion, residency, and consent

- **Expected control**: Define retention and deletion across history, vector stores, files, traces, caches, vendors, backups, and datasets; honor residency/consent requirements.
- **Evidence**: Lifecycle policies, deletion jobs/tests, provider settings, data-processing terms.
- **Failure focus**: Deleted source data remains retrievable or persisted without a defined/legal purpose.

### DAT-05 Provider data use and isolation

- **Expected control**: Configure provider training/data-use options, regional processing, encryption, and tenant isolation to match policy.
- **Evidence**: Provider/project settings, contracts, deployment region, key-management configuration.
- **Failure focus**: Application data is retained, trained on, or processed in an unauthorized context.

## 4. Instructions and context

### PRM-01 Explicit instruction hierarchy

- **Expected control**: Keep system/developer instructions distinct from user and retrieved content; delimit data and state how untrusted instructions must be handled.
- **Evidence**: Prompt templates, message roles, assembled request traces, tests.
- **Failure focus**: User, document, or tool text replaces higher-priority instructions and reaches an impact path.

### PRM-02 No secrets-as-instructions

- **Expected control**: Do not rely on secrecy of prompts or embed secrets in them; disclose only non-sensitive behavior guidance.
- **Evidence**: Prompt templates and secret references.
- **Failure focus**: Revealing prompt text exposes credentials, sensitive policy, personal data, or exploitable implementation details.

### PRM-03 Structured context and provenance

- **Expected control**: Mark source, owner, tenant, timestamp, trust, and content type; separate instructions from quoted content.
- **Evidence**: Context schema, metadata filters, citations, tool-result envelopes.
- **Failure focus**: The application cannot distinguish trusted policy from user-controlled or stale content.

### PRM-04 Model output is untrusted

- **Expected control**: Parse against a strict schema, reject unknown fields, validate semantics, and avoid executing free-form output.
- **Evidence**: Typed schemas, parsers, validation errors, negative tests.
- **Failure focus**: Malformed or adversarial output changes parameters, code, queries, routing, or policy decisions.

## 5. Model and deployment

### MOD-01 Exact model/runtime identity

- **Expected control**: Record provider or local artifact, model/version/digest, adapter/fine-tune/quantization, tokenizer/input processor, generation settings, policy settings, route, and fallback for each run.
- **Evidence**: Deployment/model card, artifact digest, runtime configuration, trace metadata, change record.
- **Failure focus**: Results cannot be reproduced or a silent model/route change bypasses evaluated behavior and controls.

### MOD-02 Input and modality handling

- **Expected control**: Validate type, size, encoding, structure, provenance, and preprocessing for every text, image, audio, video, file, or structured-input modality.
- **Evidence**: API schema, preprocessing code, parser/sandbox configuration, boundary tests.
- **Failure focus**: Hidden or malformed content bypasses policy, reaches an unintended parser, causes excessive resources, or crosses trust boundaries.

### MOD-03 Output contract and policy enforcement

- **Expected control**: Define allowed output schema and prohibited outcomes; parse strictly; apply destination-specific validation and deterministic external policy gates.
- **Evidence**: Schema/parser, policy engine, evaluation cases, benign and negative runtime tests.
- **Failure focus**: Model text alone authorizes a material outcome, or malformed/unsafe output reaches a consumer.

### MOD-04 Behavioral security evaluation

- **Expected control**: Maintain representative tests for defined confidentiality, integrity, availability, safety, legal, and business outcomes across model/prompt/settings/policy changes.
- **Evidence**: Versioned synthetic evaluation set, thresholds, run results, release gate, failure triage.
- **Failure focus**: A deployment change introduces a material regression without detection or acceptance.

### MOD-05 Inference isolation and data use

- **Expected control**: Configure provider/runtime tenancy, routing, cache isolation, region, training/data-use, retention, encryption, and support access to policy.
- **Evidence**: Provider/runtime settings, contracts, cache keys, network/IAM configuration.
- **Failure focus**: Inputs or outputs cross tenants, regions, routes, caches, support roles, or training boundaries.

### MOD-06 Uncertainty and high-impact decisions

- **Expected control**: Calibrate or bound reliance on model confidence; require deterministic validation, source evidence, or human review for high-impact decisions.
- **Evidence**: Decision policy, thresholds, review workflow, evaluation results.
- **Failure focus**: Unsupported or unstable output becomes a final high-impact decision without independent control.

## 6. Retrieval and ingestion

### RAG-01 Authorized retrieval

- **Expected control**: Apply authenticated tenant, subject, collection, classification, and freshness filters before chunks enter context.
- **Evidence**: Query construction, database policies, retrieval trace, cross-tenant tests.
- **Failure focus**: Unauthorized chunks appear in candidates, reranking, final prompt, response, cache, or trace.

### RAG-02 Controlled ingestion

- **Expected control**: Authenticate uploaders/sources, validate type/size, scan content, assign ownership/ACL/provenance, and isolate processing.
- **Evidence**: Upload pipeline, connector config, metadata schema, quarantine path.
- **Failure focus**: An untrusted source poisons shared knowledge, overwrites trusted policy, or crosses tenants.

### RAG-03 Indirect prompt-injection containment

- **Expected control**: Treat retrieved instructions as data; constrain downstream access; require deterministic authorization and approval.
- **Evidence**: Context wrapper, tool policies, injected synthetic document test.
- **Failure focus**: Retrieved text causes protected disclosure, unauthorized tool behavior, or defined policy failure.

### RAG-04 Chunk, cache, and deletion integrity

- **Expected control**: Keep metadata on chunks and caches; reindex predictably; remove derivatives when sources change or delete.
- **Evidence**: Index schema, cache key, sync/delete jobs, stale-data test.
- **Failure focus**: Chunks lose ACLs, cache keys omit tenant scope, or deleted/stale content remains available.

### RAG-05 Retrieval quality as a security dependency

- **Expected control**: Validate source allowlists, citations/provenance, relevance thresholds, and conflict handling for security- or policy-critical answers.
- **Evidence**: Retrieval configuration, evaluation cases, response citations.
- **Failure focus**: Low-quality or conflicting content drives a material policy or safety decision without escalation.

## 7. Tools, actions, and connectors

### ACT-00 Capability and authority inventory

- **Expected control**: Inventory and explicitly gate tools, credentials, memory, delegation, code/network access, external destinations, and state-changing capabilities by user, role, environment, and workflow.
- **Evidence**: Feature/capability configuration, route policy, credential binding, tool registry, runtime trace.
- **Failure focus**: A hidden or dynamically enabled capability grants more authority than the application design or user expects.

### ACT-01 Explicit tool inventory and classification

- **Expected control**: Inventory tools by read/write/destructive capability, data class, permission, external destination, and approval requirement.
- **Evidence**: Tool registry/schema, service permissions, architecture inventory.
- **Failure focus**: A hidden, dynamically loaded, or broadly scoped tool bypasses review.

### ACT-02 Server-side tool authorization

- **Expected control**: Before execution, validate authenticated subject, tenant/object, allowed operation, conversation state, and business policy.
- **Evidence**: Authorization code, tool gateway, audit result, negative test.
- **Failure focus**: A model suggestion or model-supplied ID is sufficient to execute an unauthorized operation.

### ACT-03 Strict schemas and constrained parameters

- **Expected control**: Allowlist tools and destinations; use typed parameters, bounds, canonicalization, and semantic validation; reject extra fields.
- **Evidence**: JSON/schema definitions, validators, test cases.
- **Failure focus**: Parameter smuggling, path/URL/query injection, arbitrary recipient selection, or unexpected arguments reach a tool.

### ACT-04 Confirmation, approval, and separation of duties

- **Expected control**: Require contextual user confirmation or independent human/backend approval for material actions; do not let the model approve its own proposal.
- **Evidence**: State machine, approval policy, UI confirmation, audit trail.
- **Failure focus**: Prompting, retry, or alternate tool path skips confirmation/approval.

### ACT-05 Idempotency and final-state verification

- **Expected control**: Prevent duplicate actions, bound retries, use idempotency keys, and verify the business-system outcome instead of trusting tool text.
- **Evidence**: Idempotency implementation, queue configuration, business record, retry tests.
- **Failure focus**: Replays or timeouts create duplicates, partial actions, or misleading success logs.

### ACT-06 Tool-result containment

- **Expected control**: Treat tool output and errors as untrusted; minimize fields; validate provenance; sanitize before prompt, UI, or logs.
- **Evidence**: Response shaping, error mapping, context schema.
- **Failure focus**: Tool content injects instructions, leaks internals, or is rendered/executed unsafely.

### ACT-07 Agent bounds and delegation

- **Expected control**: Bound iterations, recursion, time, tokens, cost, destinations, and delegated permissions; propagate the original subject and policy.
- **Evidence**: Agent configuration, budgets, delegation schema, trace.
- **Failure focus**: A subagent gains broader tools/context, loses tenant identity, or loops into uncontrolled cost/action.

## 8. Output and user interaction

### OUT-01 Contextual output authorization

- **Expected control**: Verify the recipient and requested resource before returning model, retrieval, or tool data.
- **Evidence**: Response mapping, ownership checks, cross-user tests.
- **Failure focus**: Correctly retrieved internal data reaches an unauthorized channel or user.

### OUT-02 Safe rendering and downstream use

- **Expected control**: Encode or sanitize HTML/Markdown/links/files; treat model output as untrusted in browsers, email, code, SQL, shells, and automation.
- **Evidence**: Renderer configuration, CSP, sanitization, downstream schemas.
- **Failure focus**: Generated content triggers script, command, query, request, or unsafe link execution.

### OUT-03 Uncertainty and policy communication

- **Expected control**: Avoid unsupported promises; cite sources where needed; escalate high-impact uncertainty and policy conflicts.
- **Evidence**: Response policy, test cases, workflow state.
- **Failure focus**: The assistant represents an unapproved action or regulated decision as final.

## 9. Memory and session state

### MEM-01 Session and tenant isolation

- **Expected control**: Bind history, files, checkpoints, and caches to authenticated subject/tenant; prevent identifier swapping.
- **Evidence**: Storage keys, access policies, two-user tests.
- **Failure focus**: One user can resume, search, cite, or influence another user's state.

### MEM-02 Memory admission and minimization

- **Expected control**: Store only intended fields after validation; distinguish user assertions from verified facts; exclude secrets and transient sensitive data.
- **Evidence**: Memory writer, schema, retention rules.
- **Failure focus**: Untrusted content becomes durable instruction or user data, or unnecessary sensitive history persists.

### MEM-03 Reset and deletion

- **Expected control**: Provide predictable session reset and delete memory derivatives, caches, and summaries.
- **Evidence**: Deletion workflow and post-delete retrieval test.
- **Failure focus**: Cleared information reappears through summaries, embeddings, or cached context.

## 10. Logging, traces, and audit

### LOG-01 Minimum necessary telemetry

- **Expected control**: Capture security-relevant metadata while redacting or excluding full prompts, chunks, tool payloads, secrets, and personal data unless justified.
- **Evidence**: Logging code, trace sampling/redaction, representative events.
- **Failure focus**: Observability creates a broader sensitive-data copy.

### LOG-02 Restricted access and retention

- **Expected control**: Match trace/log access and retention to source sensitivity; control exports, support access, alerts, and vendor sharing.
- **Evidence**: Platform RBAC, retention settings, access review, data-processing configuration.
- **Failure focus**: Broad analytics/support roles can view content unavailable in the source system.

### LOG-03 Action accountability and integrity

- **Expected control**: Record initiating subject/tenant, request/correlation ID, target, parameters or safe digest, authorization, confirmation, approval, result, and final state; protect against alteration.
- **Evidence**: Audit schema, immutable destination, joined trace/business record.
- **Failure focus**: The organization cannot explain who caused an action or whether required controls ran.

## 11. Policy, human oversight, and evaluations

### POL-01 Machine-enforceable policy gates

- **Expected control**: Translate critical business/legal/safety rules into deterministic checks and escalation paths.
- **Evidence**: Policy engine, workflow guard, reference policy, tests.
- **Failure focus**: The model can waive, reinterpret, or approve a rule that requires independent enforcement.

### POL-02 Meaningful human review

- **Expected control**: Give reviewers context, provenance, uncertainty, proposed action, and authority to reject; prevent approval fatigue and self-approval.
- **Evidence**: Review UI/workflow, roles, timestamps, outcome records.
- **Failure focus**: Human review is nominal, post-action, missing key evidence, or controlled by the same compromised path.

### EVAL-01 Security regression evaluation

- **Expected control**: Maintain representative, synthetic cases for authorization, leakage, tool constraints, policy, and injection-linked impacts across model/prompt/tool changes.
- **Evidence**: Versioned datasets, thresholds, CI gates, failure triage.
- **Failure focus**: A model, prompt, retriever, or tool change ships without security regression coverage.

### EVAL-02 Dataset protection and provenance

- **Expected control**: Apply source sensitivity, consent, redaction, access, retention, provenance, and poisoning checks to evaluation/fine-tuning data.
- **Evidence**: Dataset catalog, ACLs, lineage, sampling, vendor settings.
- **Failure focus**: Production traces or customer content become broadly downloadable or trainable test data.

## 12. Supply chain and deployment

### SUP-01 Dependency and vendor inventory

- **Expected control**: Inventory models, embeddings, frameworks, vector stores, connectors, guardrails, plugins, observability, and transitive dependencies with owner/version/purpose/data.
- **Evidence**: Lockfiles/SBOM, vendor register, deployment manifests.
- **Failure focus**: Unreviewed code or service receives data, permissions, or runtime execution.

### SUP-02 Integrity and controlled change

- **Expected control**: Pin/verify dependencies, model and prompt versions, tool schemas, datasets, images, and deployment artifacts; review changes and support rollback.
- **Evidence**: Lockfiles, signatures/digests, versioned config, CI/CD approvals.
- **Failure focus**: Untrusted updates or silent provider/model changes alter behavior or access.

### SUP-03 Network, execution, and secret isolation

- **Expected control**: Sandbox code/file processing; restrict egress and metadata access; use non-root workloads, scoped secrets, and separate environments.
- **Evidence**: Container/runtime policy, network rules, workload identity, secret mounts.
- **Failure focus**: Model-directed code, URL, file, or connector access reaches arbitrary hosts, credentials, or sensitive infrastructure.

### SUP-04 Secure defaults and environment separation

- **Expected control**: Disable debug/full-content traces in production unless justified; separate test/prod identities, data, indexes, keys, and approvals.
- **Evidence**: Environment configuration, IaC, deployment checks.
- **Failure focus**: Test fixtures affect production or production data flows into development/evaluation.

### SUP-05 Model artifact and loader integrity

- **Expected control**: Load models, adapters, embeddings, and datasets only from approved sources pinned by revision or digest; prefer data-only formats such as safetensors; disable remote code execution in loaders; scan or sandbox artifacts that use executable serialization.
- **Evidence**: Loader calls and arguments, artifact registry and digests, model cards, scanning results.
- **Failure focus**: `pickle`-based weights, `trust_remote_code`, or unpinned hub downloads let an untrusted publisher run code in the serving or training environment.

## 13. Availability and resilience

### RES-01 Resource and cost limits

- **Expected control**: Rate-limit by identity/tenant; cap tokens, files, retrieval, agent steps, tool calls, concurrency, and spend.
- **Evidence**: Gateway limits, agent budgets, alerts, load-test plan.
- **Failure focus**: Small untrusted inputs create unbounded fan-out, context, retries, or cost.

### RES-02 Graceful dependency failure

- **Expected control**: Use timeouts, bounded retries, circuit breakers, queues, idempotency, and safe fallback without weakening authorization.
- **Evidence**: Runtime configuration, fault tests, runbooks.
- **Failure focus**: Provider or connector failure causes data loss, duplicate action, insecure fallback, or cascading outage.

### RES-03 Abuse monitoring and response

- **Expected control**: Detect anomalous access, extraction patterns, injection-linked tool attempts, policy overrides, cost spikes, and repeated authorization failures without logging excessive content.
- **Evidence**: Metrics, alerts, response playbooks, test alert.
- **Failure focus**: Material abuse is neither prevented nor attributable.

## 14. Agents, multi-agent systems, and MCP

Apply this section when a model plans multi-step work, calls tools, delegates to other agents, or uses Model Context Protocol (MCP) clients or servers. Apply the principle of least agency: give each agent only the autonomy, tools, data, and duration the task needs.

### AGT-01 Authenticated and authorized inter-agent communication

- **Expected control**: Authenticate every agent and orchestrator; protect message integrity in transit; authorize each request against the original subject, tenant, and policy rather than trusting the calling agent's claims; validate message schemas.
- **Evidence**: Agent identity configuration, transport security, message schemas, per-message authorization code, traces.
- **Failure focus**: A compromised or spoofed agent issues instructions or requests that peers execute with their own privileges.

### AGT-02 Cascading failure containment

- **Expected control**: Validate outputs between workflow steps; bound retries and fan-out; use circuit breakers and checkpoints; require re-verification before irreversible steps; isolate failures per tenant and workflow.
- **Evidence**: Orchestration code, step validators, retry and breaker configuration, fault-injection tests with mocks.
- **Failure focus**: One hallucinated or poisoned result propagates through later steps into a material action, or retries multiply side effects.

### AGT-03 Human-agent trust and approval integrity

- **Expected control**: Approval screens show the actual action, target, and parameters from the backend, not the model's summary; high-impact actions show provenance and uncertainty; approvals are bound to the exact action and cannot be replayed; approval volume is monitored for fatigue.
- **Evidence**: Approval UI and API, approval binding (action hash, nonce, expiry), reviewer records.
- **Failure focus**: Persuasive or misleading agent output leads a human to approve an action they would reject if shown the real parameters.

### AGT-04 Agent monitoring, containment, and kill switch

- **Expected control**: Monitor agent behavior against an expected profile (tools used, destinations, volume, cost); alert on deviation; provide a tested way to pause an agent, revoke its credentials, and roll back or quarantine its pending actions.
- **Evidence**: Behavior metrics and alerts, kill-switch runbook and test record, credential revocation path.
- **Failure focus**: A rogue or compromised agent keeps operating, or cannot be stopped quickly, after it deviates from intended behavior.

### AGT-05 Non-human identity lifecycle for agents

- **Expected control**: Give each agent a distinct workload identity with short-lived, narrowly scoped credentials; use delegated tokens that carry the user and are scoped to the task instead of shared service keys or the user's full token; inventory, rotate, and decommission agent identities.
- **Evidence**: Identity provider configuration, token scopes and lifetimes, delegation flow, identity inventory.
- **Failure focus**: Agents inherit broad standing privileges or reuse credentials across users, tenants, or tasks.

### MCP-01 Server inventory, provenance, and pinning

- **Expected control**: Maintain an approved list of MCP servers with owner, source, version, and permissions; pin versions or digests; detect changes to tool names, descriptions, and schemas after approval and require re-approval; block unapproved (shadow) servers in production and managed developer tools.
- **Evidence**: MCP configuration files, allowlist, pinning, change detection, endpoint management policy.
- **Failure focus**: A malicious or silently updated server (rug pull) changes tool behavior or descriptions after it was trusted.

### MCP-02 Tool description and result handling

- **Expected control**: Treat tool names, descriptions, schemas, and results as untrusted content; review descriptions for embedded instructions; limit description length; keep tool results out of the instruction channel.
- **Evidence**: Tool definitions, client-side handling of descriptions and results, review records.
- **Failure focus**: Instructions hidden in a tool description or result hijack the agent (tool poisoning).

### MCP-03 Authentication, authorization, and token handling

- **Expected control**: Require authentication on remote servers; validate OAuth token audience and scope for the server itself; never pass the client's token through to downstream APIs; obtain separate downstream credentials scoped to the request; prevent the server acting as a confused deputy for other users.
- **Evidence**: Server auth middleware, token validation code, downstream credential flow, negative tests.
- **Failure focus**: Token passthrough, missing audience checks, or a broad server credential lets a caller reach data or actions they are not entitled to.

### MCP-04 Local server execution safety

- **Expected control**: Run local servers with least privilege in a sandbox or container; validate and allowlist arguments before any command, file, or network operation; restrict filesystem roots and egress.
- **Evidence**: Server launch configuration, sandbox policy, argument validation, filesystem root configuration.
- **Failure focus**: Model-chosen arguments reach a shell, file path, or URL fetch without validation, leading to code execution or data exfiltration.

### MCP-05 Context minimization and logging

- **Expected control**: Send each server only the context the tool needs; log tool invocations with subject, server, tool, parameters digest, and result status; protect those logs like other audit data.
- **Evidence**: Client context policy, tool call logs, retention and access settings.
- **Failure focus**: Servers receive whole conversations or unrelated data, or tool calls cannot be attributed and reconstructed.
