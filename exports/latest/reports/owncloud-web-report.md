---
title: Architecture — owncloud/web
description: Arc42 and Pipeline report for owncloud/web
---

# Repository Architecture Analysis: owncloud/web

## Metadata
- **SHA**: `b16a34fdf5569d2fd63b1ff3c575c1a4ee569ad3`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.94
- **avg_cyclomatic_complexity**: 2.29
- **component_count**: 54
- **dead_code_count**: 20
- **dead_code_symbols**: 20 entry(ies)
- **duplication_pct**: 87.21
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 1203
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 121033
- **max_cognitive_complexity**: 105
- **max_cyclomatic_complexity**: 40
- **sloc**: 99643
- **test_file_count**: 697

# Architecture: owncloud/web

## Context
- **Repository**: `owncloud/web`
- **SHA**: `b16a34fdf5569d2fd63b1ff3c575c1a4ee569ad3`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — owncloud/web
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["owncloud/web (54 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (37)"]
      direction TB
      dir_0_packages["packages (37)"]:::atlasCategory
      sub_0_0_web_pkg["web-pkg (13)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_web_pkg
      sub_0_1_web_runtime["web-runtime (2)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_web_runtime
      sub_0_2_babel_preset["babel-preset (1)"]:::atlasWorkflow
      dir_0_packages --> sub_0_2_babel_preset
      sub_0_more["+21 more submodules (21)"]:::atlasMore
      dir_0_packages --> sub_0_more
    end
    repo_root --> dir_0_packages
    subgraph sg_dir_1_tests["tests (11)"]
      direction TB
      dir_1_tests["tests (11)"]:::atlasCategory
      sub_1_0_e2e_support["e2e/support (10)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_e2e_support
      sub_1_1_e2e["e2e (1)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1_e2e
    end
    repo_root --> dir_1_tests
    dir_2_deployments["deployments (5)"]:::atlasCategory
    repo_root --> dir_2_deployments
    dir_3__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_3__root_
    sub_0_0_web_pkg -.->|"20 deps"| sub_1_0_e2e_support
```

## Component Details
- **4ddf23ec-2865-445e-8b57-061a51a40e1a** (`package.json`): MODULE
- **@ownclouders/babel-preset** (`packages/babel-preset/package.json`): MODULE
- **@ownclouders/design-system** (`packages/design-system/package.json`): MODULE
- **@ownclouders/eslint-config** (`packages/eslint-config/package.json`): MODULE
- **@ownclouders/extension-sdk** (`packages/extension-sdk/package.json`): MODULE
- **@ownclouders/prettier-config** (`packages/prettier-config/package.json`): MODULE
- **@ownclouders/tsconfig** (`packages/tsconfig/package.json`): MODULE
- **web-app-activities** (`packages/web-app-activities/package.json`): MODULE
- **web-app-admin-settings** (`packages/web-app-admin-settings/package.json`): MODULE
- **web-app-app-store** (`packages/web-app-app-store/package.json`): MODULE
- **epub-reader** (`packages/web-app-epub-reader/package.json`): MODULE
- **external** (`packages/web-app-external/package.json`): MODULE
- **web-app-files** (`packages/web-app-files/package.json`): MODULE
- **html-editor** (`packages/web-app-html-editor/package.json`): MODULE
- **web-app-ocm** (`packages/web-app-ocm/package.json`): MODULE
- **web-app-password-protected-folders** (`packages/web-app-password-protected-folders/package.json`): MODULE
- **pdf-viewer** (`packages/web-app-pdf-viewer/package.json`): MODULE
- **preview** (`packages/web-app-preview/package.json`): MODULE
- **web-app-search** (`packages/web-app-search/package.json`): MODULE
- **text-editor** (`packages/web-app-text-editor/package.json`): MODULE
- **web-app-webfinger** (`packages/web-app-webfinger/package.json`): MODULE
- **@ownclouders/web-client** (`packages/web-client/package.json`): MODULE
- **@ownclouders/web-pkg** (`packages/web-pkg/package.json`): MODULE
- **web-runtime** (`packages/web-runtime/package.json`): MODULE
- **@ownclouders/web-test-helpers** (`packages/web-test-helpers/package.json`): MODULE
- **e2e** (`tests/e2e/package.json`): MODULE
- **EDITOR_MODE_EDIT** (`packages/web-pkg/src/composables/actions/files/useFileActions.ts`): UI_COMPONENT (deps: API_api_index, API_davSpaces_index, API_external_index, API_graph_index, API_keycloak_index, API_provision_index, API_share_index, API_token_index, API_userSettings_index, AppStore)
- **EDITOR_MODE_CREATE** (`packages/web-pkg/src/composables/actions/files/useFileActions.ts`): UI_COMPONENT (deps: API_api_index, API_davSpaces_index, API_external_index, API_graph_index, API_keycloak_index, API_provision_index, API_share_index, API_token_index, API_userSettings_index, AppStore)
- **HttpClient** (`packages/web-pkg/src/http/client.ts`): SERVICE
- **ArchiverService** (`packages/web-pkg/src/services/archiver.ts`): SERVICE
- **CacheService** (`packages/web-pkg/src/services/cache.ts`): SERVICE
- **LoadingService** (`packages/web-pkg/src/services/loadingService.ts`): SERVICE
- **AppProviderService** (`packages/web-pkg/src/services/appProvider/service.ts`): SERVICE (deps: ClientService, HttpClient)
- **ClientService** (`packages/web-pkg/src/services/client/client.ts`): SERVICE
- **FolderService** (`packages/web-pkg/src/services/folder/folderService.ts`): SERVICE
- **PasswordPolicyService** (`packages/web-pkg/src/services/passwordPolicy/passwordPolicy.ts`): SERVICE
- **PreviewService** (`packages/web-pkg/src/services/preview/previewService.ts`): SERVICE (deps: CacheService, ClientService, HttpClient)
- **UppyService** (`packages/web-pkg/src/services/uppy/uppyService.ts`): SERVICE
- **AuthService** (`packages/web-runtime/src/services/auth/authService.ts`): SERVICE
- **API_api_index** (`tests/e2e/support/api/index.ts`): API_ROUTE
- **API_davSpaces_index** (`tests/e2e/support/api/davSpaces/index.ts`): API_ROUTE
- **API_external_index** (`tests/e2e/support/api/external/index.ts`): API_ROUTE
- **API_graph_index** (`tests/e2e/support/api/graph/index.ts`): API_ROUTE
- **API_keycloak_index** (`tests/e2e/support/api/keycloak/index.ts`): API_ROUTE
- **API_provision_index** (`tests/e2e/support/api/provision/index.ts`): API_ROUTE
- **API_share_index** (`tests/e2e/support/api/share/index.ts`): API_ROUTE
- **API_token_index** (`tests/e2e/support/api/token/index.ts`): API_ROUTE
- **API_userSettings_index** (`tests/e2e/support/api/userSettings/index.ts`): API_ROUTE
- **AppStore** (`tests/e2e/support/objects/app-store/index.ts`): SERVICE
- **docker-compose** (`deployments/examples/ocis_web/docker-compose.yml`): module
- **app-registry** (`deployments/examples/ocis_web/config/ocis/app-registry.yaml`): module
- **csp** (`deployments/examples/ocis_web/config/ocis/csp.yaml`): module
- **proxy** (`deployments/examples/ocis_web/config/ocis/proxy.yaml`): module
- **docker-compose-additions** (`deployments/examples/ocis_web/monitoring_tracing/docker-compose-additions.yml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (40.16/100)
- **Technical Debt Score**: 59.84
- **Estimated Remediation Effort**: 430.90h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=2.29, max_cc=40, duplication=87.21%, dead_code=20 |
| Dependency Health | `A` | 96.75 | 0.15 | dependencies=1782, outdated=0, vulnerable=116, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=1.94, max_cognitive=105, fitness_violations=3, oversized_files=8 |
| Pipeline Health | `F` | 24.00 | 0.15 | workflows=10, operational_antipatterns=10, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=359, secrets=1, pipeline_security_findings=5 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (87.21) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (105.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (40.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@ownclouders/babel-preset** (`packages/babel-preset`, react_ts_js, pnpm)
- **@ownclouders/design-system** (`packages/design-system`, react_ts_js, pnpm) -> internal deps: `@ownclouders/web-test-helpers`
- **@ownclouders/eslint-config** (`packages/eslint-config`, react_ts_js, pnpm)
- **@ownclouders/extension-sdk** (`packages/extension-sdk`, react_ts_js, pnpm)
- **@ownclouders/prettier-config** (`packages/prettier-config`, react_ts_js, pnpm)
- **@ownclouders/tsconfig** (`packages/tsconfig`, react_ts_js, pnpm)
- **web-app-activities** (`packages/web-app-activities`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **web-app-admin-settings** (`packages/web-app-admin-settings`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **web-app-app-store** (`packages/web-app-app-store`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **epub-reader** (`packages/web-app-epub-reader`, react_ts_js, pnpm) -> internal deps: `@ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **external** (`packages/web-app-external`, react_ts_js, pnpm) -> internal deps: `@ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **web-app-files** (`packages/web-app-files`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers, web-app-search`
- **html-editor** (`packages/web-app-html-editor`, react_ts_js, pnpm) -> internal deps: `@ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **web-app-ocm** (`packages/web-app-ocm`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-pkg`
- **web-app-password-protected-folders** (`packages/web-app-password-protected-folders`, react_ts_js, pnpm) -> internal deps: `@ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **pdf-viewer** (`packages/web-app-pdf-viewer`, react_ts_js, pnpm) -> internal deps: `@ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **preview** (`packages/web-app-preview`, react_ts_js, pnpm) -> internal deps: `@ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **web-app-search** (`packages/web-app-search`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **text-editor** (`packages/web-app-text-editor`, react_ts_js, pnpm) -> internal deps: `@ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **web-app-webfinger** (`packages/web-app-webfinger`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **@ownclouders/web-client** (`packages/web-client`, react_ts_js, pnpm)
- **@ownclouders/web-pkg** (`packages/web-pkg`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-test-helpers`
- **web-runtime** (`packages/web-runtime`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-pkg, @ownclouders/web-test-helpers`
- **@ownclouders/web-test-helpers** (`packages/web-test-helpers`, react_ts_js, pnpm) -> internal deps: `@ownclouders/design-system, @ownclouders/web-client, @ownclouders/web-pkg`
- **e2e** (`tests/e2e`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1782 | **Vulnerabilities**: 359 | **Secrets**: 1

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22p9-wv53-3rq4`** `linkify-it` `5.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-238p-pmpm-9mq7`** `katex` `0.16.45` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-238p-pmpm-9mq7`** `katex` `0.16.45` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-253c-mchw-3w2r`** `markdown-it` `14.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27p8-2357-5qqv`** `@xmldom/xmldom` `0.7.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `5.1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v35-w6hq-6mfw`** `@xmldom/xmldom` `0.7.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `5.1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v8p-3f2j-5mp7`** `mermaid` `11.12.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v8p-3f2j-5mp7`** `mermaid` `11.12.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v8p-3f2j-5mp7`** `mermaid` `11.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2wm5-q62r-hmrv`** `colord` `2.9.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `4.12.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `5.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38c4-r59v-3vqw`** `markdown-it` `14.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.99.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `13.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `11.1.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `13.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `10.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `dev/docker/ocis.idp.config.yaml:30` (`secret: UBnt***REDACTED***`)

### Inventory Sample
- `@ai-zen/node-fetch-event-source` `2.1.4` (npm, `pnpm-lock.yaml`)
- `@ai-zen/node-fetch-event-source` `2.1.4` (npm, `tests/e2e/package.json`)
- `@axe-core/playwright` `4.11.0` (npm, `package.json`)
- `@axe-core/playwright` `4.11.0` (npm, `pnpm-lock.yaml`)
- `@babel/core` `7.28.5` (npm, `package.json`)
- `@babel/core` `7.28.5` (npm, `packages/design-system/package.json`)
- `@babel/core` `7.28.5` (npm, `pnpm-lock.yaml`)
- `@babel/eslint-parser` `7.28.6` (npm, `packages/eslint-config/package.json`)
- `@babel/eslint-parser` `7.28.6` (npm, `pnpm-lock.yaml`)
- `@babel/helper-plugin-utils` `7.28.6` (npm, `packages/babel-preset/package.json`)
- `@babel/helper-plugin-utils` `7.28.6` (npm, `pnpm-lock.yaml`)
- `@babel/plugin-transform-runtime` `7.28.5` (npm, `packages/design-system/package.json`)
- `@babel/plugin-transform-runtime` `7.28.5` (npm, `pnpm-lock.yaml`)
- `@babel/preset-env` `7.28.5` (npm, `package.json`)
- `@babel/preset-env` `7.28.5` (npm, `packages/design-system/package.json`)
- `@babel/preset-env` `7.28.5` (npm, `pnpm-lock.yaml`)
- `@babel/register` `7.28.3` (npm, `package.json`)
- `@babel/register` `7.28.3` (npm, `pnpm-lock.yaml`)
- `@babel/runtime` `7.28.4` (npm, `packages/design-system/package.json`)
- `@babel/runtime` `7.28.4` (npm, `pnpm-lock.yaml`)
- `@casl/ability` `6.8.1` (npm, `packages/web-client/package.json`)
- `@casl/ability` `6.8.1` (npm, `packages/web-pkg/package.json`)
- `@casl/ability` `6.8.1` (npm, `packages/web-runtime/package.json`)
- `@casl/ability` `6.8.1` (npm, `packages/web-test-helpers/package.json`)
- `@casl/ability` `6.8.1` (npm, `pnpm-lock.yaml`)
- `@casl/vue` `2.2.6` (npm, `packages/web-pkg/package.json`)
- `@casl/vue` `2.2.6` (npm, `packages/web-runtime/package.json`)
- `@casl/vue` `2.2.6` (npm, `packages/web-test-helpers/package.json`)
- `@casl/vue` `2.2.6` (npm, `pnpm-lock.yaml`)
- `@chevrotain/regexp-to-ast` `11.2.0` (npm, `package.json`)
- ... (+1752 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_4ddf23ec_2865_445e_8b57_061a51a40e1a["4ddf23ec-2865-445e-8b57-061a51a40e1a"]:::atlasCategory
        mod_deployments_examples_ocis_web["deployments/examples/ocis_web"]:::atlasCategory
        mod_docker["docker"]:::atlasCategory
        mod_packages_web_app_external["packages/web-app-external"]:::atlasCategory
        mod_tests_e2e["tests/e2e"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_deployments_examples_ocis_web_docker_compose_yml["deployments/examples/ocis_web/docker-compose.yml"]:::atlasWorkflow
        art_deployments_examples_ocis_web_monitoring_tracing_docker_compose_additions_yml["deployments/examples/ocis_web/monitoring_tracing/docker-compose-additions.yml"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
        art_docker_Dockerfile["docker/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job__e2e_yml_e2e["_e2e.yml#e2e"]:::atlasJob
        job_release_docker_yml_docker["release-docker.yml#docker"]:::atlasJob
    end
    mod_4ddf23ec_2865_445e_8b57_061a51a40e1a -->|BUILT_BY| job_release_docker_yml_docker
    mod_4ddf23ec_2865_445e_8b57_061a51a40e1a -->|PACKAGED_BY| art_docker_compose_yml
    mod_deployments_examples_ocis_web -->|PACKAGED_BY| art_deployments_examples_ocis_web_docker_compose_yml
    mod_deployments_examples_ocis_web -->|PACKAGED_BY| art_deployments_examples_ocis_web_monitoring_tracing_docker_compose_additions_yml
    mod_docker -->|PACKAGED_BY| art_deployments_examples_ocis_web_docker_compose_yml
    mod_docker -->|PACKAGED_BY| art_docker_compose_yml
    mod_docker -->|PACKAGED_BY| art_docker_Dockerfile
    mod_packages_web_app_external -->|PACKAGED_BY| art_deployments_examples_ocis_web_monitoring_tracing_docker_compose_additions_yml
    mod_tests_e2e -->|BUILT_BY| job__e2e_yml_e2e
    art_docker_Dockerfile -->|BUILT_BY| job_release_docker_yml_docker
```

- `4ddf23ec-2865-445e-8b57-061a51a40e1a` (code_module) --[BUILT_BY]--> `release-docker.yml#docker` (ci_job)
- `4ddf23ec-2865-445e-8b57-061a51a40e1a` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `deployments/examples/ocis_web` (code_module) --[PACKAGED_BY]--> `deployments/examples/ocis_web/docker-compose.yml` (container)
- `deployments/examples/ocis_web` (code_module) --[PACKAGED_BY]--> `deployments/examples/ocis_web/monitoring_tracing/docker-compose-additions.yml` (container)
- `docker` (code_module) --[PACKAGED_BY]--> `deployments/examples/ocis_web/docker-compose.yml` (container)
- `docker` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `docker` (code_module) --[PACKAGED_BY]--> `docker/Dockerfile` (container)
- `packages/web-app-external` (code_module) --[PACKAGED_BY]--> `deployments/examples/ocis_web/monitoring_tracing/docker-compose-additions.yml` (container)
- `tests/e2e` (code_module) --[BUILT_BY]--> `_e2e.yml#e2e` (ci_job)
- `docker/Dockerfile` (container) --[BUILT_BY]--> `release-docker.yml#docker` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — owncloud/web
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["owncloud/web (10 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (4 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_0_Build["Build (1 jobs)"]
      direction TB
      wf_0_Build(["Trigger: Build"]):::atlasWorkflow
      job_0_build["build"]:::atlasJob
      wf_0_Build --> job_0_build
    end
    pipeline_root --> wf_0_Build
    subgraph sg_wf_2_changelog["changelog (1 jobs)"]
      direction TB
      wf_2_changelog(["Trigger: changelog"]):::atlasWorkflow
      job_2_changelog["changelog"]:::atlasJob
      wf_2_changelog --> job_2_changelog
    end
    pipeline_root --> wf_2_changelog
    subgraph sg_wf_3_Validate_commit_message["Validate commit message (1 jobs)"]
      direction TB
      wf_3_Validate_commit_message(["Trigger: Validate commit message"]):::atlasWorkflow
      job_3_validate["validate"]:::atlasJob
      wf_3_Validate_commit_message --> job_3_validate
    end
    pipeline_root --> wf_3_Validate_commit_message
    subgraph sg_wf_8_Test_and_build["Test and build (4 jobs)"]
      direction TB
      wf_8_Test_and_build(["Trigger: Test and build"]):::atlasWorkflow
      job_8_check_flags["check-flags"]:::atlasJob
      job_8_build["build"]:::atlasJob
      job_8_e2e["e2e"]:::atlasJob
      wf_8_Test_and_build --> job_8_check_flags
      job_8_check_flags --> job_8_build
      job_8_build --> job_8_e2e
      job_8_check_flags --> job_8_e2e
    end
    pipeline_root --> wf_8_Test_and_build
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_5_Release_Docker["Release Docker (1 jobs)"]
      direction TB
      wf_5_Release_Docker(["Trigger: Release Docker"]):::atlasWorkflow
      job_5_docker["docker"]:::atlasJob
      wf_5_Release_Docker --> job_5_docker
    end
    pipeline_root --> wf_5_Release_Docker
    subgraph sg_wf_6_Release_NPM["Release NPM (1 jobs)"]
      direction TB
      wf_6_Release_NPM(["Trigger: Release NPM"]):::atlasWorkflow
      job_6_release_npm["release-npm"]:::atlasJob
      wf_6_Release_NPM --> job_6_release_npm
    end
    pipeline_root --> wf_6_Release_NPM
    subgraph sg_wf_7_Release_Web["Release Web (1 jobs)"]
      direction TB
      wf_7_Release_Web(["Trigger: Release Web"]):::atlasWorkflow
      job_7_release_web["release-web"]:::atlasJob
      wf_7_Release_Web --> job_7_release_web
    end
    pipeline_root --> wf_7_Release_Web
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_4_Nightly["Nightly (2 jobs)"]
      direction TB
      wf_4_Nightly(["Trigger: Nightly"]):::atlasWorkflow
      job_4_build["build"]:::atlasJob
      job_4_e2e["e2e"]:::atlasJob
      wf_4_Nightly --> job_4_build
      job_4_build --> job_4_e2e
    end
    pipeline_root --> wf_4_Nightly
    subgraph sg_wf_9_Translation_Sync["Translation Sync (1 jobs)"]
      direction TB
      wf_9_Translation_Sync(["Trigger: Translation Sync"]):::atlasWorkflow
      job_9_sync["sync"]:::atlasJob
      wf_9_Translation_Sync --> job_9_sync
    end
    pipeline_root --> wf_9_Translation_Sync
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_1_E2E["E2E (1 jobs)"]
      direction TB
      wf_1_E2E(["Trigger: E2E"]):::atlasWorkflow
      job_1_e2e["e2e"]:::atlasJob
      wf_1_E2E --> job_1_e2e
    end
    pipeline_root --> wf_1_E2E
  end
```
