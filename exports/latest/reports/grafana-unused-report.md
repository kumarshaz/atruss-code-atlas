---
title: Architecture — grafana/unused
description: Arc42 and Pipeline report for grafana/unused
---

# Repository Architecture Analysis: grafana/unused

## Metadata
- **SHA**: `bc00d1ac2aa88ab2dd0d56099c04172e2d5786e0`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 50
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 50
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 4927
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 3869
- **test_file_count**: 16

# Architecture: grafana/unused

## Context
- **Repository**: `grafana/unused`
- **SHA**: `bc00d1ac2aa88ab2dd0d56099c04172e2d5786e0`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — grafana/unused
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["grafana/unused (50 components)"]):::atlasRoot
    subgraph sg_dir_0_cmd["cmd (23)"]
      direction TB
      dir_0_cmd["cmd (23)"]:::atlasCategory
      sub_0_0_unused["unused (11)"]:::atlasWorkflow
      dir_0_cmd --> sub_0_0_unused
      sub_0_1_internal["internal (7)"]:::atlasWorkflow
      dir_0_cmd --> sub_0_1_internal
      sub_0_2_unused_exporter["unused-exporter (5)"]:::atlasWorkflow
      dir_0_cmd --> sub_0_2_unused_exporter
    end
    repo_root --> dir_0_cmd
    dir_1__root_["(root) (7)"]:::atlasCategory
    repo_root --> dir_1__root_
    dir_2_unusedtest["unusedtest (6)"]:::atlasCategory
    repo_root --> dir_2_unusedtest
    dir_3_aws["aws (4)"]:::atlasCategory
    repo_root --> dir_3_aws
    dir_4_azure["azure (4)"]:::atlasCategory
    repo_root --> dir_4_azure
    dir_other_modules["+2 more modules (6)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details
- **disk** (`disk.go`): module
- **disks** (`disks.go`): module
- **disks_test** (`disks_test.go`): module
- **doc** (`doc.go`): module
- **meta** (`meta.go`): module
- **meta_test** (`meta_test.go`): module
- **provider** (`provider.go`): module
- **disk** (`aws/disk.go`): module
- **disk_test** (`aws/disk_test.go`): module
- **provider** (`aws/provider.go`): module
- **provider_test** (`aws/provider_test.go`): module
- **disk** (`azure/disk.go`): module
- **disk_test** (`azure/disk_test.go`): module
- **provider** (`azure/provider.go`): module
- **provider_test** (`azure/provider_test.go`): module
- **age** (`cmd/internal/age.go`): module
- **age_test** (`cmd/internal/age_test.go`): module
- **providers** (`cmd/internal/providers.go`): module
- **providers_fake** (`cmd/internal/providers_fake.go`): module
- **providers_test** (`cmd/internal/providers_test.go`): module
- **string_slice_flag** (`cmd/internal/string_slice_flag.go`): module
- **string_slice_flag_test** (`cmd/internal/string_slice_flag_test.go`): module
- **main** (`cmd/unused/main.go`): module
- **group_table** (`cmd/unused/internal/ui/group_table.go`): module
- **interactive** (`cmd/unused/internal/ui/interactive.go`): module
- **table** (`cmd/unused/internal/ui/table.go`): module
- **ui** (`cmd/unused/internal/ui/ui.go`): module
- **ui_test** (`cmd/unused/internal/ui/ui_test.go`): module
- **delete_view** (`cmd/unused/internal/ui/interactive/delete_view.go`): module
- **keys** (`cmd/unused/internal/ui/interactive/keys.go`): module
- **model** (`cmd/unused/internal/ui/interactive/model.go`): module
- **provider_list** (`cmd/unused/internal/ui/interactive/provider_list.go`): module
- **provider_view** (`cmd/unused/internal/ui/interactive/provider_view.go`): module
- **config** (`cmd/unused-exporter/config.go`): module
- **exporter** (`cmd/unused-exporter/exporter.go`): module
- **exporter_test** (`cmd/unused-exporter/exporter_test.go`): module
- **main** (`cmd/unused-exporter/main.go`): module
- **server** (`cmd/unused-exporter/server.go`): module
- **disk** (`fake/disk.go`): module
- **provider** (`fake/provider.go`): module
- **disk** (`gcp/disk.go`): module
- **disk_test** (`gcp/disk_test.go`): module
- **provider** (`gcp/provider.go`): module
- **provider_test** (`gcp/provider_test.go`): module
- **disk** (`unusedtest/disk.go`): module
- **disk_test** (`unusedtest/disk_test.go`): module
- **meta** (`unusedtest/meta.go`): module
- **meta_test** (`unusedtest/meta_test.go`): module
- **provider** (`unusedtest/provider.go`): module
- **provider_test** (`unusedtest/provider_test.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `B` (89.35/100)
- **Technical Debt Score**: 10.65
- **Estimated Remediation Effort**: 5.66h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=77, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `C` | 74.00 | 0.15 | workflows=2, operational_antipatterns=3, parallel_branches=False |
| Security | `A` | 100.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 77 | **Vulnerabilities**: 0 | **Secrets**: 0

### Inventory Sample
- `charm.land/bubbles/v2` `2.2.2` (golang, `go.mod`)
- `charm.land/bubbletea/v2` `2.3.0` (golang, `go.mod`)
- `charm.land/lipgloss/v2` `2.1.1` (golang, `go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/azidentity` `1.15.0` (golang, `go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/resourcemanager/compute/armcompute/v9` `9.0.1` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2` `1.49.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/config` `1.33.26` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.7` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/ec2` `1.352.0` (golang, `go.mod`)
- `github.com/aws/smithy-go` `1.28.13` (golang, `go.mod`)
- `github.com/evertras/bubble-table` `0.24.0` (golang, `go.mod`)
- `github.com/google/uuid` `1.6.0` (golang, `go.mod`)
- `github.com/prometheus/client_golang` `1.25.0` (golang, `go.mod`)
- `golang.org/x/sync` `0.25.0` (golang, `go.mod`)
- `google.golang.org/api` `0.317.0` (golang, `go.mod`)
- `cloud.google.com/go/auth` `0.24.1-0.20261001053825-dbc26066f70a` (golang, `go.mod`)
- `cloud.google.com/go/auth/oauth2adapt` `0.3.1` (golang, `go.mod`)
- `cloud.google.com/go/compute/metadata` `0.10.0` (golang, `go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/azcore` `1.24.0` (golang, `go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/internal` `1.13.0` (golang, `go.mod`)
- `github.com/AzureAD/microsoft-authentication-library-for-go` `1.10.1` (golang, `go.mod`)
- `github.com/atotto/clipboard` `0.1.4` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/feature/ec2/imds` `1.20.12` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/internal/configsources` `1.5.15` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/internal/endpoints/v2` `2.8.15` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/internal/v4a` `1.5.15` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/internal/accept-encoding` `1.13.27` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/internal/presigned-url` `1.14.15` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/signin` `1.14.3` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/sso` `1.39.8` (golang, `go.mod`)
- ... (+47 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_986b692d_2d77_4b0d_9f9d_a4b9bf4f3cc2["986b692d-2d77-4b0d-9f9d-a4b9bf4f3cc2"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile_exporter["Dockerfile.exporter"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_go_yml_build["go.yml#build"]:::atlasJob
        job_publish_yml_publish["publish.yml#publish"]:::atlasJob
    end
    mod_986b692d_2d77_4b0d_9f9d_a4b9bf4f3cc2 -->|BUILT_BY| job_go_yml_build
    mod_986b692d_2d77_4b0d_9f9d_a4b9bf4f3cc2 -->|DEPLOYED_BY| job_publish_yml_publish
    mod_986b692d_2d77_4b0d_9f9d_a4b9bf4f3cc2 -->|PACKAGED_BY| art_Dockerfile_exporter
    art_Dockerfile_exporter -->|BUILT_BY| job_publish_yml_publish
```

- `986b692d-2d77-4b0d-9f9d-a4b9bf4f3cc2` (code_module) --[BUILT_BY]--> `go.yml#build` (ci_job)
- `986b692d-2d77-4b0d-9f9d-a4b9bf4f3cc2` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish` (ci_job)
- `986b692d-2d77-4b0d-9f9d-a4b9bf4f3cc2` (code_module) --[PACKAGED_BY]--> `Dockerfile.exporter` (container)
- `Dockerfile.exporter` (container) --[BUILT_BY]--> `publish.yml#publish` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — grafana/unused
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["grafana/unused"]):::atlasRoot
  subgraph Go_0["Go"]
    direction TB
    0_build["build"]:::atlasJob
  end
  pipeline_root --> 0_build
  subgraph Publish_1["Publish"]
    direction TB
    1_publish["publish"]:::atlasJob
  end
  pipeline_root --> 1_publish
```
