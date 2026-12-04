#!/usr/bin/env python3
"""Read-only heuristic discovery of AI application security surfaces.

The script prints file paths and matching line numbers, never matched source text.
It is a navigation helper, not a vulnerability scanner.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path


EXCLUDED_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".idea",
    ".vscode",
    ".venv",
    "venv",
    "env",
    "node_modules",
    "vendor",
    "dist",
    "build",
    "coverage",
    ".coverage",
    ".next",
    ".nuxt",
    ".turbo",
    "target",
    "bin",
    "obj",
    "__pycache__",
}

TEST_DIRS = {"test", "tests", "spec", "specs", "fixtures", "__fixtures__"}

TEXT_SUFFIXES = {
    ".py",
    ".pyi",
    ".js",
    ".jsx",
    ".mjs",
    ".cjs",
    ".ts",
    ".tsx",
    ".java",
    ".kt",
    ".kts",
    ".go",
    ".rs",
    ".cs",
    ".rb",
    ".php",
    ".scala",
    ".sh",
    ".ps1",
    ".sql",
    ".graphql",
    ".gql",
    ".yaml",
    ".yml",
    ".json",
    ".jsonc",
    ".toml",
    ".ini",
    ".cfg",
    ".conf",
    ".properties",
    ".xml",
    ".md",
    ".txt",
    ".tf",
    ".bicep",
    ".gradle",
    ".csproj",
    ".ipynb",
    ".vue",
    ".svelte",
    ".swift",
    ".dart",
    ".lua",
    ".prompt",
    ".j2",
    ".jinja",
}

MANIFEST_NAMES = {
    "package.json",
    "package-lock.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "pyproject.toml",
    "requirements.txt",
    "requirements-dev.txt",
    "poetry.lock",
    "pipfile",
    "pipfile.lock",
    "cargo.toml",
    "cargo.lock",
    "go.mod",
    "go.sum",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "gemfile",
    "composer.json",
    "dockerfile",
    "docker-compose.yml",
    "docker-compose.yaml",
    "uv.lock",
    "bun.lockb",
    "packages.lock.json",
    "directory.packages.props",
}

# MCP and agent-tool configuration files: listed so reviewers can check
# which servers are configured, pinned, and approved.
MCP_CONFIG_NAMES = {
    "mcp.json",
    ".mcp.json",
    "mcp_config.json",
    "claude_desktop_config.json",
    "mcp-servers.json",
}

SENSITIVE_BASENAMES = {
    ".env",
    ".env.local",
    ".env.development",
    ".env.production",
    ".env.test",
    "credentials",
    "credentials.json",
    "secrets.json",
    ".npmrc",
    ".pypirc",
    ".netrc",
    ".git-credentials",
    "id_rsa",
    "id_ecdsa",
    "id_ed25519",
}

SENSITIVE_SUFFIXES = {
    ".pem",
    ".key",
    ".p12",
    ".pfx",
    ".jks",
    ".keystore",
    ".tfstate",
    ".tfvars",
}

PATTERNS = {
    "model-clients": re.compile(
        r"openai|anthropic|bedrock|vertex[ _-]?ai|generativeai|azure[._ -]?ai|"
        r"huggingface|transformers|ollama|litellm|chatcompletion|responses[._ -]?api|"
        r"google[._ -]?genai|gemini|mistral|cohere|groq|vllm|bedrock[_ -]?runtime|"
        r"messages\.create|chat\.completions",
        re.IGNORECASE,
    ),
    "frameworks-agents": re.compile(
        r"langchain|llama[_ -]?index|semantic[_ -]?kernel|autogen|crewai|"
        r"agent[_ -]?(executor|workflow|graph)|function[_ -]?call|tool[_ -]?call|\bmcp\b|"
        r"langgraph|claude[_ -]?agent[_ -]?sdk|openai[_ -]?agents|pydantic[_ -]?ai|dspy|"
        r"google[._ -]?adk|smolagents|handoff|sub[_ -]?agent",
        re.IGNORECASE,
    ),
    "prompts-context": re.compile(
        r"system[_ -]?(prompt|message|instruction)|developer[_ -]?(message|instruction)|"
        r"prompt[_ -]?(template|builder)|chatprompttemplate|context[_ -]?(window|builder)|messages\s*[=:]",
        re.IGNORECASE,
    ),
    "retrieval-ingestion": re.compile(
        r"\brag\b|retriev|embedding|vector[_ -]?(store|search|database)|similarity[_ -]?search|"
        r"pinecone|weaviate|milvus|qdrant|chroma|pgvector|rerank|document[_ -]?loader|chunk",
        re.IGNORECASE,
    ),
    "authorization-tenancy": re.compile(
        r"authoriz|permission|\brbac\b|\babac\b|tenant[_ -]?id|account[_ -]?id|"
        r"owner[_ -]?id|user[_ -]?id|row[_ -]?level|policy[_ -]?check|approval",
        re.IGNORECASE,
    ),
    "tools-connectors": re.compile(
        r"tool[_ -]?(schema|registry|definition|executor)|connector|plugin|webhook|"
        r"function[_ -]?schema|allowed[_ -]?(tool|host|domain)|idempotency|confirmation",
        re.IGNORECASE,
    ),
    "memory-sessions": re.compile(
        r"chat[_ -]?history|conversation[_ -]?(history|memory)|memory[_ -]?(store|saver)|"
        r"checkpoint|thread[_ -]?id|session[_ -]?(store|memory)|long[_ -]?term[_ -]?memory",
        re.IGNORECASE,
    ),
    "logging-evaluation": re.compile(
        r"telemetry|observability|tracing|trace[_ -]?id|prompt[_ -]?log|retrieval[_ -]?trace|"
        r"langsmith|wandb|arize|promptflow|applicationinsights|evaluation|\bevals?\b|fine[_ -]?tun|dataset",
        re.IGNORECASE,
    ),
    "guardrails-policy": re.compile(
        r"moderation|guardrail|content[_ -]?filter|safety[_ -]?(filter|policy)|policy[_ -]?engine|"
        r"human[_ -]?(review|approval)|escalat|redact|data[_ -]?loss[_ -]?prevention|\bdlp\b",
        re.IGNORECASE,
    ),
    "mcp-agent-protocols": re.compile(
        r"modelcontextprotocol|fastmcp|mcpserver|mcp[_ .-]?server|mcpservers|stdio[_ -]?server|"
        r"streamable[_ -]?http|tools/(list|call)|\ba2a\b|agent[_ -]?card|agent2agent",
        re.IGNORECASE,
    ),
    "unsafe-execution-loading": re.compile(
        r"torch\.load\(|pickle\.loads?\(|joblib\.load\(|trust_remote_code|"
        r"\beval\(|\bexec\(|new\s+Function\(|shell\s*=\s*True|child_process|"
        r"code[_ -]?interpreter|sandbox",
        re.IGNORECASE,
    ),
    "output-rendering": re.compile(
        r"dangerouslysetinnerhtml|\binnerhtml\b|markdown[_ -]?(render|preview)|dompurify|"
        r"sanitize[_ -]?(html|markdown)|bleach|content[_ -]?security[_ -]?policy|code[_ -]?execution",
        re.IGNORECASE,
    ),
    "secrets-sensitive-data": re.compile(
        r"secret[_ -]?(manager|vault|name)|api[_ -]?key|access[_ -]?token|client[_ -]?secret|"
        r"personal[_ -]?data|sensitive[_ -]?data|\bpii\b|\bphi\b|retention|data[_ -]?residency",
        re.IGNORECASE,
    ),
    "resilience-cost": re.compile(
        r"rate[_ -]?limit|token[_ -]?(limit|budget)|max[_ -]?(tokens|steps|iterations)|"
        r"timeout|circuit[_ -]?breaker|retry|spend[_ -]?limit|cost[_ -]?(limit|budget)|concurrency",
        re.IGNORECASE,
    ),
}

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="Application repository root")
    parser.add_argument(
        "--max-files",
        type=int,
        default=5000,
        help="Maximum candidate text files to scan (default: 5000)",
    )
    parser.add_argument(
        "--max-bytes",
        type=int,
        default=2_000_000,
        help="Maximum bytes read from one file (default: 2000000)",
    )
    parser.add_argument(
        "--include-tests",
        action="store_true",
        help="Include test and fixture directories in pattern matches",
    )
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")
    return parser.parse_args()


def relative_posix(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def should_skip_dir(name: str, include_tests: bool) -> bool:
    lowered = name.lower()
    return lowered in EXCLUDED_DIRS or (not include_tests and lowered in TEST_DIRS)


def is_sensitive_path(path: Path) -> bool:
    lowered = path.name.lower()
    return (
        lowered in SENSITIVE_BASENAMES
        or path.suffix.lower() in SENSITIVE_SUFFIXES
        or (lowered.startswith(".env.") and not lowered.endswith(".example"))
    )


def is_text_candidate(path: Path) -> bool:
    lowered = path.name.lower()
    return (
        path.suffix.lower() in TEXT_SUFFIXES
        or lowered in MANIFEST_NAMES
        or lowered in MCP_CONFIG_NAMES
        or lowered.endswith(".env.example")
    )


def walk_files(root: Path, include_tests: bool):
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(
            d for d in dirs if not should_skip_dir(d, include_tests)
        )
        base = Path(current)
        for name in sorted(files):
            path = base / name
            if path.is_symlink():
                continue
            yield path


def scan_file(path: Path, max_bytes: int):
    size = path.stat().st_size
    if size > max_bytes:
        return None, "too-large"
    try:
        raw = path.read_bytes()
    except (OSError, PermissionError):
        return None, "unreadable"
    if b"\x00" in raw[:4096]:
        return None, "binary"
    text = raw.decode("utf-8", errors="replace")
    matches: dict[str, list[int]] = defaultdict(list)
    for line_number, line in enumerate(text.splitlines(), 1):
        for category, pattern in PATTERNS.items():
            if pattern.search(line):
                matches[category].append(line_number)
    return matches, None


def main() -> int:
    args = parse_args()
    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        print(f"error: not a directory: {root}", file=sys.stderr)
        return 2
    if args.max_files < 1 or args.max_bytes < 1:
        print("error: --max-files and --max-bytes must be positive", file=sys.stderr)
        return 2

    categories: dict[str, list[dict[str, object]]] = defaultdict(list)
    manifests: list[str] = []
    mcp_configs: list[str] = []
    sensitive_files_not_read: list[str] = []
    skipped = defaultdict(int)
    scanned_files = 0
    candidate_files = 0

    for path in walk_files(root, args.include_tests):
        rel = relative_posix(path, root)
        lowered = path.name.lower()
        if is_sensitive_path(path):
            sensitive_files_not_read.append(rel)
            continue
        if lowered in MANIFEST_NAMES:
            manifests.append(rel)
        if lowered in MCP_CONFIG_NAMES:
            mcp_configs.append(rel)
        if not is_text_candidate(path):
            continue
        candidate_files += 1
        if scanned_files >= args.max_files:
            skipped["file-limit"] += 1
            continue
        matches, reason = scan_file(path, args.max_bytes)
        if reason:
            skipped[reason] += 1
            continue
        scanned_files += 1
        for category, line_numbers in sorted(matches.items()):
            categories[category].append(
                {"path": rel, "lines": line_numbers[:100], "match_count": len(line_numbers)}
            )

    output = {
        "root": str(root),
        "summary": {
            "candidate_files": candidate_files,
            "scanned_files": scanned_files,
            "matched_categories": len(categories),
        },
        "categories": {key: value for key, value in sorted(categories.items())},
        "manifests": sorted(set(manifests)),
        "mcp_configs": sorted(set(mcp_configs)),
        "sensitive_files_not_read": sorted(set(sensitive_files_not_read)),
        "skipped": dict(sorted(skipped.items())),
        "notes": [
            "Heuristic discovery only; a missing match does not prove a control or feature is absent.",
            "Matched source text is intentionally omitted to reduce secret and sensitive-data exposure.",
            "Review authorization, data flow, runtime configuration, and observed behavior manually.",
        ],
    }
    json.dump(output, sys.stdout, indent=2 if args.pretty else None, sort_keys=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
