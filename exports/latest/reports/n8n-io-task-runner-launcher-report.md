---
title: Architecture — n8n-io/task-runner-launcher
description: Arc42 and Pipeline report for n8n-io/task-runner-launcher
---

# Repository Architecture Analysis: n8n-io/task-runner-launcher

## Metadata
- **SHA**: `09775ca06f25267a643ae86eee9dd8c309a377d1`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 30
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 30
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 6464
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 5436
- **test_file_count**: 14

# Architecture: n8n-io/task-runner-launcher

## Context
- **Repository**: `n8n-io/task-runner-launcher`
- **SHA**: `09775ca06f25267a643ae86eee9dd8c309a377d1`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — n8n-io/task-runner-launcher
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["n8n-io/task-runner-launcher (30 components)"]):::atlasRoot
    subgraph sg_dir_0_internal["internal (29)"]
      direction TB
      dir_0_internal["internal (29)"]:::atlasCategory
      sub_0_0_http["http (8)"]:::atlasWorkflow
      dir_0_internal --> sub_0_0_http
      sub_0_1_config["config (6)"]:::atlasWorkflow
      dir_0_internal --> sub_0_1_config
      sub_0_2_logs["logs (4)"]:::atlasWorkflow
      dir_0_internal --> sub_0_2_logs
      sub_0_more["+6 more submodules (11)"]:::atlasMore
      dir_0_internal --> sub_0_more
    end
    repo_root --> dir_0_internal
    dir_1_cmd["cmd (1)"]:::atlasCategory
    repo_root --> dir_1_cmd
```

## Component Details
- **main** (`cmd/launcher/main.go`): module
- **launch** (`internal/commands/launch.go`): module
- **launch_test** (`internal/commands/launch_test.go`): module
- **config** (`internal/config/config.go`): module
- **config_test** (`internal/config/config_test.go`): module
- **lookuper** (`internal/config/lookuper.go`): module
- **lookuper_test** (`internal/config/lookuper_test.go`): module
- **validate_url** (`internal/config/validate_url.go`): module
- **validate_url_test** (`internal/config/validate_url_test.go`): module
- **env** (`internal/env/env.go`): module
- **env_test** (`internal/env/env_test.go`): module
- **sentry** (`internal/errorreporting/sentry.go`): module
- **sentry_test** (`internal/errorreporting/sentry_test.go`): module
- **errs** (`internal/errs/errs.go`): module
- **check_until_broker_ready** (`internal/http/check_until_broker_ready.go`): module
- **check_until_broker_ready_test** (`internal/http/check_until_broker_ready_test.go`): module
- **fetch_grant_token** (`internal/http/fetch_grant_token.go`): module
- **fetch_grant_token_test** (`internal/http/fetch_grant_token_test.go`): module
- **healthcheck_server** (`internal/http/healthcheck_server.go`): module
- **healthcheck_server_test** (`internal/http/healthcheck_server_test.go`): module
- **manage_runner_health** (`internal/http/manage_runner_health.go`): module
- **manage_runner_health_test** (`internal/http/manage_runner_health_test.go`): module
- **logger** (`internal/logs/logger.go`): module
- **logger_test** (`internal/logs/logger_test.go`): module
- **runner_writers** (`internal/logs/runner_writers.go`): module
- **runner_writers_test** (`internal/logs/runner_writers_test.go`): module
- **retry** (`internal/retry/retry.go`): module
- **retry_test** (`internal/retry/retry_test.go`): module
- **handshake** (`internal/ws/handshake.go`): module
- **handshake_test** (`internal/ws/handshake_test.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (79.55/100)
- **Technical Debt Score**: 20.45
- **Estimated Remediation Effort**: 14.11h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 80.00 | 0.15 | dependencies=10, outdated=0, vulnerable=1, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `C` | 71.00 | 0.15 | workflows=3, operational_antipatterns=4, parallel_branches=False |
| Security | `F` | 57.00 | 0.20 | vulnerabilities=1, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 10 | **Vulnerabilities**: 1 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GO-2026-6278`** `github.com/gorilla/websocket` `1.5.3` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/getsentry/sentry-go` `0.35.2` (golang, `go.mod`)
- `github.com/gorilla/websocket` `1.5.3` (golang, `go.mod`)
- `github.com/sethvargo/go-envconfig` `1.1.0` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.8.4` (golang, `go.mod`)
- `github.com/davecgh/go-spew` `1.1.1` (golang, `go.mod`)
- `github.com/kr/text` `0.2.0` (golang, `go.mod`)
- `github.com/pmezard/go-difflib` `1.0.0` (golang, `go.mod`)
- `golang.org/x/sys` `0.49.0` (golang, `go.mod`)
- `golang.org/x/text` `0.43.0` (golang, `go.mod`)
- `gopkg.in/yaml.v3` `3.0.1` (golang, `go.mod`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_9c2df0f4_be1d_4aa6_a15e_e3a5a2e0965c["9c2df0f4-be1d-4aa6-a15e-e3a5a2e0965c"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_coverage_out["coverage.out"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_checks_yml_checks["checks.yml#checks"]:::atlasJob
        job_notify_pr_status_yml_notify["notify-pr-status.yml#notify"]:::atlasJob
        job_release_yml_releases_matrix["release.yml#releases-matrix"]:::atlasJob
    end
    mod_9c2df0f4_be1d_4aa6_a15e_e3a5a2e0965c -->|BUILT_BY| job_checks_yml_checks
    mod_9c2df0f4_be1d_4aa6_a15e_e3a5a2e0965c -->|BUILT_BY| job_notify_pr_status_yml_notify
    mod_9c2df0f4_be1d_4aa6_a15e_e3a5a2e0965c -->|DEPLOYED_BY| job_release_yml_releases_matrix
    mod_9c2df0f4_be1d_4aa6_a15e_e3a5a2e0965c -->|PACKAGED_BY| art_coverage_out
```

- `9c2df0f4-be1d-4aa6-a15e-e3a5a2e0965c` (code_module) --[BUILT_BY]--> `checks.yml#checks` (ci_job)
- `9c2df0f4-be1d-4aa6-a15e-e3a5a2e0965c` (code_module) --[BUILT_BY]--> `notify-pr-status.yml#notify` (ci_job)
- `9c2df0f4-be1d-4aa6-a15e-e3a5a2e0965c` (code_module) --[DEPLOYED_BY]--> `release.yml#releases-matrix` (ci_job)
- `9c2df0f4-be1d-4aa6-a15e-e3a5a2e0965c` (code_module) --[PACKAGED_BY]--> `coverage.out` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — n8n-io/task-runner-launcher
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["n8n-io/task-runner-launcher"]):::atlasRoot
  subgraph checks_yml_0["checks.yml"]
    direction TB
    0_checks["checks"]:::atlasJob
  end
  pipeline_root --> 0_checks
  subgraph Notify_PR_status_changed_1["Notify PR status changed"]
    direction TB
    1_notify["notify"]:::atlasJob
  end
  pipeline_root --> 1_notify
  subgraph release_yml_2["release.yml"]
    direction TB
    2_releases_matrix["releases-matrix"]:::atlasJob
  end
  pipeline_root --> 2_releases_matrix
```
