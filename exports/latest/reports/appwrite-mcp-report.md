---
title: Architecture — appwrite/mcp
description: Arc42 and Pipeline report for appwrite/mcp
---

# Repository Architecture Analysis: appwrite/mcp

## Metadata
- **SHA**: `b585fe4a3ae369b057357d17c067c80902120f2b`
- **Primary Ecosystem**: Rust

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 28
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 28
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Axum / Actix / Rocket
- **import_edges**: 0 entry(ies)
- **loc**: 10132
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 9799
- **test_file_count**: 19

# Architecture: appwrite/mcp

## Context
- **Repository**: `appwrite/mcp`
- **SHA**: `b585fe4a3ae369b057357d17c067c80902120f2b`
- **Ecosystem**: Rust
- **Framework**: Axum / Actix / Rocket

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — appwrite/mcp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["appwrite/mcp (28 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (19)"]
      direction TB
      dir_0_src["src (19)"]:::atlasCategory
      sub_0_0__module_root_["(module root) (12)"]:::atlasWorkflow
      dir_0_src --> sub_0_0__module_root_
      sub_0_1_events["events (6)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_events
      sub_0_2_views["views (1)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_views
    end
    repo_root --> dir_0_src
    dir_1_tests["tests (7)"]:::atlasCategory
    repo_root --> dir_1_tests
    dir_2_generated["generated (1)"]:::atlasCategory
    repo_root --> dir_2_generated
    dir_3_scripts["scripts (1)"]:::atlasCategory
    repo_root --> dir_3_scripts
```

## Component Details
- **models** (`generated/models.rs`): module
- **index** (`scripts/index.rs`): module
- **api** (`src/api.rs`): module
- **auth** (`src/auth.rs`): module
- **catalog** (`src/catalog.rs`): module
- **context** (`src/context.rs`): module
- **docs** (`src/docs.rs`): module
- **main** (`src/main.rs`): module
- **outbound** (`src/outbound.rs`): module
- **ranking** (`src/ranking.rs`): module
- **result** (`src/result.rs`): module
- **telemetry** (`src/telemetry.rs`): module
- **views** (`src/views.rs`): module
- **zero** (`src/zero.rs`): module
- **delivery** (`src/events/delivery.rs`): module
- **envelope** (`src/events/envelope.rs`): module
- **ingress** (`src/events/ingress.rs`): module
- **mod** (`src/events/mod.rs`): module
- **projection** (`src/events/projection.rs`): module
- **subscriptions** (`src/events/subscriptions.rs`): module
- **analytics** (`src/views/analytics.rs`): module
- **console** (`tests/console.rs`): module
- **hosted** (`tests/e2e/hosted.rs`): module
- **main** (`tests/e2e/main.rs`): module
- **stdio** (`tests/e2e/stdio.rs`): module
- **events** (`tests/e2e/hosted/events.rs`): module
- **fixture** (`tests/e2e/hosted/fixture.rs`): module
- **storage** (`tests/integration/storage.rs`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.22/100)
- **Technical Debt Score**: 39.78
- **Estimated Remediation Effort**: 73.94h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 98.11 | 0.15 | dependencies=371, outdated=0, vulnerable=14, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=6, operational_antipatterns=20, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=38, secrets=2, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 371 | **Vulnerabilities**: 38 | **Secrets**: 2

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4p46-pwfr-66x6`** `ring` `0.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5r9g-j7jj-hw6c`** `futures-util` `0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8hxf-qr8p-62x4`** `zip` `4.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8hxf-qr8p-62x4`** `zip` `4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fg7r-2g4j-5cgr`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h395-gr6q-cpjc`** `jsonwebtoken` `9.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h395-gr6q-cpjc`** `jsonwebtoken` `9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m5pq-gvj9-9vr8`** `regex` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m665-v7pm-7grj`** `zip` `4.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m665-v7pm-7grj`** `zip` `4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7v9-x93c-xqv3`** `zip` `4.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7v9-x93c-xqv3`** `zip` `4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rr8g-9fpq-6wmg`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2020-0062`** `futures-util` `0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2020-0159`** `chrono` `0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2021-0072`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2021-0124`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2022-0013`** `regex` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2023-0005`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2025-0009`** `ring` `0.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2025-0023`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0367`** `zip` `4.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0367`** `zip` `4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0368`** `zip` `4.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0368`** `zip` `4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0369`** `zip` `4.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0369`** `zip` `4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0386`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0429`** `zip` `4.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0429`** `zip` `4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0543`** `chrono` `0.4.46` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0543`** `chrono` `0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0545`** `zip` `4.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0545`** `zip` `4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0548`** `zip` `4.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0548`** `zip` `4` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `tests/unit/fixtures/jwe-v1.json:38` (`"secret": "whse***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `tests/unit/fixtures/jwe-v1.json:47` (`"token": "eyJh***REDACTED***"`)

### Inventory Sample
- `appwrite-console` `0.1.0` (cargo, `Cargo.toml`)
- `async-stream` `0.3` (cargo, `Cargo.toml`)
- `axum` `0.8` (cargo, `Cargo.toml`)
- `base64` `0.22` (cargo, `Cargo.toml`)
- `chrono` `0.4` (cargo, `Cargo.toml`)
- `clap` `4` (cargo, `Cargo.toml`)
- `dotenvy` `0.15` (cargo, `Cargo.toml`)
- `futures-util` `0.3` (cargo, `Cargo.toml`)
- `ipnet` `2` (cargo, `Cargo.toml`)
- `jsonwebtoken` `9` (cargo, `Cargo.toml`)
- `opentelemetry` `0.33` (cargo, `Cargo.toml`)
- `opentelemetry-otlp` `0.33` (cargo, `Cargo.toml`)
- `opentelemetry_sdk` `0.33` (cargo, `Cargo.toml`)
- `percent-encoding` `2` (cargo, `Cargo.toml`)
- `redis` `1.8` (cargo, `Cargo.toml`)
- `regex` `1` (cargo, `Cargo.toml`)
- `reqwest` `0.13` (cargo, `Cargo.toml`)
- `ring` `0.17` (cargo, `Cargo.toml`)
- `rmcp` `3.13.0` (cargo, `Cargo.toml`)
- `sentry` `0.49.6` (cargo, `Cargo.toml`)
- `serde` `1` (cargo, `Cargo.toml`)
- `serde_json` `1` (cargo, `Cargo.toml`)
- `sha2` `0.11` (cargo, `Cargo.toml`)
- `strsim` `0.11` (cargo, `Cargo.toml`)
- `sysinfo` `0.40` (cargo, `Cargo.toml`)
- `tempfile` `3` (cargo, `Cargo.toml`)
- `tokio` `1` (cargo, `Cargo.toml`)
- `uuid` `1` (cargo, `Cargo.toml`)
- `zip` `4` (cargo, `Cargo.toml`)
- `aho-corasick` `1.1.5` (cargo, `Cargo.lock`)
- ... (+341 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_02023824_bbaa_455a_90d0_e5976f0843df["02023824-bbaa-455a-90d0-e5976f0843df"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_coverage["ci.yml#coverage"]:::atlasJob
        job_ci_yml_dependencies["ci.yml#dependencies"]:::atlasJob
        job_ci_yml_docker["ci.yml#docker"]:::atlasJob
        job_ci_yml_tests["ci.yml#tests"]:::atlasJob
        job_production_yml_build["production.yml#build"]:::atlasJob
        job_production_yml_deploy["production.yml#deploy"]:::atlasJob
        job_publish_yml_publish["publish.yml#publish"]:::atlasJob
        job_publish_yml_publish_mcp_registry["publish.yml#publish-mcp-registry"]:::atlasJob
        job_publish_yml_wheels["publish.yml#wheels"]:::atlasJob
        job_rust_quality_yml_mutations["rust-quality.yml#mutations"]:::atlasJob
        job_rust_quality_yml_size["rust-quality.yml#size"]:::atlasJob
        job_staging_yml_build["staging.yml#build"]:::atlasJob
        job_staging_yml_deploy["staging.yml#deploy"]:::atlasJob
        job_update_docs_index_yml_update["update-docs-index.yml#update"]:::atlasJob
    end
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_ci_yml_coverage
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_ci_yml_dependencies
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_ci_yml_docker
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_ci_yml_tests
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_production_yml_build
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_publish_yml_wheels
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_rust_quality_yml_mutations
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_rust_quality_yml_size
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_staging_yml_build
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|BUILT_BY| job_update_docs_index_yml_update
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|DEPLOYED_BY| job_production_yml_deploy
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|DEPLOYED_BY| job_publish_yml_publish
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|DEPLOYED_BY| job_publish_yml_publish_mcp_registry
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|DEPLOYED_BY| job_staging_yml_deploy
    mod_02023824_bbaa_455a_90d0_e5976f0843df -->|PACKAGED_BY| art_Dockerfile
    art_Dockerfile -->|BUILT_BY| job_production_yml_build
    art_Dockerfile -->|BUILT_BY| job_staging_yml_build
    art_Dockerfile -->|DEPLOYED_BY| job_production_yml_deploy
    art_Dockerfile -->|DEPLOYED_BY| job_publish_yml_publish
    art_Dockerfile -->|DEPLOYED_BY| job_publish_yml_publish_mcp_registry
    art_Dockerfile -->|DEPLOYED_BY| job_staging_yml_deploy
```

- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `ci.yml#coverage` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `ci.yml#dependencies` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `ci.yml#docker` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `ci.yml#tests` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `production.yml#build` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `publish.yml#wheels` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `rust-quality.yml#mutations` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `rust-quality.yml#size` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `staging.yml#build` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[BUILT_BY]--> `update-docs-index.yml#update` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[DEPLOYED_BY]--> `production.yml#deploy` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish-mcp-registry` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[DEPLOYED_BY]--> `staging.yml#deploy` (ci_job)
- `02023824-bbaa-455a-90d0-e5976f0843df` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `Dockerfile` (container) --[BUILT_BY]--> `production.yml#build` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `staging.yml#build` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `production.yml#deploy` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `publish.yml#publish` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `publish.yml#publish-mcp-registry` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `staging.yml#deploy` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — appwrite/mcp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["appwrite/mcp (6 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (3 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_1_Production_deployment["Production deployment (2 jobs)"]
      direction TB
      wf_1_Production_deployment(["Trigger: Production deployment"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      job_1_deploy["deploy"]:::atlasJob
      wf_1_Production_deployment --> job_1_build
      job_1_build --> job_1_deploy
    end
    pipeline_root --> wf_1_Production_deployment
    subgraph sg_wf_2_Publish["Publish (3 jobs)"]
      direction TB
      wf_2_Publish(["Trigger: Publish"]):::atlasWorkflow
      job_2_wheels["wheels"]:::atlasJob
      job_2_publish["publish"]:::atlasJob
      job_2_publish_mcp_registry["publish-mcp-registry"]:::atlasJob
      wf_2_Publish --> job_2_wheels
      job_2_wheels --> job_2_publish
      job_2_publish --> job_2_publish_mcp_registry
    end
    pipeline_root --> wf_2_Publish
    subgraph sg_wf_4_Staging_deployment["Staging deployment (2 jobs)"]
      direction TB
      wf_4_Staging_deployment(["Trigger: Staging deployment"]):::atlasWorkflow
      job_4_build["build"]:::atlasJob
      job_4_deploy["deploy"]:::atlasJob
      wf_4_Staging_deployment --> job_4_build
      job_4_build --> job_4_deploy
    end
    pipeline_root --> wf_4_Staging_deployment
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_3_Rust_quality_reports["Rust quality reports (2 jobs)"]
      direction TB
      wf_3_Rust_quality_reports(["Trigger: Rust quality reports"]):::atlasWorkflow
      job_3_size["size"]:::atlasJob
      job_3_mutations["mutations"]:::atlasJob
      wf_3_Rust_quality_reports --> job_3_size
      wf_3_Rust_quality_reports --> job_3_mutations
    end
    pipeline_root --> wf_3_Rust_quality_reports
    subgraph sg_wf_5_Docs["Docs (1 jobs)"]
      direction TB
      wf_5_Docs(["Trigger: Docs"]):::atlasWorkflow
      job_5_update["update"]:::atlasJob
      wf_5_Docs --> job_5_update
    end
    pipeline_root --> wf_5_Docs
  end
  subgraph sg_grp_2_CI___Verification["CI & Verification (1 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_0_CI["CI (4 jobs)"]
      direction TB
      wf_0_CI(["Trigger: CI"]):::atlasWorkflow
      job_0_tests["tests"]:::atlasJob
      job_0_dependencies["dependencies"]:::atlasJob
      job_0_coverage["coverage"]:::atlasJob
      wf_0_CI --> job_0_tests
      wf_0_CI --> job_0_dependencies
      wf_0_CI --> job_0_coverage
    end
    pipeline_root --> wf_0_CI
  end
```
