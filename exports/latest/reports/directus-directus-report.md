---
title: Architecture — directus/directus
description: Arc42 and Pipeline report for directus/directus
---

# Repository Architecture Analysis: directus/directus

## Metadata
- **SHA**: `4856582eec1ea426f115b79a875c44c819fe0b9d`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 5.16
- **avg_cyclomatic_complexity**: 4.24
- **component_count**: 437
- **dead_code_count**: 65
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 87.74
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 3487
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 425901
- **max_cognitive_complexity**: 348
- **max_cyclomatic_complexity**: 81
- **sloc**: 336702
- **test_file_count**: 1379

# Architecture: directus/directus

## Context
- **Repository**: `directus/directus`
- **SHA**: `4856582eec1ea426f115b79a875c44c819fe0b9d`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — directus/directus
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["directus/directus (437 components)"]):::atlasRoot
    subgraph sg_dir_0_api["api (389)"]
      direction TB
      dir_0_api["api (389)"]:::atlasCategory
      sub_0_0_src["src (388)"]:::atlasWorkflow
      dir_0_api --> sub_0_0_src
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_api --> sub_0_1__module_root_
    end
    repo_root --> dir_0_api
    subgraph sg_dir_1_packages["packages (37)"]
      direction TB
      dir_1_packages["packages (37)"]:::atlasCategory
      sub_1_0_extensions_sdk["extensions-sdk (3)"]:::atlasWorkflow
      dir_1_packages --> sub_1_0_extensions_sdk
      sub_1_1_memory["memory (2)"]:::atlasWorkflow
      dir_1_packages --> sub_1_1_memory
      sub_1_2_visual_editing["visual-editing (2)"]:::atlasWorkflow
      dir_1_packages --> sub_1_2_visual_editing
      sub_1_more["+30 more submodules (30)"]:::atlasMore
      dir_1_packages --> sub_1_more
    end
    repo_root --> dir_1_packages
    dir_2_tests["tests (7)"]:::atlasCategory
    repo_root --> dir_2_tests
    dir_3__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_3__root_
    dir_4_app["app (1)"]:::atlasCategory
    repo_root --> dir_4_app
    dir_other_modules["+2 more modules (2)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 437 across 7 module group(s):

- **Module `api`** (389 components — API_ROUTE: 342, SERVICE: 46, MODULE: 1)
- **Module `packages`** (37 components — MODULE: 33, API_ROUTE: 2, SERVICE: 1)
- **Module `tests`** (7 components — MODULE: 5, API_ROUTE: 2)
- **Module `(root)`** (1 components — MODULE: 1)
- **Module `app`** (1 components — MODULE: 1)
- **Module `directus`** (1 components — MODULE: 1)
- **Module `sdk`** (1 components — MODULE: 1)

- **@directus/ai** (`packages/ai/package.json`): MODULE
- **@directus/api** (`api/package.json`): MODULE
- **@directus/app** (`app/package.json`): MODULE
- **@directus/cli** (`packages/cli/package.json`): MODULE
- **@directus/composables** (`packages/composables/package.json`): MODULE
- **@directus/constants** (`packages/constants/package.json`): MODULE
- **@directus/env** (`packages/env/package.json`): MODULE
- **@directus/errors** (`packages/errors/package.json`): MODULE
- **@directus/extensions** (`packages/extensions/package.json`): MODULE
- **@directus/extensions-registry** (`packages/extensions-registry/package.json`): MODULE
- **@directus/extensions-sdk** (`packages/extensions-sdk/package.json`): MODULE
- **@directus/format-title** (`packages/format-title/package.json`): MODULE
- **@directus/memory** (`packages/memory/package.json`): MODULE
- **@directus/pressure** (`packages/pressure/package.json`): MODULE
- **@directus/release-notes-generator** (`packages/release-notes-generator/package.json`): MODULE
- **@directus/sandbox** (`tests/sandbox/package.json`): MODULE
- **@directus/schema** (`packages/schema/package.json`): MODULE
- **@directus/schema-builder** (`packages/schema-builder/package.json`): MODULE
- **@directus/sdk** (`sdk/package.json`): MODULE
- **@directus/specs** (`packages/specs/package.json`): MODULE
- **@directus/storage** (`packages/storage/package.json`): MODULE
- **@directus/storage-driver-azure** (`packages/storage-driver-azure/package.json`): MODULE
- **@directus/storage-driver-cloudinary** (`packages/storage-driver-cloudinary/package.json`): MODULE
- **@directus/storage-driver-gcs** (`packages/storage-driver-gcs/package.json`): MODULE
- **@directus/storage-driver-local** (`packages/storage-driver-local/package.json`): MODULE
- **@directus/storage-driver-s3** (`packages/storage-driver-s3/package.json`): MODULE
- **@directus/storage-driver-supabase** (`packages/storage-driver-supabase/package.json`): MODULE
- **@directus/stores** (`packages/stores/package.json`): MODULE
- **@directus/system-data** (`packages/system-data/package.json`): MODULE
- **@directus/themes** (`packages/themes/package.json`): MODULE
- **@directus/types** (`packages/types/package.json`): MODULE
- **@directus/update-check** (`packages/update-check/package.json`): MODULE
- **@directus/utils** (`packages/utils/package.json`): MODULE
- **@directus/validation** (`packages/validation/package.json`): MODULE
- **@directus/visual-editing** (`packages/visual-editing/package.json`): MODULE
- **API_adapters_index** (`api/src/ai/files/adapters/index.ts`): API_ROUTE
- **API_ai-image_index** (`api/src/operations/ai-image/index.ts`): API_ROUTE
- **API_ai-text_index** (`api/src/operations/ai-text/index.ts`): API_ROUTE
- **API_apply-query_index** (`api/src/database/run-ast/lib/apply-query/index.ts`): API_ROUTE
- **API_assets_index** (`api/src/ai/tools/assets/index.ts`): API_ROUTE
- **API_bootstrap_index** (`api/src/cli/commands/bootstrap/index.ts`): API_ROUTE
- **API_bus_index** (`api/src/bus/index.ts`): API_ROUTE
- **API_capabilities_index** (`api/src/database/helpers/capabilities/index.ts`): API_ROUTE
- **API_cli_index** (`api/src/cli/index.ts`): API_ROUTE
- **API_collections_index** (`api/src/ai/tools/collections/index.ts`): API_ROUTE
- **API_condition_index** (`api/src/operations/condition/index.ts`): API_ROUTE
- **API_controllers_index** (`api/src/websocket/controllers/index.ts`): API_ROUTE
- **API_count_index** (`api/src/cli/commands/count/index.ts`): API_ROUTE
- **API_create-env_index** (`api/src/cli/utils/create-env/index.ts`): API_ROUTE
- **API_database_index** (`api/src/database/index.ts`): API_ROUTE
- **API_date_index** (`api/src/database/helpers/date/index.ts`): API_ROUTE
- **API_deployment_index** (`api/src/deployment/index.ts`): API_ROUTE
- **API_devtools_index** (`api/src/ai/devtools/index.ts`): API_ROUTE
- **API_drivers_index** (`api/src/auth/drivers/index.ts`): API_ROUTE
- **API_drivers_index** (`api/src/deployment/drivers/index.ts`): API_ROUTE
- **API_errors_index** (`api/src/services/graphql/errors/index.ts`): API_ROUTE
- **API_exec_index** (`api/src/operations/exec/index.ts`): API_ROUTE
- **API_extensions_index** (`api/src/extensions/index.ts`): API_ROUTE
- **API_fields_index** (`api/src/ai/tools/fields/index.ts`): API_ROUTE
- **API_files_index** (`api/src/ai/tools/files/index.ts`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (34.37/100)
- **Technical Debt Score**: 65.63
- **Estimated Remediation Effort**: 1271.71h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 25.04 | 0.20 | avg_cc=4.24, max_cc=81, duplication=87.74%, dead_code=65 |
| Dependency Health | `C` | 73.20 | 0.15 | dependencies=763, outdated=0, vulnerable=180, has_lockfile=False |
| Maintainability | `F` | 36.52 | 0.15 | avg_cognitive=5.16, max_cognitive=348, fitness_violations=3, oversized_files=17 |
| Pipeline Health | `F` | 16.00 | 0.15 | workflows=18, operational_antipatterns=24, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=1125, secrets=0, pipeline_security_findings=36 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (87.74) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (348.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (81.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@directus/api** (`api`, react_ts_js, pnpm) -> internal deps: `@directus/ai, @directus/app, @directus/constants, @directus/env, @directus/errors, @directus/extensions, @directus/extensions-registry, @directus/format-title, @directus/memory, @directus/pressure, @directus/schema, @directus/schema-builder, @directus/specs, @directus/storage, @directus/storage-driver-azure, @directus/storage-driver-cloudinary, @directus/storage-driver-gcs, @directus/storage-driver-local, @directus/storage-driver-s3, @directus/storage-driver-supabase, @directus/system-data, @directus/types, @directus/utils, @directus/validation, directus`
- **@directus/app** (`app`, react_ts_js, pnpm) -> internal deps: `@directus/ai, @directus/composables, @directus/constants, @directus/errors, @directus/extensions, @directus/extensions-registry, @directus/extensions-sdk, @directus/format-title, @directus/sdk, @directus/stores, @directus/system-data, @directus/themes, @directus/types, @directus/utils, @directus/validation, @directus/visual-editing`
- **directus** (`directus`, react_ts_js, pnpm) -> internal deps: `@directus/api, @directus/update-check`
- **@directus/ai** (`packages/ai`, react_ts_js, pnpm)
- **@directus/cli** (`packages/cli`, react_ts_js, pnpm) -> internal deps: `@directus/sdk, @directus/system-data, @directus/types`
- **@directus/composables** (`packages/composables`, react_ts_js, pnpm) -> internal deps: `@directus/constants, @directus/sdk, @directus/types, @directus/utils`
- **@directus/constants** (`packages/constants`, react_ts_js, pnpm)
- **create-directus-extension** (`packages/create-directus-extension`, react_ts_js, pnpm) -> internal deps: `@directus/extensions, @directus/extensions-sdk`
- **create-directus-project** (`packages/create-directus-project`, react_ts_js, pnpm)
- **@directus/env** (`packages/env`, react_ts_js, pnpm) -> internal deps: `@directus/constants, @directus/utils`
- **@directus/errors** (`packages/errors`, react_ts_js, pnpm) -> internal deps: `@directus/types`
- **@directus/extensions** (`packages/extensions`, react_ts_js, pnpm) -> internal deps: `@directus/constants, @directus/types, @directus/utils`
- **@directus/extensions-registry** (`packages/extensions-registry`, react_ts_js, pnpm) -> internal deps: `@directus/constants, @directus/errors, @directus/types`
- **@directus/extensions-sdk** (`packages/extensions-sdk`, react_ts_js, pnpm) -> internal deps: `@directus/composables, @directus/constants, @directus/extensions, @directus/themes, @directus/types, @directus/utils`
- **@directus/format-title** (`packages/format-title`, react_ts_js, pnpm)
- **@directus/memory** (`packages/memory`, react_ts_js, pnpm) -> internal deps: `@directus/errors, @directus/utils`
- **@directus/pressure** (`packages/pressure`, react_ts_js, pnpm) -> internal deps: `@directus/utils`
- **@directus/release-notes-generator** (`packages/release-notes-generator`, react_ts_js, pnpm)
- **@directus/schema** (`packages/schema`, react_ts_js, pnpm)
- **@directus/schema-builder** (`packages/schema-builder`, react_ts_js, pnpm) -> internal deps: `@directus/types`
- **@directus/specs** (`packages/specs`, react_ts_js, pnpm)
- **@directus/storage** (`packages/storage`, react_ts_js, pnpm) -> internal deps: `@directus/types`
- **@directus/storage-driver-azure** (`packages/storage-driver-azure`, react_ts_js, pnpm) -> internal deps: `@directus/storage, @directus/types, @directus/utils`
- **@directus/storage-driver-cloudinary** (`packages/storage-driver-cloudinary`, react_ts_js, pnpm) -> internal deps: `@directus/storage, @directus/types, @directus/utils`
- **@directus/storage-driver-gcs** (`packages/storage-driver-gcs`, react_ts_js, pnpm) -> internal deps: `@directus/constants, @directus/storage, @directus/types, @directus/utils`
- **@directus/storage-driver-local** (`packages/storage-driver-local`, react_ts_js, pnpm) -> internal deps: `@directus/storage, @directus/types`
- **@directus/storage-driver-s3** (`packages/storage-driver-s3`, react_ts_js, pnpm) -> internal deps: `@directus/storage, @directus/types, @directus/utils`
- **@directus/storage-driver-supabase** (`packages/storage-driver-supabase`, react_ts_js, pnpm) -> internal deps: `@directus/constants, @directus/storage, @directus/types, @directus/utils`
- **@directus/stores** (`packages/stores`, react_ts_js, pnpm)
- **@directus/system-data** (`packages/system-data`, react_ts_js, pnpm)
- **@directus/themes** (`packages/themes`, react_ts_js, pnpm) -> internal deps: `@directus/types, @directus/utils`
- **@directus/types** (`packages/types`, react_ts_js, pnpm) -> internal deps: `@directus/ai, @directus/constants, @directus/schema`
- **@directus/update-check** (`packages/update-check`, react_ts_js, pnpm)
- **@directus/utils** (`packages/utils`, react_ts_js, pnpm) -> internal deps: `@directus/constants, @directus/errors, @directus/schema-builder, @directus/system-data, @directus/types`
- **@directus/validation** (`packages/validation`, react_ts_js, pnpm) -> internal deps: `@directus/errors, @directus/types, @directus/utils`
- **@directus/visual-editing** (`packages/visual-editing`, react_ts_js, pnpm) -> internal deps: `@directus/types, @directus/utils`
- **@directus/sdk** (`sdk`, react_ts_js, pnpm) -> internal deps: `@directus/system-data`
- **e2e** (`tests/e2e`, react_ts_js, pnpm) -> internal deps: `@directus/sandbox, @directus/schema-builder, @directus/sdk, @directus/system-data, @directus/types`
- **@directus/sandbox** (`tests/sandbox`, react_ts_js, pnpm) -> internal deps: `@directus/types, @directus/utils`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 763 | **Vulnerabilities**: 1125 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22rr-f3p8-5gf8`** `directus` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-268h-hp4c-crq3`** `nodemailer` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash-es` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29xp-372q-xqph`** `tar` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2ccr-g2rv-h677`** `directus` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2gqq-gqf2-x968`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2gqq-gqf2-x968`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2gqq-gqf2-x968`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2j2x-2gpw-g8fm`** `flat` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2j2x-2gpw-g8fm`** `flat` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2jfj-6hjv-fm6j`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2jfj-6hjv-fm6j`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2jfj-6hjv-fm6j`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2jjq-x548-rhpv`** `isolated-vm` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2mhh-w6q8-5hxw`** `ws` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2mjp-6q6p-2qxm`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2mjp-6q6p-2qxm`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2mjp-6q6p-2qxm`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@ai-sdk/anthropic` `*` (npm, `api/package.json`)
- `@ai-sdk/devtools` `*` (npm, `api/package.json`)
- `@ai-sdk/google` `*` (npm, `api/package.json`)
- `@ai-sdk/openai` `*` (npm, `api/package.json`)
- `@ai-sdk/openai-compatible` `*` (npm, `api/package.json`)
- `@ai-sdk/vue` `*` (npm, `app/package.json`)
- `@authenio/samlify-node-xmllint` `*` (npm, `api/package.json`)
- `@aws-sdk/client-s3` `*` (npm, `packages/storage-driver-s3/package.json`)
- `@aws-sdk/client-sesv2` `*` (npm, `api/package.json`)
- `@aws-sdk/lib-storage` `*` (npm, `packages/storage-driver-s3/package.json`)
- `@azure/storage-blob` `*` (npm, `packages/storage-driver-azure/package.json`)
- `@braintrust/otel` `*` (npm, `api/package.json`)
- `@changesets/cli` `*` (npm, `package.json`)
- `@changesets/get-github-info` `*` (npm, `packages/release-notes-generator/package.json`)
- `@changesets/types` `*` (npm, `packages/release-notes-generator/package.json`)
- `@clack/prompts` `*` (npm, `packages/cli/package.json`)
- `@directus/ai` `*` (npm, `api/package.json`)
- `@directus/ai` `*` (npm, `app/package.json`)
- `@directus/ai` `*` (npm, `packages/types/package.json`)
- `@directus/api` `*` (npm, `directus/package.json`)
- `@directus/app` `*` (npm, `api/package.json`)
- `@directus/composables` `*` (npm, `app/package.json`)
- `@directus/composables` `*` (npm, `packages/extensions-sdk/package.json`)
- `@directus/constants` `*` (npm, `api/package.json`)
- `@directus/constants` `*` (npm, `app/package.json`)
- `@directus/constants` `*` (npm, `packages/composables/package.json`)
- `@directus/constants` `*` (npm, `packages/env/package.json`)
- `@directus/constants` `*` (npm, `packages/extensions-registry/package.json`)
- `@directus/constants` `*` (npm, `packages/extensions-sdk/package.json`)
- `@directus/constants` `*` (npm, `packages/extensions/package.json`)
- ... (+733 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_795525ae_abce_44b8_a52c_1daaf77ac69c["795525ae-abce-44b8-a52c-1daaf77ac69c"]:::atlasCategory
        mod_api["api"]:::atlasCategory
        mod_app["app"]:::atlasCategory
        mod_directus["directus"]:::atlasCategory
        mod_packages_extensions_sdk_templates_common_typescript_config["packages/extensions-sdk/templates/common/typescript/config"]:::atlasCategory
        mod_packages_extensions_src_node["packages/extensions/src/node"]:::atlasCategory
        mod_packages_memory_test["packages/memory/test"]:::atlasCategory
        mod_packages_utils_node["packages/utils/node"]:::atlasCategory
        mod_tests_e2e["tests/e2e"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_____matrix_variant_file___["${{ matrix.variant.file }}"]:::atlasWorkflow
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_Dockerfile_dhi["Dockerfile.dhi"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
        art_packages_memory_test_docker_compose_yml["packages/memory/test/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_e2e_yml_db["e2e.yml#db"]:::atlasJob
        job_prepare_release_yml_prepare_release["prepare-release.yml#prepare-release"]:::atlasJob
        job_release_yml_build_images["release.yml#build-images"]:::atlasJob
        job_release_yml_generate_sbom["release.yml#generate-sbom"]:::atlasJob
    end
    mod_795525ae_abce_44b8_a52c_1daaf77ac69c -->|BUILT_BY| job_release_yml_build_images
    mod_795525ae_abce_44b8_a52c_1daaf77ac69c -->|BUILT_BY| job_release_yml_generate_sbom
    mod_795525ae_abce_44b8_a52c_1daaf77ac69c -->|PACKAGED_BY| art_____matrix_variant_file___
    mod_795525ae_abce_44b8_a52c_1daaf77ac69c -->|PACKAGED_BY| art_Dockerfile
    mod_795525ae_abce_44b8_a52c_1daaf77ac69c -->|PACKAGED_BY| art_Dockerfile_dhi
    mod_795525ae_abce_44b8_a52c_1daaf77ac69c -->|PACKAGED_BY| art_docker_compose_yml
    mod_api -->|DEPLOYED_BY| job_prepare_release_yml_prepare_release
    mod_app -->|DEPLOYED_BY| job_prepare_release_yml_prepare_release
    mod_app -->|PACKAGED_BY| art_packages_memory_test_docker_compose_yml
    mod_directus -->|BUILT_BY| job_release_yml_generate_sbom
    mod_directus -->|DEPLOYED_BY| job_prepare_release_yml_prepare_release
    mod_directus -->|PACKAGED_BY| art_Dockerfile
    mod_directus -->|PACKAGED_BY| art_Dockerfile_dhi
    mod_directus -->|PACKAGED_BY| art_docker_compose_yml
    mod_packages_extensions_sdk_templates_common_typescript_config -->|PACKAGED_BY| art_Dockerfile
    mod_packages_extensions_sdk_templates_common_typescript_config -->|PACKAGED_BY| art_Dockerfile_dhi
    mod_packages_extensions_src_node -->|PACKAGED_BY| art_Dockerfile
    mod_packages_extensions_src_node -->|PACKAGED_BY| art_Dockerfile_dhi
    mod_packages_extensions_src_node -->|PACKAGED_BY| art_docker_compose_yml
    mod_packages_memory_test -->|PACKAGED_BY| art_Dockerfile_dhi
    mod_packages_memory_test -->|PACKAGED_BY| art_docker_compose_yml
    mod_packages_memory_test -->|PACKAGED_BY| art_packages_memory_test_docker_compose_yml
    mod_packages_utils_node -->|PACKAGED_BY| art_Dockerfile
    mod_packages_utils_node -->|PACKAGED_BY| art_Dockerfile_dhi
    mod_packages_utils_node -->|PACKAGED_BY| art_docker_compose_yml
    mod_tests_e2e -->|BUILT_BY| job_e2e_yml_db
    mod_tests_e2e -->|PACKAGED_BY| art_Dockerfile
    mod_tests_e2e -->|PACKAGED_BY| art_Dockerfile_dhi
    art_Dockerfile -->|BUILT_BY| job_release_yml_build_images
    art_Dockerfile -->|BUILT_BY| job_release_yml_generate_sbom
```

- `795525ae-abce-44b8-a52c-1daaf77ac69c` (code_module) --[BUILT_BY]--> `release.yml#build-images` (ci_job)
- `795525ae-abce-44b8-a52c-1daaf77ac69c` (code_module) --[BUILT_BY]--> `release.yml#generate-sbom` (ci_job)
- `795525ae-abce-44b8-a52c-1daaf77ac69c` (code_module) --[PACKAGED_BY]--> `${{ matrix.variant.file }}` (container)
- `795525ae-abce-44b8-a52c-1daaf77ac69c` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `795525ae-abce-44b8-a52c-1daaf77ac69c` (code_module) --[PACKAGED_BY]--> `Dockerfile.dhi` (container)
- `795525ae-abce-44b8-a52c-1daaf77ac69c` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `api` (code_module) --[DEPLOYED_BY]--> `prepare-release.yml#prepare-release` (ci_job)
- `app` (code_module) --[DEPLOYED_BY]--> `prepare-release.yml#prepare-release` (ci_job)
- `app` (code_module) --[PACKAGED_BY]--> `packages/memory/test/docker-compose.yml` (container)
- `directus` (code_module) --[BUILT_BY]--> `release.yml#generate-sbom` (ci_job)
- `directus` (code_module) --[DEPLOYED_BY]--> `prepare-release.yml#prepare-release` (ci_job)
- `directus` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `directus` (code_module) --[PACKAGED_BY]--> `Dockerfile.dhi` (container)
- `directus` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `packages/extensions-sdk/templates/common/typescript/config` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `packages/extensions-sdk/templates/common/typescript/config` (code_module) --[PACKAGED_BY]--> `Dockerfile.dhi` (container)
- `packages/extensions/src/node` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `packages/extensions/src/node` (code_module) --[PACKAGED_BY]--> `Dockerfile.dhi` (container)
- `packages/extensions/src/node` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `packages/memory/test` (code_module) --[PACKAGED_BY]--> `Dockerfile.dhi` (container)
- `packages/memory/test` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `packages/memory/test` (code_module) --[PACKAGED_BY]--> `packages/memory/test/docker-compose.yml` (container)
- `packages/utils/node` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `packages/utils/node` (code_module) --[PACKAGED_BY]--> `Dockerfile.dhi` (container)
- `packages/utils/node` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `tests/e2e` (code_module) --[BUILT_BY]--> `e2e.yml#db` (ci_job)
- `tests/e2e` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `tests/e2e` (code_module) --[PACKAGED_BY]--> `Dockerfile.dhi` (container)
- `Dockerfile` (container) --[BUILT_BY]--> `release.yml#build-images` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `release.yml#generate-sbom` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — directus/directus
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["directus/directus (18 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (7 workflows · 10 jobs)"]
    direction TB
    subgraph sg_wf_2_Check["Check (4 jobs)"]
      direction TB
      wf_2_Check(["Trigger: Check"]):::atlasWorkflow
      job_2_lint["lint"]:::atlasJob
      job_2_stylelint["stylelint"]:::atlasJob
      job_2_format["format"]:::atlasJob
      wf_2_Check --> job_2_lint
      wf_2_Check --> job_2_stylelint
      wf_2_Check --> job_2_format
    end
    pipeline_root --> wf_2_Check
    subgraph sg_wf_4_CLA_Assistant["CLA Assistant (1 jobs)"]
      direction TB
      wf_4_CLA_Assistant(["Trigger: CLA Assistant"]):::atlasWorkflow
      job_4_check["check"]:::atlasJob
      wf_4_CLA_Assistant --> job_4_check
    end
    pipeline_root --> wf_4_CLA_Assistant
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (4 workflows · 10 jobs)"]
    direction TB
    subgraph sg_wf_0_Assign_Next_Release_Milestone["Assign Next Release Milestone (1 jobs)"]
      direction TB
      wf_0_Assign_Next_Release_Milestone(["Trigger: Assign Next Release Milestone"]):::atlasWorkflow
      job_0_assign["assign"]:::atlasJob
      wf_0_Assign_Next_Release_Milestone --> job_0_assign
    end
    pipeline_root --> wf_0_Assign_Next_Release_Milestone
    subgraph sg_wf_15_Release["Release (7 jobs)"]
      direction TB
      wf_15_Release(["Trigger: Release"]):::atlasWorkflow
      job_15_check_npm_packages["check-npm-packages"]:::atlasJob
      job_15_check_version["check-version"]:::atlasJob
      job_15_publish_npm["publish-npm"]:::atlasJob
      wf_15_Release --> job_15_check_npm_packages
      job_15_check_npm_packages --> job_15_check_version
      job_15_check_version --> job_15_publish_npm
    end
    pipeline_root --> wf_15_Release
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_9_CodeQL_Analysis["CodeQL Analysis (1 jobs)"]
      direction TB
      wf_9_CodeQL_Analysis(["Trigger: CodeQL Analysis"]):::atlasWorkflow
      job_9_analyze["analyze"]:::atlasJob
      wf_9_CodeQL_Analysis --> job_9_analyze
    end
    pipeline_root --> wf_9_CodeQL_Analysis
    subgraph sg_wf_16_Close_Stale_Issues["Close Stale Issues (1 jobs)"]
      direction TB
      wf_16_Close_Stale_Issues(["Trigger: Close Stale Issues"]):::atlasWorkflow
      job_16_stale["stale"]:::atlasJob
      wf_16_Close_Stale_Issues --> job_16_stale
    end
    pipeline_root --> wf_16_Close_Stale_Issues
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_3_CLA_Assistant_Comment["CLA Assistant Comment (1 jobs)"]
      direction TB
      wf_3_CLA_Assistant_Comment(["Trigger: CLA Assistant Comment"]):::atlasWorkflow
      job_3_comment["comment"]:::atlasJob
      wf_3_CLA_Assistant_Comment --> job_3_comment
    end
    pipeline_root --> wf_3_CLA_Assistant_Comment
    subgraph sg_wf_7_Close_Feature_Request_Discussions["Close Feature Request Discussions (1 jobs)"]
      direction TB
      wf_7_Close_Feature_Request_Discussions(["Trigger: Close Feature Request Discussions"]):::atlasWorkflow
      job_7_close_discussion["close-discussion"]:::atlasJob
      wf_7_Close_Feature_Request_Discussions --> job_7_close_discussion
    end
    pipeline_root --> wf_7_Close_Feature_Request_Discussions
  end
  subgraph sg_grp_4_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_6_Close_PRs_with_Changes_Requested["Close PRs with Changes Requested (1 jobs)"]
      direction TB
      wf_6_Close_PRs_with_Changes_Requested(["Trigger: Close PRs with Changes Requested"]):::atlasWorkflow
      job_6_close_stale_prs["close-stale-prs"]:::atlasJob
      wf_6_Close_PRs_with_Changes_Requested --> job_6_close_stale_prs
    end
    pipeline_root --> wf_6_Close_PRs_with_Changes_Requested
    subgraph sg_wf_8_Close_PRs_without_a_Signed_CLA["Close PRs without a Signed CLA (1 jobs)"]
      direction TB
      wf_8_Close_PRs_without_a_Signed_CLA(["Trigger: Close PRs without a Signed CLA"]):::atlasWorkflow
      job_8_close_unsigned_prs["close-unsigned-prs"]:::atlasJob
      wf_8_Close_PRs_without_a_Signed_CLA --> job_8_close_unsigned_prs
    end
    pipeline_root --> wf_8_Close_PRs_without_a_Signed_CLA
  end
  wf_more["+8 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
