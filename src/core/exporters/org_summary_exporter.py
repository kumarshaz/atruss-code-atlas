from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


def grade_from_score(score: float) -> str:
    """Convert a 0-100 scorecard score to an A-F letter grade."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def normalize_slug(segment: str) -> str:
    """Normalize an org or repository path segment into a Starlight URL slug."""
    return segment.strip().lower().lstrip(".").replace(".", "")


def _load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def load_daily_repo_keys(manifest_path: Path | None = None) -> set[str]:
    """Return lowercased `<org>/<repo>` keys configured in manifests/daily-repos.json."""
    target = (
        manifest_path
        or Path(__file__).resolve().parents[3] / "manifests" / "daily-repos.json"
    )
    if not target.exists():
        return set()
    data = _load_json(target)
    if not isinstance(data, dict):
        return set()
    entries = data.get("repositories")
    if not isinstance(entries, list):
        return set()
    keys: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        full_name = str(entry.get("full_name") or "").strip().lower()
        if full_name:
            keys.add(full_name)
        elif entry.get("org") and entry.get("name"):
            keys.add(f"{entry['org']}/{entry['name']}".strip().lower())
    return keys


def build_org_summary(
    exports_dir: Path, daily_manifest: Path | None = None
) -> list[dict[str, Any]]:
    """Aggregate organization maturity, 6-D health averages, CVEs, and fitness alerts."""
    repos_path = exports_dir / "repos" / "repositories.json"
    if not repos_path.exists():
        return []
    raw_repos = _load_json(repos_path)
    repos = raw_repos.get("items", raw_repos) if isinstance(raw_repos, dict) else raw_repos
    if not isinstance(repos, list):
        return []

    daily_keys = load_daily_repo_keys(daily_manifest)

    org_map: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in repos:
        if isinstance(r, dict) and r.get("Organization"):
            org_map[str(r["Organization"])].append(r)

    pipeline_dir = exports_dir / "pipelines"
    reports_dir = exports_dir / "reports"
    summaries: list[dict[str, Any]] = []

    for org, org_repos in sorted(org_map.items()):
        safe_org = org.replace("/", "_")
        total_repos = len(org_repos)
        repos_with_pipeline = sum(1 for r in org_repos if r.get("HasPipeline"))
        repos_with_docker = sum(1 for r in org_repos if r.get("HasDockerfile"))
        pipeline_coverage_pct = (repos_with_pipeline / total_repos * 100.0) if total_repos else 0.0

        score = pipeline_coverage_pct * 0.6
        if repos_with_pipeline > 0:
            pipe_health_scores: list[float] = []
            clean = 0
            evaluated = 0
            for r in org_repos:
                if not r.get("HasPipeline"):
                    continue
                rname = str(r.get("RepositoryName", ""))
                aj_pipe = None
                for cand in (
                    reports_dir / f"{org}-{rname}-analysis.json",
                    reports_dir / f"{safe_org}-{rname}-analysis.json",
                    reports_dir / f"local-{rname}-analysis.json",
                    reports_dir / f"{rname}-analysis.json",
                ):
                    if cand.exists():
                        aj_pipe = _load_json(cand)
                        break
                if isinstance(aj_pipe, dict):
                    ph_dim = (
                        ((aj_pipe.get("scorecard") or {}).get("dimensions") or {})
                        .get("pipeline_health")
                    )
                    if (
                        isinstance(ph_dim, dict)
                        and isinstance(ph_dim.get("score"), (int, float))
                        and str(ph_dim.get("confidence", "MEASURED")).upper() != "UNMEASURED"
                    ):
                        pipe_health_scores.append(float(ph_dim["score"]))

                pdata = None
                for cand in (
                    pipeline_dir / f"{org}-{rname}-pipeline.json",
                    pipeline_dir / f"{safe_org}-{rname}-pipeline.json",
                    pipeline_dir / f"local-{rname}-pipeline.json",
                    pipeline_dir / f"{rname}-pipeline.json",
                ):
                    if cand.exists():
                        pdata = _load_json(cand)
                        break
                if not isinstance(pdata, dict) or not isinstance(pdata.get("workflows"), list):
                    continue
                evaluated += 1
                ap_count = sum(
                    len(wf.get("anti_patterns", []))
                    for wf in pdata["workflows"]
                    if isinstance(wf, dict) and isinstance(wf.get("anti_patterns"), list)
                )
                if ap_count == 0:
                    clean += 1
            if pipe_health_scores:
                avg_pipe_health = sum(pipe_health_scores) / len(pipe_health_scores)
                score += (avg_pipe_health / 100.0) * 40.0
            elif evaluated > 0:
                score += (clean / evaluated) * 40.0
        else:
            score = 0.0

        scorecard_sum = 0.0
        scorecard_count = 0
        cve_count = 0
        fitness_count = 0
        h2_analyzed = 0
        best_repo: dict[str, Any] | None = None
        best_repo_score = -1.0
        lang_counts: Counter[str] = Counter()

        for r in org_repos:
            lang = str(r.get("PrimaryLanguage") or "").strip()
            if lang and lang != "Unknown":
                lang_counts[lang] += 1
            rname = str(r.get("RepositoryName", ""))
            aj = None
            for cand in (
                reports_dir / f"{org}-{rname}-analysis.json",
                reports_dir / f"{safe_org}-{rname}-analysis.json",
                reports_dir / f"local-{rname}-analysis.json",
                reports_dir / f"{rname}-analysis.json",
            ):
                if cand.exists():
                    aj = _load_json(cand)
                    break
            if not isinstance(aj, dict):
                continue
            repo_sc = -1.0
            sc = aj.get("scorecard")
            if isinstance(sc, dict) and isinstance(sc.get("overall_score"), (int, float)):
                repo_sc = float(sc["overall_score"])
                scorecard_sum += repo_sc
                scorecard_count += 1
            name_bonus = 1000.0 if rname.lower() == org.lower() else 0.0
            if repo_sc + name_bonus > best_repo_score:
                best_repo_score = repo_sc + name_bonus
                best_repo = r
            if isinstance(aj.get("vulnerabilities"), list):
                cve_count += len(aj["vulnerabilities"])
                h2_analyzed += 1
            if isinstance(aj.get("fitness_violations"), list):
                fitness_count += len(aj["fitness_violations"])
                h2_analyzed += 1

        fallback_repo = best_repo or next(
            (r for r in org_repos if str(r.get("RepositoryName", "")).lower() == org.lower()),
            org_repos[0] if org_repos else None,
        )
        primary_repo_name = str(fallback_repo.get("RepositoryName", "")) if fallback_repo else ""
        primary_repo_slug = (
            f"/reports/{normalize_slug(org)}/{normalize_slug(primary_repo_name)}/"
            if primary_repo_name
            else ""
        )
        primary_ecosystem = lang_counts.most_common(1)[0][0] if lang_counts else ""
        avg_scorecard = round(scorecard_sum / scorecard_count) if scorecard_count > 0 else None
        daily_repos = sorted(
            [
                {
                    "name": str(r.get("RepositoryName", "")),
                    "slug": (
                        f"/reports/{normalize_slug(org)}/"
                        f"{normalize_slug(str(r.get('RepositoryName', '')))}/"
                    ),
                }
                for r in org_repos
                if f"{org}/{str(r.get('RepositoryName', '')).strip()}".lower() in daily_keys
            ],
            key=lambda d: d["name"].lower(),
        )
        daily_repo_count = len(daily_repos)
        primary_is_daily = (
            bool(primary_repo_name)
            and f"{org}/{primary_repo_name}".strip().lower() in daily_keys
        )

        summaries.append({
            "org": org,
            "total_repos": total_repos,
            "repos_with_pipeline": repos_with_pipeline,
            "repos_with_docker": repos_with_docker,
            "pipeline_coverage_pct": round(pipeline_coverage_pct, 2),
            "maturity_score": round(min(100.0, max(0.0, score)), 2),
            "avg_scorecard": avg_scorecard,
            "avg_grade": grade_from_score(avg_scorecard) if avg_scorecard is not None else None,
            "open_cves": cve_count if h2_analyzed > 0 else None,
            "fitness_alerts": fitness_count if h2_analyzed > 0 else None,
            "primary_repo_name": primary_repo_name,
            "primary_repo_slug": primary_repo_slug,
            "primary_ecosystem": primary_ecosystem,
            "daily_repo_count": daily_repo_count,
            "primary_is_daily": primary_is_daily,
            "daily_repos": daily_repos,
        })

    summaries.sort(key=lambda item: (-item["maturity_score"], item["org"]))
    return summaries


def build_catalog_index(exports_dir: Path) -> dict[str, Any]:
    """
    Build a compact deterministic `catalog-index.json` keyed by lowercased `org/repo`
    containing scorecard v2 highlights, threat counts, architecture styles, and
    portfolio summary statistics (FR-016).
    """
    root = Path(exports_dir)
    reports_dir = root / "reports"
    repos_path = root / "repos" / "repositories.json"

    repo_keys: set[str] = set()
    reports_by_key: dict[str, dict[str, Any]] = {}

    if repos_path.exists():
        raw_repos = _load_json(repos_path)
        items = raw_repos.get("items", raw_repos) if isinstance(raw_repos, dict) else raw_repos
        if isinstance(items, list):
            for r in items:
                if not isinstance(r, dict):
                    continue
                org = str(r.get("Organization", "")).strip()
                name = str(r.get("RepositoryName", r.get("name", ""))).strip()
                rid = str(r.get("RepositoryId", "")).strip()
                key = rid if "/" in rid else (f"{org}/{name}" if org and name else name)
                if key:
                    repo_keys.add(key.lower())

    if reports_dir.is_dir():
        for rfile in sorted(reports_dir.glob("*-analysis.json")):
            aj = _load_json(rfile)
            if not isinstance(aj, dict):
                continue
            rkey = str(aj.get("repository", "")).strip() or rfile.stem.removesuffix("-analysis")
            norm_key = rkey.lower()
            repo_keys.add(norm_key)
            reports_by_key[norm_key] = aj

    repositories: dict[str, dict[str, Any]] = {}
    grade_dist: Counter[str] = Counter()
    ast_engines: Counter[str] = Counter()
    overall_scores: list[float] = []
    security_scores: list[float] = []
    total_vulns = 0
    total_prod_secrets = 0
    total_fitness = 0
    total_agentic = 0
    total_external_sarif = 0

    for key in sorted(repo_keys):
        aj = reports_by_key.get(key) or {}
        sc = aj.get("scorecard") if isinstance(aj.get("scorecard"), dict) else {}
        dims = sc.get("dimensions") if isinstance(sc.get("dimensions"), dict) else {}
        sec_dim = dims.get("security") if isinstance(dims.get("security"), dict) else {}
        pipe_dim = (
            dims.get("pipeline_health") if isinstance(dims.get("pipeline_health"), dict) else {}
        )
        metrics = aj.get("metrics") if isinstance(aj.get("metrics"), dict) else {}

        overall_score = (
            round(float(sc["overall_score"]), 2)
            if isinstance(sc.get("overall_score"), (int, float))
            else None
        )
        overall_grade = str(sc.get("overall_grade")) if sc.get("overall_grade") else None
        security_score = (
            round(float(sec_dim["score"]), 2)
            if isinstance(sec_dim.get("score"), (int, float))
            else None
        )
        security_grade = str(sec_dim.get("grade")) if sec_dim.get("grade") else None
        pipeline_score = (
            round(float(pipe_dim["score"]), 2)
            if isinstance(pipe_dim.get("score"), (int, float))
            else None
        )
        tech_debt = (
            round(float(sc["technical_debt_score"]), 2)
            if isinstance(sc.get("technical_debt_score"), (int, float))
            else None
        )
        ast_engine = str(metrics.get("ast_engine") or "unknown")

        vulns = [v for v in (aj.get("vulnerabilities") or []) if isinstance(v, dict)]
        secrets = [s for s in (aj.get("secrets") or []) if isinstance(s, dict)]
        fitness = [f for f in (aj.get("fitness_violations") or []) if isinstance(f, dict)]
        agentic = [a for a in (aj.get("agentic_findings") or []) if isinstance(a, dict)]
        overlay = (
            aj.get("external_security_overlay")
            if isinstance(aj.get("external_security_overlay"), dict)
            else {}
        )
        styles = sorted({str(s) for s in (aj.get("architecture_styles") or []) if s})

        prod_secrets = sum(
            1
            for s in secrets
            if str(s.get("context_scope", "PRODUCTION") or "PRODUCTION").upper() == "PRODUCTION"
        )
        crit_vulns = sum(
            1
            for v in vulns
            if str(v.get("severity", "")).upper() == "CRITICAL"
            or str(v.get("id", "")).upper().startswith("MAL-")
        )
        crit_pipe_aps = 0
        for wf in aj.get("pipelines") or []:
            if not isinstance(wf, dict):
                continue
            for ap in wf.get("anti_patterns") or []:
                if isinstance(ap, dict) and str(ap.get("severity", "")).upper() == "CRITICAL":
                    crit_pipe_aps += 1
        crit_agentic = sum(
            1 for a in agentic if str(a.get("severity", "")).upper() == "CRITICAL"
        )
        critical_threats = crit_vulns + prod_secrets + crit_pipe_aps + crit_agentic
        ext_sarif_count = int(overlay.get("total_findings", 0) or 0) if overlay else 0

        if overall_score is not None:
            overall_scores.append(overall_score)
        if security_score is not None:
            security_scores.append(security_score)
        if overall_grade:
            grade_dist[overall_grade] += 1
        if aj:
            ast_engines[ast_engine] += 1

        total_vulns += len(vulns)
        total_prod_secrets += prod_secrets
        total_fitness += len(fitness)
        total_agentic += len(agentic)
        total_external_sarif += ext_sarif_count

        repositories[key] = {
            "overall_score": overall_score,
            "overall_grade": overall_grade,
            "security_score": security_score,
            "security_grade": security_grade,
            "pipeline_score": pipeline_score,
            "technical_debt_score": tech_debt,
            "ast_engine": ast_engine,
            "critical_threats": critical_threats,
            "prod_secrets": prod_secrets,
            "fitness_violations": len(fitness),
            "vuln_count": len(vulns),
            "architecture_styles": styles,
            "agentic_findings_count": len(agentic),
            "external_sarif_count": ext_sarif_count,
        }

    return {
        "schema_version": "2.0",
        "repo_count": len(repositories),
        "summary": {
            "total_repos": len(repositories),
            "scored_repos": len(overall_scores),
            "avg_overall_score": (
                round(sum(overall_scores) / len(overall_scores), 2) if overall_scores else None
            ),
            "avg_security_score": (
                round(sum(security_scores) / len(security_scores), 2) if security_scores else None
            ),
            "grade_distribution": {k: grade_dist[k] for k in sorted(grade_dist.keys())},
            "total_vulnerabilities": total_vulns,
            "total_prod_secrets": total_prod_secrets,
            "total_fitness_violations": total_fitness,
            "total_agentic_findings": total_agentic,
            "total_external_sarif_findings": total_external_sarif,
            "ast_engines": {k: ast_engines[k] for k in sorted(ast_engines.keys())},
        },
        "repositories": repositories,
    }


def export_catalog_index(
    exports_dir: Path, output_path: Path | None = None
) -> tuple[Path, dict[str, Any]]:
    """Write deterministic catalog-index.json from an exported repository/report directory."""
    target_path = output_path or (exports_dir / "catalog-index.json")
    target_path.parent.mkdir(parents=True, exist_ok=True)
    index = build_catalog_index(exports_dir)
    target_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    return target_path, index


def export_org_summary(
    exports_dir: Path, output_path: Path | None = None
) -> tuple[Path, list[dict[str, Any]]]:
    """Write deterministic orgs-summary.json from an exported repository/report directory."""
    target_path = output_path or (exports_dir / "orgs-summary.json")
    target_path.parent.mkdir(parents=True, exist_ok=True)
    summary = build_org_summary(exports_dir)
    target_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return target_path, summary
