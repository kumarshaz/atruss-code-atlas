---
title: Architecture — PostHog/posthog-rs
description: Arc42 and Pipeline report for PostHog/posthog-rs
---

# Repository Architecture Analysis: PostHog/posthog-rs

## Metadata
- **SHA**: `c97b8c592baec45ee930957c26ac1ad69292ed29`
- **Primary Ecosystem**: Rust

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 250
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 257
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Axum / Actix / Rocket
- **import_edges**: 0 entry(ies)
- **loc**: 120050
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 96449
- **test_file_count**: 78

# Architecture: PostHog/posthog-rs

## Context
- **Repository**: `PostHog/posthog-rs`
- **SHA**: `c97b8c592baec45ee930957c26ac1ad69292ed29`
- **Ecosystem**: Rust
- **Framework**: Axum / Actix / Rocket

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — PostHog/posthog-rs
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["PostHog/posthog-rs (250 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (168)"]
      direction TB
      dir_0_src["src (168)"]:::atlasCategory
      sub_0_0_mcp["mcp (71)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_mcp
      sub_0_1_client["client (64)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_client
      sub_0_2__module_root_["(module root) (17)"]:::atlasWorkflow
      dir_0_src --> sub_0_2__module_root_
      sub_0_more["+2 more submodules (16)"]:::atlasMore
      dir_0_src --> sub_0_more
    end
    repo_root --> dir_0_src
    dir_1_tests["tests (60)"]:::atlasCategory
    repo_root --> dir_1_tests
    dir_2_examples["examples (11)"]:::atlasCategory
    repo_root --> dir_2_examples
    subgraph sg_dir_3_crates["crates (10)"]
      direction TB
      dir_3_crates["crates (10)"]:::atlasCategory
      sub_3_0_posthog_rs_ffi["posthog-rs-ffi (8)"]:::atlasWorkflow
      dir_3_crates --> sub_3_0_posthog_rs_ffi
      sub_3_1_posthog_rs["posthog-rs (2)"]:::atlasWorkflow
      dir_3_crates --> sub_3_1_posthog_rs
    end
    repo_root --> dir_3_crates
    dir_4_compliance["compliance (1)"]:::atlasCategory
    repo_root --> dir_4_compliance
```

## Component Details

Showing top 60 representative components out of 250 across 5 module group(s):

- **Module `src`** (168 components — module: 168)
- **Module `tests`** (60 components — module: 60)
- **Module `examples`** (11 components — module: 11)
- **Module `crates`** (10 components — module: 10)
- **Module `compliance`** (1 components — module: 1)

- **advanced_config** (`examples/advanced_config.rs`): module
- **analytics** (`src/mcp/analytics.rs`): module
- **arguments** (`src/mcp/contract/arguments.rs`): module
- **async_client** (`src/client/async_client.rs`): module
- **async_emails** (`src/emails/async_emails.rs`): module
- **autocapture** (`src/laravel/autocapture.rs`): module
- **batch_tests** (`src/emails/batch_tests.rs`): module
- **binary** (`src/mcp/privacy/binary.rs`): module
- **blocking** (`src/client/blocking.rs`): module
- **blocking_emails** (`src/emails/blocking_emails.rs`): module
- **build** (`crates/posthog-rs-ffi/build.rs`): module
- **call_tool** (`src/mcp/server/call_tool.rs`): module
- **capture** (`src/client/capture.rs`): module
- **capture_event** (`src/capture_event.rs`): module
- **capture_event_stateful_tests** (`src/capture_event_stateful_tests.rs`): module
- **cards** (`src/mcp/privacy/pii/cards.rs`): module
- **catalog** (`src/mcp/tools/catalog.rs`): module
- **client** (`src/mcp/session/client.rs`): module
- **client_capabilities** (`src/mcp/capture/client_capabilities.rs`): module
- **commands** (`src/laravel/commands.rs`): module
- **common** (`src/client/common.rs`): module
- **compression** (`src/compression.rs`): module
- **config** (`src/client/stateful/config.rs`): module
- **connection** (`src/mcp/session/connection.rs`): module
- **consent** (`src/client/stateful/consent.rs`): module
- **constants** (`src/constants.rs`): module
- **context** (`src/laravel/context.rs`): module
- **context** (`src/mcp/capture/context.rs`): module
- **conversation** (`src/mcp/session/conversation.rs`): module
- **cookie** (`src/laravel/cookie.rs`): module
- **custom_http_clients** (`examples/custom_http_clients.rs`): module
- **delivery** (`src/mcp/capture/delivery.rs`): module
- **drain_lifecycle_tests** (`src/client/stateful/drain_lifecycle_tests.rs`): module
- **embedded** (`src/mcp/privacy/urls/embedded.rs`): module
- **endpoints** (`src/endpoints.rs`): module
- **error** (`src/emails/error.rs`): module
- **error** (`src/error.rs`): module
- **error_tracking** (`examples/error_tracking.rs`): module
- **error_tracking** (`src/error_tracking.rs`): module
- **evaluate_flags** (`examples/evaluate_flags.rs`): module
- **event** (`src/event.rs`): module
- **event_size** (`src/mcp/bounds/event_size.rs`): module
- **event_store** (`src/client/event_store.rs`): module
- **event_store_tests** (`src/client/event_store_tests.rs`): module
- **events** (`src/mcp/contract/events.rs`): module
- **failure** (`src/mcp/capture/failure.rs`): module
- **feature_flag_evaluations** (`src/feature_flag_evaluations.rs`): module
- **feature_flags** (`examples/feature_flags.rs`): module
- **feature_flags** (`src/feature_flags.rs`): module
- **features** (`src/laravel/features.rs`): module
- **feedback** (`src/mcp/feedback.rs`): module
- **ffi** (`crates/posthog-rs-ffi/tests/ffi.rs`): module
- **fields** (`src/mcp/privacy/urls/fields.rs`): module
- **finish** (`src/mcp/call/finish.rs`): module
- **flag_bootstrap** (`src/client/stateful/flag_bootstrap.rs`): module
- **flag_bootstrap_tests** (`src/client/stateful/flag_bootstrap_tests.rs`): module
- **flag_listener_tests** (`src/client/stateful/flag_listener_tests.rs`): module
- **flag_listeners** (`src/client/stateful/flag_listeners.rs`): module
- **flag_reads** (`src/client/stateful/flag_reads.rs`): module
- **flag_reads_tests** (`src/client/stateful/flag_reads_tests.rs`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.11/100)
- **Technical Debt Score**: 39.89
- **Estimated Remediation Effort**: 102.47h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 97.42 | 0.15 | dependencies=561, outdated=0, vulnerable=29, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=9, operational_antipatterns=26, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=51, secrets=9, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

### Workspace Packages
- **posthog** (`.`, rust, cargo)
- **sdk-adapter** (`compliance/adapter`, rust, cargo) -> internal deps: `posthog`
- **posthog-rs** (`crates/posthog-rs`, rust, cargo) -> internal deps: `posthog`
- **posthog-rs-ffi** (`crates/posthog-rs-ffi`, rust, cargo) -> internal deps: `posthog`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 561 | **Vulnerabilities**: 51 | **Secrets**: 9

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5r9g-j7jj-hw6c`** `futures-util` `0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g7w-8wpp-frhj`** `rustls` `0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c8m5-c952-6cm4`** `rustls` `0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fg7r-2g4j-5cgr`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fg7r-2g4j-5cgr`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h2v8-394m-p7vv`** `rustls` `0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rr8g-9fpq-6wmg`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rr8g-9fpq-6wmg`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w44r-93j7-qv28`** `rustls` `0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xwfj-jgwm-7wp5`** `tracing-subscriber` `0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xwfj-jgwm-7wp5`** `tracing-subscriber` `0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2020-0062`** `futures-util` `0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2020-0159`** `chrono` `0.4.19` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2020-0159`** `chrono` `0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2021-0072`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2021-0072`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2021-0124`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2021-0124`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2021-0141`** `dotenv` `0.15.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2021-0141`** `dotenv` `0.15.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2023-0005`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2023-0005`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2024-0336`** `rustls` `0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2025-0023`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2025-0023`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2025-0055`** `tracing-subscriber` `0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2025-0055`** `tracing-subscriber` `0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0338`** `quinn-proto` `0.11.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0339`** `quinn-proto` `0.11.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0340`** `quinn-proto` `0.11.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0341`** `quinn-proto` `0.11.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0342`** `quinn-proto` `0.11.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0346`** `rustls` `0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0349`** `rustls` `0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0386`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0386`** `tokio` `1` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-002`** at `src/mcp/capture/input_required.rs:335` (`"Use ghp_***REDACTED*** ?",`)
- **[CRITICAL] `ATRUSS-SEC-003`** at `src/mcp/capture/input_required.rs:655` (`let key = "sk-p***REDACTED***";`)
- **[CRITICAL] `ATRUSS-SEC-003`** at `src/mcp/capture/input_required.rs:685` (`let glued = format!("{}/sk-p***REDACTED***", "v".repeat(240));`)
- **[CRITICAL] `ATRUSS-SEC-002`** at `src/mcp/capture/outgoing.rs:254` (`"last_error": "github said 401 for ghp_***REDACTED***",`)
- **[CRITICAL] `ATRUSS-SEC-002`** at `src/mcp/privacy/secrets.rs:218` (`let text = "key ghp_***REDACTED*** and Zx9-Qw7_Lm3.Rt8+Yp2!Kd5 here";`)
- **[CRITICAL] `ATRUSS-SEC-002`** at `src/mcp/privacy/secrets.rs:229` (`"github said 401 for ghp_***REDACTED***",`)
- **[CRITICAL] `ATRUSS-SEC-001`** at `src/mcp/privacy/secrets.rs:233` (`("key AKIA***REDACTED***", "key [redacted]"),`)
- **[CRITICAL] `ATRUSS-SEC-003`** at `src/mcp/privacy/secrets.rs:246` (`("key=sk-a***REDACTED***", "[redacted]"),`)
- **[CRITICAL] `ATRUSS-SEC-002`** at `src/mcp/privacy/secrets.rs:265` (`r#"{"message":""ghp_***REDACTED***"}"#,`)

### Inventory Sample
- `axum` `0.8` (cargo, `compliance/adapter/Cargo.toml`)
- `backtrace` `0.3.74` (cargo, `Cargo.toml`)
- `base64` `0.23` (cargo, `Cargo.toml`)
- `brotli` `9.0` (cargo, `Cargo.toml`)
- `bytes` `1` (cargo, `Cargo.toml`)
- `chrono` `0.4` (cargo, `compliance/adapter/Cargo.toml`)
- `chrono` `0.4.19` (cargo, `Cargo.toml`)
- `chrono` `0.4.35` (cargo, `crates/posthog-rs-ffi/Cargo.toml`)
- `derive_builder` `0.20.2` (cargo, `Cargo.toml`)
- `findshlibs` `0.10` (cargo, `Cargo.toml`)
- `flate2` `1.0` (cargo, `Cargo.toml`)
- `fs2` `0.4.3` (cargo, `Cargo.toml`)
- `futures-util` `0.3` (cargo, `Cargo.toml`)
- `http` `1` (cargo, `Cargo.toml`)
- `jpeg-encoder` `0.6.1` (cargo, `Cargo.toml`)
- `laravel-rust` `0.1.4` (cargo, `Cargo.toml`)
- `opentelemetry` `0.33` (cargo, `Cargo.toml`)
- `os_info` `3.14` (cargo, `Cargo.toml`)
- `posthog` `*` (cargo, `compliance/adapter/Cargo.toml`)
- `posthog` `1.22.0` (cargo, `crates/posthog-rs-ffi/Cargo.toml`)
- `posthog` `1.22.0` (cargo, `crates/posthog-rs/Cargo.toml`)
- `regex` `1.10` (cargo, `Cargo.toml`)
- `reqwest` `0.13.2` (cargo, `Cargo.toml`)
- `rmcp` `3.7` (cargo, `Cargo.toml`)
- `serde` `1` (cargo, `compliance/adapter/Cargo.toml`)
- `serde` `1.0.125` (cargo, `Cargo.toml`)
- `serde` `1.0.125` (cargo, `crates/posthog-rs-ffi/Cargo.toml`)
- `serde_json` `1` (cargo, `compliance/adapter/Cargo.toml`)
- `serde_json` `1.0.64` (cargo, `Cargo.toml`)
- `serde_json` `1.0.64` (cargo, `crates/posthog-rs-ffi/Cargo.toml`)
- ... (+531 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_compliance["compliance"]:::atlasCategory
        mod_compliance_adapter["compliance/adapter"]:::atlasCategory
        mod_crates_posthog_rs["crates/posthog-rs"]:::atlasCategory
        mod_crates_posthog_rs_ffi["crates/posthog-rs-ffi"]:::atlasCategory
        mod_posthog["posthog"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_compliance_Dockerfile["compliance/Dockerfile"]:::atlasWorkflow
        art_compliance_docker_compose_yml["compliance/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yaml_ffi["ci.yaml#ffi"]:::atlasJob
        job_ci_yaml_ffi_release_version["ci.yaml#ffi-release-version"]:::atlasJob
        job_ffi_build_yml_build["ffi-build.yml#build"]:::atlasJob
        job_ffi_build_yml_build_linux["ffi-build.yml#build-linux"]:::atlasJob
        job_generate_references_yml_generate_references["generate-references.yml#generate-references"]:::atlasJob
        job_release_yml_ffi_publish["release.yml#ffi-publish"]:::atlasJob
        job_release_yml_release["release.yml#release"]:::atlasJob
        job_sdk_compliance_tests_yml_test_rust_sdk["sdk-compliance-tests.yml#test-rust-sdk"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_Release["Release"]:::atlasTarget
    end
    job_generate_references_yml_generate_references -->|DEPLOYS_TO| env_Release
    job_release_yml_release -->|DEPLOYS_TO| env_Release
    mod_compliance -->|BUILT_BY| job_sdk_compliance_tests_yml_test_rust_sdk
    mod_compliance -->|PACKAGED_BY| art_compliance_Dockerfile
    mod_compliance -->|PACKAGED_BY| art_compliance_docker_compose_yml
    mod_compliance_adapter -->|PACKAGED_BY| art_compliance_Dockerfile
    mod_compliance_adapter -->|PACKAGED_BY| art_compliance_docker_compose_yml
    mod_crates_posthog_rs -->|DEPLOYED_BY| job_ci_yaml_ffi_release_version
    mod_crates_posthog_rs -->|DEPLOYED_BY| job_release_yml_ffi_publish
    mod_crates_posthog_rs -->|DEPLOYED_BY| job_release_yml_release
    mod_crates_posthog_rs_ffi -->|BUILT_BY| job_ci_yaml_ffi
    mod_crates_posthog_rs_ffi -->|BUILT_BY| job_ffi_build_yml_build
    mod_crates_posthog_rs_ffi -->|BUILT_BY| job_ffi_build_yml_build_linux
    mod_crates_posthog_rs_ffi -->|DEPLOYED_BY| job_ci_yaml_ffi_release_version
    mod_crates_posthog_rs_ffi -->|DEPLOYED_BY| job_release_yml_ffi_publish
    mod_crates_posthog_rs_ffi -->|DEPLOYED_BY| job_release_yml_release
    mod_posthog -->|BUILT_BY| job_ffi_build_yml_build
    mod_posthog -->|BUILT_BY| job_ffi_build_yml_build_linux
    mod_posthog -->|BUILT_BY| job_sdk_compliance_tests_yml_test_rust_sdk
    art_compliance_Dockerfile -->|BUILT_BY| job_sdk_compliance_tests_yml_test_rust_sdk
```

- `generate-references.yml#generate-references` (ci_job) --[DEPLOYS_TO]--> `Release` (environment)
- `release.yml#release` (ci_job) --[DEPLOYS_TO]--> `Release` (environment)
- `compliance` (code_module) --[BUILT_BY]--> `sdk-compliance-tests.yml#test-rust-sdk` (ci_job)
- `compliance` (code_module) --[PACKAGED_BY]--> `compliance/Dockerfile` (container)
- `compliance` (code_module) --[PACKAGED_BY]--> `compliance/docker-compose.yml` (container)
- `compliance/adapter` (code_module) --[PACKAGED_BY]--> `compliance/Dockerfile` (container)
- `compliance/adapter` (code_module) --[PACKAGED_BY]--> `compliance/docker-compose.yml` (container)
- `crates/posthog-rs` (code_module) --[DEPLOYED_BY]--> `ci.yaml#ffi-release-version` (ci_job)
- `crates/posthog-rs` (code_module) --[DEPLOYED_BY]--> `release.yml#ffi-publish` (ci_job)
- `crates/posthog-rs` (code_module) --[DEPLOYED_BY]--> `release.yml#release` (ci_job)
- `crates/posthog-rs-ffi` (code_module) --[BUILT_BY]--> `ci.yaml#ffi` (ci_job)
- `crates/posthog-rs-ffi` (code_module) --[BUILT_BY]--> `ffi-build.yml#build` (ci_job)
- `crates/posthog-rs-ffi` (code_module) --[BUILT_BY]--> `ffi-build.yml#build-linux` (ci_job)
- `crates/posthog-rs-ffi` (code_module) --[DEPLOYED_BY]--> `ci.yaml#ffi-release-version` (ci_job)
- `crates/posthog-rs-ffi` (code_module) --[DEPLOYED_BY]--> `release.yml#ffi-publish` (ci_job)
- `crates/posthog-rs-ffi` (code_module) --[DEPLOYED_BY]--> `release.yml#release` (ci_job)
- `posthog` (code_module) --[BUILT_BY]--> `ffi-build.yml#build` (ci_job)
- `posthog` (code_module) --[BUILT_BY]--> `ffi-build.yml#build-linux` (ci_job)
- `posthog` (code_module) --[BUILT_BY]--> `sdk-compliance-tests.yml#test-rust-sdk` (ci_job)
- `compliance/Dockerfile` (container) --[BUILT_BY]--> `sdk-compliance-tests.yml#test-rust-sdk` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — PostHog/posthog-rs
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["PostHog/posthog-rs (9 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_3_Generate_references["Generate references (1 jobs)"]
      direction TB
      wf_3_Generate_references(["Trigger: Generate references"]):::atlasWorkflow
      job_3_generate_references["generate-references"]:::atlasJob
      wf_3_Generate_references --> job_3_generate_references
    end
    pipeline_root --> wf_3_Generate_references
    subgraph sg_wf_4_PostHog_Upgrade["PostHog Upgrade (1 jobs)"]
      direction TB
      wf_4_PostHog_Upgrade(["Trigger: PostHog Upgrade"]):::atlasWorkflow
      job_4_posthog_upgrade["posthog-upgrade"]:::atlasJob
      wf_4_PostHog_Upgrade --> job_4_posthog_upgrade
    end
    pipeline_root --> wf_4_PostHog_Upgrade
    subgraph sg_wf_7_SDK_Compliance_Tests["SDK Compliance Tests (1 jobs)"]
      direction TB
      wf_7_SDK_Compliance_Tests(["Trigger: SDK Compliance Tests"]):::atlasWorkflow
      job_7_test_rust_sdk["test-rust-sdk"]:::atlasJob
      wf_7_SDK_Compliance_Tests --> job_7_test_rust_sdk
    end
    pipeline_root --> wf_7_SDK_Compliance_Tests
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (2 workflows · 12 jobs)"]
    direction TB
    subgraph sg_wf_0_CI["CI (10 jobs)"]
      direction TB
      wf_0_CI(["Trigger: CI"]):::atlasWorkflow
      job_0_fmt["fmt"]:::atlasJob
      job_0_clippy["clippy"]:::atlasJob
      job_0_public_api["public-api"]:::atlasJob
      wf_0_CI --> job_0_fmt
      wf_0_CI --> job_0_clippy
      wf_0_CI --> job_0_public_api
    end
    pipeline_root --> wf_0_CI
    subgraph sg_wf_2_Build_C_bindings["Build C bindings (2 jobs)"]
      direction TB
      wf_2_Build_C_bindings(["Trigger: Build C bindings"]):::atlasWorkflow
      job_2_build_linux["build-linux"]:::atlasJob
      job_2_build["build"]:::atlasJob
      wf_2_Build_C_bindings --> job_2_build_linux
      wf_2_Build_C_bindings --> job_2_build
    end
    pipeline_root --> wf_2_Build_C_bindings
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (2 workflows · 8 jobs)"]
    direction TB
    subgraph sg_wf_5_Release_failure_notification["Release failure notification (1 jobs)"]
      direction TB
      wf_5_Release_failure_notification(["Trigger: Release failure notification"]):::atlasWorkflow
      job_5_notify_failed["notify-failed"]:::atlasJob
      wf_5_Release_failure_notification --> job_5_notify_failed
    end
    pipeline_root --> wf_5_Release_failure_notification
    subgraph sg_wf_6_Release["Release (7 jobs)"]
      direction TB
      wf_6_Release(["Trigger: Release"]):::atlasWorkflow
      job_6_check_changesets["check-changesets"]:::atlasJob
      job_6_notify_approval_needed["notify-approval-needed"]:::atlasJob
      job_6_preserve_slack_thread["preserve-slack-thread"]:::atlasJob
      wf_6_Release --> job_6_check_changesets
      job_6_check_changesets --> job_6_notify_approval_needed
      job_6_notify_approval_needed --> job_6_preserve_slack_thread
    end
    pipeline_root --> wf_6_Release
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_CodeQL_Advanced["CodeQL Advanced (1 jobs)"]
      direction TB
      wf_1_CodeQL_Advanced(["Trigger: CodeQL Advanced"]):::atlasWorkflow
      job_1_analyze["analyze"]:::atlasJob
      wf_1_CodeQL_Advanced --> job_1_analyze
    end
    pipeline_root --> wf_1_CodeQL_Advanced
    subgraph sg_wf_8_Handle_stale_issues_and_PRs["Handle stale issues and PRs (1 jobs)"]
      direction TB
      wf_8_Handle_stale_issues_and_PRs(["Trigger: Handle stale issues and PRs"]):::atlasWorkflow
      job_8_stale["stale"]:::atlasJob
      wf_8_Handle_stale_issues_and_PRs --> job_8_stale
    end
    pipeline_root --> wf_8_Handle_stale_issues_and_PRs
  end
```
