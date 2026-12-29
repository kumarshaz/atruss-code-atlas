from __future__ import annotations

import json
import os
import re
import shlex
from pathlib import Path
from typing import Any

from src.analyzers.pipeline.parser import (
    discover_local_workflows,
    extract_triggers,
    parse_workflow_yaml,
)
from src.models.artifacts import AgenticFinding

_SKIP_DIRS = frozenset({
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    "exports",
    ".cache",
})

_AGENT_RULE_FILENAMES = frozenset({
    "AGENTS.md",
    "CLAUDE.md",
    "SKILL.md",
    ".cursorrules",
    ".windsurfrules",
    ".clinerules",
})

_MCP_CONFIG_FILENAMES = frozenset({
    ".mcp.json",
    "mcp.json",
    "claude_desktop_config.json",
})

_HIDDEN_UNICODE_RE = re.compile(
    r"[\u200B-\u200F\u202A-\u202E\u2066-\u2069\U000E0000-\U000E007F]"
)

_TOKEN_VALUE_PATTERNS = (
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{35}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
)

_SENSITIVE_ENV_TOKENS = (
    "SECRET",
    "TOKEN",
    "PASSWORD",
    "API_KEY",
    "PRIVATE_KEY",
    "ACCESS_KEY",
    "CREDENTIAL",
)

_PLACEHOLDER_MARKERS = (
    "example",
    "dummy",
    "placeholder",
    "changeme",
    "your_",
    "your-",
    "replace_me",
)

_DOCKER_VALUE_FLAGS = frozenset({
    "-e",
    "--env",
    "--env-file",
    "-v",
    "--volume",
    "--mount",
    "-p",
    "--publish",
    "--name",
    "--network",
    "-w",
    "--workdir",
    "-u",
    "--user",
    "--platform",
    "--entrypoint",
    "--label",
    "-l",
})

_DOCKER_SHA256_RE = re.compile(r"@sha256:[0-9a-fA-F]{64}$", re.IGNORECASE)
_AI_AGENT_TOKENS = (
    "claude-code-action",
    "anthropics/claude",
    "openai/codex",
    "copilot",
    "gemini-cli",
)
_UNTRUSTED_AI_TRIGGERS = frozenset({"pull_request_target", "issue_comment", "issues"})
_WRITE_SCOPES_AI = frozenset({"contents", "pull-requests"})
_SEMVER_LIKE_TAG_RE = re.compile(r"^[0-9]")


def _iter_candidate_files(repo_dir: Path) -> list[Path]:
    if not repo_dir.exists() or not repo_dir.is_dir():
        return []
    matched: list[Path] = []
    for root, dirnames, filenames in os.walk(repo_dir):
        dirnames[:] = sorted(d for d in dirnames if d not in _SKIP_DIRS)
        root_path = Path(root)
        for fname in sorted(filenames):
            matched.append(root_path / fname)
    return matched


def _is_agent_instruction_file(rel_posix: str) -> bool:
    name = Path(rel_posix).name
    if name in _AGENT_RULE_FILENAMES:
        return True
    parts = Path(rel_posix).parts
    if len(parts) >= 2 and parts[-2] == ".github" and name == "copilot-instructions.md":
        return True
    if ".cursor" in parts and "rules" in parts and name.endswith(".mdc"):
        cursor_idx = parts.index(".cursor")
        if cursor_idx + 1 < len(parts) and parts[cursor_idx + 1] == "rules":
            return True
    return False


def _is_mcp_config_file(rel_posix: str) -> bool:
    name = Path(rel_posix).name
    if name in _MCP_CONFIG_FILENAMES:
        return True
    parts = Path(rel_posix).parts
    return len(parts) >= 2 and parts[-2] in {".cursor", ".vscode"} and name == "mcp.json"


def _scan_hidden_unicode_rules(repo_dir: Path, files: list[Path]) -> list[AgenticFinding]:
    findings: list[AgenticFinding] = []
    for fpath in files:
        rel_posix = fpath.relative_to(repo_dir).as_posix()
        if not _is_agent_instruction_file(rel_posix):
            continue
        try:
            content = fpath.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for lineno, line in enumerate(content.splitlines(), start=1):
            hits = _HIDDEN_UNICODE_RE.findall(line)
            if not hits:
                continue
            codepoints = sorted({f"U+{ord(ch):04X}" for ch in hits})
            cp_summary = ", ".join(codepoints)
            findings.append(
                AgenticFinding(
                    rule_id="ATRUSS-AI-001",
                    type="HIDDEN_UNICODE_AGENT_RULE",
                    severity="CRITICAL",
                    message=(
                        f"Agent instruction file '{rel_posix}' contains {len(hits)} hidden "
                        f"Unicode/BiDi control character(s) ({cp_summary}) on line {lineno}."
                    ),
                    file_source=rel_posix,
                    start_line=lineno,
                    end_line=lineno,
                    remediation=(
                        "Remove invisible Unicode Tag, zero-width, and BiDi override characters "
                        "from agent instruction files and enforce ASCII/visible-UTF-8 checks in CI."
                    ),
                )
            )
    return findings


def _is_npm_package_pinned(pkg: str) -> bool:
    cleaned = pkg.strip()
    if not cleaned:
        return True
    # Scoped package: @scope/name@version
    at_idx = cleaned.find("@", 1) if cleaned.startswith("@") else cleaned.find("@")
    if at_idx == -1:
        return False
    version = cleaned[at_idx + 1 :].strip().lower()
    if not version or version in {"latest", "next", "canary", "beta", "alpha"}:
        return False
    return bool(_SEMVER_LIKE_TAG_RE.match(version))


def _is_uvx_package_pinned(pkg: str) -> bool:
    cleaned = pkg.strip()
    if not cleaned:
        return True
    if "==" in cleaned:
        _, ver = cleaned.split("==", 1)
        return bool(ver.strip())
    if "@" in cleaned:
        _, ref = cleaned.rsplit("@", 1)
        ref_low = ref.strip().lower()
        return bool(ref_low) and ref_low not in {"latest", "main", "master", "head"}
    return False


def _is_docker_image_pinned(image: str) -> bool:
    cleaned = image.strip()
    if not cleaned:
        return True
    if _DOCKER_SHA256_RE.search(cleaned):
        return True
    last_segment = cleaned.rsplit("/", 1)[-1]
    if ":" not in last_segment:
        return False
    tag = last_segment.rsplit(":", 1)[1].strip().lower()
    return bool(tag) and tag != "latest"


def _detect_unpinned_mcp_exec(server_cfg: dict[str, Any]) -> str | None:
    raw_cmd = str(server_cfg.get("command", "")).strip()
    if not raw_cmd:
        return None
    raw_args = server_cfg.get("args", [])
    args_list = (
        [str(a).strip() for a in raw_args if a is not None]
        if isinstance(raw_args, list)
        else []
    )

    if " " in raw_cmd and not args_list:
        try:
            tokens = shlex.split(raw_cmd)
        except ValueError:
            tokens = raw_cmd.split()
    else:
        tokens = [raw_cmd, *args_list]

    if not tokens:
        return None
    exe = Path(tokens[0]).name.lower()
    rest = tokens[1:]

    if exe in {"npx", "npx.cmd"}:
        skip_next = False
        for tok in rest:
            if skip_next:
                skip_next = False
                continue
            if tok in {"-p", "--package"}:
                skip_next = True
                continue
            if tok.startswith("-"):
                continue
            if not _is_npm_package_pinned(tok):
                return f"npx executes unpinned package '{tok}'"
            return None
        return None

    if exe == "uvx":
        for i, tok in enumerate(rest):
            if tok in {"--from", "--with"} and i + 1 < len(rest):
                pkg_tok = rest[i + 1]
                if not _is_uvx_package_pinned(pkg_tok):
                    return f"uvx executes unpinned package '{pkg_tok}'"
                return None
            if tok.startswith("-"):
                continue
            if not _is_uvx_package_pinned(tok):
                return f"uvx executes unpinned package '{tok}'"
            return None
        return None

    if exe == "docker" and rest and rest[0] == "run":
        skip_next = False
        for tok in rest[1:]:
            if skip_next:
                skip_next = False
                continue
            if tok in _DOCKER_VALUE_FLAGS:
                skip_next = True
                continue
            if tok.startswith("-"):
                continue
            if not _is_docker_image_pinned(tok):
                return f"docker run uses unpinned image '{tok}'"
            return None

    return None


def _is_literal_secret_env(env_key: str, env_val: Any) -> bool:
    if not isinstance(env_val, str):
        return False
    val = env_val.strip()
    if not val:
        return False
    if val.startswith(("${", "$", "env:")) or (val.startswith("<") and val.endswith(">")):
        return False
    low_val = val.lower()
    if any(marker in low_val for marker in _PLACEHOLDER_MARKERS):
        return False
    if any(pat.search(val) for pat in _TOKEN_VALUE_PATTERNS):
        return True
    key_upper = env_key.upper()
    return any(tok in key_upper for tok in _SENSITIVE_ENV_TOKENS) and len(val) >= 8


def _find_json_key_line(raw_text: str, key: str) -> int:
    needle = f'"{key}"'
    for lineno, line in enumerate(raw_text.splitlines(), start=1):
        if needle in line:
            return lineno
    return 1


def _scan_mcp_configs(repo_dir: Path, files: list[Path]) -> list[AgenticFinding]:
    findings: list[AgenticFinding] = []
    for fpath in files:
        rel_posix = fpath.relative_to(repo_dir).as_posix()
        if not _is_mcp_config_file(rel_posix):
            continue
        try:
            raw_text = fpath.read_text(encoding="utf-8", errors="replace")
            data = json.loads(raw_text)
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict):
            continue

        servers = data.get("mcpServers")
        if not isinstance(servers, dict):
            servers = data.get("servers")
        if not isinstance(servers, dict):
            continue

        for server_name in sorted(servers.keys(), key=str):
            server_cfg = servers[server_name]
            if not isinstance(server_cfg, dict):
                continue
            server_line = _find_json_key_line(raw_text, str(server_name))

            exec_issue = _detect_unpinned_mcp_exec(server_cfg)
            if exec_issue:
                findings.append(
                    AgenticFinding(
                        rule_id="ATRUSS-AI-002",
                        type="UNPINNED_OR_SECRET_MCP_CONFIG",
                        severity="HIGH",
                        message=(
                            f"MCP server '{server_name}' in '{rel_posix}' is unpinned "
                            f"({exec_issue})."
                        ),
                        file_source=rel_posix,
                        start_line=server_line,
                        end_line=server_line,
                        remediation=(
                            "Pin MCP server packages to explicit versions (e.g., pkg@1.2.3, "
                            "pkg==1.2.3) or immutable container digests (@sha256:...)."
                        ),
                    )
                )

            env_map = server_cfg.get("env")
            if isinstance(env_map, dict):
                for env_k in sorted(env_map.keys(), key=str):
                    if _is_literal_secret_env(str(env_k), env_map[env_k]):
                        env_line = _find_json_key_line(raw_text, str(env_k))
                        findings.append(
                            AgenticFinding(
                                rule_id="ATRUSS-AI-002",
                                type="UNPINNED_OR_SECRET_MCP_CONFIG",
                                severity="CRITICAL",
                                message=(
                                    f"MCP server '{server_name}' in '{rel_posix}' contains a "
                                    f"literal secret value for env key '{env_k}'."
                                ),
                                file_source=rel_posix,
                                start_line=env_line,
                                end_line=env_line,
                                remediation=(
                                    "Replace literal secrets in MCP configs with environment "
                                    "variable references (e.g., ${env:SECRET_NAME})."
                                ),
                            )
                        )
    return findings


def _has_ai_write_permissions(wf_perms: Any, job_perms: Any) -> bool:
    effective = job_perms if job_perms is not None else wf_perms
    if isinstance(effective, str) and effective.strip().lower() == "write-all":
        return True
    if isinstance(effective, dict):
        for scope in _WRITE_SCOPES_AI:
            if str(effective.get(scope, "")).strip().lower() == "write":
                return True
    return False


def _step_invokes_ai_agent(step: dict[str, Any]) -> str | None:
    haystack = f"{step.get('uses', '')} {step.get('run', '')}".lower()
    for token in _AI_AGENT_TOKENS:
        if token in haystack:
            return token
    return None


def _extract_workflow_sources(
    repo_dir: Path,
    pipelines: list[Any] | None,
) -> list[tuple[str, list[str], dict[str, Any], Any]]:
    """Return list of `(rel_path, triggers, jobs_dict, top_perms)` deduplicated by path."""
    sources: dict[str, tuple[str, list[str], dict[str, Any], Any]] = {}

    if pipelines:
        for idx, wf in enumerate(pipelines):
            if isinstance(wf, dict):
                wf_path = str(wf.get("path") or wf.get("id") or wf.get("name") or f"wf_{idx}")
                triggers = [str(t) for t in (wf.get("triggers") or extract_triggers(wf))]
                jobs = wf.get("jobs", {})
                top_perms = wf.get("permissions")
            else:
                wf_path = str(
                    getattr(wf, "path", None)
                    or getattr(wf, "id", None)
                    or getattr(wf, "name", None)
                    or f"wf_{idx}"
                )
                triggers = [str(t) for t in getattr(wf, "triggers", [])]
                jobs = getattr(wf, "jobs", {})
                top_perms = None
            if isinstance(jobs, dict) and jobs:
                sources[wf_path] = (wf_path, triggers, jobs, top_perms)

    for rel_id, content in discover_local_workflows(repo_dir):
        parsed = parse_workflow_yaml(content, file_path=rel_id)
        if not parsed:
            continue
        jobs = parsed.get("jobs", {})
        if not isinstance(jobs, dict):
            continue
        triggers = extract_triggers(parsed)
        top_perms = parsed.get("permissions")
        # Local raw YAML always retains top-level permissions accurately, so prefer it.
        sources[rel_id] = (rel_id, triggers, jobs, top_perms)

    return [sources[k] for k in sorted(sources.keys())]


def _scan_untrusted_ai_workflows(
    repo_dir: Path,
    pipelines: list[Any] | None,
) -> list[AgenticFinding]:
    findings: list[AgenticFinding] = []
    seen_jobs: set[tuple[str, str]] = set()

    for wf_path, triggers, jobs, top_perms in _extract_workflow_sources(repo_dir, pipelines):
        untrusted_hits = sorted(set(triggers) & _UNTRUSTED_AI_TRIGGERS)
        if not untrusted_hits:
            continue
        trigger_text = ", ".join(untrusted_hits)

        for job_id in sorted(jobs.keys(), key=str):
            jdata = jobs[job_id]
            if not isinstance(jdata, dict):
                continue
            dedup_key = (wf_path, str(job_id))
            if dedup_key in seen_jobs:
                continue
            if not _has_ai_write_permissions(top_perms, jdata.get("permissions")):
                continue
            steps = jdata.get("steps", [])
            if not isinstance(steps, list):
                continue
            matched_token: str | None = None
            for step in steps:
                if not isinstance(step, dict):
                    continue
                token = _step_invokes_ai_agent(step)
                if token:
                    matched_token = token
                    break
            if matched_token:
                seen_jobs.add(dedup_key)
                findings.append(
                    AgenticFinding(
                        rule_id="ATRUSS-AI-003",
                        type="UNTRUSTED_AI_CI_WORKFLOW",
                        severity="CRITICAL",
                        message=(
                            f"Workflow '{wf_path}' job '{job_id}' invokes AI agent "
                            f"'{matched_token}' on untrusted trigger(s) ({trigger_text}) with "
                            "write permissions (contents/pull-requests)."
                        ),
                        file_source=wf_path,
                        start_line=1,
                        end_line=1,
                        remediation=(
                            "Restrict AI agent workflows to trusted events or explicit "
                            "maintainer-approved labels, and drop token permissions to read-only "
                            "unless write access is strictly isolated."
                        ),
                    )
                )
    return findings


def scan_agentic_boundaries(
    repo_dir: Path,
    pipelines: list[Any] | None = None,
) -> list[AgenticFinding]:
    """
    Run Atruss's 3 lightweight, high-precision agentic boundary guardrails:
    - ATRUSS-AI-001 (`HIDDEN_UNICODE_AGENT_RULE`, CRITICAL)
    - ATRUSS-AI-002 (`UNPINNED_OR_SECRET_MCP_CONFIG`, HIGH/CRITICAL)
    - ATRUSS-AI-003 (`UNTRUSTED_AI_CI_WORKFLOW`, CRITICAL)
    """
    files = _iter_candidate_files(repo_dir)
    findings: list[AgenticFinding] = []
    findings.extend(_scan_hidden_unicode_rules(repo_dir, files))
    findings.extend(_scan_mcp_configs(repo_dir, files))
    findings.extend(_scan_untrusted_ai_workflows(repo_dir, pipelines))
    findings.sort(key=lambda f: (f.rule_id, f.file_source, f.start_line, f.message))
    return findings
