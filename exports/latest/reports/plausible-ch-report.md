---
title: Architecture — plausible/ch
description: Arc42 and Pipeline report for plausible/ch
---

# Repository Architecture Analysis: plausible/ch

## Metadata
- **SHA**: `b53f4b5f40d02fa79b9ab7f372b1dde095cd1927`
- **Primary Ecosystem**: Elixir

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 38
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 38
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Elixir Mix
- **import_edges**: 0 entry(ies)
- **loc**: 12526
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 9805
- **test_file_count**: 28

# Architecture: plausible/ch

## Context
- **Repository**: `plausible/ch`
- **SHA**: `b53f4b5f40d02fa79b9ab7f372b1dde095cd1927`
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
    repo_root(["plausible/ch (38 components)"]):::atlasRoot
    subgraph sg_dir_0_test["test (28)"]
      direction TB
      dir_0_test["test (28)"]:::atlasCategory
      sub_0_0_ch["ch (26)"]:::atlasWorkflow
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
- **faults_test** (`test/ch/faults_test.exs`): module
- **headers_test** (`test/ch/headers_test.exs`): module
- **http_test** (`test/ch/http_test.exs`): module
- **json_test** (`test/ch/json_test.exs`): module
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

- **Overall Grade**: `C` (71.72/100)
- **Technical Debt Score**: 28.28
- **Estimated Remediation Effort**: 32.07h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `C` | 77.78 | 0.15 | dependencies=9, outdated=0, vulnerable=4, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `A` | 97.00 | 0.15 | workflows=1, operational_antipatterns=1, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=20, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 9 | **Vulnerabilities**: 20 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `EEF-CVE-2026-118391`** `ecto` `3.14.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-133555`** `db_connection` `2.10.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-48861`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-48862`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-49753`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-49754`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-56810`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-58229`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-59246`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-59249`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-82672`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-82728`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-91043`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-92103`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-94194`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-97853`** `decimal` `3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2p26-p43x-fhp8`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2pg6-44cx-c49v`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g586-ccqf-7x4r`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mjqx-c6f6-7rc2`** `mint` `1.8` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `db_connection` `2.10.1` (hex, `mix.exs`)
- `decimal` `3.0` (hex, `mix.exs`)
- `dialyxir` `1.0` (hex, `mix.exs`)
- `ecto` `3.14.0` (hex, `mix.exs`)
- `ex_doc` `0.0.0` (hex, `mix.exs`)
- `jason` `1.0` (hex, `mix.exs`)
- `mint` `1.8` (hex, `mix.exs`)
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
        mod_548bf20f_2351_4bbc_b927_c4a96b123165["548bf20f-2351-4bbc-b927-c4a96b123165"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_test["ci.yml#test"]:::atlasJob
    end
    mod_548bf20f_2351_4bbc_b927_c4a96b123165 -->|BUILT_BY| job_ci_yml_test
```

- `548bf20f-2351-4bbc-b927-c4a96b123165` (code_module) --[BUILT_BY]--> `ci.yml#test` (ci_job)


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
