# Feature Specification: 2026 Year-End Architectural Backbone, Observatory Display & Boundary Security Posture

**Feature Branch / Spec ID**: `011-2026-year-end-architecture` *(executed on `improve/2026-year-end`)*  
**Created**: 2026-12-29  
**Status**: Active — Spec-to-Task-to-Implementation Track  
**Input**: [`docs/2026-year-end-enhancement-plan.md`](../../docs/2026-year-end-enhancement-plan.md) (v2.0) — empirically grounded in the live 320-repository / 50-organization `exports/latest/` corpus audit while strictly honoring Constitution v2.1.0 (zero DB, zero backend, Policy-as-Code YAML, deterministic Docs-as-Code) and avoiding vulnerability-scanner bloat.

---

## Clarifications & Architectural Decisions

- **Core Sweet Spot (Architectural Backbone First)**: Atruss Code Atlas owns structural architecture extraction, layer boundary governance, API/data contract mapping, Code-to-Pipeline-to-Cloud topology, PageRank blast radius, and temporal drift—the structural plane that line-level SAST/SCA scanners miss.
- **Right-Sized Security Posture (Explicit Non-Goals)**: Atruss MUST NOT rebuild a general-purpose SAST engine, a 500-pattern secret scanner, a CIS/Terraform IaC compliance suite, or a commercial SCA/VEX platform. Instead, Atruss repairs its existing baseline security signal, enforces only structural delivery/architectural trust boundaries, and ingests external scanner findings via passive OASIS SARIF v2.1.0 overlay (`--ingest-sarif`, mirroring `--otel-traces` and `--coverage`).
- **Ratified Portal Preservation**: Retain the 4-Tab Material Design 3 Repository Detail View (`RepoTabs.astro`), 15+ filter chips with pagination, Astro 6 + Starlight + Mermaid v12 ELK with copyright watermarks, and `BASE_URL`-safe static builds for both `/` and subpath `ASTRO_BASE=/atruss-code-atlas`.

---

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Signal Integrity, Built-In Posture Repair & Calibrated Scorecard v2 (Priority: P1)

As an engineering executive or AppSec lead reading repository health scorecards, I want hydrated OSV advisories (real CVSS/severity/fixed versions and `MAL-*` elevated to `CRITICAL`), zero versionless phantom CVEs, production-vs-test secret classification, bug-free CI/CD pipeline heuristics, calibrated Scorecard v2 confidence tiers, single-pass `atruss check`, and signal-only drift diffs so that `Security`, `Pipeline Health`, and `Code Quality` grades discriminate real architectural and posture risk instead of flatlining at `0.0` or falsely awarding `100.0 (A)`.

**Independent Test**: Run `pytest tests/unit/test_dependencies_osv_sbom.py tests/unit/test_pipeline_security.py tests/unit/test_scorecard_traceability.py tests/unit/test_drift_sarif_mcp.py` with offline `httpx.MockTransport` fixtures verifying OSV `/v1/vulns/{id}` hydration, lockfile version resolution, secret `context_scope`, pipeline rule fixes, Scorecard v2 `confidence` & diminishing decay, single-pass `atruss check`, and signal-only `drift_report.md`.

**Acceptance Scenarios**:
1. **Given** OSV `/v1/querybatch` returns `{id, modified}` stubs (including a `MAL-*` advisory), **When** `scan_dependencies_with_osv()` runs with mocked/live transport or cache, **Then** `/v1/vulns/{id}` is hydrated and cached, `severity`/`cvss_score`/`fixed_version`/`summary` populate accurately, `MAL-*` is forced to `CRITICAL`, and versionless manifest entries never trigger unversioned OSV queries.
2. **Given** a repository with secrets in `tests/fixtures/` vs `src/config.py`, **When** `scan_repository_secrets()` runs, **Then** each `SecretFinding` carries `context_scope` (`TEST_FIXTURE` vs `PRODUCTION`), `.atrussignore` / `# atruss:ignore` suppressions are honored, and priority-ordered walking scans high-risk config/workflow files first.
3. **Given** a `fallback`-AST repository or a multi-workflow monorepo with 30 `NO_TIMEOUT` warnings, **When** `compute_repository_scorecard()` executes, **Then** unmeasured `fallback` dimensions report `confidence="UNMEASURED"` instead of `100.0 (A)`, `NO_TIMEOUT` penalties are density-capped, and `scorecard_schema_version == "2.0"`.

---

### User Story 2 - Architectural Backbone Depth: 9-Language CST, Layers, Contracts & Multi-CI (Priority: P1)

As a software architect evaluating a polyglot enterprise portfolio, I want Go, Rust, Ruby, PHP, and Elixir repositories to emit true Tree-sitter CST complexity/clones/dead-code/import-edges, Container/Helm/Terraform repositories to emit structured IaC components, Clean/Hexagonal architectures to classify `DOMAIN`/`APPLICATION`/`INFRASTRUCTURE` layers (`ATRUSS-ARCH-003`) and infer architectural styles, API routes/auth guards/databases/brokers to surface as extracted contracts, GitLab CI and Azure Pipelines to normalize into workflow DAGs, and CycloneDX v1.6 SBOMs to include real lockfile dependency edges and GitHub Actions.

**Independent Test**: Run `pytest tests/unit/test_treesitter_engine.py tests/unit/test_multi_ecosystem_support.py tests/unit/test_fitness_engine.py tests/unit/test_contract_extractor.py tests/unit/test_pipeline_security.py` verifying 9-language CST metrics, `ATRUSS-ARCH-003` firing on `DOMAIN -> INFRASTRUCTURE`, extracted API/DB contracts, GitLab/ADO pipeline parsing, and SBOM dependency edges.

**Acceptance Scenarios**:
1. **Given** Go, Rust, Ruby, PHP, and Elixir source fixtures, **When** `orchestrate_full_analysis()` executes, **Then** `ast_engine == "tree-sitter"` with populated cyclomatic/cognitive complexity, clone duplication, dead code, import edges, and 9-ecosystem import reachability.
2. **Given** a Clean/Hexagonal repository where `domain/order.py` imports `infrastructure/sql_repo.py` and exposes FastAPI routes with/without auth decorators, **When** code analysis runs, **Then** `ATRUSS-ARCH-003` flags the layer violation, architectural style tags populate, and `contracts` lists routes, auth guard presence, and external integrations.
3. **Given** a repository with `.gitlab-ci.yml` or `azure-pipelines.yml` and a `package-lock.json`, **When** pipeline and SBOM extraction run, **Then** normalized `PipelineWorkflow` DAGs are constructed and CycloneDX v1.6 `dependencies[].dependsOn` reflects real lockfile edges.

---

### User Story 3 - Architectural-Boundary Security & Passive `--ingest-sarif` Overlay (Priority: P1)

As a platform or AppSec architect who already runs dedicated security scanners (CodeQL, Semgrep, Trivy, Gitleaks), I want Atruss to guard the structural trust boundaries that line scanners miss (`ATRUSS-PIPE-015`–`018`, `ATRUSS-AI-001`–`003`, and high-PageRank architectural risk convergence) and passively ingest external OASIS SARIF v2.1.0 files (`--ingest-sarif`) to project findings onto Atruss's Architecture Tree, PageRank Blast-Radius Hubs, and Code-to-Cloud Topology.

**Independent Test**: Run `pytest tests/unit/test_pipeline_security.py tests/unit/test_agentic_boundaries.py tests/unit/test_sarif_overlay.py` validating `PIPE-015..018`, `AI-001..003`, architectural risk hotspot scoring, and `--ingest-sarif` projection onto `PortableArtifact.external_security_overlay`.

**Acceptance Scenarios**:
1. **Given** a workflow with `workflow_run` artifact execution, `secrets: inherit` to an external workflow, `self-hosted` on `pull_request`, or an unpinned `.github/actions/local/action.yml`, **When** pipeline heuristics run, **Then** `ATRUSS-PIPE-015` through `ATRUSS-PIPE-018` fire with exact line numbers and remediations.
2. **Given** agentic repository files containing hidden Unicode/BiDi characters (`AGENTS.md`/`.cursorrules`), unpinned `npx -y` or literal secrets in `.mcp.json`, or an AI agent workflow on `pull_request_target` with `contents: write`, **When** agentic boundary scanning runs, **Then** `ATRUSS-AI-001` through `ATRUSS-AI-003` emit findings in JSON and SARIF.
3. **Given** external SARIF v2.1.0 files from Trivy or CodeQL passed via `atruss analyze-code --ingest-sarif`, **When** analysis completes, **Then** external findings map onto matching `ArchitectureComponent` nodes and PageRank blast-radius hubs inside `external_security_overlay` with preserved `source_tool` provenance.

---

### User Story 4 - High-Signal Static M3 Observatory, `/drift/` Evolution & Build Acceleration (Priority: P1)

As a CTO, architect, or engineer browsing the static Material Design 3 Astro portal, I want dead UI chips and fake cross-repo `Dockerfile` links fixed, build-time `catalog-history.json` reads memoized for fast builds, rich 6-D grade badges and sortable/URL-synced filters on `/`, a new `/drift/` temporal evolution view over `41+` historical snapshots, sortable/drilldown `/orgs/` benchmarks, and upgraded 4-Tab Repository Detail Views (Cross-Workflow DAGs, Layer/SARIF-Overlay Architecture Tree, API Contracts, 6-Axis Radar, searchable/paginated tables, and direct SBOM/SARIF/Arc42/`llms.txt` downloads).

**Independent Test**: Run `cd web && npm test && npm run build && ASTRO_SITE=https://kumarshaz.github.io ASTRO_BASE=/atruss-code-atlas npm run build`, confirming `0` test failures, zero broken links, `/drift/` rendered cleanly, and dual static builds completing smoothly.

**Acceptance Scenarios**:
1. **Given** `exports/latest/` with 320 repositories and `41+` `catalog-history.json` snapshots, **When** `npm run build` executes, **Then** `web/src/lib/exports-cache.ts` loads `catalog-history.json` once per build, `ArchitectureView.astro` renders `scorecard.overall_grade`, `CrossRepoTopology.astro` excludes fake bare-filename `Dockerfile` collisions, and `/drift/` renders portfolio trend SVG and signal-only deltas.
2. **Given** a repository detail page, **When** inspecting Tabs 2, 3, and 4, **Then** Tab 2 renders Cross-Workflow DAGs + finding filters, Tab 3 exposes Layer/Complexity/SARIF-Overlay coloring + API Contracts, and Tab 4 renders a 6-Axis SVG Radar, Confidence badges, Prod/Test secret toggle, External SARIF Overlay table, and paginated/searchable finding tables without silent truncation.

---

### User Story 5 - Per-Repo AI Context (`llms.txt`), MCP Extensions & Documentation Sync (Priority: P2)

As an AI-assisted engineer or maintainer, I want concise per-repository `llms/{org}-{repo}.txt` artifacts, 4 new read-only MCP architectural/overlay tools (`get_drift_summary`, `get_api_contracts`, `get_external_sarif_overlay`, `find_shared_action_or_package_usage`), synchronized repository documentation (`README.md`, `docs/metrics-methodology.md`, `docs/atruss-code-atlas-prd.md`, `docs/README.md`, `web/README.md`), and full 5-Gate Validator compliance at **Grade `A`**.

**Independent Test**: Run `pytest tests/unit/test_drift_sarif_mcp.py`, `ruff check src/ tests/ scripts/`, and `python scripts/validate_agent_workflow.py --spec specs/011-2026-year-end-architecture` verifying `Grade: A` (`5/5` gates, `0` skipped tests, `0` missing plan targets).

---

## Functional Requirements *(mandatory)*

- **FR-001**: `src/analyzers/dependencies/osv_client.py` MUST hydrate unique OSV vulnerability IDs via `GET /v1/vulns/{id}` (cached in `osv_vulns_cache.json`), populate `severity`/`cvss_score`/`fixed_version`/`summary`, elevate `MAL-*` advisories to `CRITICAL`, deduplicate intra-repo `(id, purl)` entries across `manifest_files`, and extend lightweight import reachability to all 9 ecosystems (`pypi`, `npm`, `nuget`, `maven`, `golang`, `cargo`, `gem`, `composer`, `hex`).
- **FR-002**: `src/analyzers/dependencies/manifest_parser.py` and `osv_client.py` MUST resolve unversioned manifest entries from companion lockfiles where available and MUST NOT submit versionless package queries to OSV.dev (marking unresolved entries `is_unpinned=True`).
- **FR-003**: `src/analyzers/dependencies/secret_scanner.py` MUST tag every `SecretFinding` with `context_scope` (`PRODUCTION`, `CI_WORKFLOW`, `IAC_CONFIG`, `TEST_FIXTURE`, `DOCUMENTATION`, `EXAMPLE`), honor `.atrussignore` and inline `# atruss:ignore` suppressions, walk high-risk config/source paths before tests/docs, and cover modern hyphenated `sk-proj-*`, `sk-ant-*`, and `AIza*` patterns.
- **FR-004**: `src/analyzers/pipeline/heuristics.py` MUST fix existing rule defects: inspect `permissions:` dictionary values for over-scoped write grants (`ATRUSS-PIPE-011`), validate job-level reusable `uses:` and `docker://` actions while ignoring relative `$/.github/actions/*` and distinguishing same-org actions (`ATRUSS-PIPE-008`), inspect `actions/github-script` `with.script` and reduce benign `$GITHUB_ENV` false positives (`ATRUSS-PIPE-009`), and scan `run:` lines individually even when `${{` is present (`ATRUSS-PIPE-004`).
- **FR-005**: `src/analyzers/scorecard.py` MUST emit `scorecard_schema_version="2.0"` and per-dimension `confidence` (`MEASURED`, `ESTIMATED`, `UNMEASURED`), stop rewarding unmeasured `fallback` ASTs with `100.0 (A)`, apply density-normalized / diminishing-returns penalties with critical severity floors, distinguish production vs test secrets, and compute static passive test maturity signals when `coverage_percent` is absent.
- **FR-006**: `src/cli/commands/check.py` MUST execute single-pass via `orchestrate_full_analysis()` (eliminating duplicate analyzer execution) and support `--osv-cache`, `--live-osv`, and `--ingest-sarif` flags instead of hardcoding `vulnerabilities=[]`.
- **FR-007**: `src/analyzers/drift.py` MUST omit unchanged `+0.00` repositories from `drift_report.md` transitions and flag newly introduced critical vulnerabilities, `MAL-*` advisories, production secrets, or agentic boundary findings as explicit regressions.
- **FR-008**: `pyproject.toml`, `requirements.txt`, `src/analyzers/code/treesitter_engine.py`, and `src/analyzers/code/orchestrator.py` MUST expand Tree-sitter CST complexity, clone, dead-code, and import-edge analysis to **Go, Rust, Ruby, PHP, and Elixir**, normalize component type `"module"` to `"MODULE"`, exclude `exports/` and `.cache/` from `SKIP_DIRS`, and provide structured Container/Helm/K8s/Terraform component extraction in `src/analyzers/code/iac_structural.py`.
- **FR-009**: `manifests/ecosystems.yaml`, `manifests/architecture-rules.yaml`, and `src/analyzers/code/fitness_engine.py` MUST classify `Python CLI`, `Dart/Flutter`, and `AI Agent Skills / MCP Toolkit` repositories, map `DOMAIN`/`APPLICATION`/`INFRASTRUCTURE` layers so `ATRUSS-ARCH-003` evaluates cleanly, and infer repository `architecture_styles`.
- **FR-010**: `src/analyzers/code/contract_extractor.py` MUST extract inbound API routes (with auth guard presence), OpenAPI/GraphQL/`.proto` contracts, and outbound database/broker/SDK integrations into `PortableArtifact.contracts` and Arc42 Markdown reports (`src/core/services/report_generator.py`).
- **FR-011**: `src/analyzers/pipeline/parser.py`, `dag_builder.py`, and `src/analyzers/traceability.py` MUST parse `.gitlab-ci.yml` and `azure-pipelines.yml` alongside GitHub Actions, traverse `.github/actions/**/action.yml` composite actions, and emit repo-scoped Code-to-Cloud identifiers preventing bare `Dockerfile` cross-repo collisions.
- **FR-012**: `src/core/exporters/sbom_exporter.py` MUST emit real lockfile transitive `dependencies[].dependsOn` edges, package license metadata where parsed, and `pkg:githubactions/...` workflow action components in CycloneDX v1.6 JSON.
- **FR-013**: `manifests/pipeline-rules.yaml` and `src/analyzers/pipeline/heuristics.py` MUST implement delivery-boundary trust rules `ATRUSS-PIPE-015` (`WORKFLOW_RUN_ARTIFACT_TRUST`), `ATRUSS-PIPE-016` (`SECRETS_INHERIT_EXPOSURE`), `ATRUSS-PIPE-017` (`SELF_HOSTED_UNTRUSTED_TRIGGER`), and `ATRUSS-PIPE-018` (`COMPOSITE_ACTION_UNPINNED_OR_INJECTION`).
- **FR-014**: `src/analyzers/agentic_boundaries.py` MUST implement minimal agentic boundary guardrails `ATRUSS-AI-001` (hidden Unicode/BiDi in agent instruction files), `ATRUSS-AI-002` (unpinned remote execution or literal secrets in `.mcp.json`), and `ATRUSS-AI-003` (AI agent workflows on untrusted triggers with write permissions), wired into `PortableArtifact.agentic_findings` and SARIF v2.1.0 (`src/core/exporters/sarif_exporter.py`).
- **FR-015**: `src/analyzers/sarif_overlay.py` MUST implement passive Bring-Your-Own-Scanner SARIF v2.1.0 ingestion (`--ingest-sarif` on `analyze-code` and `check`), projecting external findings (CodeQL, Semgrep, Trivy, Gitleaks, Snyk) onto matching `ArchitectureComponent` nodes and PageRank blast-radius hubs inside `PortableArtifact.external_security_overlay`, alongside `architectural_risk_hotspots` convergence.
- **FR-016**: `src/core/exporters/org_summary_exporter.py`, `scripts/generate-org-summary.py`, and `web/src/lib/exports-cache.ts` MUST precompute `catalog-index.json`, recalibrate `OrgMaturityScore` using mean Pipeline Health rather than binary `ap_count == 0`, and memoize `catalog-history.json` reads at Astro build time.
- **FR-017**: Command Center (`/`) and Organization Benchmarks (`/orgs/`) components (`OrgHealthStrip.astro`, `RiskFlags.astro`, `RepoCard.astro`, `RepoGrid.astro`, `OrgComparisonTable.astro`, `CrossRepoTopology.astro`) MUST render 6-D grade/security/AST badges, sorting, grade filter chips, URL query sync, multi-vector governance watchlists, sortable/searchable org benchmarks with inline drilldown, and clean repo-scoped Cross-Repo Topology with org and edge-type filters.
- **FR-018**: The Astro portal MUST expose a new **`/drift/`** route (`web/src/content/docs/drift/index.mdx`, `web/src/components/DriftTimelineView.astro`, sidebar entry in `web/astro.config.mjs`) visualizing `catalog-history.json` longitudinal trends and signal-only drift deltas.
- **FR-019**: The 4-Tab Repository Detail View (`RepoTabs.astro`, `PipelineView.astro`, `ArchitectureView.astro`, `ScorecardHeatmap.astro`, `web/src/lib/architecture-tree.ts`) MUST fix `scorecard?.overall_grade`, add direct artifact download links, Cross-Workflow DAGs + finding filters, Layer/Complexity/SARIF-Overlay tree toggles + API Contracts + interactive C2C diagram, and 6-Axis SVG Radar + Confidence badges + Prod/Test secret toggle + External SARIF Overlay + searchable/paginated finding tables.
- **FR-020**: `src/core/exporters/llms_exporter.py`, `src/cli/commands/mcp_server.py`, and repository docs (`README.md`, `docs/README.md`, `docs/metrics-methodology.md`, `docs/atruss-code-atlas-prd.md`, `docs/2026-year-end-enhancement-plan.md`, `web/README.md`) MUST emit per-repo `llms/{org}-{repo}.txt`, expose 4 new read-only MCP tools (`get_drift_summary`, `get_api_contracts`, `get_external_sarif_overlay`, `find_shared_action_or_package_usage`), and keep all documentation and tests synchronized at 5-Gate Validator **Grade `A`**.

---

## Success Criteria *(mandatory)*

- **SC-001 (Clean Security & OSV Signal)**: OSV `/v1/vulns/{id}` hydration populates severity/CVSS/fixed/summary with `MAL-*` graded `CRITICAL`, `0` versionless OSV queries are emitted, and secret `context_scope` separates production from test/doc fixtures (`test_dependencies_osv_sbom.py`).
- **SC-002 (Scorecard v2 Calibration & Single-Pass Gate)**: `fallback` AST dimensions report `UNMEASURED` (never `100.0 / A`), diminishing decay + critical floors prevent zero-saturation, `atruss check` runs single-pass with cached/live OSV & `--ingest-sarif`, and `drift_report.md` suppresses `+0.00` unchanged noise.
- **SC-003 (9-Language Polyglot CST & Architectural Semantics)**: Go, Rust, Ruby, PHP, and Elixir fixtures produce `ast_engine == "tree-sitter"` metrics and import reachability; `ATRUSS-ARCH-003` (`DOMAIN -> INFRASTRUCTURE`), architectural styles, API/DB contracts, and GitLab/ADO CI adapters pass deterministic unit tests.
- **SC-004 (Boundary Posture & `--ingest-sarif` Overlay)**: `ATRUSS-PIPE-015..018`, `ATRUSS-AI-001..003`, `architectural_risk_hotspots`, and external SARIF v2.1.0 ingestion pass full unit and SARIF schema tests without adding external scanner binaries.
- **SC-005 (Fast, High-Signal Static Observatory & `/drift/`)**: Zero dead chips (`overall_grade`), zero fake `env:Dockerfile` topology edges, memoized `exports-cache.ts`, `/drift/` route rendered, upgraded `/` + `/orgs/` + 4-Tab Repo views pass `web` `npm test` and both Astro static builds (`/` and `ASTRO_BASE=/atruss-code-atlas`).
- **SC-006 (AI Context & MCP Parity)**: Per-repo `llms/{org}-{repo}.txt` generates cleanly and all 14 MCP tools (10 existing + 4 new) pass deterministic JSON-RPC tests.
- **SC-007 (Zero-Skip TDD & Lint Purity)**: `ruff check src/ tests/ scripts/` returns `0` issues and `pytest tests/ -v --strict-markers` passes `100%` (`0` failures, `0` errors, `0` skips).
- **SC-008 (5-Gate Validator Grade `A` & Doc Sync)**: `scripts/validate_agent_workflow.py --spec specs/011-2026-year-end-architecture` and `--spec specs/009-unified-atlas-spec` both achieve **`Grade: A`** (`5/5` gates), with all docs updated accurately.
