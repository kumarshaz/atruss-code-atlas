---
title: Architecture — kumarshaz/atruss-code-atlas
description: Arc42 and Pipeline report for kumarshaz/atruss-code-atlas
---

# Repository Architecture Analysis: kumarshaz/atruss-code-atlas

## Metadata
- **SHA**: `19988d8534b4bb5a40cd99e8409846d5064cbb4d`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 10.6
- **avg_cyclomatic_complexity**: 6.88
- **component_count**: 44
- **dead_code_count**: 4
- **dead_code_symbols**: 4 entry(ies)
- **duplication_pct**: 77.42
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 111
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 31207
- **max_cognitive_complexity**: 304
- **max_cyclomatic_complexity**: 124
- **sloc**: 27619
- **test_file_count**: 41

# Architecture: kumarshaz/atruss-code-atlas

## Context
- **Repository**: `kumarshaz/atruss-code-atlas`
- **SHA**: `19988d8534b4bb5a40cd99e8409846d5064cbb4d`
- **Ecosystem**: Python
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — kumarshaz/atruss-code-atlas
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["kumarshaz/atruss-code-atlas (44 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (42)"]
      direction TB
      dir_0_src["src (42)"]:::atlasCategory
      sub_0_0_models["models (22)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_models
      sub_0_1_core["core (11)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_core
      sub_0_2_cli["cli (9)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_cli
    end
    repo_root --> dir_0_src
    dir_1_tests["tests (1)"]:::atlasCategory
    repo_root --> dir_1_tests
    dir_2_web["web (1)"]:::atlasCategory
    repo_root --> dir_2_web
    sub_0_2_cli -.->|"17 deps"| sub_0_1_core
    sub_0_2_cli -.->|"13 deps"| sub_0_0_models
    sub_0_1_core -.->|"7 deps"| sub_0_0_models
```

## Component Details
- **version** (`src/cli/main.py`): CLI_COMMAND (deps: analyze_code, analyze_coverage, analyze_pipeline, benchmark, check, diff, discover)
- **analyze_code** (`src/cli/commands/analyze_code.py`): CLI_COMMAND (deps: ExportManager, JSONExporter, MarkdownExporter, PortableArtifact)
- **analyze_coverage** (`src/cli/commands/analyze_coverage.py`): CLI_COMMAND
- **analyze_pipeline** (`src/cli/commands/analyze_pipeline.py`): CLI_COMMAND (deps: ExportManager, JSONExporter, MarkdownArchiver, MarkdownExporter, PipelineWorkflow, PortableArtifact, TopologyArchiver)
- **benchmark** (`src/cli/commands/benchmark.py`): CLI_COMMAND (deps: AnomalyRecord, BenchmarkManifest, BenchmarkRepoResult, BenchmarkSummary, CorpusEntry, DiscoveryArchiver, DiscoveryManifestItem, ExportManager, MarkdownArchiver, MarkdownExporter, PortableArtifact, TopologyArchiver, analyze_code, analyze_pipeline)
- **check** (`src/cli/commands/check.py`): CLI_COMMAND (deps: ExportManager, PipelineWorkflow, PortableArtifact)
- **diff** (`src/cli/commands/diff.py`): CLI_COMMAND (deps: ExportManager)
- **discover** (`src/cli/commands/discover.py`): CLI_COMMAND (deps: DiscoveryArchiver, DiscoveryManifestItem, ExportManager)
- **mcp** (`src/cli/commands/mcp_server.py`): CLI_COMMAND
- **BaseExporter** (`src/core/exporters/base_exporter.py`): SERVICE
- **CSVExporter** (`src/core/exporters/csv_exporter.py`): SERVICE (deps: BaseExporter)
- **DiscoveryArchiver** (`src/core/exporters/discovery_exporter.py`): SERVICE (deps: DiscoveryManifestItem, ExportManager)
- **JSONExporter** (`src/core/exporters/json_exporter.py`): SERVICE (deps: BaseExporter, PortableArtifact)
- **MarkdownArchiver** (`src/core/exporters/markdown_exporter.py`): SERVICE (deps: ExportManager, PortableArtifact)
- **TopologyArchiver** (`src/core/exporters/pipeline_exporter.py`): SERVICE (deps: ExportManager)
- **SBOMExporter** (`src/core/exporters/sbom_exporter.py`): SERVICE (deps: DependencyRecord, VulnerabilityRecord)
- **YAMLExporter** (`src/core/exporters/yaml_exporter.py`): SERVICE (deps: BaseExporter)
- **ExportManager** (`src/core/utils/export_manager.py`): SERVICE
- **JSONExporter** (`src/core/utils/json_exporter.py`): SERVICE (deps: PortableArtifact)
- **MarkdownExporter** (`src/core/utils/markdown_exporter.py`): SERVICE (deps: MarkdownArchiver, PortableArtifact)
- **AntiPatternFinding** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **FitnessViolation** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **WorkspacePackage** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **CrossWorkflowEdge** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **DependencyRecord** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **VulnerabilityRecord** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **SecretFinding** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **ScorecardDimension** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **RepositoryScorecard** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **CodeToCloudEdge** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **PipelineWorkflow** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **PortableArtifact** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **HarnessFixture** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **DiscoveryManifestItem** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **Node** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **Edge** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **PipelineDAG** (`src/models/artifacts.py`): DATA_ACCESS_LAYER
- **CorpusEntry** (`src/models/benchmark.py`): DATA_ACCESS_LAYER
- **BenchmarkRepoResult** (`src/models/benchmark.py`): DATA_ACCESS_LAYER
- **AnomalyRecord** (`src/models/benchmark.py`): DATA_ACCESS_LAYER
- **BenchmarkManifest** (`src/models/benchmark.py`): DATA_ACCESS_LAYER
- **BenchmarkSummary** (`src/models/benchmark.py`): DATA_ACCESS_LAYER
- **FixtureManager** (`tests/utils/fixture_manager.py`): SERVICE
- **atruss-code-atlas-web** (`web/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (47.94/100)
- **Technical Debt Score**: 52.06
- **Estimated Remediation Effort**: 216.00h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 26.48 | 0.20 | avg_cc=6.88, max_cc=124, duplication=77.42%, dead_code=4 |
| Dependency Health | `A` | 98.07 | 0.15 | dependencies=595, outdated=0, vulnerable=23, has_lockfile=True |
| Maintainability | `F` | 20.20 | 0.15 | avg_cognitive=10.60, max_cognitive=304, fitness_violations=3, oversized_files=14 |
| Pipeline Health | `A` | 96.00 | 0.15 | workflows=5, operational_antipatterns=2, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=92, secrets=33, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (77.42) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (304.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (124.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 595 | **Vulnerabilities**: 92 | **Secrets**: 33

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-26w7-cxv4-gfx2`** `astro` `6.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26w7-cxv4-gfx2`** `astro` `6.0.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2p49-hgcm-8545`** `svgo` `4.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2pvr-wf23-7pc7`** `astro` `6.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pvr-wf23-7pc7`** `astro` `6.0.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-376h-93r7-7g6f`** `astro` `6.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-376h-93r7-7g6f`** `astro` `6.0.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4g3v-8h47-v7g6`** `astro` `6.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4g3v-8h47-v7g6`** `astro` `6.0.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4q55-j62x-fr9h`** `devalue` `5.6.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4vpr-x523-8j87`** `svgo` `4.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.5.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jcc-5g8w-32mx`** `i18next` `23.16.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6w46-j5rx-g56g`** `pytest` `8.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6w46-j5rx-g56g`** `pytest` `8.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-737v-mqg7-c878`** `defu` `6.1.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-77vg-94rm-hx3p`** `devalue` `5.6.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7pw4-f3q4-r2p2`** `astro` `6.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7pw4-f3q4-r2p2`** `astro` `6.0.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7w5x-hrqm-74c2`** `smol-toml` `1.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8hv8-536x-4wqp`** `astro` `6.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8hv8-536x-4wqp`** `astro` `6.0.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-98hj-9722-w3j8`** `astro` `6.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-98hj-9722-w3j8`** `astro` `6.0.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9hjg-9r4m-mvj7`** `requests` `2.31.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9hjg-9r4m-mvj7`** `requests` `2.31.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9jrq-w75r-8gcw`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9rgm-9g3h-6x36`** `devalue` `5.6.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9wx4-h78v-vm56`** `requests` `2.31.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9wx4-h78v-vm56`** `requests` `2.31.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f23m-r3pf-42rh`** `lodash-es` `4.17.23` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/bitwarden-directory-connector-analysis.json:1719` (`"APP_STORE_CONNECT_AUTH_KEY_PATH": "~/pr***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/bitwarden-directory-connector-analysis.json:1856` (`"APP_STORE_CONNECT_AUTH_KEY_PATH": "~/pr***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/getsentry-snuba-analysis.json:3646` (`"id_token_audience": "6105***REDACTED***",`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `exports/latest/reports/getsentry-spotlight-analysis.json:754` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `exports/latest/reports/getsentry-spotlight-analysis.json:1122` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/getsentry-symbolicator-analysis.json:1958` (`"id_token_audience": "6105***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-agento11y-analysis.json:2318` (`"repo_secrets": "CENT***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-agento11y-report.md:295` (`..."token":"glc_***REDACTED***","api_key":"kR7f***REDACTED***"}`)},`)`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-agento11y-report.md:296` (`...ecret", raw: json.RawMessage(`{"token":"glc_***REDACTED***","api_key":"kR7f***REDACTED***"}`)},`)`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-alloy-analysis.json:699` (`"repo_secrets": "ANTH***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-alloy-analysis.json:5770` (`"repo_secrets": "SLAC***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-beyla-analysis.json:232` (`"repo_secrets": "ANTH***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-beyla-analysis.json:315` (`"repo_secrets": "ANTH***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-beyla-analysis.json:413` (`"repo_secrets": "ANTH***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-beyla-analysis.json:2675` (`"repo_secrets": "ANTH***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-gcx-analysis.json:431` (`"repo_secrets": "ANTH***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-gcx-analysis.json:567` (`"repo_secrets": "ANTH***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-grafana-ansible-collection-analysis.json:534` (`"repo_secrets": "ANSI***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-grafana-ansible-collection-analysis.json:1054` (`"repo_secrets": "ANSI***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-grafana-ansible-collection-analysis.json:1487` (`"repo_secrets": "ANSI***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-grafana-ansible-collection-analysis.json:1588` (`"repo_secrets": "ANSI***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-grafana-foundation-sdk-analysis.json:1191` (`"repo_secrets": "MAVE***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-helm-charts-analysis.json:548` (`"repo_secrets": "PUBL***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-helm-charts-analysis.json:1027` (`"repo_secrets": "GPG_***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-loki-analysis.json:330` (`"repo_secrets": "ANTH***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-loki-analysis.json:429` (`"repo_secrets": "ANTH***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-mimir-analysis.json:860` (`"repo_secrets": "LOKI***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-traces-drilldown-analysis.json:1107` (`"repo_secrets": "CROW***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-traces-drilldown-analysis.json:1206` (`"repo_secrets": "CROW***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/grafana-traces-drilldown-analysis.json:1299` (`"repo_secrets": "CROW***REDACTED***"`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `exports/latest/reports/home-assistant-operating-system-analysis.json:900` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `exports/latest/reports/keycloak-terraform-provider-keycloak-analysis.json:802` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `exports/latest/reports/nextcloud-groupfolders-analysis.json:4009` (`"MINIO_ROOT_PASSWORD": "bWlu***REDACTED***",`)

### Inventory Sample
- `bandit` `1.7.8` (PyPI, `pyproject.toml`)
- `bandit` `1.7.8` (PyPI, `requirements.txt`)
- `httpx` `0.27.0` (PyPI, `pyproject.toml`)
- `httpx` `0.27.0` (PyPI, `requirements.txt`)
- `networkx` `3.2.1` (PyPI, `pyproject.toml`)
- `networkx` `3.2.1` (PyPI, `requirements.txt`)
- `pydantic` `2.7.0` (PyPI, `pyproject.toml`)
- `pydantic` `2.7.0` (PyPI, `requirements.txt`)
- `pytest` `8.1.1` (PyPI, `pyproject.toml`)
- `pytest` `8.1.1` (PyPI, `requirements.txt`)
- `pytest-asyncio` `0.23.6` (PyPI, `pyproject.toml`)
- `pytest-asyncio` `0.23.6` (PyPI, `requirements.txt`)
- `pyyaml` `6.0.1` (PyPI, `pyproject.toml`)
- `pyyaml` `6.0.1` (PyPI, `requirements.txt`)
- `radon` `6.0.1` (PyPI, `pyproject.toml`)
- `radon` `6.0.1` (PyPI, `requirements.txt`)
- `requests` `2.31.0` (PyPI, `pyproject.toml`)
- `requests` `2.31.0` (PyPI, `requirements.txt`)
- `ruff` `0.3.4` (PyPI, `pyproject.toml`)
- `ruff` `0.3.4` (PyPI, `requirements.txt`)
- `tree-sitter` `0.23.0` (PyPI, `pyproject.toml`)
- `tree-sitter` `0.23.0` (PyPI, `requirements.txt`)
- `tree-sitter-c-sharp` `0.23.0` (PyPI, `pyproject.toml`)
- `tree-sitter-c-sharp` `0.23.0` (PyPI, `requirements.txt`)
- `tree-sitter-java` `0.23.0` (PyPI, `pyproject.toml`)
- `tree-sitter-java` `0.23.0` (PyPI, `requirements.txt`)
- `tree-sitter-javascript` `0.23.0` (PyPI, `pyproject.toml`)
- `tree-sitter-javascript` `0.23.0` (PyPI, `requirements.txt`)
- `tree-sitter-python` `0.23.0` (PyPI, `pyproject.toml`)
- `tree-sitter-python` `0.23.0` (PyPI, `requirements.txt`)
- ... (+565 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_web["web"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_daily_export_yml_export["daily-export.yml#export"]:::atlasJob
        job_deploy_pages_yml_build["deploy-pages.yml#build"]:::atlasJob
        job_deploy_pages_yml_deploy["deploy-pages.yml#deploy"]:::atlasJob
        job_tests_yml_web_check["tests.yml#web-check"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_github_pages["github-pages"]:::atlasTarget
    end
    job_deploy_pages_yml_build -->|DEPLOYS_TO| env_github_pages
    job_deploy_pages_yml_deploy -->|DEPLOYS_TO| env_github_pages
    mod_web -->|BUILT_BY| job_daily_export_yml_export
    mod_web -->|BUILT_BY| job_deploy_pages_yml_build
    mod_web -->|BUILT_BY| job_tests_yml_web_check
```

- `deploy-pages.yml#build` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `deploy-pages.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `web` (code_module) --[BUILT_BY]--> `daily-export.yml#export` (ci_job)
- `web` (code_module) --[BUILT_BY]--> `deploy-pages.yml#build` (ci_job)
- `web` (code_module) --[BUILT_BY]--> `tests.yml#web-check` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — kumarshaz/atruss-code-atlas
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["kumarshaz/atruss-code-atlas (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_0_Add_to_Master_Project["Add to Master Project (1 jobs)"]
      direction TB
      wf_0_Add_to_Master_Project(["Trigger: Add to Master Project"]):::atlasWorkflow
      job_0_add_to_project["add-to-project"]:::atlasJob
      wf_0_Add_to_Master_Project --> job_0_add_to_project
    end
    pipeline_root --> wf_0_Add_to_Master_Project
    subgraph sg_wf_4_CI_Suite["CI Suite (4 jobs)"]
      direction TB
      wf_4_CI_Suite(["Trigger: CI Suite"]):::atlasWorkflow
      job_4_lint_and_unit["lint-and-unit"]:::atlasJob
      job_4_web_check["web-check"]:::atlasJob
      job_4_integration_and_e2e["integration-and-e2e"]:::atlasJob
      wf_4_CI_Suite --> job_4_lint_and_unit
      wf_4_CI_Suite --> job_4_web_check
      job_4_lint_and_unit --> job_4_integration_and_e2e
    end
    pipeline_root --> wf_4_CI_Suite
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_1_Manual_Full_Corpus_Benchmark["Manual Full Corpus Benchmark (1 jobs)"]
      direction TB
      wf_1_Manual_Full_Corpus_Benchmark(["Trigger: Manual Full Corpus Benchmark"]):::atlasWorkflow
      job_1_benchmark["benchmark"]:::atlasJob
      wf_1_Manual_Full_Corpus_Benchmark --> job_1_benchmark
    end
    pipeline_root --> wf_1_Manual_Full_Corpus_Benchmark
    subgraph sg_wf_2_Scheduled_Repo_Exports___Portal_Refresh__Daily___Weekly_["Scheduled Repo Exports & Portal Refresh (Daily + Weekly) (2 jobs)"]
      direction TB
      wf_2_Scheduled_Repo_Exports___Portal_Refresh__Daily___Weekly_(["Trigger: Scheduled Repo Exports & Portal Refresh (Daily + Weekly)"]):::atlasWorkflow
      job_2_export["export"]:::atlasJob
      job_2_deploy["deploy"]:::atlasJob
      wf_2_Scheduled_Repo_Exports___Portal_Refresh__Daily___Weekly_ --> job_2_export
      job_2_export --> job_2_deploy
    end
    pipeline_root --> wf_2_Scheduled_Repo_Exports___Portal_Refresh__Daily___Weekly_
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (1 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_3_Deploy_Material_UI_to_GitHub_Pages["Deploy Material UI to GitHub Pages (2 jobs)"]
      direction TB
      wf_3_Deploy_Material_UI_to_GitHub_Pages(["Trigger: Deploy Material UI to GitHub Pages"]):::atlasWorkflow
      job_3_build["build"]:::atlasJob
      job_3_deploy["deploy"]:::atlasJob
      wf_3_Deploy_Material_UI_to_GitHub_Pages --> job_3_build
      job_3_build --> job_3_deploy
    end
    pipeline_root --> wf_3_Deploy_Material_UI_to_GitHub_Pages
  end
```
