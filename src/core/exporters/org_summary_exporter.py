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
            clean = 0
            evaluated = 0
            for r in org_repos:
                if not r.get("HasPipeline"):
                    continue
                rname = str(r.get("RepositoryName", ""))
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
            if evaluated > 0:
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


def export_org_summary(
    exports_dir: Path, output_path: Path | None = None
) -> tuple[Path, list[dict[str, Any]]]:
    """Write deterministic orgs-summary.json from an exported repository/report directory."""
    target_path = output_path or (exports_dir / "orgs-summary.json")
    target_path.parent.mkdir(parents=True, exist_ok=True)
    summary = build_org_summary(exports_dir)
    target_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return target_path, summary
