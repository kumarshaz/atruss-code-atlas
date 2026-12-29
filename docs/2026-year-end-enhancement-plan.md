# Atruss Code Atlas — 2026 Year-End Architectural Audit & Enhancement Plan (Architectural Backbone, Display & Boundary Security Posture)

**Document ID**: `PLAN-ATRUSS-2026-YEAR-END`  
**Version**: `2.0` *(Refocused on Core Architectural Backbone + Non-Bloat Security Posture)*  
**Branch**: `improve/2026-year-end`  
**Date**: 2026-12-29  
**Baseline Audited**: `origin/main` (`4bce895`, 320-repository / 50-organization live production corpus in `exports/latest/`, 41 historical snapshots in `catalog-history.json`)  
**Companion Specs & Docs**: [`docs/atruss-code-atlas-prd.md`](./atruss-code-atlas-prd.md) · [`docs/metrics-methodology.md`](./metrics-methodology.md) · [`specs/011-2026-year-end-architecture/spec.md`](../specs/011-2026-year-end-architecture/spec.md) · [`specs/010-parity-and-hardening/spec.md`](../specs/010-parity-and-hardening/spec.md) · [`.specify/memory/constitution.md`](../.specify/memory/constitution.md)  
**Scope**: Forensic evaluation of **Extraction**, **Display**, and **Architectural-Boundary Security Posture**—deliberately keeping Atruss Code Atlas focused on its uncontested architectural sweet spot rather than turning it into another vulnerability scanner.

---

> **Implementation Status (`2026-12-29` — Executed via Spec `011`)**: This plan is actively executed through **[`specs/011-2026-year-end-architecture/`](../specs/011-2026-year-end-architecture/)** on branch `improve/2026-year-end`. Core extraction, boundary posture, Scorecard v2, drift, `llms.txt`, and 14 MCP tools (**Coordinator Foundation + Wave A + Integration Bridge, `T001`–`T019`**) are merged and green; portal display upgrades, `/drift/`, and docs sync (**Wave B, `T020`–`T027`**) are completing before final 5-Gate Validator sign-off (`T028`).

| Plan Wave | Spec `011` Lane / Tasks | Delivered Modules & Artifacts | Status & Acceptance Checks |
| :--- | :--- | :--- | :--- |
| **Wave 1 (P0)** — Signal Integrity, Scorecard v2 & Quick Fixes | `T002`, `T003`, `T004`, `T006`, `T011`, `T014`, `T016`, `T018`, `T020`, `T026` | `src/models/artifacts.py`, `src/analyzers/dependencies/{osv_client,manifest_parser,secret_scanner}.py`, `src/analyzers/pipeline/heuristics.py`, `src/analyzers/{scorecard,drift}.py`, `src/cli/commands/check.py`, `src/analyzers/code/base.py` (`SKIP_DIRS`), `web/src/lib/exports-cache.ts`, `ArchitectureView.astro` (`overall_grade`), `CrossRepoTopology.astro` | **Core Merged (`T001`–`T019`)** · **Web Finishing (`T020`, `T026`)**<br/>Verified by `test_dependencies_osv_sbom.py`, `test_pipeline_security.py`, `test_scorecard_traceability.py`, `test_drift_sarif_mcp.py`. |
| **Wave 2 (P1)** — 9-Language CST, Layers, Contracts & Multi-CI | `T001`, `T005`, `T007`, `T008`, `T009`, `T010`, `T011`, `T017` | `pyproject.toml`, `requirements.txt`, `src/analyzers/code/{treesitter_engine,iac_structural,fitness_engine,contract_extractor,orchestrator}.py`, `manifests/{ecosystems,architecture-rules}.yaml`, `src/analyzers/pipeline/{parser,dag_builder}.py`, `src/core/exporters/sbom_exporter.py` | **Merged (`T001`–`T019`)**<br/>9-lang CST (`Go`, `Rust`, `Ruby`, `PHP`, `Elixir` added), `ATRUSS-ARCH-003` active, `architecture_styles`, API/DB contracts, GitLab/Azure Pipelines/composite actions, CycloneDX v1.6 `dependsOn` + `pkg:githubactions/...`. Verified by `test_treesitter_engine.py`, `test_multi_ecosystem_support.py`, `test_fitness_engine.py`, `test_contract_extractor.py`. |
| **Wave 3 (P1)** — Boundary Posture & Passive `--ingest-sarif` | `T011`, `T012`, `T013`, `T015`, `T017`, `T018` | `manifests/pipeline-rules.yaml` (`ATRUSS-PIPE-015..018`), `src/analyzers/{traceability,agentic_boundaries,sarif_overlay}.py`, `src/core/exporters/sarif_exporter.py`, `src/cli/commands/{analyze_code,check}.py`, `src/core/services/report_generator.py` | **Merged (`T001`–`T019`)**<br/>`ATRUSS-PIPE-015..018`, `ATRUSS-AI-001..003`, repo-scoped C2C edges (`repo_scoped_target`), `architectural_risk_hotspots`, passive `--ingest-sarif`. Verified by `test_pipeline_security.py`, `test_agentic_boundaries.py`, `test_sarif_overlay.py`. |
| **Wave 4 (P1/P2)** — Observatory UX, `/drift/`, MCP & Docs | `T015`, `T016`, `T019`, `T020`–`T028` | `src/core/exporters/{llms,org_summary}_exporter.py`, `scripts/generate-org-summary.py` (`catalog-index.json`, calibrated `OrgMaturityScore`), `src/cli/commands/mcp_server.py` (14 tools), `web/src/components/*`, `web/src/content/docs/drift/index.mdx`, `README.md`, `docs/*`, `web/README.md` | **Core Merged (`T015`, `T016`, `T019`)** · **Wave B Active (`T020`–`T027`)**<br/>*Deferred follow-up*: `scripts/curate_corpus.py` 372-repo sync, expanded `--random-sample` languages, `is_outdated` registry lookup, and full 372-repo `--timeout 180` SLA recertification (`SC-2026-07`). |

---

## 1. Strategic Positioning & Explicit Non-Goals (The Architectural Backbone Thesis)

Commercial and open-source vulnerability scanners already saturate line-level code scanning (CodeQL, Semgrep, SonarQube), dependency/CVE scanning (Snyk, Dependabot, Grype, Trivy), secret scanning (Gitleaks, TruffleHog, GHAS), and IaC compliance (Checkov, Wiz, Trivy). Rebuilding those rule catalogs inside Atruss Code Atlas would create high maintenance drag and dilute its core differentiator.

**Atruss Code Atlas owns the structural gap that code scanners miss**:
> **Code scanners inspect isolated lines, files, and packages. They are blind to how a system is structurally architected, layered, coupled, built, and shipped across Code, CI/CD Pipelines, and Cloud Infrastructure.**

Atruss's mandate for 2027 is therefore **double-disciplined**:
1. **Deepen the Architectural Backbone (Extraction & Display)**: Polyglot CST metrics across all 9 code ecosystems, true architectural layer semantics (`DOMAIN` / `APPLICATION` / `INFRASTRUCTURE` / `API_ROUTE` / `DATA_ACCESS_LAYER`), API/data/integration contract extraction, Code-to-Pipeline-to-Cloud topology, PageRank structural blast radius, temporal architectural drift, and AI-agentic context (`llms.txt` / MCP).
2. **Protect Security Posture *at the Architectural Boundary* — Without Reinventing Scanners**:
   - Repair existing signal defects in built-in OSV, secret, and pipeline checks so the `Security` scorecard dimension is trustworthy and noise-free.
   - Guard only the **structural trust boundaries** that line-level scanners miss (CI/CD delivery DAG boundaries, architectural entrypoint-to-cloud exposure, and lightweight agentic config hygiene).
   - **Consume external best-in-class scanners via passive `--ingest-sarif`** (mirroring Atruss's existing `--otel-traces` and `--coverage` adapters in `src/analyzers/observability.py`), projecting findings from CodeQL, Semgrep, Trivy, Gitleaks, or Snyk directly onto Atruss's **Architecture Tree, PageRank Blast-Radius Hubs, and Code-to-Cloud Topology**.

### 1.1 Hard Scope Boundary: What Atruss Owns vs. Explicit Non-Goals

| Domain | What Atruss Code Atlas **OWNS** (Sweet Spot) | Explicit **NON-GOALS** (Defer to Dedicated Scanners via `--ingest-sarif`) |
| :--- | :--- | :--- |
| **Code & Architecture** | Polyglot CST complexity/clones/dead-code (9 langs), architectural style & layer boundaries (`DOMAIN`/`INFRA`), API/event/DB contracts, PageRank blast radius, Arc42 generation. | General-purpose SAST / interprocedural taint analysis (use **CodeQL / Semgrep / SonarQube**). |
| **Dependencies & SBOM** | Clean, lockfile-resolved dependency inventory, CycloneDX v1.6 SBOM (with real dependency edges), hydrated OSV baseline signal (no versionless noise), 9-ecosystem import reachability. | Full commercial SCA / VEX vulnerability management workflow or massive proprietary CVE feeds (use **Snyk / Dependabot / Trivy / Grype**). |
| **CI/CD Pipelines** | First-class workflow DAGs, cross-workflow `workflow_call`/`workflow_run` graphs, operational health, and **delivery-boundary trust guardrails** (pinning, permissions, untrusted triggers, secrets handoff). | Exhaustive shell linting or vendor-specific DevSecOps policy engines (complement with **zizmor / actionlint** via SARIF). |
| **Containers & IaC** | Extracting `Dockerfile`, Compose, K8s/Helm, and Terraform **topology & Code-to-Cloud deployment edges** linking code modules to runtime environments. | Maintaining hundreds of CIS/AWS/GCP/K8s/Terraform compliance rules (use **Trivy / Checkov / Wiz** → overlay onto Atruss C2C graph). |
| **Secrets & Agentic Files** | Low-noise built-in hygiene guardrail (prod-vs-test context separation) + recognizing `AGENTS.md`/`SKILL.md`/`.mcp.json` as architectural artifacts with 3 lightweight boundary checks. | Competing with 500-detector secret engines, Git-history scrubbers, or standalone LLM security suites (use **Gitleaks / TruffleHog**). |

---

## 2. Empirical Baseline Audit (`exports/latest/`, N = 320 Live Repositories)

A direct audit of `exports/latest/` (`2026-12-29`, `320` repositories, `50` organizations, `10` ecosystems) and `src/` / `web/src/` uncovered concrete signal inversions and display bugs that undermine both architectural insight and security posture credibility today:

| Area | Empirical Finding (`2026-12-29`) | Verified Root Cause | Code Location |
| :--- | :--- | :--- | :--- |
| **Polyglot AST Blind Spot & Score Bias** | `101 / 320` (`31.6%`) repos run `fallback` AST (Go 51, PHP 20, Rust 12, Ruby 10, Elixir 6, Infra 32); **`98 / 101` (`97.0%`) score a perfect `100.0 (A)` on `Code Quality`** | `treesitter_engine.py` covers 5 languages; fallback emits `0` complexity/duplication/dead-code, which `scorecard.py` rewards with `0` penalty (`100.0 / A`). | `src/analyzers/code/treesitter_engine.py:39-55`, `src/analyzers/scorecard.py:268-287` |
| **Dead Architectural Layer Rule & Case Drift** | `20,014` lowercase `"module"` vs `2,144` `"MODULE"`; **`ATRUSS-ARCH-003` (`DOMAIN -> INFRASTRUCTURE`) fired `0` times**; `32` repos have `0` components; `9` repos `Unknown` (incl. 2 AI agent-skill repos) | `_run_generic_structural()` emits lowercase `"module"`; no analyzer classifies `DOMAIN` or `INFRASTRUCTURE`; agent-skill repos (`medusa-agent-skills`, `metabase/agent-skills`) aren't in `ecosystems.yaml`. | `src/analyzers/code/orchestrator.py:85`, `manifests/architecture-rules.yaml:31-36` |
| **OSV Hydration Bug (100% Unhydrated)** | **`53,269 / 53,269` (`100.0%`)** vulns have `severity="MEDIUM"`, `cvss_score=None`, `fixed_version=None`, `summary=""` (incl. `33` `MAL-*` advisories) | `OSVBatchClient` queries `/v1/querybatch` (which only returns `{id, modified}`) and never hydrates `/v1/vulns/{id}`. | `src/analyzers/dependencies/osv_client.py:424-441, 637-663` |
| **Versionless OSV Phantom CVEs & Duplication** | **`15,051` (`28.3%`)** vulns come from empty `installed_version=""`; **`26,333` (`49.4%`)** are intra-repo duplicates; reachability ignores Go/Rust/Ruby/PHP/Elixir | Querying OSV without a version returns every historical CVE/malware ever filed for a package name; `scorecard.py` deducts `-7` per duplicate row. | `src/analyzers/dependencies/osv_client.py:209-224, 505-552`, `src/analyzers/scorecard.py:308-310` |
| **Secret Scanner Test-Fixture Noise** | **`1,322 / 1,596` (`82.8%`)** secret findings are in tests/fixtures (`1,265`) or docs (`57`), vs `274` (`17.2%`) in production paths | No path context tier (`PROD` vs `TEST_FIXTURE` vs `DOCS`); `max_scan_files = 2000` silently truncates monorepos alphabetically. | `src/analyzers/dependencies/secret_scanner.py:339-466` |
| **Scorecard Zero-Saturation** | Overall grades: **`F: 163, D: 75, C: 42, B: 38, A: 2`**; `security == 0.0` in **`228 / 320` (`71.25%`)**; `pipeline_health == 0.0` in **`82 / 320` (`25.6%`)**; `test_coverage` capped at `70.0` (`0/320` live coverage) | Unbounded linear penalties (`NO_TIMEOUT`: `3,621` hits across `268` repos) wipe out multi-workflow repos to `0.0`, destroying cross-repo ranking signal. | `src/analyzers/scorecard.py:289-439` |
| **Pipeline Heuristic Logic Bugs** | `EXCESSIVE_PERMISSIONS` bypass; `75+` false `UNPINNED_ACTION` on `$/.github/actions/*`; `421` noisy `TEMPLATE_INJECTION` hits; only `1` `PWN_REQUEST_RISK` | `_is_least_privilege_permission()` returns `True` for *any* `dict` (even all-write); `UNPINNED_ACTION` skips `docker://` and job-level `uses:`; `$GITHUB_ENV` flags benign `$VAR`; `HARDCODED_SECRET` skips any `run:` containing `${{`. | `src/analyzers/pipeline/heuristics.py:423, 445-474, 652-736` |
| **`atruss check` Double-Execution & Self-Scan Lag** | `check.py` runs every analyzer twice and hardcodes `vulnerabilities=[]`; self-scan of `atruss-code-atlas` takes `61.1s` (vs ~2s median) | `_run_local_check()` repeats work already completed by `orchestrate_full_analysis()`; `exports/` (`1,631` files) is not in `SKIP_DIRS`. | `src/cli/commands/check.py:55-146`, `src/analyzers/code/base.py` |
| **Display Bugs & ~1.1 GB Build Waste** | Dead Scorecard badge on Tab 3; fake shared `env:Dockerfile` across `53` repos; homepage Risk card only checks Docker-without-CI; `drift_report.md` dumps `320` `+0.00` lines | `ArchitectureView.astro:108` reads `scorecard?.grade` instead of `overall_grade`; `CrossRepoTopology.astro:97,138` groups bare filenames and caps alphabetically at `28`; `ScorecardHeatmap.astro:40-58` parses `3.4 MB` `catalog-history.json` **320 times** during `astro build`. | `web/src/components/{ArchitectureView,CrossRepoTopology,RiskFlags,ScorecardHeatmap}.astro`, `src/analyzers/drift.py` |

---

## 3. Target Architecture: Architectural Backbone + Passive Posture Overlay

Rather than bloating the core engine with generic vulnerability scanner engines, Atruss keeps a **clean hexagonal core** focused on structural architecture and delivery topology, and introduces a **Passive SARIF Overlay Adapter (`--ingest-sarif`)** parallel to `--otel-traces` and `--coverage`.

```mermaid
flowchart TB
    accTitle: Atruss Code Atlas Architectural Backbone and Passive Security Overlay Architecture
    accDescr: Hexagonal architecture centering on Structural Code Architecture, System Contracts, CI/CD Delivery Topology, and Code-to-Cloud Traceability, complemented by repaired lightweight posture guardrails and an external SARIF overlay adapter feeding a fast static Material Design 3 observatory and MCP server.

    subgraph CoreExtract["1. Core Architectural Backbone Extraction (src/analyzers/)"]
        A1["Polyglot Tree-sitter CST (9 Langs)<br/>Complexity · Cognitive · Clones · Dead Code<br/>True Internal Import & Call Graphs"]
        A2["Architectural Semantics & Contracts<br/>DDD/Hexagonal Layers (DOMAIN / INFRA)<br/>Style Inference · API Routes · DB & Queues"]
        A3["CI/CD Delivery & Code-to-Cloud Backbone<br/>Workflow + Cross-Workflow DAGs · Multi-CI<br/>Repo-Scoped Code -> Container/IaC -> Env"]
        A4["Agentic & Workspace Inventory<br/>Monorepo Workspaces · AGENTS.md / SKILL.md<br/>MCP Tool Configs as Architectural Surfaces"]
    end

    subgraph Posture["2. Right-Sized Security Posture Protection (No Scanner Bloat)"]
        P1["Repaired Built-In Baseline Hygiene<br/>Hydrated OSV · No Versionless Phantom CVEs<br/>Prod vs Test Secrets · Fixed PIPE-001..014"]
        P2["Architectural Trust-Boundary Guardrails<br/>CI Delivery Boundaries (PIPE-015..018)<br/>Entrypoint-to-Cloud Exposure · 3 Agentic Checks"]
        P3["Bring-Your-Own-Scanner Overlay (--ingest-sarif)<br/>Ingest CodeQL / Semgrep / Trivy / Gitleaks SARIF<br/>Project onto Architecture Tree & Blast Radius"]
    end

    subgraph Synth["3. Calibration, Graph Synthesis & Temporal Drift"]
        S1["Calibrated 6-D Scorecard v2<br/>Confidence Tags (MEASURED / ESTIMATED / N/A)<br/>Diminishing Decay + Critical Boundary Floors"]
        S2["Structural Blast Radius & Drift v2<br/>PageRank Hub Concentration · Signal-Only Deltas"]
    end

    subgraph Display["4. Static M3 Observatory & AI Context (web/ + exports/latest/)"]
        D1["Command Center (/) & Org Benchmarks (/orgs/)<br/>6-D Grade Cards · Sort/URL State · Posture Watchlist<br/>Clean Cross-Repo Topology · Memoized Build Cache"]
        D2["New Temporal Drift View (/drift/)<br/>41+ Snapshot Architectural & Posture Trends<br/>Structural Erosion & Regression Ledger"]
        D3["Refined 4-Tab Repo Observatory + MCP/llms.txt<br/>Layer/Blast-Radius/Posture Tree Overlays<br/>Cross-Workflow DAGs · SBOM/SARIF Downloads"]
    end

    A1 & A2 & A3 & A4 --> S1 & S2
    P1 & P2 & P3 --> S1 & S2
    S1 & S2 --> D1 & D2 & D3
```

---

## 4. Extraction Enhancements: Deepening the Architectural Backbone

### 4.1 Polyglot CST Depth & Architectural Semantics (`src/analyzers/code/`)
1. **Complete 9-Language Tree-sitter CST Coverage (Completing Spec `010` `FR-004`/`FR-005`)**:
   - Extend `treesitter_engine.py` with precompiled grammar wheels for **Go, Rust, Ruby, PHP, and Elixir** alongside Python, C#, TS/JS, and Java—eliminating the `101/320` fallback blind spot while preserving safe `"fallback"` degradation.
   - Normalize `_run_generic_structural()` component type casing from `"module"` to `"MODULE"` (`orchestrator.py:85`) and add a lightweight structural extractor (`iac_structural.py`) for `infra_devops` repos (Dockerfile stages, Helm charts, K8s Deployments/Services, Terraform modules/resources) so those `32` repos have meaningful architectural graphs rather than raw file lists.
2. **Activate True Architectural Layers & Style Detection (`manifests/architecture-rules.yaml`)**:
   - Fix dead rule `ATRUSS-ARCH-003` (`DOMAIN -> INFRASTRUCTURE`, currently `0` hits across `320` repos) by adding declarative YAML path/symbol layer rules for `DOMAIN` (`domain/`, `core/`, `entities/`, `ports/`, `aggregates/`), `APPLICATION` (`application/`, `usecases/`, `handlers/`, `commands/`, `queries/`), and `INFRASTRUCTURE` (`infrastructure/`, `adapters/`, `persistence/`, `clients/`, `gateways/`).
   - Infer high-level **Architectural Style Signals** (`Hexagonal / Ports & Adapters`, `Clean / Onion`, `Layered N-Tier`, `CQRS`, `Event-Driven`, `Modular Monolith`, `Workspace Monorepo`) directly from folder/import/layer topology to enrich Arc42 Section 4 (*Solution Strategy*) and Section 5 (*Building Block View*).
3. **System Context, API Contracts & Integration Surface Extraction (`contract_extractor.py`)**:
   - Move beyond class/file names to extract the actual **Architectural Boundary Contracts** code scanners ignore:
     - **Inbound Contracts**: HTTP routes (`verb`, `path`, presence of auth guard decorator/middleware) from FastAPI/Flask/Django, ASP.NET Core, Express/NestJS/Next.js, Spring Boot, plus OpenAPI/Swagger, GraphQL `.graphql`, and gRPC `.proto` definitions.
     - **Outbound & Data Integrations**: Detected databases/ORMs (Postgres, MySQL, MongoDB, Redis, ClickHouse, EF Core, SQLAlchemy, Prisma, Hibernate), message brokers (Kafka, RabbitMQ, SQS, NATS, EventBridge), and external API/LLM SDK integrations.
   - Feeds directly into Arc42 **Section 3 (System Scope & Context)** and **Section 6 (Runtime & Data Flow)**—giving architects living boundary diagrams generated deterministically from code.
4. **Ecosystem & Traversal Hygiene**:
   - Exclude `exports/`, `.cache/`, `vendor/`, `third_party/`, and `.terraform/` in `SKIP_DIRS` (cutting `atruss-code-atlas`'s `61.1s` self-scan back to `<5s`).
   - Add `Python CLI (Typer/Click)`, `Dart/Flutter`, and `AI Agent Skills / MCP Toolkit` classifications in `manifests/ecosystems.yaml` (resolving the `9` `Unknown` repos, including `medusajs/medusa-agent-skills` and `metabase/agent-skills`).
   - Consolidate redundant filesystem traversals into a single bounded `RepoInventory` pass shared across code, dependency, secret, pipeline, and traceability analyzers.

### 4.2 Code-to-Pipeline-to-Cloud Backbone & Multi-CI (`src/analyzers/pipeline/`, `src/analyzers/traceability.py`)
1. **Repo-Scoped Code-to-Cloud Edges**:
   - Disambiguate relative container/IaC targets (`{repo}:Dockerfile` internally vs short display label locally) so cross-repo topology graphs never conflate 53 unrelated `Dockerfile`s into one shared node.
   - Enrich `CodeToCloudEdge` with `boundary_exposure` metadata (e.g., public trigger -> build job -> deployment environment) and link `ArchitectureComponent` layers to the `WorkspacePackage` / `ModuleUnit` that ships them.
2. **Multi-CI Platform Normalization**:
   - Add passive adapters for **`.gitlab-ci.yml`**, **`azure-pipelines.yml`**, and **`.github/actions/**/action.yml`** (composite actions) emitting the canonical `PipelineWorkflow` DAG contract so non-GitHub-Actions enterprise portfolios receive full pipeline observability.
3. **True SBOM Dependency Graph Fidelity (`src/core/exporters/sbom_exporter.py`)**:
   - Populate real parent-to-child transitive `dependencies[].dependsOn` edges from lockfiles (`package-lock.json`, `pnpm-lock.yaml`, `uv.lock`, `Cargo.lock`, `go.mod`) instead of empty `[]` (`sbom_exporter.py:129`), capture package licenses where present in lockfiles, and include `pkg:githubactions/...` references in CycloneDX v1.6 so the architectural dependency graph spans both code and CI supply chains.

### 4.3 Calibrated 6-Dimension Scorecard v2 & Signal-Only Drift (`scorecard.py`, `drift.py`)
1. **Instrumentation Confidence & Fair Scoring (`ScorecardDimension.confidence`)**:
   - Add `confidence: "MEASURED" | "ESTIMATED" | "UNMEASURED"` and `scorecard_schema_version: "2.0"`.
   - **End the Blind-Spot Reward**: When `ast_engine == "fallback"`, mark `code_quality` and `maintainability` as `UNMEASURED` (`N/A` rather than `100.0 / A`) and re-normalize composite weights transparently across measured dimensions.
   - **Eliminate Zero-Saturation**: Replace unbounded linear counts on `pipeline_health` and `security` with **density-normalized / diminishing-returns curves** (`NO_TIMEOUT` capped at `-15` instead of `-90`), **deduplicated** `(vuln_id, purl)` counting, reachability weighting, and **hard critical floor caps** (e.g., verified production secret, active `MAL-*`, or `PWN_REQUEST_RISK` caps `Security <= 50 / F`, while dormant transitive CVEs degrade smoothly instead of flatlining 71% of the catalog to `0.0`).
   - **Passive Test Maturity Signals**: When `coverage_percent` is unavailable, derive an `ESTIMATED` score (`40`–`85`) from verifiable static indicators (test-to-source ratio, unit vs integration/e2e test suites, CI test jobs, and CI coverage reporting steps) instead of a flat `70.0` ceiling.
2. **Signal-Only Architectural Drift (`src/analyzers/drift.py`)**:
   - Suppress unchanged `+0.00` repositories from `drift_report.md` so only genuine structural, pipeline, and security deltas surface.
   - Track architectural erosion metrics explicitly: new circular dependencies, new layer boundary bypasses, PageRank hub growth, new critical threats, and grade transitions.

---

## 5. Protecting Security Posture Without Becoming a Vulnerability Scanner

To keep security posture genuinely protected **without building a bloated SAST/SCA/IaC scanner**, security work is strictly bounded to **three high-leverage, low-maintenance pillars**:

### Pillar 1: Repair & Denoise the Existing Built-In Posture Baseline (High Immediate Impact)
Fix what is already shipped in `src/` so every built-in security number is accurate and defensible:
- **OSV Hydration & Versionless Guard (`osv_client.py`)**: Add Phase-2 `/v1/vulns/{id}` hydration with a content-addressed cache (`osv_vulns_cache.json`) so CVSS, severity, fixed versions, and summaries actually populate, and force `MAL-*` advisories to `CRITICAL`. Resolve manifest versions from companion lockfiles before querying; **never** query OSV with an empty version (eliminating `15,051` phantom CVEs and flagging unpinned manifests cleanly instead). Extend lightweight import reachability to Go, Rust, Ruby, PHP, and Elixir.
- **Secret Scanner Context Separation (`secret_scanner.py`)**: Tag findings with `context_scope` (`PRODUCTION`, `CI_WORKFLOW`, `TEST_FIXTURE`, `DOCUMENTATION`) so test vectors (`82.8%` of current hits) are transparently separated from production risk; add priority-ordered file scanning (preventing `max_scan_files = 2000` from dropping `.env` / config / workflow files) and `.atrussignore` / `# atruss:ignore` suppression. Keep the regex set compact and high-precision (fixing the `sk-proj-*` hyphen/underscore gap and adding Anthropic `sk-ant-*` / GCP `AIza*` without chasing a 500-pattern catalog).
- **Fix Concrete Logic Bugs in `ATRUSS-PIPE-001`–`014` (`heuristics.py`) & `check.py`**:
  - Inspect `permissions:` dictionary values (fixing the all-write bypass in `_is_least_privilege_permission()`).
  - Check job-level reusable `uses:` and `docker://` actions in `UNPINNED_ACTION`; ignore relative `$/.github/actions/*` paths; distinguish same-org internal actions from third-party actions.
  - Tighten `$GITHUB_ENV` / `$GITHUB_PATH` taint matching in `TEMPLATE_INJECTION` to eliminate benign shell-variable false positives, and inspect `actions/github-script` `with.script` interpolation.
  - Scan `run:` scripts line-by-line in `HARDCODED_SECRET` instead of skipping the entire step whenever `${{` appears.
  - Refactor `atruss check` (`src/cli/commands/check.py`) to run single-pass (reusing `orchestrate_full_analysis()`) and support `--osv-cache` / `--live-osv` instead of hardcoding `vulnerabilities=[]`.

### Pillar 2: Structural & Delivery-Boundary Security (What Line Scanners Miss)
Add only **tight, topology-level security checks** that directly leverage Atruss's graphs:
1. **CI/CD Delivery-Boundary Rules (`ATRUSS-PIPE-015`–`018` in `manifests/pipeline-rules.yaml`)**:
   - **`ATRUSS-PIPE-015` (`WORKFLOW_RUN_ARTIFACT_TRUST`)**: Privileged `workflow_run` job downloads/executes artifacts from an untrusted PR workflow.
   - **`ATRUSS-PIPE-016` (`SECRETS_INHERIT_EXPOSURE`)**: `secrets: inherit` passed to external or unpinned reusable workflows across repository boundaries.
   - **`ATRUSS-PIPE-017` (`SELF_HOSTED_UNTRUSTED_TRIGGER`)**: `self-hosted` runner triggered by external/untrusted events (`pull_request`, `pull_request_target`, `issue_comment`).
   - **`ATRUSS-PIPE-018` (`COMPOSITE_ACTION_UNPINNED_OR_INJECTION`)**: Traverse `.github/actions/**/action.yml` using the existing pipeline rules so composite actions aren't an unmonitored blind spot.
2. **Architectural Exposure & Blast-Radius Correlation (`src/analyzers/traceability.py` + `fitness_engine.py`)**:
   - Flag **High-Blast-Radius Risk Convergence** directly on the architectural graph—e.g., when a high-PageRank structural hub or an unauthenticated `API_ROUTE` combines with an architectural layer violation, a reachable vulnerability, or an ungated production deployment path. This is pure architectural intelligence no line-level scanner can compute.
3. **Minimal Agentic Architecture Boundary Guardrails (`ATRUSS-AI-001`–`003`)**:
   - Because modern repositories increasingly contain autonomous coding-agent control planes (`AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `.cursorrules`, `.mcp.json`, AI-in-CI workflows), surface them in Discovery/Architecture and enforce just **3 high-precision boundary rules**:
     - `ATRUSS-AI-001`: Hidden Unicode / BiDi control characters (`U+E0000`–`U+E007F`, `U+202A`–`U+202E`, `U+200B`–`U+200F`) in agent instruction files (trojan/invisible instruction tampering).
     - `ATRUSS-AI-002`: Unpinned remote execution (`npx -y`, `uvx`, `docker run :latest`) or plaintext credentials inside committed `.mcp.json` / `mcp.json` tool manifests.
     - `ATRUSS-AI-003`: AI coding/review agent workflows triggered on `pull_request_target` / `issue_comment` with write permissions (`contents: write` / `pull-requests: write`).

### Pillar 3: Bring-Your-Own-Scanner Architectural Overlay (`--ingest-sarif`) — Maximum Security Leverage, Zero Scanner Bloat
Mirroring [`src/analyzers/observability.py`](../src/analyzers/observability.py) (`--otel-traces` and `--coverage`):
- Add **`atruss analyze-code --path . --ingest-sarif <file1.sarif> [--ingest-sarif <file2.sarif> ...]`** (and `atruss check --ingest-sarif ...`).
- Parse standard **OASIS SARIF v2.1.0** outputs produced by **CodeQL, Semgrep, Trivy, Gitleaks, Checkov, Snyk, or zizmor** (`src/analyzers/sarif_overlay.py`).
- **Map external findings by file path & line range onto Atruss's Architectural Backbone**:
  - Tag each `ArchitectureComponent`, folder node in the Architecture Tree, and `CodeToCloudEdge` with its overlaid external findings (`external_findings_count`, `max_severity`, `scanner_tools`).
  - Rank findings by **Architectural Blast Radius × Severity** (*"Which Trivy/CodeQL alerts hit our highest-centrality shared modules or production deployment pipelines?"*).
  - Preserve **strict provenance** (`source_tool`: e.g., `trivy`, `codeql`, `gitleaks`) in `PortableArtifact.external_security_overlay`, the Astro UI, `llms.txt`, and `atruss mcp`—making Atruss the **architectural command layer** on top of an enterprise's existing security stack!

---

## 6. Display & Portal Enhancements (`web/` & Exporters)

Preserving the ratified **Astro 6 + Starlight + Mermaid v12 ELK + Material Design 3** static portal and its **4-Tab Repository Detail View** (keeping UX clean and cohesive rather than sprawling):

### 6.1 Immediate Display Bug Fixes & Build Performance Recovery
1. **Fix Dead Scorecard Chip (`ArchitectureView.astro:108`)**: Change `scorecard?.grade` → `scorecard?.overall_grade` so Tab 3 displays the repository's 6-D grade chip.
2. **Fix Fake Cross-Repo Shared Targets (`CrossRepoTopology.astro:97,138`)**: Stop grouping bare relative filenames (`Dockerfile`, `docker-compose.yml`, `.cursor/Dockerfile`) across unrelated orgs; display genuine cross-repo edges (`workflow_call`, shared org environments, shared workspace packages, and shared third-party Actions/packages), remove the alphabetical `slice(0, 28)` bias, and add interactive **Org** and **Edge-Type** filters.
3. **Eliminate ~1.1 GB Redundant Build I/O (`web/src/lib/exports-cache.ts`)**: Memoize `catalog-history.json` (`3.4 MB`) at module level instead of reading and `JSON.parse()`ing it **320 times** inside `ScorecardHeatmap.astro`, and precompute a compact `exports/latest/catalog-index.json` in `scripts/generate-org-summary.py`—driving full 320-page Astro builds well under `45s`.
4. **Deduplicate Tab 3 vs. Tab 4 Content**: Keep `{org}-{repo}-report.md` self-contained for standalone GitHub/Docs-as-Code viewing, while rendering clean architectural Arc42 sections inside Tab 3 (`ArchitectureView.astro`) without repeating the Scorecard/CVE/Secret tables already rendered interactively in Tab 4.

### 6.2 Elevating Architectural & Executive Perspectives Across the Portal
1. **Upgraded Command Center (`/`)**:
   - **Executive KPI Strip (`OrgHealthStrip.astro`)**: Add `Portfolio Mean 6-D Grade (Measured)`, `Architectural Fitness Compliance %`, `Critical Posture Alerts` (CI Critical + Prod Secrets + Verified High/Critical Reachable CVEs), and `Latest Drift Delta` link.
   - **Actionable Governance Watchlist (`RiskFlags.astro` v2)**: Expand beyond `HasDockerfile && !HasPipeline` to a compact tabbed watchlist surfacing **Architectural Erosion** (circular deps / layer bypasses), **CI/CD Delivery Risks** (missing test gates / critical pipeline rules), **Posture Alerts** (prod secrets / verified critical CVEs), and **Unmanaged Containers**.
   - **Richer `RepoCard.astro` + `RepoGrid.astro`**: Display the **6-D Overall Grade Badge (`A–F`)**, **Security Grade**, and **AST Depth tag (`CST` vs `Structural`)** on every card; add **Sort Controls** (`Overall Score`, `Technical Debt`, `Security Posture`, `Recently Updated`, `A–Z`), **Grade Filter Chips (`A–F`)**, and **URL Query-State Sync** (`?eco=go&grade=C&sort=debt`) for shareable links.
2. **New `/drift/` Architectural & Posture Evolution Route** *(Sidebar Entry)*:
   - Unlock the `41+` historical snapshots already stored in `catalog-history.json` and `exports/latest/drift/drift_report.json` with a clean portfolio trend SVG (Mean Health, Structural Fitness, Posture Score) and a **signal-only change ledger** (added/resolved boundary violations, workflow changes, grade transitions, and new repos).
3. **Upgraded `/orgs/` Leaderboard (`OrgComparisonTable.astro`, `LeaderboardView.astro`, `org_summary_exporter.py`)**:
   - Add client-side **column sorting**, **org search**, and an **inline Org Drilldown** showing all repositories in an organization (instead of linking only to one flagship repo).
   - Recalibrate `OrgMaturityScore` so a single `LOW` `NO_TIMEOUT` warning no longer zeros out the entire 40% quality band (use mean Pipeline Health score instead of binary `ap_count == 0`).
4. **Upgraded 4-Tab Repository Detail View (`RepoTabs.astro` + Tabs 1–4)**:
   - **One-Click Artifact Bar in `RepoTabs.astro`**: Direct download buttons for **CycloneDX SBOM (`.cdx.json`)**, **SARIF v2.1.0 (`.sarif.json`)**, **Canonical JSON**, **Arc42 Markdown**, and **Per-Repo `llms.txt`**.
   - **Tab 2 (`PipelineView.astro`)**: Add interactive **Cross-Workflow DAG view** (`workflow_call`/`workflow_run`), **severity + PageRank blast-radius styling on job nodes**, and **Category (`Delivery Security` vs `Operational`) + Severity filters** on findings.
   - **Tab 3 (`ArchitectureView.astro`)**: Add **Interactive Layer / Complexity / Fitness / SARIF-Overlay coloring toggles** on the Module Architecture Tree, an **Interactive Code-to-Cloud Mermaid Diagram Card** (zoom/pan/SVG/PNG), and an **API Contracts & External Integrations Table** (Arc42 §3 & §5).
   - **Tab 4 (`ScorecardHeatmap.astro`)**: Add a **6-Axis SVG Radar Chart**, explicit **Confidence Badges (`MEASURED` / `ESTIMATED` / `UNMEASURED`)** per dimension, **client-side Search / Filter / Pagination** on Vulnerabilities, Fitness Violations, Secrets (**Production vs. Test/Fixture toggle**), and **External Scanner Overlay (`--ingest-sarif`)**—eliminating silent `.slice(0, 40)` / `.slice(0, 30)` truncation!
5. **AI Coding Agent Context Upgrades (`llms_exporter.py`, `mcp_server.py`)**:
   - Emit concise per-repository **`exports/latest/llms/{org}-{repo}.txt`** alongside portfolio `llms.txt` so coding agents load targeted architectural context in <2k tokens.
   - Add read-only architectural MCP tools (`get_drift_summary`, `get_api_contracts`, `get_external_sarif_overlay`, `find_shared_action_or_package_usage`) and update `MCP_PROTOCOL_VERSION`.

---

## 7. Skeptic Architect Guardrails & Trade-Offs

| Risk / Hidden Cost | Failure Mode if Ignored | Concrete Guardrail |
| :--- | :--- | :--- |
| **1. Scope Creep Back into Scanner Territory** | Well-meaning contributors add dozens of bespoke SAST/IaC/secret regex rules, turning Atruss into a noisy, unmaintainable Trivy/CodeQL clone. | Enforce Section 1.1 **Non-Goals** in PR reviews; route deep vulnerability/SAST/IaC scanning through `--ingest-sarif` while keeping built-in security rules strictly scoped to delivery & architectural boundaries. |
| **2. Offline Determinism vs. OSV Hydration** | Live `/v1/vulns/{id}` calls could break air-gapped execution or Gate 5 SHA-256 determinism (`NFR-DET-01`). | Hydration is strictly opt-in (`--live-osv`) and persisted in a sorted, content-addressed `osv_vulns_cache.json`. Offline runs and unit tests (`httpx.MockTransport`) remain 100% deterministic. |
| **3. Scorecard v1 -> v2 Historical Discontinuity** | Fixing `fallback = 100.0` and `security = 0.0` saturation will shift scores in `catalog-history.json` on rollout day. | Stamp `scorecard_schema_version: "2.0"` into snapshots and mark the calibration boundary visibly on `/drift/` and repo sparklines instead of altering historical records. |
| **4. Static Portal Build Time & HTML Weight** | Un-truncated tables across 320+ pages can inflate build times or HTML size. | Use memoized build caching (`exports-cache.ts`), precomputed `catalog-index.json`, and compact client-side pagination on finding tables; verify dual builds stay `<= 45s`. |

---

## 8. Focused 4-Wave Implementation Plan

Structured as **QRSPI vertical slices** so every wave delivers measurable, tested producer-to-consumer value and passes `scripts/validate_agent_workflow.py` at **Grade `A`**:

```mermaid
flowchart LR
    accTitle: Four-Wave 2026 Year-End Execution Plan
    accDescr: Four focused vertical waves progressing from Wave 1 Signal Integrity and Quick Wins, Wave 2 Architectural Backbone Depth, Wave 3 Boundary Posture and SARIF Overlay, to Wave 4 Observatory UX, Temporal Drift, and 372-Repo SLA Certification.

    W1["Wave 1 (P0 · Foundation)<br/>Signal Repair & Quick Wins<br/>OSV Hydration · No Versionless CVEs<br/>Prod vs Test Secrets · Fixed PIPE-001..014<br/>Scorecard v2 · UI Bugs + Build Cache"]
    W2["Wave 2 (P1 · Core Sweet Spot)<br/>Architectural Backbone Depth<br/>Go/Rust/Ruby/PHP/Elixir CST<br/>DOMAIN/INFRA Layers · Style Inference<br/>API & Data Contracts · Multi-CI · SBOM Tree"]
    W3["Wave 3 (P1 · Right-Sized Security)<br/>Boundary Posture & SARIF Overlay<br/>CI Boundary Rules (PIPE-015..018)<br/>3 Agentic Guardrails · Blast-Radius Exposure<br/>Passive --ingest-sarif Adapter"]
    W4["Wave 4 (P1/P2 · Display & Scale)<br/>Observatory UX, /drift/ & Scale<br/>Rich RepoCards + Sort/URL State · /drift/<br/>Layer/Overlay Tree · Cross-WF DAGs<br/>Per-Repo llms.txt · MCP · 372-Repo SLA"]

    W1 --> W2 --> W4
    W1 --> W3 --> W4
```

### Wave 1 — Signal Integrity, Bug Fixes & Build Acceleration (`P0`)
- **W1.1 — OSV Hydration & Versionless Guard**: Implement `/v1/vulns/{id}` hydration with `osv_vulns_cache.json`, elevate `MAL-* -> CRITICAL`, resolve manifest versions from lockfiles, block versionless OSV queries, and deduplicate `(vuln_id, purl)` records.
- **W1.2 — Secret Context Tiers & Pipeline Rule Fixes**: Add `context_scope` (`PRODUCTION`/`CI_WORKFLOW`/`TEST_FIXTURE`/`DOCUMENTATION`), `.atrussignore`, priority-ordered file walk, and patch `heuristics.py` bugs (`permissions` dict bypass, `docker://` + job-level `uses:`, `$/.github/actions/*`, benign `$GITHUB_ENV`, `HARDCODED_SECRET` `${{` skip, `actions/github-script`).
- **W1.3 — Calibrated Scorecard v2, `atruss check` Unification & Signal-Only Drift**: Add `confidence` tags (`MEASURED`/`ESTIMATED`/`UNMEASURED`), stop rewarding `fallback` AST with `100.0`, apply diminishing decay + critical floors, fix `check.py` double execution + cached/live OSV support, exclude `exports/`/`.cache/` from `SKIP_DIRS`, and filter `+0.00` noise from `drift_report.md`.
- **W1.4 — Portal Quick Fixes & Build Cache**: Fix `ArchitectureView.astro` (`overall_grade`), fix `CrossRepoTopology.astro` (repo-scoped targets + remove alphabetical `28`-edge bias), and add memoized `web/src/lib/exports-cache.ts` (eliminating 320× `catalog-history.json` parsing).

### Wave 2 — Architectural Backbone Depth (`P1` — Core Differentiator & Spec `010` Completion)
- **W2.1 — Full 9-Language Tree-sitter CST & Reachability**: Add Go, Rust, Ruby, PHP, and Elixir grammars to `treesitter_engine.py`; extend import reachability to all 9 ecosystems; normalize `"module"` -> `"MODULE"`; add `iac_structural.py` for Container/Helm/Terraform resource extraction; classify `Python CLI`, `Dart/Flutter`, and `Agent Skills / MCP Toolkit` in `manifests/ecosystems.yaml`.
- **W2.2 — Architectural Layers, Style Detection & Contracts**: Activate `DOMAIN` / `APPLICATION` / `INFRASTRUCTURE` layer mapping (`ATRUSS-ARCH-003`), infer architectural styles (`Hexagonal`, `Clean`, `Layered`, `CQRS`, `Event-Driven`), and implement `contract_extractor.py` (inbound API routes + auth guard detection, OpenAPI/GraphQL/`.proto`, databases/brokers/external SDKs) feeding Arc42 §3 & §5.
- **W2.3 — Multi-CI Adapters, SBOM Dependency Tree & Single-Pass Walker**: Add `.gitlab-ci.yml` and `azure-pipelines.yml` parsers; emit real lockfile `dependencies[].dependsOn`, licenses, and `pkg:githubactions/...` in CycloneDX v1.6; consolidate redundant `os.walk()` calls into one shared `RepoInventory` pass.

### Wave 3 — Architectural-Boundary Security & Passive `--ingest-sarif` Overlay (`P1`)
- **W3.1 — CI Delivery-Boundary & Agentic Boundary Guardrails**: Add `ATRUSS-PIPE-015`–`018` (`workflow_run` artifact trust, `secrets: inherit`, untrusted `self-hosted` triggers, `.github/actions/**/action.yml` composite action traversal) and `ATRUSS-AI-001`–`003` (hidden Unicode/BiDi in agent rules, unpinned/secret `.mcp.json`, untrusted-PR AI-in-CI write workflows).
- **W3.2 — Architectural Exposure & Blast-Radius Convergence**: Correlate high-PageRank architectural hubs, unauthenticated API routes, layer violations, reachable vulns, and ungated production Code-to-Cloud paths into structured `architectural_risk_hotspots`.
- **W3.3 — Bring-Your-Own-Scanner SARIF Overlay (`src/analyzers/sarif_overlay.py`)**: Add `--ingest-sarif <path>` to `analyze-code` and `check`, projecting external CodeQL/Semgrep/Trivy/Gitleaks/Snyk findings onto Atruss's components, Architecture Tree, Code-to-Cloud edges, and blast-radius rankings.

### Wave 4 — Multi-Lens Observatory UX, `/drift/` & 372-Repo SLA Certification (`P1/P2`)
- **W4.1 — Command Center (`/`) & `/orgs/` Upgrades**: Precompute `catalog-index.json`; add 6-D Grade / Security / AST badges to `RepoCard.astro`, sort/grade filters + URL query state to `RepoGrid.astro`, multi-vector governance watchlist to `RiskFlags.astro`, sortable columns + calibrated `OrgMaturityScore` + inline repo drilldown to `/orgs/`, and filtered `CrossRepoTopology.astro`.
- **W4.2 — New `/drift/` Evolution Page & Refined 4-Tab Repo View**: Launch `/drift/` over `catalog-history.json` (`41+` snapshots) + `drift_report.json`; add Cross-Workflow DAGs + blast-radius job styling to Tab 2; add Layer/Complexity/SARIF-Overlay tree toggles + interactive Code-to-Cloud diagram + API Contracts table to Tab 3; add 6-Axis Radar + Confidence tags + searchable/paginated tables (with Prod/Test secret toggle & External SARIF Overlay section) to Tab 4; add SBOM/SARIF/Arc42/`llms.txt` downloads to `RepoTabs.astro`.
- **W4.3 — Per-Repo `llms.txt`, MCP Enhancements & 372-Repo Certification**: Emit `exports/latest/llms/{org}-{repo}.txt`; add architectural & overlay MCP tools; sync `scripts/curate_corpus.py` to 372 repos; expand `--random-sample`; certify `>= 98%` crash-free and `>= 90%` classification accuracy at `--timeout 180`, dual Astro builds `<= 45s`, and `validate_agent_workflow.py` **Grade `A`**.

---

## 9. Measurable Success Criteria (`SC-2026-01` – `SC-2026-07`)

| ID | Target Outcome | Verification Method |
| :--- | :--- | :--- |
| **`SC-2026-01`** | **Polyglot Architectural Depth**: All 9 programming ecosystems produce non-fallback Tree-sitter CST complexity, clones, dead code, and import reachability; `ATRUSS-ARCH-003` (`DOMAIN -> INFRASTRUCTURE`) and API/integration contract extraction are active and verified. | `tests/unit/test_treesitter_engine.py`, `test_multi_ecosystem_support.py`, `test_fitness_engine.py`, `test_contract_extractor.py`. |
| **`SC-2026-02`** | **Clean Built-In Security Signal**: `>= 99%` of OSV findings hydrated with real severity/summary (`0` versionless phantom queries; `MAL-*` = `CRITICAL`); `> 80%` reduction in test/doc secret noise affecting Security scores; `0` false positives on `$/.github/actions/*` and benign `$GITHUB_ENV`. | Corpus audit script on `exports/latest/` + `httpx.MockTransport` unit suites. |
| **`SC-2026-03`** | **Calibrated Scorecard Discrimination**: `< 15%` of repos flatline at `Security == 0.0` (down from `71.25%`); `0` `fallback` repos receive unmeasured `100.0 (A)`; explicit `confidence` tags rendered across UI and JSON. | Statistical distribution check over `exports/latest/` + `test_scorecard_traceability.py`. |
| **`SC-2026-04`** | **Boundary Security & `--ingest-sarif` Overlay**: `PIPE-015..018`, `AI-001..003`, architectural risk hotspots, and external SARIF overlay (tested against real Trivy/CodeQL/Gitleaks SARIF fixtures) project accurately onto components, blast radius, and UI without bloating core dependencies. | Unit & integration tests (`test_sarif_overlay.py`, `test_pipeline_security.py`, `test_agentic_boundaries.py`). |
| **`SC-2026-05`** | **Fast, High-Signal Static Observatory**: Zero dead badges (`overall_grade`), zero fake `env:Dockerfile` topology edges, `/drift/` live over `41+` snapshots, rich sortable `RepoGrid`, searchable Tab 4 tables, and dual Astro builds (`/` + subpath) in `<= 45s` for `320+` pages. | `web` Vitest suite (`npm test`) + timed dual `npm run build`. |
| **`SC-2026-06`** | **Single-Pass PR Gate & Signal-Only Drift**: `atruss check` runs single-pass with cached/live OSV & `--ingest-sarif` support; `atruss diff` suppresses `+0.00` unchanged noise while gating on real architectural or critical posture regressions. | `test_drift_sarif_mcp.py` + `test_horizon2_e2e.py`. |
| **`SC-2026-07`** | **Governance & 372-Repo SLA Compliance**: `ruff check`, `pytest --strict-markers` (`0` skips), `validate_agent_workflow.py` (`Grade: A`), and 372-repo corpus benchmark (`>= 98%` crash-free, `>= 90%` accuracy at `--timeout 180`). | `.github/workflows/tests.yml` + benchmark summary report. |
