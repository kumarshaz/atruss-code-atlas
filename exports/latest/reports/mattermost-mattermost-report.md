---
title: Architecture — mattermost/mattermost
description: Arc42 and Pipeline report for mattermost/mattermost
---

# Repository Architecture Analysis: mattermost/mattermost

## Metadata
- **SHA**: `9af3ac39243bc34db1b46cc40e199031cba0856a`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.59
- **avg_cyclomatic_complexity**: 3.29
- **component_count**: 390
- **dead_code_count**: 89
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 16.46
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 4384
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 1429581
- **max_cognitive_complexity**: 98
- **max_cyclomatic_complexity**: 53
- **sloc**: 1096870
- **test_file_count**: 4269

# Architecture: mattermost/mattermost

## Context
- **Repository**: `mattermost/mattermost`
- **SHA**: `9af3ac39243bc34db1b46cc40e199031cba0856a`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["mattermost/mattermost (390 components)"]):::atlasRoot
    subgraph sg_dir_0_server["server (250)"]
      direction TB
      dir_0_server["server (250)"]:::atlasCategory
      sub_0_0_channels["channels (249)"]:::atlasWorkflow
      dir_0_server --> sub_0_0_channels
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_server --> sub_0_1__module_root_
    end
    repo_root --> dir_0_server
    subgraph sg_dir_1_e2e_tests["e2e-tests (103)"]
      direction TB
      dir_1_e2e_tests["e2e-tests (103)"]:::atlasCategory
      sub_1_0_playwright["playwright (56)"]:::atlasWorkflow
      dir_1_e2e_tests --> sub_1_0_playwright
      sub_1_1_cypress["cypress (47)"]:::atlasWorkflow
      dir_1_e2e_tests --> sub_1_1_cypress
    end
    repo_root --> dir_1_e2e_tests
    subgraph sg_dir_2_docs["docs (33)"]
      direction TB
      dir_2_docs["docs (33)"]:::atlasCategory
      sub_2_0_site_src["site/src (30)"]:::atlasWorkflow
      dir_2_docs --> sub_2_0_site_src
      sub_2_1_site_scripts["site/scripts (2)"]:::atlasWorkflow
      dir_2_docs --> sub_2_1_site_scripts
      sub_2_2_site["site (1)"]:::atlasWorkflow
      dir_2_docs --> sub_2_2_site
    end
    repo_root --> dir_2_docs
    dir_3__github[".github (2)"]:::atlasCategory
    repo_root --> dir_3__github
    dir_4_api["api (2)"]:::atlasCategory
    repo_root --> dir_4_api
```

## Component Details

Showing top 60 representative components out of 390 across 5 module group(s):

- **Module `server`** (250 components — module: 250)
- **Module `e2e-tests`** (103 components — API_ROUTE: 76, UI_COMPONENT: 23, MODULE: 3)
- **Module `docs`** (33 components — UI_COMPONENT: 30, module: 2, MODULE: 1)
- **Module `.github`** (2 components — MODULE: 2)
- **Module `api`** (2 components — MODULE: 1, module: 1)

- **@mattermost/docs-site** (`docs/site/package.json`): MODULE
- **@mattermost/playwright-lib** (`e2e-tests/playwright/lib/package.json`): MODULE
- **API_api_index** (`e2e-tests/cypress/tests/support/api/index.js`): API_ROUTE
- **Attention** (`docs/site/src/components/Callout/index.tsx`): UI_COMPONENT
- **AttestationStatus** (`docs/site/src/components/AttestationStatus/index.tsx`): UI_COMPONENT
- **Callout** (`docs/site/src/components/Callout/index.tsx`): UI_COMPONENT
- **CardGrid** (`docs/site/src/components/CardGrid/index.tsx`): UI_COMPONENT
- **CompassIcon** (`docs/site/src/components/CompassIcon/index.tsx`): UI_COMPONENT
- **DeploymentArchitectureBuilder** (`docs/site/src/components/DeploymentArchitectureBuilder/index.tsx`): UI_COMPONENT
- **DeploymentAvailability** (`docs/site/src/components/DeploymentAvailability/index.tsx`): UI_COMPONENT
- **DeploymentOnly** (`docs/site/src/components/DeploymentOnly/index.tsx`): UI_COMPONENT
- **E2EClient** (`e2e-tests/cypress/tests/support/client-impl.js`): SERVICE
- **EditionAvailability** (`docs/site/src/components/EditionAvailability/index.tsx`): UI_COMPONENT
- **Eyebrow** (`docs/site/src/components/Eyebrow/index.tsx`): UI_COMPONENT
- **FIELD_PREFIX** (`e2e-tests/playwright/specs/functional/channels/post_attributes/support.ts`): UI_COMPONENT
- **GET_complete_oauth** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **GET_complete_oauth** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **GET_root** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **GET_root** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **GET_start_oauth** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **GET_start_oauth** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **GROUP** (`e2e-tests/playwright/specs/functional/channels/post_attributes/support.ts`): UI_COMPONENT
- **HYDRATION_PARAM** (`e2e-tests/playwright/specs/functional/channels/post_attributes/support.ts`): UI_COMPONENT
- **Hero** (`docs/site/src/components/Hero/index.tsx`): UI_COMPONENT
- **IMEDiagram** (`docs/site/src/components/IMEDiagram/index.tsx`): UI_COMPONENT
- **Important** (`docs/site/src/components/Callout/index.tsx`): UI_COMPONENT
- **MethodLegend** (`docs/site/src/components/MethodLegend/index.tsx`): UI_COMPONENT
- **Note** (`docs/site/src/components/Callout/index.tsx`): UI_COMPONENT
- **OBJECT_TYPE** (`e2e-tests/playwright/specs/functional/channels/post_attributes/support.ts`): UI_COMPONENT
- **POST_basic_dialog_request** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_boolean_dialog_request** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_boolean_dialog_request** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **POST_checkbox_group_dialog_request** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_datetime_dialog_request** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_datetime_dialog_request** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **POST_datetime_dialog_submit** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_datetime_dialog_submit** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **POST_dialog_action_button_request** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_action_button_request** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **POST_dialog_field-refresh** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_field-refresh** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **POST_dialog_grid** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_grid_source** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_mission** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_mission_cargo** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_mission_cargo_source** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_mission_schedule** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_multistep** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_multistep** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **POST_dialog_open_child** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_open_child** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **POST_dialog_preview** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_refresh_nav** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_request** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_request** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **POST_dialog_reset** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_submit** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dialog_submit** (`e2e-tests/playwright/lib/src/containers/assets/webhook/webhook_serve.js`): API_ROUTE
- **POST_dialog_submit_buttons** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE
- **POST_dynamic_select_dialog_request** (`e2e-tests/cypress/webhook_serve.js`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (36.45/100)
- **Technical Debt Score**: 63.55
- **Estimated Remediation Effort**: 794.43h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 29.15 | 0.20 | avg_cc=3.29, max_cc=53, duplication=16.46%, dead_code=89 |
| Dependency Health | `A` | 97.14 | 0.15 | dependencies=6253, outdated=0, vulnerable=358, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=3.59, max_cognitive=98, fitness_violations=3, oversized_files=14 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=66, operational_antipatterns=110, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=617, secrets=8, pipeline_security_findings=11 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (16.46) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (98.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (53.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 6253 | **Vulnerabilities**: 617 | **Secrets**: 8

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-238p-pmpm-9mq7`** `katex` `0.16.47` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-26pv-57r2-4g6r`** `axios` `1.21.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26pv-57r2-4g6r`** `axios` `1.21.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.11.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2gqq-gqf2-x968`** `undici` `8.10.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2jfj-6hjv-fm6j`** `undici` `8.10.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `8.10.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2p49-hgcm-8545`** `svgo` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2qvq-rjwj-gvw9`** `handlebars` `4.7.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v8p-3f2j-5mp7`** `mermaid` `11.16.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vr4-cq9g-pvrc`** `ip-address` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2w6w-674q-4c4q`** `handlebars` `4.7.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2wm5-q62r-hmrv`** `colord` `2.9.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `7.5.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.17.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.20.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `7.5.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `7.5.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.3` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `docs/main/administration-guide/configure/authentication-configuration-settings.mdx:1293` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `docs/main/product-overview/unsupported-legacy-releases.mdx:15307` (`- Renamed and Moved `"ResetSalt": "IPxFzSfnDFsNsRafZxz8NaYqFKhf9y2t"` to `"PasswordResetSalt": "vZ4D***REDACTED***"` and moved to `EmailSettings``)
- **[HIGH] `ATRUSS-SEC-005`** at `e2e-tests/.ci/dashboard.override.yml:7` (`JWT_SECRET: s8gG***REDACTED*** # Generated with e.g. `dd if=/dev/urandom count=24 bs=1 2>/dev/null | base64 -w0``)
- **[HIGH] `ATRUSS-SEC-005`** at `e2e-tests/cypress/package.json:21` (`"client-oauth2": "gith***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `e2e-tests/cypress/tests/support/api/keycloak_realm.json:558` (`"saml.signing.private.key" : "MIIE***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `e2e-tests/playwright/lib/src/containers/assets/keycloak-realm-export.json:727` (`"saml.signing.private.key": "MIIE***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `e2e-tests/playwright/lib/src/containers/assets/keycloak-realm-export.json:816` (`"secret": "9Y7d***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `e2e-tests/playwright/lib/src/containers/constants.ts:45` (`export const KEYCLOAK_OPENID_CLIENT_SECRET = '9Y7d***REDACTED***';`)

### Inventory Sample
- `code.sajari.com/docconv/v2` `2.0.0-pre.4` (golang, `server/go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/azcore` `1.24.0` (golang, `server/go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/azidentity` `1.15.0` (golang, `server/go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/storage/azblob` `1.8.4` (golang, `server/go.mod`)
- `github.com/Masterminds/semver/v3` `3.5.0` (golang, `server/go.mod`)
- `github.com/Masterminds/semver/v3` `3.5.0` (golang, `server/public/go.mod`)
- `github.com/ProtonMail/go-crypto` `1.5.2` (golang, `server/go.mod`)
- `github.com/avct/uasurfer` `0.0.0-20250915105040-a942f6fb6edc` (golang, `server/go.mod`)
- `github.com/aws/aws-sdk-go-v2` `1.49.0` (golang, `server/go.mod`)
- `github.com/aws/aws-sdk-go-v2/config` `1.33.26` (golang, `server/go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.7` (golang, `server/go.mod`)
- `github.com/aws/aws-sdk-go-v2/feature/ec2/imds` `1.20.12` (golang, `server/go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/marketplacemetering` `1.47.3` (golang, `server/go.mod`)
- `github.com/bep/imagemeta` `1.1.0` (golang, `server/go.mod`)
- `github.com/blang/semver/v4` `4.0.0` (golang, `server/go.mod`)
- `github.com/boxes-ltd/imaging` `1.7.5` (golang, `server/go.mod`)
- `github.com/cespare/xxhash/v2` `2.3.0` (golang, `server/go.mod`)
- `github.com/dgryski/dgoogauth` `0.0.0-20190221195224-5a805980a5f3` (golang, `server/go.mod`)
- `github.com/dyatlov/go-opengraph/opengraph` `0.0.0-20220524092352-606d7b1e5f8a` (golang, `server/go.mod`)
- `github.com/dyatlov/go-opengraph/opengraph` `0.0.0-20220524092352-606d7b1e5f8a` (golang, `server/public/go.mod`)
- `github.com/elastic/go-elasticsearch/v8` `8.19.7` (golang, `server/go.mod`)
- `github.com/fatih/color` `1.19.0` (golang, `server/go.mod`)
- `github.com/francoispqt/gojay` `1.2.13` (golang, `server/public/go.mod`)
- `github.com/fxamacker/cbor/v2` `2.9.6` (golang, `server/go.mod`)
- `github.com/getsentry/sentry-go` `0.50.0` (golang, `server/go.mod`)
- `github.com/go-webauthn/webauthn` `0.18.2` (golang, `server/go.mod`)
- `github.com/goccy/go-yaml` `1.19.2` (golang, `server/go.mod`)
- `github.com/goccy/go-yaml` `1.19.2` (golang, `server/public/go.mod`)
- `github.com/golang-jwt/jwt/v5` `5.4.0` (golang, `server/go.mod`)
- `github.com/golang-migrate/migrate/v4` `4.20.1` (golang, `server/go.mod`)
- ... (+6223 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__cursor[".cursor"]:::atlasCategory
        mod__github_scripts_docs_ai[".github/scripts/docs-ai"]:::atlasCategory
        mod_api["api"]:::atlasCategory
        mod_api_server["api/server"]:::atlasCategory
        mod_docs_site["docs/site"]:::atlasCategory
        mod_e2e_tests_cypress["e2e-tests/cypress"]:::atlasCategory
        mod_e2e_tests_playwright["e2e-tests/playwright"]:::atlasCategory
        mod_e2e_tests_playwright_lib["e2e-tests/playwright/lib"]:::atlasCategory
        mod_e2e_tests_playwright_lib_src_containers_assets["e2e-tests/playwright/lib/src/containers/assets"]:::atlasCategory
        mod_e2e_tests_playwright_lib_src_containers_assets_webhook["e2e-tests/playwright/lib/src/containers/assets/webhook"]:::atlasCategory
        mod_server["server"]:::atlasCategory
        mod_server_public["server/public"]:::atlasCategory
        mod_webapp["webapp"]:::atlasCategory
        mod_webapp_channels["webapp/channels"]:::atlasCategory
        mod_webapp_platform_client["webapp/platform/client"]:::atlasCategory
        mod_webapp_platform_shared["webapp/platform/shared"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__cursor_Dockerfile[".cursor/Dockerfile"]:::atlasWorkflow
        art_e2e_tests_cypress_Dockerfile_webhook["e2e-tests/cypress/Dockerfile.webhook"]:::atlasWorkflow
        art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch["e2e-tests/playwright/lib/src/containers/assets/Dockerfile.elasticsearch"]:::atlasWorkflow
        art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch["e2e-tests/playwright/lib/src/containers/assets/Dockerfile.opensearch"]:::atlasWorkflow
        art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook["e2e-tests/playwright/lib/src/containers/assets/webhook/Dockerfile.webhook"]:::atlasWorkflow
        art_server_build_Dockerfile_buildenv["server/build/Dockerfile.buildenv"]:::atlasWorkflow
        art_server_build_Dockerfile_buildenv_fips["server/build/Dockerfile.buildenv-fips"]:::atlasWorkflow
        art_server_docker_compose_makefile_yml["server/docker-compose.makefile.yml"]:::atlasWorkflow
        art_server_docker_compose_pgvector_yml["server/docker-compose.pgvector.yml"]:::atlasWorkflow
        art_server_docker_compose_yaml["server/docker-compose.yaml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_api_yml_build["api.yml#build"]:::atlasJob
        job_build_server_image_yml_build_image["build-server-image.yml#build-image"]:::atlasJob
        job_build_server_image_yml_build_image_fips["build-server-image.yml#build-image-fips"]:::atlasJob
        job_changelog_scripts_test_yml_test["changelog-scripts-test.yml#test"]:::atlasJob
        job_codeql_analysis_yml_analyze["codeql-analysis.yml#analyze"]:::atlasJob
        job_config_change_checker_yml_check_release_notes["config-change-checker.yml#check-release-notes"]:::atlasJob
        job_docker_push_mirrored_yml_build_docker["docker-push-mirrored.yml#build-docker"]:::atlasJob
        job_docs_cd_yml_build_and_deploy["docs-cd.yml#build-and-deploy"]:::atlasJob
        job_docs_ci_yaml_build["docs-ci.yaml#build"]:::atlasJob
        job_docs_editor_review_label_yml_label["docs-editor-review-label.yml#label"]:::atlasJob
        job_docs_gap_yml_analyze["docs-gap.yml#analyze"]:::atlasJob
        job_docs_gap_yml_report["docs-gap.yml#report"]:::atlasJob
        job_docs_ime_render_yml_render["docs-ime-render.yml#render"]:::atlasJob
        job_docs_needed_reminder_yml_remind["docs-needed-reminder.yml#remind"]:::atlasJob
        job_docs_preview_cleanup_yml_cleanup["docs-preview-cleanup.yml#cleanup"]:::atlasJob
        job_docs_preview_template_yml_deploy["docs-preview-template.yml#deploy"]:::atlasJob
        job_docs_review_yml_review["docs-review.yml#review"]:::atlasJob
        job_docs_writer_merged_pr_yml_draft["docs-writer-merged-pr.yml#draft"]:::atlasJob
        job_docs_writer_merged_pr_yml_sync["docs-writer-merged-pr.yml#sync"]:::atlasJob
        job_e2e_ci_cache_warm_cypress_deps_yml_warm["e2e-ci-cache-warm-cypress-deps.yml#warm"]:::atlasJob
        job_e2e_ci_cache_warm_yml_warm["e2e-ci-cache-warm.yml#warm"]:::atlasJob
        job_e2e_tests_autofix_on_merge_yml_autofix["e2e-tests-autofix-on-merge.yml#autofix"]:::atlasJob
        job_e2e_tests_check_yml_check["e2e-tests-check.yml#check"]:::atlasJob
        job_e2e_tests_ci_yml_check_changes["e2e-tests-ci.yml#check-changes"]:::atlasJob
        job_e2e_tests_ci_yml_resolve_pr["e2e-tests-ci.yml#resolve-pr"]:::atlasJob
        job_e2e_tests_cypress_template_yml_prep_deps["e2e-tests-cypress-template.yml#prep-deps"]:::atlasJob
        job_e2e_tests_cypress_template_yml_workers["e2e-tests-cypress-template.yml#workers"]:::atlasJob
        job_e2e_tests_cypress_yml_generate_build_variables["e2e-tests-cypress.yml#generate-build-variables"]:::atlasJob
        job_e2e_tests_lane_result_yml_lane_result["e2e-tests-lane-result.yml#lane-result"]:::atlasJob
        job_e2e_tests_on_merge_yml_check_changes["e2e-tests-on-merge.yml#check-changes"]:::atlasJob
        job_e2e_tests_on_merge_yml_generate_build_variables["e2e-tests-on-merge.yml#generate-build-variables"]:::atlasJob
        job_e2e_tests_override_status_yml_override_status["e2e-tests-override-status.yml#override-status"]:::atlasJob
        job_e2e_tests_override_status_yml_resolve_pr["e2e-tests-override-status.yml#resolve-pr"]:::atlasJob
        job_e2e_tests_playwright_rolling_upgrades_template_yml_prep_deps["e2e-tests-playwright-rolling-upgrades-template.yml#prep-deps"]:::atlasJob
        job_e2e_tests_playwright_rolling_upgrades_template_yml_workers["e2e-tests-playwright-rolling-upgrades-template.yml#workers"]:::atlasJob
        job_e2e_tests_playwright_rolling_upgrades_yml_generate_build_variables["e2e-tests-playwright-rolling-upgrades.yml#generate-build-variables"]:::atlasJob
        job_e2e_tests_playwright_rolling_upgrades_yml_resolve_matrix["e2e-tests-playwright-rolling-upgrades.yml#resolve-matrix"]:::atlasJob
        job_e2e_tests_playwright_template_yml_prep_deps["e2e-tests-playwright-template.yml#prep-deps"]:::atlasJob
        job_e2e_tests_playwright_template_yml_workers["e2e-tests-playwright-template.yml#workers"]:::atlasJob
        job_e2e_tests_playwright_yml_generate_build_variables["e2e-tests-playwright.yml#generate-build-variables"]:::atlasJob
        job_e2e_tests_status_wiring_yml_test["e2e-tests-status-wiring.yml#test"]:::atlasJob
        job_e2e_tests_verified_label_yml_approve_e2e["e2e-tests-verified-label.yml#approve-e2e"]:::atlasJob
        job_i18n_ci_template_yml_buildenv["i18n-ci-template.yml#buildenv"]:::atlasJob
        job_i18n_project_check_yml_check["i18n-project-check.yml#check"]:::atlasJob
        job_migration_automation_yml_generate["migration-automation.yml#generate"]:::atlasJob
        job_mmctl_test_template_yml_test["mmctl-test-template.yml#test"]:::atlasJob
        job_performance_benchmarks_yml_cypress_run["performance-benchmarks.yml#cypress-run"]:::atlasJob
        job_pluginapi_testhelper_ci_yml_test["pluginapi-testhelper-ci.yml#test"]:::atlasJob
        job_server_ci_artifacts_yml_build_docker["server-ci-artifacts.yml#build-docker"]:::atlasJob
        job_server_ci_artifacts_yml_upload_artifacts["server-ci-artifacts.yml#upload-artifacts"]:::atlasJob
        job_server_ci_cache_warm_yml_warm["server-ci-cache-warm.yml#warm"]:::atlasJob
        job_server_ci_nightly_race_yml_buildenv["server-ci-nightly-race.yml#buildenv"]:::atlasJob
        job_server_ci_report_scripts_test_yml_test["server-ci-report-scripts-test.yml#test"]:::atlasJob
        job_server_ci_weekly_yml_buildenv["server-ci-weekly.yml#buildenv"]:::atlasJob
        job_server_ci_yml_buildenv["server-ci.yml#buildenv"]:::atlasJob
        job_server_image_check_yml_check["server-image-check.yml#check"]:::atlasJob
        job_server_test_merge_template_yml_merge["server-test-merge-template.yml#merge"]:::atlasJob
        job_server_test_template_yml_test["server-test-template.yml#test"]:::atlasJob
        job_tag_public_module_yaml_tag_public_module["tag-public-module.yaml#tag-public-module"]:::atlasJob
        job_webapp_ci_cache_warm_yml_warm["webapp-ci-cache-warm.yml#warm"]:::atlasJob
        job_webapp_ci_yml_build["webapp-ci.yml#build"]:::atlasJob
        job_webapp_ci_yml_check_external_links["webapp-ci.yml#check-external-links"]:::atlasJob
        job_webapp_ci_yml_check_i18n["webapp-ci.yml#check-i18n"]:::atlasJob
        job_webapp_ci_yml_check_lint["webapp-ci.yml#check-lint"]:::atlasJob
        job_webapp_ci_yml_check_lockfile["webapp-ci.yml#check-lockfile"]:::atlasJob
        job_webapp_ci_yml_check_types["webapp-ci.yml#check-types"]:::atlasJob
        job_webapp_ci_yml_test_channels["webapp-ci.yml#test-channels"]:::atlasJob
        job_webapp_ci_yml_test_mattermost_redux["webapp-ci.yml#test-mattermost-redux"]:::atlasJob
        job_webapp_ci_yml_test_platform["webapp-ci.yml#test-platform"]:::atlasJob
        job_webapp_ci_yml_upload_coverage["webapp-ci.yml#upload-coverage"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_aws["aws"]:::atlasTarget
        env_kubernetes["kubernetes"]:::atlasTarget
    end
    job_docs_cd_yml_build_and_deploy -->|DEPLOYS_TO| env_aws
    job_docs_preview_cleanup_yml_cleanup -->|DEPLOYS_TO| env_aws
    job_docs_preview_template_yml_deploy -->|DEPLOYS_TO| env_aws
    job_docs_writer_merged_pr_yml_draft -->|DEPLOYS_TO| env_kubernetes
    job_server_ci_artifacts_yml_upload_artifacts -->|DEPLOYS_TO| env_aws
    mod__cursor -->|PACKAGED_BY| art__cursor_Dockerfile
    mod__github_scripts_docs_ai -->|BUILT_BY| job_changelog_scripts_test_yml_test
    mod__github_scripts_docs_ai -->|BUILT_BY| job_docs_gap_yml_analyze
    mod__github_scripts_docs_ai -->|BUILT_BY| job_docs_gap_yml_report
    mod__github_scripts_docs_ai -->|BUILT_BY| job_docs_needed_reminder_yml_remind
    mod__github_scripts_docs_ai -->|BUILT_BY| job_docs_review_yml_review
    mod__github_scripts_docs_ai -->|BUILT_BY| job_docs_writer_merged_pr_yml_draft
    mod__github_scripts_docs_ai -->|BUILT_BY| job_docs_writer_merged_pr_yml_sync
    mod__github_scripts_docs_ai -->|BUILT_BY| job_e2e_tests_status_wiring_yml_test
    mod__github_scripts_docs_ai -->|BUILT_BY| job_server_ci_report_scripts_test_yml_test
    mod__github_scripts_docs_ai -->|DEPLOYED_BY| job_config_change_checker_yml_check_release_notes
    mod_api -->|BUILT_BY| job_api_yml_build
    mod_api -->|BUILT_BY| job_docs_editor_review_label_yml_label
    mod_api -->|BUILT_BY| job_docs_review_yml_review
    mod_api -->|BUILT_BY| job_docs_writer_merged_pr_yml_draft
    mod_api -->|BUILT_BY| job_docs_writer_merged_pr_yml_sync
    mod_api -->|BUILT_BY| job_e2e_ci_cache_warm_yml_warm
    mod_api -->|BUILT_BY| job_e2e_tests_autofix_on_merge_yml_autofix
    mod_api -->|BUILT_BY| job_e2e_tests_ci_yml_check_changes
    mod_api -->|BUILT_BY| job_e2e_tests_ci_yml_resolve_pr
    mod_api -->|BUILT_BY| job_e2e_tests_lane_result_yml_lane_result
    mod_api -->|BUILT_BY| job_e2e_tests_override_status_yml_override_status
    mod_api -->|BUILT_BY| job_e2e_tests_override_status_yml_resolve_pr
    mod_api -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_yml_resolve_matrix
    mod_api -->|BUILT_BY| job_e2e_tests_verified_label_yml_approve_e2e
    mod_api -->|BUILT_BY| job_mmctl_test_template_yml_test
    mod_api -->|BUILT_BY| job_pluginapi_testhelper_ci_yml_test
    mod_api -->|BUILT_BY| job_server_image_check_yml_check
    mod_api -->|BUILT_BY| job_server_test_template_yml_test
    mod_api -->|DEPLOYED_BY| job_docs_preview_template_yml_deploy
    mod_api -->|PACKAGED_BY| art_server_docker_compose_yaml
    mod_api_server -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_api_server -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch
    mod_api_server -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch
    mod_api_server -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook
    mod_api_server -->|PACKAGED_BY| art_server_docker_compose_yaml
    mod_docs_site -->|BUILT_BY| job_docs_ci_yaml_build
    mod_docs_site -->|BUILT_BY| job_docs_editor_review_label_yml_label
    mod_docs_site -->|BUILT_BY| job_docs_ime_render_yml_render
    mod_docs_site -->|DEPLOYED_BY| job_docs_cd_yml_build_and_deploy
    mod_docs_site -->|DEPLOYED_BY| job_docs_preview_template_yml_deploy
    mod_docs_site -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_tests_cypress -->|BUILT_BY| job_e2e_ci_cache_warm_cypress_deps_yml_warm
    mod_e2e_tests_cypress -->|BUILT_BY| job_e2e_ci_cache_warm_yml_warm
    mod_e2e_tests_cypress -->|BUILT_BY| job_e2e_tests_check_yml_check
    mod_e2e_tests_cypress -->|BUILT_BY| job_e2e_tests_cypress_template_yml_prep_deps
    mod_e2e_tests_cypress -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    mod_e2e_tests_cypress -->|PACKAGED_BY| art_e2e_tests_cypress_Dockerfile_webhook
    mod_e2e_tests_cypress -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_ci_cache_warm_yml_warm
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_check_yml_check
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_ci_yml_check_changes
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_on_merge_yml_check_changes
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_on_merge_yml_generate_build_variables
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_template_yml_prep_deps
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_template_yml_workers
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_yml_resolve_matrix
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_playwright_template_yml_prep_deps
    mod_e2e_tests_playwright -->|BUILT_BY| job_e2e_tests_playwright_template_yml_workers
    mod_e2e_tests_playwright -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook
    mod_e2e_tests_playwright_lib -->|BUILT_BY| job_e2e_tests_check_yml_check
    mod_e2e_tests_playwright_lib -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    mod_e2e_tests_playwright_lib -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_tests_playwright_lib -->|PACKAGED_BY| art_server_docker_compose_makefile_yml
    mod_e2e_tests_playwright_lib_src_containers_assets -->|BUILT_BY| job_e2e_tests_check_yml_check
    mod_e2e_tests_playwright_lib_src_containers_assets -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    mod_e2e_tests_playwright_lib_src_containers_assets -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch
    mod_e2e_tests_playwright_lib_src_containers_assets -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch
    mod_e2e_tests_playwright_lib_src_containers_assets_webhook -->|BUILT_BY| job_e2e_tests_check_yml_check
    mod_e2e_tests_playwright_lib_src_containers_assets_webhook -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    mod_e2e_tests_playwright_lib_src_containers_assets_webhook -->|PACKAGED_BY| art_e2e_tests_cypress_Dockerfile_webhook
    mod_e2e_tests_playwright_lib_src_containers_assets_webhook -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook
    mod_server -->|BUILT_BY| job_build_server_image_yml_build_image
    mod_server -->|BUILT_BY| job_build_server_image_yml_build_image_fips
    mod_server -->|BUILT_BY| job_codeql_analysis_yml_analyze
    mod_server -->|BUILT_BY| job_e2e_tests_autofix_on_merge_yml_autofix
    mod_server -->|BUILT_BY| job_e2e_tests_ci_yml_check_changes
    mod_server -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    mod_server -->|BUILT_BY| job_e2e_tests_cypress_yml_generate_build_variables
    mod_server -->|BUILT_BY| job_e2e_tests_on_merge_yml_check_changes
    mod_server -->|BUILT_BY| job_e2e_tests_on_merge_yml_generate_build_variables
    mod_server -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_yml_generate_build_variables
    mod_server -->|BUILT_BY| job_e2e_tests_playwright_yml_generate_build_variables
    mod_server -->|BUILT_BY| job_i18n_ci_template_yml_buildenv
    mod_server -->|BUILT_BY| job_mmctl_test_template_yml_test
    mod_server -->|BUILT_BY| job_performance_benchmarks_yml_cypress_run
    mod_server -->|BUILT_BY| job_server_ci_artifacts_yml_build_docker
    mod_server -->|BUILT_BY| job_server_ci_cache_warm_yml_warm
    mod_server -->|BUILT_BY| job_server_ci_nightly_race_yml_buildenv
    mod_server -->|BUILT_BY| job_server_ci_weekly_yml_buildenv
    mod_server -->|BUILT_BY| job_server_ci_yml_buildenv
    mod_server -->|BUILT_BY| job_server_image_check_yml_check
    mod_server -->|BUILT_BY| job_server_test_merge_template_yml_merge
    mod_server -->|BUILT_BY| job_server_test_template_yml_test
    mod_server -->|BUILT_BY| job_tag_public_module_yaml_tag_public_module
    mod_server -->|DEPLOYED_BY| job_docker_push_mirrored_yml_build_docker
    mod_server -->|DEPLOYED_BY| job_migration_automation_yml_generate
    mod_server -->|DEPLOYED_BY| job_server_ci_artifacts_yml_upload_artifacts
    mod_server -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_server -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch
    mod_server -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch
    mod_server -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook
    mod_server -->|PACKAGED_BY| art_server_build_Dockerfile_buildenv
    mod_server -->|PACKAGED_BY| art_server_build_Dockerfile_buildenv_fips
    mod_server -->|PACKAGED_BY| art_server_docker_compose_makefile_yml
    mod_server -->|PACKAGED_BY| art_server_docker_compose_pgvector_yml
    mod_server -->|PACKAGED_BY| art_server_docker_compose_yaml
    mod_server_public -->|BUILT_BY| job_pluginapi_testhelper_ci_yml_test
    mod_server_public -->|BUILT_BY| job_server_test_template_yml_test
    mod_server_public -->|BUILT_BY| job_tag_public_module_yaml_tag_public_module
    mod_webapp -->|BUILT_BY| job_e2e_tests_ci_yml_check_changes
    mod_webapp -->|BUILT_BY| job_e2e_tests_on_merge_yml_generate_build_variables
    mod_webapp -->|BUILT_BY| job_i18n_project_check_yml_check
    mod_webapp -->|BUILT_BY| job_performance_benchmarks_yml_cypress_run
    mod_webapp -->|BUILT_BY| job_webapp_ci_cache_warm_yml_warm
    mod_webapp -->|BUILT_BY| job_webapp_ci_yml_build
    mod_webapp -->|BUILT_BY| job_webapp_ci_yml_check_external_links
    mod_webapp -->|BUILT_BY| job_webapp_ci_yml_check_i18n
    mod_webapp -->|BUILT_BY| job_webapp_ci_yml_check_lint
    mod_webapp -->|BUILT_BY| job_webapp_ci_yml_check_lockfile
    mod_webapp -->|BUILT_BY| job_webapp_ci_yml_check_types
    mod_webapp -->|BUILT_BY| job_webapp_ci_yml_test_platform
    mod_webapp_channels -->|BUILT_BY| job_webapp_ci_yml_check_i18n
    mod_webapp_channels -->|BUILT_BY| job_webapp_ci_yml_test_channels
    mod_webapp_channels -->|BUILT_BY| job_webapp_ci_yml_test_mattermost_redux
    mod_webapp_channels -->|BUILT_BY| job_webapp_ci_yml_upload_coverage
    mod_webapp_platform_client -->|PACKAGED_BY| art_e2e_tests_cypress_Dockerfile_webhook
    mod_webapp_platform_client -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook
    mod_webapp_platform_shared -->|PACKAGED_BY| art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook
    mod_webapp_platform_shared -->|PACKAGED_BY| art_server_docker_compose_makefile_yml
    art_e2e_tests_cypress_Dockerfile_webhook -->|BUILT_BY| job_e2e_ci_cache_warm_cypress_deps_yml_warm
    art_e2e_tests_cypress_Dockerfile_webhook -->|BUILT_BY| job_e2e_ci_cache_warm_yml_warm
    art_e2e_tests_cypress_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_check_yml_check
    art_e2e_tests_cypress_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_cypress_template_yml_prep_deps
    art_e2e_tests_cypress_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch -->|BUILT_BY| job_e2e_ci_cache_warm_yml_warm
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch -->|BUILT_BY| job_e2e_tests_check_yml_check
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_template_yml_prep_deps
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_template_yml_workers
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_yml_resolve_matrix
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch -->|BUILT_BY| job_e2e_tests_playwright_template_yml_prep_deps
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_elasticsearch -->|BUILT_BY| job_e2e_tests_playwright_template_yml_workers
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch -->|BUILT_BY| job_e2e_ci_cache_warm_yml_warm
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch -->|BUILT_BY| job_e2e_tests_check_yml_check
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_template_yml_prep_deps
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_template_yml_workers
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_yml_resolve_matrix
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch -->|BUILT_BY| job_e2e_tests_playwright_template_yml_prep_deps
    art_e2e_tests_playwright_lib_src_containers_assets_Dockerfile_opensearch -->|BUILT_BY| job_e2e_tests_playwright_template_yml_workers
    art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook -->|BUILT_BY| job_e2e_ci_cache_warm_yml_warm
    art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_check_yml_check
    art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_cypress_template_yml_workers
    art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_template_yml_prep_deps
    art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_template_yml_workers
    art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_playwright_rolling_upgrades_yml_resolve_matrix
    art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_playwright_template_yml_prep_deps
    art_e2e_tests_playwright_lib_src_containers_assets_webhook_Dockerfile_webhook -->|BUILT_BY| job_e2e_tests_playwright_template_yml_workers
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_build_server_image_yml_build_image
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_build_server_image_yml_build_image_fips
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_e2e_tests_ci_yml_check_changes
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_e2e_tests_on_merge_yml_check_changes
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_e2e_tests_on_merge_yml_generate_build_variables
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_i18n_ci_template_yml_buildenv
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_mmctl_test_template_yml_test
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_server_ci_artifacts_yml_build_docker
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_server_ci_cache_warm_yml_warm
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_server_ci_nightly_race_yml_buildenv
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_server_ci_weekly_yml_buildenv
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_server_ci_yml_buildenv
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_server_test_merge_template_yml_merge
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_server_test_template_yml_test
    art_server_docker_compose_makefile_yml -->|BUILT_BY| job_tag_public_module_yaml_tag_public_module
    art_server_docker_compose_makefile_yml -->|DEPLOYED_BY| job_docker_push_mirrored_yml_build_docker
    art_server_docker_compose_makefile_yml -->|DEPLOYED_BY| job_migration_automation_yml_generate
    art_server_docker_compose_makefile_yml -->|DEPLOYED_BY| job_server_ci_artifacts_yml_upload_artifacts
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_build_server_image_yml_build_image
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_build_server_image_yml_build_image_fips
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_e2e_tests_ci_yml_check_changes
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_e2e_tests_on_merge_yml_check_changes
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_e2e_tests_on_merge_yml_generate_build_variables
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_i18n_ci_template_yml_buildenv
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_mmctl_test_template_yml_test
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_server_ci_artifacts_yml_build_docker
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_server_ci_cache_warm_yml_warm
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_server_ci_nightly_race_yml_buildenv
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_server_ci_weekly_yml_buildenv
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_server_ci_yml_buildenv
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_server_test_merge_template_yml_merge
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_server_test_template_yml_test
    art_server_docker_compose_pgvector_yml -->|BUILT_BY| job_tag_public_module_yaml_tag_public_module
    art_server_docker_compose_pgvector_yml -->|DEPLOYED_BY| job_docker_push_mirrored_yml_build_docker
    art_server_docker_compose_pgvector_yml -->|DEPLOYED_BY| job_migration_automation_yml_generate
    art_server_docker_compose_pgvector_yml -->|DEPLOYED_BY| job_server_ci_artifacts_yml_upload_artifacts
    art_server_docker_compose_yaml -->|BUILT_BY| job_build_server_image_yml_build_image
    art_server_docker_compose_yaml -->|BUILT_BY| job_build_server_image_yml_build_image_fips
    art_server_docker_compose_yaml -->|BUILT_BY| job_e2e_tests_ci_yml_check_changes
    art_server_docker_compose_yaml -->|BUILT_BY| job_e2e_tests_on_merge_yml_check_changes
    art_server_docker_compose_yaml -->|BUILT_BY| job_e2e_tests_on_merge_yml_generate_build_variables
    art_server_docker_compose_yaml -->|BUILT_BY| job_i18n_ci_template_yml_buildenv
    art_server_docker_compose_yaml -->|BUILT_BY| job_mmctl_test_template_yml_test
    art_server_docker_compose_yaml -->|BUILT_BY| job_server_ci_artifacts_yml_build_docker
    art_server_docker_compose_yaml -->|BUILT_BY| job_server_ci_cache_warm_yml_warm
    art_server_docker_compose_yaml -->|BUILT_BY| job_server_ci_nightly_race_yml_buildenv
    art_server_docker_compose_yaml -->|BUILT_BY| job_server_ci_weekly_yml_buildenv
    art_server_docker_compose_yaml -->|BUILT_BY| job_server_ci_yml_buildenv
    art_server_docker_compose_yaml -->|BUILT_BY| job_server_test_merge_template_yml_merge
    art_server_docker_compose_yaml -->|BUILT_BY| job_server_test_template_yml_test
    art_server_docker_compose_yaml -->|BUILT_BY| job_tag_public_module_yaml_tag_public_module
    art_server_docker_compose_yaml -->|DEPLOYED_BY| job_docker_push_mirrored_yml_build_docker
    art_server_docker_compose_yaml -->|DEPLOYED_BY| job_migration_automation_yml_generate
    art_server_docker_compose_yaml -->|DEPLOYED_BY| job_server_ci_artifacts_yml_upload_artifacts
```

- `docs-cd.yml#build-and-deploy` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `docs-preview-cleanup.yml#cleanup` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `docs-preview-template.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `docs-writer-merged-pr.yml#draft` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `server-ci-artifacts.yml#upload-artifacts` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `.cursor` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `.github/scripts/docs-ai` (code_module) --[BUILT_BY]--> `changelog-scripts-test.yml#test` (ci_job)
- `.github/scripts/docs-ai` (code_module) --[BUILT_BY]--> `docs-gap.yml#analyze` (ci_job)
- `.github/scripts/docs-ai` (code_module) --[BUILT_BY]--> `docs-gap.yml#report` (ci_job)
- `.github/scripts/docs-ai` (code_module) --[BUILT_BY]--> `docs-needed-reminder.yml#remind` (ci_job)
- `.github/scripts/docs-ai` (code_module) --[BUILT_BY]--> `docs-review.yml#review` (ci_job)
- `.github/scripts/docs-ai` (code_module) --[BUILT_BY]--> `docs-writer-merged-pr.yml#draft` (ci_job)
- `.github/scripts/docs-ai` (code_module) --[BUILT_BY]--> `docs-writer-merged-pr.yml#sync` (ci_job)
- `.github/scripts/docs-ai` (code_module) --[BUILT_BY]--> `e2e-tests-status-wiring.yml#test` (ci_job)
- `.github/scripts/docs-ai` (code_module) --[BUILT_BY]--> `server-ci-report-scripts-test.yml#test` (ci_job)
- `.github/scripts/docs-ai` (code_module) --[DEPLOYED_BY]--> `config-change-checker.yml#check-release-notes` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `api.yml#build` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `docs-editor-review-label.yml#label` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `docs-review.yml#review` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `docs-writer-merged-pr.yml#draft` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `docs-writer-merged-pr.yml#sync` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `e2e-ci-cache-warm.yml#warm` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `e2e-tests-autofix-on-merge.yml#autofix` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `e2e-tests-ci.yml#check-changes` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `e2e-tests-ci.yml#resolve-pr` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `e2e-tests-lane-result.yml#lane-result` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `e2e-tests-override-status.yml#override-status` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `e2e-tests-override-status.yml#resolve-pr` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `e2e-tests-playwright-rolling-upgrades.yml#resolve-matrix` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `e2e-tests-verified-label.yml#approve-e2e` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `mmctl-test-template.yml#test` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `pluginapi-testhelper-ci.yml#test` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `server-image-check.yml#check` (ci_job)
- `api` (code_module) --[BUILT_BY]--> `server-test-template.yml#test` (ci_job)
- `api` (code_module) --[DEPLOYED_BY]--> `docs-preview-template.yml#deploy` (ci_job)
- `api` (code_module) --[PACKAGED_BY]--> `server/docker-compose.yaml` (container)
- `api/server` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `api/server` (code_module) --[PACKAGED_BY]--> `e2e-tests/playwright/lib/src/containers/assets/Dockerfile.elasticsearch` (container)
- `api/server` (code_module) --[PACKAGED_BY]--> `e2e-tests/playwright/lib/src/containers/assets/Dockerfile.opensearch` (container)
- `api/server` (code_module) --[PACKAGED_BY]--> `e2e-tests/playwright/lib/src/containers/assets/webhook/Dockerfile.webhook` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost (66 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (41 workflows · 80 jobs)"]
    direction TB
    subgraph sg_wf_26_E2E_Tests___Cypress_Template__test_system_io_dispatch_["E2E Tests - Cypress Template (test system io dispatch) (6 jobs)"]
      direction TB
      wf_26_E2E_Tests___Cypress_Template__test_system_io_dispatch_(["Trigger: E2E Tests - Cypress Template (test system io dispatch)"]):::atlasWorkflow
      job_26_prepare_run["prepare-run"]:::atlasJob
      job_26_prep_deps["prep-deps"]:::atlasJob
      job_26_dispatch_begin["dispatch-begin"]:::atlasJob
      wf_26_E2E_Tests___Cypress_Template__test_system_io_dispatch_ --> job_26_prepare_run
      wf_26_E2E_Tests___Cypress_Template__test_system_io_dispatch_ --> job_26_prep_deps
      job_26_prepare_run --> job_26_dispatch_begin
      job_26_prep_deps --> job_26_dispatch_begin
    end
    pipeline_root --> wf_26_E2E_Tests___Cypress_Template__test_system_io_dispatch_
    subgraph sg_wf_63_Web_App_CI["Web App CI (10 jobs)"]
      direction TB
      wf_63_Web_App_CI(["Trigger: Web App CI"]):::atlasWorkflow
      job_63_check_lint["check-lint"]:::atlasJob
      job_63_check_lockfile["check-lockfile"]:::atlasJob
      job_63_check_i18n["check-i18n"]:::atlasJob
      wf_63_Web_App_CI --> job_63_check_lint
      wf_63_Web_App_CI --> job_63_check_lockfile
      job_63_check_lint --> job_63_check_i18n
    end
    pipeline_root --> wf_63_Web_App_CI
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (17 workflows · 52 jobs)"]
    direction TB
    subgraph sg_wf_25_E2E_Tests__pull_request_["E2E Tests (pull request) (9 jobs)"]
      direction TB
      wf_25_E2E_Tests__pull_request_(["Trigger: E2E Tests (pull request)"]):::atlasWorkflow
      job_25_resolve_pr["resolve-pr"]:::atlasJob
      job_25_check_changes["check-changes"]:::atlasJob
      job_25_server_image_enterprise["server-image-enterprise"]:::atlasJob
      wf_25_E2E_Tests__pull_request_ --> job_25_resolve_pr
      job_25_resolve_pr --> job_25_check_changes
      job_25_resolve_pr --> job_25_server_image_enterprise
      job_25_check_changes --> job_25_server_image_enterprise
    end
    pipeline_root --> wf_25_E2E_Tests__pull_request_
    subgraph sg_wf_56_Server_CI["Server CI (18 jobs)"]
      direction TB
      wf_56_Server_CI(["Trigger: Server CI"]):::atlasWorkflow
      job_56_buildenv["buildenv"]:::atlasJob
      job_56_check_generated["check-generated"]:::atlasJob
      job_56_check_backport_migrations["check-backport-migrations"]:::atlasJob
      wf_56_Server_CI --> job_56_buildenv
      job_56_buildenv --> job_56_check_generated
      job_56_buildenv --> job_56_check_backport_migrations
    end
    pipeline_root --> wf_56_Server_CI
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (4 workflows · 19 jobs)"]
    direction TB
    subgraph sg_wf_29_E2E_Tests__master_release___merge_["E2E Tests (master/release - merge) (9 jobs)"]
      direction TB
      wf_29_E2E_Tests__master_release___merge_(["Trigger: E2E Tests (master/release - merge)"]):::atlasWorkflow
      job_29_generate_build_variables["generate-build-variables"]:::atlasJob
      job_29_check_changes["check-changes"]:::atlasJob
      job_29_server_image_enterprise["server-image-enterprise"]:::atlasJob
      wf_29_E2E_Tests__master_release___merge_ --> job_29_generate_build_variables
      wf_29_E2E_Tests__master_release___merge_ --> job_29_check_changes
      job_29_generate_build_variables --> job_29_server_image_enterprise
    end
    pipeline_root --> wf_29_E2E_Tests__master_release___merge_
    subgraph sg_wf_30_E2E_Tests__release_cut_["E2E Tests (release cut) (8 jobs)"]
      direction TB
      wf_30_E2E_Tests__release_cut_(["Trigger: E2E Tests (release cut)"]):::atlasWorkflow
      job_30_validate["validate"]:::atlasJob
      wf_30_E2E_Tests__release_cut_ --> job_30_validate
    end
    pipeline_root --> wf_30_E2E_Tests__release_cut_
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (2 workflows · 2 jobs)"]
    direction TB
    wf_49_Sentry_Upload["Sentry Upload (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_49_Sentry_Upload
    wf_65_Performance_Benchmarks["Performance Benchmarks (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_65_Performance_Benchmarks
  end
  subgraph sg_grp_4_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    wf_5_CodeQL["CodeQL (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_5_CodeQL
    wf_48_Scorecards_supply_chain_security["Scorecards supply-chain security (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_48_Scorecards_supply_chain_security
  end
  wf_more["+56 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
