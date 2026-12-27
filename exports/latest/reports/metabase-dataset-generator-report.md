---
title: Architecture — metabase/dataset-generator
description: Arc42 and Pipeline report for metabase/dataset-generator
---

# Repository Architecture Analysis: metabase/dataset-generator

## Metadata
- **SHA**: `bcd0f707c80c7c5b8b8116a937cf3c4a42489017`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 9.41
- **avg_cyclomatic_complexity**: 7.4
- **component_count**: 12
- **dead_code_count**: 2
- **dead_code_symbols**: 2 entry(ies)
- **duplication_pct**: 73.57
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 37
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 7361
- **max_cognitive_complexity**: 84
- **max_cyclomatic_complexity**: 50
- **sloc**: 6367

# Architecture: metabase/dataset-generator

## Context
- **Repository**: `metabase/dataset-generator`
- **SHA**: `bcd0f707c80c7c5b8b8116a937cf3c4a42489017`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — metabase/dataset-generator
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    dataset_generator["dataset-generator : MODULE"]:::atlasJob
    RootLayout["RootLayout : UI_COMPONENT"]:::atlasJob
    Home["Home : UI_COMPONENT"]:::atlasJob
    API_clear_route["API_clear_route : API_ROUTE"]:::atlasJob
    API_stats_route["API_stats_route : API_ROUTE"]:::atlasJob
    API_generate_route["API_generate_route : API_ROUTE"]:::atlasJob
    API_start_route["API_start_route : API_ROUTE"]:::atlasJob
    API_status_route["API_status_route : API_ROUTE"]:::atlasJob
    API_stop_route["API_stop_route : API_ROUTE"]:::atlasJob
    DataTable["DataTable : UI_COMPONENT"]:::atlasJob
    ExportButtons["ExportButtons : UI_COMPONENT"]:::atlasJob
    MultiSelect["MultiSelect : UI_COMPONENT"]:::atlasJob
    repo_root(["metabase/dataset-generator"]):::atlasRoot
    repo_root --> API_clear_route
    repo_root --> API_generate_route
    repo_root --> API_start_route
    repo_root --> API_stats_route
    repo_root --> API_status_route
    repo_root --> API_stop_route
    repo_root --> DataTable
    repo_root --> ExportButtons
    repo_root --> Home
    repo_root --> MultiSelect
    repo_root --> RootLayout
    repo_root --> dataset_generator
```

## Component Details
- **dataset-generator** (`package.json`): MODULE
- **RootLayout** (`app/layout.tsx`): UI_COMPONENT
- **Home** (`app/page.tsx`): UI_COMPONENT
- **API_clear_route** (`app/api/cache/clear/route.ts`): API_ROUTE
- **API_stats_route** (`app/api/cache/stats/route.ts`): API_ROUTE
- **API_generate_route** (`app/api/generate/route.ts`): API_ROUTE
- **API_start_route** (`app/api/metabase/start/route.ts`): API_ROUTE
- **API_status_route** (`app/api/metabase/status/route.ts`): API_ROUTE
- **API_stop_route** (`app/api/metabase/stop/route.ts`): API_ROUTE
- **DataTable** (`components/DataTable.tsx`): UI_COMPONENT
- **ExportButtons** (`components/ExportButtons.tsx`): UI_COMPONENT
- **MultiSelect** (`components/ui/select.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (35.82/100)
- **Technical Debt Score**: 64.18
- **Estimated Remediation Effort**: 191.26h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 28.40 | 0.20 | avg_cc=7.40, max_cc=50, duplication=73.57%, dead_code=2 |
| Dependency Health | `A` | 97.17 | 0.15 | dependencies=566, outdated=0, vulnerable=32, has_lockfile=True |
| Maintainability | `F` | 23.77 | 0.15 | avg_cognitive=9.41, max_cognitive=84, fitness_violations=3, oversized_files=5 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=148, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (73.57) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (84.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (50.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 566 | **Vulnerabilities**: 148 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-26pv-57r2-4g6r`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26pv-57r2-4g6r`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35jp-ww65-95wh`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-35jp-ww65-95wh`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.4.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g43-6gmg-66jw`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g43-6gmg-66jw`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3p68-rc4w-qgx5`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3p68-rc4w-qgx5`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3w6x-2g7m-8v23`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3w6x-2g7m-8v23`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-42h9-826w-cgv3`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-42h9-826w-cgv3`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-43fc-jf86-j433`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-43fc-jf86-j433`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-445q-vr5w-6q77`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-445q-vr5w-6q77`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `2.8.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4hjh-wcwx-xvwj`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4hjh-wcwx-xvwj`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5c9x-8gcm-mpgx`** `axios` `1.10.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5c9x-8gcm-mpgx`** `axios` `1.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5j98-mcp5-4vw2`** `glob` `10.4.5` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@faker-js/faker` `9.8.0` (npm, `package.json`)
- `@faker-js/faker` `9.9.0` (npm, `package-lock.json`)
- `@radix-ui/react-select` `2.2.5` (npm, `package-lock.json`)
- `@radix-ui/react-select` `2.2.5` (npm, `package.json`)
- `@radix-ui/react-slot` `1.2.3` (npm, `package-lock.json`)
- `@radix-ui/react-slot` `1.2.3` (npm, `package.json`)
- `@types/node` `20` (npm, `package.json`)
- `@types/node` `20.19.4` (npm, `package-lock.json`)
- `@types/react` `19` (npm, `package.json`)
- `@types/react` `19.1.8` (npm, `package-lock.json`)
- `@types/react-dom` `19` (npm, `package.json`)
- `@types/react-dom` `19.1.6` (npm, `package-lock.json`)
- `@vercel/analytics` `1.5.0` (npm, `package-lock.json`)
- `@vercel/analytics` `1.5.0` (npm, `package.json`)
- `autoprefixer` `10.4.21` (npm, `package-lock.json`)
- `autoprefixer` `10.4.21` (npm, `package.json`)
- `axios` `1.10.0` (npm, `package-lock.json`)
- `axios` `1.6.0` (npm, `package.json`)
- `class-variance-authority` `0.7.1` (npm, `package-lock.json`)
- `class-variance-authority` `0.7.1` (npm, `package.json`)
- `clsx` `2.1.1` (npm, `package-lock.json`)
- `clsx` `2.1.1` (npm, `package.json`)
- `dotenv` `17.2.1` (npm, `package-lock.json`)
- `dotenv` `17.2.1` (npm, `package.json`)
- `eslint` `9.29.0` (npm, `package-lock.json`)
- `eslint` `9.29.0` (npm, `package.json`)
- `eslint-config-next` `15.3.4` (npm, `package-lock.json`)
- `eslint-config-next` `15.3.4` (npm, `package.json`)
- `jszip` `3.10.1` (npm, `package-lock.json`)
- `jszip` `3.10.1` (npm, `package.json`)
- ... (+536 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_e9d130e9_cd72_46de_a298_3b58ab8df6e7["e9d130e9-cd72-46de-a298-3b58ab8df6e7"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
    end
    mod_e9d130e9_cd72_46de_a298_3b58ab8df6e7 -->|PACKAGED_BY| art_Dockerfile
    mod_e9d130e9_cd72_46de_a298_3b58ab8df6e7 -->|PACKAGED_BY| art_docker_compose_yml
```

- `e9d130e9-cd72-46de-a298-3b58ab8df6e7` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `e9d130e9-cd72-46de-a298-3b58ab8df6e7` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — metabase/dataset-generator
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
