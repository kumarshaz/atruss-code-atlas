---
title: Architecture — saleor/saleor-app-template
description: Arc42 and Pipeline report for saleor/saleor-app-template
---

# Repository Architecture Analysis: saleor/saleor-app-template

## Metadata
- **SHA**: `9c5a2a52c4b392ec3ecfac371331a819e8bb27ed`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.24
- **avg_cyclomatic_complexity**: 3.0
- **component_count**: 12
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 98.95
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 28
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 106280
- **max_cognitive_complexity**: 18
- **max_cyclomatic_complexity**: 17
- **sloc**: 88311

# Architecture: saleor/saleor-app-template

## Context
- **Repository**: `saleor/saleor-app-template`
- **SHA**: `9c5a2a52c4b392ec3ecfac371331a819e8bb27ed`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — saleor/saleor-app-template
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    saleor_app_template["saleor-app-template : MODULE"]:::atlasJob
    OrderExample["OrderExample : UI_COMPONENT"]:::atlasJob
    NoSSRWrapper["NoSSRWrapper : UI_COMPONENT"]:::atlasJob
    ThemeSynchronizer["ThemeSynchronizer : UI_COMPONENT"]:::atlasJob
    API_api_manifest["API_api_manifest : API_ROUTE"]:::atlasJob
    API_api_protected["API_api_protected : API_ROUTE"]:::atlasJob
    API_api_register["API_api_register : API_ROUTE"]:::atlasJob
    API_api_server_widget["API_api_server-widget : API_ROUTE"]:::atlasJob
    API_webhooks_order_created["API_webhooks_order-created : API_ROUTE"]:::atlasJob
    API_webhooks_order_filter_shipping_methods["API_webhooks_order-filter-shipping-methods : API_ROUTE"]:::atlasJob
    GraphQLProvider["GraphQLProvider : UI_COMPONENT"]:::atlasJob
    docker_compose["docker-compose : module"]:::atlasJob
    repo_root(["saleor/saleor-app-template"]):::atlasRoot
    repo_root --> API_api_protected
    repo_root --> API_api_register
    repo_root --> API_api_server_widget
    repo_root --> GraphQLProvider
    repo_root --> NoSSRWrapper
    repo_root --> OrderExample
    repo_root --> ThemeSynchronizer
    repo_root --> docker_compose
    repo_root --> saleor_app_template
    API_api_manifest --> API_webhooks_order_created
    API_api_manifest --> API_webhooks_order_filter_shipping_methods
```

## Component Details
- **saleor-app-template** (`package.json`): MODULE
- **OrderExample** (`src/order-example.tsx`): UI_COMPONENT
- **NoSSRWrapper** (`src/lib/no-ssr-wrapper.tsx`): UI_COMPONENT
- **ThemeSynchronizer** (`src/lib/theme-synchronizer.tsx`): UI_COMPONENT
- **API_api_manifest** (`src/pages/api/manifest.ts`): API_ROUTE (deps: API_webhooks_order-created, API_webhooks_order-filter-shipping-methods)
- **API_api_protected** (`src/pages/api/protected.ts`): API_ROUTE
- **API_api_register** (`src/pages/api/register.ts`): API_ROUTE
- **API_api_server-widget** (`src/pages/api/server-widget.ts`): API_ROUTE
- **API_webhooks_order-created** (`src/pages/api/webhooks/order-created.ts`): API_ROUTE
- **API_webhooks_order-filter-shipping-methods** (`src/pages/api/webhooks/order-filter-shipping-methods.ts`): API_ROUTE
- **GraphQLProvider** (`src/providers/GraphQLProvider.tsx`): UI_COMPONENT
- **docker-compose** (`.devcontainer/docker-compose.yml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (66.54/100)
- **Technical Debt Score**: 33.46
- **Estimated Remediation Effort**: 163.16h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 72.00 | 0.20 | avg_cc=3.00, max_cc=17, duplication=98.95%, dead_code=0 |
| Dependency Health | `A` | 97.57 | 0.15 | dependencies=1049, outdated=0, vulnerable=51, has_lockfile=True |
| Maintainability | `B` | 89.00 | 0.15 | avg_cognitive=2.24, max_cognitive=18, fitness_violations=1, oversized_files=1 |
| Pipeline Health | `A` | 91.00 | 0.15 | workflows=4, operational_antipatterns=3, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=129, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (98.95) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1049 | **Vulnerabilities**: 129 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `4.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.2.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `5.2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `5.2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `8.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `8.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `4.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `5.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `7.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434m-5hcj-pxf3`** `@graphql-tools/executor-legacy-ws` `0.0.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `1.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4r4m-qw57-chr8`** `vite` `5.2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4r4m-qw57-chr8`** `vite` `5.2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `5.2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `5.2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.24.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52f5-9888-hmc6`** `tmp` `0.0.33` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `5.2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `5.2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-58qx-3vcg-4xpx`** `ws` `8.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-58qx-3vcg-4xpx`** `ws` `8.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5gmw-xhrv-c9v3`** `tinypool` `0.8.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `1.5.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `1.5.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@graphql-codegen/add` `3.2.0` (npm, `package.json`)
- `@graphql-codegen/add` `3.2.0` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/cli` `3.3.1` (npm, `package.json`)
- `@graphql-codegen/cli` `3.3.1` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/introspection` `3.0.1` (npm, `package.json`)
- `@graphql-codegen/introspection` `3.0.1` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/schema-ast` `3.0.1` (npm, `package.json`)
- `@graphql-codegen/schema-ast` `3.0.1` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/typed-document-node` `4.0.1` (npm, `package.json`)
- `@graphql-codegen/typed-document-node` `4.0.1` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/typescript` `3.0.4` (npm, `package.json`)
- `@graphql-codegen/typescript` `3.0.4` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/typescript-operations` `3.0.4` (npm, `package.json`)
- `@graphql-codegen/typescript-operations` `3.0.4` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/typescript-urql` `3.7.3` (npm, `package.json`)
- `@graphql-codegen/typescript-urql` `3.7.3` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/urql-introspection` `2.2.1` (npm, `package.json`)
- `@graphql-codegen/urql-introspection` `2.2.1` (npm, `pnpm-lock.yaml`)
- `@graphql-typed-document-node/core` `3.2.0` (npm, `package.json`)
- `@graphql-typed-document-node/core` `3.2.0` (npm, `pnpm-lock.yaml`)
- `@saleor/app-sdk` `1.12.0` (npm, `package.json`)
- `@saleor/app-sdk` `1.12.0` (npm, `pnpm-lock.yaml`)
- `@saleor/eslint-plugin-saleor-app` `0.1.2` (npm, `package.json`)
- `@saleor/eslint-plugin-saleor-app` `0.1.2` (npm, `pnpm-lock.yaml`)
- `@saleor/macaw-ui` `2.0.0` (npm, `package.json`)
- `@saleor/macaw-ui` `2.0.0` (npm, `pnpm-lock.yaml`)
- `@types/node` `12.20.55` (npm, `pnpm-lock.yaml`)
- `@types/node` `18.11.18` (npm, `package.json`)
- `@types/node` `18.18.3` (npm, `pnpm-lock.yaml`)
- `@types/react` `18.2.25` (npm, `pnpm-lock.yaml`)
- ... (+1019 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__devcontainer[".devcontainer"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__devcontainer_Dockerfile[".devcontainer/Dockerfile"]:::atlasWorkflow
        art__devcontainer_docker_compose_yml[".devcontainer/docker-compose.yml"]:::atlasWorkflow
    end
    mod__devcontainer -->|PACKAGED_BY| art__devcontainer_Dockerfile
    mod__devcontainer -->|PACKAGED_BY| art__devcontainer_docker_compose_yml
```

- `.devcontainer` (code_module) --[PACKAGED_BY]--> `.devcontainer/Dockerfile` (container)
- `.devcontainer` (code_module) --[PACKAGED_BY]--> `.devcontainer/docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — saleor/saleor-app-template
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["saleor/saleor-app-template (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_0_Assign_PR_to_creator["Assign PR to creator (1 jobs)"]
      direction TB
      wf_0_Assign_PR_to_creator(["Trigger: Assign PR to creator"]):::atlasWorkflow
      job_0_assign_creator["assign_creator"]:::atlasJob
      wf_0_Assign_PR_to_creator --> job_0_assign_creator
    end
    pipeline_root --> wf_0_Assign_PR_to_creator
    subgraph sg_wf_1_Check_Licenses["Check Licenses (1 jobs)"]
      direction TB
      wf_1_Check_Licenses(["Trigger: Check Licenses"]):::atlasWorkflow
      job_1_default["default"]:::atlasJob
      wf_1_Check_Licenses --> job_1_default
    end
    pipeline_root --> wf_1_Check_Licenses
    subgraph sg_wf_2_QA["QA (1 jobs)"]
      direction TB
      wf_2_QA(["Trigger: QA"]):::atlasWorkflow
      job_2_build["build"]:::atlasJob
      wf_2_QA --> job_2_build
    end
    pipeline_root --> wf_2_QA
    subgraph sg_wf_3_Example_branch_management["Example branch management (1 jobs)"]
      direction TB
      wf_3_Example_branch_management(["Trigger: Example branch management"]):::atlasWorkflow
      job_3_example_branches_checks["example-branches-checks"]:::atlasJob
      wf_3_Example_branch_management --> job_3_example_branches_checks
    end
    pipeline_root --> wf_3_Example_branch_management
  end
```
