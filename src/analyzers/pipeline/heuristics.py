import os
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

import networkx as nx
import yaml

from src.analyzers.pipeline.parser import _extract_workflow_line_spans, extract_triggers

_DEFAULT_RULES_PATH = Path(__file__).resolve().parents[3] / "manifests" / "pipeline-rules.yaml"
_DEFAULT_FILE_SOURCE = ".github/workflows/workflow.yml"

_DEPLOY_KEYWORDS = ("deploy", "publish", "release", "cd", "rollout", "promote")
_TEST_KEYWORDS = ("test", "pytest", "jest", "vitest", "junit", "spec", "check", "verify", "e2e")
_INSTALL_CMD_PATTERNS = (
    r"\bpip\s+install\b",
    r"\buv\s+(pip|sync)\b",
    r"\bpoetry\s+install\b",
    r"\bnpm\s+(ci|install)\b",
    r"\byarn\s+install\b",
    r"\bpnpm\s+install\b",
    r"\bdotnet\s+(restore|build|test)\b",
    r"\bmvn\b",
    r"\bgradle\b",
    r"\./gradlew\b",
)
_CACHE_SETUP_ACTIONS = (
    "actions/cache",
    "actions/setup-node",
    "actions/setup-python",
    "actions/setup-java",
    "actions/setup-dotnet",
    "actions/setup-go",
)
_SECRET_PATTERNS = (
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"(?i)(password|secret|api_key|access_token)\s*[:=]\s*['\"]?[A-Za-z0-9+/=_-]{12,}"),
)
_DEPLOY_ACTION_PREFIXES = (
    "actions/deploy-pages",
    "azure/",
    "aws-actions/",
    "google-github-actions/deploy",
    "docker/build-push-action",
)
_SHA40_RE = re.compile(r"^[0-9a-fA-F]{40}$")
_DOCKER_SHA256_RE = re.compile(r"@sha256:[0-9a-fA-F]{64}$", re.IGNORECASE)
_LOCAL_USES_PREFIXES = ("./", ".\\", "$/.github/")
_PLACEHOLDER_TOKENS = ("example", "dummy", "placeholder", "changeme")
_HIGH_RISK_WRITE_SCOPES = frozenset({"contents", "actions", "packages", "security-events"})
_UNTRUSTED_SELF_HOSTED_TRIGGERS = frozenset(
    {"pull_request", "pull_request_target", "issue_comment"}
)
_UNTRUSTED_GHA_EXPR_RE = re.compile(
    r"\$\{\{[^}]*\b(?:"
    r"github\.event\.issue\b"
    r"|github\.event\.pull_request\b"
    r"|github\.event\.comment\b"
    r"|github\.event\.review(?:_comment)?\b"
    r"|github\.event\.discussion\b"
    r"|github\.event\.pages\b"
    r"|github\.event\.commits(?:\[[^\]]+\]|\.\d+)?\.message\b"
    r"|github\.event\.head_commit\b"
    r"|github\.event\.workflow_run\b"
    r"|github\.head_ref\b"
    r"|inputs\.[A-Za-z0-9_-]+"
    r")[^}]*\}\}",
    re.IGNORECASE,
)
_GITHUB_ENV_PATH_WRITE_RE = re.compile(
    r"(?:>>?|tee(?:\s+-a)?)\s*['\"]?\$\{?GITHUB_(?:ENV|PATH)\}?['\"]?",
    re.IGNORECASE,
)
_GITHUB_ENV_PATH_TOKEN_RE = re.compile(r"['\"]?\$\{?GITHUB_(?:ENV|PATH)\}?['\"]?", re.IGNORECASE)
_SHELL_INTERPOLATION_RE = re.compile(r"\$\{\{|\$\(|`")
_CLOUD_LOGIN_PREFIXES = ("aws-actions/", "azure/login", "google-github-actions/auth")
_STATIC_CLOUD_WITH_KEYS = frozenset(
    {"aws-access-key-id", "aws-secret-access-key", "creds", "credentials_json"}
)
_STATIC_CLOUD_SECRET_RE = re.compile(
    r"secrets\.(?:"
    r"AWS_ACCESS_KEY_ID|AWS_SECRET_ACCESS_KEY|AWS_SESSION_TOKEN"
    r"|AZURE_CREDENTIALS|AZURE_CLIENT_SECRET|ARM_CLIENT_SECRET"
    r"|GCP_SA_KEY|GCP_CREDENTIALS|GCP_SERVICE_ACCOUNT_KEY"
    r"|GOOGLE_CREDENTIALS|GOOGLE_APPLICATION_CREDENTIALS"
    r")\b",
    re.IGNORECASE,
)

_FALLBACK_RULES: tuple[dict[str, Any], ...] = (
    {
        "rule_id": "ATRUSS-PIPE-001",
        "type": "NO_TEST_GATE",
        "default_severity": "CRITICAL",
        "enabled": True,
        "remediation": "Add a 'needs:' dependency on a test job before deployment.",
    },
    {
        "rule_id": "ATRUSS-PIPE-002",
        "type": "NO_CACHE",
        "default_severity": "MEDIUM",
        "enabled": True,
        "remediation": "Enable setup-* caching or add an explicit actions/cache step.",
    },
    {
        "rule_id": "ATRUSS-PIPE-003",
        "type": "NO_ARTIFACT_HANDOFF",
        "default_severity": "MEDIUM",
        "enabled": True,
        "remediation": "Publish immutable artifacts with actions/upload-artifact before deploy.",
    },
    {
        "rule_id": "ATRUSS-PIPE-004",
        "type": "HARDCODED_SECRET",
        "default_severity": "CRITICAL",
        "enabled": True,
        "remediation": "Use GitHub Secrets or OIDC federation instead of literal credentials.",
    },
    {
        "rule_id": "ATRUSS-PIPE-005",
        "type": "SEQUENTIAL_ONLY",
        "default_severity": "LOW",
        "enabled": True,
        "remediation": "Parallelize independent lint, test, and scan jobs.",
    },
    {
        "rule_id": "ATRUSS-PIPE-006",
        "type": "UNFILTERED_MAIN_PUSH",
        "default_severity": "HIGH",
        "enabled": True,
        "remediation": "Restrict push triggers with explicit 'branches:' or 'tags:' filters.",
    },
    {
        "rule_id": "ATRUSS-PIPE-007",
        "type": "UNLABELED_SELF_HOSTED",
        "default_severity": "MEDIUM",
        "enabled": True,
        "remediation": "Add capability labels to 'self-hosted' runner targets.",
    },
    {
        "rule_id": "ATRUSS-PIPE-008",
        "type": "UNPINNED_ACTION",
        "default_severity": "HIGH",
        "enabled": True,
        "trusted_action_owners": ["actions"],
        "remediation": "Pin third-party actions to a full 40-character commit SHA.",
    },
    {
        "rule_id": "ATRUSS-PIPE-009",
        "type": "TEMPLATE_INJECTION",
        "default_severity": "CRITICAL",
        "enabled": True,
        "remediation": (
            "Pass untrusted context through step 'env:' and sanitize $GITHUB_ENV/$GITHUB_PATH."
        ),
    },
    {
        "rule_id": "ATRUSS-PIPE-010",
        "type": "PWN_REQUEST_RISK",
        "default_severity": "CRITICAL",
        "enabled": True,
        "remediation": "Do not check out untrusted PR head refs under pull_request_target.",
    },
    {
        "rule_id": "ATRUSS-PIPE-011",
        "type": "EXCESSIVE_PERMISSIONS",
        "default_severity": "HIGH",
        "enabled": True,
        "remediation": "Declare least-privilege 'permissions:' (e.g., contents: read).",
    },
    {
        "rule_id": "ATRUSS-PIPE-012",
        "type": "NO_TIMEOUT",
        "default_severity": "LOW",
        "enabled": True,
        "remediation": "Set explicit 'timeout-minutes:' on every job.",
    },
    {
        "rule_id": "ATRUSS-PIPE-013",
        "type": "ARTIFACT_CREDENTIAL_PERSISTENCE",
        "default_severity": "MEDIUM",
        "enabled": True,
        "remediation": "Set 'with: persist-credentials: false' on actions/checkout.",
    },
    {
        "rule_id": "ATRUSS-PIPE-014",
        "type": "STATIC_CLOUD_CREDENTIALS",
        "default_severity": "HIGH",
        "enabled": True,
        "remediation": "Use OIDC federation with 'permissions: id-token: write'.",
    },
    {
        "rule_id": "ATRUSS-PIPE-015",
        "type": "WORKFLOW_RUN_ARTIFACT_TRUST",
        "default_severity": "CRITICAL",
        "enabled": True,
        "remediation": (
            "Do not execute downloaded workflow_run artifacts with write permissions; "
            "verify provenance and drop to read-only permissions."
        ),
    },
    {
        "rule_id": "ATRUSS-PIPE-016",
        "type": "SECRETS_INHERIT_EXPOSURE",
        "default_severity": "HIGH",
        "enabled": True,
        "remediation": (
            "Replace 'secrets: inherit' with explicit named secret mappings on external "
            "reusable workflow calls."
        ),
    },
    {
        "rule_id": "ATRUSS-PIPE-017",
        "type": "SELF_HOSTED_UNTRUSTED_TRIGGER",
        "default_severity": "CRITICAL",
        "enabled": True,
        "remediation": (
            "Use ephemeral GitHub-hosted runners for pull_request, pull_request_target, "
            "or issue_comment triggers."
        ),
    },
    {
        "rule_id": "ATRUSS-PIPE-018",
        "type": "COMPOSITE_ACTION_UNPINNED_OR_INJECTION",
        "default_severity": "HIGH",
        "enabled": True,
        "remediation": (
            "Pin third-party actions and docker:// images to immutable SHAs/digests and "
            "pass inputs through step 'env:' variables in composite actions."
        ),
    },
)


@lru_cache(maxsize=8)
def _load_rules_cached(resolved_path: str, mtime_ns: int) -> dict[str, Any]:
    with open(resolved_path, encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    return data if isinstance(data, dict) else {}


def load_pipeline_rules(policy_path: Path | str | None = None) -> dict[str, Any]:
    """Load externalized Policy-as-Code pipeline rules from `manifests/pipeline-rules.yaml`."""
    env_override = os.getenv("ATRUSS_PIPELINE_RULES")
    target = Path(policy_path or env_override or _DEFAULT_RULES_PATH).resolve()
    if not target.exists():
        raise FileNotFoundError(f"Pipeline rules manifest not found at: {target}")
    stat = target.stat()
    return _load_rules_cached(str(target), stat.st_mtime_ns)


def _resolve_rule_registry(
    policy: dict[str, Any],
) -> tuple[dict[str, dict[str, Any]], set[str]]:
    rules_list = policy.get("rules")
    explicit_empty = isinstance(rules_list, list) and len(rules_list) == 0

    registry: dict[str, dict[str, Any]] = {}
    if not explicit_empty:
        for base in _FALLBACK_RULES:
            registry[base["type"]] = dict(base)

    if isinstance(rules_list, list):
        for entry in rules_list:
            if not isinstance(entry, dict):
                continue
            rule_type = str(entry.get("type", "")).strip()
            if not rule_type:
                continue
            merged = dict(registry.get(rule_type, {}))
            merged.update(entry)
            registry[rule_type] = merged

    top_owners = policy.get("trusted_action_owners")
    pipe_008 = registry.get("UNPINNED_ACTION", {})
    rule_owners = pipe_008.get("trusted_action_owners")

    if isinstance(rule_owners, list) and rule_owners != ["actions"]:
        chosen_owners = rule_owners
    elif isinstance(top_owners, list):
        chosen_owners = top_owners
    elif isinstance(rule_owners, list):
        chosen_owners = rule_owners
    else:
        chosen_owners = ["actions"]

    trusted_owners = {str(owner).strip().lower() for owner in chosen_owners if str(owner).strip()}
    return registry, trusted_owners


def _is_deploy_job(job_id: str, job_data: dict[str, Any]) -> bool:
    label = f"{job_id} {job_data.get('name', '')}".lower()
    if any(kw in label for kw in _DEPLOY_KEYWORDS):
        return True
    if job_data.get("environment"):
        return True
    for step in job_data.get("steps", []) if isinstance(job_data.get("steps"), list) else []:
        if not isinstance(step, dict):
            continue
        uses = str(step.get("uses", "")).lower()
        if any(prefix in uses for prefix in _DEPLOY_ACTION_PREFIXES):
            return True
    return False


def _is_test_job(job_id: str, job_data: dict[str, Any]) -> bool:
    label = f"{job_id} {job_data.get('name', '')}".lower()
    if any(kw in label for kw in _TEST_KEYWORDS):
        return True
    for step in job_data.get("steps", []) if isinstance(job_data.get("steps"), list) else []:
        if not isinstance(step, dict):
            continue
        run_cmd = str(step.get("run", "")).lower()
        test_cmds = (
            "pytest",
            "npm test",
            "dotnet test",
            "mvn test",
            "gradle test",
            "jest",
            "vitest",
        )
        if any(kw in run_cmd for kw in test_cmds):
            return True
    return False


def find_untested_deployments(G: nx.DiGraph) -> list[str]:
    """Flags deployment jobs that don't depend on an upstream test/build job."""
    findings: list[str] = []
    for node in G.nodes:
        node_data = dict(G.nodes[node])
        if _is_deploy_job(str(node), node_data):
            ancestors = nx.ancestors(G, node) if node in G else set()
            if not ancestors:
                findings.append(
                    f"CRITICAL: Job '{node}' performs deployment without upstream "
                    "test gates ('needs:' block is empty)."
                )
            else:
                has_test_ancestor = any(
                    _is_test_job(str(anc), dict(G.nodes[anc])) for anc in ancestors
                )
                if not has_test_ancestor and not _is_test_job(str(node), node_data):
                    findings.append(
                        f"HIGH: Job '{node}' performs deployment without an upstream "
                        "test job in its 'needs:' chain."
                    )
    return findings


def find_missing_caches(workflow_data: dict[str, Any]) -> list[str]:
    """Flags workflows that install/build dependencies without dependency caching."""
    findings: list[str] = []
    has_install_step = False
    has_cache = False

    jobs = workflow_data.get("jobs", {})
    if not isinstance(jobs, dict):
        return findings

    for _job_id, job in jobs.items():
        if not isinstance(job, dict):
            continue
        steps = job.get("steps", [])
        if not isinstance(steps, list):
            continue
        for step in steps:
            if not isinstance(step, dict):
                continue
            uses = str(step.get("uses", ""))
            with_cfg = step.get("with", {}) if isinstance(step.get("with"), dict) else {}
            if "actions/cache" in uses:
                has_cache = True
            if any(act in uses for act in _CACHE_SETUP_ACTIONS) and with_cfg.get("cache"):
                has_cache = True
            run_cmd = str(step.get("run", ""))
            if run_cmd and any(re.search(pat, run_cmd) for pat in _INSTALL_CMD_PATTERNS):
                has_install_step = True

    if has_install_step and not has_cache:
        findings.append(
            "MEDIUM: Workflow installs dependencies without 'actions/cache' "
            "or setup action caching."
        )

    return findings


def _find_first_install_line_keys(workflow_data: dict[str, Any]) -> tuple[str, ...]:
    jobs = workflow_data.get("jobs", {})
    if not isinstance(jobs, dict):
        return ("top:jobs",)
    for jid, job in jobs.items():
        if not isinstance(job, dict):
            continue
        steps = job.get("steps", [])
        if not isinstance(steps, list):
            continue
        for idx, step in enumerate(steps):
            if not isinstance(step, dict):
                continue
            run_cmd = str(step.get("run", ""))
            if run_cmd and any(re.search(pat, run_cmd) for pat in _INSTALL_CMD_PATTERNS):
                return (
                    f"job:{jid}:step:{idx}:run",
                    f"job:{jid}:step:{idx}",
                    f"job:{jid}",
                    "top:jobs",
                )
    return ("top:jobs",)


def _check_secret_exposure(
    workflow_data: dict[str, Any],
) -> list[tuple[tuple[str, ...], str]]:
    findings: list[tuple[tuple[str, ...], str]] = []

    def _scan_env(env_map: Any, scope: str, prefix: str, fallbacks: tuple[str, ...]) -> None:
        if not isinstance(env_map, dict):
            return
        for key, val in env_map.items():
            val_str = str(val)
            if "${{" in val_str:
                continue
            if any(p in val_str.lower() for p in ("example", "dummy", "placeholder", "changeme")):
                continue
            key_upper = str(key).upper()
            secret_tokens = ("SECRET", "TOKEN", "PASSWORD", "API_KEY", "PRIVATE_KEY")
            is_sensitive_key = any(t in key_upper for t in secret_tokens)
            line_keys = (f"{prefix}:{key}", prefix, *fallbacks)
            if is_sensitive_key and len(val_str.strip()) >= 8:
                findings.append(
                    (
                        line_keys,
                        f"Potential hardcoded credential in {scope} env '{key}'. "
                        "Use GitHub Secrets instead.",
                    )
                )
            elif any(pat.search(val_str) for pat in _SECRET_PATTERNS):
                findings.append(
                    (
                        line_keys,
                        f"Potential hardcoded token pattern in {scope} env '{key}'.",
                    )
                )

    _scan_env(workflow_data.get("env"), "workflow", "top:env", ())
    jobs = workflow_data.get("jobs", {})
    if isinstance(jobs, dict):
        for job_id, job in jobs.items():
            if not isinstance(job, dict):
                continue
            _scan_env(job.get("env"), f"job '{job_id}'", f"job:{job_id}:env", (f"job:{job_id}",))
            steps = job.get("steps", [])
            if not isinstance(steps, list):
                continue
            for idx, step in enumerate(steps):
                if not isinstance(step, dict):
                    continue
                step_prefix = f"job:{job_id}:step:{idx}"
                _scan_env(
                    step.get("env"),
                    f"job '{job_id}' step",
                    f"{step_prefix}:env",
                    (step_prefix, f"job:{job_id}"),
                )
                run_str = str(step.get("run", ""))
                for line in run_str.splitlines():
                    if "${{" in line:
                        continue
                    if any(p in line.lower() for p in _PLACEHOLDER_TOKENS):
                        continue
                    if any(pat.search(line) for pat in _SECRET_PATTERNS):
                        findings.append(
                            (
                                (f"{step_prefix}:run", step_prefix, f"job:{job_id}"),
                                f"Potential hardcoded secret detected in run script of job "
                                f"'{job_id}'.",
                            )
                        )
                        break
    return findings


def _check_unpinned_uses(
    uses: str,
    trusted_owners: set[str],
    repo_owner: str = "",
) -> tuple[bool, str | None, str]:
    """
    Validate a GitHub Actions `uses:` reference (step action, reusable workflow,
    or `docker://` image). Returns `(is_unpinned, severity_override, detail)`.
    """
    cleaned = uses.strip()
    if not cleaned:
        return False, None, ""
    if cleaned.startswith(_LOCAL_USES_PREFIXES):
        return False, None, ""
    if cleaned.lower().startswith("docker://"):
        if _DOCKER_SHA256_RE.search(cleaned):
            return False, None, ""
        return True, None, "Pin docker:// container images to an immutable @sha256: digest."
    if "@" in cleaned:
        action_part, ref = cleaned.rsplit("@", 1)
    else:
        action_part, ref = cleaned, ""
    owner = action_part.split("/", 1)[0].strip().lower() if "/" in action_part else ""
    if owner in trusted_owners:
        return False, None, ""
    if _SHA40_RE.fullmatch(ref.strip()):
        return False, None, ""
    norm_repo_owner = repo_owner.strip().lower()
    if norm_repo_owner and owner == norm_repo_owner:
        return True, "LOW", "Same-org action is unpinned; pin to a 40-character commit SHA."
    return True, None, "Pin to a 40-character commit SHA."


_MULTILINE_BRACE_ENV_RE = re.compile(
    r"\{([^}]+)\}\s*>>?\s*['\"]?\$\{?GITHUB_(?:ENV|PATH)\}?['\"]?",
    re.DOTALL | re.IGNORECASE,
)
_HEREDOC_ENV_RE = re.compile(
    r"(?:>>?\s*['\"]?\$\{?GITHUB_(?:ENV|PATH)\}?['\"]?[^\n]*<<-?\s*['\"]?([A-Za-z0-9_]+)['\"]?"
    r"|<<-?\s*['\"]?([A-Za-z0-9_]+)['\"]?[^\n]*>>?\s*['\"]?\$\{?GITHUB_(?:ENV|PATH)\}?['\"]?)"
    r"\n(.*?)\n\s*(?:\1|\2)\b",
    re.DOTALL | re.IGNORECASE,
)


def _writes_untrusted_to_github_env_or_path(run_str: str) -> bool:
    if not _GITHUB_ENV_PATH_WRITE_RE.search(run_str):
        return False

    for line in run_str.splitlines():
        if _GITHUB_ENV_PATH_WRITE_RE.search(line):
            cleaned = _GITHUB_ENV_PATH_TOKEN_RE.sub("", line)
            if _SHELL_INTERPOLATION_RE.search(cleaned):
                return True

    for match in _MULTILINE_BRACE_ENV_RE.finditer(run_str):
        if _SHELL_INTERPOLATION_RE.search(match.group(1)):
            return True

    for match in _HEREDOC_ENV_RE.finditer(run_str):
        if _SHELL_INTERPOLATION_RE.search(match.group(3)):
            return True

    return False


def _is_write_all_permission(perms: Any) -> bool:
    return isinstance(perms, str) and perms.strip().lower() == "write-all"


def _is_least_privilege_permission(perms: Any) -> bool:
    if isinstance(perms, dict):
        return True
    return isinstance(perms, str) and perms.strip().lower() == "read-all"


def _evaluate_excessive_permission_dict(
    perms: Any,
    *,
    is_top_level: bool,
    job_count: int,
) -> str | None:
    if not isinstance(perms, dict) or not is_top_level:
        return None
    write_scopes = sorted(
        str(k).strip().lower()
        for k, v in perms.items()
        if str(v).strip().lower() == "write"
    )
    if len(write_scopes) >= 2:
        joined = ", ".join(write_scopes)
        return (
            f"Workflow grants multiple top-level write permissions ({joined}). "
            "Scope write permissions to individual jobs."
        )
    if job_count >= 2:
        broad_high = [s for s in write_scopes if s in _HIGH_RISK_WRITE_SCOPES]
        if broad_high:
            return (
                f"Workflow grants top-level '{broad_high[0]}: write' across {job_count} jobs. "
                "Scope write permissions to individual jobs."
            )
    return None


def _has_write_permissions(wf_perms: Any, job_perms: Any) -> bool:
    effective = job_perms if job_perms is not None else wf_perms
    if effective is None:
        # Omitted permissions inherit repository defaults, which may grant write access.
        return True
    if _is_write_all_permission(effective):
        return True
    if isinstance(effective, dict):
        return any(str(v).strip().lower() == "write" for v in effective.values())
    return False


def _uses_self_hosted_runner(runs_on: Any) -> bool:
    if isinstance(runs_on, str):
        return "self-hosted" in runs_on.lower()
    if isinstance(runs_on, list):
        return any(str(item).strip().lower() == "self-hosted" for item in runs_on)
    if isinstance(runs_on, dict):
        labels = runs_on.get("labels")
        if isinstance(labels, str):
            return "self-hosted" in labels.lower()
        if isinstance(labels, list):
            return any(str(item).strip().lower() == "self-hosted" for item in labels)
    return False


def _has_id_token_write(wf_perms: Any, job_perms: Any) -> bool:
    effective = job_perms if job_perms is not None else wf_perms
    return isinstance(effective, dict) and str(effective.get("id-token", "")).strip().lower() == (
        "write"
    )


def _find_static_cloud_secret_key(env_map: Any) -> str | None:
    if not isinstance(env_map, dict):
        return None
    for key, val in env_map.items():
        if _STATIC_CLOUD_SECRET_RE.search(str(val)):
            return str(key)
    return None


def analyze_workflow_anti_patterns(
    workflow_data: dict[str, Any],
    G: nx.DiGraph,
    file_source: str | None = None,
    raw_yaml: str | None = None,
    policy_path: Path | str | None = None,
    repo_owner: str | None = None,
) -> list[dict[str, Any]]:
    """
    Evaluate Policy-as-Code CI/CD anti-patterns & supply-chain security rules
    (ATRUSS-PIPE-001 through ATRUSS-PIPE-017) for a parsed workflow.
    (ATRUSS-PIPE-018 runs via `analyze_composite_actions()`.)
    Returns clean JSON-serializable finding dicts with line numbers and remediation.
    """
    policy = load_pipeline_rules(policy_path)
    registry, trusted_owners = _resolve_rule_registry(policy)
    effective_repo_owner = (
        str(repo_owner).strip().lower()
        if repo_owner
        else str(policy.get("repo_owner", "")).strip().lower()
    )

    if raw_yaml:
        start_map, end_map = _extract_workflow_line_spans(raw_yaml)
    else:
        start_map, end_map = {}, {}

    resolved_file = (
        file_source.strip()
        if isinstance(file_source, str) and file_source.strip()
        else _DEFAULT_FILE_SOURCE
    )

    def _resolve_span(*keys: str) -> tuple[int, int]:
        for key in keys:
            if key in start_map:
                s_line = max(1, int(start_map[key]))
                e_line = max(s_line, int(end_map.get(key, s_line)))
                return s_line, e_line
        return 1, 1

    results: list[dict[str, Any]] = []

    def _emit(
        rule_type: str,
        message: str,
        *line_keys: str,
        severity_override: str | None = None,
    ) -> None:
        rule = registry.get(rule_type)
        if not rule or not bool(rule.get("enabled", True)):
            return
        start_line, end_line = _resolve_span(*line_keys)
        severity = severity_override or str(rule.get("default_severity", "MEDIUM"))
        remediation = str(rule.get("remediation", "")).strip()
        results.append(
            {
                "rule_id": str(rule.get("rule_id", "")),
                "type": str(rule.get("type", rule_type)),
                "severity": severity,
                "message": message,
                "entity_type": "PIPELINE",
                "file_source": resolved_file,
                "start_line": start_line,
                "end_line": end_line,
                "remediation": remediation,
            }
        )

    jobs = workflow_data.get("jobs", {})
    if not isinstance(jobs, dict):
        jobs = {}

    # 1. ATRUSS-PIPE-001: No test gate before deploy
    pipe_001_default = str(registry.get("NO_TEST_GATE", {}).get("default_severity", "CRITICAL"))
    for msg in find_untested_deployments(G):
        if msg.startswith("CRITICAL"):
            sev = pipe_001_default
        else:
            sev = "HIGH" if pipe_001_default == "CRITICAL" else pipe_001_default
        match = re.search(r"Job '([^']+)'", msg)
        line_key = f"job:{match.group(1)}" if match else "top:jobs"
        _emit("NO_TEST_GATE", msg, line_key, "top:jobs", severity_override=sev)

    # 2. ATRUSS-PIPE-002: No dependency caching
    for msg in find_missing_caches(workflow_data):
        _emit("NO_CACHE", msg, *_find_first_install_line_keys(workflow_data))

    # 3. ATRUSS-PIPE-003: No artifact handoff when build + deploy jobs exist
    deploy_job_ids = [
        str(jid)
        for jid, jdata in jobs.items()
        if isinstance(jdata, dict) and _is_deploy_job(str(jid), jdata)
    ]
    has_deploy = bool(deploy_job_ids)
    has_upload = False
    for jdata in jobs.values():
        if not isinstance(jdata, dict):
            continue
        for step in jdata.get("steps", []) if isinstance(jdata.get("steps"), list) else []:
            if isinstance(step, dict):
                uses = str(step.get("uses", "")).lower()
                if (
                    "upload-artifact" in uses
                    or "upload-pages-artifact" in uses
                    or "build-push-action" in uses
                ):
                    has_upload = True
    if has_deploy and len(jobs) >= 2 and not has_upload:
        _emit(
            "NO_ARTIFACT_HANDOFF",
            "Workflow has build and deploy stages without artifact handoff "
            "(upload-artifact / container push).",
            f"job:{deploy_job_ids[0]}",
            "top:jobs",
        )

    # 4. ATRUSS-PIPE-004: Hardcoded secrets
    for line_keys, msg in _check_secret_exposure(workflow_data):
        _emit("HARDCODED_SECRET", msg, *line_keys)

    # 5. ATRUSS-PIPE-005: Fully sequential pipeline (>= 3 jobs in linear chain)
    if G.number_of_nodes() >= 3 and nx.is_directed_acyclic_graph(G):
        longest = nx.dag_longest_path_length(G)
        if G.number_of_edges() == G.number_of_nodes() - 1 and longest == G.number_of_nodes() - 1:
            _emit(
                "SEQUENTIAL_ONLY",
                f"Workflow executes {G.number_of_nodes()} jobs strictly sequentially "
                "with zero parallel branches.",
                "top:jobs",
            )

    # 6. ATRUSS-PIPE-006: No branch protection filter on deploy-capable push trigger
    raw_on = workflow_data.get("on", workflow_data.get(True))
    if has_deploy and isinstance(raw_on, dict) and "push" in raw_on:
        push_cfg = raw_on.get("push")
        no_filters = isinstance(push_cfg, dict) and not (
            push_cfg.get("branches") or push_cfg.get("tags")
        )
        if push_cfg is None or no_filters:
            _emit(
                "UNFILTERED_MAIN_PUSH",
                "Deployment workflow triggers on 'push' without branch or tag filters.",
                "top:on:push",
                "top:on",
            )
    elif has_deploy and (raw_on == "push" or (isinstance(raw_on, list) and "push" in raw_on)):
        _emit(
            "UNFILTERED_MAIN_PUSH",
            "Deployment workflow triggers on unfiltered 'push' event.",
            "top:on",
        )

    # 7. ATRUSS-PIPE-007: Unlabeled self-hosted runner
    for jid, jdata in jobs.items():
        if not isinstance(jdata, dict):
            continue
        runs_on = jdata.get("runs-on")
        if runs_on == "self-hosted" or (isinstance(runs_on, list) and runs_on == ["self-hosted"]):
            _emit(
                "UNLABELED_SELF_HOSTED",
                f"Job '{jid}' targets 'self-hosted' without constraint labels.",
                f"job:{jid}:runs-on",
                f"job:{jid}",
            )

    # 8. ATRUSS-PIPE-008: Unpinned third-party actions, reusable workflows, and docker:// images
    for jid, jdata in jobs.items():
        if not isinstance(jdata, dict):
            continue
        job_uses = str(jdata.get("uses", "")).strip()
        if job_uses:
            is_unpinned, sev_override, detail = _check_unpinned_uses(
                job_uses, trusted_owners, effective_repo_owner
            )
            if is_unpinned:
                _emit(
                    "UNPINNED_ACTION",
                    f"Job '{jid}' uses unpinned reusable workflow '{job_uses}'. {detail}",
                    f"job:{jid}:uses",
                    f"job:{jid}",
                    severity_override=sev_override,
                )
        steps = jdata.get("steps", [])
        if not isinstance(steps, list):
            continue
        for idx, step in enumerate(steps):
            if not isinstance(step, dict):
                continue
            uses = str(step.get("uses", "")).strip()
            if not uses:
                continue
            is_unpinned, sev_override, detail = _check_unpinned_uses(
                uses, trusted_owners, effective_repo_owner
            )
            if is_unpinned:
                _emit(
                    "UNPINNED_ACTION",
                    f"Job '{jid}' step {idx + 1} uses unpinned action '{uses}'. {detail}",
                    f"job:{jid}:step:{idx}:uses",
                    f"job:{jid}:step:{idx}",
                    f"job:{jid}",
                    severity_override=sev_override,
                )

    # 9. ATRUSS-PIPE-009: Template injection via untrusted context, github-script, or ENV/PATH
    for jid, jdata in jobs.items():
        if not isinstance(jdata, dict):
            continue
        steps = jdata.get("steps", [])
        if not isinstance(steps, list):
            continue
        for idx, step in enumerate(steps):
            if not isinstance(step, dict):
                continue
            run_str = str(step.get("run", ""))
            if run_str:
                has_untrusted_expr = bool(_UNTRUSTED_GHA_EXPR_RE.search(run_str))
                has_env_write = _writes_untrusted_to_github_env_or_path(run_str)
                if has_untrusted_expr or has_env_write:
                    _emit(
                        "TEMPLATE_INJECTION",
                        f"Job '{jid}' step {idx + 1} interpolates untrusted event context "
                        "or writes untrusted data to $GITHUB_ENV/$GITHUB_PATH.",
                        f"job:{jid}:step:{idx}:run",
                        f"job:{jid}:step:{idx}",
                        f"job:{jid}",
                    )
            uses_low = str(step.get("uses", "")).lower()
            if "actions/github-script" in uses_low:
                with_cfg = step.get("with", {})
                if isinstance(with_cfg, dict):
                    script_str = str(with_cfg.get("script", ""))
                    if script_str and _UNTRUSTED_GHA_EXPR_RE.search(script_str):
                        _emit(
                            "TEMPLATE_INJECTION",
                            f"Job '{jid}' step {idx + 1} interpolates untrusted event context "
                            "inside actions/github-script 'with.script'.",
                            f"job:{jid}:step:{idx}:with:script",
                            f"job:{jid}:step:{idx}:with",
                            f"job:{jid}:step:{idx}",
                            f"job:{jid}",
                        )

    # 10. ATRUSS-PIPE-010: Pwn request risk (pull_request_target + checkout PR head)
    triggers = extract_triggers(workflow_data)
    if "pull_request_target" in triggers:
        for jid, jdata in jobs.items():
            if not isinstance(jdata, dict):
                continue
            steps = jdata.get("steps", [])
            if not isinstance(steps, list):
                continue
            for idx, step in enumerate(steps):
                if not isinstance(step, dict):
                    continue
                uses = str(step.get("uses", "")).lower()
                if "actions/checkout" not in uses:
                    continue
                with_cfg = step.get("with", {})
                if not isinstance(with_cfg, dict):
                    continue
                ref_val = str(with_cfg.get("ref", ""))
                if "github.event.pull_request.head" in ref_val or "github.head_ref" in ref_val:
                    _emit(
                        "PWN_REQUEST_RISK",
                        f"Job '{jid}' triggers on 'pull_request_target' and checks out "
                        f"untrusted PR head ref '{ref_val}'.",
                        f"job:{jid}:step:{idx}:with:ref",
                        f"job:{jid}:step:{idx}:uses",
                        f"job:{jid}:step:{idx}",
                        f"job:{jid}",
                        "top:on:pull_request_target",
                        "top:on",
                    )

    # 11. ATRUSS-PIPE-011: Excessive or omitted permissions
    if jobs:
        dict_jobs = [(jid, jd) for jid, jd in jobs.items() if isinstance(jd, dict)]
        has_top_perms = (
            "permissions" in workflow_data and workflow_data.get("permissions") is not None
        )
        top_perms = workflow_data.get("permissions")
        if has_top_perms:
            if _is_write_all_permission(top_perms) or not _is_least_privilege_permission(
                top_perms
            ):
                _emit(
                    "EXCESSIVE_PERMISSIONS",
                    "Workflow grants overly broad 'permissions: write-all'. "
                    "Restrict to least-privilege permissions.",
                    "top:permissions",
                    "top:on",
                    "top:jobs",
                )
            else:
                dict_issue = _evaluate_excessive_permission_dict(
                    top_perms,
                    is_top_level=True,
                    job_count=len(dict_jobs),
                )
                if dict_issue:
                    _emit(
                        "EXCESSIVE_PERMISSIONS",
                        dict_issue,
                        "top:permissions",
                        "top:on",
                        "top:jobs",
                    )
            for jid, jdata in dict_jobs:
                if _is_write_all_permission(jdata.get("permissions")):
                    _emit(
                        "EXCESSIVE_PERMISSIONS",
                        f"Job '{jid}' sets 'permissions: write-all'.",
                        f"job:{jid}:permissions",
                        f"job:{jid}",
                    )
        else:
            offending: list[tuple[str, Any]] = []
            for jid, jdata in dict_jobs:
                jperms = jdata.get("permissions")
                if _is_write_all_permission(jperms) or not _is_least_privilege_permission(jperms):
                    offending.append((str(jid), jperms))
            if offending:
                all_omitted = len(offending) == len(dict_jobs) and not any(
                    _is_write_all_permission(jp) for _, jp in offending
                )
                if all_omitted:
                    _emit(
                        "EXCESSIVE_PERMISSIONS",
                        "Workflow omits explicit 'permissions:' block, inheriting default "
                        "GITHUB_TOKEN permissions.",
                        "top:on",
                        "top:jobs",
                    )
                else:
                    for jid, _ in offending:
                        _emit(
                            "EXCESSIVE_PERMISSIONS",
                            f"Job '{jid}' omits least-privilege 'permissions:' or sets write-all.",
                            f"job:{jid}:permissions",
                            f"job:{jid}",
                        )

    # 12. ATRUSS-PIPE-012: Missing timeout-minutes
    for jid, jdata in jobs.items():
        if not isinstance(jdata, dict):
            continue
        # Reusable workflow caller jobs (`jobs.<id>.uses` without steps) cannot set timeout-minutes.
        if jdata.get("uses") and not jdata.get("steps"):
            continue
        if jdata.get("timeout-minutes") is None:
            _emit(
                "NO_TIMEOUT",
                f"Job '{jid}' omits 'timeout-minutes', risking 360-minute hung runners.",
                f"job:{jid}",
            )

    # 13. ATRUSS-PIPE-013: Artifact credential persistence
    for jid, jdata in jobs.items():
        if not isinstance(jdata, dict):
            continue
        steps = jdata.get("steps", [])
        if not isinstance(steps, list):
            continue
        unsafe_checkout_idx: int | None = None
        has_upload_artifact = False
        for idx, step in enumerate(steps):
            if not isinstance(step, dict):
                continue
            uses = str(step.get("uses", "")).lower()
            if "actions/checkout" in uses:
                with_cfg = step.get("with", {})
                persist = (
                    with_cfg.get("persist-credentials") if isinstance(with_cfg, dict) else None
                )
                is_disabled = (persist is False) or (
                    isinstance(persist, str) and persist.strip().lower() == "false"
                )
                if not is_disabled and unsafe_checkout_idx is None:
                    unsafe_checkout_idx = idx
            if "upload-artifact" in uses:
                has_upload_artifact = True
        if unsafe_checkout_idx is not None and has_upload_artifact:
            _emit(
                "ARTIFACT_CREDENTIAL_PERSISTENCE",
                f"Job '{jid}' runs actions/checkout without 'persist-credentials: false' "
                "and uploads build artifacts.",
                f"job:{jid}:step:{unsafe_checkout_idx}:uses",
                f"job:{jid}:step:{unsafe_checkout_idx}",
                f"job:{jid}",
            )

    # 14. ATRUSS-PIPE-014: Static cloud credentials / missing OIDC id-token: write
    wf_static_key = _find_static_cloud_secret_key(workflow_data.get("env"))
    if wf_static_key is not None:
        _emit(
            "STATIC_CLOUD_CREDENTIALS",
            f"Workflow env '{wf_static_key}' uses long-lived static cloud credentials. "
            "Prefer OIDC federation.",
            f"top:env:{wf_static_key}",
            "top:env",
        )

    top_perms = workflow_data.get("permissions")
    for jid, jdata in jobs.items():
        if not isinstance(jdata, dict):
            continue
        job_static_key = _find_static_cloud_secret_key(jdata.get("env"))
        if job_static_key is not None:
            _emit(
                "STATIC_CLOUD_CREDENTIALS",
                f"Job '{jid}' env '{job_static_key}' uses static cloud credentials. "
                "Prefer OIDC federation.",
                f"job:{jid}:env:{job_static_key}",
                f"job:{jid}:env",
                f"job:{jid}",
            )

        has_oidc = _has_id_token_write(top_perms, jdata.get("permissions"))
        steps = jdata.get("steps", [])
        if not isinstance(steps, list):
            continue
        for idx, step in enumerate(steps):
            if not isinstance(step, dict):
                continue
            uses = str(step.get("uses", "")).lower()
            is_cloud_login = any(prefix in uses for prefix in _CLOUD_LOGIN_PREFIXES)
            with_cfg = step.get("with", {})
            has_static_with = False
            if isinstance(with_cfg, dict):
                for wk, wv in with_cfg.items():
                    if str(wk).strip().lower() in _STATIC_CLOUD_WITH_KEYS:
                        has_static_with = True
                        break
                    if _STATIC_CLOUD_SECRET_RE.search(str(wv)):
                        has_static_with = True
                        break
            has_static_step_env = _find_static_cloud_secret_key(step.get("env")) is not None
            has_static_run = bool(_STATIC_CLOUD_SECRET_RE.search(str(step.get("run", ""))))

            if (
                (is_cloud_login and not has_oidc)
                or has_static_with
                or has_static_step_env
                or has_static_run
            ):
                _emit(
                    "STATIC_CLOUD_CREDENTIALS",
                    f"Job '{jid}' step {idx + 1} uses cloud authentication without OIDC "
                    "'id-token: write' or relies on static cloud keys.",
                    f"job:{jid}:step:{idx}:uses",
                    f"job:{jid}:step:{idx}:with",
                    f"job:{jid}:step:{idx}",
                    f"job:{jid}",
                )

    # 15. ATRUSS-PIPE-015: workflow_run artifact trust boundary
    if "workflow_run" in triggers:
        for jid, jdata in jobs.items():
            if not isinstance(jdata, dict):
                continue
            steps = jdata.get("steps", [])
            if not isinstance(steps, list):
                continue
            download_idx: int | None = None
            executes_scripts = False
            for idx, step in enumerate(steps):
                if not isinstance(step, dict):
                    continue
                uses_low = str(step.get("uses", "")).lower()
                if "download-artifact" in uses_low and download_idx is None:
                    download_idx = idx
                if step.get("run") or "actions/github-script" in uses_low:
                    executes_scripts = True
            has_write = _has_write_permissions(top_perms, jdata.get("permissions"))
            if download_idx is not None and (executes_scripts or has_write):
                reasons = []
                if executes_scripts:
                    reasons.append("executes scripts")
                if has_write:
                    reasons.append("holds write/default permissions")
                reason_text = " and ".join(reasons)
                _emit(
                    "WORKFLOW_RUN_ARTIFACT_TRUST",
                    f"Job '{jid}' runs on 'workflow_run', downloads artifacts, and {reason_text}.",
                    f"job:{jid}:step:{download_idx}:uses",
                    f"job:{jid}:step:{download_idx}",
                    f"job:{jid}",
                    "top:on:workflow_run",
                    "top:on",
                )

    # 16. ATRUSS-PIPE-016: secrets: inherit passed to external reusable workflow
    for jid, jdata in jobs.items():
        if not isinstance(jdata, dict):
            continue
        job_uses = str(jdata.get("uses", "")).strip()
        secrets_val = jdata.get("secrets")
        if (
            job_uses
            and ".github/workflows/" in job_uses
            and not job_uses.startswith(_LOCAL_USES_PREFIXES)
            and isinstance(secrets_val, str)
            and secrets_val.strip().lower() == "inherit"
        ):
            _emit(
                "SECRETS_INHERIT_EXPOSURE",
                f"Job '{jid}' calls external reusable workflow '{job_uses}' with "
                "'secrets: inherit'. Pass explicit named secrets instead.",
                f"job:{jid}:secrets",
                f"job:{jid}:uses",
                f"job:{jid}",
            )

    # 17. ATRUSS-PIPE-017: Self-hosted runner combined with untrusted trigger
    untrusted_hits = sorted(set(triggers) & _UNTRUSTED_SELF_HOSTED_TRIGGERS)
    if untrusted_hits:
        trigger_list = ", ".join(untrusted_hits)
        for jid, jdata in jobs.items():
            if not isinstance(jdata, dict):
                continue
            if _uses_self_hosted_runner(jdata.get("runs-on")):
                _emit(
                    "SELF_HOSTED_UNTRUSTED_TRIGGER",
                    f"Job '{jid}' executes on a self-hosted runner for untrusted trigger(s): "
                    f"{trigger_list}.",
                    f"job:{jid}:runs-on",
                    f"job:{jid}",
                    "top:on",
                )

    return results


def _extract_composite_step_lines(raw_yaml: str) -> dict[str, tuple[int, int]]:
    """Extract 1-indexed `(start_line, end_line)` spans for `runs.steps[i]` fields."""
    spans: dict[str, tuple[int, int]] = {}
    if not raw_yaml or not raw_yaml.strip():
        return spans
    try:
        root = next(yaml.compose_all(raw_yaml, Loader=yaml.SafeLoader), None)
    except yaml.YAMLError:
        return spans
    if not isinstance(root, yaml.MappingNode):
        return spans

    for top_k, top_v in root.value:
        if not (isinstance(top_k, yaml.ScalarNode) and str(top_k.value) == "runs"):
            continue
        if not isinstance(top_v, yaml.MappingNode):
            continue
        for rk, rv in top_v.value:
            if not (isinstance(rk, yaml.ScalarNode) and str(rk.value) == "steps"):
                continue
            if not isinstance(rv, yaml.SequenceNode):
                continue
            for idx, step_node in enumerate(rv.value):
                step_start = step_node.start_mark.line + 1
                step_end = max(step_start, step_node.end_mark.line + 1)
                spans[f"step:{idx}"] = (step_start, step_end)
                if not isinstance(step_node, yaml.MappingNode):
                    continue
                for sk, sv in step_node.value:
                    if not isinstance(sk, yaml.ScalarNode):
                        continue
                    attr = str(sk.value)
                    s_line = sk.start_mark.line + 1
                    e_line = max(s_line, sv.end_mark.line + 1)
                    spans[f"step:{idx}:{attr}"] = (s_line, e_line)
                    if attr == "with" and isinstance(sv, yaml.MappingNode):
                        for wk, wv in sv.value:
                            if isinstance(wk, yaml.ScalarNode):
                                w_attr = str(wk.value)
                                ws = wk.start_mark.line + 1
                                we = max(ws, wv.end_mark.line + 1)
                                spans[f"step:{idx}:with:{w_attr}"] = (ws, we)
    return spans


def analyze_composite_actions(
    repo_dir: Path,
    policy_path: Path | str | None = None,
    repo_owner: str | None = None,
) -> list[dict[str, Any]]:
    """
    Scan local composite actions (`.github/actions/**/action.yml` and `action.yaml`)
    for unpinned third-party `uses:` / `docker://` references and template injections
    (ATRUSS-PIPE-018).
    """
    policy = load_pipeline_rules(policy_path)
    registry, trusted_owners = _resolve_rule_registry(policy)
    rule = registry.get("COMPOSITE_ACTION_UNPINNED_OR_INJECTION")
    if not rule or not bool(rule.get("enabled", True)):
        return []

    effective_repo_owner = (
        str(repo_owner).strip().lower()
        if repo_owner
        else str(policy.get("repo_owner", "")).strip().lower()
    )
    default_severity = str(rule.get("default_severity", "HIGH"))
    rule_id = str(rule.get("rule_id", "ATRUSS-PIPE-018"))
    rule_type = str(rule.get("type", "COMPOSITE_ACTION_UNPINNED_OR_INJECTION"))
    remediation = str(rule.get("remediation", "")).strip()

    actions_dir = repo_dir / ".github" / "actions"
    if not actions_dir.is_dir():
        return []

    action_files: list[Path] = []
    for pattern in ("action.yml", "action.yaml"):
        for path in actions_dir.rglob(pattern):
            if path.is_file() and ".git" not in path.parts and "node_modules" not in path.parts:
                action_files.append(path)

    findings: list[dict[str, Any]] = []
    for action_path in sorted(set(action_files), key=lambda p: p.relative_to(repo_dir).as_posix()):
        rel_path = action_path.relative_to(repo_dir).as_posix()
        try:
            raw_yaml = action_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        try:
            parsed = yaml.safe_load(raw_yaml)
        except yaml.YAMLError:
            continue
        if not isinstance(parsed, dict):
            continue
        runs_cfg = parsed.get("runs")
        if not isinstance(runs_cfg, dict):
            continue
        if str(runs_cfg.get("using", "")).strip().lower() != "composite":
            continue
        steps = runs_cfg.get("steps")
        if not isinstance(steps, list):
            continue

        spans = _extract_composite_step_lines(raw_yaml)

        def _span(*keys: str, _spans: dict[str, tuple[int, int]] = spans) -> tuple[int, int]:
            for key in keys:
                if key in _spans:
                    return _spans[key]
            return 1, 1

        for idx, step in enumerate(steps):
            if not isinstance(step, dict):
                continue
            uses = str(step.get("uses", "")).strip()
            if uses:
                is_unpinned, sev_override, detail = _check_unpinned_uses(
                    uses, trusted_owners, effective_repo_owner
                )
                if is_unpinned:
                    start_line, end_line = _span(f"step:{idx}:uses", f"step:{idx}")
                    findings.append(
                        {
                            "rule_id": rule_id,
                            "type": rule_type,
                            "severity": sev_override or default_severity,
                            "message": (
                                f"Composite action '{rel_path}' step {idx + 1} uses unpinned "
                                f"reference '{uses}'. {detail}"
                            ),
                            "entity_type": "PIPELINE",
                            "file_source": rel_path,
                            "start_line": start_line,
                            "end_line": end_line,
                            "remediation": remediation,
                        }
                    )

            run_str = str(step.get("run", ""))
            if run_str and (
                _UNTRUSTED_GHA_EXPR_RE.search(run_str)
                or _writes_untrusted_to_github_env_or_path(run_str)
            ):
                start_line, end_line = _span(f"step:{idx}:run", f"step:{idx}")
                findings.append(
                    {
                        "rule_id": rule_id,
                        "type": rule_type,
                        "severity": default_severity,
                        "message": (
                            f"Composite action '{rel_path}' step {idx + 1} interpolates untrusted "
                            "inputs/event context or writes dynamic data to "
                            "$GITHUB_ENV/$GITHUB_PATH."
                        ),
                        "entity_type": "PIPELINE",
                        "file_source": rel_path,
                        "start_line": start_line,
                        "end_line": end_line,
                        "remediation": remediation,
                    }
                )

            if "actions/github-script" in uses.lower():
                with_cfg = step.get("with", {})
                if isinstance(with_cfg, dict):
                    script_str = str(with_cfg.get("script", ""))
                    if script_str and _UNTRUSTED_GHA_EXPR_RE.search(script_str):
                        start_line, end_line = _span(
                            f"step:{idx}:with:script", f"step:{idx}:with", f"step:{idx}"
                        )
                        findings.append(
                            {
                                "rule_id": rule_id,
                                "type": rule_type,
                                "severity": default_severity,
                                "message": (
                                    f"Composite action '{rel_path}' step {idx + 1} interpolates "
                                    "untrusted context inside actions/github-script 'with.script'."
                                ),
                                "entity_type": "PIPELINE",
                                "file_source": rel_path,
                                "start_line": start_line,
                                "end_line": end_line,
                                "remediation": remediation,
                            }
                        )

    findings.sort(key=lambda item: (item["file_source"], item["start_line"], item["message"]))
    return findings
