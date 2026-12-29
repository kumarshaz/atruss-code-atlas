# Tasks: 2026 Year-End Architectural Backbone, Observatory Display & Boundary Security Posture

**Input**: Design documents from `/specs/011-2026-year-end-architecture/`  
**Prerequisites**: [`spec.md`](./spec.md) · [`plan.md`](./plan.md) · [`checklists/requirements.md`](./checklists/requirements.md)  
**Execution Strategy**: Coordinator Foundation -> Swarm Wave A (4 parallel `gemini-helium-high` workers) -> Coordinator Integration Bridge -> Swarm Wave B (3 parallel `gemini-helium-high` workers) -> Final 5-Gate Verification.

---

## Phase 1: Coordinator Foundation (Shared Models & Polyglot Grammar Wheels)

- [x] T001 Declare and install polyglot Tree-sitter grammar wheels (`tree-sitter-go`, `tree-sitter-rust`, `tree-sitter-ruby`, `tree-sitter-php`, `tree-sitter-elixir`) in `pyproject.toml` and `requirements.txt` (`FR-008`, `SC-003`)
- [x] T002 Extend backward-compatible Pydantic artifact contracts in `src/models/artifacts.py` (`ScorecardDimension.confidence`, `RepositoryScorecard.scorecard_schema_version`, `SecretFinding.context_scope`, `DependencyRecord.is_unpinned`, `VulnerabilityRecord.manifest_files`, `AgenticFinding`, `ExternalSarifFinding`, `ApiContractRecord`, `PortableArtifact` optional fields) (`FR-001`, `FR-002`, `FR-003`, `FR-005`, `FR-010`, `FR-014`, `FR-015`)

---

## Phase 2: Swarm Wave A — Disjoint Extraction, Posture & Core Workers (`gemini-helium-high`)

### Worker A1: `signal-supply-chain` (OSV Hydration, Secrets Context & SBOM Graph)
- [ ] T003 [P] [US1] Implement OSV Phase-2 `/v1/vulns/{id}` hydration with `osv_vulns_cache.json`, `MAL-* -> CRITICAL` elevation, intra-repo `(id, purl)` deduplication, lockfile version resolution with versionless query guard, and 9-ecosystem import reachability in `src/analyzers/dependencies/osv_client.py` and `src/analyzers/dependencies/manifest_parser.py` (`FR-001`, `FR-002`, `SC-001`)
- [ ] T004 [P] [US1] Add `context_scope` classification (`PRODUCTION`, `CI_WORKFLOW`, `IAC_CONFIG`, `TEST_FIXTURE`, `DOCUMENTATION`, `EXAMPLE`), `.atrussignore` / inline `# atruss:ignore`, priority-ordered scanning, and updated token regexes (`sk-proj-*`, `sk-ant-*`, `AIza*`) in `src/analyzers/dependencies/secret_scanner.py` (`FR-003`, `SC-001`)
- [ ] T005 [P] [US2] Upgrade `src/core/exporters/sbom_exporter.py` to emit real lockfile `dependencies[].dependsOn` edges, package license entries, and `pkg:githubactions/...` workflow components in CycloneDX v1.6 (`FR-012`, `SC-003`)
- [ ] T006 [P] [US1] Add comprehensive TDD unit tests in `tests/unit/test_dependencies_osv_sbom.py` covering OSV hydration, versionless guard, 9-eco reachability, secret `context_scope`/`.atrussignore`, and SBOM v1.6 edges (`FR-001`, `FR-002`, `FR-003`, `FR-012`, `SC-001`, `SC-007`)

### Worker A2: `polyglot-architecture` (9-Lang CST, IaC Structural, Layers & Contracts)
- [ ] T007 [P] [US2] Expand `src/analyzers/code/treesitter_engine.py` with Go, Rust, Ruby, PHP, and Elixir CST complexity, clones, dead code, and import-edge extraction, and add `exports/`/`.cache/` to `SKIP_DIRS` in `src/analyzers/code/base.py` (`FR-008`, `SC-003`)
- [ ] T008 [P] [US2] Create `src/analyzers/code/iac_structural.py` for Dockerfile/Helm/K8s/Terraform component extraction and update `manifests/ecosystems.yaml` with `Python CLI`, `Dart/Flutter`, and `AI Agent Skills / MCP Toolkit` rules (`FR-008`, `FR-009`, `SC-003`)
- [ ] T009 [P] [US2] Update `manifests/architecture-rules.yaml` and `src/analyzers/code/fitness_engine.py` to classify `DOMAIN`/`APPLICATION`/`INFRASTRUCTURE` layers (`ATRUSS-ARCH-003`), infer `architecture_styles`, and compute `architectural_risk_hotspots` (`FR-009`, `FR-015`, `SC-003`, `SC-004`)
- [ ] T010 [P] [US2] Create `src/analyzers/code/contract_extractor.py` to extract inbound API routes (with auth guard detection), OpenAPI/GraphQL/`.proto` schemas, and database/broker/SDK integrations, plus full unit tests in `tests/unit/test_treesitter_engine.py`, `tests/unit/test_multi_ecosystem_support.py`, `tests/unit/test_fitness_engine.py`, and `tests/unit/test_contract_extractor.py` (`FR-008`, `FR-009`, `FR-010`, `SC-003`, `SC-007`)

### Worker A3: `pipeline-boundaries` (CI Fixes, Multi-CI, Boundary Rules & `--ingest-sarif`)
- [ ] T011 [P] [US1] Patch `ATRUSS-PIPE-004/008/009/010/011` bugs and add delivery-boundary rules `ATRUSS-PIPE-015`–`018` in `manifests/pipeline-rules.yaml` and `src/analyzers/pipeline/heuristics.py`, plus `.gitlab-ci.yml`, `azure-pipelines.yml`, and composite `.github/actions/**/action.yml` parsing in `src/analyzers/pipeline/parser.py` and `dag_builder.py` (`FR-004`, `FR-011`, `FR-013`, `SC-001`, `SC-004`)
- [ ] T012 [P] [US3] Scope relative Code-to-Cloud targets cleanly in `src/analyzers/traceability.py`, create `src/analyzers/agentic_boundaries.py` (`ATRUSS-AI-001`–`003`), and create passive SARIF overlay engine `src/analyzers/sarif_overlay.py` (`FR-011`, `FR-014`, `FR-015`, `SC-004`)
- [ ] T013 [P] [US3] Add comprehensive TDD unit tests in `tests/unit/test_pipeline_security.py`, `tests/unit/test_agentic_boundaries.py`, and `tests/unit/test_sarif_overlay.py` (`FR-004`, `FR-011`, `FR-013`, `FR-014`, `FR-015`, `SC-004`, `SC-007`)

### Worker A4: `scorecard-drift-mcp` (Scorecard v2, Drift v2, SARIF, Per-Repo `llms.txt` & MCP)
- [ ] T014 [P] [US1] Implement Calibrated Scorecard v2 (`confidence`, `scorecard_schema_version="2.0"`, no `fallback` `100.0`, diminishing decay + critical floors, prod-vs-test secret weighting, passive test maturity) in `src/analyzers/scorecard.py` and signal-only drift diffing + critical regression gating in `src/analyzers/drift.py` (`FR-005`, `FR-007`, `SC-002`)
- [ ] T015 [P] [US5] Extend `src/core/exporters/sarif_exporter.py` for `ATRUSS-PIPE-015..018` and `ATRUSS-AI-001..003`, emit per-repo `llms/{org}-{repo}.txt` in `src/core/exporters/llms_exporter.py`, add `catalog-index.json` + calibrated `OrgMaturityScore` in `src/core/exporters/org_summary_exporter.py` and `scripts/generate-org-summary.py`, and add 4 read-only MCP tools in `src/cli/commands/mcp_server.py` (`FR-014`, `FR-016`, `FR-020`, `SC-005`, `SC-006`)
- [ ] T016 [P] [US1] Add TDD unit tests in `tests/unit/test_scorecard_traceability.py` and `tests/unit/test_drift_sarif_mcp.py` verifying Scorecard v2, signal-only drift, per-repo `llms.txt`, `catalog-index.json`, and all 14 MCP tools (`FR-005`, `FR-007`, `FR-016`, `FR-020`, `SC-002`, `SC-006`, `SC-007`)

---

## Phase 3: Coordinator Integration Bridge (Orchestrator, CLI & Report Wiring)

- [ ] T017 Merge Wave A worker branches and wire 9-lang CST, `"MODULE"` normalization, `iac_structural.py`, `contract_extractor.py`, `agentic_boundaries.py`, `sarif_overlay.py`, `architecture_styles`, and `architectural_risk_hotspots` in `src/analyzers/code/orchestrator.py` (`FR-008`, `FR-009`, `FR-010`, `FR-014`, `FR-015`, `SC-003`, `SC-004`)
- [ ] T018 Wire `--ingest-sarif` into `src/cli/commands/analyze_code.py`, refactor `src/cli/commands/check.py` to single-pass with `--osv-cache`/`--live-osv`/`--ingest-sarif`, and render Architectural Styles, API Contracts, Agentic Boundary findings, and External SARIF Overlay in `src/core/services/report_generator.py` (`FR-006`, `FR-010`, `FR-014`, `FR-015`, `SC-002`, `SC-004`)
- [ ] T019 Regenerate `exports/latest/orgs-summary.json` and `exports/latest/catalog-index.json` via `scripts/generate-org-summary.py` and verify 100% green `ruff check` and `pytest tests/` before launching Wave B (`FR-016`, `SC-007`)

---

## Phase 4: Swarm Wave B — Disjoint Display Portal & Documentation Workers (`gemini-helium-high`)

### Worker B1: `web-command-drift` (Build Cache, `/`, `/orgs/` & New `/drift/`)
- [ ] T020 [P] [US4] Create memoized build loader `web/src/lib/exports-cache.ts` (caching `catalog-history.json` and `catalog-index.json`) and update `web/package.json` `copy-data` script to synchronize `catalog-index.json` and per-repo artifacts (`FR-016`, `SC-005`)
- [ ] T021 [P] [US4] Upgrade `web/src/components/OrgHealthStrip.astro`, `RiskFlags.astro` (multi-vector governance watchlist), `RepoCard.astro` (6-D grade + security + AST badge), `RepoGrid.astro` (sort + grade filter chips + URL query sync), and `AtlasSummary.astro` (`FR-017`, `SC-005`)
- [ ] T022 [P] [US4] Upgrade `web/src/components/CrossRepoTopology.astro` (fix bare `Dockerfile` sharing + add org/edge-type filters), `LeaderboardView.astro`, and `OrgComparisonTable.astro` (sortable columns, search, inline org repo drilldown) (`FR-017`, `SC-005`)
- [ ] T023 [P] [US4] Create new `/drift/` route (`web/src/content/docs/drift/index.mdx`, `web/src/components/DriftTimelineView.astro`) and add sidebar entry in `web/astro.config.mjs` (`FR-018`, `SC-005`)

### Worker B2: `web-repo-tabs` (4-Tab Repository Detail Upgrades & Web Contract Tests)
- [ ] T024 [P] [US4] Fix `scorecard?.overall_grade` in `web/src/components/ArchitectureView.astro`, add Layer/Complexity/SARIF-Overlay tree toggles in `web/src/lib/architecture-tree.ts`, and render API Contracts & interactive Code-to-Cloud Mermaid card (`FR-019`, `SC-005`)
- [ ] T025 [P] [US4] Upgrade `web/src/components/PipelineView.astro` (interactive Cross-Workflow DAG view, severity/blast-radius job node styling, Category/Severity finding filters) and `RepoTabs.astro` + `scripts/generate-report-stubs.py` (artifact download links for SBOM/SARIF/Arc42/`llms.txt`) (`FR-019`, `SC-005`)
- [ ] T026 [P] [US4] Upgrade `web/src/components/ScorecardHeatmap.astro` (memoized `exports-cache.ts`, 6-Axis SVG Radar, Confidence badges, Prod/Test secret toggle, External SARIF Overlay table, and client-side search/filter/pagination on findings tables) and update `web/src/tests/AtlasSummary.test.ts` and `web/src/tests/schema.test.ts` (`FR-016`, `FR-019`, `SC-005`)

### Worker B3: `docs-spec-sync` (Comprehensive Documentation Sync)
- [ ] T027 [P] [US5] Update `README.md`, `docs/README.md`, `docs/metrics-methodology.md`, `docs/atruss-code-atlas-prd.md`, `docs/2026-year-end-enhancement-plan.md`, and `web/README.md` to document Scorecard v2, 9-lang CST, API Contracts, `ATRUSS-PIPE-015..018`, `ATRUSS-AI-001..003`, `--ingest-sarif`, `/drift/`, and MCP v2 tools (`FR-020`, `SC-008`)

---

## Phase 5: Final Merge, Full Verification & 5-Gate Validator Sign-Off

- [ ] T028 Merge Wave B worker branches, mark all completed tasks `[x]` in `specs/011-2026-year-end-architecture/tasks.md`, and run complete validation (`ruff check src/ tests/ scripts/`, `pytest tests/ -v --strict-markers`, `cd web && npm test && npm run build && ASTRO_SITE=https://kumarshaz.github.io ASTRO_BASE=/atruss-code-atlas npm run build`, and `python scripts/validate_agent_workflow.py --spec specs/011-2026-year-end-architecture` + `--spec specs/009-unified-atlas-spec`) confirming **Grade `A`**, `0` skips, and `0` regressions (`FR-020`, `SC-007`, `SC-008`)
