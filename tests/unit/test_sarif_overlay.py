from __future__ import annotations

import hashlib
import json
from pathlib import Path

from src.analyzers.sarif_overlay import apply_sarif_overlay
from src.models.artifacts import CodeToCloudEdge, ExternalSarifFinding


def _write_sarif(path: Path, payload: dict) -> Path:
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def test_sarif_overlay_disabled_when_no_paths() -> None:
    result = apply_sarif_overlay([], components=[])
    assert result == {
        "enabled": False,
        "tools": [],
        "total_findings": 0,
        "severity_counts": {},
        "by_component": {},
        "findings": [],
    }


def test_sarif_overlay_maps_multiple_tools_to_components_and_blast_radius(
    tmp_path: Path,
) -> None:
    codeql_sarif = _write_sarif(
        tmp_path / "codeql.sarif",
        {
            "version": "2.1.0",
            "runs": [
                {
                    "tool": {
                        "driver": {
                            "name": "CodeQL",
                            "rules": [
                                {
                                    "id": "py/sql-injection",
                                    "shortDescription": {"text": "SQL Injection"},
                                    "properties": {"security-severity": "9.3"},
                                }
                            ],
                        }
                    },
                    "results": [
                        {
                            "ruleId": "py/sql-injection",
                            "level": "error",
                            "message": {"text": "Query built from untrusted input."},
                            "locations": [
                                {
                                    "physicalLocation": {
                                        "artifactLocation": {"uri": "src/services/order_repo.py"},
                                        "region": {"startLine": 42, "endLine": 45},
                                    }
                                }
                            ],
                        }
                    ],
                }
            ],
        },
    )

    trivy_sarif = _write_sarif(
        tmp_path / "trivy.sarif",
        {
            "version": "2.1.0",
            "runs": [
                {
                    "tool": {
                        "driver": {
                            "name": "Trivy",
                            "rules": [
                                {
                                    "id": "DS002",
                                    "properties": {"security-severity": "7.5"},
                                }
                            ],
                        }
                    },
                    "results": [
                        {
                            "ruleId": "DS002",
                            "level": "warning",
                            "message": {"text": "Container runs as root."},
                            "locations": [
                                {
                                    "physicalLocation": {
                                        "artifactLocation": {"uri": "./Dockerfile"},
                                        "region": {"startLine": 1},
                                    }
                                }
                            ],
                        },
                        {
                            "ruleId": "PY001",
                            "level": "note",
                            "message": {"text": "Minor informational hint."},
                            "locations": [
                                {
                                    "physicalLocation": {
                                        "artifactLocation": {"uri": "file://src/api/routes.py"},
                                        "region": {"startLine": 10},
                                    }
                                }
                            ],
                        },
                    ],
                }
            ],
        },
    )

    components = [
        {
            "name": "OrderRepository",
            "file": "src/services/order_repo.py",
            "layer": "INFRASTRUCTURE",
            "start_line": 1,
            "end_line": 120,
        },
        {
            "name": "api_routes",
            "file": "src/api/routes.py",
            "layer": "PRESENTATION",
        },
    ]
    blast_radius = {
        "pagerank": {"OrderRepository": 0.42, "api_routes": 0.11},
        "downstream_impact": {"OrderRepository": ["a", "b", "c"], "api_routes": ["d"]},
    }
    c2c_edges = [
        CodeToCloudEdge(
            source="Dockerfile",
            source_type="container",
            target="ci.yml#build",
            target_type="ci_job",
            relationship="BUILT_BY",
            repo_scoped_target="demo:Dockerfile",
        ),
        CodeToCloudEdge(
            source="Dockerfile",
            source_type="container",
            target="prod",
            target_type="environment",
            relationship="DEPLOYS_TO",
            repo_scoped_target="demo:prod",
        ),
    ]

    overlay_a = apply_sarif_overlay(
        [trivy_sarif, codeql_sarif],
        components,
        blast_radius=blast_radius,
        code_to_cloud_edges=c2c_edges,
    )
    assert overlay_a["enabled"] is True
    assert overlay_a["tools"] == ["CodeQL", "Trivy"]
    assert overlay_a["total_findings"] == 3
    assert overlay_a["severity_counts"] == {
        "CRITICAL": 1,
        "HIGH": 1,
        "MEDIUM": 0,
        "LOW": 1,
    }

    findings = [ExternalSarifFinding(**item) for item in overlay_a["findings"]]
    assert [f.severity for f in findings] == ["CRITICAL", "HIGH", "LOW"]

    sqli = findings[0]
    assert sqli.source_tool == "CodeQL"
    assert sqli.mapped_component == "OrderRepository"
    assert sqli.mapped_layer == "INFRASTRUCTURE"
    assert sqli.pagerank == 0.42
    assert sqli.blast_radius_count == 3
    assert sqli.start_line == 42
    assert sqli.end_line == 45

    docker_finding = findings[1]
    assert docker_finding.source_tool == "Trivy"
    assert docker_finding.file_source == "Dockerfile"
    assert docker_finding.mapped_component == ""
    assert docker_finding.blast_radius_count == 2

    assert overlay_a["by_component"]["OrderRepository"] == {
        "count": 1,
        "max_severity": "CRITICAL",
        "layer": "INFRASTRUCTURE",
        "pagerank": 0.42,
        "blast_radius_count": 3,
        "tools": ["CodeQL"],
    }
    assert components[0]["external_sarif_count"] == 1
    assert components[0]["external_sarif_max_severity"] == "CRITICAL"

    # Input-order determinism check
    overlay_b = apply_sarif_overlay(
        [codeql_sarif, trivy_sarif],
        [
            {k: v for k, v in c.items() if not k.startswith("external_sarif_")}
            for c in components
        ],
        blast_radius=blast_radius,
        code_to_cloud_edges=c2c_edges,
    )
    assert hashlib.sha256(json.dumps(overlay_a, sort_keys=True).encode()).hexdigest() == (
        hashlib.sha256(json.dumps(overlay_b, sort_keys=True).encode()).hexdigest()
    )


def test_sarif_overlay_handles_missing_and_corrupt_files(tmp_path: Path) -> None:
    missing = tmp_path / "does-not-exist.sarif"
    corrupt = tmp_path / "broken.sarif"
    corrupt.write_text("{not-json", encoding="utf-8")

    overlay = apply_sarif_overlay([missing, corrupt], components=[])
    assert overlay["enabled"] is True
    assert overlay["total_findings"] == 0
    assert overlay["tools"] == []
    assert overlay["findings"] == []
