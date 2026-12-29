# Implementation Plan: 2026 Year-End Architectural Backbone, Observatory Display & Boundary Security Posture

**Branch**: `improve/2026-year-end` | **Date**: 2026-12-29 | **Spec**: [`specs/011-2026-year-end-architecture/spec.md`](./spec.md)  
**Input**: Feature specification from `specs/011-2026-year-end-architecture/spec.md` grounded in `docs/2026-year-end-enhancement-plan.md` (v2.0).

---

## Summary

Deliver the 2026 Year-End upgrade across Atruss Code Atlas in **two disjoint parallel Helium (`gemini-helium-high`) swarm waves** orchestrated by the coordinator:
1. **Coordinator Foundation**: Lock backward-compatible Pydantic schema contracts in `src/models/artifacts.py` and declare/install the 5 polyglot Tree-sitter grammar wheels (`go`, `rust`, `ruby`, `php`, `elixir`) in `pyproject.toml` and `requirements.txt`.
2. **Swarm Wave A (4 Disjoint Extraction & Core Workers)**:
   - `signal-supply-chain`: OSV hydration, versionless guard, 9-eco reachability, context-aware secrets, SBOM v1.6 dependency edges & Actions.
   - `polyglot-architecture`: 9-language Tree-sitter CST, `iac_structural.py`, `DOMAIN`/`INFRA` layer mapping, architectural styles, `contract_extractor.py`, and `ecosystems.yaml` refinements.
   - `pipeline-boundaries`: Pipeline rule bug fixes, `ATRUSS-PIPE-015`–`018`, GitLab CI & Azure Pipelines adapters, composite actions, repo-scoped C2C edges, `agentic_boundaries.py` (`ATRUSS-AI-001`–`003`), and passive `--ingest-sarif` overlay (`sarif_overlay.py`).
   - `scorecard-drift-mcp`: Calibrated Scorecard v2 (`confidence` + diminishing decay + floors), signal-only `drift.py`, SARIF rule extensions, per-repo `llms.txt`, `catalog-index.json` + calibrated `OrgMaturityScore`, and 4 new MCP tools.
3. **Coordinator Integration Bridge**: Wire Wave A outputs cleanly through `src/analyzers/code/orchestrator.py`, `src/cli/commands/analyze_code.py`, `src/cli/commands/check.py`, and `src/core/services/report_generator.py`, validate 100% Python pytest + ruff, and refresh `exports/latest/{orgs-summary,catalog-index}.json`.
4. **Swarm Wave B (3 Disjoint Display & Docs Workers)**:
   - `web-command-drift`: `web/src/lib/exports-cache.ts`, upgraded `/`, upgraded `/orgs/` & `CrossRepoTopology.astro`, and new `/drift/` timeline view.
   - `web-repo-tabs`: Fixed `ArchitectureView.astro` (`overall_grade`) + Layer/SARIF-Overlay tree + API Contracts + C2C diagram, upgraded `PipelineView.astro` (Cross-Workflow DAGs + filters), upgraded `ScorecardHeatmap.astro` (6-Axis Radar + Confidence + Prod/Test secrets + SARIF overlay + paginated tables), `RepoTabs.astro` downloads, and updated web tests.
   - `docs-spec-sync`: Synchronize `README.md`, `docs/README.md`, `docs/metrics-methodology.md`, `docs/atruss-code-atlas-prd.md`, `docs/2026-year-end-enhancement-plan.md`, and `web/README.md`.

---

## Constitution Check

- **Principle I (Policy-as-Code & Extensibility)**: New layer mappings, ecosystem rules, and pipeline boundary rules (`PIPE-015`–`018`) are declared in `manifests/ecosystems.yaml`, `manifests/architecture-rules.yaml`, and `manifests/pipeline-rules.yaml`.
- **Principle II (Single Source of Truth)**: All Astro UI views (`/` + `/orgs/` + `/drift/` + `/reports/...`), SARIF, SBOM, and `llms.txt` derive strictly from canonical JSON exports in `exports/latest/`.
- **Principle III (Security & Privacy First)**: External OSV hydration stays opt-in/cache-backed; secret findings are strictly redacted and tagged with `context_scope`; external scanner integration is read-only via `--ingest-sarif`.
- **Principle IV (Performance & Scalability)**: `SKIP_DIRS` excludes `exports/` and `.cache/`; `atruss check` runs single-pass; Astro builds memoize `catalog-history.json` once via `web/src/lib/exports-cache.ts`.
- **Principle V & VII (Auditability, Determinism & Zero-Skip TDD)**: Every new module ships with deterministic sorting, zero timestamps in canonical hashes, zero `TODO`s, zero `pytest.skip` calls, and passes all 5 gates of `scripts/validate_agent_workflow.py`.

---

## Concrete Repository Module Targets (Gate 1 Verified)

### Core Models & Manifests
- `src/models/artifacts.py`
- `manifests/ecosystems.yaml`
- `manifests/architecture-rules.yaml`
- `manifests/pipeline-rules.yaml`

### Extraction, Analysis & Security Posture Engines
- `src/analyzers/code/base.py`
- `src/analyzers/code/treesitter_engine.py`
- `src/analyzers/code/fitness_engine.py`
- `src/analyzers/code/iac_structural.py`
- `src/analyzers/code/contract_extractor.py`
- `src/analyzers/code/orchestrator.py`
- `src/analyzers/dependencies/manifest_parser.py`
- `src/analyzers/dependencies/osv_client.py`
- `src/analyzers/dependencies/secret_scanner.py`
- `src/analyzers/pipeline/parser.py`
- `src/analyzers/pipeline/dag_builder.py`
- `src/analyzers/pipeline/heuristics.py`
- `src/analyzers/traceability.py`
- `src/analyzers/agentic_boundaries.py`
- `src/analyzers/sarif_overlay.py`
- `src/analyzers/scorecard.py`
- `src/analyzers/drift.py`

### CLI, Exporters & Scripts
- `src/cli/commands/analyze_code.py`
- `src/cli/commands/check.py`
- `src/cli/commands/mcp_server.py`
- `src/core/services/report_generator.py`
- `src/core/exporters/sbom_exporter.py`
- `src/core/exporters/sarif_exporter.py`
- `src/core/exporters/llms_exporter.py`
- `src/core/exporters/org_summary_exporter.py`
- `scripts/generate-org-summary.py`
- `scripts/generate-report-stubs.py`
- `scripts/validate_agent_workflow.py`

### Astro M3 Observatory UI & Frontend Tests
- `web/astro.config.mjs`
- `web/package.json`
- `web/src/lib/exports-cache.ts`
- `web/src/lib/architecture-tree.ts`
- `web/src/content/docs/drift/index.mdx`
- `web/src/components/DriftTimelineView.astro`
- `web/src/components/AtlasSummary.astro`
- `web/src/components/OrgHealthStrip.astro`
- `web/src/components/RiskFlags.astro`
- `web/src/components/RepoCard.astro`
- `web/src/components/RepoGrid.astro`
- `web/src/components/LeaderboardView.astro`
- `web/src/components/OrgComparisonTable.astro`
- `web/src/components/CrossRepoTopology.astro`
- `web/src/components/RepoTabs.astro`
- `web/src/components/PipelineView.astro`
- `web/src/components/ArchitectureView.astro`
- `web/src/components/ScorecardHeatmap.astro`
- `web/src/tests/AtlasSummary.test.ts`
- `web/src/tests/schema.test.ts`

### Unit & Integration Test Suites
- `tests/unit/test_dependencies_osv_sbom.py`
- `tests/unit/test_treesitter_engine.py`
- `tests/unit/test_multi_ecosystem_support.py`
- `tests/unit/test_fitness_engine.py`
- `tests/unit/test_contract_extractor.py`
- `tests/unit/test_pipeline_security.py`
- `tests/unit/test_agentic_boundaries.py`
- `tests/unit/test_sarif_overlay.py`
- `tests/unit/test_scorecard_traceability.py`
- `tests/unit/test_drift_sarif_mcp.py`
