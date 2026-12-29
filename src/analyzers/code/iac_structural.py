from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

import yaml

from src.analyzers.code.base import SKIP_DIRS

_K8S_KINDS = frozenset({"Deployment", "Service", "StatefulSet", "Ingress", "CronJob"})

_DOCKER_FROM_RE = re.compile(
    r"^\s*FROM\s+(?:--platform=\S+\s+)?(\S+)(?:\s+[Aa][Ss]\s+([A-Za-z0-9_.-]+))?",
    re.MULTILINE | re.IGNORECASE,
)
_TF_RESOURCE_RE = re.compile(
    r'^\s*resource\s+"([^"]+)"\s+"([^"]+)"\s*\{',
    re.MULTILINE,
)
_TF_MODULE_RE = re.compile(
    r'^\s*module\s+"([^"]+)"\s*\{',
    re.MULTILINE,
)
_TF_DATA_RE = re.compile(
    r'^\s*data\s+"([^"]+)"\s+"([^"]+)"\s*\{',
    re.MULTILINE,
)
_TF_REF_RE = re.compile(
    r"\b(?:module\.([A-Za-z0-9_-]+)|data\.([A-Za-z0-9_-]+\.[A-Za-z0-9_-]+)|"
    r"([a-z][a-z0-9_]+_[a-z0-9_]+\.[A-Za-z0-9_-]+))\b"
)
_COMPOSE_NAME_RE = re.compile(
    r"^(?:docker-compose(?:\.[^/]+)?|compose(?:\.[^/]+)?)\.ya?ml$",
    re.IGNORECASE,
)
_DOCKERFILE_NAME_RE = re.compile(r"^Dockerfile(?:\.[^/]+)?$")


def _line_number_at(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _block_loc(lines: list[str], start_line: int) -> int:
    """Estimate line span of an HCL/brace block starting at 1-indexed `start_line`."""
    idx = max(0, start_line - 1)
    if idx >= len(lines):
        return 1
    depth = 0
    seen_open = False
    for cursor in range(idx, len(lines)):
        line = lines[cursor]
        for ch in line:
            if ch == "{":
                depth += 1
                seen_open = True
            elif ch == "}":
                depth -= 1
                if seen_open and depth <= 0:
                    return cursor - idx + 1
    return max(1, len(lines) - idx)


def _count_sloc(lines: list[str], comment_prefixes: tuple[str, ...] = ("#", "//")) -> int:
    return sum(
        1
        for line in lines
        if line.strip() and not line.strip().startswith(comment_prefixes)
    )


def _parse_dockerfile(rel_path: str, text: str) -> list[dict[str, Any]]:
    lines = text.splitlines()
    matches = list(_DOCKER_FROM_RE.finditer(text))
    components: list[dict[str, Any]] = []
    for idx, m in enumerate(matches):
        base_image = m.group(1).strip()
        stage = (m.group(2) or "").strip()
        start_line = _line_number_at(text, m.start())
        next_line = (
            _line_number_at(text, matches[idx + 1].start())
            if idx + 1 < len(matches)
            else len(lines) + 1
        )
        stage_loc = max(1, next_line - start_line)
        name = stage or f"{Path(rel_path).name}:{base_image}"
        deps: list[str] = []
        if base_image.lower() != "scratch":
            for prev in components:
                if prev.get("stage") and prev["stage"] == base_image:
                    deps.append(prev["name"])
        components.append({
            "name": name,
            "type": "CONTAINER_IMAGE",
            "file": rel_path,
            "line": start_line,
            "loc": stage_loc,
            "ecosystem": "infra_devops",
            "base_image": base_image,
            "stage": stage,
            "dependencies": sorted(set(deps)),
        })
    return components


def _parse_docker_compose(rel_path: str, text: str) -> list[dict[str, Any]]:
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError:
        return []
    if not isinstance(data, dict):
        return []
    services = data.get("services")
    if not isinstance(services, dict):
        return []

    lines = text.splitlines()
    components: list[dict[str, Any]] = []
    for svc_name in sorted(services.keys(), key=str):
        svc_cfg = services[svc_name]
        if not isinstance(svc_cfg, dict):
            continue
        pattern = re.compile(rf"^\s{{2}}{re.escape(str(svc_name))}\s*:", re.MULTILINE)
        match = pattern.search(text)
        start_line = _line_number_at(text, match.start()) if match else 1
        deps_raw = svc_cfg.get("depends_on")
        deps: list[str] = []
        if isinstance(deps_raw, list):
            deps = [str(d) for d in deps_raw if isinstance(d, (str, int))]
        elif isinstance(deps_raw, dict):
            deps = [str(k) for k in deps_raw]
        comp: dict[str, Any] = {
            "name": str(svc_name),
            "type": "IAC_SERVICE",
            "file": rel_path,
            "line": start_line,
            "loc": max(1, len(yaml.safe_dump(svc_cfg).splitlines())),
            "ecosystem": "infra_devops",
            "dependencies": sorted(set(deps)),
        }
        if svc_cfg.get("image"):
            comp["image"] = str(svc_cfg["image"])
        if start_line > len(lines):
            comp["line"] = 1
        components.append(comp)
    return components


def _parse_helm_chart(rel_path: str, text: str) -> list[dict[str, Any]]:
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError:
        return []
    if not isinstance(data, dict) or not data.get("name"):
        return []
    chart_name = str(data["name"]).strip()
    deps: list[str] = []
    raw_deps = data.get("dependencies")
    if isinstance(raw_deps, list):
        for item in raw_deps:
            if isinstance(item, dict) and item.get("name"):
                deps.append(str(item["name"]))
    return [{
        "name": chart_name,
        "type": "HELM_CHART",
        "file": rel_path,
        "line": 1,
        "loc": max(1, len(text.splitlines())),
        "ecosystem": "infra_devops",
        "chart_version": str(data.get("version", "")),
        "app_version": str(data.get("appVersion", "")),
        "dependencies": sorted(set(deps)),
    }]


def _parse_kubernetes_yaml(rel_path: str, text: str) -> list[dict[str, Any]]:
    try:
        docs = list(yaml.safe_load_all(text))
    except yaml.YAMLError:
        return []

    components: list[dict[str, Any]] = []
    doc_starts = [1]
    for m in re.finditer(r"^---\s*$", text, re.MULTILINE):
        doc_starts.append(_line_number_at(text, m.end()) + 1)
    total_lines = max(1, len(text.splitlines()))

    for idx, doc in enumerate(docs):
        if not isinstance(doc, dict):
            continue
        kind = str(doc.get("kind", "")).strip()
        if kind not in _K8S_KINDS:
            continue
        meta = doc.get("metadata") if isinstance(doc.get("metadata"), dict) else {}
        res_name = str(meta.get("name") or f"{kind}-{idx + 1}").strip()
        api_version = str(doc.get("apiVersion", "")).strip()
        # Require k8s-like apiVersion or metadata to avoid false positives on generic YAML
        if not api_version and not meta:
            continue
        start_line = doc_starts[idx] if idx < len(doc_starts) else 1
        start_line = min(start_line, total_lines)
        loc = max(1, len(yaml.safe_dump(doc).splitlines()))
        components.append({
            "name": f"{kind}/{res_name}",
            "type": "IAC_RESOURCE",
            "file": rel_path,
            "line": start_line,
            "loc": loc,
            "ecosystem": "infra_devops",
            "kind": kind,
            "dependencies": [],
        })
    return components


def _parse_terraform(rel_path: str, text: str) -> list[dict[str, Any]]:
    lines = text.splitlines()
    blocks: list[tuple[int, str, str, str]] = []

    for m in _TF_RESOURCE_RE.finditer(text):
        r_type, r_name = m.group(1), m.group(2)
        blocks.append((_line_number_at(text, m.start()), f"{r_type}.{r_name}", "resource", r_type))
    for m in _TF_MODULE_RE.finditer(text):
        m_name = m.group(1)
        blocks.append((_line_number_at(text, m.start()), f"module.{m_name}", "module", "module"))
    for m in _TF_DATA_RE.finditer(text):
        d_type, d_name = m.group(1), m.group(2)
        blocks.append((_line_number_at(text, m.start()), f"data.{d_type}.{d_name}", "data", d_type))

    blocks.sort(key=lambda b: (b[0], b[1]))
    known_names = {b[1] for b in blocks}
    components: list[dict[str, Any]] = []
    for start_line, name, block_kind, tf_type in blocks:
        loc = _block_loc(lines, start_line)
        body = "\n".join(lines[start_line - 1 : start_line - 1 + loc])
        deps: set[str] = set()
        for ref_m in _TF_REF_RE.finditer(body):
            cand = (
                f"module.{ref_m.group(1)}"
                if ref_m.group(1)
                else (f"data.{ref_m.group(2)}" if ref_m.group(2) else ref_m.group(3))
            )
            if cand and cand != name and cand in known_names:
                deps.add(cand)
        components.append({
            "name": name,
            "type": "IAC_RESOURCE",
            "file": rel_path,
            "line": start_line,
            "loc": loc,
            "ecosystem": "infra_devops",
            "kind": f"terraform_{block_kind}",
            "resource_type": tf_type,
            "dependencies": sorted(deps),
        })
    return components


def analyze_iac_structural(target_dir: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """
    Extract structured Container, Docker Compose, Helm, Kubernetes, and Terraform
    architectural components with file, line, LOC, and dependency metadata.
    """
    components: list[dict[str, Any]] = []
    total_loc = 0
    total_sloc = 0
    files_analyzed = 0
    iac_counts: dict[str, int] = {
        "dockerfiles": 0,
        "compose_files": 0,
        "helm_charts": 0,
        "kubernetes_manifests": 0,
        "terraform_files": 0,
    }

    for root, dirnames, filenames in os.walk(target_dir):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        root_path = Path(root)
        for fname in sorted(filenames):
            fpath = root_path / fname
            rel_path = str(fpath.relative_to(target_dir)).replace("\\", "/")
            if rel_path.startswith(".github/workflows/"):
                continue

            matched_kind = ""
            if _DOCKERFILE_NAME_RE.match(fname):
                matched_kind = "dockerfile"
            elif _COMPOSE_NAME_RE.match(fname):
                matched_kind = "compose"
            elif fname.lower() in ("chart.yaml", "chart.yml"):
                matched_kind = "helm"
            elif fpath.suffix.lower() == ".tf":
                matched_kind = "terraform"
            elif fpath.suffix.lower() in (".yml", ".yaml"):
                matched_kind = "yaml"

            if not matched_kind:
                continue

            try:
                text = fpath.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue

            extracted: list[dict[str, Any]] = []
            if matched_kind == "dockerfile":
                extracted = _parse_dockerfile(rel_path, text)
                iac_counts["dockerfiles"] += 1
            elif matched_kind == "compose":
                extracted = _parse_docker_compose(rel_path, text)
                iac_counts["compose_files"] += 1
            elif matched_kind == "helm":
                extracted = _parse_helm_chart(rel_path, text)
                iac_counts["helm_charts"] += 1
            elif matched_kind == "terraform":
                extracted = _parse_terraform(rel_path, text)
                iac_counts["terraform_files"] += 1
            elif matched_kind == "yaml" and any(k in text for k in _K8S_KINDS):
                # Only treat generic YAML as IaC if it contains recognized K8s resource kinds
                extracted = _parse_kubernetes_yaml(rel_path, text)
                if extracted:
                    iac_counts["kubernetes_manifests"] += 1

            if extracted or matched_kind != "yaml":
                lines = text.splitlines()
                files_analyzed += 1
                total_loc += len(lines)
                total_sloc += _count_sloc(lines)
                components.extend(extracted)

    components.sort(key=lambda c: (c["file"], c["line"], c["type"], c["name"]))
    metrics: dict[str, Any] = {
        "files_analyzed": files_analyzed,
        "loc": total_loc,
        "sloc": total_sloc,
        "component_count": len(components),
        "iac_counts": dict(sorted(iac_counts.items())),
    }
    return components, metrics
