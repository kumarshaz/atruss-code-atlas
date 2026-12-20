---
title: Architecture — langfuse/langfuse-workshop
description: Arc42 and Pipeline report for langfuse/langfuse-workshop
---

# Repository Architecture Analysis: langfuse/langfuse-workshop

## Metadata
- **SHA**: `df8f386dd6594074ca31227b811c8472d377d595`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.06
- **avg_cyclomatic_complexity**: 4.46
- **component_count**: 5
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 54.68
- **file_complexities**: 19 entry(ies)
- **files_analyzed**: 19
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 4492
- **max_cognitive_complexity**: 52
- **max_cyclomatic_complexity**: 40
- **sloc**: 3844

# Architecture: langfuse/langfuse-workshop

## Context
- **Repository**: `langfuse/langfuse-workshop`
- **SHA**: `df8f386dd6594074ca31227b811c8472d377d595`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — langfuse/langfuse-workshop
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    langfuse_dad_it_support_workshop["langfuse-dad-it-support-workshop : MODULE"]:::atlasJob
    App["App : UI_COMPONENT"]:::atlasJob
    GET_api_health["GET_api_health : API_ROUTE"]:::atlasJob
    GET_api_support_context["GET_api_support-context : API_ROUTE"]:::atlasJob
    POST_api_chat["POST_api_chat : API_ROUTE"]:::atlasJob
    repo_root(["langfuse/langfuse-workshop"]):::atlasRoot
    repo_root --> App
    repo_root --> GET_api_health
    repo_root --> GET_api_support_context
    repo_root --> POST_api_chat
    repo_root --> langfuse_dad_it_support_workshop
```

## Component Details
- **langfuse-dad-it-support-workshop** (`package.json`): MODULE
- **App** (`src/client/App.tsx`): UI_COMPONENT
- **GET_api_health** (`src/server/index.ts`): API_ROUTE
- **GET_api_support-context** (`src/server/index.ts`): API_ROUTE
- **POST_api_chat** (`src/server/index.ts`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (49.86/100)
- **Technical Debt Score**: 50.14
- **Estimated Remediation Effort**: 110.22h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 42.16 | 0.20 | avg_cc=4.46, max_cc=40, duplication=54.68%, dead_code=1 |
| Dependency Health | `A` | 97.19 | 0.15 | dependencies=427, outdated=0, vulnerable=24, has_lockfile=True |
| Maintainability | `F` | 42.00 | 0.15 | avg_cognitive=4.06, max_cognitive=52, fitness_violations=3, oversized_files=3 |
| Pipeline Health | `A` | 97.00 | 0.15 | workflows=1, operational_antipatterns=1, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=77, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (54.68) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (52.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (40.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 427 | **Vulnerabilities**: 77 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `2.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3mv9-4h5g-vhg3`** `tsup` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-45rx-2jwx-cxfr`** `@opentelemetry/propagator-jaeger` `2.7.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.15.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4r4m-qw57-chr8`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5375-pq7m-f5r2`** `@grpc/grpc-js` `1.14.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `8.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-64vr-g452-qvp3`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `8.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6pq8-jhm2-2vcw`** `qs` `6.15.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-859w-5945-r5v3`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-85hq-9rm8-3w8q`** `protobufjs` `7.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8988-4f7v-96qf`** `@opentelemetry/core` `2.7.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8g5g-mxqh-grgj`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8jhw-289h-jh2g`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-92r3-m2mg-pj97`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-93m4-6634-74q7`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-99f4-grh7-6pcq`** `@grpc/grpc-js` `1.14.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9cwx-2883-4wfx`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9jrq-w75r-8gcw`** `vite` `8.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9jrq-w75r-8gcw`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c24v-8rfc-w8vw`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c27g-q93r-2cwf`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cm5g-3pgc-8rg4`** `express` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f38q-mgvj-vph7`** `protobufjs` `7.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f596-whhp-79r4`** `@grpc/grpc-js` `1.14.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fx2h-pf6j-xcff`** `vite` `8.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fx2h-pf6j-xcff`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `8.5.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g4jq-h2w9-997c`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g53w-52xc-2j85`** `react` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@langfuse/client` `*` (npm, `package.json`)
- `@langfuse/client` `5.3.0` (npm, `package-lock.json`)
- `@langfuse/openai` `*` (npm, `package.json`)
- `@langfuse/openai` `5.3.0` (npm, `package-lock.json`)
- `@langfuse/otel` `*` (npm, `package.json`)
- `@langfuse/otel` `5.3.0` (npm, `package-lock.json`)
- `@langfuse/tracing` `*` (npm, `package.json`)
- `@langfuse/tracing` `5.3.0` (npm, `package-lock.json`)
- `@opentelemetry/sdk-node` `0.218.0` (npm, `package-lock.json`)
- `@opentelemetry/sdk-node` `0.218.0` (npm, `package.json`)
- `@types/express` `*` (npm, `package.json`)
- `@types/express` `5.0.6` (npm, `package-lock.json`)
- `@types/node` `*` (npm, `package.json`)
- `@types/node` `25.7.0` (npm, `package-lock.json`)
- `@types/react` `*` (npm, `package.json`)
- `@types/react` `19.2.14` (npm, `package-lock.json`)
- `@types/react-dom` `*` (npm, `package.json`)
- `@types/react-dom` `19.2.3` (npm, `package-lock.json`)
- `@vitejs/plugin-react` `*` (npm, `package.json`)
- `@vitejs/plugin-react` `6.0.1` (npm, `package-lock.json`)
- `concurrently` `*` (npm, `package.json`)
- `concurrently` `9.2.1` (npm, `package-lock.json`)
- `dotenv` `*` (npm, `package.json`)
- `dotenv` `17.4.2` (npm, `package-lock.json`)
- `express` `*` (npm, `package.json`)
- `express` `5.2.1` (npm, `package-lock.json`)
- `openai` `*` (npm, `package.json`)
- `openai` `6.38.0` (npm, `package-lock.json`)
- `react` `*` (npm, `package.json`)
- `react` `19.2.6` (npm, `package-lock.json`)
- ... (+397 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_df7a5615_5d37_4059_9e25_63a8f87f5d85["df7a5615-5d37-4059-9e25-63a8f87f5d85"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_sync_checkpoints_yml_sync["sync-checkpoints.yml#sync"]:::atlasJob
    end
    mod_df7a5615_5d37_4059_9e25_63a8f87f5d85 -->|BUILT_BY| job_sync_checkpoints_yml_sync
```

- `df7a5615-5d37-4059-9e25-63a8f87f5d85` (code_module) --[BUILT_BY]--> `sync-checkpoints.yml#sync` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — langfuse/langfuse-workshop
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph Sync_checkpoint_tags_0["Sync checkpoint tags"]
    direction TB
    0_sync["sync"]:::atlasJob
  end
```
