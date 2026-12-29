from __future__ import annotations

import math
from collections import Counter
from pathlib import Path
from typing import Any

from src.models.artifacts import (
    DependencyRecord,
    FitnessViolation,
    RepositoryScorecard,
    ScorecardDimension,
    SecretFinding,
    VulnerabilityRecord,
)

SECURITY_PIPELINE_ANTIPATTERNS: frozenset[str] = frozenset({
    "HARDCODED_SECRET",
    "UNPINNED_ACTION",
    "TEMPLATE_INJECTION",
    "PWN_REQUEST_RISK",
    "EXCESSIVE_PERMISSIONS",
    "ARTIFACT_CREDENTIAL_PERSISTENCE",
    "STATIC_CLOUD_CREDENTIALS",
    "WORKFLOW_RUN_ARTIFACT_TRUST",
    "SECRETS_INHERIT_EXPOSURE",
    "SELF_HOSTED_UNTRUSTED_TRIGGER",
    "COMPOSITE_ACTION_UNPINNED_OR_INJECTION",
})

_CRITICAL_FLOOR_PIPELINE_TYPES: frozenset[str] = frozenset({
    "PWN_REQUEST_RISK",
})

_CRITICAL_FLOOR_AGENTIC_RULES: frozenset[str] = frozenset({
    "ATRUSS-AI-001",
    "ATRUSS-AI-003",
})

_NON_PROD_SECRET_SCOPES: frozenset[str] = frozenset({
    "TEST_FIXTURE",
    "DOCUMENTATION",
    "EXAMPLE",
})

_CI_IAC_SECRET_SCOPES: frozenset[str] = frozenset({
    "CI_WORKFLOW",
    "IAC_CONFIG",
})

_DENSITY_CAPPED_OP_CAPS: dict[str, float] = {
    "NO_TIMEOUT": 15.0,
    "NO_CACHE": 15.0,
    "SEQUENTIAL_ONLY": 15.0,
}

_LOCKFILE_NAMES: frozenset[str] = frozenset({
    "uv.lock",
    "poetry.lock",
    "package-lock.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "packages.lock.json",
    "cargo.lock",
    "go.sum",
    "pipfile.lock",
    "gemfile.lock",
    "gradle.lockfile",
})

_MANIFEST_NAMES: frozenset[str] = frozenset({
    "pyproject.toml",
    "package.json",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "cargo.toml",
    "go.mod",
})

_TEST_KEYWORDS: tuple[str, ...] = (
    "test",
    "pytest",
    "jest",
    "vitest",
    "junit",
    "spec",
    "check",
    "verify",
    "e2e",
)

_TEST_RUN_TOKENS: tuple[str, ...] = (
    "pytest",
    "npm test",
    "pnpm test",
    "yarn test",
    "dotnet test",
    "mvn test",
    "gradle test",
    "jest",
    "vitest",
    "go test",
    "cargo test",
)

_COVERAGE_TOOL_TOKENS: tuple[str, ...] = (
    "pytest --cov",
    "--cov=",
    "--cov ",
    "codecov",
    "jacoco",
    "lcov",
    "coverlet",
    "coveralls",
    "coverage xml",
    "coverage run",
    "go test -cover",
    "cargo tarpaulin",
    "cargo llvm-cov",
    "vitest --coverage",
    "jest --coverage",
)

DIMENSION_WEIGHTS: dict[str, tuple[str, float]] = {
    "code_quality": ("Code Quality", 0.20),
    "security": ("Security", 0.20),
    "maintainability": ("Maintainability", 0.15),
    "test_coverage": ("Test Coverage", 0.15),
    "dependency_health": ("Dependency Health", 0.15),
    "pipeline_health": ("Pipeline Health", 0.15),
}


def score_to_grade(score: float) -> str:
    """Convert a 0-100 score into an A-F letter grade per PRD Section 6.3."""
    if score >= 90.0:
        return "A"
    if score >= 80.0:
        return "B"
    if score >= 70.0:
        return "C"
    if score >= 60.0:
        return "D"
    return "F"


def _clamp_score(value: float) -> float:
    return round(max(0.0, min(100.0, float(value))), 2)


def _attr_or_key(obj: Any, key: str, default: Any = None) -> Any:
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def _extract_anti_patterns(pipeline: Any) -> list[dict[str, Any]]:
    raw_aps = _attr_or_key(pipeline, "anti_patterns", []) or []
    normalized: list[dict[str, Any]] = []
    for ap in raw_aps:
        if isinstance(ap, dict):
            normalized.append(ap)
        elif hasattr(ap, "model_dump"):
            normalized.append(ap.model_dump())
        else:
            normalized.append({
                "rule_id": str(getattr(ap, "rule_id", "")),
                "type": str(getattr(ap, "type", "")),
                "severity": str(getattr(ap, "severity", "MEDIUM")),
                "message": str(getattr(ap, "message", "")),
            })
    return normalized


def _iter_pipeline_job_entries(pipelines: list[Any]) -> list[tuple[str, dict[str, Any]]]:
    job_entries: list[tuple[str, dict[str, Any]]] = []
    for wf in pipelines:
        jobs = _attr_or_key(wf, "jobs", None)
        if isinstance(jobs, dict):
            for jid, jdata in jobs.items():
                job_entries.append((str(jid), jdata if isinstance(jdata, dict) else {}))
        elif isinstance(jobs, list):
            for jdata in jobs:
                if isinstance(jdata, dict):
                    job_entries.append((str(jdata.get("id", "")), jdata))

        job_nodes = _attr_or_key(wf, "job_nodes", None)
        if isinstance(job_nodes, list):
            for jdata in job_nodes:
                if isinstance(jdata, dict):
                    job_entries.append((str(jdata.get("id", "")), jdata))
    return job_entries


def _pipeline_has_test_job(pipelines: list[Any]) -> bool:
    for wf in pipelines:
        wf_name = str(_attr_or_key(wf, "name", "") or _attr_or_key(wf, "id", "")).lower()
        if "test" in wf_name and not _attr_or_key(wf, "jobs", None):
            return True

    for jid, jdata in _iter_pipeline_job_entries(pipelines):
        label = f"{jid} {jdata.get('name', '')}".lower()
        if any(kw in label for kw in _TEST_KEYWORDS):
            return True
        steps = jdata.get("steps", [])
        if isinstance(steps, list):
            for step in steps:
                if not isinstance(step, dict):
                    continue
                run_cmd = str(step.get("run", "")).lower()
                if any(tok in run_cmd for tok in _TEST_RUN_TOKENS):
                    return True
    return False


def _pipeline_has_coverage_tooling(pipelines: list[Any]) -> bool:
    for _jid, jdata in _iter_pipeline_job_entries(pipelines):
        steps = jdata.get("steps", [])
        if not isinstance(steps, list):
            continue
        for step in steps:
            if not isinstance(step, dict):
                continue
            blob = f"{step.get('uses', '')} {step.get('run', '')} {step.get('name', '')}".lower()
            if any(tok in blob for tok in _COVERAGE_TOOL_TOKENS):
                return True
    return False


def _pipeline_has_parallelism(pipelines: list[Any]) -> bool:
    for wf in pipelines:
        dag_metrics = _attr_or_key(wf, "dag_metrics", None)
        if isinstance(dag_metrics, dict):
            if dag_metrics.get("has_parallelism"):
                return True
            node_count = int(dag_metrics.get("node_count", 0) or 0)
            max_depth = int(dag_metrics.get("max_depth", 0) or 0)
            is_valid = dag_metrics.get("is_valid_dag", True)
            if is_valid and node_count >= 2 and max_depth < node_count - 1:
                return True

        jobs = _attr_or_key(wf, "jobs", None)
        if isinstance(jobs, dict) and len(jobs) >= 2:
            roots = 0
            fan_out_parents: dict[str, int] = {}
            for _jid, jdata in jobs.items():
                needs = jdata.get("needs", []) if isinstance(jdata, dict) else []
                if isinstance(needs, str):
                    needs_list = [needs]
                elif isinstance(needs, list):
                    needs_list = [str(n) for n in needs]
                else:
                    needs_list = []
                if not needs_list:
                    roots += 1
                for dep in needs_list:
                    fan_out_parents[dep] = fan_out_parents.get(dep, 0) + 1
            if roots >= 2 or any(cnt >= 2 for cnt in fan_out_parents.values()):
                return True
        elif isinstance(jobs, list) and len(jobs) >= 2:
            roots = 0
            fan_out_parents = {}
            for jdata in jobs:
                if not isinstance(jdata, dict):
                    continue
                needs = jdata.get("needs", [])
                needs_list = (
                    [needs]
                    if isinstance(needs, str)
                    else ([str(n) for n in needs] if isinstance(needs, list) else [])
                )
                if not needs_list:
                    roots += 1
                for dep in needs_list:
                    fan_out_parents[dep] = fan_out_parents.get(dep, 0) + 1
            if roots >= 2 or any(cnt >= 2 for cnt in fan_out_parents.values()):
                return True

        job_nodes = _attr_or_key(wf, "job_nodes", None)
        if isinstance(job_nodes, list) and len(job_nodes) >= 2:
            roots = sum(
                1 for j in job_nodes if isinstance(j, dict) and not j.get("needs")
            )
            if roots >= 2:
                return True
    return False


def _has_test_files(components: list[dict[str, Any]], metrics: dict[str, Any]) -> bool:
    if int(metrics.get("test_file_count", 0) or 0) > 0 or bool(metrics.get("has_tests", False)):
        return True
    for comp in components:
        fpath = str(comp.get("file", "")).replace("\\", "/").lower()
        name = str(comp.get("name", "")).lower()
        if (
            "/test" in fpath
            or fpath.startswith("test")
            or "/__tests__/" in fpath
            or ".test." in fpath
            or ".spec." in fpath
            or "_test." in fpath
            or "tests/" in fpath
            or name.startswith("test_")
        ):
            return True
    return False


def _severity_penalty(severity: str, mapping: dict[str, float], default: float) -> float:
    return mapping.get(str(severity).strip().upper(), default)


_SEV_RANK: dict[str, int] = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1}


def _is_reachable_vuln(vuln: Any) -> bool:
    reach = str(_attr_or_key(vuln, "reachability", "UNREACHABLE_DORMANT") or "").strip().upper()
    return reach in {"REACHABLE_FROM_RUNTIME", "REACHABLE_FROM_CI"} or (
        "REACHABLE" in reach and "UNREACHABLE" not in reach
    )


def _deduplicate_vulnerabilities(vulns: list[Any]) -> list[dict[str, Any]]:
    dedup: dict[tuple[str, str], dict[str, Any]] = {}
    for v in vulns:
        vid = str(_attr_or_key(v, "id", "") or "").strip()
        purl = str(_attr_or_key(v, "purl", "") or "").strip()
        sev = str(_attr_or_key(v, "severity", "MEDIUM") or "MEDIUM").strip().upper()
        if vid.upper().startswith("MAL-"):
            sev = "CRITICAL"
        reach = str(_attr_or_key(v, "reachability", "UNREACHABLE_DORMANT") or "").strip().upper()
        pkg = str(_attr_or_key(v, "package", "") or "").strip()
        key = (vid, purl)
        existing = dedup.get(key)
        if existing is None:
            dedup[key] = {
                "id": vid,
                "purl": purl,
                "package": pkg,
                "severity": sev,
                "reachability": reach,
            }
        else:
            if _SEV_RANK.get(sev, 0) > _SEV_RANK.get(existing["severity"], 0):
                existing["severity"] = sev
            if _is_reachable_vuln({"reachability": reach}) and not _is_reachable_vuln(existing):
                existing["reachability"] = reach
    return [dedup[k] for k in sorted(dedup.keys())]


def compute_repository_scorecard(
    metrics: dict[str, Any] | None = None,
    components: list[dict[str, Any]] | None = None,
    pipelines: list[Any] | None = None,
    dependencies: list[DependencyRecord] | None = None,
    vulnerabilities: list[VulnerabilityRecord] | None = None,
    secrets: list[SecretFinding] | None = None,
    fitness_violations: list[FitnessViolation] | None = None,
    coverage_percent: float | None = None,
    agentic_findings: list[Any] | None = None,
) -> RepositoryScorecard:
    """
    Compute the deterministic Calibrated Scorecard v2 (6-Dimension A-F Repository
    Scorecard with confidence tiers, diminishing decay, and critical severity floors).
    """
    m = metrics or {}
    comps = components or []
    pipes = pipelines or []
    deps = dependencies or []
    raw_vulns = vulnerabilities or []
    dedup_vulns = _deduplicate_vulnerabilities(raw_vulns)
    sec_findings = secrets or []
    fitness = fitness_violations or []
    ag_findings = agentic_findings or []

    # Detect unmeasured fallback AST runs
    avg_cc = float(m.get("avg_cyclomatic_complexity", 0.0) or 0.0)
    max_cc = float(m.get("max_cyclomatic_complexity", 0.0) or 0.0)
    dup_pct = max(0.0, float(m.get("duplication_pct", 0.0) or 0.0))
    dead_cnt = max(0, int(m.get("dead_code_count", 0) or 0))
    ast_engine = str(m.get("ast_engine", "") or "").strip().lower()
    is_fallback_unmeasured = ast_engine == "fallback" and avg_cc == 0.0 and max_cc == 0.0

    # 1. Code Quality (0.20)
    if is_fallback_unmeasured:
        cq_score = 0.0
        cq_grade = "N/A"
        cq_conf = "UNMEASURED"
        cq_details = (
            f"ast_engine=fallback (unmeasured), duplication={dup_pct:.2f}%, dead_code={dead_cnt}"
        )
    else:
        cq_penalty = 0.0
        if avg_cc > 3.0:
            cq_penalty += min(30.0, (avg_cc - 3.0) * 4.0)
        if max_cc > 15.0:
            cq_penalty += min(25.0, (max_cc - 15.0) * 1.5)
        if dup_pct > 0.0:
            cq_penalty += min(25.0, dup_pct * 1.5)
        if dead_cnt > 0:
            cq_penalty += min(20.0, dead_cnt * 2.0)
        cq_score = _clamp_score(100.0 - cq_penalty)
        cq_grade = score_to_grade(cq_score)
        cq_conf = "MEASURED"
        cq_details = (
            f"avg_cc={avg_cc:.2f}, max_cc={max_cc:.0f}, "
            f"duplication={dup_pct:.2f}%, dead_code={dead_cnt}"
        )

    # 2. Security (0.20) — deduplicated + reachability-aware diminishing decay + critical floors
    reachable_vuln_units = {"CRITICAL": 25.0, "HIGH": 14.0, "MEDIUM": 6.0, "LOW": 2.0}
    dormant_vuln_units = {"CRITICAL": 14.0, "HIGH": 8.0, "MEDIUM": 3.5, "LOW": 1.0}
    secret_units = {"CRITICAL": 25.0, "HIGH": 18.0, "MEDIUM": 10.0, "LOW": 5.0}
    pipe_sec_units = {"CRITICAL": 20.0, "HIGH": 12.0, "MEDIUM": 6.0, "LOW": 2.0}
    agentic_units = {"CRITICAL": 20.0, "HIGH": 12.0, "MEDIUM": 6.0, "LOW": 2.0}

    all_aps: list[dict[str, Any]] = []
    for wf in pipes:
        all_aps.extend(_extract_anti_patterns(wf))

    sec_aps = [
        ap for ap in all_aps
        if str(ap.get("type", "")).strip().upper() in SECURITY_PIPELINE_ANTIPATTERNS
    ]
    op_aps = [
        ap for ap in all_aps
        if str(ap.get("type", "")).strip().upper() not in SECURITY_PIPELINE_ANTIPATTERNS
    ]

    critical_floor_reasons: list[str] = []

    mal_count = 0
    reach_counts: Counter[str] = Counter()
    dormant_counts: Counter[str] = Counter()
    for v in dedup_vulns:
        vid_upper = v["id"].upper()
        sev = v["severity"]
        is_reach = _is_reachable_vuln(v)
        if vid_upper.startswith("MAL-"):
            mal_count += 1
            if "MAL_ADVISORY" not in critical_floor_reasons:
                critical_floor_reasons.append("MAL_ADVISORY")
        elif is_reach:
            reach_counts[sev] += 1
            if sev == "CRITICAL" and "REACHABLE_CRITICAL_CVE" not in critical_floor_reasons:
                critical_floor_reasons.append("REACHABLE_CRITICAL_CVE")
        else:
            dormant_counts[sev] += 1

    vuln_penalty = 0.0
    if mal_count > 0:
        vuln_penalty += min(60.0, 25.0 * math.log2(1 + mal_count))
    reach_penalty = sum(
        _severity_penalty(sev, reachable_vuln_units, 6.0) * math.log2(1 + cnt)
        for sev, cnt in sorted(reach_counts.items())
    )
    dormant_penalty = sum(
        _severity_penalty(sev, dormant_vuln_units, 3.5) * math.log2(1 + cnt)
        for sev, cnt in sorted(dormant_counts.items())
    )
    vuln_penalty += min(60.0, reach_penalty) + min(35.0, dormant_penalty)

    prod_secret_counts: Counter[str] = Counter()
    ci_iac_secret_counts: Counter[str] = Counter()
    non_prod_secret_count = 0
    for s in sec_findings:
        sev = str(_attr_or_key(s, "severity", "HIGH") or "HIGH").strip().upper()
        scope = str(_attr_or_key(s, "context_scope", "PRODUCTION") or "PRODUCTION").strip().upper()
        if scope in _NON_PROD_SECRET_SCOPES:
            non_prod_secret_count += 1
        elif scope in _CI_IAC_SECRET_SCOPES:
            ci_iac_secret_counts[sev] += 1
        else:
            prod_secret_counts[sev] += 1
            if "PRODUCTION_SECRET" not in critical_floor_reasons:
                critical_floor_reasons.append("PRODUCTION_SECRET")

    prod_secret_count = sum(prod_secret_counts.values())
    secret_penalty = sum(
        _severity_penalty(sev, secret_units, 18.0) * math.log2(1 + cnt)
        for sev, cnt in sorted(prod_secret_counts.items())
    )
    secret_penalty += sum(
        _severity_penalty(sev, secret_units, 18.0) * 0.75 * math.log2(1 + cnt)
        for sev, cnt in sorted(ci_iac_secret_counts.items())
    )
    if non_prod_secret_count > 0:
        secret_penalty += min(10.0, 2.0 * math.log2(1 + non_prod_secret_count))

    pipe_sec_counts: Counter[tuple[str, str]] = Counter()
    for ap in sec_aps:
        ap_type = str(ap.get("type", "")).strip().upper()
        sev = str(ap.get("severity", "MEDIUM")).strip().upper()
        pipe_sec_counts[(ap_type, sev)] += 1
        if ap_type in _CRITICAL_FLOOR_PIPELINE_TYPES and ap_type not in critical_floor_reasons:
            critical_floor_reasons.append(ap_type)

    pipe_sec_penalty = sum(
        _severity_penalty(sev, pipe_sec_units, 6.0) * math.log2(1 + cnt)
        for (_t, sev), cnt in sorted(pipe_sec_counts.items())
    )

    ag_counts: Counter[tuple[str, str]] = Counter()
    for af in ag_findings:
        rule_id = str(_attr_or_key(af, "rule_id", "") or "").strip().upper()
        sev = str(_attr_or_key(af, "severity", "HIGH") or "HIGH").strip().upper()
        ag_counts[(rule_id, sev)] += 1
        if rule_id in _CRITICAL_FLOOR_AGENTIC_RULES and rule_id not in critical_floor_reasons:
            critical_floor_reasons.append(rule_id)

    agentic_penalty = sum(
        _severity_penalty(sev, agentic_units, 12.0) * math.log2(1 + cnt)
        for (_rid, sev), cnt in sorted(ag_counts.items())
    )

    sec_penalty = vuln_penalty + secret_penalty + pipe_sec_penalty + agentic_penalty
    sec_score = _clamp_score(100.0 - sec_penalty)
    if critical_floor_reasons:
        sec_score = min(sec_score, 50.0)
    sec_grade = score_to_grade(sec_score)
    sec_conf = "MEASURED"
    floor_note = (
        f", critical_floor={','.join(sorted(critical_floor_reasons))}"
        if critical_floor_reasons
        else ""
    )
    sec_details = (
        f"vulnerabilities={len(dedup_vulns)} (raw={len(raw_vulns)}), "
        f"secrets={len(sec_findings)} (prod={prod_secret_count}), "
        f"pipeline_security_findings={len(sec_aps)}, agentic_findings={len(ag_findings)}"
        f"{floor_note}"
    )

    # 3. Maintainability (0.15)
    avg_cog = float(m.get("avg_cognitive_complexity", 0.0) or 0.0)
    max_cog = float(m.get("max_cognitive_complexity", 0.0) or 0.0)
    file_complexities = m.get("file_complexities") or []
    oversized_files = 0
    if isinstance(file_complexities, list):
        for fc in file_complexities:
            if isinstance(fc, dict) and int(fc.get("loc", 0) or 0) > 500:
                oversized_files += 1

    if is_fallback_unmeasured:
        maint_score = 0.0
        maint_grade = "N/A"
        maint_conf = "UNMEASURED"
        maint_details = (
            f"ast_engine=fallback (unmeasured), fitness_violations={len(fitness)}, "
            f"oversized_files={oversized_files}"
        )
    else:
        fit_penalties = {"CRITICAL": 18.0, "HIGH": 12.0, "MEDIUM": 6.0, "LOW": 2.0}
        maint_penalty = 0.0
        if avg_cog > 5.0:
            maint_penalty += min(25.0, (avg_cog - 5.0) * 3.0)
        if max_cog > 20.0:
            maint_penalty += min(25.0, (max_cog - 20.0) * 1.5)
        for fv in fitness:
            sev = str(_attr_or_key(fv, "severity", "HIGH"))
            maint_penalty += _severity_penalty(sev, fit_penalties, 12.0)
        if oversized_files > 0:
            maint_penalty += min(20.0, oversized_files * 5.0)
        maint_score = _clamp_score(100.0 - maint_penalty)
        maint_grade = score_to_grade(maint_score)
        maint_conf = "MEASURED"
        maint_details = (
            f"avg_cognitive={avg_cog:.2f}, max_cognitive={max_cog:.0f}, "
            f"fitness_violations={len(fitness)}, oversized_files={oversized_files}"
        )

    # 4. Test Coverage (0.15) — passive static maturity when coverage_percent absent
    resolved_cov = coverage_percent if coverage_percent is not None else m.get("coverage_percent")
    has_ci_tests = _pipeline_has_test_job(pipes)
    has_tests = _has_test_files(comps, m)
    has_cov_tooling = _pipeline_has_coverage_tooling(pipes)
    test_file_count = max(0, int(m.get("test_file_count", 0) or 0))
    files_analyzed = max(0, int(m.get("files_analyzed", 0) or 0))

    if resolved_cov is not None:
        base_cov = max(0.0, min(100.0, float(resolved_cov)))
        cov_score = _clamp_score(base_cov + (5.0 if has_ci_tests else 0.0))
        cov_conf = "MEASURED"
        cov_details = f"coverage={base_cov:.2f}%, ci_test_job={has_ci_tests}"
    else:
        cov_conf = "ESTIMATED"
        est_score = 40.0
        if has_tests:
            est_score += 15.0
        ratio_bonus = 0.0
        if test_file_count > 0 and files_analyzed > 0:
            test_ratio = test_file_count / files_analyzed
            ratio_bonus = min(10.0, test_ratio * 40.0)
            est_score += ratio_bonus
        if has_ci_tests:
            est_score += 15.0
        if has_cov_tooling:
            est_score += 5.0
        cov_score = round(max(40.0, min(85.0, est_score)), 2)
        cov_details = (
            f"coverage=unavailable, ci_test_job={has_ci_tests}, "
            f"test_files_detected={has_tests}, test_file_count={test_file_count}, "
            f"coverage_tooling={has_cov_tooling}"
        )
    cov_grade = score_to_grade(cov_score)

    # 5. Dependency Health (0.15)
    if not deps:
        if dedup_vulns:
            dep_score = _clamp_score(90.0 - min(60.0, len(dedup_vulns) * 15.0))
            dep_conf = "MEASURED"
            dep_details = f"dependencies=0, external_vulnerabilities={len(dedup_vulns)}"
        else:
            dep_score = 90.0
            dep_conf = "ESTIMATED"
            dep_details = "dependencies=0 (no manifests parsed)"
    else:
        dep_conf = "MEASURED"
        dep_penalty = 0.0
        manifest_names = {
            Path(str(_attr_or_key(d, "manifest_file", ""))).name.lower()
            for d in deps
            if _attr_or_key(d, "manifest_file", "")
        }
        has_lockfile = any(name in _LOCKFILE_NAMES for name in manifest_names)
        has_manifest = any(
            name in _MANIFEST_NAMES
            or (name.startswith("requirements") and name.endswith(".txt"))
            or name.endswith(".csproj")
            for name in manifest_names
        )
        missing_lockfile = has_manifest and not has_lockfile and not bool(m.get("has_lockfile"))
        if missing_lockfile:
            dep_penalty += 15.0

        outdated_count = sum(1 for d in deps if bool(_attr_or_key(d, "is_outdated", False)))
        outdated_ratio = outdated_count / len(deps)
        dep_penalty += outdated_ratio * 35.0

        vuln_purls = {v["purl"] for v in dedup_vulns if v["purl"]}
        vuln_pkgs = {v["package"].lower() for v in dedup_vulns if v["package"]}
        vuln_dep_count = 0
        for d in deps:
            d_vids = _attr_or_key(d, "vulnerability_ids", []) or []
            d_purl = str(_attr_or_key(d, "purl", ""))
            d_name = str(_attr_or_key(d, "name", "")).lower()
            if d_vids or (d_purl and d_purl in vuln_purls) or (d_name and d_name in vuln_pkgs):
                vuln_dep_count += 1
        if vuln_dep_count == 0 and dedup_vulns:
            vuln_dep_count = min(len(deps), len(dedup_vulns))
        vuln_ratio = vuln_dep_count / len(deps)
        dep_penalty += vuln_ratio * 50.0

        dep_score = _clamp_score(100.0 - dep_penalty)
        dep_details = (
            f"dependencies={len(deps)}, outdated={outdated_count}, "
            f"vulnerable={vuln_dep_count}, has_lockfile={has_lockfile}"
        )
    dep_grade = score_to_grade(dep_score)

    # 6. Pipeline Health (0.15) — density-normalized diminishing caps
    if not pipes:
        pipe_score = 40.0
        pipe_conf = "ESTIMATED"
        pipe_details = "workflows=0"
    else:
        pipe_conf = "MEASURED"
        op_units = {"CRITICAL": 20.0, "HIGH": 12.0, "MEDIUM": 6.0, "LOW": 3.0}
        op_grouped: Counter[tuple[str, str]] = Counter()
        for ap in op_aps:
            ap_type = str(ap.get("type", "")).strip().upper()
            sev = str(ap.get("severity", "MEDIUM")).strip().upper()
            op_grouped[(ap_type, sev)] += 1

        pipe_penalty = 0.0
        per_type_totals: dict[str, float] = {}
        for (ap_type, sev), cnt in sorted(op_grouped.items()):
            unit = _severity_penalty(sev, op_units, 6.0)
            contrib = unit * math.log2(1 + cnt)
            per_type_totals[ap_type] = per_type_totals.get(ap_type, 0.0) + contrib

        for ap_type, raw_pen in sorted(per_type_totals.items()):
            cap = _DENSITY_CAPPED_OP_CAPS.get(ap_type)
            pipe_penalty += min(cap, raw_pen) if cap is not None else raw_pen

        has_parallel = _pipeline_has_parallelism(pipes)
        bonus = 5.0 if has_parallel else 0.0
        pipe_score = _clamp_score(100.0 - pipe_penalty + bonus)
        pipe_details = (
            f"workflows={len(pipes)}, operational_antipatterns={len(op_aps)}, "
            f"parallel_branches={has_parallel}"
        )
    pipe_grade = score_to_grade(pipe_score)

    raw_dimensions: dict[str, tuple[float, str, str, str]] = {
        "code_quality": (cq_score, cq_grade, cq_conf, cq_details),
        "security": (sec_score, sec_grade, sec_conf, sec_details),
        "maintainability": (maint_score, maint_grade, maint_conf, maint_details),
        "test_coverage": (cov_score, cov_grade, cov_conf, cov_details),
        "dependency_health": (dep_score, dep_grade, dep_conf, dep_details),
        "pipeline_health": (pipe_score, pipe_grade, pipe_conf, pipe_details),
    }

    dimensions: dict[str, ScorecardDimension] = {}
    for key, (dim_name, weight) in DIMENSION_WEIGHTS.items():
        dim_score, dim_grade, dim_conf, dim_details = raw_dimensions[key]
        dimensions[key] = ScorecardDimension(
            name=dim_name,
            score=dim_score,
            grade=dim_grade,
            weight=weight,
            confidence=dim_conf,
            details=dim_details,
        )

    active_dims = [d for d in dimensions.values() if d.confidence != "UNMEASURED"]
    active_weight = sum(d.weight for d in active_dims)
    if active_weight > 0.0:
        overall_score = _clamp_score(
            sum(d.score * d.weight for d in active_dims) / active_weight
        )
        overall_grade = score_to_grade(overall_score)
    else:
        overall_score = 0.0
        overall_grade = "N/A"
    technical_debt_score = _clamp_score(100.0 - overall_score)

    # Deterministic remediation effort estimation (hours)
    ap_effort_map = {"CRITICAL": 2.0, "HIGH": 1.5, "MEDIUM": 1.0, "LOW": 0.5}
    vuln_effort_map = {"CRITICAL": 4.0, "HIGH": 2.0, "MEDIUM": 1.0, "LOW": 0.5}
    fit_effort_map = {"CRITICAL": 4.0, "HIGH": 2.5, "MEDIUM": 1.5, "LOW": 0.5}
    ag_effort_map = {"CRITICAL": 3.0, "HIGH": 1.5, "MEDIUM": 1.0, "LOW": 0.5}

    remediation_hours = 0.0
    for v in dedup_vulns:
        remediation_hours += _severity_penalty(v["severity"], vuln_effort_map, 1.0)
    remediation_hours += len(sec_findings) * 2.0
    for fv in fitness:
        remediation_hours += _severity_penalty(
            str(_attr_or_key(fv, "severity", "HIGH")), fit_effort_map, 1.5
        )
    for ap in all_aps:
        remediation_hours += _severity_penalty(
            str(ap.get("severity", "MEDIUM")), ap_effort_map, 1.0
        )
    for af in ag_findings:
        remediation_hours += _severity_penalty(
            str(_attr_or_key(af, "severity", "HIGH")), ag_effort_map, 1.5
        )
    remediation_hours += dead_cnt * 0.25 + (dup_pct / 5.0) + oversized_files * 1.5
    remediation_hours += technical_debt_score * 0.25
    remediation_hours = round(max(0.0, remediation_hours), 2)

    return RepositoryScorecard(
        overall_score=overall_score,
        overall_grade=overall_grade,
        technical_debt_score=technical_debt_score,
        remediation_hours=remediation_hours,
        scorecard_schema_version="2.0",
        dimensions=dimensions,
    )
