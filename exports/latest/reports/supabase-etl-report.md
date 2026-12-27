---
title: Architecture — supabase/etl
description: Arc42 and Pipeline report for supabase/etl
---

# Repository Architecture Analysis: supabase/etl

## Metadata
- **SHA**: `8c9e45834c60a375a635e76df3382e07c181389c`
- **Primary Ecosystem**: Rust

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.47
- **avg_cyclomatic_complexity**: 3.17
- **component_count**: 269
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.67
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 492
- **fitness_passed**: False
- **fitness_violation_count**: 2
- **framework**: Axum / Actix / Rocket
- **import_edges**: 100 entry(ies)
- **loc**: 220318
- **max_cognitive_complexity**: 38
- **max_cyclomatic_complexity**: 52
- **sloc**: 168708
- **test_file_count**: 124

# Architecture: supabase/etl

## Context
- **Repository**: `supabase/etl`
- **SHA**: `8c9e45834c60a375a635e76df3382e07c181389c`
- **Ecosystem**: Rust
- **Framework**: Axum / Actix / Rocket

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — supabase/etl
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["supabase/etl (269 components)"]):::atlasRoot
    subgraph sg_dir_0_crates["crates (250)"]
      direction TB
      dir_0_crates["crates (250)"]:::atlasCategory
      sub_0_0_etl["etl (178)"]:::atlasWorkflow
      dir_0_crates --> sub_0_0_etl
      sub_0_1_etl_destinations["etl-destinations (37)"]:::atlasWorkflow
      dir_0_crates --> sub_0_1_etl_destinations
      sub_0_2_etl_benchmarks["etl-benchmarks (18)"]:::atlasWorkflow
      dir_0_crates --> sub_0_2_etl_benchmarks
      sub_0_more["+1 more submodules (17)"]:::atlasMore
      dir_0_crates --> sub_0_more
    end
    repo_root --> dir_0_crates
    subgraph sg_dir_1_site["site (15)"]
      direction TB
      dir_1_site["site (15)"]:::atlasCategory
      sub_1_0_src["src (14)"]:::atlasWorkflow
      dir_1_site --> sub_1_0_src
      sub_1_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_site --> sub_1_1__module_root_
    end
    repo_root --> dir_1_site
    dir_2_scripts["scripts (4)"]:::atlasCategory
    repo_root --> dir_2_scripts
```

## Component Details

Showing top 60 representative components out of 269 across 3 module group(s):

- **Module `crates`** (250 components — module: 250)
- **Module `site`** (15 components — UI_COMPONENT: 13, MODULE: 1, API_ROUTE: 1)
- **Module `scripts`** (4 components — module: 4)

- **@supabase/etl-docs** (`site/package.json`): MODULE
- **API_search_route** (`site/src/app/api/search/route.ts`): API_ROUTE
- **AgentActions** (`site/src/components/agent-actions.tsx`): UI_COMPONENT
- **Brand** (`site/src/components/brand.tsx`): UI_COMPONENT
- **DocumentationLayout** (`site/src/app/(docs)/layout.tsx`): UI_COMPONENT
- **EtlMark** (`site/src/components/brand.tsx`): UI_COMPONENT
- **EtlSearchDialog** (`site/src/components/search.tsx`): UI_COMPONENT
- **HomeNav** (`site/src/components/home-nav.tsx`): UI_COMPONENT
- **HomePage** (`site/src/app/page.tsx`): UI_COMPONENT
- **Mermaid** (`site/src/components/mermaid.tsx`): UI_COMPONENT
- **NotFound** (`site/src/app/(docs)/not-found.tsx`): UI_COMPONENT
- **OpenGraphImage** (`site/src/app/opengraph-image.tsx`): UI_COMPONENT
- **Provider** (`site/src/components/provider.tsx`): UI_COMPONENT
- **ReplicationFlow** (`site/src/components/replication-flow.tsx`): UI_COMPONENT
- **RootLayout** (`site/src/app/layout.tsx`): UI_COMPONENT
- **activity** (`crates/etl/src/activity.rs`): module
- **allocator** (`crates/etl-benchmarks/src/allocator.rs`): module
- **async_result** (`crates/etl/src/destination/async_result.rs`): module
- **base** (`crates/etl-config/src/shared/base.rs`): module
- **base** (`crates/etl/src/destination/base.rs`): module
- **base** (`crates/etl/src/store/schema/base.rs`): module
- **base** (`crates/etl/src/store/state/base.rs`): module
- **batch_memory_governor** (`crates/etl/src/runtime/batch_memory_governor.rs`): module
- **batches** (`crates/etl-destinations/src/ducklake/batches.rs`): module
- **benchmarking** (`crates/etl-destinations/src/bigquery/benchmarking.rs`): module
- **benchmarking** (`crates/etl-destinations/src/clickhouse/benchmarking.rs`): module
- **benchmarking** (`crates/etl/src/benchmarking.rs`): module
- **bigquery** (`crates/etl-benchmarks/src/hot_paths/bigquery.rs`): module
- **bool** (`crates/etl/src/postgres/codec/bool.rs`): module
- **cache** (`crates/etl/src/store/cache.rs`): module
- **capabilities** (`crates/etl/src/destination/capabilities.rs`): module
- **capabilities** (`crates/etl/src/store/capabilities.rs`): module
- **captured_defaults** (`crates/etl/tests/postgres/replication/captured_defaults.rs`): module
- **cdc_workload** (`crates/etl/src/test_utils/cdc_workload.rs`): module
- **cell** (`crates/etl/src/data/cell.rs`): module
- **child** (`crates/etl/src/postgres/client/child.rs`): module
- **clickhouse** (`crates/etl-benchmarks/src/hot_paths/clickhouse.rs`): module
- **clickhouse** (`crates/etl-config/src/clickhouse.rs`): module
- **client** (`crates/etl-destinations/src/bigquery/client.rs`): module
- **client** (`crates/etl-destinations/src/clickhouse/client.rs`): module
- **client** (`crates/etl-destinations/src/ducklake/client.rs`): module
- **client** (`crates/etl/tests/postgres/replication/client.rs`): module
- **cluster** (`crates/etl/tests/multigres/cluster.rs`): module
- **codec** (`crates/etl-benchmarks/src/hot_paths/codec.rs`): module
- **common** (`crates/etl-benchmarks/src/common.rs`): module
- **compose** (`scripts/network-tests/compose.yaml`): module
- **config** (`crates/etl-destinations/src/ducklake/config.rs`): module
- **config** (`crates/etl/src/config.rs`): module
- **configuration** (`crates/etl/tests/pipeline/configuration.rs`): module
- **connect_error** (`crates/etl/src/postgres/connect_error.rs`): module
- **connection** (`crates/etl-config/src/shared/connection.rs`): module
- **constants** (`crates/etl/src/constants.rs`): module
- **copy** (`crates/etl/src/replication/table_sync/copy.rs`): module
- **copy_cdc_differential** (`crates/etl/tests/properties/copy_cdc_differential.rs`): module
- **copy_durability** (`crates/etl/tests/pipeline/copy_durability.rs`): module
- **copy_locks** (`crates/etl/tests/pipeline/copy_locks.rs`): module
- **copy_locks** (`crates/etl/tests/postgres/copy_locks.rs`): module
- **core** (`crates/etl-destinations/src/bigquery/core.rs`): module
- **core** (`crates/etl-destinations/src/clickhouse/core.rs`): module
- **counters** (`crates/etl-benchmarks/src/hot_paths/counters.rs`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (48.32/100)
- **Technical Debt Score**: 51.68
- **Estimated Remediation Effort**: 421.05h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 73.31 | 0.20 | avg_cc=3.17, max_cc=52, duplication=0.67%, dead_code=0 |
| Dependency Health | `A` | 96.39 | 0.15 | dependencies=1688, outdated=0, vulnerable=122, has_lockfile=True |
| Maintainability | `F` | 58.00 | 0.15 | avg_cognitive=2.47, max_cognitive=38, fitness_violations=2, oversized_files=1 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=17, operational_antipatterns=12, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=358, secrets=2, pipeline_security_findings=12 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (38.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (52.0) exceeds policy threshold (20.0).

### Workspace Packages
- **etl** (`crates/etl`, rust, cargo) -> internal deps: `etl-config, etl-json, etl-postgres, etl-telemetry`
- **etl-benchmarks** (`crates/etl-benchmarks`, rust, cargo) -> internal deps: `etl, etl-config, etl-destinations, etl-telemetry`
- **etl-config** (`crates/etl-config`, rust, cargo)
- **etl-destinations** (`crates/etl-destinations`, rust, cargo) -> internal deps: `etl, etl-config, etl-maintenance, etl-postgres, etl-telemetry`
- **etl-examples** (`crates/etl-examples`, rust, cargo) -> internal deps: `etl, etl-destinations`
- **etl-json** (`crates/etl-json`, rust, cargo)
- **etl-loader** (`crates/etl-loader`, rust, cargo) -> internal deps: `etl-config`
- **etl-maintenance** (`crates/etl-maintenance`, rust, cargo) -> internal deps: `etl, etl-config, etl-telemetry`
- **etl-postgres** (`crates/etl-postgres`, rust, cargo) -> internal deps: `etl-config`
- **etl-replicator** (`crates/etl-replicator`, rust, cargo) -> internal deps: `etl, etl-config, etl-destinations, etl-loader, etl-maintenance, etl-telemetry`
- **etl-telemetry** (`crates/etl-telemetry`, rust, cargo) -> internal deps: `etl-config`
- **xtask** (`crates/xtask`, rust, cargo) -> internal deps: `etl-config, etl-loader`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1688 | **Vulnerabilities**: 358 | **Secrets**: 2

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2jfv-g3fh-xq3v`** `tokio-rustls` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjx-qc3c-rqvc`** `rustls` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjx-qc3c-rqvc`** `rustls` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjx-qc3c-rqvc`** `rustls` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjx-qc3c-rqvc`** `rustls` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjx-qc3c-rqvc`** `rustls` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjx-qc3c-rqvc`** `rustls` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3924-r96c-gp9w`** `minimatch` `11.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gjw-f78c-vvpw`** `tokio-postgres` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gjw-f78c-vvpw`** `tokio-postgres` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gjw-f78c-vvpw`** `tokio-postgres` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gjw-f78c-vvpw`** `tokio-postgres` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gjw-f78c-vvpw`** `tokio-postgres` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434x-w66g-qw3r`** `bytes` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434x-w66g-qw3r`** `bytes` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434x-w66g-qw3r`** `bytes` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434x-w66g-qw3r`** `bytes` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-458v-4hrf-g3m4`** `socket2` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4jwc-w2hc-78qv`** `tonic` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5wjr-9356-4wc8`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5wjr-9356-4wc8`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5wjr-9356-4wc8`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `crates/etl-destinations/src/snowflake/auth.rs:352` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `crates/etl/src/postgres/client/raw.rs:1011` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `anyhow` `*` (cargo, `crates/etl-benchmarks/Cargo.toml`)
- `anyhow` `*` (cargo, `crates/xtask/Cargo.toml`)
- `async-trait` `*` (cargo, `crates/etl-destinations/Cargo.toml`)
- `async-trait` `*` (cargo, `crates/etl-maintenance/Cargo.toml`)
- `aws-lc-rs` `*` (cargo, `crates/etl-destinations/Cargo.toml`)
- `aws-lc-rs` `*` (cargo, `crates/etl-postgres/Cargo.toml`)
- `axum` `*` (cargo, `crates/etl-replicator/Cargo.toml`)
- `axum` `*` (cargo, `crates/etl-telemetry/Cargo.toml`)
- `base64` `*` (cargo, `crates/etl-destinations/Cargo.toml`)
- `base64` `*` (cargo, `crates/etl-replicator/Cargo.toml`)
- `byteorder` `*` (cargo, `crates/etl-postgres/Cargo.toml`)
- `bytes` `*` (cargo, `crates/etl-benchmarks/Cargo.toml`)
- `bytes` `*` (cargo, `crates/etl-destinations/Cargo.toml`)
- `bytes` `*` (cargo, `crates/etl-postgres/Cargo.toml`)
- `bytes` `*` (cargo, `crates/etl/Cargo.toml`)
- `chrono` `*` (cargo, `crates/etl-benchmarks/Cargo.toml`)
- `chrono` `*` (cargo, `crates/etl-destinations/Cargo.toml`)
- `chrono` `*` (cargo, `crates/etl-maintenance/Cargo.toml`)
- `chrono` `*` (cargo, `crates/etl-postgres/Cargo.toml`)
- `chrono` `*` (cargo, `crates/etl/Cargo.toml`)
- `chrono` `*` (cargo, `crates/xtask/Cargo.toml`)
- `clap` `*` (cargo, `crates/etl-benchmarks/Cargo.toml`)
- `clap` `*` (cargo, `crates/etl-examples/Cargo.toml`)
- `clap` `*` (cargo, `crates/xtask/Cargo.toml`)
- `clickhouse` `*` (cargo, `crates/etl-destinations/Cargo.toml`)
- `config` `*` (cargo, `crates/etl-loader/Cargo.toml`)
- `configcat` `*` (cargo, `crates/etl-replicator/Cargo.toml`)
- `const-oid` `*` (cargo, `crates/etl-postgres/Cargo.toml`)
- `duckdb` `*` (cargo, `crates/etl-destinations/Cargo.toml`)
- `duckdb` `*` (cargo, `crates/etl-maintenance/Cargo.toml`)
- ... (+1658 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_crates_etl["crates/etl"]:::atlasCategory
        mod_crates_etl_benchmarks["crates/etl-benchmarks"]:::atlasCategory
        mod_crates_etl_replicator["crates/etl-replicator"]:::atlasCategory
        mod_fuzz["fuzz"]:::atlasCategory
        mod_scripts_docker["scripts/docker"]:::atlasCategory
        mod_scripts_network_tests["scripts/network-tests"]:::atlasCategory
        mod_site["site"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_crates_etl_replicator_Dockerfile["crates/etl-replicator/Dockerfile"]:::atlasWorkflow
        art_scripts_docker_docker_compose_multigres_yaml["scripts/docker/docker-compose-multigres.yaml"]:::atlasWorkflow
        art_scripts_docker_docker_compose_yaml["scripts/docker/docker-compose.yaml"]:::atlasWorkflow
        art_scripts_network_tests_Dockerfile["scripts/network-tests/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_benchmark_yml_benchmark["benchmark.yml#benchmark"]:::atlasJob
        job_benchmark_yml_plan["benchmark.yml#plan"]:::atlasJob
        job_ci_metrics_yml_sync["ci-metrics.yml#sync"]:::atlasJob
        job_ci_yml_clippy["ci.yml#clippy"]:::atlasJob
        job_ci_yml_fuzz_corpus["ci.yml#fuzz-corpus"]:::atlasJob
        job_ci_yml_hostname_connections["ci.yml#hostname-connections"]:::atlasJob
        job_docs_yml_build["docs.yml#build"]:::atlasJob
        job_docs_yml_deploy["docs.yml#deploy"]:::atlasJob
        job_fuzz_yml_fuzz["fuzz.yml#fuzz"]:::atlasJob
        job_prepare_release_yml_prepare["prepare-release.yml#prepare"]:::atlasJob
        job_release_yml_tag["release.yml#tag"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_ci_metrics["ci-metrics"]:::atlasTarget
        env_github_pages["github-pages"]:::atlasTarget
    end
    job_ci_metrics_yml_sync -->|DEPLOYS_TO| env_ci_metrics
    job_docs_yml_build -->|DEPLOYS_TO| env_github_pages
    job_docs_yml_deploy -->|DEPLOYS_TO| env_github_pages
    mod_crates_etl -->|BUILT_BY| job_benchmark_yml_plan
    mod_crates_etl -->|BUILT_BY| job_ci_yml_clippy
    mod_crates_etl -->|DEPLOYED_BY| job_prepare_release_yml_prepare
    mod_crates_etl -->|DEPLOYED_BY| job_release_yml_tag
    mod_crates_etl -->|PACKAGED_BY| art_crates_etl_replicator_Dockerfile
    mod_crates_etl -->|PACKAGED_BY| art_scripts_docker_docker_compose_multigres_yaml
    mod_crates_etl -->|PACKAGED_BY| art_scripts_docker_docker_compose_yaml
    mod_crates_etl_benchmarks -->|BUILT_BY| job_benchmark_yml_plan
    mod_crates_etl_replicator -->|BUILT_BY| job_ci_yml_clippy
    mod_crates_etl_replicator -->|DEPLOYED_BY| job_prepare_release_yml_prepare
    mod_crates_etl_replicator -->|DEPLOYED_BY| job_release_yml_tag
    mod_crates_etl_replicator -->|PACKAGED_BY| art_crates_etl_replicator_Dockerfile
    mod_fuzz -->|BUILT_BY| job_ci_yml_clippy
    mod_fuzz -->|BUILT_BY| job_ci_yml_fuzz_corpus
    mod_fuzz -->|BUILT_BY| job_fuzz_yml_fuzz
    mod_scripts_docker -->|BUILT_BY| job_benchmark_yml_benchmark
    mod_scripts_docker -->|PACKAGED_BY| art_crates_etl_replicator_Dockerfile
    mod_scripts_docker -->|PACKAGED_BY| art_scripts_docker_docker_compose_multigres_yaml
    mod_scripts_docker -->|PACKAGED_BY| art_scripts_docker_docker_compose_yaml
    mod_scripts_network_tests -->|BUILT_BY| job_ci_yml_clippy
    mod_scripts_network_tests -->|BUILT_BY| job_ci_yml_hostname_connections
    mod_scripts_network_tests -->|PACKAGED_BY| art_scripts_network_tests_Dockerfile
    mod_site -->|BUILT_BY| job_docs_yml_build
    art_crates_etl_replicator_Dockerfile -->|BUILT_BY| job_ci_yml_clippy
    art_crates_etl_replicator_Dockerfile -->|DEPLOYED_BY| job_prepare_release_yml_prepare
    art_crates_etl_replicator_Dockerfile -->|DEPLOYED_BY| job_release_yml_tag
    art_scripts_docker_docker_compose_multigres_yaml -->|BUILT_BY| job_benchmark_yml_benchmark
    art_scripts_docker_docker_compose_yaml -->|BUILT_BY| job_benchmark_yml_benchmark
    art_scripts_network_tests_Dockerfile -->|BUILT_BY| job_ci_yml_clippy
    art_scripts_network_tests_Dockerfile -->|BUILT_BY| job_ci_yml_hostname_connections
```

- `ci-metrics.yml#sync` (ci_job) --[DEPLOYS_TO]--> `ci-metrics` (environment)
- `docs.yml#build` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `docs.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `crates/etl` (code_module) --[BUILT_BY]--> `benchmark.yml#plan` (ci_job)
- `crates/etl` (code_module) --[BUILT_BY]--> `ci.yml#clippy` (ci_job)
- `crates/etl` (code_module) --[DEPLOYED_BY]--> `prepare-release.yml#prepare` (ci_job)
- `crates/etl` (code_module) --[DEPLOYED_BY]--> `release.yml#tag` (ci_job)
- `crates/etl` (code_module) --[PACKAGED_BY]--> `crates/etl-replicator/Dockerfile` (container)
- `crates/etl` (code_module) --[PACKAGED_BY]--> `scripts/docker/docker-compose-multigres.yaml` (container)
- `crates/etl` (code_module) --[PACKAGED_BY]--> `scripts/docker/docker-compose.yaml` (container)
- `crates/etl-benchmarks` (code_module) --[BUILT_BY]--> `benchmark.yml#plan` (ci_job)
- `crates/etl-replicator` (code_module) --[BUILT_BY]--> `ci.yml#clippy` (ci_job)
- `crates/etl-replicator` (code_module) --[DEPLOYED_BY]--> `prepare-release.yml#prepare` (ci_job)
- `crates/etl-replicator` (code_module) --[DEPLOYED_BY]--> `release.yml#tag` (ci_job)
- `crates/etl-replicator` (code_module) --[PACKAGED_BY]--> `crates/etl-replicator/Dockerfile` (container)
- `fuzz` (code_module) --[BUILT_BY]--> `ci.yml#clippy` (ci_job)
- `fuzz` (code_module) --[BUILT_BY]--> `ci.yml#fuzz-corpus` (ci_job)
- `fuzz` (code_module) --[BUILT_BY]--> `fuzz.yml#fuzz` (ci_job)
- `scripts/docker` (code_module) --[BUILT_BY]--> `benchmark.yml#benchmark` (ci_job)
- `scripts/docker` (code_module) --[PACKAGED_BY]--> `crates/etl-replicator/Dockerfile` (container)
- `scripts/docker` (code_module) --[PACKAGED_BY]--> `scripts/docker/docker-compose-multigres.yaml` (container)
- `scripts/docker` (code_module) --[PACKAGED_BY]--> `scripts/docker/docker-compose.yaml` (container)
- `scripts/network-tests` (code_module) --[BUILT_BY]--> `ci.yml#clippy` (ci_job)
- `scripts/network-tests` (code_module) --[BUILT_BY]--> `ci.yml#hostname-connections` (ci_job)
- `scripts/network-tests` (code_module) --[PACKAGED_BY]--> `scripts/network-tests/Dockerfile` (container)
- `site` (code_module) --[BUILT_BY]--> `docs.yml#build` (ci_job)
- `crates/etl-replicator/Dockerfile` (container) --[BUILT_BY]--> `ci.yml#clippy` (ci_job)
- `crates/etl-replicator/Dockerfile` (container) --[DEPLOYED_BY]--> `prepare-release.yml#prepare` (ci_job)
- `crates/etl-replicator/Dockerfile` (container) --[DEPLOYED_BY]--> `release.yml#tag` (ci_job)
- `scripts/docker/docker-compose-multigres.yaml` (container) --[BUILT_BY]--> `benchmark.yml#benchmark` (ci_job)
- `scripts/docker/docker-compose.yaml` (container) --[BUILT_BY]--> `benchmark.yml#benchmark` (ci_job)
- `scripts/network-tests/Dockerfile` (container) --[BUILT_BY]--> `ci.yml#clippy` (ci_job)
- `scripts/network-tests/Dockerfile` (container) --[BUILT_BY]--> `ci.yml#hostname-connections` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — supabase/etl
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["supabase/etl (17 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (10 workflows · 26 jobs)"]
    direction TB
    subgraph sg_wf_0_Benchmark["Benchmark (2 jobs)"]
      direction TB
      wf_0_Benchmark(["Trigger: Benchmark"]):::atlasWorkflow
      job_0_plan["plan"]:::atlasJob
      job_0_benchmark["benchmark"]:::atlasJob
      wf_0_Benchmark --> job_0_plan
      job_0_plan --> job_0_benchmark
    end
    pipeline_root --> wf_0_Benchmark
    subgraph sg_wf_3_CI["CI (13 jobs)"]
      direction TB
      wf_3_CI(["Trigger: CI"]):::atlasWorkflow
      job_3_format["format"]:::atlasJob
      job_3_clippy["clippy"]:::atlasJob
      job_3_tls["tls"]:::atlasJob
      wf_3_CI --> job_3_format
      wf_3_CI --> job_3_clippy
      wf_3_CI --> job_3_tls
    end
    pipeline_root --> wf_3_CI
    subgraph sg_wf_6_Docs["Docs (2 jobs)"]
      direction TB
      wf_6_Docs(["Trigger: Docs"]):::atlasWorkflow
      job_6_build["build"]:::atlasJob
      job_6_deploy["deploy"]:::atlasJob
      wf_6_Docs --> job_6_build
      job_6_build --> job_6_deploy
    end
    pipeline_root --> wf_6_Docs
    subgraph sg_wf_11_Property_tests["Property tests (2 jobs)"]
      direction TB
      wf_11_Property_tests(["Trigger: Property tests"]):::atlasWorkflow
      job_11_test_build["test-build"]:::atlasJob
      job_11_test["test"]:::atlasJob
      wf_11_Property_tests --> job_11_test_build
      job_11_test_build --> job_11_test
    end
    pipeline_root --> wf_11_Property_tests
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (4 workflows · 11 jobs)"]
    direction TB
    subgraph sg_wf_12_Publish_image["Publish image (3 jobs)"]
      direction TB
      wf_12_Publish_image(["Trigger: Publish image"]):::atlasWorkflow
      job_12_route["route"]:::atlasJob
      job_12_image["image"]:::atlasJob
      job_12_release["release"]:::atlasJob
      wf_12_Publish_image --> job_12_route
      job_12_route --> job_12_image
      job_12_route --> job_12_release
    end
    pipeline_root --> wf_12_Publish_image
    subgraph sg_wf_13_Release["Release (3 jobs)"]
      direction TB
      wf_13_Release(["Trigger: Release"]):::atlasWorkflow
      job_13_tag["tag"]:::atlasJob
      job_13_image["image"]:::atlasJob
      job_13_release["release"]:::atlasJob
      wf_13_Release --> job_13_tag
      job_13_tag --> job_13_image
      job_13_tag --> job_13_release
      job_13_image --> job_13_release
    end
    pipeline_root --> wf_13_Release
    subgraph sg_wf_14_Publish_image__reusable_["Publish image (reusable) (4 jobs)"]
      direction TB
      wf_14_Publish_image__reusable_(["Trigger: Publish image (reusable)"]):::atlasWorkflow
      job_14_prepare["prepare"]:::atlasJob
      wf_14_Publish_image__reusable_ --> job_14_prepare
    end
    pipeline_root --> wf_14_Publish_image__reusable_
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    wf_4_CodeQL["CodeQL (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_4_CodeQL
    wf_5_Dependency_audit["Dependency audit (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_5_Dependency_audit
  end
  subgraph sg_grp_3_CI___Verification["CI & Verification (1 workflows · 1 jobs)"]
    direction TB
    wf_15_Tests__reusable_["Tests (reusable) (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_15_Tests__reusable_
  end
  wf_more["+7 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
