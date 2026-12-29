# Atruss Code Atlas: Portable Architectural Backbone & Boundary Posture Observatory

**Passive, zero-agent, offline-capable architectural, boundary-posture, and CI/CD pipeline observability.**

Atruss Code Atlas is a fast, lightweight CLI and static **Material Design 3 (Astro 6 + Starlight + Mermaid v12)** intelligence portal that generates portable Docs-as-Code architecture maps (9-language Tree-sitter CST), API/data contracts, end-to-end Code-to-Pipeline-to-Cloud DAGs, delivery & agentic boundary guardrails, passive Bring-Your-Own-Scanner SARIF overlays (`--ingest-sarif`), and Calibrated **Scorecard v2** A–F Health Grades—without requiring agents, webhooks, databases, or target repository modifications.

- **Documentation & Specification Index**: [`docs/README.md`](./docs/README.md)
- **2026 Year-End Plan & Spec `011` Status**: [`docs/2026-year-end-enhancement-plan.md`](./docs/2026-year-end-enhancement-plan.md) & [`specs/011-2026-year-end-architecture/spec.md`](./specs/011-2026-year-end-architecture/spec.md)
- **Master PRD (Consolidated + Spec `011` Baseline)**: [`docs/atruss-code-atlas-prd.md`](./docs/atruss-code-atlas-prd.md) *(Baseline v1.0 preserved at [`docs/atruss-code-atlas-prd-baseline.md`](./docs/atruss-code-atlas-prd-baseline.md))*
- **Unified SpecKit Specification (`FR-001`–`FR-030`)**: [`docs/atruss-code-atlas-unified-spec.md`](./docs/atruss-code-atlas-unified-spec.md) & [`specs/009-unified-atlas-spec/spec.md`](./specs/009-unified-atlas-spec/spec.md)
- **Metrics & Scoring Methodology (Scorecard v2, Rules & Hotspots)**: [`docs/metrics-methodology.md`](./docs/metrics-methodology.md)
- **Web Portal Guide (`/`, `/orgs/`, `/drift/`, 4-Tab Repo)**: [`web/README.md`](./web/README.md)
- **Agentic SDLC Playbook (QRSPI & Harness Engineering)**: [`docs/agentic-sdlc-guide.md`](./docs/agentic-sdlc-guide.md)

---

## The Value Proposition & Explicit Non-Goals

Enterprises suffer from architectural drift and pipeline fragmentation. Line-level security scanners inspect isolated files and packages, but remain blind to how a system is layered, coupled, built, and shipped across Code, CI/CD Pipelines, and Cloud Infrastructure.

Atruss Code Atlas tells you **what** is being built (9-language CST structure, DDD/Hexagonal layers, API/data contracts & IaC), **how** it gets to production (GitHub Actions, GitLab CI, Azure Pipelines & composite action DAGs), and **where** structural risks converge (boundary violations, delivery/agentic trust gaps, PageRank blast-radius hubs, and overlaid external scanner findings)—outputting deterministic, immutable artifacts (`JSON`, `CSV`, `YAML`, `CycloneDX v1.6`, `SARIF v2.1.0`, `Arc42/Mermaid Markdown`, per-repo `llms.txt`, and a static **Material Design 3 Web Portal**).

### Explicit Non-Goals (BYO-Scanner Philosophy)
Atruss Code Atlas is an **Architectural Backbone & Boundary Posture Observatory**, **not** another vulnerability, SAST, DAST, SCA, or secret scanner:
- **No general-purpose SAST / taint engine**: Run **CodeQL / Semgrep / SonarQube** and project findings onto Atruss's components and PageRank hubs via `--ingest-sarif`.
- **No 500-pattern secret engine or Git-history scrubber**: Built-in secret hygiene separates production vs. test/doc `context_scope`; complement with **Gitleaks / TruffleHog** via `--ingest-sarif`.
- **No exhaustive IaC CIS compliance catalog or commercial VEX platform**: Atruss models Dockerfile/Compose/Helm/K8s/Terraform topology and hydrated OSV baselines; pair with **Trivy / Checkov / Snyk / Grype** via `--ingest-sarif`.

### The Market Gap
* **Unlike SonarQube**, which is blind to CI/CD pipelines, Atruss parses GitHub Actions, GitLab CI, Azure Pipelines, and composite action DAGs and detects delivery-boundary anti-patterns.
* **Unlike GitHub Advanced Security (GHAS)**, which locks insights inside proprietary UI silos, Atruss outputs deterministic, portable Arc42 Markdown, SBOM, SARIF, and JSON schemas you can host anywhere.
* **Unlike Spotify Backstage**, which requires months of manual `catalog-info.yaml` upkeep and active plugin maintenance, Atruss is **100% passive**—it discovers, classifies, and maps repositories automatically in read-only mode.
* **Unlike Datadog CI Visibility**, which lacks source-level architectural context, Atruss links CI workflow triggers directly to **9-language Tree-sitter CST** components, API contracts, and DDD/Hexagonal layers.

---

## What's In It For You? (Value by Stakeholder Group)

Atruss Code Atlas is designed as a multi-lens observability platform where a single passive scan powers tailored insights across five core organizational personas—unifying the **Core Baseline (`v1.0`)** and **Horizon 2 Platform Enhancements (`v2.0` / `FR-021`–`FR-030`)**.

```mermaid
flowchart LR
    accTitle: Atruss Code Atlas Stakeholder Value Topology
    accDescr: Overview showing how the passive Atruss Code Atlas Engine serves five stakeholder groups: Executives, Software Architects, Software Engineers, DevOps and Platform Engineers, and Infrastructure/Cloud/SRE teams.
    Engine["Atruss Code Atlas Engine<br/>Passive CLI · Policy-as-Code YAML · Tree-sitter"]

    Engine --> Exec["a. Executives<br/>6-D A-F Scorecards,<br/>Complexity Heatmaps and Drift Trends"]
    Engine --> Arch["b. Software Architects<br/>Arc42 + C2C Docs, Tree-sitter AST,<br/>Monorepo DAGs and Fitness Rules"]
    Engine --> SWE["c. Software Engineers<br/>End-to-End Traces, PR Diffs,<br/>llms.txt and Stdio MCP Server"]
    Engine --> DevOps["d. DevOps and Platform<br/>CI/CD and Cross-Workflow DAGs,<br/>Supply-Chain Rules and SARIF Gates"]
    Engine --> Infra["e. Infra, Cloud and SRE<br/>Docker/K8s/TF Code-to-Cloud,<br/>Blast Radius and OTel Overlays"]
```

---

### a. Executives (CTOs, VPs of Engineering, CISOs & Engineering Directors)

> **Executive Bottom Line**: Instant, objective, organization-wide engineering portfolio visibility and supply-chain governance with **zero adoption friction** (no developer workflow changes or agent installations required).

* **Core Value**:
  * **Eliminate Blind Spots**: Automatically inventory hundreds of repositories across organizations, classifying languages, frameworks, deployment readiness, and documentation priority (`Tier 1`–`Tier 3`).
  * **Quantify Technical Debt & Risk**: Replace subjective status reports with a deterministic **6-Dimension A–F Weighted Health Scorecard** (*Code Quality*, *Security*, *Maintainability*, *Test Coverage*, *Dependency Health*, *Pipeline Health*) and Composite `technical_debt_score` (`0–100`).
  * **M&A Due Diligence & Compliance Readiness**: Generate audit-ready portfolio catalogs, CycloneDX v1.6 SBOMs, and supply-chain inventories in minutes.
* **Implemented Capabilities (`v1.0` + `v2.0`)**:
  * **27-Column Organization Discovery (`FR-005`, `FR-015`)**: Automated org-wide inventory exporting `repositories.{json,csv,yaml}` with language, framework, Docker/K8s/CI presence, and `DocumentationPriority`.
  * **6-Dimension A–F Scorecard v2 & Debt Estimator (`FR-025`, Spec `011`)**: Calibrated deterministic grading (`scorecard_schema_version: "2.0"`) with `confidence` tiers (`MEASURED` / `ESTIMATED` / `UNMEASURED`), `log2` decay, critical severity floors, and `ScorecardHeatmap.astro` 6-Axis SVG Radar.
  * **Material Design 3 Executive Command Center (`FR-017`, `FR-030`, Spec `011`)**: Interactive web portal (`/`, `/orgs/`, `/drift/`) with KPI strips, multi-vector governance watchlist, sortable/grade-filtered cards, URL query sync, calibrated `OrgMaturityScore`, and repo-scoped `CrossRepoTopology`.
  * **CycloneDX v1.6 SBOM & Signal-Only Drift (`FR-024`, `FR-027`, Spec `011`)**: Export offline-safe `sbom/{org}-{repo}.cdx.json` (real lockfile `dependsOn` edges, licenses, `pkg:githubactions/...`), track snapshots in `catalog-history.json`, visualize trends on `/drift/`, and run `atruss diff --baseline <dir1> --target <dir2>` (suppressing unchanged `+0.00` repos).
  * **100-Repo Stratified Benchmark Harness (`FR-019`, `FR-020`)**: Proven scalability across diverse multi-language portfolios (`tests/fixtures/popular_100_corpus.json`).

---

### b. Software Architects (Enterprise, Principal, Staff & Solution Architects)

> **Architect Bottom Line**: Stop drawing static diagrams that rot on Confluence within a week—generate living **Arc42 + Mermaid** architectural blueprints and enforce declarative architectural boundaries as code.

* **Core Value**:
  * **Living Docs-as-Code**: Automatically reconstruct component topologies (`API_ROUTE`, `SERVICE`, `DATA_ACCESS_LAYER`, `DOMAIN`, `APPLICATION`, `INFRASTRUCTURE`, `UI_COMPONENT`, `MODULE`) and extract API routes, auth guards, schemas, and DB/broker/LLM integrations directly from source code.
  * **Cross-Boundary Governance**: Detect forbidden layer bypasses (`ATRUSS-ARCH-001`–`005`, including `ATRUSS-ARCH-003` `DOMAIN -> INFRASTRUCTURE`), circular dependencies (`nx.simple_cycles`), inferred `architecture_styles`, and `architectural_risk_hotspots` convergence.
  * **Zero-Code Extensibility**: Define new frameworks, layer rules, and CI security policies declaratively in [`manifests/ecosystems.yaml`](./manifests/ecosystems.yaml), [`manifests/architecture-rules.yaml`](./manifests/architecture-rules.yaml), and [`manifests/pipeline-rules.yaml`](./manifests/pipeline-rules.yaml).
* **Implemented Capabilities (`v1.0` + `v2.0` + Spec `011`)**:
  * **9-Language `tree-sitter` CST + IaC Structural Extraction (`FR-012`, `FR-022`, Spec `011`)**: Component extraction, Cyclomatic/Cognitive Complexity, AST Clone Duplication %, Dead Code, and import edges across **Python, C# (.NET), TypeScript/JS, Java, Go, Rust, Ruby, PHP, and Elixir**, plus [`iac_structural.py`](./src/analyzers/code/iac_structural.py) for Dockerfile, Compose, Helm, Kubernetes, and Terraform.
  * **Declarative Architecture Fitness, Styles & Contracts (`FR-023`, Spec `011`)**: Evaluates `manifests/architecture-rules.yaml`, infers `Hexagonal / Ports & Adapters`, `Clean / Layered Architecture`, `CQRS`, `Event-Driven`, and `Modular Monolith / Workspace`, and extracts HTTP/OpenAPI/GraphQL/`.proto`/DB/broker/LLM contracts (`contract_extractor.py`).
  * **Automated Arc42 + Mermaid Reports & Print/PDF (`FR-013`, `FR-030`)**: Self-contained Markdown reports (`{org}-{repo}-report.md`), SVG/PNG diagram downloads, and multi-tab Print/PDF styling.

---

### c. Software Engineering Teams (Tech Leads, Backend/Frontend Devs & AI-Assisted Engineers)

> **Software Engineer Bottom Line**: Understand unfamiliar repositories in minutes, gate PR regressions before merging, and equip your AI coding assistant (Cursor, Claude Code, Antigravity, Copilot) with deterministic graph tools.

* **Core Value**:
  * **10x Faster Onboarding**: Trace components from API routes and CLI commands down through services, data layers, and cloud infrastructure with exact file paths and line numbers.
  * **Safe Refactoring**: Compute PageRank and betweenness centrality blast radius before modifying shared components or workflow jobs.
  * **AI Agent Context Augmentation**: Supply AI coding agents with portfolio and per-repository `llms.txt` summaries and live read-only MCP queries instead of blind grepping.
* **Implemented Capabilities (`v1.0` + `v2.0` + Spec `011`)**:
  * **Model Context Protocol (MCP) Server & Per-Repo `llms.txt` (`FR-029`, Spec `011`)**: Generates `exports/latest/llms/{llms.txt,llms-full.txt}` plus concise per-repo `exports/latest/llms/{org}-{repo}.txt`, and exposes **14 read-only JSON-RPC stdio tools** via `atruss mcp --exports-dir exports/latest`.
  * **Single-Pass PR Quality Gate & Regression Diff (`FR-027`, `FR-028`, Spec `011`)**: Run `atruss check --path . --osv-cache .cache/osv_cache.json --ingest-sarif trivy.sarif --sarif check.sarif.json --fail-on HIGH` or `atruss diff --baseline exports/t1 --target exports/latest --fail-on-regression`.
  * **Agentic Boundary Guardrails (`ATRUSS-AI-001`–`003`, Spec `011`)**: Detects hidden Unicode/BiDi in agent instruction files (`AGENTS.md`/`CLAUDE.md`/`SKILL.md`/`.cursorrules`), unpinned execution or literal secrets in `.mcp.json`, and AI CI workflows triggered on untrusted events with write permissions.
  * **5-Gate Agentic Workflow Validator (`FR-020`)**: Programmatic quality harness ([`scripts/validate_agent_workflow.py`](./scripts/validate_agent_workflow.py)) enforcing `0` stubbed functions, `0` skipped tests, full schema contracts, and SHA-256 determinism.

---

### d. DevOps & CI/CD Platform Engineers

> **DevOps Bottom Line**: Turn opaque YAML workflow jungles into visual, auditable pipeline DAGs and automatically catch critical CI/CD delivery-boundary risks across GitHub Actions, GitLab CI, Azure Pipelines, and local composite actions.

* **Core Value**:
  * **Multi-CI Pipeline Topology Visualization**: Automatically parse `.github/workflows/*.yml`, **`.gitlab-ci.{yml,yaml}`**, **`azure-pipelines.{yml,yaml}`**, and **`.github/actions/**/action.yml`** composite actions into normalized job-dependency DAGs and `workflow_call`/`workflow_run` cross-workflow edges.
  * **18-Rule CI/CD Policy Engine**: Catch operational gaps alongside supply-chain and delivery-boundary rules defined in [`manifests/pipeline-rules.yaml`](./manifests/pipeline-rules.yaml).
  * **Shift-Left CI Security & SARIF Export**: Block high-risk PRs and surface exact line-level annotations in GitHub Code Scanning.
* **Implemented Capabilities (`v1.0` + `v2.0` + Spec `011`)**:
  * **18-Rule Pipeline DAG & Delivery-Boundary Analyzer (`FR-010`, `FR-021`, Spec `011`)**: Operational rules (`PIPE-001`–`003`, `005`–`007`, `012`), supply-chain rules (`PIPE-004`, `008`–`011`, `013`–`014` with fixed dict permission, `docker://`, `$GITHUB_ENV`, and `github-script` checks), plus **`ATRUSS-PIPE-015`** (`WORKFLOW_RUN_ARTIFACT_TRUST`), **`ATRUSS-PIPE-016`** (`SECRETS_INHERIT_EXPOSURE`), **`ATRUSS-PIPE-017`** (`SELF_HOSTED_UNTRUSTED_TRIGGER`), and **`ATRUSS-PIPE-018`** (`COMPOSITE_ACTION_UNPINNED_OR_INJECTION`).
  * **OASIS SARIF v2.1.0 Export & Passive `--ingest-sarif` Overlay (`FR-028`, Spec `011`)**: Export findings via `--format sarif` / `check --sarif`, or ingest external CodeQL/Semgrep/Trivy/Gitleaks SARIF reports via `--ingest-sarif` mapped onto components and PageRank hubs.
  * **Interactive M3 Pipeline & Cross-Repo Topology Explorer (`FR-017`, `FR-030`, Spec `011`)**: `PipelineView.astro` (Cross-Workflow DAGs + finding filters) and repo-scoped `CrossRepoTopology.astro` (org/edge-type filters, no bare `Dockerfile` collisions).
  * **Turnkey GitHub Pages Deployment Pipeline (`FR-018`)**: Preconfigured `.github/workflows/deploy-pages.yml` publishing the entire static observability portal to GitHub Pages.

---

### e. Infrastructure, Cloud & SRE Teams

> **Infra & SRE Bottom Line**: Map how application code connects to Docker containers, Kubernetes/Helm workloads, and Terraform cloud resources, quantify blast radius before incidents happen, and overlay OpenTelemetry traces, coverage, or external scanner SARIF onto static component maps.

* **Core Value**:
  * **Repo-Scoped Code-to-Cloud Traceability**: Bridge application submodules (`WorkspacePackage` / `ModuleUnit`), container/IaC manifests (`Dockerfile`, Compose, Helm, Kubernetes YAML, Terraform HCL), CI/CD deployment jobs, and target runtime environments with `repo_scoped_target` disambiguation.
  * **Blast-Radius & Vulnerability Prioritization**: Identify high-centrality hubs and tag hydrated OSV vulnerabilities with 9-ecosystem import reachability (`REACHABLE_FROM_CI`, `REACHABLE_FROM_RUNTIME`, `UNREACHABLE_DORMANT`).
  * **Air-Gapped & Rate-Limit Resilient**: Operate offline-first with shallow clones (`--depth 1`), cached `osv_vulns_cache.json` hydration, and optional opt-in `--live-osv` scanning.
* **Implemented Capabilities (`v1.0` + `v2.0` + Spec `011`)**:
  * **Arc42 Section 7 Code-to-Cloud Traceability (`FR-026`, Spec `011`)**: Emits repo-scoped `code_to_cloud_edges`, renders interactive 4-stage Mermaid deployment diagrams, and computes `architectural_risk_hotspots` convergence.
  * **Hydrated OSV.dev Engine & Context-Aware Secret Scanner (`FR-024`, Spec `011`)**: Phase-2 `/v1/vulns/{id}` hydration (`osv_vulns_cache.json`), `MAL-*` -> `CRITICAL`, intra-repo `(id, purl)` deduplication, lockfile version resolution with versionless query guard (`is_unpinned=True`), 9-ecosystem reachability, secret `context_scope` (`PRODUCTION`, `CI_WORKFLOW`, `IAC_CONFIG`, `TEST_FIXTURE`, `DOCUMENTATION`, `EXAMPLE`), `.atrussignore` / `# atruss:ignore`, and CycloneDX v1.6 SBOMs with real `dependsOn` edges and `pkg:githubactions/...`.
  * **Runtime Observability, SARIF Overlay & PageRank Blast Radius (`FR-023`, `FR-026`, Spec `011`)**: `--blast-radius <node>`, `--otel-traces <traces.json>`, `--coverage <lcov|cobertura|jest>`, and `--ingest-sarif <file.sarif>` correlate runtime hot paths and external alerts onto architectural hubs.

---

## Feature Matrix (`v1.0` Baseline + `v2.0` Horizon 2 + Spec `011` — Implemented)

| Capability Domain | Feature ID & Name | Status | Primary Personas Served |
| :--- | :--- | :--- | :--- |
| **Ingestion & Discovery** | `FR-005`: Dual-Mode GitHub `/trees` API & Shallow Clone Discovery (27 Columns, incl. `Python CLI`, `Dart/Flutter`, `AI Agent Skills / MCP Toolkit`) | **Implemented** | Executives, Architects, Infra |
| **Policy-as-Code** | `FR-004` / `FR-021` / `FR-023`: YAML Rules (`ecosystems.yaml`, `architecture-rules.yaml`, `pipeline-rules.yaml`) | **Implemented** | Architects, DevOps |
| **Pipeline & Multi-CI** | `FR-009` / `FR-010` / `FR-021` / Spec `011`: 18-Rule CI/CD DAG (`ATRUSS-PIPE-001`–`018`), GitHub Actions + GitLab CI + Azure Pipelines + composite actions & Cross-Workflow Edges | **Implemented** | DevOps, CISO/Executives |
| **9-Language CST & IaC** | `FR-012` / `FR-022` / Spec `011`: Tree-sitter CST (`Python`, `.NET`, `TS/JS`, `Java`, `Go`, `Rust`, `Ruby`, `PHP`, `Elixir`) + `iac_structural.py` (Docker/Compose/Helm/K8s/Terraform) | **Implemented** | Architects, SWE |
| **Fitness, Styles & Contracts** | `FR-023` / Spec `011`: `DOMAIN`/`APPLICATION`/`INFRASTRUCTURE` layers (`ATRUSS-ARCH-003`), `architecture_styles`, API/DB/broker/LLM `contracts`, cycles & `architectural_risk_hotspots` | **Implemented** | Architects, Infra/SRE, SWE |
| **Supply Chain & SBOM** | `FR-024` / Spec `011`: Hydrated OSV (`/v1/vulns/{id}` + `MAL-*`), versionless guard, 9-eco reachability, secret `context_scope`/`.atrussignore`, CycloneDX v1.6 (`dependsOn` + `pkg:githubactions/...`) | **Implemented** | Infra/SRE, CISO, DevOps |
| **Agentic & BYO-Scanner** | Spec `011`: `ATRUSS-AI-001`–`003` guardrails (`agentic_boundaries.py`) + passive `--ingest-sarif` overlay (`sarif_overlay.py`) | **Implemented** | DevOps, AppSec, SWE |
| **Scorecard v2 & Debt** | `FR-025` / Spec `011`: Calibrated 6-D Scorecard (`scorecard_schema_version: "2.0"`, `confidence`, `log2` decay, critical floors, passive test maturity `40–85`) & calibrated `OrgMaturityScore` | **Implemented** | Executives, Architects |
| **Code-to-Cloud & OTel** | `FR-026` / Spec `011`: Repo-scoped Code-to-Cloud graph (`repo_scoped_target`) + `--otel-traces` / `--coverage` Overlay | **Implemented** | Infra/SRE, Architects, SWE |
| **Drift Diff & SARIF Gate** | `FR-027` / `FR-028` / Spec `011`: Signal-only `atruss diff`, single-pass `atruss check` (`--osv-cache`, `--live-osv`, `--ingest-sarif`, `--sarif`) & OASIS SARIF v2.1.0 Exporter | **Implemented** | SWE, DevOps, Architects |
| **AI Context & MCP** | `FR-029` / Spec `011`: Portfolio & per-repo `llms/{org}-{repo}.txt` + Read-Only Stdio MCP Server (`atruss mcp`, **14 Tools**) | **Implemented** | SWE, Architects |
| **Web Portal & `/drift/`** | `FR-017` / `FR-030` / Spec `011`: M3 Astro Portal (`/`, `/orgs/`, `/drift/`), `exports-cache.ts`, `catalog-index.json`, 4-Tab upgrades (Radar, SARIF overlay, Contracts, Cross-WF DAGs, downloads) | **Core Merged / Wave B** | All Stakeholders |
| **Quality & Scale** | `FR-019` / `FR-020`: 372-Repo Production Corpus Benchmark (`--isolated`, `--checkpoint-dir`) & 5-Gate Validator (Grade `A`) | **Implemented** | SWE, Architects, Executives |

---

## Quickstart

```bash
# Clone the repository
git clone https://github.com/kumarshaz/atruss-code-atlas.git
cd atruss-code-atlas

# Create Linux/WSL virtual environment and install
uv venv .venv
source .venv/bin/activate
uv pip install -e ".[dev]"
```

### 1. Structural Analysis, BYO-Scanner SARIF Overlay, Gates, Drift & MCP Server

Atruss Code Atlas outputs deterministic datasets into `exports/{timestamp}/` and synchronizes `exports/latest/` for CLI inspection, PR gating, MCP tooling, and static Material Design 3 portal builds.

```bash
export GH_TOKEN="ghp_xxx"

# 1. Discover repositories across an organization (27-column YAML-driven classification)
atruss discover --org your-org

# 2. Analyze CI/CD pipeline topologies (GitHub/GitLab/Azure/Composite), boundaries & cross-workflow edges
atruss analyze-pipeline --from-discovery ./exports/latest/repos/repositories.json --format sarif

# 3. Deep 9-language CST scan + Arc42, API Contracts, Scorecard v2, SBOM, SARIF & per-repo llms.txt
#    Optionally overlay external scanner SARIF (CodeQL, Semgrep, Trivy, Gitleaks) onto architecture hubs
atruss analyze-code --path ./my-repo --sbom --format sarif --ingest-sarif trivy.sarif

# 4. Run single-pass offline PR quality gate (with optional cached/live OSV & external SARIF overlay)
atruss check --path ./my-repo --osv-cache .cache/osv_cache.json --ingest-sarif codeql.sarif --sarif check.sarif.json --fail-on HIGH

# 5. Compute signal-only snapshot drift diff (omits unchanged +0.00 repos)
atruss diff --baseline ./exports/baseline --target ./exports/latest --fail-on-regression

# 6. Start the read-only stdio MCP server (14 structural, contract, drift & overlay query tools)
atruss mcp --exports-dir ./exports/latest --transport stdio

# 7. Run the Curated Production Corpus Benchmark or Stratified Random Sampler
atruss benchmark --corpus popular-100 --limit 12
atruss benchmark --random-sample 12 --seed 2026

# 8. Run the 5-Gate Agentic Workflow Conformance Validator (Grade A target)
python scripts/validate_agent_workflow.py --spec specs/011-2026-year-end-architecture
```

### 2. Reproducible Corpus Benchmarking, Checkpointing & Portal Refresh

Large-scale exploration across the full 372-repository production corpus (`tests/fixtures/popular_100_corpus.json`) automatically exports `repos/`, `pipelines/`, `reports/`, `sbom/`, `sarif/`, `llms/`, `catalog-history.json`, `benchmark_summary.{json,md}`, `benchmark_manifest.json`, and `anomalies.json` into `exports/latest/`.

To keep multi-GB monorepo scans repeatable and resilient on memory- or time-constrained hosts (e.g., 8 GB RAM VMs or CI runners):

```bash
# 1. Point TMPDIR to a volume with >= 10 GB free space for shallow clones
mkdir -p .cache/tmp .cache/bench_results
export TMPDIR="$(pwd)/.cache/tmp"

# 2. Run automated subprocess-isolated, checkpointed benchmarking
#    - --isolated: frees Tree-sitter/Python memory after each repo & enforces hard timeouts
#    - --checkpoint-dir + --resume: checkpoints each repo JSON and skips completed repos if re-run
#    - --live-osv + --diff-previous: enable live OSV.dev queries & compute daily drift_report.{json,md}
atruss benchmark \
  --corpus popular-100 \
  --isolated \
  --checkpoint-dir .cache/bench_results \
  --timeout 60 \
  --max-concurrent 5 \
  --resume

# Or run the daily curated target list (13 repos) or weekly 320-repo showcase merging updates into exports/latest/ (used by .github/workflows/daily-export.yml)
atruss benchmark \
  --corpus-file manifests/daily-repos.json \
  --merge-latest \
  --isolated \
  --no-resume \
  --live-osv \
  --osv-cache-path .cache/osv_cache.json \
  --diff-previous \
  --timeout 180

# Weekly 320-repo live-HEAD showcase refresh:
atruss benchmark --corpus-file manifests/weekly-repos.json --merge-latest --isolated --no-resume --live-osv --osv-cache-path .cache/osv_cache.json --diff-previous --timeout 180

# 3. (Optional) Replay only failed/timed-out repositories with a higher timeout
atruss benchmark --replay exports/latest/anomalies.json --isolated --timeout 180

# 4. Refresh and verify the Material Design 3 Astro Portal from exports/latest/
cd web
npm run copy-data
npm test
npm run build
# Optional: verify subpath build override for non-custom-domain hosting
ASTRO_SITE=https://kumarshaz.github.io ASTRO_BASE=/atruss-code-atlas npm run build
```

> **Note on Checkpoints**: Checkpoints in `.cache/bench_results/` are local-only scratch state; once `atruss benchmark` completes and publishes `exports/latest/`, clean up `.cache/bench_results/` and `.cache/tmp/` before committing.

---

## Core Architecture (Hexagonal / Ports & Adapters)

To ensure the Python engine remains a clean, deterministic core that powers CLI reports, CI gates, MCP tools, and the Astro Starlight UI, the system enforces strict hexagonal boundaries:
* **Declarative Policy Layer**: [`manifests/ecosystems.yaml`](./manifests/ecosystems.yaml), [`manifests/architecture-rules.yaml`](./manifests/architecture-rules.yaml), and [`manifests/pipeline-rules.yaml`](./manifests/pipeline-rules.yaml).
* **Core Domain (The "Lego" Logic)**: Classification (`src/analyzers/classification.py`), 9-language Tree-sitter CST, IaC structural, contracts & fitness engines (`src/analyzers/code/`), hydrated OSV/manifest/secret scanners (`src/analyzers/dependencies/`), Scorecard v2, repo-scoped Code-to-Cloud, agentic boundaries, passive SARIF overlay & signal-only drift (`src/analyzers/{scorecard,traceability,agentic_boundaries,sarif_overlay,observability,drift}.py`), and multi-CI pipeline DAG heuristics (`src/analyzers/pipeline/`).
* **Inbound Ports (Adapters)**:
  * `CLIAdapter` (`src/cli/commands/`): `discover`, `analyze-pipeline`, `analyze-code` (`--ingest-sarif`), `analyze-coverage`, `benchmark`, `check` (single-pass, `--osv-cache`, `--live-osv`, `--ingest-sarif`), `diff`, `mcp` (**14 read-only tools**).
* **Outbound Adapters (Exporters)**:
  * `GitHubRESTClient` & `GitCloner`: Zero-clone `/git/trees?recursive=1` inspection and shallow (`--depth 1`) ephemeral repository cloning.
  * Exporters (`src/core/exporters/`): Deterministic JSON, CSV, YAML, Arc42 Markdown, CycloneDX v1.6 SBOM (`dependsOn` + `pkg:githubactions/...`), OASIS SARIF v2.1.0, calibrated org rollups + `catalog-index.json`, and portfolio + per-repo `llms/{org}-{repo}.txt` writers writing to `exports/{timestamp}/` and `exports/latest/`.

---

## The Material Design 3 Astro Visualizer (Docs-as-Code)

Atruss Code Atlas includes a zero-backend **Astro 6 + Starlight** web application paired with **Mermaid v12** (`@mermaid-js/layout-elk`) and styled with **Google Material Design 3 (`M3`)** tonal surface tokens ([`web/src/styles/material-theme.css`](./web/src/styles/material-theme.css)), custom M3 logo assets ([`web/src/assets/atruss-logo.png`](./web/src/assets/atruss-logo.png)), and `web/public/favicon.{png,ico}`.

### End-to-End Portal Build Pipeline:
1. **The Generator**: The Python CLI analyzes repositories and outputs canonical datasets, SBOMs, SARIF, portfolio & per-repo `llms.txt`, and Arc42 Markdown reports into `./exports/latest/`.
2. **The Output Bridge**: [`scripts/generate-org-summary.py`](./scripts/generate-org-summary.py) pre-computes calibrated `OrgMaturityScore` rollups (`exports/latest/orgs-summary.json`) and compact index data (`exports/latest/catalog-index.json`). [`scripts/generate-report-stubs.py`](./scripts/generate-report-stubs.py) converts `./exports/latest/` artifacts into 4-tab Material Design 3 Astro MDX pages (`Discovery Overview` | `CI/CD Pipeline DAG` | `Arc42 Code Architecture` | `Scorecard v2 & Boundary Posture`) alongside the Command Center (`/`), `/orgs/` leaderboard (`CrossRepoTopology.astro` with org/edge-type filters, inline org drilldown), and the temporal evolution route (`/drift/`).
3. **The Consumer**: Running `npm run copy-data` inside `./web` regenerates `orgs-summary.json` and `catalog-index.json`, synchronizes `./exports/latest/` into `web/src/data/latest/`, copies `llms*.txt` into `web/public/`, and generates the MDX report routes. Build-time reads of `catalog-history.json` are memoized via `web/src/lib/exports-cache.ts`.
4. **Static Output**: Run `npm run build` in `./web` to build for the custom domain (`https://atruss.shashinkumar.com` at root `/`, optionally overridable via `ASTRO_SITE` / `ASTRO_BASE=/atruss-code-atlas`). The output in `web/dist/` is pure static HTML/CSS/JS ready for GitHub Pages, S3, or internal enterprise hosting.

---

## How Atruss Code Atlas Was Built: QRSPI, Harness Engineering & Multi-Agent Swarms

Atruss Code Atlas was engineered as a living case study in **Specification-Driven Development (`SDD`)** and **Harness Engineering**—documented in full in [`docs/agentic-sdlc-guide.md`](./docs/agentic-sdlc-guide.md) and [`docs/agentic-sdlc-research-and-update-plan.md`](./docs/agentic-sdlc-research-and-update-plan.md):

1. **From `RPI` to `QRSPI` (*Question -> Research -> Spec -> Plan -> Implement*)**:
   - Early iterations (`001`–`006A`) used SpecKit's `Spec -> Plan -> Tasks` loop; Horizon 2 (`006B`–`009`) and **Spec `011`** (`2026-year-end-architecture`) evolved into **QRSPI**, inserting explicit **Question** and forensic audit phases before locking architectural trade-offs and non-goals into `spec.md`.
2. **Harness Engineering (*Feed-Forward Guides + Feedback Sensors*)**:
   - **Feed-Forward Guides** keep agents deterministic: [`specs/011-2026-year-end-architecture/`](./specs/011-2026-year-end-architecture/), [`specs/009-unified-atlas-spec/`](./specs/009-unified-atlas-spec/), [`manifests/ecosystems.yaml`](./manifests/ecosystems.yaml), [`manifests/architecture-rules.yaml`](./manifests/architecture-rules.yaml), and [`manifests/pipeline-rules.yaml`](./manifests/pipeline-rules.yaml).
   - **Feedback Sensors** catch drift automatically: the **5-Gate Agentic Workflow Validator** ([`scripts/validate_agent_workflow.py`](./scripts/validate_agent_workflow.py)), `ruff`, `pytest`, and Astro `npm test && npm run build`.
3. **Parallel Wave Execution via Antigravity Swarms & GitHub-Native Flows**:
   - The **372-repository production corpus** ([`tests/fixtures/popular_100_corpus.json`](./tests/fixtures/popular_100_corpus.json)) and **Spec `011`** upgrades were delivered across disjoint parallel lanes (`signal-supply-chain`, `polyglot-architecture`, `pipeline-boundaries`, `scorecard-drift-mcp`, `web-command-drift`, `web-repo-tabs`, and `docs-spec-sync`).
   - Every branch push and PR runs natively in GitHub Actions: [`.github/workflows/tests.yml`](./.github/workflows/tests.yml) enforces lint, unit, Astro portal dual-builds, integration tests, and the 5-Gate validator, [`.github/workflows/daily-export.yml`](./.github/workflows/daily-export.yml) refreshes `exports/latest/` daily (`05:23 UTC`) from [`manifests/daily-repos.json`](./manifests/daily-repos.json) and weekly (`06:41 UTC` Sundays) across [`manifests/weekly-repos.json`](./manifests/weekly-repos.json), and [`.github/workflows/deploy-pages.yml`](./.github/workflows/deploy-pages.yml) publishes the static portal to GitHub Pages.
