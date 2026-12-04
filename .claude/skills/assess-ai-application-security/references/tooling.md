# Optional automated tooling

Industry practice pairs manual review with automated SAST, secret, dependency (SCA), and infrastructure-as-code scanning. Use these tools to widen coverage and find leads; confirm each lead in source before it becomes a result. Manual review remains the primary method for authorization, business logic, and AI or agent controls, which scanners largely miss.

## Rules

- Check what is installed first: `command -v semgrep gitleaks trufflehog osv-scanner trivy checkov pip-audit` (PowerShell: `Get-Command <name>`). Do not install anything without the user's approval.
- Several tools download rules or vulnerability databases, or send package names and versions to an online service. Tell the user which tool will contact the network and what it sends, and get approval before running it. Prefer offline modes when available.
- Run scanners read-only against the target and write their output to the assessment output directory, never into the target's source tree.
- Always use redaction options for secret scanners. Never run secret verification modes, which test discovered credentials against live services.
- Command options change between versions. Check `<tool> --help` or `<tool> version` and adapt the commands below rather than guessing.
- Record tool name, version, ruleset, command, and date in the report's evidence index.

## Tools by purpose

| Purpose | Tool | Typical read-only command | Network |
| --- | --- | --- | --- |
| SAST | Semgrep CE | `semgrep scan --config p/owasp-top-ten --config p/secrets --metrics=off --json --output <out>/semgrep.json <target>` | Downloads registry rules unless a local rules directory is passed with `--config <path>` |
| Secrets (working tree) | Gitleaks | `gitleaks dir <target> --redact --report-format json --report-path <out>/gitleaks-dir.json` (older versions: `gitleaks detect --no-git --source <target> --redact ...`) | None |
| Secrets (git history) | Gitleaks | `gitleaks git <target> --redact --report-format json --report-path <out>/gitleaks-git.json` | None. Ask first: history scans can surface old personal data. |
| Secrets (alternative) | TruffleHog | `trufflehog filesystem <target> --no-verification --json > <out>/trufflehog.json` | None with `--no-verification`. Never omit that flag. |
| Dependencies (SCA) | OSV-Scanner | `osv-scanner scan source -r <target> --format json --output <out>/osv.json` | Sends package names and versions to osv.dev unless run with its offline database option |
| Dependencies (ecosystem) | pip-audit, `npm audit --json`, `dotnet list package --vulnerable`, `govulncheck ./...` | Run from the project directory, read-only | Online advisory lookups |
| IaC and containers | Checkov | `checkov -d <target> --output json --output-file-path <out>` | None by default; disable any platform upload |
| IaC, containers, SCA, secrets | Trivy | `trivy fs --scanners vuln,secret,misconfig --format json --output <out>/trivy.json <target>` | Downloads its vulnerability database |
| SBOM | Syft or Trivy | `syft dir:<target> -o cyclonedx-json > <out>/sbom.cdx.json` | None |

## Using results

1. De-duplicate across tools and group by root cause (CWE) and enforcement point.
2. Triage each lead by reading the code path (see [code-review-guide.md](code-review-guide.md)). Mark false positives with the reason.
3. Classify confirmed leads with the report schema. A vulnerable dependency is a control weakness unless reachability of the vulnerable function and impact in this application are shown.
4. Record tool coverage gaps: languages or frameworks a tool does not support, files excluded, and rules not run.
5. Optional: if the user wants results in code-scanning platforms, Semgrep, Trivy, Checkov, and Gitleaks can emit SARIF directly; pass their SARIF option when running them.
