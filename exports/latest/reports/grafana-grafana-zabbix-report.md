---
title: Architecture — grafana/grafana-zabbix
description: Arc42 and Pipeline report for grafana/grafana-zabbix
---

# Repository Architecture Analysis: grafana/grafana-zabbix

## Metadata
- **SHA**: `545248088f1d7fde12365cc63a47ab5cb43a47ae`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.09
- **avg_cyclomatic_complexity**: 1.77
- **component_count**: 80
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 1.47
- **file_complexities**: 15 entry(ies)
- **files_analyzed**: 95
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Unknown
- **import_edges**: 49 entry(ies)
- **loc**: 15541
- **max_cognitive_complexity**: 8
- **max_cyclomatic_complexity**: 9
- **sloc**: 12277
- **test_file_count**: 95

# Architecture: grafana/grafana-zabbix

## Context
- **Repository**: `grafana/grafana-zabbix`
- **SHA**: `545248088f1d7fde12365cc63a47ab5cb43a47ae`
- **Ecosystem**: Go
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — grafana/grafana-zabbix
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["grafana/grafana-zabbix (80 components)"]):::atlasRoot
    subgraph sg_dir_0_pkg["pkg (71)"]
      direction TB
      dir_0_pkg["pkg (71)"]:::atlasCategory
      sub_0_0_datasource["datasource (22)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_0_datasource
      sub_0_1_zabbix["zabbix (14)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_1_zabbix
      sub_0_2_zabbixapi["zabbixapi (12)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_2_zabbixapi
      sub_0_more["+9 more submodules (23)"]:::atlasMore
      dir_0_pkg --> sub_0_more
    end
    repo_root --> dir_0_pkg
    dir_1_devenv["devenv (8)"]:::atlasCategory
    repo_root --> dir_1_devenv
    dir_2__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_2__root_
```

## Component Details

Showing top 60 representative components out of 80 across 3 module group(s):

- **Module `pkg`** (71 components — module: 71)
- **Module `devenv`** (8 components — module: 8)
- **Module `(root)`** (1 components — module: 1)

- **Magefile** (`Magefile.go`): module
- **agg_functions** (`pkg/timeseries/agg_functions.go`): module
- **align** (`pkg/timeseries/align.go`): module
- **auth** (`pkg/datasource/auth.go`): module
- **auth_recovery_test** (`pkg/datasource/auth_recovery_test.go`): module
- **auth_test** (`pkg/datasource/auth_test.go`): module
- **cache** (`pkg/cache/cache.go`): module
- **cache** (`pkg/zabbix/cache.go`): module
- **cache_partition_test** (`pkg/zabbix/cache_partition_test.go`): module
- **context_auth_test** (`pkg/zabbixapi/context_auth_test.go`): module
- **datasource** (`pkg/datasource/datasource.go`): module
- **datasource_test** (`pkg/datasource/datasource_test.go`): module
- **datasources-apm** (`devenv/zabbix80-apm/datasources-apm.yaml`): module
- **docker-compose** (`devenv/zabbix50/docker-compose.yml`): module
- **docker-compose** (`devenv/zabbix60/docker-compose.yml`): module
- **docker-compose** (`devenv/zabbix70/docker-compose.yml`): module
- **docker-compose** (`devenv/zabbix72/docker-compose.yml`): module
- **docker-compose** (`devenv/zabbix74/docker-compose.yml`): module
- **docker-compose** (`devenv/zabbix80-apm/docker-compose.yml`): module
- **docker-compose** (`devenv/zabbix80/docker-compose.yml`): module
- **dsconfig_test** (`pkg/schema/dsconfig_test.go`): module
- **featureflags** (`pkg/featureflags/featureflags.go`): module
- **featureflags_test** (`pkg/featureflags/featureflags_test.go`): module
- **functions** (`pkg/datasource/functions.go`): module
- **functions_test** (`pkg/datasource/functions_test.go`): module
- **grpc_settings** (`pkg/grpc_settings.go`): module
- **grpc_settings_test** (`pkg/grpc_settings_test.go`): module
- **gtime** (`pkg/gtime/gtime.go`): module
- **guardrails** (`pkg/datasource/guardrails.go`): module
- **guardrails_test** (`pkg/datasource/guardrails_test.go`): module
- **handler_smoke_test** (`pkg/datasource/handler_smoke_test.go`): module
- **httpclient** (`pkg/httpclient/httpclient.go`): module
- **lastvalue_cache_test** (`pkg/zabbix/lastvalue_cache_test.go`): module
- **methods** (`pkg/zabbix/methods.go`): module
- **methods_test** (`pkg/zabbix/methods_test.go`): module
- **metrics** (`pkg/metrics/metrics.go`): module
- **migration** (`pkg/zabbixapi/migration.go`): module
- **models** (`pkg/datasource/models.go`): module
- **models** (`pkg/settings/models.go`): module
- **models** (`pkg/timeseries/models.go`): module
- **models** (`pkg/zabbix/models.go`): module
- **models_test** (`pkg/zabbix/models_test.go`): module
- **moving_average** (`pkg/timeseries/moving_average.go`): module
- **multimetric_test** (`pkg/datasource/multimetric_test.go`): module
- **perusertoken_test** (`pkg/zabbix/perusertoken_test.go`): module
- **plugin** (`pkg/plugin.go`): module
- **plugin_test** (`pkg/plugin_test.go`): module
- **resource_allowlist** (`pkg/datasource/resource_allowlist.go`): module
- **resource_allowlist_test** (`pkg/datasource/resource_allowlist_test.go`): module
- **resource_authz_test** (`pkg/datasource/resource_authz_test.go`): module
- **resource_handler** (`pkg/datasource/resource_handler.go`): module
- **resource_handler_test** (`pkg/datasource/resource_handler_test.go`): module
- **response_handler** (`pkg/datasource/response_handler.go`): module
- **response_handler_test** (`pkg/datasource/response_handler_test.go`): module
- **settings** (`pkg/settings/settings.go`): module
- **settings_test** (`pkg/settings/settings_test.go`): module
- **sort** (`pkg/timeseries/sort.go`): module
- **sparkline_test** (`pkg/datasource/sparkline_test.go`): module
- **testing** (`pkg/zabbix/testing.go`): module
- **testing** (`pkg/zabbixapi/testing.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (63.95/100)
- **Technical Debt Score**: 36.05
- **Estimated Remediation Effort**: 63.31h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 97.80 | 0.20 | avg_cc=1.77, max_cc=9, duplication=1.47%, dead_code=0 |
| Dependency Health | `A` | 98.91 | 0.15 | dependencies=1510, outdated=0, vulnerable=33, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=1.09, max_cognitive=8, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 27.00 | 0.15 | workflows=9, operational_antipatterns=8, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=45, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1510 | **Vulnerabilities**: 45 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2m3w-6mh6-8j3w`** `papaparse` `5.5.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-337j-9hxr-rhxg`** `react-router` `6.30.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pm8-86m8-9m6r`** `basic-ftp` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67xj-gfww-g738`** `postcss-selector-parser` `7.1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jcc-5g8w-32mx`** `i18next` `23.16.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jcc-5g8w-32mx`** `i18next` `25.10.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jcc-5g8w-32mx`** `i18next` `19.9.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jpm-p5cq-9q44`** `terser` `5.50.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7487-9gcw-9w8w`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7m2v-44vx-v55w`** `react-router` `6.30.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9g4r-f5gq-qjrr`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c4gv-fww2-jp3r`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `14.0.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `14.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `14.0.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `14.0.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `14.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `11.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `11.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cf2h-pxjq-68xw`** `minimatch` `11.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cf2h-pxjq-68xw`** `minimatch` `11.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqmv-qgp3-jx75`** `minimatch` `11.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hrxw-jjj6-2g2j`** `dompurify` `3.4.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j7r2-xppq-m353`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mxfr-rg9v-vp3c`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pgmr-8h6h-x8vv`** `websocket-driver` `0.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qm7q-q8h9-jg8q`** `dompurify` `3.4.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `14.0.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `14.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `14.0.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `14.0.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `14.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r4jh-29pc-gfqr`** `basic-ftp` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `github.com/bitly/go-simplejson` `0.5.1` (golang, `go.mod`)
- `github.com/dlclark/regexp2` `1.12.0` (golang, `go.mod`)
- `github.com/grafana/dsconfig/schema` `0.0.14` (golang, `go.mod`)
- `github.com/grafana/grafana-plugin-sdk-go` `0.302.0` (golang, `go.mod`)
- `github.com/open-feature/go-sdk` `1.20.0` (golang, `go.mod`)
- `github.com/open-feature/go-sdk-contrib/providers/ofrep` `0.1.7` (golang, `go.mod`)
- `github.com/patrickmn/go-cache` `2.1.0+incompatible` (golang, `go.mod`)
- `github.com/prometheus/client_golang` `1.25.0` (golang, `go.mod`)
- `github.com/prometheus/client_model` `0.6.3` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.12.1` (golang, `go.mod`)
- `golang.org/x/net` `0.64.0` (golang, `go.mod`)
- `golang.org/x/sync` `0.25.0` (golang, `go.mod`)
- `gotest.tools` `2.2.0+incompatible` (golang, `go.mod`)
- `k8s.io/kube-openapi` `0.0.0-20260821135717-be32def86098` (golang, `go.mod`)
- `@emotion/css` `11.13.5` (npm, `package-lock.json`)
- `@emotion/css` `11.13.5` (npm, `package.json`)
- `@grafana/data` `13.1.9` (npm, `package-lock.json`)
- `@grafana/data` `13.1.9` (npm, `package.json`)
- `@grafana/eslint-config` `9.0.0` (npm, `package-lock.json`)
- `@grafana/eslint-config` `9.0.0` (npm, `package.json`)
- `@grafana/plugin-compat` `0.5.0` (npm, `package-lock.json`)
- `@grafana/plugin-compat` `0.5.0` (npm, `package.json`)
- `@grafana/plugin-e2e` `4.0.0` (npm, `package-lock.json`)
- `@grafana/plugin-e2e` `4.0.0` (npm, `package.json`)
- `@grafana/plugin-ui` `0.17.3` (npm, `package-lock.json`)
- `@grafana/plugin-ui` `0.17.3` (npm, `package.json`)
- `@grafana/runtime` `13.1.9` (npm, `package-lock.json`)
- `@grafana/runtime` `13.1.9` (npm, `package.json`)
- `@grafana/schema` `13.1.9` (npm, `package-lock.json`)
- `@grafana/schema` `13.1.9` (npm, `package.json`)
- ... (+1480 more dependencies)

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
        mod_972d323d_8e05_4ad1_a5bb_d93fcfcf5b3f["972d323d-8e05-4ad1-a5bb-d93fcfcf5b3f"]:::atlasCategory
        mod_devenv_zabbix50["devenv/zabbix50"]:::atlasCategory
        mod_devenv_zabbix50_bootstrap["devenv/zabbix50/bootstrap"]:::atlasCategory
        mod_devenv_zabbix60["devenv/zabbix60"]:::atlasCategory
        mod_devenv_zabbix60_bootstrap["devenv/zabbix60/bootstrap"]:::atlasCategory
        mod_devenv_zabbix70["devenv/zabbix70"]:::atlasCategory
        mod_devenv_zabbix70_bootstrap["devenv/zabbix70/bootstrap"]:::atlasCategory
        mod_devenv_zabbix72["devenv/zabbix72"]:::atlasCategory
        mod_devenv_zabbix72_bootstrap["devenv/zabbix72/bootstrap"]:::atlasCategory
        mod_devenv_zabbix74["devenv/zabbix74"]:::atlasCategory
        mod_devenv_zabbix74_bootstrap["devenv/zabbix74/bootstrap"]:::atlasCategory
        mod_devenv_zabbix80["devenv/zabbix80"]:::atlasCategory
        mod_devenv_zabbix80_apm["devenv/zabbix80-apm"]:::atlasCategory
        mod_devenv_zabbix80_bootstrap["devenv/zabbix80/bootstrap"]:::atlasCategory
        mod_devenv_zas_agent["devenv/zas-agent"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__config_Dockerfile[".config/Dockerfile"]:::atlasWorkflow
        art__config_docker_compose_base_yaml[".config/docker-compose-base.yaml"]:::atlasWorkflow
        art_devenv_zabbix50_bootstrap_Dockerfile["devenv/zabbix50/bootstrap/Dockerfile"]:::atlasWorkflow
        art_devenv_zabbix50_docker_compose_yml["devenv/zabbix50/docker-compose.yml"]:::atlasWorkflow
        art_devenv_zabbix60_bootstrap_Dockerfile["devenv/zabbix60/bootstrap/Dockerfile"]:::atlasWorkflow
        art_devenv_zabbix60_docker_compose_yml["devenv/zabbix60/docker-compose.yml"]:::atlasWorkflow
        art_devenv_zabbix70_bootstrap_Dockerfile["devenv/zabbix70/bootstrap/Dockerfile"]:::atlasWorkflow
        art_devenv_zabbix70_docker_compose_yml["devenv/zabbix70/docker-compose.yml"]:::atlasWorkflow
        art_devenv_zabbix72_bootstrap_Dockerfile["devenv/zabbix72/bootstrap/Dockerfile"]:::atlasWorkflow
        art_devenv_zabbix72_docker_compose_yml["devenv/zabbix72/docker-compose.yml"]:::atlasWorkflow
        art_devenv_zabbix74_bootstrap_Dockerfile["devenv/zabbix74/bootstrap/Dockerfile"]:::atlasWorkflow
        art_devenv_zabbix74_docker_compose_yml["devenv/zabbix74/docker-compose.yml"]:::atlasWorkflow
        art_devenv_zabbix80_apm_docker_compose_yml["devenv/zabbix80-apm/docker-compose.yml"]:::atlasWorkflow
        art_devenv_zabbix80_bootstrap_Dockerfile["devenv/zabbix80/bootstrap/Dockerfile"]:::atlasWorkflow
        art_devenv_zabbix80_docker_compose_yml["devenv/zabbix80/docker-compose.yml"]:::atlasWorkflow
        art_devenv_zas_agent_Dockerfile["devenv/zas-agent/Dockerfile"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_integration_yml_integration["integration.yml#integration"]:::atlasJob
    end
    mod__config -->|PACKAGED_BY| art__config_Dockerfile
    mod__config -->|PACKAGED_BY| art__config_docker_compose_base_yaml
    mod__config -->|PACKAGED_BY| art_devenv_zabbix50_docker_compose_yml
    mod__config -->|PACKAGED_BY| art_devenv_zabbix60_docker_compose_yml
    mod__config -->|PACKAGED_BY| art_devenv_zabbix70_docker_compose_yml
    mod__config -->|PACKAGED_BY| art_devenv_zabbix72_docker_compose_yml
    mod__config -->|PACKAGED_BY| art_devenv_zabbix74_docker_compose_yml
    mod__config -->|PACKAGED_BY| art_devenv_zabbix80_apm_docker_compose_yml
    mod__config -->|PACKAGED_BY| art_devenv_zabbix80_docker_compose_yml
    mod__config -->|PACKAGED_BY| art_docker_compose_yml
    mod_972d323d_8e05_4ad1_a5bb_d93fcfcf5b3f -->|PACKAGED_BY| art__config_docker_compose_base_yaml
    mod_972d323d_8e05_4ad1_a5bb_d93fcfcf5b3f -->|PACKAGED_BY| art_docker_compose_yml
    mod_devenv_zabbix50 -->|PACKAGED_BY| art_devenv_zabbix50_docker_compose_yml
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art__config_Dockerfile
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_bootstrap_Dockerfile
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_docker_compose_yml
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_bootstrap_Dockerfile
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_docker_compose_yml
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_bootstrap_Dockerfile
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_docker_compose_yml
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_bootstrap_Dockerfile
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_docker_compose_yml
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_bootstrap_Dockerfile
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_docker_compose_yml
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_apm_docker_compose_yml
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_bootstrap_Dockerfile
    mod_devenv_zabbix50_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_docker_compose_yml
    mod_devenv_zabbix60 -->|PACKAGED_BY| art_devenv_zabbix60_docker_compose_yml
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art__config_Dockerfile
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_bootstrap_Dockerfile
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_docker_compose_yml
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_bootstrap_Dockerfile
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_docker_compose_yml
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_bootstrap_Dockerfile
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_docker_compose_yml
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_bootstrap_Dockerfile
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_docker_compose_yml
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_bootstrap_Dockerfile
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_docker_compose_yml
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_apm_docker_compose_yml
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_bootstrap_Dockerfile
    mod_devenv_zabbix60_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_docker_compose_yml
    mod_devenv_zabbix70 -->|PACKAGED_BY| art_devenv_zabbix70_docker_compose_yml
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art__config_Dockerfile
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_bootstrap_Dockerfile
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_docker_compose_yml
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_bootstrap_Dockerfile
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_docker_compose_yml
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_bootstrap_Dockerfile
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_docker_compose_yml
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_bootstrap_Dockerfile
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_docker_compose_yml
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_bootstrap_Dockerfile
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_docker_compose_yml
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_apm_docker_compose_yml
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_bootstrap_Dockerfile
    mod_devenv_zabbix70_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_docker_compose_yml
    mod_devenv_zabbix72 -->|PACKAGED_BY| art_devenv_zabbix72_docker_compose_yml
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art__config_Dockerfile
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_bootstrap_Dockerfile
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_docker_compose_yml
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_bootstrap_Dockerfile
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_docker_compose_yml
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_bootstrap_Dockerfile
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_docker_compose_yml
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_bootstrap_Dockerfile
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_docker_compose_yml
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_bootstrap_Dockerfile
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_docker_compose_yml
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_apm_docker_compose_yml
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_bootstrap_Dockerfile
    mod_devenv_zabbix72_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_docker_compose_yml
    mod_devenv_zabbix74 -->|PACKAGED_BY| art_devenv_zabbix74_docker_compose_yml
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art__config_Dockerfile
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_bootstrap_Dockerfile
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_docker_compose_yml
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_bootstrap_Dockerfile
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_docker_compose_yml
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_bootstrap_Dockerfile
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_docker_compose_yml
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_bootstrap_Dockerfile
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_docker_compose_yml
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_bootstrap_Dockerfile
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_docker_compose_yml
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_apm_docker_compose_yml
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_bootstrap_Dockerfile
    mod_devenv_zabbix74_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_docker_compose_yml
    mod_devenv_zabbix80 -->|PACKAGED_BY| art_devenv_zabbix80_docker_compose_yml
    mod_devenv_zabbix80_apm -->|PACKAGED_BY| art_devenv_zabbix80_apm_docker_compose_yml
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art__config_Dockerfile
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_bootstrap_Dockerfile
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix50_docker_compose_yml
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_bootstrap_Dockerfile
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix60_docker_compose_yml
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_bootstrap_Dockerfile
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix70_docker_compose_yml
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_bootstrap_Dockerfile
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix72_docker_compose_yml
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_bootstrap_Dockerfile
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix74_docker_compose_yml
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_apm_docker_compose_yml
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_bootstrap_Dockerfile
    mod_devenv_zabbix80_bootstrap -->|PACKAGED_BY| art_devenv_zabbix80_docker_compose_yml
    mod_devenv_zas_agent -->|PACKAGED_BY| art_devenv_zabbix50_docker_compose_yml
    mod_devenv_zas_agent -->|PACKAGED_BY| art_devenv_zabbix60_docker_compose_yml
    mod_devenv_zas_agent -->|PACKAGED_BY| art_devenv_zabbix70_docker_compose_yml
    mod_devenv_zas_agent -->|PACKAGED_BY| art_devenv_zabbix72_docker_compose_yml
    mod_devenv_zas_agent -->|PACKAGED_BY| art_devenv_zabbix74_docker_compose_yml
    mod_devenv_zas_agent -->|PACKAGED_BY| art_devenv_zabbix80_docker_compose_yml
    mod_devenv_zas_agent -->|PACKAGED_BY| art_devenv_zas_agent_Dockerfile
    art_docker_compose_yml -->|BUILT_BY| job_integration_yml_integration
```

- `.config` (code_module) --[PACKAGED_BY]--> `.config/Dockerfile` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `.config/docker-compose-base.yaml` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `devenv/zabbix50/docker-compose.yml` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `devenv/zabbix60/docker-compose.yml` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `devenv/zabbix70/docker-compose.yml` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `devenv/zabbix72/docker-compose.yml` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `devenv/zabbix74/docker-compose.yml` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `devenv/zabbix80-apm/docker-compose.yml` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `devenv/zabbix80/docker-compose.yml` (container)
- `.config` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `972d323d-8e05-4ad1-a5bb-d93fcfcf5b3f` (code_module) --[PACKAGED_BY]--> `.config/docker-compose-base.yaml` (container)
- `972d323d-8e05-4ad1-a5bb-d93fcfcf5b3f` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `devenv/zabbix50` (code_module) --[PACKAGED_BY]--> `devenv/zabbix50/docker-compose.yml` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `.config/Dockerfile` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix50/bootstrap/Dockerfile` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix50/docker-compose.yml` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix60/bootstrap/Dockerfile` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix60/docker-compose.yml` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix70/bootstrap/Dockerfile` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix70/docker-compose.yml` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix72/bootstrap/Dockerfile` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix72/docker-compose.yml` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix74/bootstrap/Dockerfile` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix74/docker-compose.yml` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix80-apm/docker-compose.yml` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix80/bootstrap/Dockerfile` (container)
- `devenv/zabbix50/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix80/docker-compose.yml` (container)
- `devenv/zabbix60` (code_module) --[PACKAGED_BY]--> `devenv/zabbix60/docker-compose.yml` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `.config/Dockerfile` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix50/bootstrap/Dockerfile` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix50/docker-compose.yml` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix60/bootstrap/Dockerfile` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix60/docker-compose.yml` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix70/bootstrap/Dockerfile` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix70/docker-compose.yml` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix72/bootstrap/Dockerfile` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix72/docker-compose.yml` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix74/bootstrap/Dockerfile` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix74/docker-compose.yml` (container)
- `devenv/zabbix60/bootstrap` (code_module) --[PACKAGED_BY]--> `devenv/zabbix80-apm/docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — grafana/grafana-zabbix
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["grafana/grafana-zabbix (9 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_1_E2E_tests__Zabbix_versions_["E2E tests (Zabbix versions) (1 jobs)"]
      direction TB
      wf_1_E2E_tests__Zabbix_versions_(["Trigger: E2E tests (Zabbix versions)"]):::atlasWorkflow
      job_1_e2e["e2e"]:::atlasJob
      wf_1_E2E_tests__Zabbix_versions_ --> job_1_e2e
    end
    pipeline_root --> wf_1_E2E_tests__Zabbix_versions_
    subgraph sg_wf_2_Integration_tests["Integration tests (1 jobs)"]
      direction TB
      wf_2_Integration_tests(["Trigger: Integration tests"]):::atlasWorkflow
      job_2_integration["integration"]:::atlasJob
      wf_2_Integration_tests --> job_2_integration
    end
    pipeline_root --> wf_2_Integration_tests
    subgraph sg_wf_3_Compatibility_check["Compatibility check (1 jobs)"]
      direction TB
      wf_3_Compatibility_check(["Trigger: Compatibility check"]):::atlasWorkflow
      job_3_compatibilitycheck["compatibilitycheck"]:::atlasJob
      wf_3_Compatibility_check --> job_3_compatibilitycheck
    end
    pipeline_root --> wf_3_Compatibility_check
    subgraph sg_wf_8_Create_Plugin_Update["Create Plugin Update (1 jobs)"]
      direction TB
      wf_8_Create_Plugin_Update(["Trigger: Create Plugin Update"]):::atlasWorkflow
      job_8_release["release"]:::atlasJob
      wf_8_Create_Plugin_Update --> job_8_release
    end
    pipeline_root --> wf_8_Create_Plugin_Update
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (3 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_0_Add_issues___PRs_to_Grafana_Data_Source_Plugins_Squad_project["Add issues & PRs to Grafana Data Source Plugins Squad project (1 jobs)"]
      direction TB
      wf_0_Add_issues___PRs_to_Grafana_Data_Source_Plugins_Squad_project(["Trigger: Add issues & PRs to Grafana Data Source Plugins Squad project"]):::atlasWorkflow
      job_0_add_to_project["add-to-project"]:::atlasJob
      wf_0_Add_issues___PRs_to_Grafana_Data_Source_Plugins_Squad_project --> job_0_add_to_project
    end
    pipeline_root --> wf_0_Add_issues___PRs_to_Grafana_Data_Source_Plugins_Squad_project
    subgraph sg_wf_4_PR_Title["PR Title (1 jobs)"]
      direction TB
      wf_4_PR_Title(["Trigger: PR Title"]):::atlasWorkflow
      job_4_check_title["check-title"]:::atlasJob
      wf_4_PR_Title --> job_4_check_title
    end
    pipeline_root --> wf_4_PR_Title
    subgraph sg_wf_6_Plugins___CI_CD["Plugins - CI/CD (2 jobs)"]
      direction TB
      wf_6_Plugins___CI_CD(["Trigger: Plugins - CI/CD"]):::atlasWorkflow
      job_6_ci["ci"]:::atlasJob
      job_6_cicd["cicd"]:::atlasJob
      wf_6_Plugins___CI_CD --> job_6_ci
      wf_6_Plugins___CI_CD --> job_6_cicd
    end
    pipeline_root --> wf_6_Plugins___CI_CD
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_5_Plugins___Publish_plugin["Plugins - Publish plugin (1 jobs)"]
      direction TB
      wf_5_Plugins___Publish_plugin(["Trigger: Plugins - Publish plugin"]):::atlasWorkflow
      job_5_publish["publish"]:::atlasJob
      wf_5_Plugins___Publish_plugin --> job_5_publish
    end
    pipeline_root --> wf_5_Plugins___Publish_plugin
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_7_Close_stale_issues_and_PRs["Close stale issues and PRs (1 jobs)"]
      direction TB
      wf_7_Close_stale_issues_and_PRs(["Trigger: Close stale issues and PRs"]):::atlasWorkflow
      job_7_stale["stale"]:::atlasJob
      wf_7_Close_stale_issues_and_PRs --> job_7_stale
    end
    pipeline_root --> wf_7_Close_stale_issues_and_PRs
  end
```
