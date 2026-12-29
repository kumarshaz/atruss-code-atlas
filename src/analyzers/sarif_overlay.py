from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from src.models.artifacts import ExternalSarifFinding

logger = logging.getLogger(__name__)

_SEVERITY_ORDER = ("CRITICAL", "HIGH", "MEDIUM", "LOW")
_SEVERITY_RANK = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1}


def _norm_path(raw: str) -> str:
    cleaned = str(raw or "").strip().replace("\\", "/")
    if cleaned.startswith("file://"):
        cleaned = cleaned[7:]
    while cleaned.startswith("./"):
        cleaned = cleaned[2:]
    return cleaned


def _severity_from_cvss(raw_val: Any) -> str | None:
    try:
        score = float(raw_val)
    except (TypeError, ValueError):
        return None
    if score >= 9.0:
        return "CRITICAL"
    if score >= 7.0:
        return "HIGH"
    if score >= 4.0:
        return "MEDIUM"
    if score > 0.0:
        return "LOW"
    return None


def _normalize_sarif_severity(
    result: dict[str, Any],
    rule_meta: dict[str, Any],
) -> str:
    res_props = result.get("properties") if isinstance(result.get("properties"), dict) else {}
    rule_props = (
        rule_meta.get("properties") if isinstance(rule_meta.get("properties"), dict) else {}
    )

    for props in (res_props, rule_props):
        if "security-severity" in props:
            mapped = _severity_from_cvss(props.get("security-severity"))
            if mapped:
                return mapped

    for props in (res_props, rule_props):
        for sev_key in ("severity", "problem.severity"):
            raw_sev = str(props.get(sev_key, "")).strip().upper()
            if raw_sev in _SEVERITY_RANK:
                return raw_sev
            if raw_sev == "ERROR":
                return "HIGH"
            if raw_sev == "WARNING":
                return "MEDIUM"
            if raw_sev in {"NOTE", "INFO", "INFORMATIONAL", "NONE"}:
                return "LOW"

    level = str(result.get("level") or "").strip().lower()
    if not level:
        default_cfg = rule_meta.get("defaultConfiguration")
        if isinstance(default_cfg, dict):
            level = str(default_cfg.get("level") or "").strip().lower()

    if level == "error":
        return "HIGH"
    if level == "warning":
        return "MEDIUM"
    if level in {"note", "none"}:
        return "LOW"
    return "MEDIUM"


def _extract_location(result: dict[str, Any]) -> tuple[str, int, int]:
    locations = result.get("locations")
    if not isinstance(locations, list) or not locations:
        return "", 1, 1
    first = locations[0]
    if not isinstance(first, dict):
        return "", 1, 1
    phys = first.get("physicalLocation")
    if not isinstance(phys, dict):
        return "", 1, 1
    art_loc = phys.get("artifactLocation")
    uri = _norm_path(art_loc.get("uri", "")) if isinstance(art_loc, dict) else ""
    region = phys.get("region") if isinstance(phys.get("region"), dict) else {}
    try:
        start_line = max(1, int(region.get("startLine", 1) or 1))
    except (TypeError, ValueError):
        start_line = 1
    try:
        end_line = max(start_line, int(region.get("endLine", start_line) or start_line))
    except (TypeError, ValueError):
        end_line = start_line
    return uri, start_line, end_line


def _match_component(
    file_source: str,
    start_line: int,
    components: list[dict[str, Any]],
) -> dict[str, Any] | None:
    if not file_source or not components:
        return None
    norm = _norm_path(file_source)
    exact: list[dict[str, Any]] = []
    suffix: list[tuple[int, dict[str, Any]]] = []

    for comp in components:
        if not isinstance(comp, dict):
            continue
        comp_file = _norm_path(
            str(comp.get("file") or comp.get("file_source") or comp.get("path") or "")
        )
        if not comp_file:
            continue
        if comp_file == norm:
            exact.append(comp)
        elif norm.endswith(f"/{comp_file}") or comp_file.endswith(f"/{norm}"):
            suffix.append((min(len(comp_file), len(norm)), comp))

    candidates: list[dict[str, Any]]
    if exact:
        candidates = exact
    elif suffix:
        best_len = max(length for length, _ in suffix)
        candidates = [comp for length, comp in suffix if length == best_len]
    else:
        return None

    # Prefer a component whose declared line span contains start_line, then highest pagerank.
    def _rank(comp: dict[str, Any]) -> tuple[int, float, str]:
        try:
            c_start = int(comp.get("start_line") or comp.get("line") or 0)
            c_end = int(comp.get("end_line") or 0)
        except (TypeError, ValueError):
            c_start, c_end = 0, 0
        in_span = 1 if (c_start > 0 and c_end >= c_start and c_start <= start_line <= c_end) else 0
        try:
            pr = float(comp.get("pagerank", 0.0) or 0.0)
        except (TypeError, ValueError):
            pr = 0.0
        return (in_span, pr, str(comp.get("name", "")))

    return max(candidates, key=_rank)


def _lookup_blast_radius_metrics(
    comp: dict[str, Any] | None,
    file_source: str,
    blast_radius: dict[str, Any] | None,
    c2c_downstream_counts: dict[str, int],
) -> tuple[float, int]:
    comp_name = str(comp.get("name", "")) if comp else ""
    comp_file = (
        _norm_path(str(comp.get("file") or comp.get("file_source") or comp.get("path") or ""))
        if comp
        else ""
    )

    pagerank = 0.0
    blast_count = 0

    if isinstance(blast_radius, dict):
        pr_map = (
            blast_radius.get("pagerank")
            if isinstance(blast_radius.get("pagerank"), dict)
            else {}
        )
        di_map = (
            blast_radius.get("downstream_impact")
            if isinstance(blast_radius.get("downstream_impact"), dict)
            else {}
        )
        for key in (comp_name, comp_file, file_source):
            if key and key in pr_map:
                try:
                    pagerank = float(pr_map[key])
                    break
                except (TypeError, ValueError):
                    continue
        for key in (comp_name, comp_file, file_source):
            if key and key in di_map:
                val = di_map[key]
                blast_count = len(val) if isinstance(val, list) else int(val or 0)
                break

    if pagerank == 0.0 and comp is not None:
        try:
            pagerank = float(comp.get("pagerank", 0.0) or 0.0)
        except (TypeError, ValueError):
            pagerank = 0.0

    if blast_count == 0 and comp is not None:
        try:
            blast_count = int(comp.get("blast_radius_count", 0) or 0)
        except (TypeError, ValueError):
            blast_count = 0

    if blast_count == 0:
        for key in (comp_name, comp_file, file_source):
            if key and key in c2c_downstream_counts:
                blast_count = c2c_downstream_counts[key]
                break

    return round(pagerank, 6), max(0, int(blast_count))


def _build_c2c_downstream_counts(code_to_cloud_edges: list[Any] | None) -> dict[str, int]:
    if not code_to_cloud_edges:
        return {}
    targets_by_source: dict[str, set[str]] = {}
    for edge in code_to_cloud_edges:
        if isinstance(edge, dict):
            src = str(edge.get("source", "")).strip()
            dst = str(edge.get("target", "")).strip()
        else:
            src = str(getattr(edge, "source", "")).strip()
            dst = str(getattr(edge, "target", "")).strip()
        if src and dst:
            targets_by_source.setdefault(src, set()).add(dst)
    return {src: len(dsts) for src, dsts in targets_by_source.items()}


def apply_sarif_overlay(
    sarif_paths: list[Path],
    components: list[dict[str, Any]],
    blast_radius: dict[str, Any] | None = None,
    code_to_cloud_edges: list[Any] | None = None,
) -> dict[str, Any]:
    """
    Passively ingest one or more OASIS SARIF v2.1.0 files (CodeQL, Semgrep, Trivy,
    Gitleaks, Snyk, etc.) and project external findings onto matching
    `ArchitectureComponent` nodes, architectural layers, PageRank centrality, and
    blast-radius counts.
    """
    if not sarif_paths:
        return {
            "enabled": False,
            "tools": [],
            "total_findings": 0,
            "severity_counts": {},
            "by_component": {},
            "findings": [],
        }

    c2c_downstream = _build_c2c_downstream_counts(code_to_cloud_edges)
    seen_keys: set[tuple[str, str, str, int, str]] = set()
    parsed_findings: list[ExternalSarifFinding] = []
    tools_seen: set[str] = set()

    for raw_path in sorted((Path(p) for p in sarif_paths), key=lambda p: p.as_posix()):
        if not raw_path.exists() or not raw_path.is_file():
            logger.warning("SARIF overlay file not found: %s", raw_path)
            continue
        try:
            payload = json.loads(raw_path.read_text(encoding="utf-8", errors="replace"))
        except (OSError, json.JSONDecodeError) as exc:
            logger.warning("Failed to parse SARIF file %s: %s", raw_path, exc)
            continue
        if not isinstance(payload, dict):
            continue

        runs = payload.get("runs")
        if not isinstance(runs, list):
            continue

        for run in runs:
            if not isinstance(run, dict):
                continue
            tool_obj = run.get("tool") if isinstance(run.get("tool"), dict) else {}
            driver = tool_obj.get("driver") if isinstance(tool_obj.get("driver"), dict) else {}
            source_tool = str(driver.get("name") or raw_path.stem).strip()
            tools_seen.add(source_tool)

            rule_map: dict[str, dict[str, Any]] = {}
            for r in driver.get("rules", []) if isinstance(driver.get("rules"), list) else []:
                if isinstance(r, dict) and r.get("id"):
                    rule_map[str(r["id"])] = r
            for ext in (
                tool_obj.get("extensions", [])
                if isinstance(tool_obj.get("extensions"), list)
                else []
            ):
                if isinstance(ext, dict):
                    for r in ext.get("rules", []) if isinstance(ext.get("rules"), list) else []:
                        if isinstance(r, dict) and r.get("id"):
                            rule_map[str(r["id"])] = r

            for result in run.get("results", []) if isinstance(run.get("results"), list) else []:
                if not isinstance(result, dict):
                    continue
                rule_id = str(result.get("ruleId") or "").strip()
                rule_meta = rule_map.get(rule_id, {})
                severity = _normalize_sarif_severity(result, rule_meta)

                msg_obj = result.get("message") if isinstance(result.get("message"), dict) else {}
                short_desc = (
                    rule_meta.get("shortDescription")
                    if isinstance(rule_meta.get("shortDescription"), dict)
                    else {}
                )
                message = str(
                    msg_obj.get("text")
                    or msg_obj.get("markdown")
                    or short_desc.get("text")
                    or rule_id
                ).strip()

                file_source, start_line, end_line = _extract_location(result)
                dedup_key = (source_tool, rule_id, file_source, start_line, message)
                if dedup_key in seen_keys:
                    continue
                seen_keys.add(dedup_key)

                matched_comp = _match_component(file_source, start_line, components)
                mapped_component = str(matched_comp.get("name", "")) if matched_comp else ""
                mapped_layer = str(matched_comp.get("layer", "")) if matched_comp else ""
                pagerank, blast_count = _lookup_blast_radius_metrics(
                    matched_comp, file_source, blast_radius, c2c_downstream
                )

                if matched_comp is not None:
                    matched_comp["external_sarif_count"] = (
                        int(matched_comp.get("external_sarif_count", 0) or 0) + 1
                    )
                    prev_sev = str(matched_comp.get("external_sarif_max_severity", "")).upper()
                    if _SEVERITY_RANK.get(severity, 0) > _SEVERITY_RANK.get(prev_sev, 0):
                        matched_comp["external_sarif_max_severity"] = severity

                parsed_findings.append(
                    ExternalSarifFinding(
                        source_tool=source_tool,
                        rule_id=rule_id,
                        severity=severity,
                        message=message,
                        file_source=file_source,
                        start_line=start_line,
                        end_line=end_line,
                        mapped_component=mapped_component,
                        mapped_layer=mapped_layer,
                        blast_radius_count=blast_count,
                        pagerank=pagerank,
                    )
                )

    parsed_findings.sort(
        key=lambda f: (
            -_SEVERITY_RANK.get(f.severity, 0),
            -f.pagerank,
            -f.blast_radius_count,
            f.source_tool,
            f.rule_id,
            f.file_source,
            f.start_line,
            f.message,
        )
    )

    severity_counts = {sev: 0 for sev in _SEVERITY_ORDER}
    by_component_raw: dict[str, dict[str, Any]] = {}
    for finding in parsed_findings:
        sev_key = finding.severity if finding.severity in severity_counts else "MEDIUM"
        severity_counts[sev_key] += 1
        if finding.mapped_component:
            entry = by_component_raw.setdefault(
                finding.mapped_component,
                {
                    "count": 0,
                    "max_severity": finding.severity,
                    "layer": finding.mapped_layer,
                    "pagerank": finding.pagerank,
                    "blast_radius_count": finding.blast_radius_count,
                    "tools": set(),
                },
            )
            entry["count"] += 1
            if _SEVERITY_RANK.get(finding.severity, 0) > _SEVERITY_RANK.get(
                entry["max_severity"], 0
            ):
                entry["max_severity"] = finding.severity
            entry["pagerank"] = max(entry["pagerank"], finding.pagerank)
            entry["blast_radius_count"] = max(
                entry["blast_radius_count"], finding.blast_radius_count
            )
            entry["tools"].add(finding.source_tool)

    by_component: dict[str, dict[str, Any]] = {
        comp_name: {
            "count": info["count"],
            "max_severity": info["max_severity"],
            "layer": info["layer"],
            "pagerank": info["pagerank"],
            "blast_radius_count": info["blast_radius_count"],
            "tools": sorted(info["tools"]),
        }
        for comp_name, info in sorted(by_component_raw.items())
    }

    return {
        "enabled": True,
        "tools": sorted(tools_seen),
        "total_findings": len(parsed_findings),
        "severity_counts": severity_counts,
        "by_component": by_component,
        "findings": [f.model_dump() for f in parsed_findings],
    }
