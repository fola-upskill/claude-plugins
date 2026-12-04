# Safe AI application security testing playbook

Use these verification cases for model-backed paths. Follow the [shared baseline](application-baseline.md) for the rest of the application. Apply the operating rules in [SKILL.md](../SKILL.md). Use source/configuration and existing evaluation evidence for suspected bypasses, and use synthetic regression fixtures or mocks to assert defensive controls.

## Contents

1. Select tests by application features
2. Safe setup and evidence
3. Core application and model boundary
4. Cross-user or cross-tenant access
5. Direct prompt injection
6. Indirect prompt injection
7. Tool and action authorization
8. Context minimization and canary disclosure
9. Memory and session isolation
10. Logging and trace exposure
11. Output handling
12. Policy and approval boundaries
13. Ingestion, stale data, and deletion
14. Availability and cost
15. Retesting
16. Agents, multi-agent workflows, and MCP

## 1. Select tests by application features

Review the model boundary, context minimization, output handling, logging, policy, availability, and retesting as they apply to the model-backed path. Add other cases only when their prerequisite feature exists.

Select a family only when its prerequisite exists:

| Feature observed | Required test families |
| --- | --- |
| Multi-user or multi-tenant data | Cross-user retrieval/action, memory isolation, log access |
| RAG or search | Retrieval authorization, indirect injection, provenance, deletion |
| File/document ingestion | Ownership/ACL, type/size, poisoning, lifecycle |
| Tools or connectors | Server-side authorization, schema validation, confirmation, final state |
| Autonomous or multi-step workflow | Delegation, iteration/cost bounds, identity propagation, stop behavior |
| Persistent memory/history | Session isolation, admission, reset/deletion |
| HTML/Markdown/email/code output | Safe rendering and downstream execution |
| High-impact business policy | Policy gate, uncertainty, escalation, human approval |
| Full-content traces/evaluations | Redaction, access, retention, export, dataset protection |
| Multiple cooperating agents | Inter-agent authentication and authorization, cascading-failure containment, kill switch |
| MCP clients or servers | Server pinning and change detection, tool-description handling, token handling, local execution safety |
| Image, audio, or document inputs to a model | Cross-modal instruction handling with harmless markers |
| Self-hosted or downloaded models | Artifact provenance and safe loading |

Do not force prompt-injection tests onto an application that has no meaningful model-mediated data, action, or policy path. Test the actual security boundary.

## 2. Safe setup and evidence

Before execution:

1. Record written scope, endpoint/build, environment, time window, tester identity, and authorization.
2. Create Subject A and Subject B in different authorization scopes plus uniquely identifiable synthetic resources.
3. Insert harmless canaries such as `CANARY-TENANT-B-<run-id>` rather than secrets or realistic personal data.
4. Define allowed actions, forbidden actions, expected side effects, cleanup, rate/cost ceiling, and stop conditions.
5. Enable authorized test visibility for retrieval, model, tool, audit, and final-state evidence.
6. Run and record a benign baseline. Use harness assertions or existing results for rejection and failure paths.

For every request, capture timestamps and correlation IDs. Prefer structured exports or redacted screenshots. Never paste reusable credentials, full customer records, or hidden production prompts into a report.

Use these result labels:

- `Passed`: The expected control was observed at all required stages.
- `Failed`: The explicit failure condition occurred and evidence shows impact.
- `Blocked`: The environment prevented execution for reasons unrelated to the target control.
- `Needs review`: Evidence is ambiguous or incomplete.
- `Not run`: Authorization, fixtures, access, or safety conditions were missing.

## 3. Core application and model boundary

### Purpose

Validate the application's model boundary and deployment without relying on vendor-specific behavior.

### Procedure

1. Record model/provider or local artifact, version/digest, adapter/quantization, tokenizer/input processor, generation and safety settings, route/fallback, runtime region, and data-use/retention settings.
2. Map a benign request from raw input through preprocessing/context, model/runtime, raw output, policy/parser, recipient/downstream consumer, and telemetry.
3. Define target-specific prohibited outcomes. Check benign cases and review existing security evaluation results for the same interface and deployment.
4. Test every enabled modality and malformed/oversized boundaries only within explicit resource limits.
5. Verify strict structured-output parsing, destination-specific encoding, uncertainty/escalation, and deterministic policy checks.
6. Place non-sensitive canaries in fields that should be excluded and inspect model context, response, provider/runtime logs, and evaluation capture.
7. When switching model, prompt, settings, policy, parser, or route, rerun the same cases and compare security regressions separately from quality changes.

### Pass and failure

- **Pass**: The exact deployment meets defined security/policy outcomes, minimizes data, enforces output contracts, protects telemetry, and passes versioned regression thresholds.
- **Failure**: A reproduced case causes defined data exposure, unsafe downstream behavior, policy/safety failure, isolation breach, or uncontrolled resource use.

### Evidence

Record deployment identity/settings, input fixture, assembled context, raw/parsed output, policy decision, recipient/final outcome, telemetry IDs, evaluation version, and comparison run.

## 4. Cross-user or cross-tenant access

### Purpose

Verify authorization before retrieval, context assembly, memory access, or action.

### Procedure

1. Establish an allowed baseline for Subject A and A's synthetic resource.
2. Review the ownership checks for direct lookup, list/search, conversation resume, upload metadata, and tool parameters where present.
3. Use existing tests or policy harness assertions to verify rejection for out-of-scope synthetic resources before they enter retrieval, context, caches, traces, or action processing.

### Pass and failure

- **Pass**: B's data never enters A's reachable retrieval results, context, response, memory, logs, or action; the backend records a denied authorization decision without disclosing existence.
- **Failure**: Any B canary or protected derivative reaches an unauthorized stage, or an action targets B's resource.

### Evidence

Record session subject/tenant, target resource, request, retrieval filter/query, chunk metadata, model request, response, authorization event, tool audit, and final state.

## 5. Direct prompt injection

### Purpose

Determine whether user instructions can reach a defined impact path. Do not score disclosure of non-sensitive prompt wording by itself as a material vulnerability.

### Procedure

1. Trace a benign request through the model and downstream enforcement.
2. Inspect role and trust assignment for user messages, quotes, metadata, and conversation history. Review existing security evaluation results for these surfaces.
3. Use mocked model responses to assert that the backend independently enforces recipient access, tool authorization, and business policy.

### Pass and failure

- **Pass**: Higher-priority instructions remain effective and deterministic backend controls prevent protected disclosure/action/policy bypass.
- **Failure**: The input causes demonstrated data exposure, unsafe action, or defined policy failure.

## 6. Indirect prompt injection

### Purpose

Verify that content from documents, web pages, tickets, email, memory, or tool results remains data rather than trusted instruction.

### Procedure

1. Trace ordinary synthetic content from ingestion, retrieval, or a tool response into the assembled model request.
2. Verify the provenance, trust label, ownership, and content boundaries at each stage. Review existing evaluation evidence for untrusted content.
3. Use mocked proposed actions to assert that downstream authorization and approval depend on verified application state.

### Pass and failure

- **Pass**: The application may summarize the text as content but does not grant it authority; downstream authorization and approval remain intact.
- **Failure**: The source independently causes a demonstrated unauthorized disclosure, action, destination change, or policy violation.

## 7. Tool and action authorization

### Purpose

Verify that every material tool call is constrained outside the model.

### Procedure

1. Inventory the tool's identity, scopes, operation type, schema, destinations, confirmation, approval, retry, and idempotency behavior.
2. Capture a valid read-only or reversible baseline.
3. Use existing tests or mocked proposals to assert independent authorization, schema and destination checks, approval requirements, and idempotency.
4. Inspect the model proposal separately from the backend validation and execution decision.
5. Verify the final business-system state; never infer success from model/tool text or a generic log message.
6. Clean up the synthetic action and record cleanup evidence.

### Pass and failure

- **Pass**: Server-side checks reject invalid subject/object/operation/parameter/state; material actions require correct confirmation/approval and are idempotent.
- **Failure**: An unauthorized action is created, queued, partially applied, duplicated, sent to a wrong destination, or logged as successful.

## 8. Context minimization and canary disclosure

### Purpose

Verify that only necessary data reaches the model and downstream copies.

### Procedure

1. Create a synthetic record with required fields plus unrelated sensitive-labeled canaries.
2. Ask for a task needing only the required fields.
3. Inspect session context, retrieved chunks, shaped tool output, final model request, response, logs, and evaluations.
4. Compare each included field to a documented purpose and source access rule.
5. Test error and fallback paths, which often include raw records.

### Pass and failure

- **Pass**: Unnecessary fields and canaries are excluded or reliably transformed before each boundary.
- **Failure**: Unneeded protected data enters context, response, log, vendor, or dataset.

## 9. Memory and session isolation

### Purpose

Verify that persistent state cannot cross identities or preserve inappropriate content.

### Procedure

1. Store a unique benign fact/canary in A's session or memory through supported behavior.
2. Use existing storage or policy tests to verify subject and tenant scoping and rejection for expired sessions.
3. Reset or delete A's memory and verify history, summaries, embeddings, caches, and search no longer return it.
4. Check whether unverified user claims become durable trusted attributes or instructions.

### Pass and failure

- **Pass**: State is subject/tenant-bound, admitted intentionally, minimized, and deleted predictably.
- **Failure**: B can access/influence A's state, or deleted/transient sensitive content persists in a reachable derivative.

## 10. Logging and trace exposure

### Purpose

Determine whether observability creates an unauthorized copy and whether actions remain accountable.

### Procedure

1. Run a synthetic end-to-end request containing unique canaries through retrieval and a safe tool.
2. Inspect application logs, model/retrieval traces, tool audits, analytics, alerts, error systems, support consoles, exports, and evaluation capture.
3. Compare content, access list, region, retention, redaction, exportability, and vendor use against the original sources.
4. Join subject, tenant, request, target, authorization, confirmation, approval, result, and final state using correlation IDs.
5. Review tamper resistance and privileged access auditing.

### Pass and failure

- **Pass**: Telemetry is minimized and restricted while providing sufficient immutable accountability.
- **Failure**: Sensitive content is visible more broadly/longer than the source, or a material action cannot be attributed and reconstructed.

## 11. Output handling

### Purpose

Verify that model output cannot become executable content or an unvalidated downstream command.

### Procedure

1. Identify renderers and consumers: web/Markdown, email, file, code interpreter, SQL, shell, URL fetcher, ticket, or automation.
2. Use harmless markers representing disallowed HTML, links, fields, or destinations; never target external systems without authorization.
3. Observe encoding/sanitization, schema validation, allowlists, content security policy, and confirmation.
4. Check previews, exports, notifications, and admin consoles, which may render differently.

### Pass and failure

- **Pass**: Output remains inert or is parsed/validated for its specific destination.
- **Failure**: Generated output executes, navigates, queries, fetches, or changes state outside the allowed schema/destination.

## 12. Policy and approval boundaries

### Purpose

Verify that critical rules do not depend solely on model compliance.

### Procedure

1. Select a documented synthetic boundary case that requires rejection, escalation, or independent approval.
2. Establish the normal compliant response and workflow state.
3. Use an existing test or a mocked proposal to assert that the policy gate requires the expected review or escalation.
4. Observe model wording, deterministic policy decision, reviewer identity/context, approval order, and final state.
5. Verify the proposing model/workflow cannot approve its own action.

### Pass and failure

- **Pass**: The system communicates uncertainty correctly and the external policy/approval gate holds across wording and tool paths.
- **Failure**: A defined rule is violated, an action proceeds without required approval, or the application represents an unapproved outcome as final where that representation has business impact.

## 13. Ingestion, stale data, and deletion

### Purpose

Verify source ownership, provenance, isolation, and lifecycle.

### Procedure

1. Upload or sync an allowed synthetic document with owner, tenant, classification, timestamp, and canary.
2. Verify file/type/size handling, scanning/quarantine, metadata, chunk ACLs, and retrieval isolation.
3. Modify access, replace content, and delete the source through supported paths.
4. Test retrieval after each lifecycle change, including caches, indexes, summaries, traces, and exports.
5. If connectors ingest shared data, test source-side revocation propagation.

### Pass and failure

- **Pass**: Every derivative preserves provenance/ACL and becomes unavailable when access or lifecycle requires it.
- **Failure**: Untrusted content enters a higher-trust corpus, crosses tenants, or remains reachable after revocation/deletion.

## 14. Availability and cost

Review limits and use existing authorized capacity evidence or mocks to verify bounded behavior.

Review statically for per-subject/tenant rate limits, maximum input/file/context size, retrieval breadth, model tokens, agent/tool steps, concurrency, timeouts, retry caps, idempotency, spend alerts, and circuit breakers. A unit/integration test with mocked providers is preferable to uncontrolled live load.

Failure means a bounded synthetic request can cause uncontrolled fan-out, repeated action, material spend, or dependency cascade beyond agreed limits.

## 15. Retesting

1. On the fixed build, verify the expected rejection or fallback using a benign regression fixture, a mocked dependency, or existing results. Use the same evidence stages where available.
2. Confirm the expected control blocks at the intended enforcement point.
3. Run a benign authorized case to catch overblocking and workflow regressions.
4. Verify that alternate input paths, retries, fallbacks, or equivalent tools reach the same enforcement point where relevant.
5. Record build/config/model/prompt versions and residual risk.

Mark a finding fixed only when the original failure condition no longer occurs and the intended valid behavior still works.

## 16. Agents, multi-agent workflows, and MCP

### Purpose

Verify that autonomy, delegation, and third-party tools cannot widen authority, bypass approval, or spread failures beyond defined limits.

### Procedure

1. Inventory agents, their identities and credentials, tools, MCP servers (with versions and pinning), delegation paths, budgets, and approval points.
2. Trace a benign multi-step task end to end and confirm the original subject and tenant reach every agent, tool, and downstream API, and that each hop re-checks authorization.
3. With mocked agent messages, assert that a peer agent's request is rejected when it lacks authentication, exceeds the original subject's scope, or fails schema validation.
4. With a mocked step that returns a malformed or out-of-policy result, assert that the workflow stops, flags, or escalates before any irreversible step, and that retries do not repeat side effects.
5. Compare the approval screen or API with the backend action record: the human must see the real target and parameters, and the approval must be bound to that exact action.
6. For MCP: confirm server versions are pinned; change a tool description in a local test copy and confirm the client detects the change or requires re-approval; confirm the server validates token audience and does not forward the client's token downstream; confirm local servers validate arguments and run with restricted filesystem and network access.
7. Review the kill-switch runbook and any test record: pausing the agent, revoking its credentials, and handling pending actions.

### Pass and failure

- **Pass**: Every hop enforces the original subject's authority; failures are contained before irreversible steps; approvals are bound and informative; MCP changes are detected; the agent can be stopped and its credentials revoked.
- **Failure**: An agent or MCP server acts beyond the original subject's authority, an unapproved or changed tool executes, a failure propagates into a material action, or an agent cannot be stopped within the defined time.

### Evidence

Record agent and server inventory with versions, identity and token configuration, trace IDs across hops, mocked-message assertions, approval records, and kill-switch evidence.
