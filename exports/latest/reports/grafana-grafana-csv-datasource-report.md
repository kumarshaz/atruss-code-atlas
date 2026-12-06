---
title: Architecture — grafana/grafana-csv-datasource
description: Arc42 and Pipeline report for grafana/grafana-csv-datasource
---

# Repository Architecture Analysis: grafana/grafana-csv-datasource

## Metadata
- **SHA**: `350568edd69a87dc69d1dad85ccf37ca82a8b8b9`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.05
- **avg_cyclomatic_complexity**: 1.73
- **component_count**: 11
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 10.26
- **file_complexities**: 15 entry(ies)
- **files_analyzed**: 26
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 47 entry(ies)
- **loc**: 2402
- **max_cognitive_complexity**: 9
- **max_cyclomatic_complexity**: 10
- **sloc**: 1982
- **test_file_count**: 5

# Architecture: grafana/grafana-csv-datasource

## Context
- **Repository**: `grafana/grafana-csv-datasource`
- **SHA**: `350568edd69a87dc69d1dad85ccf37ca82a8b8b9`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — grafana/grafana-csv-datasource
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    Magefile["Magefile : module"]:::atlasJob
    csv["csv : module"]:::atlasJob
    csv_test["csv_test : module"]:::atlasJob
    datasource["datasource : module"]:::atlasJob
    http_storage["http_storage : module"]:::atlasJob
    http_storage_test["http_storage_test : module"]:::atlasJob
    local_storage["local_storage : module"]:::atlasJob
    main["main : module"]:::atlasJob
    settings["settings : module"]:::atlasJob
    dsconfig_test["dsconfig_test : module"]:::atlasJob
    repo_root(["grafana/grafana-csv-datasource"]):::atlasRoot
    repo_root --> Magefile
    repo_root --> csv
    repo_root --> csv_test
    repo_root --> datasource
    repo_root --> dsconfig_test
    repo_root --> http_storage
    repo_root --> http_storage_test
    repo_root --> local_storage
    repo_root --> main
    repo_root --> settings
```

## Component Details
- **Magefile** (`Magefile.go`): module
- **csv** (`pkg/csv.go`): module
- **csv_test** (`pkg/csv_test.go`): module
- **datasource** (`pkg/datasource.go`): module
- **http_storage** (`pkg/http_storage.go`): module
- **http_storage_test** (`pkg/http_storage_test.go`): module
- **local_storage** (`pkg/local_storage.go`): module
- **main** (`pkg/main.go`): module
- **settings** (`pkg/settings.go`): module
- **settings** (`pkg/models/settings.go`): module
- **dsconfig_test** (`pkg/schema/dsconfig_test.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (65.87/100)
- **Technical Debt Score**: 34.13
- **Estimated Remediation Effort**: 54.08h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `B` | 84.61 | 0.20 | avg_cc=1.73, max_cc=10, duplication=10.26%, dead_code=0 |
| Dependency Health | `A` | 99.30 | 0.15 | dependencies=1707, outdated=0, vulnerable=24, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=1.05, max_cognitive=9, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 57.00 | 0.15 | workflows=5, operational_antipatterns=3, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=39, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1707 | **Vulnerabilities**: 39 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-337j-9hxr-rhxg`** `react-router` `6.30.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6jcc-5g8w-32mx`** `i18next` `23.16.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jcc-5g8w-32mx`** `i18next` `19.9.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jpm-p5cq-9q44`** `terser` `5.51.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7487-9gcw-9w8w`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7m2v-44vx-v55w`** `react-router` `6.30.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9g4r-f5gq-qjrr`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c4gv-fww2-jp3r`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `13.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `14.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `13.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `13.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `10.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `14.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `11.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cf2h-pxjq-68xw`** `minimatch` `11.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hrxw-jjj6-2g2j`** `dompurify` `3.4.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j7r2-xppq-m353`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6qr-m48x-3xhh`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mxfr-rg9v-vp3c`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pgmr-8h6h-x8vv`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qm7q-q8h9-jg8q`** `dompurify` `3.4.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `13.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `14.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `13.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `13.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `14.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-v36f-rjg3-3v46`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v674-7268-hvqh`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3gc-668g-rf8f`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wrjc-x8rr-h8h6`** `react-router` `6.30.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-x8j4-g9rr-8j87`** `react-router` `6.30.6` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/grafana/dsconfig/schema` `0.0.13` (golang, `go.mod`)
- `github.com/grafana/grafana-plugin-sdk-go` `0.299.0` (golang, `go.mod`)
- `@babel/core` `8.0.7` (npm, `package-lock.json`)
- `@babel/core` `8.0.7` (npm, `package.json`)
- `@changesets/cli` `3.0.3` (npm, `package-lock.json`)
- `@changesets/cli` `3.0.3` (npm, `package.json`)
- `@emotion/css` `11.13.5` (npm, `package-lock.json`)
- `@emotion/css` `11.13.5` (npm, `package.json`)
- `@grafana/data` `13.2.4` (npm, `package-lock.json`)
- `@grafana/data` `13.2.4` (npm, `package.json`)
- `@grafana/e2e-selectors` `13.2.4` (npm, `package-lock.json`)
- `@grafana/e2e-selectors` `13.2.4` (npm, `package.json`)
- `@grafana/eslint-config` `9.0.0` (npm, `package-lock.json`)
- `@grafana/eslint-config` `9.0.0` (npm, `package.json`)
- `@grafana/i18n` `13.2.4` (npm, `package-lock.json`)
- `@grafana/i18n` `13.2.4` (npm, `package.json`)
- `@grafana/plugin-e2e` `4.0.0` (npm, `package-lock.json`)
- `@grafana/plugin-e2e` `4.0.0` (npm, `package.json`)
- `@grafana/plugin-ui` `0.17.8` (npm, `package-lock.json`)
- `@grafana/plugin-ui` `0.17.8` (npm, `package.json`)
- `@grafana/runtime` `13.2.4` (npm, `package-lock.json`)
- `@grafana/runtime` `13.2.4` (npm, `package.json`)
- `@grafana/schema` `13.2.4` (npm, `package-lock.json`)
- `@grafana/schema` `13.2.4` (npm, `package.json`)
- `@grafana/sign-plugin` `4.0.0` (npm, `package-lock.json`)
- `@grafana/sign-plugin` `4.0.0` (npm, `package.json`)
- `@grafana/tsconfig` `2.2.0` (npm, `package-lock.json`)
- `@grafana/tsconfig` `2.2.0` (npm, `package.json`)
- `@grafana/ui` `13.2.4` (npm, `package-lock.json`)
- `@grafana/ui` `13.2.4` (npm, `package.json`)
- ... (+1677 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__config[".config"]:::atlasCategory
        mod_11fb6efc_9344_4b80_a9e7_20a9cddf3b13["11fb6efc-9344-4b80-a9e7-20a9cddf3b13"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__config_Dockerfile[".config/Dockerfile"]:::atlasWorkflow
        art__config_docker_compose_base_yaml[".config/docker-compose-base.yaml"]:::atlasWorkflow
        art_docker_compose_yaml["docker-compose.yaml"]:::atlasWorkflow
    end
    mod__config -->|PACKAGED_BY| art__config_Dockerfile
    mod__config -->|PACKAGED_BY| art__config_docker_compose_base_yaml
    mod__config -->|PACKAGED_BY| art_docker_compose_yaml
    mod_11fb6efc_9344_4b80_a9e7_20a9cddf3b13 -->|PACKAGED_BY| art__config_docker_compose_base_yaml
    mod_11fb6efc_9344_4b80_a9e7_20a9cddf3b13 -->|PACKAGED_BY| art_docker_compose_yaml
```

- `.config` (code_module) --[PACKAGED_BY]--> `.config/Dockerfile` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `.config/docker-compose-base.yaml` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `docker-compose.yaml` (container)
- `11fb6efc-9344-4b80-a9e7-20a9cddf3b13` (code_module) --[PACKAGED_BY]--> `.config/docker-compose-base.yaml` (container)
- `11fb6efc-9344-4b80-a9e7-20a9cddf3b13` (code_module) --[PACKAGED_BY]--> `docker-compose.yaml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — grafana/grafana-csv-datasource
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["grafana/grafana-csv-datasource (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_Add_issues___PRs_to_Grafana_Data_Source_Plugins_Squad_project["Add issues & PRs to Grafana Data Source Plugins Squad project (1 jobs)"]
      direction TB
      wf_0_Add_issues___PRs_to_Grafana_Data_Source_Plugins_Squad_project(["Trigger: Add issues & PRs to Grafana Data Source Plugins Squad project"]):::atlasWorkflow
      job_0_add_to_project["add-to-project"]:::atlasJob
      wf_0_Add_issues___PRs_to_Grafana_Data_Source_Plugins_Squad_project --> job_0_add_to_project
    end
    pipeline_root --> wf_0_Add_issues___PRs_to_Grafana_Data_Source_Plugins_Squad_project
    subgraph sg_wf_2_Plugins___CI["Plugins - CI (1 jobs)"]
      direction TB
      wf_2_Plugins___CI(["Trigger: Plugins - CI"]):::atlasWorkflow
      job_2_ci["ci"]:::atlasJob
      wf_2_Plugins___CI --> job_2_ci
    end
    pipeline_root --> wf_2_Plugins___CI
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Plugins___CD["Plugins - CD (1 jobs)"]
      direction TB
      wf_1_Plugins___CD(["Trigger: Plugins - CD"]):::atlasWorkflow
      job_1_cd["cd"]:::atlasJob
      wf_1_Plugins___CD --> job_1_cd
    end
    pipeline_root --> wf_1_Plugins___CD
    subgraph sg_wf_4_Create_Plugin_Update["Create Plugin Update (1 jobs)"]
      direction TB
      wf_4_Create_Plugin_Update(["Trigger: Create Plugin Update"]):::atlasWorkflow
      job_4_release["release"]:::atlasJob
      wf_4_Create_Plugin_Update --> job_4_release
    end
    pipeline_root --> wf_4_Create_Plugin_Update
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_3_Close_stale_issues_and_PRs["Close stale issues and PRs (1 jobs)"]
      direction TB
      wf_3_Close_stale_issues_and_PRs(["Trigger: Close stale issues and PRs"]):::atlasWorkflow
      job_3_stale["stale"]:::atlasJob
      wf_3_Close_stale_issues_and_PRs --> job_3_stale
    end
    pipeline_root --> wf_3_Close_stale_issues_and_PRs
  end
```
