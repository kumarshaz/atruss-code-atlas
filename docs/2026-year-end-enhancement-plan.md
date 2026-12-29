# Atruss Code Atlas — 2026 Year-End Architectural Audit & Enhancement Plan (Extraction, Display & Modern Security Threat Intelligence)

**Document ID**: `PLAN-ATRUSS-2026-YEAR-END`  
**Branch**: `improve/2026-year-end`  
**Date**: 2026-12-29  
**Baseline Audited**: `origin/main` (`4bce895`, 320-repository / 50-organization live production corpus in `exports/latest/`, 41 historical snapshots in `catalog-history.json`)  
**Companion Specs & Docs**: [`docs/atruss-code-atlas-prd.md`](./atruss-code-atlas-prd.md) · [`docs/metrics-methodology.md`](./metrics-methodology.md) · [`specs/010-parity-and-hardening/spec.md`](../specs/010-parity-and-hardening/spec.md) · [`.specify/memory/constitution.md`](../.specify/memory/constitution.md)  
**Scope**: Comprehensive forensic evaluation of **Extraction**, **Display**, and **Modern Security Threat Identification (2025–2026+)** with a phased, constitutionally compliant implementation plan (zero database, zero backend server, deterministic Docs-as-Code & Policy-as-Code).

---

## 1. Executive Verdict: What Works Today vs. Where the Signal Breaks

**Atruss Code Atlas** has already crossed a rare engineering threshold: a stateless, offline-capable, zero-agent Python engine backed by Policy-as-Code YAML manifests, feeding a static Astro 6 + Material Design 3 web portal, CycloneDX v1.6 SBOMs, OASIS SARIF v2.1.0 gates, `llms.txt`, and a 10-tool stdio MCP server—running daily and weekly across **320 live public repositories** (`50` organizations, `10` ecosystems, `2,546` GitHub Actions workflows, `242,681` parsed dependencies, `11,022` Code-to-Cloud edges).

However, a **forensic empirical audit** of the live `exports/latest/` corpus (`2026-12-29`) paired with line-level inspection of `src/` and `web/src/` reveals an urgent **Signal-to-Noise & Perspective Asymmetry**:

> **Core Finding (The Signal Inversion Problem)**: Atruss already captures massive structural surface area, but several silent extraction bugs, unbounded scoring formulas, and display blind spots currently invert signal—flatlining **71.25% (`228/320`)** of repositories to `Security: 0.0 (F)`, rewarding **97.0% (`98/101`)** of unparsed fallback ecosystems with `Code Quality: 100.0 (A)`, misclassifying **100% (`53,269/53,269`)** of OSV advisories (including `33` `MAL-*` malware records) as `MEDIUM` with empty summaries, and leaving the fastest-growing 2025–2026 attack surfaces (**AI/Agentic supply chains, IaC/container misconfigurations, CI cache poisoning, and cross-layer attack paths**) completely unmonitored.

### 1.1 Empirical Baseline Audit Table (`exports/latest/`, N = 320 Repos)

| Telemetry Area | Live Corpus Metric (`2026-12-29`) | Verified Root Cause / Signal Defect | Code Location |
| :--- | :--- | :--- | :--- |
| **OSV Vulnerability Hydration** | `53,269 / 53,269` (`100.0%`) have `severity="MEDIUM"`, `cvss_score=None`, `fixed_version=None`, `summary=""` (incl. `33` `MAL-*` advisories) | `OSVBatchClient` posts to `/v1/querybatch` (which returns only `{id, modified}` stubs) and **never hydrates `/v1/vulns/{id}`**. | `src/analyzers/dependencies/osv_client.py:424-441, 637-663` |
| **Versionless OSV False Positives** | `15,051 / 53,269` (`28.3%`) CVEs have `installed_version=""` (`pom.xml`: 5,357; `package.json`: 4,053; `Cargo.toml`: 2,806; `requirements.txt`: 1,360) | Querying OSV without a version returns **every historical CVE and compromised-version `MAL-*` malware** ever filed for that package name (e.g., phantom `nx`, `chalk`, `axios` malware hits). | `src/analyzers/dependencies/osv_client.py:209-224` |
| **Intra-Repo CVE Duplication** | `26,333 / 53,269` (`49.4%`) are duplicate `(id, package, version)` entries (`26,936` unique) | Manifest + lockfile + multi-workspace sub-packages emit duplicate records; `scorecard.py` deducts `-7` per duplicate line. | `src/analyzers/scorecard.py:308-310` |
| **Ecosystem Reachability Blindness** | Reachability only implemented for 4 of 9 ecosystems (`pypi`, `npm`, `nuget`, `maven`) | `golang` (`1,040` `GO-*`), `cargo` (`2,407` `RUSTSEC-*`), `gem`, `composer`, and `hex` (`176` `EEF-*`) always fall through `_is_runtime_reachable() -> False`. | `src/analyzers/dependencies/osv_client.py:505-552` |
| **Secret Scanner Signal-to-Noise** | `1,596` secrets across `117` repos: **`1,265` (`79.3%`) in tests/fixtures + `57` (`3.6%`) in docs = `82.8%` non-production noise** | No path context/confidence classifier (`PROD` vs `TEST_FIXTURE` vs `DOCS`); `max_scan_files = 2000` silently truncates monorepos; regex misses modern `sk-ant-*`, hyphenated `sk-proj-*`, `hf_*`, `AIza*`, `xox*`. | `src/analyzers/dependencies/secret_scanner.py:94-150, 466` |
| **Scorecard Saturation & Bias** | Grades: **`F: 163, D: 75, C: 42, B: 38, A: 2`**; `security == 0.0` in **`228/320` (`71.25%`)**; `pipeline_health == 0.0` in **`82/320` (`25.6%`)** | Unbounded linear penalties (`NO_TIMEOUT`: `3,621` hits across `268` repos) crush multi-workflow repos to `0.0`, while **`98/101` (`97.0%`) `fallback` AST repos score a perfect `100.0 (A)`** on `code_quality` because unmeasured complexity = `0`. | `src/analyzers/scorecard.py:268-439` |
| **Passive Coverage & OTel Gaps** | `0/320` repos have coverage (`max = 70.0/C`); `0/320` repos have `observability` data; `0/242,681` deps marked `is_outdated` | Passive scans cannot read CI coverage artifacts or live registries; unmeasured dimensions distort weighted averages without confidence indicators. | `src/analyzers/scorecard.py:351-394`, `src/analyzers/observability.py` |
| **Dead & Inconsistent Arch Layers** | `20,014` lowercase `"module"` vs `2,144` `"MODULE"`; **`ATRUSS-ARCH-003` (`DOMAIN -> INFRASTRUCTURE`) fired `0` times** | `_run_generic_structural()` emits lowercase `"module"`; no analyzer classifies `DOMAIN` or `INFRASTRUCTURE` layers; `32/320` repos have `0` components; `9` repos classified `Unknown` (including 2 AI agent-skills repos). | `src/analyzers/code/orchestrator.py:85`, `manifests/architecture-rules.yaml:31-36` |
| **CI/CD Rule Logic Bypasses** | `EXCESSIVE_PERMISSIONS` bypass; `TEMPLATE_INJECTION`: `421` noisy hits; `PWN_REQUEST_RISK`: only `1` hit; `75+` false `UNPINNED_ACTION` on `$/.github/actions/*` | `_is_least_privilege_permission()` returns `True` for *any* `dict` (even `contents: write, id-token: write`); `UNPINNED_ACTION` skips `docker://` and job-level `uses:`; `GITHUB_ENV` flags benign `$VAR >> $GITHUB_ENV`; `HARDCODED_SECRET` skips any `run:` containing `${{`. | `src/analyzers/pipeline/heuristics.py:423, 445-474, 652-736` |
| **`atruss check` Double-Run & Blind Gate** | Re-runs every analyzer twice & hardcodes `vulnerabilities=[]` | `_run_local_check()` invokes `orchestrate_full_analysis()` and then re-runs fitness, workspaces, pipelines, dependencies, secrets, and traceability from scratch while dropping cached/live OSV vulns. | `src/cli/commands/check.py:55-146` |
| **UI Display Bugs & Build Bottleneck** | Dead Scorecard chip on Tab 3; fake `env:Dockerfile` shared across 53 repos; homepage Risk card ignores security; **~1.1 GB redundant JSON parsing per Astro build** | `ArchitectureView.astro:108` reads `scorecard?.grade` instead of `overall_grade`; `CrossRepoTopology.astro:97,138` groups raw filenames (`Dockerfile`) and caps alphabetically at `28` edges; `RiskFlags.astro` checks only `HasDockerfile && !HasPipeline`; `ScorecardHeatmap.astro:40-58` parses `3.4 MB` `catalog-history.json` **320 times** at build time. | `web/src/components/{ArchitectureView,CrossRepoTopology,RiskFlags,ScorecardHeatmap}.astro` |

---

## 2. Target Architecture: Unifying Extraction, Modern Security & Multi-Lens Display

Atruss Code Atlas's unique competitive moat—compared to SonarQube, GHAS, Backstage, Snyk, or `zizmor` alone—is **passive cross-layer correlation**. Rather than bolting on disconnected scanners, the 2026 Year-End upgrade connects **six extraction domains** into a single deterministic **Unified Architecture & Threat Graph**, consumed by **four dedicated portal lenses**, SARIF/SBOM/MCP ports, and drift gates.

```mermaid
flowchart TB
    accTitle: Atruss Code Atlas 2026 Year-End Target Architecture
    accDescr: End-to-end architecture connecting six passive extraction engines into a calibrated scoring and cross-layer attack-path synthesizer, exporting deterministic artifacts to a four-lens Astro portal, SARIF/CycloneDX compliance feeds, and MCP/llms.txt AI interfaces.

    subgraph Extract["1. Enhanced Passive Extraction Layer (src/analyzers/)"]
        E1["Polyglot Tree-sitter CST (9 Langs)<br/>Python · C# · TS/JS · Java<br/>+ Go · Rust · Ruby · PHP · Elixir"]
        E2["Architecture & Contract Extractor<br/>DDD/Hexagonal Layers (DOMAIN/INFRA)<br/>API Routes + Auth Guards · DB/Brokers"]
        E3["Supply-Chain & Threat Intel<br/>Hydrated OSV + CISA KEV + FIRST EPSS<br/>Lockfile Resolution · Install Hooks · Licenses"]
        E4["CI/CD Security Engine v2<br/>ATRUSS-PIPE-001..022 · Composite Actions<br/>GitLab CI / Azure Pipelines Adapters"]
        E5["IaC & Container Security<br/>Dockerfile · Compose · K8s/Helm<br/>Terraform/Bicep · OCI Base Images"]
        E6["AI / Agentic Surface & Modern Secrets<br/>AGENTS.md · CLAUDE.md · .cursorrules · SKILL.md<br/>.mcp.json · Context-Aware 35+ Secret Rules"]
    end

    subgraph Synth["2. Synthesis, Calibration & Attack-Path Engine"]
        S1["Cross-Layer Attack Path Synthesizer<br/>(NetworkX: Trigger -> Code/CI -> Creds -> Cloud)"]
        S2["Calibrated 6-D Scorecard v2<br/>Confidence Tags (MEASURED vs N/A)<br/>Diminishing Decay + Critical Severity Floors"]
        S3["Signal-Only Drift Engine v2<br/>Zero-Noise Deltas · Security Regression Gates"]
    end

    subgraph Contract["3. Canonical Immutable Artifacts (exports/latest/)"]
        C1["reports/*-analysis.json + catalog-index.json<br/>sbom/*.cdx.json (with Actions + OCI + Edges)<br/>sarif/*.sarif.json · drift/ · llms/{org}-{repo}.txt"]
    end

    subgraph Display["4. Four-Lens Static M3 Portal & Agent Ports"]
        D1["Lens 1: Command Center (/)<br/>Multi-Vector Threat Watchlist · Grade Badges<br/>Sort/Filter + URL Query State"]
        D2["Lens 2: Threat & Supply-Chain (/security/)<br/>KEV/MAL Triage · Attack Paths<br/>Shared Dep/Action Blast Radius"]
        D3["Lens 3: Drift & Orgs (/drift/, /orgs/)<br/>41+ Snapshot Timeline · Filtered Topology<br/>Org Drilldown & Security Posture"]
        D4["Lens 4: 5-Tab Repo Deep Dive + MCP v2<br/>Security-Annotated DAGs · Layer Tree<br/>Full Searchable Tables · SBOM/SARIF Downloads"]
    end

    E1 & E2 & E3 & E4 & E5 & E6 --> S1 & S2
    S1 & S2 --> S3 --> C1
    C1 --> D1 & D2 & D3 & D4
```

---

## 3. Extraction Perspectives: Detailed Audit & Enhancement Blueprint

### 3.1 Code Structure, Polyglot AST & Architectural Semantics (`src/analyzers/code/`)

| Current Gap | Concrete Enhancement | Target Files | Constitutional Fit |
| :--- | :--- | :--- | :--- |
| **5 of 9 programming ecosystems lack CST metrics** (`101/320` fallback repos: Go 51, PHP 20, Rust 12, Ruby 10, Elixir 6) | Extend `TreeSitterEngine` with precompiled grammar wheels for **Go, Rust, Ruby, PHP, Elixir** (completing Spec `010` `FR-004`/`FR-005`) while retaining safe `"fallback"` degradation. | `src/analyzers/code/treesitter_engine.py`, `src/analyzers/code/orchestrator.py`, `pyproject.toml` | Zero SDK required; deterministic |
| **Case bug (`"module"` vs `"MODULE"`) & `32` zero-component repos** | Normalize all emitted component types to uppercase (`MODULE`, `IAC_RESOURCE`, `CONTAINER_IMAGE`, `AGENT_SKILL`); extract structured Docker/Helm/Terraform resources for `infra_devops` repos instead of flat generic file entries. | `src/analyzers/code/orchestrator.py:85`, `src/analyzers/code/iac_structural.py` *(new)* | Single canonical schema |
| **Dead layer rule `ATRUSS-ARCH-003` (`DOMAIN -> INFRASTRUCTURE`: 0 hits)** | Add declarative path/symbol-to-layer classification rules in `manifests/architecture-rules.yaml` mapping Clean/Hexagonal/DDD conventions (`domain/`, `core/`, `entities/`, `ports/` -> `DOMAIN`; `adapters/`, `infra/`, `infrastructure/`, `repositories/` -> `INFRASTRUCTURE`) and infer architectural style tags (`Hexagonal`, `Layered`, `CQRS`, `Event-Driven`, `Monorepo`). | `manifests/architecture-rules.yaml`, `src/analyzers/code/fitness_engine.py`, `src/analyzers/code/*_structural.py` | Principle I (Policy-as-Code YAML) |
| **Missing API Contract & Integration Perspective** | Extract concrete API endpoints (HTTP verb + path + auth guard decorator/middleware) from FastAPI/Flask/Django, ASP.NET Core, Express/NestJS/Next.js, Spring Boot, and OpenAPI/GraphQL/`.proto` files, plus external integrations (DBs, queues, LLM SDKs) into `PortableArtifact.contracts` & `integrations`. | `src/analyzers/code/contract_extractor.py` *(new)*, `src/models/artifacts.py` | Enables Attack-Surface & Arc42 §3/§5 views |
| **Self-scan slowdown (`61.1s` on `atruss-code-atlas`) & `Unknown` repos** | Add `exports/`, `.cache/`, `vendor/`, `third_party/`, and `.terraform/` to default `SKIP_DIRS`; add `Typer`/`Click` (Python CLI), `Dart/Flutter`, and `Agent Skills / MCP Toolkit` classifications in `manifests/ecosystems.yaml` (resolving the `9` `Unknown` repos, including `medusa-agent-skills` and `metabase/agent-skills`). | `manifests/ecosystems.yaml`, `src/analyzers/code/base.py`, `src/analyzers/dependencies/manifest_parser.py` | Principle IV (`<=180s` SLA) |

### 3.2 Dependencies, Supply-Chain Integrity & Vulnerability Intelligence (`src/analyzers/dependencies/`)

1. **Two-Phase OSV Hydration with Content-Addressed Cache (`osv_client.py`)**:
   - Phase 1: Batch `POST /v1/querybatch` (`<= 500` queries/request) to collect `(vuln_id, modified)` pairs.
   - Phase 2: Hydrate unique `vuln_id`s missing or stale (`modified` changed) via bounded async `GET /v1/vulns/{id}` into a dedicated `osv_vulns_cache.json` keyed by `vuln_id`.
   - Extract full `CVSS v3/v4` scores, canonical `CVE-*` aliases, `affected[].ranges[].events[].fixed` versions, concise `summary`, and **explicitly force `MAL-*` advisories to `severity = "CRITICAL"`** even when CVSS vectors are absent!
2. **Eliminate Versionless Phantom CVEs (`15,051` False Positives)**:
   - When a manifest entry has `version == ""` (e.g., Maven `<dependencyManagement>` inherited version, pnpm `catalog:`, `workspace:*`, unpinned `requirements.txt`), **first resolve its concrete version from companion lockfiles** (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `uv.lock`, `poetry.lock`, `Cargo.lock`, `go.sum`, `Gemfile.lock`, `composer.lock`, `packages.lock.json`) or parent POM properties.
   - If still unresolved, **do NOT send a versionless package query to OSV.dev**; instead mark `is_unpinned = True` and emit an explicit `ATRUSS-DEP-001 (UNPINNED_DEPENDENCY)` hygiene finding.
3. **Deduplicated Vulnerability Model & Full 9-Ecosystem Reachability**:
   - Group identical `(vuln_id, purl)` entries across multiple manifests in the same repo into one `VulnerabilityRecord` with `manifest_files: list[str]`.
   - Extend `_is_runtime_reachable()` beyond the 4 legacy ecosystems to cover **Go** (`import "..."` in `.go`), **Rust** (`use crate_name::` / `extern crate` in `.rs`), **Ruby** (`require`/`require_relative` in `.rb`), **PHP** (`use Vendor\Pkg` in `.php`), and **Elixir** (`alias`/`import`/`use` in `.ex`), upgrading to **Tree-sitter import-edge matching** to distinguish `DIRECT_IMPORTED`, `TRANSITIVE_LOCKED`, `DEV_TEST_ONLY`, `REACHABLE_FROM_CI`, and `UNREACHABLE_DORMANT`.
4. **CISA KEV, FIRST EPSS, Install Hooks & License Compliance**:
   - Add cacheable offline-safe **CISA KEV** (`known_exploited_vulnerabilities.json`) and **FIRST EPSS** (`api.first.org/data/v1/epss`) enrichers adding `is_kev: bool`, `epss_score: float | None`, and `epss_percentile: float | None` to `VulnerabilityRecord`.
   - Populate `DependencyRecord.is_outdated` / `latest_version` (Spec `010` `FR-001`, opt-in/cached) and `license` (parsed from lockfiles/manifests) with copyleft/unknown-license policy checks.
   - Detect **`preinstall` / `postinstall` / `install` lifecycle scripts** in `package.json` / `package-lock.json` and arbitrary `setup.py` `cmdclass` hooks (`ATRUSS-DEP-002`).
5. **CycloneDX v1.6 SBOM Fidelity (`sbom_exporter.py`)**:
   - Emit **GitHub Actions & reusable workflows** as `pkg:githubactions/owner/repo@ref` components and **Dockerfile base images** as `pkg:oci/image@digest_or_tag` components.
   - Populate actual parent-to-child transitive edges in SBOM `dependencies[].dependsOn` (currently `[]` for all libraries at `sbom_exporter.py:129`) from lockfile dependency graphs (`package-lock.json` v2/v3, `pnpm-lock.yaml`, `uv.lock`, `Cargo.lock`, `go.mod`).

### 3.3 Pipeline, Code-to-Cloud & Multi-CI Extraction (`src/analyzers/pipeline/`, `src/analyzers/traceability.py`)

1. **Harden Existing Rules (`ATRUSS-PIPE-004`, `008`–`011`)**:
   - `ATRUSS-PIPE-004`: Scan line-by-line instead of skipping an entire `run:` script when `${{` appears once (`heuristics.py:423`).
   - `ATRUSS-PIPE-008`: Scan **job-level `uses:`** (reusable workflows), **Docker actions** (`docker://img:tag` without `@sha256:`), and **composite actions** (`.github/actions/**/action.yml`); ignore relative `$/.github/actions/` prefixes; distinguish same-org actions (`LOW`/`INFO`) from external third-party actions (`HIGH`) and optionally flag unpinned `actions/*` (`MEDIUM`).
   - `ATRUSS-PIPE-009`: Inspect `actions/github-script` `with.script` blocks; add `github.event.commits[*].message`, `github.event.head_commit.*`, `github.event.workflow_run.*`, and `inputs.*`; restrict `$GITHUB_ENV`/`$GITHUB_PATH` alerts to taint-bearing expressions or unquoted command substitution rather than benign `$HOME` / `$TAG` assignments.
   - `ATRUSS-PIPE-010`: Expand beyond `pull_request_target` + explicit `actions/checkout` ref to detect `workflow_run` + `download-artifact` execution, `issue_comment` + `gh pr checkout`, `refs/pull/.../merge`, and `pull_request_target` calling reusable workflows with `secrets: inherit`.
   - `ATRUSS-PIPE-011`: Inspect `permissions` dictionary values (`heuristics.py:471`), flagging workflow-level `write` grants (`contents: write`, `id-token: write`, `packages: write`, `actions: write`, `security-events: write`) when not scoped to a single deploy job.
2. **Multi-CI Platform Parsers**:
   - Add normalized adapters for **`.gitlab-ci.yml`**, **`azure-pipelines.yml`**, and **`.github/actions/**/action.yml`** into the same `PipelineWorkflow` contract so non-GitHub-Actions enterprise repos do not appear as `workflows=0`.
3. **Scoped Code-to-Cloud Targets (`traceability.py`)**:
   - Qualify relative container/IaC targets with repository scope (`{repo}:Dockerfile`) for cross-repo aggregation while keeping short display labels locally, eliminating the fake shared `env:Dockerfile` collision.

### 3.4 Calibrated Scoring, Drift & PR Gate (`scorecard.py`, `drift.py`, `check.py`)

1. **Scorecard v2 Calibration (Fixing 71.25% Zero-Saturation & Blind-Spot Inflation)**:
   - Add `confidence: Literal["MEASURED", "PARTIAL", "ESTIMATED", "UNMEASURED"]` to `ScorecardDimension`.
   - **Never award `100.0 (A)` for unmeasured fallback ASTs**: when `ast_engine == "fallback"`, mark `code_quality` and `maintainability` as `UNMEASURED` (excluded from weighted denominator, or transparently capped at neutral `N/A` rather than `100.0`).
   - **Diminishing-Returns Density Decay + Hard Severity Floors** for `security` and `pipeline_health`:
     - Normalize `NO_TIMEOUT` / `NO_CACHE` operational findings by workflow/job count (`min(15, rate * 25)`) so a 20-workflow monorepo isn't crushed to `0.0` by `LOW` timeout hints.
     - Deduplicate vulnerabilities by `(vuln_id, purl)` and weight by **Reachability × Exploitability**:
       - `MAL-*` or `CISA KEV` or reachable `CRITICAL` CVE: heavy deduction + **hard cap (`Security <= 45 / F`)**.
       - Production-path high-confidence secret or `PWN_REQUEST_RISK`: heavy deduction + **hard cap (`Security <= 50 / F`)**.
       - `UNREACHABLE_DORMANT` transitive `MEDIUM` CVEs or `TEST_FIXTURE` secret matches: damped logarithmic penalty (`min(15, 4 * log2(1 + n))`) so real risks remain clearly separable from background dependency noise!
   - **Passive Test Maturity Signals**: When `coverage_percent` is unavailable, differentiate `test_coverage` (`40`–`85`, tagged `ESTIMATED`) using verifiable static evidence: test-to-source file ratio, CI test gate presence, multi-tier tests (unit + integration/e2e), and CI coverage reporting steps (`pytest --cov`, `codecov`, `jacoco`, `lcov`).
2. **Fix `atruss check` (`src/cli/commands/check.py`)**:
   - Reuse the result from `orchestrate_full_analysis()` instead of running all analyzers twice (~2x faster local PR gate).
   - Add `--osv-cache`, `--live-osv`, `--kev-cache`, `--fail-on-kev`, and `--ignore-test-secrets` flags so PR gates evaluate real vulnerability & modern security posture.
3. **Signal-Only Drift Engine (`src/analyzers/drift.py`)**:
   - Omit unchanged (`score_delta == 0.00` and zero finding deltas) repositories from `Scorecard Transitions` in `drift_report.md`.
   - Treat newly introduced **CRITICAL/HIGH vulnerabilities**, **`MAL-*` packages**, **CISA KEV CVEs**, **production secrets**, **IaC critical misconfigs**, and **AI/Agentic threat findings** as explicit `REGRESSIONS` that fail `--fail-on-regression`.

---

## 4. Modern Security Threat Intelligence Avenues (2025–2026+ Landscape)

Because Atruss already has passive access to **Source CSTs + Lockfiles + CI/CD Workflow YAMLs + Docker/K8s/Terraform + Agent Configs + Cross-Repo Topologies**, it can detect **five modern threat classes** deterministically, offline-first, and via Policy-as-Code YAML manifests—without turning into a bloated commercial SAST platform.

```mermaid
flowchart LR
    accTitle: Five Modern Security Threat Detection Avenues for Atruss Code Atlas
    accDescr: Five passive security threat detection domains feeding into a Cross-Layer Attack Path Synthesizer: AI and Agentic Supply-Chain Threats, Next-Gen CI/CD Attacks, Exploit-Prioritized Dependency Intelligence, IaC and Container Misconfigurations, and High-Precision Tree-sitter Security Sinks and CBOM.

    A1["A. AI & Agentic Threats<br/>Hidden Unicode / Rules Backdoor<br/>Unpinned .mcp.json · AI-in-CI Injection"]
    A2["B. Next-Gen CI/CD Attacks<br/>Cache Poisoning · workflow_run Trust<br/>secrets: inherit · Public Self-Hosted"]
    A3["C. Exploit-Driven SCA<br/>Hydrated OSV + MAL-* CRITICAL<br/>CISA KEV · FIRST EPSS · Install Hooks"]
    A4["D. IaC & Container Security<br/>Dockerfile Root/Unpinned · K8s Priv/RBAC<br/>docker.sock · Terraform 0.0.0.0/0 & IAM *"]
    A5["E. Tree-sitter Sinks & CBOM<br/>Unauth API Routes · Shell/Deser Sinks<br/>35+ Modern Secrets · PQC Crypto Inventory"]

    SYN["Cross-Layer Attack Path Synthesizer<br/>(Deterministic NetworkX Threat Chains +<br/>Cross-Repo Shared Blast Radius)"]

    OUT["Unified Outputs:<br/>SARIF v2.1 · CycloneDX 1.6 (VEX+CBOM)<br/>Portal /security/ Lens · MCP Threat Tools"]

    A1 & A2 & A3 & A4 & A5 --> SYN --> OUT
```

### Avenue A: AI & Agentic Supply-Chain Security (`manifests/agentic-security-rules.yaml`, `ATRUSS-AI-001`..`008`) — *Highest 2026 Differentiation*

Modern repositories increasingly embed instructions, skills, and tool configs that steer autonomous AI coding agents with developer or CI privileges (already visible in `exports/latest/`: `medusajs/medusa-agent-skills`, `metabase/agent-skills`, and `11` repos containing `.cursor/Dockerfile`).

| Rule ID | Threat Vector | Static Passive Detection Mechanism | Default Severity |
| :--- | :--- | :--- | :---: |
| **`ATRUSS-AI-001`** | **Rules File Backdoor / Hidden Unicode Prompt Injection** | Scan `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `.cursorrules`, `.cursor/rules/*.mdc`, `.github/copilot-instructions.md`, `.windsurfrules`, `.clinerules` for invisible Unicode Tag characters (`U+E0000`–`U+E007F`), zero-width obfuscation (`U+200B`–`U+200F`), and BiDi overrides (`U+202A`–`U+202E`, `U+2066`–`U+2069`, Trojan Source CVE-2021-42574). | `CRITICAL` |
| **`ATRUSS-AI-002`** | **Malicious Instruction / Exfiltration Directive in Agent Files** | Flag agent rules/skills instructing agents to curl/pipe shell scripts (`curl ... \| sh`), read `~/.ssh`/`.env`/tokens, disable security tests/linters, or exfiltrate workspace state to external domains. | `HIGH` |
| **`ATRUSS-AI-003`** | **Unpinned / Rug-Pull MCP Server Invocation** | Parse `.mcp.json`, `mcp.json`, `.cursor/mcp.json`, `.vscode/mcp.json`, `claude_desktop_config.json`; flag `npx -y <pkg>` / `uvx <pkg>` / `docker run <img:latest>` lacking exact pinned version/digest. | `HIGH` |
| **`ATRUSS-AI-004`** | **Hardcoded Secrets or Unauthenticated Remote MCP Transport** | Flag literal tokens/keys inside MCP server `env` blocks or remote `http://` / `0.0.0.0` SSE/Streamable-HTTP MCP servers without auth headers. | `CRITICAL` |
| **`ATRUSS-AI-005`** | **Indirect Prompt Injection in AI-Powered CI/CD Workflows** | Detect workflows invoking LLM/coding agents (`claude-code-action`, `openai/codex`, `copilot`, `anthropic`, custom LLM PR bots) triggered by untrusted external events (`pull_request_target`, `issue_comment`, `issues`) with `contents: write` or `pull-requests: write` permissions. | `CRITICAL` |
| **`ATRUSS-AI-006`** | **Unsafe MCP Tool Handler Sinks (Code AST)** | Correlate Python/TS functions decorated/registered as MCP tools (`@mcp.tool`, `server.tool`, `call_tool`) that invoke `subprocess(..., shell=True)`, `eval`/`exec`, or unconstrained filesystem writes. | `HIGH` |
| **`ATRUSS-AI-007`** | **AI Agent Sandbox Escape / Over-Privileged Devcontainer** | Inspect `.cursor/Dockerfile`, `.devcontainer/devcontainer.json` for `--privileged`, Docker socket mounts (`/var/run/docker.sock`), or host-network access granted to autonomous coding environments. | `HIGH` |
| **`ATRUSS-AI-008`** | **Unbounded LLM SDK / Model Endpoint Governance** | Inventory LLM SDKs (`openai`, `anthropic`, `google-genai`, `langchain`, `mcp`) and flag unpinned model strings or plaintext API keys passed to client constructors. | `LOW` / `INFO` |

### Avenue B: Next-Generation CI/CD Supply-Chain Threats (`manifests/pipeline-rules.yaml`, `ATRUSS-PIPE-015`..`022`)

Closing post-2025 attack patterns seen in `tj-actions/changed-files` (CVE-2025-30066), `ultralytics` cache poisoning, `GhostAction`, and `reviewdog`:

| Rule ID | Threat Vector | Detection Logic | Severity |
| :--- | :--- | :--- | :---: |
| **`ATRUSS-PIPE-015`** | **CI Cache Poisoning (`Cacheract` / `ultralytics` Vector)** | Untrusted PR trigger (`pull_request_target`, `issue_comment`) shares `actions/cache` or setup-action cache key scope with privileged release/publish workflows. | `HIGH` |
| **`ATRUSS-PIPE-016`** | **Privileged `workflow_run` Artifact Execution** | Workflow triggered on `workflow_run` downloads artifacts (`actions/download-artifact`) and executes scripts/binaries or extracts them into workspace with write permissions. | `CRITICAL` |
| **`ATRUSS-PIPE-017`** | **`secrets: inherit` to External / Unpinned Reusable Workflow** | Job uses `uses: org/repo/.github/workflows/...@ref` with `secrets: inherit`, leaking the entire secret store across trust boundaries. | `HIGH` |
| **`ATRUSS-PIPE-018`** | **Self-Hosted Runner Exposed to Untrusted Public Triggers** | Public repository (or `pull_request` / `issue_comment` trigger) executes on `runs-on: self-hosted`, allowing external fork PRs to compromise internal networks. | `CRITICAL` |
| **`ATRUSS-PIPE-019`** | **Unpinned Workflow `container:` / `services:` / `docker://` Action** | Mutable image tags (`:latest`, `:22`) without `@sha256:` immutable digests in CI execution containers or Docker actions. | `MEDIUM` |
| **`ATRUSS-PIPE-020`** | **Composite Action & Reusable Workflow Transitive Pinning** | Recursively parse `.github/actions/**/action.yml` and job-level `jobs.<id>.uses` for unpinned actions, template injections, and `curl \| bash` installers. | `HIGH` |
| **`ATRUSS-PIPE-021`** | **Workflow-Level Write Permission Over-Scoping** | Top-level `permissions:` grants `write` scopes (`contents`, `id-token`, `packages`, `actions`, `security-events`) across all jobs instead of scoping minimally to individual deploy jobs. | `HIGH` |
| **`ATRUSS-PIPE-022`** | **Missing Build Provenance / Artifact Attestation on Release Jobs** | Release/publish jobs pushing to npm, PyPI, Docker/GHCR, or Maven without `actions/attest-build-provenance`, `cosign`, or `id-token: write` trusted publishing (SLSA Level 2/3 gap). | `LOW` |

### Avenue C: Exploitability-Driven Dependency & Supply-Chain Threat Intelligence (`ATRUSS-DEP-001`..`005`)

- **`MAL-*` Active Malware Elevation (`CRITICAL`)**: Once OSV `/v1/vulns/{id}` is hydrated and versionless queries are stopped, any verified `MAL-*` match on a pinned dependency triggers an immediate `CRITICAL` malware alert.
- **CISA KEV + FIRST EPSS Triage (`ATRUSS-DEP-003`)**: Prioritize vulnerabilities actively exploited in the wild (`is_kev = True`) or high exploitation probability (`epss >= 0.70`), combined with AST reachability (`DIRECT_IMPORTED` > `TRANSITIVE_LOCKED` > `DEV_TEST_ONLY` > `UNREACHABLE_DORMANT`).
- **Package Lifecycle Install Script Detection (`ATRUSS-DEP-002`)**: Flag `preinstall` / `postinstall` / `prepare` scripts executing shell/network commands in `package.json` / `package-lock.json` (primary infection vector of 2025–2026 npm worms like `Shai-Hulud` and compromised `nx`/`chalk` releases) and arbitrary `setup.py` execution hooks.
- **GitHub Action Vulnerability Scanning (`ATRUSS-DEP-004`)**: Include `pkg:githubactions/...` entries in OSV batch queries so compromised GitHub Actions are flagged alongside npm/PyPI/Go packages.
- **Unpinned / Non-Canonical Dependency Sourcing (`ATRUSS-DEP-001`, `ATRUSS-DEP-005`)**: Flag direct URL/git-branch dependencies (`git+https://...@main`), typosquatting/dependency-confusion risk (unscoped private-looking names without registry lock), and missing lockfiles.

### Avenue D: IaC, Container & Cloud-Native Security (`manifests/iac-rules.yaml`, `ATRUSS-IAC-001`..`016`)

`258/320` corpus repos already have Code-to-Cloud container/IaC edges, yet **0** IaC security checks run today. Adding pure-Python, zero-binary parsers (`yaml`, HCL/regex/tree-sitter):
- **Dockerfiles (`ATRUSS-IAC-001`..`005`)**: Missing non-root `USER`, unpinned `FROM :latest`/tag without `@sha256:`, `curl | sh` piped remote execution, secrets in `ARG`/`ENV`, `ADD` from remote HTTP URLs.
- **Kubernetes / Helm / Docker Compose (`ATRUSS-IAC-006`..`011`)**: `privileged: true`, `hostNetwork`/`hostPID`/`hostIPC: true`, `/var/run/docker.sock` bind mount, `runAsNonRoot: false` / `runAsUser: 0`, `allowPrivilegeEscalation: true` or `SYS_ADMIN`/`NET_ADMIN` capabilities, wildcard RBAC (`verbs: ["*"]`, `resources: ["*"]`), default service account token automount.
- **Terraform / Bicep (`ATRUSS-IAC-012`..`016`)**: `0.0.0.0/0` ingress on SSH/RDP/DB ports, public storage buckets (`public-read`), wildcard IAM (`Action: "*"`, `Resource: "*"`), unencrypted storage/DB volumes, plaintext secrets in `.tf`/`.tfvars`.

### Avenue E: High-Precision Tree-sitter Security Sinks, Modern Secrets & CBOM (`ATRUSS-SEC-001`..`020`)

1. **Context-Aware Modern Secret Scanner v2 (`secret_scanner.py`)**:
   - Classify every finding with `context_scope`: `PRODUCTION`, `CI_WORKFLOW`, `IAC_CONFIG`, `TEST_FIXTURE`, `DOCUMENTATION`, `EXAMPLE`.
   - Expand regex catalog to **35+ high-precision provider patterns**: Anthropic (`sk-ant-*`), OpenAI (`sk-proj-*` including `_-`), Google/Gemini (`AIza[0-9A-Za-z_-]{35}`), HuggingFace (`hf_*`), GitHub (`gh[pousr]_*`, `github_pat_*`), AWS (`AKIA*`, `ASIA*`), Stripe (`[sr]k_live_*`), Slack (`xox[baprs]-*`), GitLab (`glpat-*`), npm (`npm_*`), PyPI (`pypi-*`), Supabase/JWT signing keys, DB connection strings with embedded credentials (`postgres://user:pass@host`), and tracked `.env` files!
   - Replace alphabetical `max_scan_files = 2000` truncation with **priority-ordered scanning** (`.env*`, `.github/`, `.mcp.json`, `k8s/`, `terraform/`, `config/`, `src/` first; `tests/` and `docs/` last) and add `.atrussignore` / inline `# atruss:ignore <rule>` support.
2. **High-Precision Tree-sitter SAST Sinks (`manifests/security-sinks.yaml`)**:
   - Strictly high-confidence sinks (low false-positive budget) mapped onto existing `ArchitectureComponent` nodes:
     - Shell command injection (`subprocess(..., shell=True)`, `os.system`, `child_process.exec`, `Runtime.exec` with non-literal args).
     - Unsafe deserialization / dynamic eval (`pickle.loads`, `yaml.load` sans `SafeLoader`, `BinaryFormatter`, `ObjectInputStream`, `eval`/`new Function`).
     - TLS verification bypass (`verify=False`, `InsecureSkipVerify: true`, `NODE_TLS_REJECT_UNAUTHORIZED=0`).
     - SQL string interpolation in query execution calls.
     - **Unauthenticated Public API Routes**: `API_ROUTE` components lacking recognized auth decorators/middleware (`@login_required`, `Depends(...)`, `[Authorize]`, `@PreAuthorize`, `authMiddleware`).
3. **Cryptographic Bill of Materials (CBOM) & Post-Quantum Readiness**:
   - Leverage CycloneDX v1.6's native `cryptoProperties` schema to inventory weak/deprecated algorithms (`MD5`, `SHA-1`, `DES`/`3DES`, `RC4`, `TLS 1.0/1.1`) and quantum-vulnerable public-key primitives (`RSA-1024/2048`, `ECDSA`, `Ed25519`) discovered statically in code, TLS configs, and IaC.

### Avenue F: Cross-Layer Attack Path Synthesis (`src/analyzers/attack_paths.py` *(new)*)

Atruss's highest-leverage differentiator—combining existing NetworkX graphs into deterministic, auditable `AttackPath` objects:
1. **CI-to-Cloud Takeover Chain**: `Untrusted PR/Issue Trigger` -> `PWN_REQUEST_RISK` / `TEMPLATE_INJECTION` / `AI-in-CI` -> `id-token: write` or `STATIC_CLOUD_CREDENTIALS` -> `Production Cloud Environment`.
2. **Internet-to-Host Exploit Chain**: `Unauthenticated API_ROUTE` -> `SERVICE` -> `DIRECT_IMPORTED KEV/CRITICAL CVE` or `Command/Deser Sink` -> `Privileged / Root Container or Host-Mounted K8s Pod`.
3. **Agentic Pivot Chain**: `Poisoned Agent Rules / Unpinned .mcp.json` -> `Devcontainer with docker.sock` or `CI Agent Job` -> `Repo Write / Secrets`.
4. **Portfolio Supply-Chain Blast Radius**: Single vulnerable package (`purl`) or compromised GitHub Action (`uses`) -> All affected repos, workflows, and production environments across the 50-organization catalog.

---

## 5. Display & Portal Perspectives: Detailed Audit & Enhancement Blueprint (`web/` & Exporters)

### 5.1 Immediate Bug Fixes & Build Performance Recovery

| Issue | Current Defect | Planned Fix | Impact |
| :--- | :--- | :--- | :--- |
| **Dead Scorecard Chip on Tab 3** | `ArchitectureView.astro:108` checks `scorecard?.grade` (undefined) instead of `scorecard?.overall_grade`. | Fix to `scorecard?.overall_grade` and align badge tone styling. | Restores missing grade chip across all 320 repo pages. |
| **Fake Cross-Repo Shared Targets** | `CrossRepoTopology.astro:97` aggregates bare `Dockerfile` (`53` repos), `docker-compose.yml` (`29`), `.cursor/Dockerfile` (`11`) as "shared targets" and slices alphabetically to first `28` edges. | Restrict shared edges to real cross-repo links: external `workflow_call`, shared org environments, shared internal workspace packages, and **shared vulnerable packages/actions**; add org + edge-type filter controls. | Eliminates misleading cross-org topology hallucinations. |
| **~1.1 GB Redundant Build I/O** | `ScorecardHeatmap.astro:40-58` reads and `JSON.parse()`s `3.4 MB` `catalog-history.json` **320 times** during `astro build` (once per `.mdx` page). | Introduce a build-time memoized data loader (`web/src/lib/exports-cache.ts`) + precomputed lightweight `exports/latest/catalog-index.json` generated alongside `orgs-summary.json`. | Cuts Astro build I/O by >95% and accelerates static builds comfortably under SLA (`<35s`). |
| **Tab 3 / Tab 4 Content Duplication** | Tab 3 (`ArchitectureView.astro`) renders both the interactive Module Tree AND the full `*-report.md`, duplicating scorecard/vuln/secret tables already rendered in Tab 4. | Keep `*-report.md` complete for standalone Docs-as-Code / GitHub viewing, while rendering clean section-filtered Arc42 views (Context, Building Blocks, C2C Diagram, Decisions) inside Tab 3. | Eliminates redundant scrolling and clarifies each tab's role. |

### 5.2 Upgrading Existing Views & Adding Two Missing Observatory Lenses

1. **Lens 1 — Command Center Homepage (`/`, `AtlasSummary.astro`, `OrgHealthStrip.astro`, `RiskFlags.astro`, `RepoGrid.astro`, `RepoCard.astro`)**:
   - **Executive Posture KPI Strip**: Expand `OrgHealthStrip.astro` to show `Total Repos`, `Portfolio Mean 6-D Grade (Measured)`, `Active Critical Threats (KEV + MAL + CI Critical + Prod Secrets)`, `CI/CD & Container Coverage`, and `Latest Drift Delta` (linking to `/drift/`).
   - **Multi-Vector Threat Watchlist (Replacing Narrow `RiskFlags.astro`)**: Surface top actionable threats across five tabs/buckets: *Critical CI/CD*, *MAL/KEV & Critical CVEs*, *Production Secrets*, *IaC/Agentic Risks*, and *Unmanaged Containers*, each deep-linking directly to the repo's relevant tab.
   - **Data-Dense `RepoCard.astro` + Rich `RepoGrid.astro` Filtering & Sorting**:
     - Show **6-D Grade Badge (`A–F`)**, **Security Grade**, **Critical Threat Count**, and **`CST`/`Structural` AST badge** directly on each card (sourced from precomputed `catalog-index.json`).
     - Add **Sort Dropdown** (`Security Risk`, `Overall Score Asc/Desc`, `Technical Debt`, `Recently Updated`, `A–Z`), **Grade Chips (`A`–`F`)**, **Threat Chips** (`Critical Threats`, `Prod Secrets`, `Fitness Violations`, `Agentic Surface`), and **URL Query-Parameter Sync** (`?eco=go&grade=F&sort=risk`) for shareable executive links.
2. **Lens 2 — New `/security/` Threat & Supply-Chain Command Center** *(New Route + Sidebar Entry)*:
   - **Portfolio Threat Matrix**: Breakdown across CI/CD, Dependencies (KEV/EPSS/MAL), Secrets (Prod vs Test/Fixture toggle), IaC/Containers, and AI/Agentic Supply Chain.
   - **Cross-Repo Supply-Chain Blast Radius Search**: Client-side instant search across a precomputed `exports/latest/security-index.json` answering *"Which repos use action `X`, package `Y`, or base image `Z`?"* in `<50ms` (zero backend!).
   - **Synthesized Attack Paths Gallery**: Visual Mermaid attack chains ranked by severity and blast radius.
3. **Lens 3 — New `/drift/` Temporal Drift Timeline & Upgraded `/orgs/` Leaderboard**:
   - **`/drift/` Route**: Interactive portfolio-level SVG trend chart over the `41+` snapshots in `catalog-history.json` (Mean Overall, Mean Security, Critical Threat Count, Ecosystem Growth) + clean signal-only changelog from `exports/latest/drift/drift_report.json` (added/resolved threats, grade regressions, new repos).
   - **`/orgs/` Upgrade (`OrgComparisonTable.astro`, `LeaderboardView.astro`, `org_summary_exporter.py`)**:
     - Add client-side **column sorting** and **org search**.
     - Upgrade `OrgMaturityScore` so `LOW` warnings like `NO_TIMEOUT` do not zero-out the entire 40% quality band (use mean Pipeline Health score instead of binary `ap_count == 0`).
     - Add **Expandable Organization Drilldown** (inline accordion or per-org view listing all repos in that org, not just a single flagship link!).
4. **Lens 4 — Enhanced 5-Tab Repository Detail View (`RepoTabs.astro` + Tab Components)**:
   - **Artifact Download Bar in `RepoTabs.astro` Header**: Direct one-click links to download the repository's **CycloneDX SBOM (`.cdx.json`)**, **SARIF v2.1.0 (`.sarif.json`)**, **Canonical JSON**, **Arc42 Markdown**, and **Per-Repo `llms.txt`**.
   - **Tab 2 (`PipelineView.astro`)**: Add interactive **Cross-Workflow DAG View** (`workflow_call` / `workflow_run` Mermaid mode), **security severity coloring + PageRank blast-radius badges on job nodes**, and **Category (`Security` vs `Operational`) + Severity filter pills** on findings.
   - **Tab 3 (`ArchitectureView.astro`)**: Fix `overall_grade` badge; add **Layer/Complexity/Fitness Overlay toggle** on the interactive Module Architecture Tree; render an **Interactive Code-to-Cloud Mermaid Diagram Card** (zoom/pan/SVG/PNG) + **API Contract & Integration Table**.
   - **Tab 4 (`ScorecardHeatmap.astro`)**: Add **6-Axis SVG Radar Chart**, explicit **Confidence Badges (`MEASURED` / `ESTIMATED` / `UNMEASURED`)** on each dimension card, and **searchable/filterable/paginated tables** (no silent `.slice(0, 40)` truncation!).
   - **Tab 5 (`SecurityPostureView.astro` *(new)*)**: Dedicated AppSec lens showing **Attack Paths**, **KEV/EPSS/MAL-prioritized CVEs** (filterable by severity, reachability, KEV, direct vs transitive), **Secrets (Prod vs Test/Fixture tabs)**, **IaC/Container Misconfigurations**, **AI/Agentic Security Audit**, and **CBOM Crypto Inventory**.
5. **Exporters & AI Agent Interface Upgrades (`llms_exporter.py`, `sarif_exporter.py`, `mcp_server.py`)**:
   - Emit per-repo **`exports/latest/llms/{org}-{repo}.txt`** concise summaries alongside portfolio `llms.txt`.
   - Enrich **SARIF v2.1.0** with `CWE` tags, `security-severity` CVSS scores (required by GitHub Code Scanning UI for severity sorting!), and new rule families (`ATRUSS-IAC-*`, `ATRUSS-AI-*`, `ATRUSS-DEP-*`, `ATRUSS-SAST-*`).
   - Upgrade **`atruss mcp`** protocol version and add 5 read-only threat tools: `get_attack_paths`, `find_shared_dependency_blast_radius`, `get_iac_findings`, `get_agentic_surface`, and `get_drift_summary`.

---

## 6. Skeptic Architect Scrutiny: Trade-Offs, Risks & Guardrails

Applying the `skeptic-architect` discipline before writing a single line of implementation code:

| Risk / Hidden Cost | Failure Scenario | Concrete Architectural Guardrail |
| :--- | :--- | :--- |
| **1. Alert Fatigue & SAST Noise** | Naive AST sinks or loose AI-rule regexes generate thousands of false positives across 320 OSS repos, repeating the current `82.8%` test-secret problem. | Enforce a **Precision-First Rule Gate**: every new rule must be validated on a stratified sample of the 320-repo corpus before enabling by default; separate `PRODUCTION` vs `TEST_FIXTURE` vs `DOCS` scopes; support `.atrussignore` and inline `# atruss:ignore`. |
| **2. Network Dependency & Non-Determinism** | Live `/v1/vulns/{id}`, CISA KEV, FIRST EPSS, and registry outdated checks could break offline/air-gapped execution or Gate 5 SHA-256 determinism (`NFR-DET-01`). | **Strict Offline-First Cache Invariant**: all external threat feeds are opt-in (`--live-osv`, `--live-epss`, `--check-outdated`) and persisted in sorted, content-addressed cache files (`.cache/`). Offline runs and CI tests use local cache/mocked `httpx.MockTransport` and remain 100% deterministic. |
| **3. Static Portal Bundle Bloat** | Adding `/security/`, `/drift/`, Tab 5, and full un-truncated CVE tables across 320+ repos could explode HTML size or Astro build time past the `65s` budget. | Use build-time **memoized data caching** (`exports-cache.ts`), precompute compact JSON indices (`catalog-index.json`, `security-index.json`) in Python (`scripts/generate-org-summary.py`), keep per-page initial DOM small with lazy client-side JSON fetching or compact pagination, and keep `web/public/artifacts/` optional/configurable for GitHub Pages size limits. |
| **4. Scorecard Backward-Compatibility Shock** | Recalibrating `scorecard.py` will shift historical grades in `catalog-history.json`, making trend sparklines jump abruptly on rollout day. | Stamp `scorecard_schema_version: "2.0"` into `RepositoryScorecard` and `catalog-history.json` snapshots, visually marking the v1 -> v2 calibration boundary on trend charts rather than rewriting history. |
| **5. Monorepo Timeout Regressions** | Adding 5 new Tree-sitter grammars + IaC/Agentic/Sink scanning could push large monorepos (`n8n`, `supabase`, `home-assistant/core`) past the `180s` circuit breaker. | Share a **single directory walk** (`RepoInventory` context) across code, dependency, secret, IaC, agentic, and traceability analyzers instead of 6 redundant `os.walk()` passes; enforce per-file byte caps (`<= 512 KB`) and priority-ordered file budgets. |

---

## 7. Phased Implementation Roadmap (5 Vertical Waves)

Following **QRSPI** vertical slicing and SpecKit governance (each wave ships end-to-end with unit tests, integration tests, schema contracts, UI rendering, and `validate_agent_workflow.py` Grade `A` verification):

```mermaid
flowchart LR
    accTitle: Five-Wave 2026 Year-End Execution Roadmap
    accDescr: Sequential and parallelizable implementation waves progressing from Wave 1 Signal Repair and Build Speed, Wave 2 Modern Threat Extractors, Wave 3 Polyglot Depth and Architecture Semantics, Wave 4 Observatory UI and Four-Lens Portal, to Wave 5 Cross-Layer Attack Paths, MCP v2, and 372-Repo SLA Certification.

    W1["Wave 1 (P0 · Critical)<br/>Signal Repair & Quick Wins<br/>OSV Hydration · Stop Versionless<br/>Test-Secret Context · Scorecard v2<br/>UI Bugs + Build Cache"]
    W2["Wave 2 (P0/P1 · Security)<br/>Modern Threat Detection<br/>CI/CD PIPE-015..022 · IaC/K8s/TF<br/>AI/Agentic Rules · KEV/EPSS<br/>35+ Modern Secrets · SARIF CWE"]
    W3["Wave 3 (P1 · Extraction)<br/>Polyglot & Architecture Depth<br/>Go/Rust/Ruby/PHP/Elixir CST<br/>DOMAIN/INFRA Layers · API Contracts<br/>SBOM Tree+Actions+OCI · GitLab/ADO"]
    W4["Wave 4 (P1 · Display)<br/>Four-Lens M3 Observatory<br/>/security/ · /drift/ · 5-Tab Repo<br/>Rich RepoCards + Sort + URL State<br/>Cross-WF DAGs · Artifact Downloads"]
    W5["Wave 5 (P2 · Synthesis)<br/>Attack Paths, MCP v2 & Scale<br/>NetworkX Attack Paths · CBOM<br/>Single-Pass Walker · MCP +5 Tools<br/>372-Repo SLA (>=98% / >=90%)"]

    W1 --> W2 --> W4
    W1 --> W3 --> W4
    W2 & W3 & W4 --> W5
```

### Wave 1 — Signal Integrity, Bug Fixes & Build Acceleration (`P0` — Highest Immediate ROI)
- **W1.1 — OSV Advisory Hydration & Versionless Guard**: Implement Phase-2 `/v1/vulns/{id}` hydration with `osv_vulns_cache.json`, force `MAL-* -> CRITICAL`, resolve manifest versions from companion lockfiles, stop versionless OSV queries, emit `UNPINNED_DEPENDENCY`, and deduplicate `(vuln_id, purl)` per repo.
- **W1.2 — Secret Scanner Context Tiers & Priority Walker**: Add `context_scope` (`PRODUCTION`, `CI_WORKFLOW`, `IAC_CONFIG`, `TEST_FIXTURE`, `DOCUMENTATION`, `EXAMPLE`), priority-ordered walking (eliminating silent alphabetical truncation), `.atrussignore` / inline ignore support, and expand high-confidence patterns (Anthropic `sk-ant-*`, OpenAI `sk-proj-*` with `_-`, GCP `AIza*`, HuggingFace `hf_*`, Slack, Stripe, GitLab, npm, PyPI, DB URIs).
- **W1.3 — Pipeline Security Rule Fixes**: Patch `heuristics.py` bugs (`permissions` dict bypass, `docker://` and job-level `uses:` pinning, `$/.github/actions/*` false positive, `$GITHUB_ENV` false positive, `HARDCODED_SECRET` `${{` skip, `actions/github-script` injection, expanded `PWN_REQUEST_RISK`).
- **W1.4 — Calibrated Scorecard v2 & `atruss check` Unification**: Add `confidence` metadata (`MEASURED` / `ESTIMATED` / `UNMEASURED`), stop rewarding `fallback` AST with `100.0`, replace linear saturation with reachability/exploitability-weighted diminishing decay + critical floor caps, fix `check.py` double execution, and wire `--osv-cache` / `--live-osv` into `atruss check`.
- **W1.5 — Critical Portal Bug Fixes & Memoized Build Loader**: Fix `ArchitectureView.astro` (`overall_grade`), fix `CrossRepoTopology.astro` (`Dockerfile` fake sharing + alphabetical truncation), add `web/src/lib/exports-cache.ts` (eliminating 320× `catalog-history.json` reads), exclude `exports/` and `.cache/` from `SKIP_DIRS`, and filter `0.00`-delta noise out of `drift_report.md`.

### Wave 2 — Modern Security Threat Detection Suite (`P0/P1`)
- **W2.1 — AI & Agentic Security Analyzer (`src/analyzers/security/agentic_scanner.py`)**: Implement `manifests/agentic-security-rules.yaml` (`ATRUSS-AI-001`–`008`): hidden Unicode/BiDi detection in `AGENTS.md`/`CLAUDE.md`/`SKILL.md`/`.cursorrules`/`copilot-instructions.md`, `.mcp.json` unpinned/secret checks, AI-in-CI prompt injection detection, and devcontainer sandbox checks.
- **W2.2 — Next-Gen CI/CD Security Rules (`ATRUSS-PIPE-015`–`022`)**: Cache poisoning, `workflow_run` artifact execution, `secrets: inherit`, public `self-hosted` runner exposure, unpinned CI `container:`/`services:`, composite action `.github/actions/**/action.yml` scanning, workflow-level write permissions, and provenance attestation check.
- **W2.3 — IaC & Container Security Analyzer (`src/analyzers/security/iac_scanner.py`)**: Implement `manifests/iac-rules.yaml` (`ATRUSS-IAC-001`–`016`) across `Dockerfile`, `docker-compose.yml`, Kubernetes/Helm YAML, and Terraform/Bicep.
- **W2.4 — CISA KEV, FIRST EPSS & Lifecycle Hook Intelligence**: Cache-backed KEV + EPSS enrichment on `VulnerabilityRecord`, npm/Python install-hook detection (`ATRUSS-DEP-002`), GitHub Actions OSV queries (`pkg:githubactions/...`), and SARIF `CWE` + `security-severity` enrichment.

### Wave 3 — Polyglot Extraction Depth & Architectural Semantics (`P1` — Supersedes & Completes Spec `010`)
- **W3.1 — Full 9-Language Tree-sitter CST & Reachability**: Add Go, Rust, Ruby, PHP, and Elixir grammars to `treesitter_engine.py`, extend AST import reachability to all 9 ecosystems, and add `Dart/Flutter`, `Python CLI`, and `Agent Skills` to `manifests/ecosystems.yaml`.
- **W3.2 — Architectural Layers, API Contracts & High-Precision Sinks**: Activate `DOMAIN` and `INFRASTRUCTURE` layer classification (`ATRUSS-ARCH-003`), extract API routes + auth guard presence + external integrations, and add `manifests/security-sinks.yaml` high-precision Tree-sitter sinks (`ATRUSS-SAST-*`).
- **W3.3 — SBOM v1.6 Fidelity & Multi-CI Adapters**: Emit real transitive `dependencies[].dependsOn`, `pkg:githubactions/...`, `pkg:oci/...`, package licenses, and optional `is_outdated`/`latest_version` checks; add `.gitlab-ci.yml` and `azure-pipelines.yml` parsers.

### Wave 4 — Four-Lens Material Design 3 Observatory (`P1`)
- **W4.1 — Precomputed Portal Indices**: Extend `scripts/generate-org-summary.py` to emit `catalog-index.json` (per-repo scorecard/threat summary for cards) and `security-index.json` (portfolio threat & cross-repo package/action blast-radius index).
- **W4.2 — Command Center Upgrade (`/`)**: Multi-Vector Threat Watchlist (`RiskFlags.astro` v2), Executive Posture KPI Strip (`OrgHealthStrip.astro` v2), Grade/Security badges on `RepoCard.astro`, Sort + Grade/Threat filter chips + URL query sync in `RepoGrid.astro`.
- **W4.3 — New `/security/` & `/drift/` Routes + Enhanced `/orgs/`**: Launch the Threat & Supply-Chain Command Center (with instant cross-repo package/action blast-radius search), the 41+-snapshot Drift Timeline, sortable `/orgs/` table with calibrated `OrgMaturityScore` and org drilldowns, and filtered `CrossRepoTopology.astro`.
- **W4.4 — 5-Tab Repository Experience**: Add **Tab 5 (`SecurityPostureView.astro`)**, upgrade Tab 2 with Cross-Workflow DAGs + security-colored/blast-radius job nodes, upgrade Tab 3 with Layer/Complexity overlay + interactive Code-to-Cloud diagram + API Contract table, upgrade Tab 4 with 6-Axis Radar + Confidence tags + full searchable/paginated tables, and add SBOM/SARIF/JSON/Arc42/`llms.txt` download buttons in `RepoTabs.astro`.

### Wave 5 — Cross-Layer Attack Paths, CBOM, MCP v2 & 372-Repo Certification (`P2`)
- **W5.1 — Cross-Layer Attack Path Synthesizer (`src/analyzers/attack_paths.py`)**: Compute deterministic `AttackPath` chains across CI-to-Cloud, Internet-to-Host, Agentic Pivot, and Portfolio Blast Radius; surface in Tab 5, `/security/`, SARIF, and Arc42 reports.
- **W5.2 — Cryptographic Bill of Materials (CBOM)**: Emit CycloneDX v1.6 `cryptoProperties` inventory for weak crypto & PQC transition tracking.
- **W5.3 — Single-Pass Repo Walker, Per-Repo `llms.txt` & MCP Server v2**: Consolidate multi-analyzer filesystem walks into one bounded traversal; emit `llms/{org}-{repo}.txt`; add 5 security/drift MCP tools and update MCP protocol version.
- **W5.4 — Corpus Parity & Certification**: Sync `scripts/curate_corpus.py` to all 372 repos, expand `--random-sample` to all searchable ecosystems, certify **`>= 98%` crash-free completion** and **`>= 90%` classification accuracy** at `--timeout 180`, verify Astro dual builds (`<= 45s`), and pass all 5 gates of `scripts/validate_agent_workflow.py` at **Grade `A`**.

---

## 8. Measurable Success Criteria (`SC-2026-01` – `SC-2026-08`)

| ID | Target Outcome | Verification Method |
| :--- | :--- | :--- |
| **`SC-2026-01`** | **100% OSV Hydration & Zero Versionless Phantom CVEs**: `>= 99%` of reported OSV vulnerabilities carry populated `severity`, `summary`, and `cvss_score` (where published); `0` versionless manifest queries sent to OSV; `100%` of verified `MAL-*` advisories graded `CRITICAL`. | Automated corpus audit script against `exports/latest/reports/*-analysis.json` + unit tests with `httpx.MockTransport`. |
| **`SC-2026-02`** | **Secret & Pipeline Precision Recovery**: Production vs. test/doc secret separation reduces non-production Security score penalties by `> 80%`; `0` false positives on `$/.github/actions/*` and benign `$GITHUB_ENV` writes; `permissions` dict write-overscoping and `docker://` actions caught accurately. | Regression fixture suite in `tests/unit/test_pipeline_security.py` and `tests/unit/test_dependencies_osv_sbom.py` + 320-repo corpus delta check. |
| **`SC-2026-03`** | **Calibrated Scorecard Discrimination**: `< 15%` of corpus repos flatline at `Security == 0.0` (down from `71.25%`); `0` `fallback`-AST repos receive unmeasured `100.0 (A)` on `code_quality`; full A–F grade spread restored with explicit confidence tags. | Statistical distribution check over `exports/latest/` after Wave 1 + Wave 3 rerun. |
| **`SC-2026-04`** | **Modern Threat Coverage Operational**: `ATRUSS-AI-001..008`, `ATRUSS-PIPE-015..022`, `ATRUSS-IAC-001..016`, KEV/EPSS enrichment, and Cross-Layer Attack Paths produce deterministic JSON + SARIF v2.1.0 (with CWE & `security-severity`) + CycloneDX v1.6 (with Actions, OCI, and dependency edges). | Dedicated security unit & integration suites (`0` skips) + SARIF/CycloneDX JSON schema validation. |
| **`SC-2026-05`** | **Polyglot CST & Layer Completeness**: All 9 programming ecosystems emit non-fallback Tree-sitter CST complexity, clones, dead code, and import reachability; `ATRUSS-ARCH-003` (`DOMAIN -> INFRASTRUCTURE`) active and tested. | `tests/unit/test_treesitter_engine.py`, `tests/unit/test_multi_ecosystem_support.py`, `tests/unit/test_fitness_engine.py`. |
| **`SC-2026-06`** | **Four-Lens M3 Observatory & Fast Static Build**: `/`, `/security/`, `/drift/`, `/orgs/`, and 5-tab `/reports/{org}/{repo}/` pass `npm test`, zero dead UI chips (`overall_grade`), zero fake `env:Dockerfile` topology edges, and build cleanly (`/` + subpath `ASTRO_BASE`) in `<= 45s` for `320+` pages. | `web` Vitest suite (`npm test`) + timed dual `npm run build` + link integrity check. |
| **`SC-2026-07`** | **Zero-Overhead PR Gate & Signal-Only Drift**: `atruss check` runs single-pass (no duplicate orchestration), evaluates cached/live OSV + IaC + Agentic rules, and `atruss diff` omits `+0.00` no-op lines while failing on newly introduced critical threats. | `tests/unit/test_drift_sarif_mcp.py` + `tests/integration/test_horizon2_e2e.py`. |
| **`SC-2026-08`** | **Full 5-Gate Governance & Benchmark SLA**: `ruff check`, `pytest --strict-markers` (`0` skips), `validate_agent_workflow.py` (`Grade: A`), and 372-repo corpus benchmark (`>= 98%` crash-free, `>= 90%` accuracy at `--timeout 180`). | CI workflow (`.github/workflows/tests.yml`) + production corpus benchmark report. |
