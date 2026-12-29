# Metrics & Scoring Methodology

**How Atruss Code Atlas derives every score, grade, complexity metric, boundary posture check, and maturity index.**

Atruss Code Atlas is built on **deterministic, zero-agent static analysis**. Every number surfaced in the Web Portal, Arc42 Markdown reports, SARIF outputs, `llms.txt` summaries, and MCP responses is computed reproducibly from source CSTs, CI/CD workflow YAML, dependency manifests/lockfiles, and declarative Policy-as-Code rules—without opaque heuristics or LLM guesswork.

> **Scope Boundary**: Atruss Code Atlas is an **Architectural Backbone & Boundary Posture Observatory**, not a replacement for general-purpose SAST, SCA, secret, or IaC compliance scanners. External scanner findings enter passively via `--ingest-sarif` (OASIS SARIF v2.1.0) and are mapped onto architectural components, layers, and PageRank blast-radius hubs without altering built-in dimension weights.

---

## 1. Scoring Philosophy

1. **Deterministic & Reproducible**: Identical repository snapshots always produce byte-identical scores and grades (`0–100` clamped to `[0.0, 100.0]`, rounded to 2 decimal places).
2. **Confidence-Aware Calibration (Scorecard v2)**: Every dimension carries an explicit `confidence` tag (`MEASURED`, `ESTIMATED`, or `UNMEASURED`). Unmeasured `fallback` AST runs are never rewarded with `100.0 (A)`; they are marked `UNMEASURED` (`N/A`) and excluded from the weighted composite denominator.
3. **Diminishing Decay + Critical Floors**: Repeated non-critical noise (e.g., dozens of `NO_TIMEOUT` warnings or dormant transitive CVEs) decays via `log2(1 + count)` and density caps so multi-workflow repos do not flatline to `0.0`. Conversely, verified high-impact boundary threats trigger hard floor caps (`Security <= 50.0`).
4. **Policy-as-Code Transparency**: Security, pipeline, ecosystem, and architecture fitness thresholds live in versioned YAML manifests ([`manifests/pipeline-rules.yaml`](../manifests/pipeline-rules.yaml), [`manifests/architecture-rules.yaml`](../manifests/architecture-rules.yaml), [`manifests/ecosystems.yaml`](../manifests/ecosystems.yaml)) and pure Python scoring functions ([`src/analyzers/scorecard.py`](../src/analyzers/scorecard.py)).
5. **Actionable Remediation**: Every score pairs with exact file/line evidence and a deterministic `remediation_hours` estimate so teams can prioritize engineering effort.

---

## 2. Calibrated 6-Dimension A–F Repository Scorecard (`v2.0`)

Implemented in [`compute_repository_scorecard()`](../src/analyzers/scorecard.py) (`scorecard_schema_version = "2.0"`).

### Letter Grade Scale

| Grade | Score Range | Interpretation |
| :---: | :---: | :--- |
| **A** | `90.0 – 100.0` | Exemplary engineering hygiene, low debt, strong CI/CD & boundary posture |
| **B** | `80.0 – 89.99` | Healthy production posture with minor localized findings |
| **C** | `70.0 – 79.99` | Moderate technical debt or missing guardrails requiring planned cleanup |
| **D** | `60.0 – 69.99` | Elevated architectural, security, or pipeline risk |
| **F** | `< 60.0` | Critical debt, unmitigated boundary threats, or missing core delivery gates |
| **N/A** | `UNMEASURED` | Dimension lacked instrumentation (e.g., `ast_engine="fallback"` with `0` complexity metrics) and is excluded from composite weighting |

### Confidence Tiers

| Confidence | Meaning |
| :--- | :--- |
| **`MEASURED`** | Derived directly from verified AST/CST, workflow YAML, parsed dependencies, hydrated OSV advisories, or an ingested coverage report. |
| **`ESTIMATED`** | Derived from verifiable static proxy signals when direct telemetry is absent (e.g., test file ratio + CI test jobs when coverage `%` is unavailable, `0` workflows, or `0` parsed manifests). |
| **`UNMEASURED`** | Direct instrumentation was unavailable (e.g., `ast_engine == "fallback"` with `avg_cc == 0.0` and `max_cc == 0.0`); rendered as `N/A` and excluded from composite weight denominator. |

### Weighted Composite Formula (Weight-Renormalized)

Let `active_dims` be all dimensions where `confidence != "UNMEASURED"`, and `active_weight = sum(d.weight for d in active_dims)`:

$$\text{overall\_score} = \frac{\sum_{d \in \text{active\_dims}} (\text{score}_d \times \text{weight}_d)}{\text{active\_weight}} \quad (\text{or } 0.0\text{ / }\text{N/A}\text{ if }\text{active\_weight} = 0)$$

$$\text{technical\_debt\_score} = 100.0 - \text{overall\_score}$$

### Exact Dimension Calculations (`scorecard.py`, `scorecard_schema_version: "2.0"`)

| Dimension | Weight | Confidence | Exact Formula (`100 - penalty`, clamped `[0.0, 100.0]`) |
| :--- | :---: | :---: | :--- |
| **Code Quality** | **20%** | `MEASURED` (CST) or `UNMEASURED` (`fallback`) | • **If `ast_engine == "fallback"` and `avg_cc == 0` and `max_cc == 0`**: `score = 0.0`, `grade = "N/A"`, `confidence = "UNMEASURED"` (excluded from composite).<br>• **Otherwise**:<br>  - `avg_cc > 3.0`: `min(30.0, (avg_cc - 3.0) * 4.0)`<br>  - `max_cc > 15.0`: `min(25.0, (max_cc - 15.0) * 1.5)`<br>  - `duplication_pct > 0.0`: `min(25.0, duplication_pct * 1.5)`<br>  - `dead_code_count > 0`: `min(20.0, dead_code_count * 2.0)` |
| **Security** | **20%** | `MEASURED` | Deduplicates vulnerabilities on `(id, purl)` (keeping max severity & reachable status; `MAL-*` forced to `CRITICAL`). Applies `unit * log2(1 + count)` grouped by category/severity:<br>• **`MAL-*` advisories**: `min(60.0, 25.0 * log2(1 + mal_count))`<br>• **Reachable OSV** (`REACHABLE_FROM_RUNTIME` / `REACHABLE_FROM_CI`): units `CRITICAL 25.0`, `HIGH 14.0`, `MEDIUM 6.0`, `LOW 2.0`; subtotal capped at `60.0`<br>• **Dormant OSV** (`UNREACHABLE_DORMANT`): units `CRITICAL 14.0`, `HIGH 8.0`, `MEDIUM 3.5`, `LOW 1.0`; subtotal capped at `35.0`<br>• **Secrets by `context_scope`** (units `CRITICAL 25.0`, `HIGH 18.0`, `MEDIUM 10.0`, `LOW 5.0`): `PRODUCTION` (and default) at `1.0x`; `CI_WORKFLOW`/`IAC_CONFIG` at `0.75x`; non-prod (`TEST_FIXTURE`, `DOCUMENTATION`, `EXAMPLE`) capped at `min(10.0, 2.0 * log2(1 + non_prod_count))`<br>• **Pipeline Security** (`HARDCODED_SECRET`, `UNPINNED_ACTION`, `TEMPLATE_INJECTION`, `PWN_REQUEST_RISK`, `EXCESSIVE_PERMISSIONS`, `ARTIFACT_CREDENTIAL_PERSISTENCE`, `STATIC_CLOUD_CREDENTIALS`, `WORKFLOW_RUN_ARTIFACT_TRUST`, `SECRETS_INHERIT_EXPOSURE`, `SELF_HOSTED_UNTRUSTED_TRIGGER`, `COMPOSITE_ACTION_UNPINNED_OR_INJECTION`): units `CRITICAL 20.0`, `HIGH 12.0`, `MEDIUM 6.0`, `LOW 2.0` per `(type, severity)`<br>• **Agentic Boundary Findings** (`ATRUSS-AI-001..003`): units `CRITICAL 20.0`, `HIGH 12.0`, `MEDIUM 6.0`, `LOW 2.0` per `(rule_id, severity)`<br>• **Hard Critical Floor (`Security <= 50.0`)** triggered by any of: `MAL_ADVISORY`, `REACHABLE_CRITICAL_CVE`, `PRODUCTION_SECRET`, `PWN_REQUEST_RISK`, `ATRUSS-AI-001`, or `ATRUSS-AI-003` |
| **Maintainability** | **15%** | `MEASURED` (CST) or `UNMEASURED` (`fallback`) | • **If `ast_engine == "fallback"` and `avg_cc == 0` and `max_cc == 0`**: `score = 0.0`, `grade = "N/A"`, `confidence = "UNMEASURED"` (excluded from composite).<br>• **Otherwise**:<br>  - `avg_cognitive > 5.0`: `min(25.0, (avg_cognitive - 5.0) * 3.0)`<br>  - `max_cognitive > 20.0`: `min(25.0, (max_cognitive - 20.0) * 1.5)`<br>  - **Fitness Violations** (per violation): `CRITICAL 18.0`, `HIGH 12.0`, `MEDIUM 6.0`, `LOW 2.0`<br>  - **Oversized Files (`> 500` LOC)**: `min(20.0, oversized_files * 5.0)` |
| **Test Coverage** | **15%** | `MEASURED` (report) or `ESTIMATED` (passive) | • **When `coverage_percent` is present (`MEASURED`)**: `coverage_percent + (5.0 if ci_test_job else 0.0)`<br>• **When unavailable (`ESTIMATED`, clamped `[40.0, 85.0]`)**: `40.0 + (15.0 if test_files_detected) + min(10.0, (test_file_count / files_analyzed) * 40.0) + (15.0 if ci_test_job) + (5.0 if ci_coverage_tooling)` |
| **Dependency Health** | **15%** | `MEASURED` or `ESTIMATED` (0 manifests & 0 vulns) | • **No deps parsed**: `90.0` (`ESTIMATED`), or `90.0 - min(60.0, dedup_vulns * 15.0)` (`MEASURED`) if external vulns exist<br>• **With deps (`MEASURED`)**: `-15.0` if a manifest exists without a lockfile; `-(outdated_count / len(deps)) * 35.0`; `-(vulnerable_dep_count / len(deps)) * 50.0` |
| **Pipeline Health** | **15%** | `MEASURED` or `ESTIMATED` (0 workflows) | • **0 workflows (`ESTIMATED`)**: `40.0`<br>• **With workflows (`MEASURED`)**: `100.0 - op_penalty + (5.0 if parallel_branches else 0.0)` where operational anti-patterns use `unit * log2(1 + count)` (`CRITICAL 20.0`, `HIGH 12.0`, `MEDIUM 6.0`, `LOW 3.0`) per `(type, severity)`. Per-type caps (`_DENSITY_CAPPED_OP_CAPS`) cap `NO_TIMEOUT`, `NO_CACHE`, and `SEQUENTIAL_ONLY` at **`15.0`** each. |

### Deterministic Remediation Hours

`remediation_hours` estimates engineering effort by summing fixed severity effort weights plus structural cleanup baselines:
- **Deduplicated OSV Vulnerabilities**: `CRITICAL 4.0h`, `HIGH 2.0h`, `MEDIUM 1.0h`, `LOW 0.5h`
- **Secret Findings**: `2.0h` per finding
- **Architecture Fitness Violations**: `CRITICAL 4.0h`, `HIGH 2.5h`, `MEDIUM 1.5h`, `LOW 0.5h`
- **Pipeline Anti-Patterns**: `CRITICAL 2.0h`, `HIGH 1.5h`, `MEDIUM 1.0h`, `LOW 0.5h`
- **Agentic Boundary Findings**: `CRITICAL 3.0h`, `HIGH 1.5h`, `MEDIUM 1.0h`, `LOW 0.5h`
- **Structural Cleanup**: `(dead_code_count * 0.25h) + (duplication_pct / 5.0h) + (oversized_files * 1.5h) + (technical_debt_score * 0.25h)`

---

## 3. Calibrated Engineering Maturity Leaderboard Index (`OrgMaturityScore`)

Pre-computed into `exports/latest/orgs-summary.json` (alongside the compact `exports/latest/catalog-index.json`) by [`src/core/exporters/org_summary_exporter.py`](../src/core/exporters/org_summary_exporter.py) and [`scripts/generate-org-summary.py`](../scripts/generate-org-summary.py):

$$\text{maturity\_score} = (0.60 \times \text{pipeline\_coverage\_pct}) + \left(0.40 \times \text{avg\_pipeline\_health\_score}\right)$$

- **60% CI/CD Pipeline Adoption**: Percentage of the organization's repositories with at least one parsed CI/CD workflow.
- **40% Mean Pipeline Health Quality**: Uses the mean of measured/estimated `scorecard.dimensions.pipeline_health.score` across pipelined repositories—replacing the legacy binary `ap_count == 0` check so a single `LOW` `NO_TIMEOUT` warning no longer zeros out an organization's entire 40% quality band. *(Falls back to `(clean_pipelined_repos / evaluated_pipelined_repos) * 40.0` only when scorecard `pipeline_health` dimensions are absent.)*
- **Zero-Pipeline Guard**: If an organization has `0` pipelined repositories, its maturity score is `0.0`.
- **Complementary Rollups**: Mean `overall_score` and `avg_grade`, total `open_cves`, `fitness_alerts`, `primary_ecosystem`, and `daily_repos` flags.

---

## 4. 9-Language Polyglot CST, IaC Extraction & Architectural Semantics

### 9-Language Tree-sitter CST Engine
Implemented in [`src/analyzers/code/treesitter_engine.py`](../src/analyzers/code/treesitter_engine.py) using `tree-sitter` Concrete Syntax Trees across **9 programming languages** (**Python, C# (.NET), TypeScript/TSX, JavaScript, Java, Go, Rust, Ruby, PHP, and Elixir**—with structural fallback only when grammar wheels are absent or for unsupported extensions like Kotlin):

- **Cyclomatic Complexity (CC)**: Starts at `1` per function/method and increments for every decision branch (`if`, `elif`, `for`, `while`, `case`, `catch`, ternary `?:`, and boolean short-circuit operators `&&` / `||` / `and` / `or`).
- **Cognitive Complexity**: Increments for control-flow breaks and adds a **nesting-depth penalty** (`+depth`) for nested branches, capturing human readability overhead rather than pure path count.
- **AST Clone Duplication %**: Normalizes identifiers, string literals, and numeric constants across sliding token windows (`CLONE_MIN_TOKENS = 15`) and hashes windows to detect Type-1 and Type-2 structural clones without false positives from variable renames.
- **Dead Code Count**: Identifies unreferenced private/internal functions and symbols across the repository's internal call/import graph (`MAX_DEAD_CODE_SYMBOLS = 50`).
- **Import Edges & Reachability**: Extracts real import edges (`MAX_IMPORT_EDGES = 100`) feeding internal dependency graphs, fitness checks, and 9-ecosystem OSV import reachability (`pypi`, `npm`, `nuget`, `maven`, `golang`, `cargo`, `gem`, `composer`, `hex`).

### IaC Structural Extraction & Ecosystem Hygiene
- [`src/analyzers/code/iac_structural.py`](../src/analyzers/code/iac_structural.py) parses `Dockerfile` stages, Docker Compose, Helm charts, Kubernetes manifests (`Deployment`, `Service`, `StatefulSet`, `Ingress`, `CronJob`), and Terraform (`resource`, `module`, `data` blocks + internal references).
- [`src/analyzers/code/base.py`](../src/analyzers/code/base.py) excludes `.cache` and `exports` in `SKIP_DIRS` to prevent self-scan bloat.
- [`manifests/ecosystems.yaml`](../manifests/ecosystems.yaml) classifies `Python CLI`, `Dart/Flutter` (`dart_flutter`), and `AI Agent Skills / MCP Toolkit` (`agent_skills`) alongside the core ecosystems.

### Layer Rules, Architectural Styles & Contracts
- **Declarative Layer Inference ([`manifests/architecture-rules.yaml`](../manifests/architecture-rules.yaml))**: Classifies components into `DOMAIN` (`domain/`, `core/`, `entities/`, `ports/`, `aggregates/`, or `*Entity`/`*Aggregate`/`*DomainEvent`/`*ValueObject`/`*Port`), `APPLICATION` (`application/`, `usecases/`, `use_cases/`, `handlers/`, `commands/`, `queries/`, or `*UseCase`/`*CommandHandler`/`*QueryHandler`/`*Handler`), and `INFRASTRUCTURE` (`infrastructure/`, `infra/`, `adapters/`, `persistence/`, `clients/`, `gateways/`, or `*Adapter`/`*Gateway`/`*SqlRepo`/`*SqlRepository`/`*DbClient`/`*HttpClient`/`*S3Client`), activating `ATRUSS-ARCH-003` (`DOMAIN -> INFRASTRUCTURE`).
- **Architecture Fitness Rules (`ATRUSS-ARCH-001`–`005`)**:
  - `ATRUSS-ARCH-001` (`HIGH`): `API_ROUTE -> DATA_ACCESS_LAYER` when `SERVICE` exists.
  - `ATRUSS-ARCH-002` (`HIGH`): `UI_COMPONENT -> DATA_ACCESS_LAYER`.
  - `ATRUSS-ARCH-003` (`MEDIUM`): `DOMAIN -> INFRASTRUCTURE`.
  - `ATRUSS-ARCH-004` (`HIGH`): `CIRCULAR_DEPENDENCY` (`nx.simple_cycles`).
  - `ATRUSS-ARCH-005` (`MEDIUM`): `COMPLEXITY_THRESHOLD` (`max_cyclomatic_complexity: 20`, `max_cognitive_complexity: 25`, `max_duplication_pct: 15.0`).
- **Inferred Architectural Styles ([`infer_architecture_styles()`](../src/analyzers/code/fitness_engine.py))**: Emits `Hexagonal / Ports & Adapters`, `Clean / Layered Architecture`, `CQRS`, `Event-Driven`, and `Modular Monolith / Workspace` tags directly into `PortableArtifact.architecture_styles`.
- **Contract Extraction ([`src/analyzers/code/contract_extractor.py`](../src/analyzers/code/contract_extractor.py))**: Extracts inbound HTTP routes (FastAPI, Flask, Django, ASP.NET Core, Express/Fastify/Next.js, Spring Boot, Go Gin/Echo/`net/http`) with `auth_guarded` detection, OpenAPI/GraphQL/`.proto` schemas, and outbound database/broker/LLM SDK integrations into `PortableArtifact.contracts`.

---

## 5. Delivery, Agentic Boundary Posture & Passive SARIF Overlay

### 18-Rule CI/CD Policy Engine ([`manifests/pipeline-rules.yaml`](../manifests/pipeline-rules.yaml))
Supports GitHub Actions, **GitLab CI (`.gitlab-ci.{yml,yaml}`)**, **Azure Pipelines (`azure-pipelines.{yml,yaml}`, `.azure-pipelines/*.{yml,yaml}`)**, and local composite actions (**`.github/actions/**/action.yml`**):
- **Operational (`ATRUSS-PIPE-001`–`003`, `005`–`007`, `012`)**: `NO_TEST_GATE` (`CRITICAL`), `NO_CACHE` (`MEDIUM`), `NO_ARTIFACT_HANDOFF` (`MEDIUM`), `SEQUENTIAL_ONLY` (`LOW`), `UNFILTERED_MAIN_PUSH` (`HIGH`), `UNLABELED_SELF_HOSTED` (`MEDIUM`), `NO_TIMEOUT` (`LOW`).
- **Supply-Chain Security (`ATRUSS-PIPE-004`, `008`–`011`, `013`–`014`)**: `HARDCODED_SECRET` (`CRITICAL`, line-by-line scan), `UNPINNED_ACTION` (`HIGH`, includes job-level reusable `uses:` & `docker://` digests while ignoring local `./.github/actions/*`), `TEMPLATE_INJECTION` (`CRITICAL`, includes `actions/github-script` `with.script` and tightened `$GITHUB_ENV`/`$GITHUB_PATH`), `PWN_REQUEST_RISK` (`CRITICAL`), `EXCESSIVE_PERMISSIONS` (`HIGH`, inspects dict values), `ARTIFACT_CREDENTIAL_PERSISTENCE` (`MEDIUM`), `STATIC_CLOUD_CREDENTIALS` (`HIGH`).
- **Delivery-Boundary Trust Rules (`ATRUSS-PIPE-015`–`018`)**:
  - `ATRUSS-PIPE-015` (`WORKFLOW_RUN_ARTIFACT_TRUST`, `CRITICAL`): Privileged `workflow_run` job downloads/executes untrusted artifacts or holds write permissions.
  - `ATRUSS-PIPE-016` (`SECRETS_INHERIT_EXPOSURE`, `HIGH`): `secrets: inherit` passed to external reusable workflows.
  - `ATRUSS-PIPE-017` (`SELF_HOSTED_UNTRUSTED_TRIGGER`, `CRITICAL`): `self-hosted` runner triggered on untrusted events (`pull_request`, `pull_request_target`, `issue_comment`).
  - `ATRUSS-PIPE-018` (`COMPOSITE_ACTION_UNPINNED_OR_INJECTION`, `HIGH`): Local `.github/actions/**/action.yml` uses unpinned actions/images or unsafe expression interpolation.

### Agentic Boundary Guardrails ([`src/analyzers/agentic_boundaries.py`](../src/analyzers/agentic_boundaries.py))
Three lightweight, high-precision checks exported to `PortableArtifact.agentic_findings` and SARIF v2.1.0:
- **`ATRUSS-AI-001` (`HIDDEN_UNICODE_AGENT_RULE`, `CRITICAL`)**: Invisible Unicode tags (`U+E0000–U+E007F`), zero-width chars (`U+200B–U+200F`), or BiDi overrides (`U+202A–U+202E`, `U+2066–U+2069`) inside agent instruction files (`AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `.cursorrules`, `.windsurfrules`, `.clinerules`, `.github/copilot-instructions.md`, `.cursor/rules/*.mdc`).
- **`ATRUSS-AI-002` (`UNPINNED_OR_SECRET_MCP_CONFIG`, `HIGH`/`CRITICAL`)**: Unpinned `npx`, `uvx`, or `docker run` commands (`HIGH`) or literal secrets (`CRITICAL`) inside `.mcp.json`, `mcp.json`, `claude_desktop_config.json`, or `.cursor/.vscode/mcp.json`.
- **`ATRUSS-AI-003` (`UNTRUSTED_AI_CI_WORKFLOW`, `CRITICAL`)**: AI agent workflows (`claude-code-action`, `anthropics/claude`, `openai/codex`, `copilot`, `gemini-cli`) triggered on `pull_request_target`, `issue_comment`, or `issues` with `contents: write`, `pull-requests: write`, or `write-all`.

### Supply-Chain Signal Repair & Secret Context Separation
- **OSV Hydration & Versionless Guard ([`src/analyzers/dependencies/osv_client.py`](../src/analyzers/dependencies/osv_client.py), [`manifest_parser.py`](../src/analyzers/dependencies/manifest_parser.py))**: Phase-2 `/v1/vulns/{id}` hydration cached in `osv_vulns_cache.json`; `MAL-*` elevated to `CRITICAL`; intra-repo deduplication on `(id, purl)` preserving `manifest_files`; companion lockfile version/license resolution with versionless query guard (`is_unpinned=True`); 9-ecosystem reachability (`REACHABLE_FROM_RUNTIME`, `REACHABLE_FROM_CI`, `UNREACHABLE_DORMANT`). *(Note: `DependencyRecord.is_outdated` defaults to `False` in offline scans without registry-latest lookups.)*
- **Secret `context_scope` & Suppressions ([`src/analyzers/dependencies/secret_scanner.py`](../src/analyzers/dependencies/secret_scanner.py))**: Classifies every finding into `PRODUCTION`, `CI_WORKFLOW`, `IAC_CONFIG`, `TEST_FIXTURE`, `DOCUMENTATION`, or `EXAMPLE`; honors `.gitignore`, `.atrussignore`, and inline `# atruss:ignore` / `// atruss:ignore`; priority-orders high-risk config/workflow files before tests/docs; covers `AKIA*`, `gh[pousr]_*`, `github_pat_*`, `sk-*` / `sk-proj-*`, `sk-ant-*`, and `AIza*`.
- **CycloneDX v1.6 SBOM ([`src/core/exporters/sbom_exporter.py`](../src/core/exporters/sbom_exporter.py))**: Emits real lockfile `dependencies[].dependsOn` edges, SPDX/named licenses, and `pkg:githubactions/...` workflow action components.

### Passive `--ingest-sarif` Overlay & Architectural Risk Hotspots
- **Passive SARIF Ingestion ([`src/analyzers/sarif_overlay.py`](../src/analyzers/sarif_overlay.py))**: Ingests external OASIS SARIF v2.1.0 files (`CodeQL`, `Semgrep`, `Trivy`, `Gitleaks`, `Snyk`, etc.) via `--ingest-sarif` on `analyze-code` and `check`. Maps findings by file path and line range onto `ArchitectureComponent` nodes, preserving `source_tool` provenance and ranking by severity, PageRank, and blast radius count.
- **Architectural Risk Hotspot Convergence ([`compute_architectural_risk_hotspots()`](../src/analyzers/code/fitness_engine.py))**: Scores each component (`0.0–100.0`, surfaced when `signals` are present and `final_score >= 15.0`):
  - **PageRank Hub**: up to `25.0` (`25.0 * pr_norm` when `pr_norm >= 0.5` or `blast_radius_count >= 2`; else `10.0 * pr_norm`)
  - **Blast Radius**: `min(15.0, blast_radius_count * 3.0)`
  - **Fitness Violations**: `min(25.0, unique_violation_rules * 12.5)`
  - **Unauthenticated HTTP Routes**: `min(20.0, unauth_routes_in_file * 10.0)`
  - **External SARIF Hits**: `min(25.0, sarif_hits * 10.0)`
  - **Production Code-to-Cloud Exposure**: `+10.0` when edge targets/relationships match production deployment signals (`prod`, `production`, `k8s`, `deploy`, `docker`, `cloud`, `aws`, `gcp`, `azure`)
  - **Repo High/Critical Vuln Amplifier**: `min(10.0, crit_vulns * 2.5)` when combined with prod exposure, unauth routes, or external SARIF hits.

### Signal-Only Drift Detection ([`src/analyzers/drift.py`](../src/analyzers/drift.py))
- `render_drift_markdown()` suppresses unchanged repositories (`score_delta == 0.0`, same grade, `debt_delta == 0.0`, no dimension deltas, and no finding deltas), printing only a single summary line (`N repositories unchanged (omitted)`).
- Tracks added/resolved pipeline anti-patterns, fitness violations, vulnerabilities, secrets (preserving `context_scope`), and agentic findings, surfacing critical regressions (`MAL-*`, critical vulns, prod secrets, agentic boundary findings) as explicit gate failures under `--fail-on-regression`.
