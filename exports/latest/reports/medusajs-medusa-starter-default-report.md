---
title: Architecture — medusajs/medusa-starter-default
description: Arc42 and Pipeline report for medusajs/medusa-starter-default
---

# Repository Architecture Analysis: medusajs/medusa-starter-default

## Metadata
- **SHA**: `9565d9d5487e470137c63824fe58c59a2098bde8`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.1
- **avg_cyclomatic_complexity**: 2.1
- **component_count**: 3
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 81.5
- **file_complexities**: 10 entry(ies)
- **files_analyzed**: 10
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: React (Vite)
- **import_edges**: 32 entry(ies)
- **loc**: 1025
- **max_cognitive_complexity**: 5
- **max_cyclomatic_complexity**: 6
- **sloc**: 959
- **test_file_count**: 1

# Architecture: medusajs/medusa-starter-default

## Context
- **Repository**: `medusajs/medusa-starter-default`
- **SHA**: `9565d9d5487e470137c63824fe58c59a2098bde8`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — medusajs/medusa-starter-default
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    medusa_starter_default["medusa-starter-default : MODULE"]:::atlasJob
    API_custom_route["API_custom_route : API_ROUTE"]:::atlasJob
```

## Component Details
- **medusa-starter-default** (`package.json`): MODULE
- **API_custom_route** (`src/api/admin/custom/route.ts`): API_ROUTE
- **API_custom_route** (`src/api/store/custom/route.ts`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (64.26/100)
- **Technical Debt Score**: 35.74
- **Estimated Remediation Effort**: 66.23h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.10, max_cc=6, duplication=81.50%, dead_code=0 |
| Dependency Health | `B` | 82.37 | 0.15 | dependencies=19, outdated=0, vulnerable=1, has_lockfile=False |
| Maintainability | `B` | 89.00 | 0.15 | avg_cognitive=1.10, max_cognitive=5, fitness_violations=1, oversized_files=1 |
| Pipeline Health | `B` | 87.00 | 0.15 | workflows=4, operational_antipatterns=6, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=17, secrets=0, pipeline_security_findings=12 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (81.5) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 19 | **Vulnerabilities**: 17 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4r4m-qw57-chr8`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-859w-5945-r5v3`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-93m4-6634-74q7`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9jrq-w75r-8gcw`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fx2h-pf6j-xcff`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g4jq-h2w9-997c`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jqfw-vq24-v9c3`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-p4f5-76q4-ffq7`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r825-w8mm-5pxw`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rq7h-c2jc-7f22`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v6wh-96g9-6wx3`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-x574-m823-4x7w`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xcj6-pq6g-qj4x`** `vite` `5.4.14` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@medusajs/admin-sdk` `2.18.0` (npm, `package.json`)
- `@medusajs/cli` `2.18.0` (npm, `package.json`)
- `@medusajs/framework` `2.18.0` (npm, `package.json`)
- `@medusajs/medusa` `2.18.0` (npm, `package.json`)
- `@medusajs/test-utils` `2.18.0` (npm, `package.json`)
- `@swc/core` `1.7.28` (npm, `package.json`)
- `@swc/jest` `0.2.36` (npm, `package.json`)
- `@types/jest` `29.5.13` (npm, `package.json`)
- `@types/node` `20.12.11` (npm, `package.json`)
- `@types/react` `18.3.2` (npm, `package.json`)
- `@types/react-dom` `18.2.25` (npm, `package.json`)
- `jest` `29.7.0` (npm, `package.json`)
- `prop-types` `15.8.1` (npm, `package.json`)
- `react` `18.3.1` (npm, `package.json`)
- `react-dom` `18.3.1` (npm, `package.json`)
- `ts-node` `10.9.2` (npm, `package.json`)
- `typescript` `5.6.2` (npm, `package.json`)
- `vite` `5.4.14` (npm, `package.json`)
- `yalc` `1.0.0-pre.53` (npm, `package.json`)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — medusajs/medusa-starter-default
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["medusajs/medusa-starter-default (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_1_Update_Medusa["Update Medusa (1 jobs)"]
      direction TB
      wf_1_Update_Medusa(["Trigger: Update Medusa"]):::atlasWorkflow
      job_1_update["update"]:::atlasJob
      wf_1_Update_Medusa --> job_1_update
    end
    pipeline_root --> wf_1_Update_Medusa
    subgraph sg_wf_2_Update_Preview_Dependencies__feat_ci_["Update Preview Dependencies (feat/ci) (1 jobs)"]
      direction TB
      wf_2_Update_Preview_Dependencies__feat_ci_(["Trigger: Update Preview Dependencies (feat/ci)"]):::atlasWorkflow
      job_2_update["update"]:::atlasJob
      wf_2_Update_Preview_Dependencies__feat_ci_ --> job_2_update
    end
    pipeline_root --> wf_2_Update_Preview_Dependencies__feat_ci_
    subgraph sg_wf_3_Update_Preview_Dependencies__master_["Update Preview Dependencies (master) (1 jobs)"]
      direction TB
      wf_3_Update_Preview_Dependencies__master_(["Trigger: Update Preview Dependencies (master)"]):::atlasWorkflow
      job_3_update["update"]:::atlasJob
      wf_3_Update_Preview_Dependencies__master_ --> job_3_update
    end
    pipeline_root --> wf_3_Update_Preview_Dependencies__master_
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (1 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Test_CLI["Test CLI (3 jobs)"]
      direction TB
      wf_0_Test_CLI(["Trigger: Test CLI"]):::atlasWorkflow
      job_0_test_cli_yarn["test-cli-yarn"]:::atlasJob
      job_0_test_cli_npm["test-cli-npm"]:::atlasJob
      job_0_test_cli_pnpm["test-cli-pnpm"]:::atlasJob
      wf_0_Test_CLI --> job_0_test_cli_yarn
      wf_0_Test_CLI --> job_0_test_cli_npm
      wf_0_Test_CLI --> job_0_test_cli_pnpm
    end
    pipeline_root --> wf_0_Test_CLI
  end
```
