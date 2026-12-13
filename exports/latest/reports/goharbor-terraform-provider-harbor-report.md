---
title: Architecture — goharbor/terraform-provider-harbor
description: Arc42 and Pipeline report for goharbor/terraform-provider-harbor
---

# Repository Architecture Analysis: goharbor/terraform-provider-harbor

## Metadata
- **SHA**: `68455b209ec955b7abae5445625fff7b74d788ca`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 103
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 103
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 11565
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 9959
- **test_file_count**: 34

# Architecture: goharbor/terraform-provider-harbor

## Context
- **Repository**: `goharbor/terraform-provider-harbor`
- **SHA**: `68455b209ec955b7abae5445625fff7b74d788ca`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — goharbor/terraform-provider-harbor
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["goharbor/terraform-provider-harbor (103 components)"]):::atlasRoot
    dir_0_provider["provider (60)"]:::atlasCategory
    repo_root --> dir_0_provider
    dir_1_client["client (22)"]:::atlasCategory
    repo_root --> dir_1_client
    dir_2_models["models (20)"]:::atlasCategory
    repo_root --> dir_2_models
    dir_3__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_3__root_
```

## Component Details

Showing top 60 representative components out of 103 across 4 module group(s):

- **Module `provider`** (60 components — module: 60)
- **Module `client`** (22 components — module: 22)
- **Module `models`** (20 components — module: 20)
- **Module `(root)`** (1 components — module: 1)

- **client** (`client/client.go`): module
- **client_test** (`client/client_test.go`): module
- **config** (`client/config.go`): module
- **config** (`models/config.go`): module
- **data_groups** (`provider/data_groups.go`): module
- **data_project** (`provider/data_project.go`): module
- **data_project_member_groups** (`provider/data_project_member_groups.go`): module
- **data_project_member_users** (`provider/data_project_member_users.go`): module
- **data_project_test** (`provider/data_project_test.go`): module
- **data_projects** (`provider/data_projects.go`): module
- **data_projects_test** (`provider/data_projects_test.go`): module
- **data_registry** (`provider/data_registry.go`): module
- **data_registry_test** (`provider/data_registry_test.go`): module
- **data_robot_accounts** (`provider/data_robot_accounts.go`): module
- **data_users** (`provider/data_users.go`): module
- **group** (`client/group.go`): module
- **group** (`models/group.go`): module
- **group_test** (`client/group_test.go`): module
- **headers** (`models/headers.go`): module
- **immutable_tag_rule** (`client/immutable_tag_rule.go`): module
- **immutable_tag_rule** (`models/immutable_tag_rule.go`): module
- **interogations** (`models/interogations.go`): module
- **labels** (`client/labels.go`): module
- **labels** (`models/labels.go`): module
- **main** (`main.go`): module
- **misc** (`client/misc.go`): module
- **misc_test** (`client/misc_test.go`): module
- **preheat_instance** (`client/preheat_instance.go`): module
- **preheat_instance** (`models/preheat_instance.go`): module
- **project** (`client/project.go`): module
- **project_members** (`client/project_members.go`): module
- **project_members** (`models/project_members.go`): module
- **project_repositories** (`client/project_repositories.go`): module
- **project_webhook** (`client/project_webhook.go`): module
- **project_webhooks** (`models/project_webhooks.go`): module
- **project_webhooks_test** (`models/project_webhooks_test.go`): module
- **projects** (`models/projects.go`): module
- **provider** (`provider/provider.go`): module
- **provider_test** (`provider/provider_test.go`): module
- **quota** (`models/quota.go`): module
- **random** (`provider/random.go`): module
- **random_test** (`provider/random_test.go`): module
- **registry** (`client/registry.go`): module
- **registry** (`models/registry.go`): module
- **registry_test** (`client/registry_test.go`): module
- **replication** (`client/replication.go`): module
- **replications** (`models/replications.go`): module
- **repositories** (`models/repositories.go`): module
- **resource_config_auth** (`provider/resource_config_auth.go`): module
- **resource_config_auth_test** (`provider/resource_config_auth_test.go`): module
- **resource_config_security** (`provider/resource_config_security.go`): module
- **resource_config_system** (`provider/resource_config_system.go`): module
- **resource_config_system_test** (`provider/resource_config_system_test.go`): module
- **resource_config_system_unit_test** (`provider/resource_config_system_unit_test.go`): module
- **resource_garbage_collection** (`provider/resource_garbage_collection.go`): module
- **resource_garbage_collection_test** (`provider/resource_garbage_collection_test.go`): module
- **resource_garbage_collection_unit_test** (`provider/resource_garbage_collection_unit_test.go`): module
- **resource_group** (`provider/resource_group.go`): module
- **resource_harbor_project_webhook** (`provider/resource_harbor_project_webhook.go`): module
- **resource_harbor_project_webhook_test** (`provider/resource_harbor_project_webhook_test.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (68.16/100)
- **Technical Debt Score**: 31.84
- **Estimated Remediation Effort**: 25.46h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 84.04 | 0.15 | dependencies=52, outdated=0, vulnerable=1, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `D` | 67.00 | 0.15 | workflows=4, operational_antipatterns=6, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=2, secrets=0, pipeline_security_findings=6 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 52 | **Vulnerabilities**: 2 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GO-2026-7051`** `golang.org/x/net` `0.63.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-7052`** `golang.org/x/net` `0.63.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/hashicorp/go-cty` `1.5.0` (golang, `go.mod`)
- `github.com/hashicorp/terraform-plugin-sdk/v2` `2.41.1` (golang, `go.mod`)
- `github.com/ProtonMail/go-crypto` `1.5.2` (golang, `go.mod`)
- `github.com/agext/levenshtein` `1.2.3` (golang, `go.mod`)
- `github.com/apparentlymart/go-textseg/v15` `15.0.0` (golang, `go.mod`)
- `github.com/apparentlymart/go-textseg/v17` `17.0.1` (golang, `go.mod`)
- `github.com/cloudflare/circl` `1.6.3` (golang, `go.mod`)
- `github.com/fatih/color` `1.19.0` (golang, `go.mod`)
- `github.com/golang/protobuf` `1.5.4` (golang, `go.mod`)
- `github.com/google/go-cmp` `0.7.0` (golang, `go.mod`)
- `github.com/hashicorp/errwrap` `1.1.0` (golang, `go.mod`)
- `github.com/hashicorp/go-checkpoint` `0.5.0` (golang, `go.mod`)
- `github.com/hashicorp/go-cleanhttp` `0.5.2` (golang, `go.mod`)
- `github.com/hashicorp/go-hclog` `1.6.3` (golang, `go.mod`)
- `github.com/hashicorp/go-multierror` `1.1.1` (golang, `go.mod`)
- `github.com/hashicorp/go-plugin` `1.8.0` (golang, `go.mod`)
- `github.com/hashicorp/go-retryablehttp` `0.7.8` (golang, `go.mod`)
- `github.com/hashicorp/go-uuid` `1.0.4` (golang, `go.mod`)
- `github.com/hashicorp/go-version` `1.9.0` (golang, `go.mod`)
- `github.com/hashicorp/hc-install` `0.10.0` (golang, `go.mod`)
- `github.com/hashicorp/hcl/v2` `2.25.0` (golang, `go.mod`)
- `github.com/hashicorp/logutils` `1.0.0` (golang, `go.mod`)
- `github.com/hashicorp/terraform-exec` `0.25.2` (golang, `go.mod`)
- `github.com/hashicorp/terraform-json` `0.28.0` (golang, `go.mod`)
- `github.com/hashicorp/terraform-plugin-go` `0.31.0` (golang, `go.mod`)
- `github.com/hashicorp/terraform-plugin-log` `0.11.0` (golang, `go.mod`)
- `github.com/hashicorp/terraform-registry-address` `0.5.1` (golang, `go.mod`)
- `github.com/hashicorp/terraform-svchost` `0.2.1` (golang, `go.mod`)
- `github.com/hashicorp/yamux` `0.1.2` (golang, `go.mod`)
- `github.com/mattn/go-colorable` `0.1.16` (golang, `go.mod`)
- ... (+22 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_5510b305_5f87_4c94_988d_3c48a1e0c24a["5510b305-5f87-4c94-988d-3c48a1e0c24a"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_codeql_yml_analyze["codeql.yml#analyze"]:::atlasJob
        job_release_yml_goreleaser["release.yml#goreleaser"]:::atlasJob
        job_scorecard_yml_analysis["scorecard.yml#analysis"]:::atlasJob
        job_test_yml_build["test.yml#build"]:::atlasJob
        job_test_yml_generate["test.yml#generate"]:::atlasJob
        job_test_yml_test["test.yml#test"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_azure["azure"]:::atlasTarget
        env_kubernetes["kubernetes"]:::atlasTarget
    end
    job_test_yml_test -->|DEPLOYS_TO| env_azure
    job_test_yml_test -->|DEPLOYS_TO| env_kubernetes
    mod_5510b305_5f87_4c94_988d_3c48a1e0c24a -->|BUILT_BY| job_codeql_yml_analyze
    mod_5510b305_5f87_4c94_988d_3c48a1e0c24a -->|BUILT_BY| job_scorecard_yml_analysis
    mod_5510b305_5f87_4c94_988d_3c48a1e0c24a -->|BUILT_BY| job_test_yml_build
    mod_5510b305_5f87_4c94_988d_3c48a1e0c24a -->|BUILT_BY| job_test_yml_generate
    mod_5510b305_5f87_4c94_988d_3c48a1e0c24a -->|DEPLOYED_BY| job_release_yml_goreleaser
    mod_5510b305_5f87_4c94_988d_3c48a1e0c24a -->|DEPLOYED_BY| job_test_yml_test
```

- `test.yml#test` (ci_job) --[DEPLOYS_TO]--> `azure` (environment)
- `test.yml#test` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `5510b305-5f87-4c94-988d-3c48a1e0c24a` (code_module) --[BUILT_BY]--> `codeql.yml#analyze` (ci_job)
- `5510b305-5f87-4c94-988d-3c48a1e0c24a` (code_module) --[BUILT_BY]--> `scorecard.yml#analysis` (ci_job)
- `5510b305-5f87-4c94-988d-3c48a1e0c24a` (code_module) --[BUILT_BY]--> `test.yml#build` (ci_job)
- `5510b305-5f87-4c94-988d-3c48a1e0c24a` (code_module) --[BUILT_BY]--> `test.yml#generate` (ci_job)
- `5510b305-5f87-4c94-988d-3c48a1e0c24a` (code_module) --[DEPLOYED_BY]--> `release.yml#goreleaser` (ci_job)
- `5510b305-5f87-4c94-988d-3c48a1e0c24a` (code_module) --[DEPLOYED_BY]--> `test.yml#test` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — goharbor/terraform-provider-harbor
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["goharbor/terraform-provider-harbor (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_CodeQL["CodeQL (1 jobs)"]
      direction TB
      wf_0_CodeQL(["Trigger: CodeQL"]):::atlasWorkflow
      job_0_analyze["analyze"]:::atlasJob
      wf_0_CodeQL --> job_0_analyze
    end
    pipeline_root --> wf_0_CodeQL
    subgraph sg_wf_2_Scorecard_supply_chain_security["Scorecard supply-chain security (1 jobs)"]
      direction TB
      wf_2_Scorecard_supply_chain_security(["Trigger: Scorecard supply-chain security"]):::atlasWorkflow
      job_2_analysis["analysis"]:::atlasJob
      wf_2_Scorecard_supply_chain_security --> job_2_analysis
    end
    pipeline_root --> wf_2_Scorecard_supply_chain_security
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (1 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_3_Tests["Tests (3 jobs)"]
      direction TB
      wf_3_Tests(["Trigger: Tests"]):::atlasWorkflow
      job_3_build["build"]:::atlasJob
      job_3_generate["generate"]:::atlasJob
      job_3_test["test"]:::atlasJob
      wf_3_Tests --> job_3_build
      wf_3_Tests --> job_3_generate
      job_3_build --> job_3_test
    end
    pipeline_root --> wf_3_Tests
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_1_release["release (1 jobs)"]
      direction TB
      wf_1_release(["Trigger: release"]):::atlasWorkflow
      job_1_goreleaser["goreleaser"]:::atlasJob
      wf_1_release --> job_1_goreleaser
    end
    pipeline_root --> wf_1_release
  end
```
