---
title: Architecture — mattermost/desktop
description: Arc42 and Pipeline report for mattermost/desktop
---

# Repository Architecture Analysis: mattermost/desktop

## Metadata
- **SHA**: `5ee33b8698c53b033afb973a1c8b570edf63848d`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.35
- **avg_cyclomatic_complexity**: 3.42
- **component_count**: 231
- **dead_code_count**: 22
- **dead_code_symbols**: 22 entry(ies)
- **duplication_pct**: 86.46
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 558
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 92664
- **max_cognitive_complexity**: 108
- **max_cyclomatic_complexity**: 107
- **sloc**: 76040
- **test_file_count**: 207

# Architecture: mattermost/desktop

## Context
- **Repository**: `mattermost/desktop`
- **SHA**: `5ee33b8698c53b033afb973a1c8b570edf63848d`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/desktop
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["mattermost/desktop (231 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (224)"]
      direction TB
      dir_0_src["src (224)"]:::atlasCategory
      sub_0_0_common["common (198)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_common
      sub_0_1_renderer["renderer (25)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_renderer
      sub_0_2_main["main (1)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_main
    end
    repo_root --> dir_0_src
    dir_1_e2e["e2e (5)"]:::atlasCategory
    repo_root --> dir_1_e2e
    dir_2__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_2__root_
    dir_3_api_types["api-types (1)"]:::atlasCategory
    repo_root --> dir_3_api_types
```

## Component Details

Showing top 60 representative components out of 231 across 4 module group(s):

- **Module `src`** (224 components — UI_COMPONENT: 223, SERVICE: 1)
- **Module `e2e`** (5 components — UI_COMPONENT: 4, MODULE: 1)
- **Module `(root)`** (1 components — MODULE: 1)
- **Module `api-types`** (1 components — MODULE: 1)

- **NotificationSetting** (`src/renderer/components/SettingsModal/components/NotificationSetting.tsx`): UI_COMPONENT (deps: CheckSetting, RadioSetting)
- **SpellCheckerSetting** (`src/renderer/components/SettingsModal/components/SpellCheckerSetting.tsx`): UI_COMPONENT (deps: CheckSetting, SelectSetting)
- **SessionAttributesSetting** (`src/renderer/components/SettingsModal/components/SessionAttributesSetting.tsx`): UI_COMPONENT (deps: CheckSetting)
- **UpdatesSetting** (`src/renderer/components/SettingsModal/components/UpdatesSetting.tsx`): UI_COMPONENT (deps: CheckSetting)
- **@mattermost/desktop-api** (`api-types/package.json`): MODULE
- **ACTIVE_TAB_CHANGED** (`src/common/communication.ts`): UI_COMPONENT
- **ADD_SERVER** (`src/common/communication.ts`): UI_COMPONENT
- **APP_MENU_WILL_CLOSE** (`src/common/communication.ts`): UI_COMPONENT
- **BOOKMARK_BAR_ITEM_SELECTORS** (`e2e/helpers/channelMenu.ts`): UI_COMPONENT
- **BOOKMARK_BAR_LINK_SELECTORS** (`e2e/helpers/channelMenu.ts`): UI_COMPONENT
- **BROWSER_HISTORY_PUSH** (`src/common/communication.ts`): UI_COMPONENT
- **BROWSER_HISTORY_STATUS_UPDATED** (`src/common/communication.ts`): UI_COMPONENT
- **BasePage** (`src/renderer/components/BasePage/BasePage.tsx`): UI_COMPONENT
- **CALLS_ERROR** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_JOINED_CALL** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_JOIN_CALL** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_JOIN_REQUEST** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_LEAVE_CALL** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_LINK_CLICK** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_POPOUT_FOCUS** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_WIDGET_OPEN_STOP_RECORDING_MODAL** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_WIDGET_OPEN_THREAD** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_WIDGET_OPEN_USER_SETTINGS** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_WIDGET_RESIZE** (`src/common/communication.ts`): UI_COMPONENT
- **CALLS_WIDGET_SHARE_SCREEN** (`src/common/communication.ts`): UI_COMPONENT
- **CAN_POPOUT** (`src/common/communication.ts`): UI_COMPONENT
- **CAN_USE_POPOUT_OPTION** (`src/common/communication.ts`): UI_COMPONENT
- **CHECK_FOR_UPDATES** (`src/common/communication.ts`): UI_COMPONENT
- **CLEAR_CACHE_AND_RELOAD** (`src/common/communication.ts`): UI_COMPONENT
- **CLOSE_DOWNLOADS_DROPDOWN** (`src/common/communication.ts`): UI_COMPONENT
- **CLOSE_DOWNLOADS_DROPDOWN_MENU** (`src/common/communication.ts`): UI_COMPONENT
- **CLOSE_SERVERS_DROPDOWN** (`src/common/communication.ts`): UI_COMPONENT
- **CLOSE_TAB** (`src/common/communication.ts`): UI_COMPONENT
- **COPY_LINK_SELECTORS** (`e2e/helpers/channelMenu.ts`): UI_COMPONENT
- **CREATE_NEW_TAB** (`src/common/communication.ts`): UI_COMPONENT
- **CREATE_NEW_WINDOW** (`src/common/communication.ts`): UI_COMPONENT
- **CertificateStore** (`src/main/security/certificateStore.ts`): SERVICE
- **CheckSetting** (`src/renderer/components/SettingsModal/components/CheckSetting.tsx`): UI_COMPONENT
- **ConnectionErrorView** (`src/renderer/components/ConnectionErrorView.tsx`): UI_COMPONENT
- **DARK_MODE_CHANGE** (`src/common/communication.ts`): UI_COMPONENT
- **DESKTOP_SOURCES_MODAL_REQUEST** (`src/common/communication.ts`): UI_COMPONENT
- **DEVELOPER_MODE_UPDATED** (`src/common/communication.ts`): UI_COMPONENT
- **DOUBLE_CLICK_ON_WINDOW** (`src/common/communication.ts`): UI_COMPONENT
- **DOWNLOADS_DROPDOWN_FOCUSED** (`src/common/communication.ts`): UI_COMPONENT
- **DOWNLOADS_DROPDOWN_MENU_CANCEL_DOWNLOAD** (`src/common/communication.ts`): UI_COMPONENT
- **DOWNLOADS_DROPDOWN_MENU_CLEAR_FILE** (`src/common/communication.ts`): UI_COMPONENT
- **DOWNLOADS_DROPDOWN_MENU_OPEN_FILE** (`src/common/communication.ts`): UI_COMPONENT
- **DOWNLOADS_DROPDOWN_MENU_SHOW_FILE_IN_FOLDER** (`src/common/communication.ts`): UI_COMPONENT
- **DOWNLOADS_DROPDOWN_OPEN_FILE** (`src/common/communication.ts`): UI_COMPONENT
- **DOWNLOAD_UPDATE_MANUALLY** (`src/common/communication.ts`): UI_COMPONENT
- **DestructiveConfirmationModal** (`src/renderer/components/DestructiveConfirmModal.tsx`): UI_COMPONENT
- **DeveloperModeIndicator** (`src/renderer/components/DeveloperModeIndicator/DeveloperModeIndicator.tsx`): UI_COMPONENT
- **DownloadSetting** (`src/renderer/components/SettingsModal/components/DownloadSetting.tsx`): UI_COMPONENT
- **EDIT_SERVER** (`src/common/communication.ts`): UI_COMPONENT
- **EMIT_CONFIGURATION** (`src/common/communication.ts`): UI_COMPONENT
- **EXIT_FULLSCREEN** (`src/common/communication.ts`): UI_COMPONENT
- **ErrorView** (`src/renderer/components/ErrorView/ErrorView.tsx`): UI_COMPONENT
- **FOCUS_THREE_DOT_MENU** (`src/common/communication.ts`): UI_COMPONENT
- **GET_ACTIVE_TAB_FOR_SERVER** (`src/common/communication.ts`): UI_COMPONENT
- **GET_APP_INFO** (`src/common/communication.ts`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (36.18/100)
- **Technical Debt Score**: 63.82
- **Estimated Remediation Effort**: 609.25h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 28.32 | 0.20 | avg_cc=3.42, max_cc=107, duplication=86.46%, dead_code=22 |
| Dependency Health | `A` | 96.46 | 0.15 | dependencies=1793, outdated=0, vulnerable=127, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=3.35, max_cognitive=108, fitness_violations=3, oversized_files=8 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=26, operational_antipatterns=48, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=445, secrets=6, pipeline_security_findings=47 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (86.46) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (108.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (107.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1793 | **Vulnerabilities**: 445 | **Secrets**: 6

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `7.5.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27p8-2357-5qqv`** `@xmldom/xmldom` `0.8.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2gqq-gqf2-x968`** `undici` `8.7.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2gqq-gqf2-x968`** `undici` `7.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2jfj-6hjv-fm6j`** `undici` `8.7.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2jfj-6hjv-fm6j`** `undici` `7.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `8.7.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `7.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v35-w6hq-6mfw`** `@xmldom/xmldom` `0.8.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `6.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-343g-5v7x-x325`** `tar` `7.5.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37qj-frw5-hhjh`** `fast-xml-parser` `5.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37qj-frw5-hhjh`** `fast-xml-parser` `5.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.100.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.100.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.1` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `i18n/ja.json:170` (`"renderer.components.configureServer.error.basicAuthRequired": "このサー***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `i18n/ja.json:172` (`"renderer.components.configureServer.error.preAuthRequired": "このサー***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `i18n/zh-CN.json:170` (`"renderer.components.configureServer.error.basicAuthRequired": "此服务器***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `i18n/zh-CN.json:172` (`"renderer.components.configureServer.error.preAuthRequired": "此服务器***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `i18n/zh-TW.json:170` (`"renderer.components.configureServer.error.basicAuthRequired": "此伺服器***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `i18n/zh-TW.json:172` (`"renderer.components.configureServer.error.preAuthRequired": "此伺服器***REDACTED***",`)

### Inventory Sample
- `@babel/preset-env` `7.24.0` (npm, `package-lock.json`)
- `@babel/preset-env` `7.24.0` (npm, `package.json`)
- `@babel/preset-react` `7.23.3` (npm, `package-lock.json`)
- `@babel/preset-react` `7.23.3` (npm, `package.json`)
- `@babel/preset-typescript` `7.23.3` (npm, `package-lock.json`)
- `@babel/preset-typescript` `7.23.3` (npm, `package.json`)
- `@electron/fuses` `1.8.0` (npm, `package-lock.json`)
- `@electron/fuses` `1.8.0` (npm, `package.json`)
- `@emotion/react` `11.11.4` (npm, `package-lock.json`)
- `@emotion/react` `11.11.4` (npm, `package.json`)
- `@floating-ui/react` `0.26.28` (npm, `package-lock.json`)
- `@floating-ui/react` `0.26.28` (npm, `package.json`)
- `@formatjs/cli` `6.7.4` (npm, `package-lock.json`)
- `@formatjs/cli` `6.7.4` (npm, `package.json`)
- `@formatjs/icu-messageformat-parser` `2.7.6` (npm, `package-lock.json`)
- `@formatjs/icu-messageformat-parser` `2.7.6` (npm, `package.json`)
- `@formatjs/intl-localematcher` `0.5.4` (npm, `package-lock.json`)
- `@formatjs/intl-localematcher` `0.5.4` (npm, `package.json`)
- `@mattermost/compass-icons` `0.1.45` (npm, `package-lock.json`)
- `@mattermost/compass-icons` `0.1.45` (npm, `package.json`)
- `@mattermost/desktop-api` `*` (npm, `package.json`)
- `@mattermost/eslint-plugin` `1.1.0-0` (npm, `package-lock.json`)
- `@mattermost/eslint-plugin` `1.1.0-0` (npm, `package.json`)
- `@playwright/test` `1.64.1` (npm, `e2e/package-lock.json`)
- `@playwright/test` `1.64.1` (npm, `e2e/package.json`)
- `@sentry/electron` `7.11.0` (npm, `package-lock.json`)
- `@sentry/electron` `7.11.0` (npm, `package.json`)
- `@types/auto-launch` `5.0.5` (npm, `package-lock.json`)
- `@types/auto-launch` `5.0.5` (npm, `package.json`)
- `@types/jest` `29.4.1` (npm, `package-lock.json`)
- ... (+1763 more dependencies)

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
        mod_e2e["e2e"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__cursor_Dockerfile[".cursor/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_compatibility_matrix_testing_yml_calculate_commit_hash["compatibility-matrix-testing.yml#calculate-commit-hash"]:::atlasJob
        job_compatibility_matrix_testing_yml_cmt_triage["compatibility-matrix-testing.yml#cmt-triage"]:::atlasJob
        job_compatibility_matrix_testing_yml_update_initial_status["compatibility-matrix-testing.yml#update-initial-status"]:::atlasJob
        job_e2e_functional_template_yml_e2e["e2e-functional-template.yml#e2e"]:::atlasJob
        job_e2e_functional_yml_prepare_matrix["e2e-functional.yml#prepare-matrix"]:::atlasJob
        job_e2e_functional_yml_tsio_triage["e2e-functional.yml#tsio-triage"]:::atlasJob
        job_e2e_policy_yml_policy["e2e-policy.yml#policy"]:::atlasJob
        job_nightly_main_yml_upload_to_s3["nightly-main.yml#upload-to-s3"]:::atlasJob
        job_nightly_rainforest_yml_upload_to_s3_daily["nightly-rainforest.yml#upload-to-s3-daily"]:::atlasJob
        job_release_yaml_upload_to_s3["release.yaml#upload-to-s3"]:::atlasJob
        job_update_latest_version_yml_update_latest_version["update-latest-version.yml#update-latest-version"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_aws["aws"]:::atlasTarget
    end
    job_nightly_main_yml_upload_to_s3 -->|DEPLOYS_TO| env_aws
    job_nightly_rainforest_yml_upload_to_s3_daily -->|DEPLOYS_TO| env_aws
    job_release_yaml_upload_to_s3 -->|DEPLOYS_TO| env_aws
    job_update_latest_version_yml_update_latest_version -->|DEPLOYS_TO| env_aws
    mod__cursor -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e -->|BUILT_BY| job_compatibility_matrix_testing_yml_calculate_commit_hash
    mod_e2e -->|BUILT_BY| job_compatibility_matrix_testing_yml_cmt_triage
    mod_e2e -->|BUILT_BY| job_compatibility_matrix_testing_yml_update_initial_status
    mod_e2e -->|BUILT_BY| job_e2e_functional_template_yml_e2e
    mod_e2e -->|BUILT_BY| job_e2e_functional_yml_prepare_matrix
    mod_e2e -->|BUILT_BY| job_e2e_functional_yml_tsio_triage
    mod_e2e -->|BUILT_BY| job_e2e_policy_yml_policy
```

- `nightly-main.yml#upload-to-s3` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `nightly-rainforest.yml#upload-to-s3-daily` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `release.yaml#upload-to-s3` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `update-latest-version.yml#update-latest-version` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `.cursor` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e` (code_module) --[BUILT_BY]--> `compatibility-matrix-testing.yml#calculate-commit-hash` (ci_job)
- `e2e` (code_module) --[BUILT_BY]--> `compatibility-matrix-testing.yml#cmt-triage` (ci_job)
- `e2e` (code_module) --[BUILT_BY]--> `compatibility-matrix-testing.yml#update-initial-status` (ci_job)
- `e2e` (code_module) --[BUILT_BY]--> `e2e-functional-template.yml#e2e` (ci_job)
- `e2e` (code_module) --[BUILT_BY]--> `e2e-functional.yml#prepare-matrix` (ci_job)
- `e2e` (code_module) --[BUILT_BY]--> `e2e-functional.yml#tsio-triage` (ci_job)
- `e2e` (code_module) --[BUILT_BY]--> `e2e-policy.yml#policy` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/desktop
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/desktop (26 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (9 workflows · 45 jobs)"]
    direction TB
    subgraph sg_wf_4_Compatibility_Matrix_Testing["Compatibility Matrix Testing (11 jobs)"]
      direction TB
      wf_4_Compatibility_Matrix_Testing(["Trigger: Compatibility Matrix Testing"]):::atlasWorkflow
      job_4_upload_cmt_server_detals["upload-cmt-server-detals"]:::atlasJob
      job_4_calculate_commit_hash["calculate-commit-hash"]:::atlasJob
      job_4_update_initial_status["update-initial-status"]:::atlasJob
      wf_4_Compatibility_Matrix_Testing --> job_4_upload_cmt_server_detals
      wf_4_Compatibility_Matrix_Testing --> job_4_calculate_commit_hash
      job_4_calculate_commit_hash --> job_4_update_initial_status
    end
    pipeline_root --> wf_4_Compatibility_Matrix_Testing
    subgraph sg_wf_7_Electron_Playwright_Tests["Electron Playwright Tests (18 jobs)"]
      direction TB
      wf_7_Electron_Playwright_Tests(["Trigger: Electron Playwright Tests"]):::atlasWorkflow
      job_7_prepare_matrix["prepare-matrix"]:::atlasJob
      job_7_update_initial_status["update-initial-status"]:::atlasJob
      job_7_e2e_linux_install["e2e-linux-install"]:::atlasJob
      wf_7_Electron_Playwright_Tests --> job_7_prepare_matrix
      job_7_prepare_matrix --> job_7_update_initial_status
      job_7_prepare_matrix --> job_7_e2e_linux_install
      job_7_update_initial_status --> job_7_e2e_linux_install
    end
    pipeline_root --> wf_7_Electron_Playwright_Tests
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (8 workflows · 15 jobs)"]
    direction TB
    subgraph sg_wf_0_build_for_pr["build-for-pr (4 jobs)"]
      direction TB
      wf_0_build_for_pr(["Trigger: build-for-pr"]):::atlasWorkflow
      job_0_build_linux_for_pr["build-linux-for-pr"]:::atlasJob
      job_0_windows_install_deps["windows-install-deps"]:::atlasJob
      job_0_build_win_for_pr["build-win-for-pr"]:::atlasJob
      wf_0_build_for_pr --> job_0_build_linux_for_pr
      wf_0_build_for_pr --> job_0_windows_install_deps
      job_0_windows_install_deps --> job_0_build_win_for_pr
    end
    pipeline_root --> wf_0_build_for_pr
    subgraph sg_wf_1_ci["ci (5 jobs)"]
      direction TB
      wf_1_ci(["Trigger: ci"]):::atlasWorkflow
      job_1_build_linux["build-linux"]:::atlasJob
      job_1_windows_install_deps["windows-install-deps"]:::atlasJob
      job_1_build_win_no_installer["build-win-no-installer"]:::atlasJob
      wf_1_ci --> job_1_build_linux
      wf_1_ci --> job_1_windows_install_deps
      job_1_windows_install_deps --> job_1_build_win_no_installer
    end
    pipeline_root --> wf_1_ci
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (4 workflows · 10 jobs)"]
    direction TB
    subgraph sg_wf_21_release["release (7 jobs)"]
      direction TB
      wf_21_release(["Trigger: release"]):::atlasWorkflow
      job_21_begin_notification["begin-notification"]:::atlasJob
      job_21_build_linux["build-linux"]:::atlasJob
      job_21_build_msi_installer["build-msi-installer"]:::atlasJob
      wf_21_release --> job_21_begin_notification
      job_21_begin_notification --> job_21_build_linux
      job_21_begin_notification --> job_21_build_msi_installer
    end
    pipeline_root --> wf_21_release
    subgraph sg_wf_22_Run_Release_Script["Run Release Script (1 jobs)"]
      direction TB
      wf_22_Run_Release_Script(["Trigger: Run Release Script"]):::atlasWorkflow
      job_22_run_release["run-release"]:::atlasJob
      wf_22_Run_Release_Script --> job_22_run_release
    end
    pipeline_root --> wf_22_Run_Release_Script
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (3 workflows · 3 jobs)"]
    direction TB
    wf_9_E2E_Label_Cleanup["E2E Label Cleanup (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_9_E2E_Label_Cleanup
    wf_11_E2E_post_OS_commit_status["E2E post OS commit status (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_11_E2E_post_OS_commit_status
  end
  subgraph sg_grp_4_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    wf_3_CodeQL["CodeQL (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_3_CodeQL
    wf_23_Scorecards_supply_chain_security["Scorecards supply-chain security (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_23_Scorecards_supply_chain_security
  end
  wf_more["+16 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
