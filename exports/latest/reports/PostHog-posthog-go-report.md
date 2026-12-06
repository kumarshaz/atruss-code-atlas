---
title: Architecture — PostHog/posthog-go
description: Arc42 and Pipeline report for PostHog/posthog-go
---

# Repository Architecture Analysis: PostHog/posthog-go

## Metadata
- **SHA**: `e2b22ed2570020462fb13d36a296cae3db4a1425`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 247
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 247
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 86839
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 72290
- **test_file_count**: 137

# Architecture: PostHog/posthog-go

## Context
- **Repository**: `PostHog/posthog-go`
- **SHA**: `e2b22ed2570020462fb13d36a296cae3db4a1425`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — PostHog/posthog-go
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["PostHog/posthog-go (247 components)"]):::atlasRoot
    dir_0__root_["(root) (143)"]:::atlasCategory
    repo_root --> dir_0__root_
    subgraph sg_dir_1_posthogmcp["posthogmcp (24)"]
      direction TB
      dir_1_posthogmcp["posthogmcp (24)"]:::atlasCategory
      sub_1_0__module_root_["(module root) (23)"]:::atlasWorkflow
      dir_1_posthogmcp --> sub_1_0__module_root_
      sub_1_1_testdata["testdata (1)"]:::atlasWorkflow
      dir_1_posthogmcp --> sub_1_1_testdata
    end
    repo_root --> dir_1_posthogmcp
    dir_2_ai["ai (16)"]:::atlasCategory
    repo_root --> dir_2_ai
    dir_3_posthogmcpsdk["posthogmcpsdk (16)"]:::atlasCategory
    repo_root --> dir_3_posthogmcpsdk
    subgraph sg_dir_4_otel["otel (14)"]
      direction TB
      dir_4_otel["otel (14)"]:::atlasCategory
      sub_4_0__module_root_["(module root) (13)"]:::atlasWorkflow
      dir_4_otel --> sub_4_0__module_root_
      sub_4_1_example["example (1)"]:::atlasWorkflow
      dir_4_otel --> sub_4_1_example
    end
    repo_root --> dir_4_otel
    dir_other_modules["+7 more modules (34)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 247 across 12 module group(s):

- **Module `(root)`** (143 components — module: 143)
- **Module `posthogmcp`** (24 components — module: 24)
- **Module `ai`** (16 components — module: 16)
- **Module `posthogmcpsdk`** (16 components — module: 16)
- **Module `otel`** (14 components — module: 14)
- **Module `posthogmcpgo`** (14 components — module: 14)
- **Module `examples`** (7 components — module: 7)
- **Module `extras`** (5 components — module: 5)
- **Module `internal`** (3 components — module: 3)
- **Module `sdk_compliance_adapter`** (3 components — module: 3)
- **Module `cmd`** (1 components — module: 1)
- **Module `testdata`** (1 components — module: 1)

- **alias** (`alias.go`): module
- **alias_test** (`alias_test.go`): module
- **analytics** (`posthogmcp/analytics.go`): module
- **analytics_test** (`posthogmcp/analytics_test.go`): module
- **arguments** (`posthogmcpgo/arguments.go`): module
- **arguments** (`posthogmcpsdk/arguments.go`): module
- **async_test** (`async_test.go`): module
- **backoff** (`backoff.go`): module
- **backoff_test** (`backoff_test.go`): module
- **batching_test** (`batching_test.go`): module
- **before_send_test** (`before_send_test.go`): module
- **benchmark_test** (`benchmark_test.go`): module
- **calls** (`posthogmcpgo/calls.go`): module
- **calls_test** (`posthogmcpgo/calls_test.go`): module
- **capture** (`capture.go`): module
- **capture** (`examples/capture.go`): module
- **capture_ai_test** (`capture_ai_test.go`): module
- **capture_errors** (`capture_errors.go`): module
- **capture_errors_test** (`capture_errors_test.go`): module
- **capture_event** (`capture_event.go`): module
- **capture_event_test** (`capture_event_test.go`): module
- **capture_integration_test** (`capture_integration_test.go`): module
- **capture_lane** (`capture_lane.go`): module
- **capture_local_eval_test** (`capture_local_eval_test.go`): module
- **capture_send** (`capture_send.go`): module
- **capture_send_test** (`capture_send_test.go`): module
- **capture_test** (`capture_test.go`): module
- **client** (`ai/evaluations/client.go`): module
- **client_conversation_test** (`posthogmcpgo/client_conversation_test.go`): module
- **client_conversation_test** (`posthogmcpsdk/client_conversation_test.go`): module
- **compression_test** (`compression_test.go`): module
- **concurrency_test** (`concurrency_test.go`): module
- **config** (`config.go`): module
- **config** (`otel/config.go`): module
- **config_test** (`config_test.go`): module
- **constants** (`posthogmcp/constants.go`): module
- **context_span_processor** (`otel/context_span_processor.go`): module
- **context_span_processor_test** (`otel/context_span_processor_test.go`): module
- **contextmarshaler** (`testdata/contextmarshaler/contextmarshaler.go`): module
- **conversation_test** (`posthogmcpsdk/conversation_test.go`): module
- **datasets** (`ai/evaluations/datasets.go`): module
- **declarations** (`ai/evaluations/declarations.go`): module
- **disable** (`disable.go`): module
- **disable_test** (`disable_test.go`): module
- **disabled** (`posthogmcpsdk/disabled.go`): module
- **doc** (`otel/doc.go`): module
- **doc** (`posthogmcp/doc.go`): module
- **doc** (`posthogmcpgo/doc.go`): module
- **doc** (`posthogmcpsdk/doc.go`): module
- **docker-compose** (`sdk_compliance_adapter/docker-compose.yml`): module
- **docs_integration_test** (`ai/evaluations/docs_integration_test.go`): module
- **emails** (`emails.go`): module
- **emails_attachments** (`emails_attachments.go`): module
- **emails_attachments_test** (`emails_attachments_test.go`): module
- **emails_batch** (`emails_batch.go`): module
- **emails_batch_test** (`emails_batch_test.go`): module
- **emails_error** (`emails_error.go`): module
- **emails_fakes_test** (`emails_fakes_test.go`): module
- **emails_scheduled_test** (`emails_scheduled_test.go`): module
- **emails_test** (`emails_test.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (64.51/100)
- **Technical Debt Score**: 35.49
- **Estimated Remediation Effort**: 65.37h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 90.73 | 0.15 | dependencies=124, outdated=0, vulnerable=23, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 36.00 | 0.15 | workflows=11, operational_antipatterns=22, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=36, secrets=4, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 124 | **Vulnerabilities**: 36 | **Secrets**: 4

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-259r-337f-4rfw`** `github.com/klauspost/compress` `1.17.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `launch-editor` `2.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `launch-editor` `2.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pqg4-j6r4-53mv`** `shell-quote` `1.10.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7gw-24fr-5p69`** `go.opentelemetry.io/otel/sdk` `1.46.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7gw-24fr-5p69`** `go.opentelemetry.io/otel/trace` `1.46.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r825-w8mm-5pxw`** `launch-editor` `2.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5024`** `golang.org/x/sys` `0.21.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5024`** `golang.org/x/sys` `0.41.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5024`** `golang.org/x/sys` `0.41.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5841`** `github.com/klauspost/compress` `1.17.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5970`** `golang.org/x/text` `0.21.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5970`** `golang.org/x/text` `0.21.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5970`** `golang.org/x/text` `0.21.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6603`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6610`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6611`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6612`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6617`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6629`** `golang.org/x/text` `0.21.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6629`** `golang.org/x/text` `0.21.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6629`** `golang.org/x/text` `0.21.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6860`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6865`** `github.com/klauspost/compress` `1.17.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6865`** `github.com/klauspost/compress` `1.18.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6865`** `github.com/klauspost/compress` `1.18.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6865`** `github.com/klauspost/compress` `1.18.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6866`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6888`** `github.com/andybalholm/brotli` `1.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6888`** `github.com/andybalholm/brotli` `1.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6888`** `github.com/andybalholm/brotli` `1.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6888`** `github.com/andybalholm/brotli` `1.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6911`** `github.com/mark3labs/mcp-go` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6974`** `go.opentelemetry.io/otel/sdk` `1.46.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6974`** `go.opentelemetry.io/otel/trace` `1.46.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6975`** `go.opentelemetry.io/otel` `1.46.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `posthogmcp/analytics_test.go:364` (`token := "phc_***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthogmcp/sanitize_test.go:16` (`token := "phc_***REDACTED***"`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `posthogmcp/secrets_test.go:41` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `posthogmcp/secrets_test.go:42` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `github.com/andybalholm/brotli` `1.1.1` (golang, `go.mod`)
- `github.com/goccy/go-json` `0.10.6` (golang, `go.mod`)
- `github.com/google/go-cmp` `0.7.0` (golang, `go.mod`)
- `github.com/google/uuid` `1.6.0` (golang, `go.mod`)
- `github.com/google/uuid` `1.6.0` (golang, `posthogmcpgo/go.mod`)
- `github.com/google/uuid` `1.6.0` (golang, `posthogmcpsdk/go.mod`)
- `github.com/hashicorp/golang-lru/v2` `2.0.7` (golang, `go.mod`)
- `github.com/joho/godotenv` `1.5.1` (golang, `go.mod`)
- `github.com/klauspost/compress` `1.17.11` (golang, `go.mod`)
- `github.com/mark3labs/mcp-go` `0.58.0` (golang, `posthogmcpgo/go.mod`)
- `github.com/modelcontextprotocol/go-sdk` `1.6.1` (golang, `posthogmcpgo/go.mod`)
- `github.com/modelcontextprotocol/go-sdk` `1.6.1` (golang, `posthogmcpsdk/go.mod`)
- `github.com/orian/flakyhttp` `0.1.1` (golang, `go.mod`)
- `github.com/posthog/posthog-go/posthogmcpsdk/v2` `2.0.0` (golang, `posthogmcpgo/go.mod`)
- `github.com/posthog/posthog-go/v2` `2.14.0` (golang, `otel/go.mod`)
- `github.com/posthog/posthog-go/v2` `2.14.0` (golang, `posthogmcpgo/go.mod`)
- `github.com/posthog/posthog-go/v2` `2.14.0` (golang, `posthogmcpsdk/go.mod`)
- `github.com/stretchr/testify` `1.11.1` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.11.1` (golang, `posthogmcpgo/go.mod`)
- `github.com/stretchr/testify` `1.11.1` (golang, `posthogmcpsdk/go.mod`)
- `github.com/urfave/cli` `1.22.17` (golang, `go.mod`)
- `go.opentelemetry.io/otel` `1.46.0` (golang, `otel/go.mod`)
- `go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp` `1.46.0` (golang, `otel/go.mod`)
- `go.opentelemetry.io/otel/sdk` `1.46.0` (golang, `otel/go.mod`)
- `go.opentelemetry.io/otel/trace` `1.46.0` (golang, `otel/go.mod`)
- `go.opentelemetry.io/proto/otlp` `1.11.0` (golang, `otel/go.mod`)
- `golang.org/x/sys` `0.21.0` (golang, `go.mod`)
- `golang.org/x/text` `0.21.0` (golang, `go.mod`)
- `google.golang.org/protobuf` `1.36.12` (golang, `otel/go.mod`)
- `@changesets/cli` `3.0.3` (npm, `package.json`)
- ... (+94 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_c25033c9_24d6_4352_80bb_c45ac2740ba1["c25033c9-24d6-4352-80bb-c45ac2740ba1"]:::atlasCategory
        mod_otel["otel"]:::atlasCategory
        mod_posthogmcpgo["posthogmcpgo"]:::atlasCategory
        mod_posthogmcpsdk["posthogmcpsdk"]:::atlasCategory
        mod_sdk_compliance_adapter["sdk_compliance_adapter"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_sdk_compliance_adapter_Dockerfile["sdk_compliance_adapter/Dockerfile"]:::atlasWorkflow
        art_sdk_compliance_adapter_docker_compose_yml["sdk_compliance_adapter/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_fmt_yml_mcp_go_fmt_tidy["fmt.yml#mcp-go-fmt-tidy"]:::atlasJob
        job_fmt_yml_mcp_go_sdk_fmt_tidy["fmt.yml#mcp-go-sdk-fmt-tidy"]:::atlasJob
        job_fmt_yml_otel_fmt_tidy["fmt.yml#otel-fmt-tidy"]:::atlasJob
        job_release_yml_release["release.yml#release"]:::atlasJob
        job_sdk_compliance_yml_compliance["sdk-compliance.yml#compliance"]:::atlasJob
        job_unit_tests_yml_mcp_go["unit-tests.yml#mcp-go"]:::atlasJob
        job_unit_tests_yml_mcp_go_sdk["unit-tests.yml#mcp-go-sdk"]:::atlasJob
        job_unit_tests_yml_otel_bridge["unit-tests.yml#otel-bridge"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_Release["Release"]:::atlasTarget
    end
    job_release_yml_release -->|DEPLOYS_TO| env_Release
    mod_c25033c9_24d6_4352_80bb_c45ac2740ba1 -->|BUILT_BY| job_sdk_compliance_yml_compliance
    mod_otel -->|BUILT_BY| job_fmt_yml_otel_fmt_tidy
    mod_otel -->|BUILT_BY| job_unit_tests_yml_otel_bridge
    mod_otel -->|DEPLOYED_BY| job_release_yml_release
    mod_posthogmcpgo -->|BUILT_BY| job_fmt_yml_mcp_go_fmt_tidy
    mod_posthogmcpgo -->|BUILT_BY| job_unit_tests_yml_mcp_go
    mod_posthogmcpgo -->|DEPLOYED_BY| job_release_yml_release
    mod_posthogmcpsdk -->|BUILT_BY| job_fmt_yml_mcp_go_sdk_fmt_tidy
    mod_posthogmcpsdk -->|BUILT_BY| job_unit_tests_yml_mcp_go_sdk
    mod_posthogmcpsdk -->|DEPLOYED_BY| job_release_yml_release
    mod_sdk_compliance_adapter -->|BUILT_BY| job_sdk_compliance_yml_compliance
    mod_sdk_compliance_adapter -->|PACKAGED_BY| art_sdk_compliance_adapter_Dockerfile
    mod_sdk_compliance_adapter -->|PACKAGED_BY| art_sdk_compliance_adapter_docker_compose_yml
    art_sdk_compliance_adapter_Dockerfile -->|BUILT_BY| job_sdk_compliance_yml_compliance
    art_sdk_compliance_adapter_docker_compose_yml -->|BUILT_BY| job_sdk_compliance_yml_compliance
```

- `release.yml#release` (ci_job) --[DEPLOYS_TO]--> `Release` (environment)
- `c25033c9-24d6-4352-80bb-c45ac2740ba1` (code_module) --[BUILT_BY]--> `sdk-compliance.yml#compliance` (ci_job)
- `otel` (code_module) --[BUILT_BY]--> `fmt.yml#otel-fmt-tidy` (ci_job)
- `otel` (code_module) --[BUILT_BY]--> `unit-tests.yml#otel-bridge` (ci_job)
- `otel` (code_module) --[DEPLOYED_BY]--> `release.yml#release` (ci_job)
- `posthogmcpgo` (code_module) --[BUILT_BY]--> `fmt.yml#mcp-go-fmt-tidy` (ci_job)
- `posthogmcpgo` (code_module) --[BUILT_BY]--> `unit-tests.yml#mcp-go` (ci_job)
- `posthogmcpgo` (code_module) --[DEPLOYED_BY]--> `release.yml#release` (ci_job)
- `posthogmcpsdk` (code_module) --[BUILT_BY]--> `fmt.yml#mcp-go-sdk-fmt-tidy` (ci_job)
- `posthogmcpsdk` (code_module) --[BUILT_BY]--> `unit-tests.yml#mcp-go-sdk` (ci_job)
- `posthogmcpsdk` (code_module) --[DEPLOYED_BY]--> `release.yml#release` (ci_job)
- `sdk_compliance_adapter` (code_module) --[BUILT_BY]--> `sdk-compliance.yml#compliance` (ci_job)
- `sdk_compliance_adapter` (code_module) --[PACKAGED_BY]--> `sdk_compliance_adapter/Dockerfile` (container)
- `sdk_compliance_adapter` (code_module) --[PACKAGED_BY]--> `sdk_compliance_adapter/docker-compose.yml` (container)
- `sdk_compliance_adapter/Dockerfile` (container) --[BUILT_BY]--> `sdk-compliance.yml#compliance` (ci_job)
- `sdk_compliance_adapter/docker-compose.yml` (container) --[BUILT_BY]--> `sdk-compliance.yml#compliance` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — PostHog/posthog-go
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["PostHog/posthog-go (11 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (5 workflows · 16 jobs)"]
    direction TB
    subgraph sg_wf_0_Call_Feature_Flags_Project_Workflow["Call Feature Flags Project Workflow (1 jobs)"]
      direction TB
      wf_0_Call_Feature_Flags_Project_Workflow(["Trigger: Call Feature Flags Project Workflow"]):::atlasWorkflow
      job_0_call_flags_project["call-flags-project"]:::atlasJob
      wf_0_Call_Feature_Flags_Project_Workflow --> job_0_call_flags_project
    end
    pipeline_root --> wf_0_Call_Feature_Flags_Project_Workflow
    subgraph sg_wf_2_Check_Formatting["Check Formatting (5 jobs)"]
      direction TB
      wf_2_Check_Formatting(["Trigger: Check Formatting"]):::atlasWorkflow
      job_2_fmt["fmt"]:::atlasJob
      job_2_mod_tidy["mod-tidy"]:::atlasJob
      job_2_otel_fmt_tidy["otel-fmt-tidy"]:::atlasJob
      wf_2_Check_Formatting --> job_2_fmt
      wf_2_Check_Formatting --> job_2_mod_tidy
      wf_2_Check_Formatting --> job_2_otel_fmt_tidy
    end
    pipeline_root --> wf_2_Check_Formatting
    subgraph sg_wf_4_Lint_PR["Lint PR (1 jobs)"]
      direction TB
      wf_4_Lint_PR(["Trigger: Lint PR"]):::atlasWorkflow
      job_4_lint_pr["lint-pr"]:::atlasJob
      wf_4_Lint_PR --> job_4_lint_pr
    end
    pipeline_root --> wf_4_Lint_PR
    subgraph sg_wf_10_Unit_Tests["Unit Tests (8 jobs)"]
      direction TB
      wf_10_Unit_Tests(["Trigger: Unit Tests"]):::atlasWorkflow
      job_10_build["build"]:::atlasJob
      job_10_otel_bridge["otel-bridge"]:::atlasJob
      job_10_mcp_go_sdk["mcp-go-sdk"]:::atlasJob
      wf_10_Unit_Tests --> job_10_build
      wf_10_Unit_Tests --> job_10_otel_bridge
      wf_10_Unit_Tests --> job_10_mcp_go_sdk
    end
    pipeline_root --> wf_10_Unit_Tests
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_6_Release_failure_notification["Release failure notification (1 jobs)"]
      direction TB
      wf_6_Release_failure_notification(["Trigger: Release failure notification"]):::atlasWorkflow
      job_6_notify_failed["notify-failed"]:::atlasJob
      wf_6_Release_failure_notification --> job_6_notify_failed
    end
    pipeline_root --> wf_6_Release_failure_notification
    subgraph sg_wf_7_Release["Release (6 jobs)"]
      direction TB
      wf_7_Release(["Trigger: Release"]):::atlasWorkflow
      job_7_check_changesets["check-changesets"]:::atlasJob
      job_7_notify_approval_needed["notify-approval-needed"]:::atlasJob
      job_7_preserve_slack_thread["preserve-slack-thread"]:::atlasJob
      wf_7_Release --> job_7_check_changesets
      job_7_check_changesets --> job_7_notify_approval_needed
      job_7_notify_approval_needed --> job_7_preserve_slack_thread
    end
    pipeline_root --> wf_7_Release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_3_Generate_references["Generate references (1 jobs)"]
      direction TB
      wf_3_Generate_references(["Trigger: Generate references"]):::atlasWorkflow
      job_3_generate_references["generate-references"]:::atlasJob
      wf_3_Generate_references --> job_3_generate_references
    end
    pipeline_root --> wf_3_Generate_references
    subgraph sg_wf_5_PostHog_Upgrade["PostHog Upgrade (1 jobs)"]
      direction TB
      wf_5_PostHog_Upgrade(["Trigger: PostHog Upgrade"]):::atlasWorkflow
      job_5_posthog_upgrade["posthog-upgrade"]:::atlasJob
      wf_5_PostHog_Upgrade --> job_5_posthog_upgrade
    end
    pipeline_root --> wf_5_PostHog_Upgrade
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
    subgraph sg_wf_9_Handle_stale_issues_and_PRs["Handle stale issues and PRs (1 jobs)"]
      direction TB
      wf_9_Handle_stale_issues_and_PRs(["Trigger: Handle stale issues and PRs"]):::atlasWorkflow
      job_9_stale["stale"]:::atlasJob
      wf_9_Handle_stale_issues_and_PRs --> job_9_stale
    end
    pipeline_root --> wf_9_Handle_stale_issues_and_PRs
  end
  wf_more["+1 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
