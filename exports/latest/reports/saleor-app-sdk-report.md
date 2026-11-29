---
title: Architecture — saleor/app-sdk
description: Arc42 and Pipeline report for saleor/app-sdk
---

# Repository Architecture Analysis: saleor/app-sdk

## Metadata
- **SHA**: `f9a1f83b669a93f7f7afeae9b8ccd3d46c0936eb`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.08
- **avg_cyclomatic_complexity**: 1.97
- **component_count**: 7
- **dead_code_count**: 6
- **dead_code_symbols**: 6 entry(ies)
- **duplication_pct**: 80.89
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 187
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 17985
- **max_cognitive_complexity**: 29
- **max_cyclomatic_complexity**: 16
- **sloc**: 13800
- **test_file_count**: 66

# Architecture: saleor/app-sdk

## Context
- **Repository**: `saleor/app-sdk`
- **SHA**: `f9a1f83b669a93f7f7afeae9b8ccd3d46c0936eb`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — saleor/app-sdk
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _saleor_app_sdk["@saleor/app-sdk : MODULE"]:::atlasJob
    DynamoAPLRepository["DynamoAPLRepository : DATA_ACCESS_LAYER"]:::atlasJob
    MemoryAPLRepository["MemoryAPLRepository : DATA_ACCESS_LAYER"]:::atlasJob
    AppContext["AppContext : UI_COMPONENT"]:::atlasJob
    AppBridgeProvider["AppBridgeProvider : UI_COMPONENT"]:::atlasJob
    ProductDetailsWidgetPage["ProductDetailsWidgetPage : UI_COMPONENT"]:::atlasJob
    RoutePropagator["RoutePropagator : UI_COMPONENT"]:::atlasJob
    repo_root(["saleor/app-sdk"]):::atlasRoot
    repo_root --> _saleor_app_sdk
    DynamoAPLRepository --> MemoryAPLRepository
    MemoryAPLRepository --> DynamoAPLRepository
    ProductDetailsWidgetPage --> AppBridgeProvider
    ProductDetailsWidgetPage --> AppContext
    RoutePropagator --> AppBridgeProvider
    RoutePropagator --> AppContext
    linkStyle 1 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details
- **@saleor/app-sdk** (`package.json`): MODULE
- **DynamoAPLRepository** (`src/APL/dynamodb/dynamo-apl-repository.ts`): DATA_ACCESS_LAYER (deps: MemoryAPLRepository)
- **MemoryAPLRepository** (`src/APL/dynamodb/memory-apl-repository.ts`): DATA_ACCESS_LAYER (deps: DynamoAPLRepository)
- **AppContext** (`src/app-bridge/app-bridge-provider.tsx`): UI_COMPONENT
- **AppBridgeProvider** (`src/app-bridge/app-bridge-provider.tsx`): UI_COMPONENT
- **ProductDetailsWidgetPage** (`src/app-bridge/use-widget-auto-resize.ts`): UI_COMPONENT (deps: AppBridgeProvider, AppContext)
- **RoutePropagator** (`src/app-bridge/next/route-propagator.tsx`): UI_COMPONENT (deps: AppBridgeProvider, AppContext)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (56.53/100)
- **Technical Debt Score**: 43.47
- **Estimated Remediation Effort**: 138.05h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `D` | 61.50 | 0.20 | avg_cc=1.97, max_cc=16, duplication=80.89%, dead_code=6 |
| Dependency Health | `A` | 98.40 | 0.15 | dependencies=904, outdated=0, vulnerable=29, has_lockfile=True |
| Maintainability | `D` | 62.50 | 0.15 | avg_cognitive=1.08, max_cognitive=29, fitness_violations=3, oversized_files=0 |
| Pipeline Health | `D` | 64.00 | 0.15 | workflows=3, operational_antipatterns=7, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=92, secrets=1, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DynamoAPLRepository -> MemoryAPLRepository -> DynamoAPLRepository)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (80.89) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (29.0) exceeds policy threshold (25.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 904 | **Vulnerabilities**: 92 | **Secrets**: 1

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37qj-frw5-hhjh`** `fast-xml-parser` `5.2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-474x-hrwr-fgx4`** `fast-xml-parser` `5.2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `2.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4r4m-qw57-chr8`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4r4m-qw57-chr8`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.28.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52f5-9888-hmc6`** `tmp` `0.0.33` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-58qx-3vcg-4xpx`** `ws` `8.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `4.0.14` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `4.0.14` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-67mh-4wv8-2f99`** `esbuild` `0.15.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67mh-4wv8-2f99`** `esbuild` `0.24.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73rr-hh4g-fpgx`** `diff` `5.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.28.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `@vitest/mocker` `4.0.14` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `src/app-bridge/use-dashboard-token.test.ts:12` (`const VALID_TOKEN = "eyJh***REDACTED***";`)

### Inventory Sample
- `@aws-sdk/client-dynamodb` `3.848.0` (npm, `package.json`)
- `@aws-sdk/client-dynamodb` `3.848.0` (npm, `pnpm-lock.yaml`)
- `@aws-sdk/lib-dynamodb` `3.850.0` (npm, `package.json`)
- `@aws-sdk/lib-dynamodb` `3.850.0` (npm, `pnpm-lock.yaml`)
- `@aws-sdk/util-dynamodb` `3.848.0` (npm, `package.json`)
- `@aws-sdk/util-dynamodb` `3.848.0` (npm, `pnpm-lock.yaml`)
- `@changesets/cli` `2.28.1` (npm, `package.json`)
- `@changesets/cli` `2.28.1` (npm, `pnpm-lock.yaml`)
- `@opentelemetry/api` `1.9.0` (npm, `package.json`)
- `@opentelemetry/api` `1.9.0` (npm, `pnpm-lock.yaml`)
- `@opentelemetry/semantic-conventions` `1.30.0` (npm, `package.json`)
- `@opentelemetry/semantic-conventions` `1.30.0` (npm, `pnpm-lock.yaml`)
- `@testing-library/dom` `10.4.0` (npm, `package.json`)
- `@testing-library/dom` `10.4.0` (npm, `pnpm-lock.yaml`)
- `@testing-library/react` `16.2.0` (npm, `package.json`)
- `@testing-library/react` `16.2.0` (npm, `pnpm-lock.yaml`)
- `@types/aws-lambda` `8.10.147` (npm, `package.json`)
- `@types/aws-lambda` `8.10.147` (npm, `pnpm-lock.yaml`)
- `@types/debug` `4.1.12` (npm, `package.json`)
- `@types/debug` `4.1.12` (npm, `pnpm-lock.yaml`)
- `@types/node` `12.20.55` (npm, `pnpm-lock.yaml`)
- `@types/node` `22.19.6` (npm, `package.json`)
- `@types/node` `22.19.6` (npm, `pnpm-lock.yaml`)
- `@types/react` `19.0.10` (npm, `package.json`)
- `@types/react` `19.0.10` (npm, `pnpm-lock.yaml`)
- `@types/react-dom` `19.0.4` (npm, `package.json`)
- `@types/react-dom` `19.0.4` (npm, `pnpm-lock.yaml`)
- `@typescript-eslint/eslint-plugin` `5.36.1` (npm, `package.json`)
- `@typescript-eslint/eslint-plugin` `5.36.1` (npm, `pnpm-lock.yaml`)
- `@typescript-eslint/parser` `5.36.1` (npm, `package.json`)
- ... (+874 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_56fbfc2a_aca0_4e9f_8c74_8d12d11d225a["56fbfc2a-aca0-4e9f-8c74-8d12d11d225a"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_assign_pr_yml_assign_creator["assign-pr.yml#assign_creator"]:::atlasJob
        job_main_yml_build["main.yml#build"]:::atlasJob
        job_main_yml_lint["main.yml#lint"]:::atlasJob
        job_main_yml_test["main.yml#test"]:::atlasJob
        job_prepare_release_yml_release["prepare-release.yml#release"]:::atlasJob
    end
    mod_56fbfc2a_aca0_4e9f_8c74_8d12d11d225a -->|BUILT_BY| job_assign_pr_yml_assign_creator
    mod_56fbfc2a_aca0_4e9f_8c74_8d12d11d225a -->|BUILT_BY| job_main_yml_build
    mod_56fbfc2a_aca0_4e9f_8c74_8d12d11d225a -->|BUILT_BY| job_main_yml_lint
    mod_56fbfc2a_aca0_4e9f_8c74_8d12d11d225a -->|BUILT_BY| job_main_yml_test
    mod_56fbfc2a_aca0_4e9f_8c74_8d12d11d225a -->|DEPLOYED_BY| job_prepare_release_yml_release
```

- `56fbfc2a-aca0-4e9f-8c74-8d12d11d225a` (code_module) --[BUILT_BY]--> `assign-pr.yml#assign_creator` (ci_job)
- `56fbfc2a-aca0-4e9f-8c74-8d12d11d225a` (code_module) --[BUILT_BY]--> `main.yml#build` (ci_job)
- `56fbfc2a-aca0-4e9f-8c74-8d12d11d225a` (code_module) --[BUILT_BY]--> `main.yml#lint` (ci_job)
- `56fbfc2a-aca0-4e9f-8c74-8d12d11d225a` (code_module) --[BUILT_BY]--> `main.yml#test` (ci_job)
- `56fbfc2a-aca0-4e9f-8c74-8d12d11d225a` (code_module) --[DEPLOYED_BY]--> `prepare-release.yml#release` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — saleor/app-sdk
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["saleor/app-sdk"]):::atlasRoot
  subgraph Assign_PR_to_creator_0["Assign PR to creator"]
    direction TB
    0_assign_creator["assign_creator"]:::atlasJob
  end
  pipeline_root --> 0_assign_creator
  subgraph QA_1["QA"]
    direction TB
    1_lint["lint"]:::atlasJob
    1_test["test"]:::atlasJob
    1_build["build"]:::atlasJob
    wf_entry_1(["Trigger: QA"]):::atlasWorkflow
    wf_entry_1 --> 1_lint
    wf_entry_1 --> 1_test
    wf_entry_1 --> 1_build
  end
  pipeline_root --> wf_entry_1
  subgraph Open_release_2["Open release"]
    direction TB
    2_release["release"]:::atlasJob
  end
  pipeline_root --> 2_release
```
