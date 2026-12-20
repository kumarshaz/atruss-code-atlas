---
title: Architecture — directus/rstore
description: Arc42 and Pipeline report for directus/rstore
---

# Repository Architecture Analysis: directus/rstore

## Metadata
- **SHA**: `e854317796d8bd136fef85476625373c09671152`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.7
- **avg_cyclomatic_complexity**: 3.24
- **component_count**: 46
- **dead_code_count**: 14
- **dead_code_symbols**: 14 entry(ies)
- **duplication_pct**: 80.53
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 1268
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 126321
- **max_cognitive_complexity**: 358
- **max_cyclomatic_complexity**: 50
- **sloc**: 99033
- **test_file_count**: 547

# Architecture: directus/rstore

## Context
- **Repository**: `directus/rstore`
- **SHA**: `e854317796d8bd136fef85476625373c09671152`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — directus/rstore
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["directus/rstore (46 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (45)"]
      direction TB
      dir_0_packages["packages (45)"]:::atlasCategory
      sub_0_0_vue["vue (12)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_vue
      sub_0_1_nuxt["nuxt (5)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_nuxt
      sub_0_2_drizzle["drizzle (3)"]:::atlasWorkflow
      dir_0_packages --> sub_0_2_drizzle
      sub_0_more["+20 more submodules (25)"]:::atlasMore
      dir_0_packages --> sub_0_more
    end
    repo_root --> dir_0_packages
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
```

## Component Details
- **datastore-monorepo** (`package.json`): MODULE
- **@rstore/connector-toolkit** (`packages/connector-toolkit/package.json`): MODULE
- **@rstore/core** (`packages/core/package.json`): MODULE
- **@rstore/devtools** (`packages/devtools/package.json`): MODULE
- **@rstore/directus** (`packages/directus/package.json`): MODULE
- **@rstore/drizzle** (`packages/drizzle/package.json`): MODULE
- **@rstore/monospace** (`packages/monospace/package.json`): MODULE
- **@rstore/nuxt** (`packages/nuxt/package.json`): MODULE
- **basic** (`packages/nuxt/test/fixtures/basic/package.json`): MODULE
- **rstore-devtools-nuxt-fixture** (`packages/nuxt/test/fixtures/devtools/package.json`): MODULE
- **rstore-devtools-disabled-fixture** (`packages/nuxt/test/fixtures/devtools-disabled/package.json`): MODULE
- **rstore-devtools-exclusion-fixture** (`packages/nuxt/test/fixtures/devtools-exclusion/package.json`): MODULE
- **@rstore/nuxt-directus** (`packages/nuxt-directus/package.json`): MODULE
- **basic** (`packages/nuxt-directus/test/fixtures/basic/package.json`): MODULE
- **@rstore/nuxt-drizzle** (`packages/nuxt-drizzle/package.json`): MODULE
- **basic** (`packages/nuxt-drizzle/test/fixtures/basic/package.json`): MODULE
- **@rstore/nuxt-monospace** (`packages/nuxt-monospace/package.json`): MODULE
- **nuxt-monospace-playground** (`packages/nuxt-monospace/playground/package.json`): MODULE
- **basic** (`packages/nuxt-monospace/test/fixtures/basic/package.json`): MODULE
- **@rstore/nuxt-multiplayer** (`packages/nuxt-multiplayer/package.json`): MODULE
- **@rstore/nuxt-multiplayer-server** (`packages/nuxt-multiplayer-server/package.json`): MODULE
- **@rstore/offline** (`packages/offline/package.json`): MODULE
- **rstore-playground** (`packages/playground/package.json`): MODULE
- **rstore-drizzle-playground** (`packages/playground-drizzle/package.json`): MODULE
- **rstore-playground-drizzle-2** (`packages/playground-drizzle-2/package.json`): MODULE
- **rstore-drizzle-vite-playground** (`packages/playground-drizzle-vite/package.json`): MODULE
- **rstore-nuxt-directus-playground** (`packages/playground-nuxt-directus/package.json`): MODULE
- **rstore-playground-ws-server** (`packages/playground-ws-server/package.json`): MODULE
- **@rstore/shared** (`packages/shared/package.json`): MODULE
- **@rstore/vite-directus** (`packages/vite-directus/package.json`): MODULE
- **@rstore/vite-monospace** (`packages/vite-monospace/package.json`): MODULE
- **@rstore/vue** (`packages/vue/package.json`): MODULE
- **GET_api_rstore_:collection** (`packages/drizzle/test/search-query.test.ts`): API_ROUTE
- **GET_api_rstore_:collection_:key** (`packages/drizzle/test/search-query.test.ts`): API_ROUTE
- **PeerIdentityStore** (`packages/nuxt-multiplayer-server/src/runtime/server/identity.ts`): SERVICE
- **QUICK_PROFILE** (`packages/vue/benchmark/profiles.ts`): UI_COMPONENT (deps: BLOG_SCHEMA, TODO_SCHEMA, VENUE_SCHEMA)
- **FULL_PROFILE** (`packages/vue/benchmark/profiles.ts`): UI_COMPONENT (deps: BLOG_SCHEMA, TODO_SCHEMA, VENUE_SCHEMA)
- **DECOMPOSITION_PROFILE** (`packages/vue/benchmark/profiles.ts`): UI_COMPONENT (deps: BLOG_SCHEMA, TODO_SCHEMA, VENUE_SCHEMA)
- **WRITE_DECOMPOSITION_PROFILE** (`packages/vue/benchmark/profiles.ts`): UI_COMPONENT (deps: BLOG_SCHEMA, TODO_SCHEMA, VENUE_SCHEMA)
- **READ_REGRESSION_PROFILE** (`packages/vue/benchmark/profiles.ts`): UI_COMPONENT (deps: BLOG_SCHEMA, TODO_SCHEMA, VENUE_SCHEMA)
- **TODO_SCHEMA** (`packages/vue/benchmark/scenario-harness.ts`): UI_COMPONENT
- **BLOG_SCHEMA** (`packages/vue/benchmark/scenario-harness.ts`): UI_COMPONENT
- **VENUE_SCHEMA** (`packages/vue/benchmark/scenario-harness.ts`): UI_COMPONENT
- **QUICK_MEMORY_PROFILE** (`packages/vue/benchmark/memory/profiles.ts`): UI_COMPONENT
- **FULL_MEMORY_PROFILE** (`packages/vue/benchmark/memory/profiles.ts`): UI_COMPONENT
- **API_api_index** (`packages/vue/src/api/index.ts`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (47.23/100)
- **Technical Debt Score**: 52.77
- **Estimated Remediation Effort**: 928.80h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 29.04 | 0.20 | avg_cc=3.24, max_cc=50, duplication=80.53%, dead_code=14 |
| Dependency Health | `A` | 96.13 | 0.15 | dependencies=2040, outdated=0, vulnerable=158, has_lockfile=True |
| Maintainability | `F` | 52.00 | 0.15 | avg_cognitive=3.70, max_cognitive=358, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `F` | 58.00 | 0.15 | workflows=4, operational_antipatterns=10, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=866, secrets=0, pipeline_security_findings=12 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (80.53) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (358.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (50.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@rstore/connector-toolkit** (`packages/connector-toolkit`, react_ts_js, pnpm)
- **@rstore/core** (`packages/core`, react_ts_js, pnpm) -> internal deps: `@rstore/shared`
- **@rstore/devtools** (`packages/devtools`, react_ts_js, pnpm) -> internal deps: `@rstore/core, @rstore/shared, @rstore/vue`
- **@rstore/directus** (`packages/directus`, react_ts_js, pnpm) -> internal deps: `@rstore/connector-toolkit, @rstore/core, @rstore/shared`
- **@rstore/drizzle** (`packages/drizzle`, react_ts_js, pnpm) -> internal deps: `@rstore/connector-toolkit, @rstore/core, @rstore/shared, @rstore/vue`
- **@rstore/monospace** (`packages/monospace`, react_ts_js, pnpm) -> internal deps: `@rstore/connector-toolkit, @rstore/core, @rstore/shared`
- **@rstore/nuxt** (`packages/nuxt`, react_ts_js, pnpm) -> internal deps: `@rstore/devtools, @rstore/shared, @rstore/vue`
- **@rstore/nuxt-directus** (`packages/nuxt-directus`, react_ts_js, pnpm) -> internal deps: `@rstore/directus, @rstore/nuxt, @rstore/shared, @rstore/vue`
- **@rstore/nuxt-drizzle** (`packages/nuxt-drizzle`, react_ts_js, pnpm) -> internal deps: `@rstore/drizzle, @rstore/nuxt, @rstore/offline, @rstore/shared, @rstore/vue`
- **@rstore/nuxt-monospace** (`packages/nuxt-monospace`, react_ts_js, pnpm) -> internal deps: `@rstore/monospace, @rstore/nuxt, @rstore/shared, @rstore/vue`
- **@rstore/nuxt-multiplayer** (`packages/nuxt-multiplayer`, react_ts_js, pnpm) -> internal deps: `@rstore/core, @rstore/shared`
- **@rstore/nuxt-multiplayer-server** (`packages/nuxt-multiplayer-server`, react_ts_js, pnpm) -> internal deps: `@rstore/shared`
- **@rstore/offline** (`packages/offline`, react_ts_js, pnpm) -> internal deps: `@rstore/core, @rstore/shared`
- **rstore-playground** (`packages/playground`, react_ts_js, pnpm) -> internal deps: `@rstore/devtools, @rstore/nuxt, @rstore/nuxt-multiplayer, @rstore/shared, @rstore/vue`
- **rstore-drizzle-playground** (`packages/playground-drizzle`, react_ts_js, pnpm) -> internal deps: `@rstore/nuxt-drizzle`
- **rstore-playground-drizzle-2** (`packages/playground-drizzle-2`, react_ts_js, pnpm) -> internal deps: `@rstore/nuxt, @rstore/nuxt-drizzle`
- **rstore-drizzle-vite-playground** (`packages/playground-drizzle-vite`, react_ts_js, pnpm) -> internal deps: `@rstore/drizzle, @rstore/vue`
- **rstore-nuxt-directus-playground** (`packages/playground-nuxt-directus`, react_ts_js, pnpm) -> internal deps: `@rstore/nuxt-directus`
- **rstore-playground-ws-server** (`packages/playground-ws-server`, react_ts_js, pnpm)
- **@rstore/shared** (`packages/shared`, react_ts_js, pnpm)
- **@rstore/vite-directus** (`packages/vite-directus`, react_ts_js, pnpm) -> internal deps: `@rstore/connector-toolkit, @rstore/directus`
- **@rstore/vite-monospace** (`packages/vite-monospace`, react_ts_js, pnpm) -> internal deps: `@rstore/connector-toolkit, @rstore/monospace`
- **@rstore/vue** (`packages/vue`, react_ts_js, pnpm) -> internal deps: `@rstore/core, @rstore/shared`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2040 | **Vulnerabilities**: 866 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25mm-r35j-6hgm`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-279x-mwfv-vcqv`** `@nuxt/devtools` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-279x-mwfv-vcqv`** `@nuxt/devtools` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-279x-mwfv-vcqv`** `@nuxt/devtools` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-279x-mwfv-vcqv`** `@nuxt/devtools` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-279x-mwfv-vcqv`** `@nuxt/devtools` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-279x-mwfv-vcqv`** `@nuxt/devtools` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-279x-mwfv-vcqv`** `@nuxt/devtools` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-279x-mwfv-vcqv`** `@nuxt/devtools` `2.7.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g46-22mc-6gwp`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `5.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `8.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjp-6q6p-2qxm`** `undici` `5.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vgq-wchc-25w7`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-343g-5v7x-x325`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-343g-5v7x-x325`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-345p-7cg4-v4c7`** `@modelcontextprotocol/sdk` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@akryum/sheep` `*` (npm, `package.json`)
- `@akryum/sheep` `0.5.2` (npm, `pnpm-lock.yaml`)
- `@antfu/eslint-config` `*` (npm, `package.json`)
- `@antfu/eslint-config` `6.7.3` (npm, `pnpm-lock.yaml`)
- `@arethetypeswrong/cli` `*` (npm, `package.json`)
- `@arethetypeswrong/cli` `0.18.5` (npm, `pnpm-lock.yaml`)
- `@devframes/agentic` `*` (npm, `packages/devtools/package.json`)
- `@devframes/agentic` `1.2.2` (npm, `pnpm-lock.yaml`)
- `@directus/sdk` `19.0.1` (npm, `packages/directus/package.json`)
- `@directus/sdk` `19.0.1` (npm, `packages/playground-nuxt-directus/package.json`)
- `@directus/sdk` `19.1.0` (npm, `pnpm-lock.yaml`)
- `@faker-js/faker` `*` (npm, `packages/playground-drizzle-2/package.json`)
- `@faker-js/faker` `*` (npm, `packages/playground/package.json`)
- `@faker-js/faker` `9.9.0` (npm, `pnpm-lock.yaml`)
- `@fontsource-variable/inter` `*` (npm, `package.json`)
- `@fontsource-variable/inter` `5.3.1` (npm, `pnpm-lock.yaml`)
- `@fontsource-variable/jetbrains-mono` `*` (npm, `package.json`)
- `@fontsource-variable/jetbrains-mono` `5.3.1` (npm, `pnpm-lock.yaml`)
- `@iconify-json/lucide` `*` (npm, `package.json`)
- `@iconify-json/lucide` `*` (npm, `packages/nuxt/package.json`)
- `@iconify-json/lucide` `*` (npm, `packages/playground-drizzle/package.json`)
- `@iconify-json/lucide` `*` (npm, `packages/playground-nuxt-directus/package.json`)
- `@iconify-json/lucide` `1.2.130` (npm, `pnpm-lock.yaml`)
- `@iconify-json/simple-icons` `*` (npm, `packages/playground-drizzle/package.json`)
- `@iconify-json/simple-icons` `*` (npm, `packages/playground-nuxt-directus/package.json`)
- `@iconify-json/simple-icons` `1.2.95` (npm, `pnpm-lock.yaml`)
- `@iconify/vue` `*` (npm, `package.json`)
- `@iconify/vue` `5.0.1` (npm, `pnpm-lock.yaml`)
- `@libsql/client` `*` (npm, `packages/playground-drizzle-2/package.json`)
- `@libsql/client` `*` (npm, `packages/playground-drizzle-vite/package.json`)
- ... (+2010 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_packages_nuxt_drizzle_src_runtime_server["packages/nuxt-drizzle/src/runtime/server"]:::atlasCategory
        mod_packages_nuxt_src_runtime_server["packages/nuxt/src/runtime/server"]:::atlasCategory
        mod_packages_playground_drizzle_server["packages/playground-drizzle/server"]:::atlasCategory
        mod_packages_playground_nuxt_directus["packages/playground-nuxt-directus"]:::atlasCategory
        mod_packages_playground_server["packages/playground/server"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_packages_playground_nuxt_directus_docker_compose_e2e_yml["packages/playground-nuxt-directus/docker-compose.e2e.yml"]:::atlasWorkflow
    end
    mod_packages_nuxt_drizzle_src_runtime_server -->|PACKAGED_BY| art_packages_playground_nuxt_directus_docker_compose_e2e_yml
    mod_packages_nuxt_src_runtime_server -->|PACKAGED_BY| art_packages_playground_nuxt_directus_docker_compose_e2e_yml
    mod_packages_playground_drizzle_server -->|PACKAGED_BY| art_packages_playground_nuxt_directus_docker_compose_e2e_yml
    mod_packages_playground_nuxt_directus -->|PACKAGED_BY| art_packages_playground_nuxt_directus_docker_compose_e2e_yml
    mod_packages_playground_server -->|PACKAGED_BY| art_packages_playground_nuxt_directus_docker_compose_e2e_yml
```

- `packages/nuxt-drizzle/src/runtime/server` (code_module) --[PACKAGED_BY]--> `packages/playground-nuxt-directus/docker-compose.e2e.yml` (container)
- `packages/nuxt/src/runtime/server` (code_module) --[PACKAGED_BY]--> `packages/playground-nuxt-directus/docker-compose.e2e.yml` (container)
- `packages/playground-drizzle/server` (code_module) --[PACKAGED_BY]--> `packages/playground-nuxt-directus/docker-compose.e2e.yml` (container)
- `packages/playground-nuxt-directus` (code_module) --[PACKAGED_BY]--> `packages/playground-nuxt-directus/docker-compose.e2e.yml` (container)
- `packages/playground/server` (code_module) --[PACKAGED_BY]--> `packages/playground-nuxt-directus/docker-compose.e2e.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — directus/rstore
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["directus/rstore (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_0_ci["ci (6 jobs)"]
      direction TB
      wf_0_ci(["Trigger: ci"]):::atlasWorkflow
      job_0_lint["lint"]:::atlasJob
      job_0_typecheck["typecheck"]:::atlasJob
      job_0_unit_test["unit-test"]:::atlasJob
      wf_0_ci --> job_0_lint
      wf_0_ci --> job_0_typecheck
      wf_0_ci --> job_0_unit_test
    end
    pipeline_root --> wf_0_ci
    subgraph sg_wf_2_Check_PR_title["Check PR title (1 jobs)"]
      direction TB
      wf_2_Check_PR_title(["Trigger: Check PR title"]):::atlasWorkflow
      job_2_check_title["check-title"]:::atlasJob
      wf_2_Check_PR_title --> job_2_check_title
    end
    pipeline_root --> wf_2_Check_PR_title
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Publish_Nightlies["Publish Nightlies (1 jobs)"]
      direction TB
      wf_1_Publish_Nightlies(["Trigger: Publish Nightlies"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      wf_1_Publish_Nightlies --> job_1_build
    end
    pipeline_root --> wf_1_Publish_Nightlies
    subgraph sg_wf_3_Create_release["Create release (1 jobs)"]
      direction TB
      wf_3_Create_release(["Trigger: Create release"]):::atlasWorkflow
      job_3_build["build"]:::atlasJob
      wf_3_Create_release --> job_3_build
    end
    pipeline_root --> wf_3_Create_release
  end
```
