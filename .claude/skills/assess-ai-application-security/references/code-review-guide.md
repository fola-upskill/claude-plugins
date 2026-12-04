# Source code review guide

Use this for the source-review part of workflow steps 3 and 4. The method is source-to-sink tracing: find where untrusted data enters, find where it can do harm, and check every path between them for the control that should stop it. Grep patterns below are starting points for leads; a match is never a finding until the path and the missing control are confirmed in code.

Use the Grep tool with the patterns below (they are ripgrep regular expressions). Limit by file type (`type: py`, `type: js`, and so on) and exclude vendored, generated, and test directories unless test evidence is what you need.

## Contents

1. Method
2. Untrusted sources
3. Sinks by class
4. Authorization review
5. Cryptography and secrets
6. Error handling and exceptional conditions
7. AI, agent, and MCP sinks
8. Supply chain and CI/CD files
9. Recording a code-review result

## 1. Method

1. List the languages and frameworks from manifests.
2. Find entry points and the middleware chain that runs before each handler (authentication, authorization, validation, CSRF, rate limiting). Note routes that skip it.
3. For each high-priority path from the trust-boundary map, follow the data from source to sink by reading the code, not only by pattern matching.
4. At each sink, identify the expected control (parameterization, encoding, allowlist, ownership check, sandbox) and confirm whether every path reaches it, including error, retry, async, and admin paths.
5. Look for the same sink class elsewhere: one confirmed pattern usually has siblings.

## 2. Untrusted sources

HTTP parameters, bodies, headers, cookies, path segments, uploaded files and their names, webhook payloads, queue messages, data read back from stores that users can write, third-party API responses, environment-controlled configuration in multi-tenant hosts, model output, retrieved documents, tool results, and messages from other agents.

## 3. Sinks by class

| Class | Expected control | Lead patterns (ripgrep) |
| --- | --- | --- |
| SQL / NoSQL injection | Parameterized queries; ORM without raw string building; operator allowlists for NoSQL | `execute\(.*(\+|%|f["'])`, `\.raw\(`, `query\(\s*[`"'].*\$\{`, `\$where`, `createQuery\(.*\+`, `FromSqlRaw\(`, `fmt\.Sprintf\(.*SELECT` |
| OS command injection | No shell; argument arrays; allowlisted commands | `subprocess\.(run|call|Popen)\(.*shell\s*=\s*True`, `os\.system\(`, `child_process\.exec\(`, `Runtime\.getRuntime\(\)\.exec`, `exec\.Command\("(sh|bash|cmd)"` |
| Code and template injection | No eval of untrusted data; sandboxed templates | `\beval\(`, `\bexec\(`, `new Function\(`, `render_template_string\(`, `Template\(.*request`, `vm\.runIn` |
| XSS and unsafe rendering | Context-aware encoding; sanitizer for rich text; CSP | `dangerouslySetInnerHTML`, `\.innerHTML\s*=`, `v-html`, `\|\s*safe\b`, `mark_safe\(`, `Html\.Raw\(`, `bypassSecurityTrust` |
| Path traversal and file handling | Canonicalize and check against a base directory; generated names; type and size checks | `open\(.*(request|params|filename)`, `path\.join\(.*req\.`, `send_file\(`, `res\.sendFile\(`, `\.\./`, `Path\.Combine\(.*Request` |
| SSRF and outbound destinations | Destination allowlist; block internal ranges and metadata endpoints; redirect control | `requests\.(get|post)\(.*(url|request)`, `fetch\(\s*(req|url|input)`, `axios\.(get|post)\(\s*(req|url)`, `http\.Get\(`, `WebClient|HttpClient.*Request` |
| Unsafe deserialization | Data-only formats; type allowlists | `pickle\.loads?\(`, `yaml\.(unsafe_)?load\(` (safe only with `SafeLoader`), `ObjectInputStream`, `BinaryFormatter`, `unserialize\(`, `Marshal\.load`, `TypeNameHandling\.(All|Auto)` |
| XXE | External entities disabled | `XMLInputFactory|DocumentBuilderFactory|SAXParserFactory`, `etree\.parse\(`, `resolve_entities\s*=\s*True`, `libxml_disable_entity_loader` |
| Mass assignment | Explicit field allowlists on binding | `\*\*request\.(json|data|form)`, `Object\.assign\(.*req\.body`, `\.update\(req\.body`, `permit!`, `\[Bind\]` absent on models |
| Open redirect | Allowlisted or relative targets only | `redirect\(.*(next|url|return)`, `res\.redirect\(\s*req\.` |
| Prototype pollution (JS) | Safe merge; `Object.create(null)`; key filtering | `__proto__`, `merge\(.*req\.body`, `lodash\.(merge|set|defaultsDeep)` |
| Regex DoS | Bounded input; safe regex engines | `new RegExp\(\s*req\.`, `re\.compile\(.*request` |

## 4. Authorization review

- Map every route to its authentication and authorization decision. Grep for route registrations (`@app\.(get|post|route)`, `router\.(get|post|put|delete)`, `@(Get|Post|Put|Delete)Mapping`, `\[Http(Get|Post)\]`, `HandleFunc\(`) and the decorators or middleware that guard them (`@login_required`, `@PreAuthorize`, `\[Authorize\]`, `requireAuth`, `isAuthenticated`).
- For each data access, check that the query is scoped by the verified owner or tenant from the session, not by an ID from the request alone (`findById\(.*req\.(params|query|body)`, `get_object_or_404\(.*pk=`).
- Check list, search, export, bulk, and nested-resource endpoints separately; they often miss the check present on the single-object route.
- Check role and feature checks happen server-side; client-side guards are not controls.
- Check background jobs and webhooks carry and re-check the subject and tenant.

## 5. Cryptography and secrets

| Check | Lead patterns |
| --- | --- |
| Weak or legacy algorithms | `\b(MD5|SHA1|DES|RC4|ECB)\b`, `createHash\(['"](md5|sha1)`, `Cipher\.getInstance\(".*ECB` |
| Password hashing | Expect Argon2id, scrypt, bcrypt, or PBKDF2 with current work factors. Leads: `hashlib\.(md5|sha1|sha256)\(.*password`, `password.*digest` |
| Insecure randomness for secrets or tokens | `Math\.random\(`, `random\.(random|randint|choice)\(.*(token|secret|otp)`, `new Random\(` |
| TLS verification disabled | `verify\s*=\s*False`, `rejectUnauthorized\s*:\s*false`, `InsecureSkipVerify:\s*true`, `ServerCertificateValidationCallback` |
| JWT handling | `alg.*none`, `verify\s*=\s*False`, `jwt\.decode\(.*options.*verify_signature.*False`, missing audience or issuer checks |
| Hard-coded secrets | `(api[_-]?key|secret|password|token)\s*[:=]\s*['"][^'"]{8,}`, `-----BEGIN (RSA |EC )?PRIVATE KEY-----`, `AKIA[0-9A-Z]{16}` |

Report hard-coded secrets by file, line, and type only, redacted. Check git history only with the user's approval and a secret scanner that redacts (see [tooling.md](tooling.md)).

## 6. Error handling and exceptional conditions

Look for fail-open logic (OWASP A10:2025): authorization or validation inside a `try` whose `except`/`catch` continues; default-allow branches; timeouts treated as success; partial transactions without rollback; stack traces or internal messages returned to clients (`traceback\.format_exc\(\)` in responses, `DEBUG\s*=\s*True`, `app\.run\(.*debug=True`, `UseDeveloperExceptionPage`); and broad catches that swallow security exceptions (`except\s*:`, `except Exception:\s*pass`, `catch\s*\(\w*\)\s*\{\s*\}`).

## 7. AI, agent, and MCP sinks

| Sink | Expected control | Lead patterns |
| --- | --- | --- |
| Model output executed or evaluated | Never execute free-form output; sandbox code tools with no secrets and restricted egress | `eval\(.*(completion|response|output|content)`, `exec\(.*(completion|output)`, `subprocess.*(completion|llm|model)` |
| Model output in queries or commands | Strict schema; parameterized query; allowlisted operations | `execute\(.*(completion|llm_output|response)`, `text_to_sql|nl2sql` |
| Model output rendered | Sanitized Markdown/HTML; link and image allowlists to block data exfiltration via URLs | `marked\(|markdown\(|ReactMarkdown|remark` near model responses; `allowDangerousHtml` |
| Unsafe model loading | safetensors or verified artifacts; no remote code | `torch\.load\(`, `pickle\.load\(`, `joblib\.load\(`, `trust_remote_code\s*=\s*True`, `from_pretrained\(.*revision` absent |
| Prompt assembly | Untrusted content delimited and labeled, never in system role | `system.*\+.*(user|input|doc|retriev)`, `role["']?\s*:\s*["']system["'].*\$\{` |
| Tool execution | Server-side authorization with the session subject; typed parameters; confirmation for material actions | Tool registries (`tools\s*=\s*\[`, `@tool`, `function_call`, `tool_calls`, `server\.tool\(`, `@mcp\.tool`) and their handlers |
| MCP servers and clients | Pinned servers; scoped credentials; no token passthrough; audience-checked OAuth | `@modelcontextprotocol`, `mcp\.server|FastMCP|McpServer`, `mcpServers`, `.mcp.json`, `Authorization.*forward|passthrough` |
| Agent delegation | Original subject and limits propagated; bounded steps and spend | `max_(iterations|steps|turns)`, `handoff|delegate|sub_?agent`, `recursion_limit` |

## 8. Supply chain and CI/CD files

Read CI workflow files (`.github/workflows/*.yml`, `.gitlab-ci.yml`, `azure-pipelines.yml`, `Jenkinsfile`) for: third-party actions not pinned to a commit SHA; `pull_request_target` or equivalent that checks out untrusted code with secrets; script injection from event fields into `run:` steps (`\$\{\{\s*github\.event\.(issue|pull_request|comment)`); over-broad `permissions:` or default write tokens; secrets exposed to forked builds; and artifact or cache poisoning paths. Check lockfiles exist and are used in builds, registries are pinned (dependency confusion), Dockerfiles pin base images by digest and do not run as root, and release artifacts are signed or carry provenance.

## 9. Recording a code-review result

For each lead, record one of: confirmed control weakness (path and missing control shown in code), confirmed finding (only with permitted verification and demonstrated impact), test gap (path could not be resolved statically), or no issue (control present on all paths; cite where). Include `file:line` for source, sink, and control, the CWE, and the framework IDs.
