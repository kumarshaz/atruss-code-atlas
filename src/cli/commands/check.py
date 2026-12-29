from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Any

import typer

from src.analyzers.code.orchestrator import orchestrate_full_analysis
from src.core.exporters.sarif_exporter import build_sarif_report, export_sarif_report
from src.core.utils.export_manager import ExportManager
from src.models.artifacts import PortableArtifact

app = typer.Typer()

_SEVERITY_RANK: dict[str, int] = {
    "LOW": 1,
    "MEDIUM": 2,
    "HIGH": 3,
    "CRITICAL": 4,
    "NONE": 99,
}


def _get_git_sha(repo_dir: Path) -> str:
    try:
        res = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repo_dir,
            capture_output=True,
            text=True,
            check=True,
        )
        return res.stdout.strip() or "unknown"
    except Exception:
        return "unknown"


def _run_local_check(
    target_dir: Path,
    policy: Path | None = None,
    pipeline_policy: Path | None = None,
    *,
    osv_cache_path: Path | None = None,
    enable_live_osv: bool = False,
    sarif_paths: list[Path] | None = None,
) -> tuple[PortableArtifact, list[str]]:
    sha = _get_git_sha(target_dir)
    analysis = orchestrate_full_analysis(
        target_dir,
        policy_path=policy,
        pipeline_policy_path=pipeline_policy,
        enable_live_osv=enable_live_osv,
        osv_cache_path=osv_cache_path,
        include_local_pipelines=True,
        sarif_paths=sarif_paths,
    )

    severities: list[str] = []
    for wf in analysis.pipelines:
        for ap in wf.anti_patterns:
            severities.append(str(ap.get("severity", "MEDIUM")).upper())
    for fv in analysis.fitness_violations:
        severities.append(str(fv.severity).upper())
    for sec in analysis.secrets:
        if str(sec.context_scope or "PRODUCTION").upper() not in {
            "TEST_FIXTURE",
            "DOCUMENTATION",
            "EXAMPLE",
        }:
            severities.append(str(sec.severity).upper())
    for vuln in analysis.vulnerabilities:
        severities.append(str(vuln.severity).upper())
    for af in analysis.agentic_findings:
        severities.append(str(af.severity).upper())
    for ext in (analysis.external_security_overlay or {}).get("findings", []) or []:
        if isinstance(ext, dict):
            severities.append(str(ext.get("severity", "MEDIUM")).upper())

    merged_metrics: dict[str, Any] = {
        **analysis.metrics,
        "framework": analysis.framework,
        "fitness_passed": analysis.fitness_summary.get("passed", True),
        "fitness_violation_count": analysis.fitness_summary.get("violation_count", 0),
    }

    artifact = PortableArtifact(
        repository=target_dir.name,
        sha=sha,
        ecosystem=analysis.ecosystem,
        metrics=merged_metrics,
        pipelines=analysis.pipelines,
        architecture_components=analysis.components,
        architecture_styles=analysis.architecture_styles,
        contracts=analysis.contracts,
        scorecard=analysis.scorecard,
        dependencies=analysis.dependencies,
        vulnerabilities=analysis.vulnerabilities,
        secrets=analysis.secrets,
        agentic_findings=analysis.agentic_findings,
        fitness_violations=analysis.fitness_violations,
        code_to_cloud_edges=analysis.code_to_cloud_edges,
        workspace_packages=analysis.workspace_packages,
        observability=analysis.observability,
        external_security_overlay=analysis.external_security_overlay,
        architectural_risk_hotspots=analysis.architectural_risk_hotspots,
    )
    return artifact, severities


_REPO_PATH_OPT = typer.Option(".", "--path", help="Local repository path to check")
_SARIF_OPT = typer.Option(
    None, "--sarif", help="Path to write OASIS SARIF v2.1.0 report"
)
_FAIL_ON_OPT = typer.Option(
    "HIGH",
    "--fail-on",
    help="Minimum finding severity threshold to fail (CRITICAL|HIGH|MEDIUM|LOW|NONE)",
)
_POLICY_OPT = typer.Option(
    None, "--policy", help="Custom architecture-rules.yaml policy path"
)
_PIPELINE_POLICY_OPT = typer.Option(
    None, "--pipeline-policy", help="Custom pipeline-rules.yaml policy path"
)
_EXPORTS_DIR_OPT = typer.Option(
    None, "--exports-dir", help="Optional archival exports base directory"
)
_OSV_CACHE_OPT = typer.Option(
    None, "--osv-cache", help="Optional local OSV JSON cache path for offline vulnerability gating"
)
_LIVE_OSV_OPT = typer.Option(
    False, "--live-osv", help="Enable live OSV.dev advisory queries during PR gate check"
)
_INGEST_SARIF_OPT = typer.Option(
    None,
    "--ingest-sarif",
    help="Optional external OASIS SARIF v2.1.0 report path(s) to overlay onto architecture",
)


@app.command("check")
def check(
    repo_path: str = _REPO_PATH_OPT,
    sarif_path: Path | None = _SARIF_OPT,
    fail_on: str = _FAIL_ON_OPT,
    policy: Path | None = _POLICY_OPT,
    pipeline_policy: Path | None = _PIPELINE_POLICY_OPT,
    exports_dir: Path | None = _EXPORTS_DIR_OPT,
    osv_cache: Path | None = _OSV_CACHE_OPT,
    live_osv: bool = _LIVE_OSV_OPT,
    ingest_sarif: list[Path] | None = _INGEST_SARIF_OPT,
) -> None:
    """
    Run single-pass PR quality & boundary posture gate checks (pipeline boundaries,
    architecture fitness, secrets, cached/live OSV, agentic boundaries, optional
    external SARIF overlay) and emit OASIS SARIF v2.1.0 findings (FR-006, FR-028).
    """
    threshold_key = fail_on.strip().upper()
    if threshold_key not in _SEVERITY_RANK:
        typer.echo(
            f"Error: Invalid --fail-on value '{fail_on}'. "
            "Expected CRITICAL, HIGH, MEDIUM, LOW, or NONE.",
            err=True,
        )
        raise typer.Exit(2)

    target_dir = Path(repo_path).resolve()
    if not target_dir.exists() or not target_dir.is_dir():
        typer.echo(f"Error: Repository path not found: {repo_path}", err=True)
        raise typer.Exit(1)

    artifact, severities = _run_local_check(
        target_dir,
        policy=policy,
        pipeline_policy=pipeline_policy,
        osv_cache_path=osv_cache,
        enable_live_osv=live_osv,
        sarif_paths=ingest_sarif,
    )
    sarif_payload = build_sarif_report(artifact, repo_name=artifact.repository)
    total_results = len(sarif_payload["runs"][0]["results"])

    if sarif_path is not None:
        written = export_sarif_report(
            artifact,
            output_path=sarif_path,
            repo_name=artifact.repository,
        )
        typer.echo(f"SARIF v2.1.0 report written to {written}")

    if exports_dir is not None:
        manager = ExportManager(base_dir=str(exports_dir))
        sarif_out = manager.get_path("sarif", f"local-{artifact.repository}.sarif.json")
        export_sarif_report(artifact, output_path=sarif_out, repo_name=artifact.repository)
        rep_out = manager.get_path("reports", f"local-{artifact.repository}-analysis.json")
        rep_out.write_text(artifact.model_dump_json(indent=2), encoding="utf-8")
        manager.publish_to_latest(modules=["sarif", "reports"])

    threshold_rank = _SEVERITY_RANK[threshold_key]
    blocking = [s for s in severities if _SEVERITY_RANK.get(s, 0) >= threshold_rank]

    typer.echo(
        f"Atruss check completed for '{artifact.repository}': "
        f"{total_results} SARIF finding(s), {len(blocking)} blocking at >= {threshold_key}."
    )
    if blocking:
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
