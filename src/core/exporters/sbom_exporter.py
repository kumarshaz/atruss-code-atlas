from __future__ import annotations

import hashlib
import json
import re
import uuid
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from src.models.artifacts import DependencyRecord, PipelineWorkflow, VulnerabilityRecord

_CDX_SEVERITIES = frozenset({"critical", "high", "medium", "low", "info", "none", "unknown"})
_SPDX_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.+-]*$")


def _deterministic_serial_number(
    repo_name: str,
    sha: str,
    dependencies: list[DependencyRecord],
    extra_purls: Sequence[str] = (),
) -> str:
    """Compute a deterministic CycloneDX URN UUID from SHA-256 of repo + sha + sorted PURLs."""
    sorted_purls = sorted(
        {*(d.purl for d in dependencies if d.purl), *(p for p in extra_purls if p)}
    )
    seed = "|".join([repo_name, sha, *sorted_purls])
    digest = hashlib.sha256(seed.encode("utf-8")).digest()
    deterministic_uuid = uuid.UUID(bytes=digest[:16], version=4)
    return f"urn:uuid:{deterministic_uuid}"


def _component_bom_ref(dep: DependencyRecord) -> str:
    if dep.purl:
        return dep.purl
    ver = f"@{dep.version}" if dep.version else ""
    return f"pkg:{dep.ecosystem.lower()}/{dep.name}{ver}"


def _license_entry(raw_license: str) -> dict[str, Any]:
    cleaned = raw_license.strip()
    if _SPDX_ID_RE.match(cleaned):
        return {"license": {"id": cleaned}}
    return {"license": {"name": cleaned}}


def _cdx_severity(raw_severity: str) -> str:
    low = raw_severity.strip().lower()
    if low == "moderate":
        return "medium"
    return low if low in _CDX_SEVERITIES else "unknown"


def _field(obj: Any, key: str, default: Any = None) -> Any:
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def _parse_github_action_uses(raw_uses: Any) -> tuple[str, str, str] | None:
    """Parse a GitHub Actions `uses:` reference into (action_path, ref, purl)."""
    if not isinstance(raw_uses, str):
        return None
    cleaned = raw_uses.split("#", 1)[0].strip().strip("\"'")
    if not cleaned or "@" not in cleaned:
        return None
    if cleaned.startswith(("./", "../", "docker://")) or "${{" in cleaned:
        return None
    action_path, ref = cleaned.rsplit("@", 1)
    action_path = action_path.strip().strip("/")
    ref = ref.strip()
    if not action_path or not ref or "/" not in action_path:
        return None
    parts = [p for p in action_path.split("/") if p]
    if len(parts) < 2:
        return None
    normalized_path = "/".join(parts)
    purl = f"pkg:githubactions/{normalized_path}@{ref}"
    return normalized_path, ref, purl


def _extract_github_action_components(
    workflows: Sequence[PipelineWorkflow | dict[str, Any]] | None,
) -> dict[str, dict[str, Any]]:
    """Extract deterministic GitHub Actions components keyed by `pkg:githubactions/...` PURL."""
    if not workflows:
        return {}
    actions: dict[str, dict[str, Any]] = {}

    def _record_use(raw_uses: Any, wf_label: str) -> None:
        parsed = _parse_github_action_uses(raw_uses)
        if parsed is None:
            return
        action_path, ref, purl = parsed
        entry = actions.get(purl)
        if entry is None:
            entry = {
                "name": action_path,
                "version": ref,
                "purl": purl,
                "workflows": set(),
            }
            actions[purl] = entry
        if wf_label:
            entry["workflows"].add(wf_label)

    for wf in workflows:
        wf_label = str(_field(wf, "path") or _field(wf, "id") or _field(wf, "name") or "").strip()
        jobs = _field(wf, "jobs") or {}
        if isinstance(jobs, dict):
            for job_cfg in jobs.values():
                if not isinstance(job_cfg, dict):
                    continue
                _record_use(job_cfg.get("uses"), wf_label)
                steps = job_cfg.get("steps") or []
                if isinstance(steps, list):
                    for step in steps:
                        if isinstance(step, dict):
                            _record_use(step.get("uses"), wf_label)
        job_nodes = _field(wf, "job_nodes") or []
        if isinstance(job_nodes, list):
            for node in job_nodes:
                if not isinstance(node, dict):
                    continue
                _record_use(node.get("uses"), wf_label)
                steps = node.get("steps") or []
                if isinstance(steps, list):
                    for step in steps:
                        if isinstance(step, dict):
                            _record_use(step.get("uses"), wf_label)

    return actions


def _strip_purl_version(purl: str) -> str:
    if not purl or "/" not in purl:
        return purl
    head, tail = purl.rsplit("/", 1)
    if "@" in tail:
        return f"{head}/{tail.rsplit('@', 1)[0]}"
    return purl


def build_cyclonedx_sbom(
    repo_name: str,
    sha: str,
    dependencies: list[DependencyRecord],
    vulnerabilities: list[VulnerabilityRecord],
    workflows: Sequence[PipelineWorkflow | dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """
    Build a deterministic CycloneDX v1.6 JSON BOM dictionary from parsed dependencies,
    OSV vulnerability findings, and optional CI workflows (`pkg:githubactions/...`)
    without wall-clock timestamps.
    """
    safe_sha = sha or "unknown"
    root_ref = (
        f"pkg:github/{repo_name}@{safe_sha}"
        if "/" in repo_name
        else f"app:{repo_name}@{safe_sha}"
    )

    grouped: dict[str, dict[str, Any]] = {}
    sorted_deps = sorted(
        dependencies,
        key=lambda d: (d.purl, d.name, d.version, d.manifest_file, d.line),
    )
    for dep in sorted_deps:
        ref = _component_bom_ref(dep)
        existing = grouped.get(ref)
        if existing is None:
            grouped[ref] = {
                "ref": ref,
                "name": dep.name,
                "version": dep.version,
                "ecosystem": dep.ecosystem,
                "purl": dep.purl,
                "is_direct": dep.is_direct,
                "license": dep.license,
                "manifests": {dep.manifest_file} if dep.manifest_file else set(),
                "depends_on": {d.strip() for d in dep.depends_on if d and d.strip()},
            }
        else:
            existing["is_direct"] = existing["is_direct"] or dep.is_direct
            if not existing["version"] and dep.version:
                existing["version"] = dep.version
            if not existing["license"] and dep.license:
                existing["license"] = dep.license
            if dep.manifest_file:
                existing["manifests"].add(dep.manifest_file)
            existing["depends_on"].update(d.strip() for d in dep.depends_on if d and d.strip())

    # Build lookup indices for resolving depends_on entries (exact PURL, unversioned PURL, name)
    unver_purl_to_refs: dict[str, list[str]] = {}
    name_to_refs: dict[tuple[str, str], list[str]] = {}
    bare_name_to_refs: dict[str, list[str]] = {}
    for ref in sorted(grouped):
        item = grouped[ref]
        if item["purl"]:
            unver_purl_to_refs.setdefault(_strip_purl_version(item["purl"]), []).append(ref)
        eco_low = str(item["ecosystem"]).strip().lower()
        name_low = str(item["name"]).strip().lower()
        name_to_refs.setdefault((eco_low, name_low), []).append(ref)
        bare_name_to_refs.setdefault(name_low, []).append(ref)

    def _resolve_dep_target(owner_ref: str, owner_eco: str, raw_target: str) -> str | None:
        if not raw_target or raw_target == owner_ref:
            return None
        if raw_target in grouped:
            return raw_target
        if raw_target in unver_purl_to_refs:
            candidate = unver_purl_to_refs[raw_target][0]
            return candidate if candidate != owner_ref else None
        if raw_target.startswith("pkg:"):
            unver = _strip_purl_version(raw_target)
            if unver in unver_purl_to_refs:
                candidate = unver_purl_to_refs[unver][0]
                return candidate if candidate != owner_ref else None
            return raw_target
        eco_key = (owner_eco.strip().lower(), raw_target.strip().lower())
        if eco_key in name_to_refs:
            candidate = name_to_refs[eco_key][0]
            return candidate if candidate != owner_ref else None
        bare_key = raw_target.strip().lower()
        if bare_key in bare_name_to_refs:
            candidate = bare_name_to_refs[bare_key][0]
            return candidate if candidate != owner_ref else None
        return None

    components: list[dict[str, Any]] = []
    direct_refs: list[str] = []
    dep_edges: dict[str, list[str]] = {}

    for ref in sorted(grouped):
        item = grouped[ref]
        if item["is_direct"]:
            direct_refs.append(ref)

        comp: dict[str, Any] = {
            "type": "library",
            "bom-ref": ref,
            "name": item["name"],
        }
        if item["version"]:
            comp["version"] = item["version"]
        if item["purl"]:
            comp["purl"] = item["purl"]
        comp["scope"] = "required" if item["is_direct"] else "optional"
        if item["license"]:
            comp["licenses"] = [_license_entry(item["license"])]
        comp["properties"] = [
            {"name": "atruss:ecosystem", "value": item["ecosystem"]},
            {"name": "atruss:is_direct", "value": "true" if item["is_direct"] else "false"},
            {
                "name": "atruss:manifest_files",
                "value": ",".join(sorted(item["manifests"])),
            },
        ]
        components.append(comp)

        resolved_deps: set[str] = set()
        for raw_target in item["depends_on"]:
            resolved = _resolve_dep_target(ref, item["ecosystem"], raw_target)
            if resolved and resolved != ref:
                resolved_deps.add(resolved)
        dep_edges[ref] = sorted(resolved_deps)

    action_components = _extract_github_action_components(workflows)
    for action_purl in sorted(action_components):
        if action_purl in dep_edges:
            continue
        act = action_components[action_purl]
        direct_refs.append(action_purl)
        components.append(
            {
                "type": "library",
                "bom-ref": action_purl,
                "name": act["name"],
                "version": act["version"],
                "purl": action_purl,
                "scope": "required",
                "properties": [
                    {"name": "atruss:ecosystem", "value": "githubactions"},
                    {"name": "atruss:is_direct", "value": "true"},
                    {
                        "name": "atruss:workflow_files",
                        "value": ",".join(sorted(act["workflows"])),
                    },
                ],
            }
        )
        dep_edges[action_purl] = []

    components.sort(key=lambda c: str(c["bom-ref"]))

    dep_graph: list[dict[str, Any]] = [
        {"ref": root_ref, "dependsOn": sorted(set(direct_refs))},
        *[{"ref": ref, "dependsOn": dep_edges[ref]} for ref in sorted(dep_edges)],
    ]

    cdx_vulns: list[dict[str, Any]] = []
    seen_vulns: set[tuple[str, str]] = set()
    for vuln in sorted(
        vulnerabilities,
        key=lambda v: (v.id, v.purl, v.manifest_file, v.line),
    ):
        target_ref = vuln.purl if vuln.purl in grouped else (
            vuln.purl or f"pkg:unknown/{vuln.package}"
        )
        dedup_key = (vuln.id, target_ref)
        if dedup_key in seen_vulns:
            continue
        seen_vulns.add(dedup_key)

        rating: dict[str, Any] = {"severity": _cdx_severity(vuln.severity)}
        if vuln.cvss_score is not None:
            rating["score"] = vuln.cvss_score
            rating["method"] = "CVSSv3"

        affect_entry: dict[str, Any] = {"ref": target_ref}
        if vuln.installed_version:
            affect_entry["versions"] = [
                {"version": vuln.installed_version, "status": "affected"}
            ]

        props: list[dict[str, str]] = [
            {"name": "atruss:reachability", "value": vuln.reachability},
        ]
        if vuln.fixed_version:
            props.append({"name": "atruss:fixed_version", "value": vuln.fixed_version})
        if vuln.manifest_file:
            props.append({"name": "atruss:manifest_file", "value": vuln.manifest_file})

        vuln_obj: dict[str, Any] = {
            "id": vuln.id,
            "source": {
                "name": "OSV",
                "url": f"https://osv.dev/vulnerability/{vuln.id}",
            },
            "ratings": [rating],
            "affects": [affect_entry],
            "properties": props,
        }
        if vuln.summary:
            vuln_obj["description"] = vuln.summary
        if vuln.fixed_version:
            vuln_obj["recommendation"] = (
                f"Upgrade {vuln.package} to version {vuln.fixed_version} or later."
            )
        cdx_vulns.append(vuln_obj)

    return {
        "$schema": "http://cyclonedx.org/schema/bom-1.6.schema.json",
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "serialNumber": _deterministic_serial_number(
            repo_name,
            safe_sha,
            dependencies,
            extra_purls=sorted(action_components),
        ),
        "version": 1,
        "metadata": {
            "tools": {
                "components": [
                    {
                        "type": "application",
                        "name": "atruss-code-atlas",
                        "version": "0.1.0",
                    }
                ]
            },
            "component": {
                "type": "application",
                "bom-ref": root_ref,
                "name": repo_name,
                "version": safe_sha,
            },
        },
        "components": components,
        "dependencies": dep_graph,
        "vulnerabilities": cdx_vulns,
    }


def export_cyclonedx_sbom(
    repo_name: str,
    sha: str,
    dependencies: list[DependencyRecord],
    vulnerabilities: list[VulnerabilityRecord],
    output_path: Path | str | None = None,
    *,
    output_dir: Path | str | None = None,
    workflows: Sequence[PipelineWorkflow | dict[str, Any]] | None = None,
) -> Path:
    """
    Serialize a deterministic CycloneDX v1.6 SBOM JSON artifact to `output_path`
    (or `{output_dir}/{safe_repo}.cdx.json` when a directory is supplied).
    """
    sbom = build_cyclonedx_sbom(
        repo_name,
        sha,
        dependencies,
        vulnerabilities,
        workflows=workflows,
    )
    safe_repo = repo_name.replace("/", "-").replace("\\", "-")

    if output_path is not None:
        target = Path(output_path)
        if target.suffix.lower() != ".json":
            target = target / f"{safe_repo}.cdx.json"
    elif output_dir is not None:
        target = Path(output_dir) / f"{safe_repo}.cdx.json"
    else:
        target = Path("exports") / "sbom" / f"{safe_repo}.cdx.json"

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(sbom, indent=2) + "\n", encoding="utf-8")
    return target


class SBOMExporter:
    """Thin wrapper around CycloneDX v1.6 SBOM builder and JSON file exporter."""

    def build(
        self,
        repo_name: str,
        sha: str,
        dependencies: list[DependencyRecord],
        vulnerabilities: list[VulnerabilityRecord],
        workflows: Sequence[PipelineWorkflow | dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        return build_cyclonedx_sbom(
            repo_name,
            sha,
            dependencies,
            vulnerabilities,
            workflows=workflows,
        )

    def export(
        self,
        repo_name: str,
        sha: str,
        dependencies: list[DependencyRecord],
        vulnerabilities: list[VulnerabilityRecord],
        output_path: Path | str,
        workflows: Sequence[PipelineWorkflow | dict[str, Any]] | None = None,
    ) -> Path:
        return export_cyclonedx_sbom(
            repo_name,
            sha,
            dependencies,
            vulnerabilities,
            output_path,
            workflows=workflows,
        )
