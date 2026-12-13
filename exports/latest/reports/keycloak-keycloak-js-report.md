---
title: Architecture — keycloak/keycloak-js
description: Arc42 and Pipeline report for keycloak/keycloak-js
---

# Repository Architecture Analysis: keycloak/keycloak-js

## Metadata
- **SHA**: `45eacb4f87c4a6b30d543dcff2dfe4933bdbb450`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.55
- **avg_cyclomatic_complexity**: 3.5
- **component_count**: 3
- **dead_code_count**: 10
- **dead_code_symbols**: 10 entry(ies)
- **duplication_pct**: 63.93
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 30
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Express / Node API
- **import_edges**: 100 entry(ies)
- **loc**: 6686
- **max_cognitive_complexity**: 142
- **max_cyclomatic_complexity**: 41
- **sloc**: 4310
- **test_file_count**: 27

# Architecture: keycloak/keycloak-js

## Context
- **Repository**: `keycloak/keycloak-js`
- **SHA**: `45eacb4f87c4a6b30d543dcff2dfe4933bdbb450`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Express / Node API

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — keycloak/keycloak-js
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    keycloak_js["keycloak-js : MODULE"]:::atlasJob
    keycloak_js_test["keycloak-js-test : MODULE"]:::atlasJob
    GET_adapter_config_json["GET_adapter-config.json : API_ROUTE"]:::atlasJob
```

## Component Details
- **keycloak-js** (`package.json`): MODULE
- **keycloak-js-test** (`test/package.json`): MODULE
- **GET_adapter-config.json** (`test/app/app.ts`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (46.51/100)
- **Technical Debt Score**: 53.49
- **Estimated Remediation Effort**: 56.16h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 28.00 | 0.20 | avg_cc=3.50, max_cc=41, duplication=63.93%, dead_code=10 |
| Dependency Health | `A` | 98.72 | 0.15 | dependencies=117, outdated=0, vulnerable=3, has_lockfile=True |
| Maintainability | `F` | 42.00 | 0.15 | avg_cognitive=4.55, max_cognitive=142, fitness_violations=3, oversized_files=3 |
| Pipeline Health | `F` | 30.00 | 0.15 | workflows=4, operational_antipatterns=7, parallel_branches=True |
| Security | `F` | 24.00 | 0.20 | vulnerabilities=4, secrets=0, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (63.93) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (142.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (41.0) exceeds policy threshold (20.0).

### Workspace Packages
- **keycloak-js-test** (`test`, react_ts_js, npm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 117 | **Vulnerabilities**: 4 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27v5-c462-wpq7`** `path-to-regexp` `8.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6pq8-jhm2-2vcw`** `qs` `6.16.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j3q9-mxjg-w52f`** `path-to-regexp` `8.2.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@keycloak/keycloak-admin-client` `26.8.1` (npm, `test/package.json`)
- `@playwright/test` `1.65.2` (npm, `test/package.json`)
- `@types/express` `5.0.6` (npm, `test/package.json`)
- `@types/node` `26.6.5` (npm, `test/package.json`)
- `express` `5.3.0` (npm, `test/package.json`)
- `jszip` `3.10.2` (npm, `package-lock.json`)
- `jszip` `3.10.2` (npm, `package.json`)
- `@keycloak/keycloak-admin-client` `26.8.1` (npm, `package-lock.json`)
- `@microsoft/kiota-abstractions` `1.0.0-preview.103` (npm, `package-lock.json`)
- `@microsoft/kiota-http-fetchlibrary` `1.0.0-preview.103` (npm, `package-lock.json`)
- `@microsoft/kiota-serialization-form` `1.0.0-preview.103` (npm, `package-lock.json`)
- `@microsoft/kiota-serialization-json` `1.0.0-preview.103` (npm, `package-lock.json`)
- `@microsoft/kiota-serialization-multipart` `1.0.0-preview.103` (npm, `package-lock.json`)
- `@microsoft/kiota-serialization-text` `1.0.0-preview.103` (npm, `package-lock.json`)
- `@opentelemetry/api` `1.9.1` (npm, `package-lock.json`)
- `@playwright/test` `1.65.2` (npm, `package-lock.json`)
- `@std-uritemplate/std-uritemplate` `2.0.11` (npm, `package-lock.json`)
- `@types/body-parser` `1.19.5` (npm, `package-lock.json`)
- `@types/connect` `3.4.38` (npm, `package-lock.json`)
- `@types/express` `5.0.6` (npm, `package-lock.json`)
- `@types/express-serve-static-core` `5.0.6` (npm, `package-lock.json`)
- `@types/http-errors` `2.0.5` (npm, `package-lock.json`)
- `@types/mime` `1.3.5` (npm, `package-lock.json`)
- `@types/node` `26.6.5` (npm, `package-lock.json`)
- `@types/qs` `6.9.18` (npm, `package-lock.json`)
- `@types/range-parser` `1.2.7` (npm, `package-lock.json`)
- `@types/send` `0.17.4` (npm, `package-lock.json`)
- `@types/serve-static` `2.2.0` (npm, `package-lock.json`)
- `accepts` `2.0.0` (npm, `package-lock.json`)
- `body-parser` `2.3.0` (npm, `package-lock.json`)
- ... (+87 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_test["test"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_main_yml_test_integration["main.yml#test-integration"]:::atlasJob
        job_x_release_yml_release_impl["x-release.yml#release-impl"]:::atlasJob
    end
    mod_test -->|BUILT_BY| job_main_yml_test_integration
    mod_test -->|DEPLOYED_BY| job_x_release_yml_release_impl
```

- `test` (code_module) --[BUILT_BY]--> `main.yml#test-integration` (ci_job)
- `test` (code_module) --[DEPLOYED_BY]--> `x-release.yml#release-impl` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — keycloak/keycloak-js
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["keycloak/keycloak-js (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_1_Release_Nightly["Release Nightly (1 jobs)"]
      direction TB
      wf_1_Release_Nightly(["Trigger: Release Nightly"]):::atlasWorkflow
      job_1_release_nightly["release-nightly"]:::atlasJob
      wf_1_Release_Nightly --> job_1_release_nightly
    end
    pipeline_root --> wf_1_Release_Nightly
    subgraph sg_wf_2_Release["Release (1 jobs)"]
      direction TB
      wf_2_Release(["Trigger: Release"]):::atlasWorkflow
      job_2_release["release"]:::atlasJob
      wf_2_Release --> job_2_release
    end
    pipeline_root --> wf_2_Release
    subgraph sg_wf_3_X_Release["X Release (1 jobs)"]
      direction TB
      wf_3_X_Release(["Trigger: X Release"]):::atlasWorkflow
      job_3_release_impl["release-impl"]:::atlasJob
      wf_3_X_Release --> job_3_release_impl
    end
    pipeline_root --> wf_3_X_Release
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (1 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_CI["CI (2 jobs)"]
      direction TB
      wf_0_CI(["Trigger: CI"]):::atlasWorkflow
      job_0_build_guides["build-guides"]:::atlasJob
      job_0_test_integration["test-integration"]:::atlasJob
      wf_0_CI --> job_0_build_guides
      wf_0_CI --> job_0_test_integration
    end
    pipeline_root --> wf_0_CI
  end
```
