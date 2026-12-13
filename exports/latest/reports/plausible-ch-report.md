---
title: Architecture — plausible/ch
description: Arc42 and Pipeline report for plausible/ch
---

# Repository Architecture Analysis: plausible/ch

## Metadata
- **SHA**: `aebe3b130259ccbc0f592214b05f6ddeff29ac3b`
- **Primary Ecosystem**: Elixir

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 40
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 40
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Elixir Mix
- **import_edges**: 0 entry(ies)
- **loc**: 13147
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 10349
- **test_file_count**: 30

# Architecture: plausible/ch

## Context
- **Repository**: `plausible/ch`
- **SHA**: `aebe3b130259ccbc0f592214b05f6ddeff29ac3b`
- **Ecosystem**: Elixir
- **Framework**: Elixir Mix

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — plausible/ch
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["plausible/ch (40 components)"]):::atlasRoot
    subgraph sg_dir_0_test["test (30)"]
      direction TB
      dir_0_test["test (30)"]:::atlasCategory
      sub_0_0_ch["ch (28)"]:::atlasWorkflow
      dir_0_test --> sub_0_0_ch
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_test --> sub_0_1__module_root_
      sub_0_2_support["support (1)"]:::atlasWorkflow
      dir_0_test --> sub_0_2_support
    end
    repo_root --> dir_0_test
    dir_1_lib["lib (8)"]:::atlasCategory
    repo_root --> dir_1_lib
    dir_2__root_["(root) (2)"]:::atlasCategory
    repo_root --> dir_2__root_
```

## Component Details
- **.formatter** (`.formatter.exs`): module
- **mix** (`mix.exs`): module
- **ch** (`lib/ch.ex`): module
- **connection** (`lib/ch/connection.ex`): module
- **error** (`lib/ch/error.ex`): module
- **query** (`lib/ch/query.ex`): module
- **result** (`lib/ch/result.ex`): module
- **row_binary** (`lib/ch/row_binary.ex`): module
- **stream** (`lib/ch/stream.ex`): module
- **types** (`lib/ch/types.ex`): module
- **test_helper** (`test/test_helper.exs`): module
- **aggregation_test** (`test/ch/aggregation_test.exs`): module
- **calendar_test** (`test/ch/calendar_test.exs`): module
- **connect_test** (`test/ch/connect_test.exs`): module
- **connection_test** (`test/ch/connection_test.exs`): module
- **decimal_param_test** (`test/ch/decimal_param_test.exs`): module
- **dynamic_test** (`test/ch/dynamic_test.exs`): module
- **ecto_type_test** (`test/ch/ecto_type_test.exs`): module
- **error_test** (`test/ch/error_test.exs`): module
- **faults_test** (`test/ch/faults_test.exs`): module
- **headers_test** (`test/ch/headers_test.exs`): module
- **http_test** (`test/ch/http_test.exs`): module
- **json_test** (`test/ch/json_test.exs`): module
- **options_test** (`test/ch/options_test.exs`): module
- **query_string_test** (`test/ch/query_string_test.exs`): module
- **query_test** (`test/ch/query_test.exs`): module
- **row_binary_array_test** (`test/ch/row_binary_array_test.exs`): module
- **row_binary_float_test** (`test/ch/row_binary_float_test.exs`): module
- **row_binary_integer_test** (`test/ch/row_binary_integer_test.exs`): module
- **row_binary_string_test** (`test/ch/row_binary_string_test.exs`): module
- **row_binary_test** (`test/ch/row_binary_test.exs`): module
- **select_test** (`test/ch/select_test.exs`): module
- **settings_test** (`test/ch/settings_test.exs`): module
- **stream_test** (`test/ch/stream_test.exs`): module
- **time_integration_test** (`test/ch/time_integration_test.exs`): module
- **time_row_binary_test** (`test/ch/time_row_binary_test.exs`): module
- **timezone_test** (`test/ch/timezone_test.exs`): module
- **types_test** (`test/ch/types_test.exs`): module
- **variant_test** (`test/ch/variant_test.exs`): module
- **test** (`test/support/test.ex`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (74.40/100)
- **Technical Debt Score**: 25.60
- **Estimated Remediation Effort**: 19.40h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=10, outdated=0, vulnerable=3, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `A` | 97.00 | 0.15 | workflows=1, operational_antipatterns=1, parallel_branches=False |
| Security | `F` | 8.00 | 0.20 | vulnerabilities=8, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 10 | **Vulnerabilities**: 8 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `EEF-CVE-2026-133555`** `db_connection` `2.10.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-134902`** `mint` `1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-140329`** `mint` `1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-142018`** `mint` `1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-143856`** `mint` `1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-144881`** `mint` `1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-144982`** `mint` `1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-97853`** `decimal` `3.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `db_connection` `2.10.1` (hex, `mix.exs`)
- `decimal` `3.0` (hex, `mix.exs`)
- `dialyxir` `1.0` (hex, `mix.exs`)
- `ecto` `3.15.0` (hex, `mix.exs`)
- `ex_doc` `0.0.0` (hex, `mix.exs`)
- `jason` `1.0` (hex, `mix.exs`)
- `mint` `1.11` (hex, `mix.exs`)
- `nimble_options` `1.2` (hex, `mix.exs`)
- `stream_data` `1.3` (hex, `mix.exs`)
- `tz` `0.28.1` (hex, `mix.exs`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_7aa19bfc_f294_4515_acbd_f0a75e4048b2["7aa19bfc-f294-4515-acbd-f0a75e4048b2"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_test["ci.yml#test"]:::atlasJob
    end
    mod_7aa19bfc_f294_4515_acbd_f0a75e4048b2 -->|BUILT_BY| job_ci_yml_test
```

- `7aa19bfc-f294-4515-acbd-f0a75e4048b2` (code_module) --[BUILT_BY]--> `ci.yml#test` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — plausible/ch
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph ci_0["ci"]
    direction TB
    0_test["test"]:::atlasJob
  end
```
