---
title: Architecture — mattermost/mattermost-plugin-jira
description: Arc42 and Pipeline report for mattermost/mattermost-plugin-jira
---

# Repository Architecture Analysis: mattermost/mattermost-plugin-jira

## Metadata
- **SHA**: `9dd66a643dca25f6efe0005cc89a86ab6203350a`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.12
- **avg_cyclomatic_complexity**: 2.78
- **component_count**: 16
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 73.94
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 150
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 18069
- **max_cognitive_complexity**: 56
- **max_cyclomatic_complexity**: 40
- **sloc**: 14299
- **test_file_count**: 91

# Architecture: mattermost/mattermost-plugin-jira

## Context
- **Repository**: `mattermost/mattermost-plugin-jira`
- **SHA**: `9dd66a643dca25f6efe0005cc89a86ab6203350a`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-plugin-jira
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    mattermost_plugin_jira_e2e["mattermost-plugin-jira-e2e : MODULE"]:::atlasJob
    webapp["webapp : MODULE"]:::atlasJob
    ConfirmModal["ConfirmModal : UI_COMPONENT"]:::atlasJob
    Modal["Modal : UI_COMPONENT"]:::atlasJob
    REQUIRED_MESSAGE["REQUIRED_MESSAGE : UI_COMPONENT"]:::atlasJob
    Setting["Setting : UI_COMPONENT"]:::atlasJob
    WithTooltip["WithTooltip : UI_COMPONENT"]:::atlasJob
    JiraIssueSelector["JiraIssueSelector : UI_COMPONENT"]:::atlasJob
    AttachCommentToIssueModal["AttachCommentToIssueModal : UI_COMPONENT"]:::atlasJob
    EmptyChannelSubscriptionFilter["EmptyChannelSubscriptionFilter : UI_COMPONENT"]:::atlasJob
    ConnectModal["ConnectModal : UI_COMPONENT"]:::atlasJob
    CreateIssueModal["CreateIssueModal : UI_COMPONENT"]:::atlasJob
    DisconnectModal["DisconnectModal : UI_COMPONENT"]:::atlasJob
    AttachCommentToIssuePostMenuAction["AttachCommentToIssuePostMenuAction : UI_COMPONENT"]:::atlasJob
    CreateIssuePostMenuAction["CreateIssuePostMenuAction : UI_COMPONENT"]:::atlasJob
    FIELD_KEY_STATUS["FIELD_KEY_STATUS : UI_COMPONENT"]:::atlasJob
    repo_root(["mattermost/mattermost-plugin-jira"]):::atlasRoot
    repo_root --> AttachCommentToIssueModal
    repo_root --> AttachCommentToIssuePostMenuAction
    repo_root --> ConfirmModal
    repo_root --> ConnectModal
    repo_root --> CreateIssueModal
    repo_root --> CreateIssuePostMenuAction
    repo_root --> DisconnectModal
    repo_root --> EmptyChannelSubscriptionFilter
    repo_root --> FIELD_KEY_STATUS
    repo_root --> JiraIssueSelector
    repo_root --> Modal
    repo_root --> REQUIRED_MESSAGE
    repo_root --> Setting
    repo_root --> WithTooltip
    repo_root --> mattermost_plugin_jira_e2e
    repo_root --> webapp
```

## Component Details
- **mattermost-plugin-jira-e2e** (`e2e/playwright/package.json`): MODULE
- **webapp** (`webapp/package.json`): MODULE
- **ConfirmModal** (`webapp/src/components/confirm_modal.tsx`): UI_COMPONENT
- **Modal** (`webapp/src/components/modal.tsx`): UI_COMPONENT
- **REQUIRED_MESSAGE** (`webapp/src/components/setting.tsx`): UI_COMPONENT
- **Setting** (`webapp/src/components/setting.tsx`): UI_COMPONENT
- **WithTooltip** (`webapp/src/components/with_tooltip.tsx`): UI_COMPONENT
- **JiraIssueSelector** (`webapp/src/components/jira_issue_selector/jira_issue_selector.jsx`): UI_COMPONENT
- **AttachCommentToIssueModal** (`webapp/src/components/modals/attach_comment_modal/attach_comment_modal.tsx`): UI_COMPONENT
- **EmptyChannelSubscriptionFilter** (`webapp/src/components/modals/channel_subscriptions/channel_subscription_filter.tsx`): UI_COMPONENT
- **ConnectModal** (`webapp/src/components/modals/connect_modal/connect_modal.tsx`): UI_COMPONENT
- **CreateIssueModal** (`webapp/src/components/modals/create_issue/create_issue_modal.tsx`): UI_COMPONENT
- **DisconnectModal** (`webapp/src/components/modals/disconnect_modal/disconnect_modal.tsx`): UI_COMPONENT
- **AttachCommentToIssuePostMenuAction** (`webapp/src/components/post_menu_actions/attach_comment_to_issue/attach_comment_to_issue.tsx`): UI_COMPONENT
- **CreateIssuePostMenuAction** (`webapp/src/components/post_menu_actions/create_issue/create_issue.tsx`): UI_COMPONENT
- **FIELD_KEY_STATUS** (`webapp/src/utils/jira_issue_metadata.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (56.54/100)
- **Technical Debt Score**: 43.46
- **Estimated Remediation Effort**: 82.15h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 50.00 | 0.20 | avg_cc=2.78, max_cc=40, duplication=73.94%, dead_code=0 |
| Dependency Health | `A` | 98.27 | 0.15 | dependencies=1297, outdated=0, vulnerable=45, has_lockfile=True |
| Maintainability | `F` | 42.00 | 0.15 | avg_cognitive=2.12, max_cognitive=56, fitness_violations=3, oversized_files=3 |
| Pipeline Health | `A` | 100.00 | 0.15 | workflows=4, operational_antipatterns=1, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=47, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (73.94) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (56.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (40.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1297 | **Vulnerabilities**: 47 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.16` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.22.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.30.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p2g-fcmc-qvqq`** `image-size` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pm8-86m8-9m6r`** `basic-ftp` `5.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7pqw-9j4j-h8q3`** `extract-zip` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c475-qrg2-pj4r`** `basic-ftp` `5.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fv7c-fp4j-7gwp`** `@babel/plugin-transform-modules-systemjs` `7.27.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jmr9-qjv8-65gv`** `extract-zip` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r4jh-29pc-gfqr`** `basic-ftp` `5.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r5fr-rjxr-66jc`** `lodash` `4.17.21` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `5.7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `5.7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3rx-r6r6-pgpr`** `image-size` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/andygrunwald/go-jira` `1.16.0` (golang, `go.mod`)
- `github.com/blang/semver/v4` `4.0.0` (golang, `go.mod`)
- `github.com/dghubble/oauth1` `0.7.3` (golang, `go.mod`)
- `github.com/gorilla/mux` `1.8.1` (golang, `go.mod`)
- `github.com/hashicorp/go-multierror` `1.1.1` (golang, `go.mod`)
- `github.com/jarcoal/httpmock` `1.0.8` (golang, `go.mod`)
- `github.com/mattermost-community/mattermost-plugin-autolink` `1.4.1-0.20241105205450-79c240cde7d6` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.6.1` (golang, `go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/rudderlabs/analytics-go` `3.3.3+incompatible` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.12.1` (golang, `go.mod`)
- `github.com/trivago/tgo` `1.0.7` (golang, `go.mod`)
- `golang.org/x/oauth2` `0.37.0` (golang, `go.mod`)
- `golang.org/x/text` `0.43.0` (golang, `go.mod`)
- `gopkg.in/yaml.v3` `3.0.1` (golang, `go.mod`)
- `@babel/cli` `7.28.3` (npm, `webapp/package-lock.json`)
- `@babel/cli` `7.28.3` (npm, `webapp/package.json`)
- `@babel/core` `7.26.0` (npm, `webapp/package-lock.json`)
- `@babel/core` `7.26.0` (npm, `webapp/package.json`)
- `@babel/eslint-parser` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/eslint-parser` `7.25.9` (npm, `webapp/package.json`)
- `@babel/plugin-syntax-dynamic-import` `7.8.3` (npm, `webapp/package-lock.json`)
- `@babel/plugin-syntax-dynamic-import` `7.8.3` (npm, `webapp/package.json`)
- `@babel/plugin-transform-class-properties` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/plugin-transform-class-properties` `7.25.9` (npm, `webapp/package.json`)
- `@babel/plugin-transform-object-rest-spread` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/plugin-transform-object-rest-spread` `7.25.9` (npm, `webapp/package.json`)
- `@babel/preset-env` `7.26.0` (npm, `webapp/package-lock.json`)
- `@babel/preset-env` `7.26.0` (npm, `webapp/package.json`)
- `@babel/preset-react` `7.26.3` (npm, `webapp/package-lock.json`)
- ... (+1267 more dependencies)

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
        mod_435d0f09_0212_47e2_bc52_3bd926cd547a["435d0f09-0212-47e2-bc52-3bd926cd547a"]:::atlasCategory
        mod_e2e_playwright["e2e/playwright"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__cursor_Dockerfile[".cursor/Dockerfile"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
        art_e2e_playwright_docker_compose_upgrade_yml["e2e/playwright/docker-compose.upgrade.yml"]:::atlasWorkflow
        art_e2e_playwright_docker_compose_yml["e2e/playwright/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_e2e_upgrade_yml_upgrade["e2e-upgrade.yml#upgrade"]:::atlasJob
        job_e2e_yml_contract_drift["e2e.yml#contract-drift"]:::atlasJob
        job_e2e_yml_playwright["e2e.yml#playwright"]:::atlasJob
        job_e2e_yml_real_cloud_parity["e2e.yml#real-cloud-parity"]:::atlasJob
        job_e2e_yml_real_jira["e2e.yml#real-jira"]:::atlasJob
        job_e2e_yml_visual["e2e.yml#visual"]:::atlasJob
    end
    mod__cursor -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_435d0f09_0212_47e2_bc52_3bd926cd547a -->|PACKAGED_BY| art_docker_compose_yml
    mod_e2e_playwright -->|BUILT_BY| job_e2e_upgrade_yml_upgrade
    mod_e2e_playwright -->|BUILT_BY| job_e2e_yml_contract_drift
    mod_e2e_playwright -->|BUILT_BY| job_e2e_yml_playwright
    mod_e2e_playwright -->|BUILT_BY| job_e2e_yml_real_cloud_parity
    mod_e2e_playwright -->|BUILT_BY| job_e2e_yml_real_jira
    mod_e2e_playwright -->|BUILT_BY| job_e2e_yml_visual
    mod_e2e_playwright -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_playwright -->|PACKAGED_BY| art_e2e_playwright_docker_compose_upgrade_yml
    mod_e2e_playwright -->|PACKAGED_BY| art_e2e_playwright_docker_compose_yml
    art_e2e_playwright_docker_compose_upgrade_yml -->|BUILT_BY| job_e2e_upgrade_yml_upgrade
    art_e2e_playwright_docker_compose_upgrade_yml -->|BUILT_BY| job_e2e_yml_contract_drift
    art_e2e_playwright_docker_compose_upgrade_yml -->|BUILT_BY| job_e2e_yml_playwright
    art_e2e_playwright_docker_compose_upgrade_yml -->|BUILT_BY| job_e2e_yml_real_cloud_parity
    art_e2e_playwright_docker_compose_upgrade_yml -->|BUILT_BY| job_e2e_yml_real_jira
    art_e2e_playwright_docker_compose_upgrade_yml -->|BUILT_BY| job_e2e_yml_visual
    art_e2e_playwright_docker_compose_yml -->|BUILT_BY| job_e2e_upgrade_yml_upgrade
    art_e2e_playwright_docker_compose_yml -->|BUILT_BY| job_e2e_yml_contract_drift
    art_e2e_playwright_docker_compose_yml -->|BUILT_BY| job_e2e_yml_playwright
    art_e2e_playwright_docker_compose_yml -->|BUILT_BY| job_e2e_yml_real_cloud_parity
    art_e2e_playwright_docker_compose_yml -->|BUILT_BY| job_e2e_yml_real_jira
    art_e2e_playwright_docker_compose_yml -->|BUILT_BY| job_e2e_yml_visual
```

- `.cursor` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `435d0f09-0212-47e2-bc52-3bd926cd547a` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e-upgrade.yml#upgrade` (ci_job)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e.yml#contract-drift` (ci_job)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e.yml#playwright` (ci_job)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e.yml#real-cloud-parity` (ci_job)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e.yml#real-jira` (ci_job)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e.yml#visual` (ci_job)
- `e2e/playwright` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e/playwright` (code_module) --[PACKAGED_BY]--> `e2e/playwright/docker-compose.upgrade.yml` (container)
- `e2e/playwright` (code_module) --[PACKAGED_BY]--> `e2e/playwright/docker-compose.yml` (container)
- `e2e/playwright/docker-compose.upgrade.yml` (container) --[BUILT_BY]--> `e2e-upgrade.yml#upgrade` (ci_job)
- `e2e/playwright/docker-compose.upgrade.yml` (container) --[BUILT_BY]--> `e2e.yml#contract-drift` (ci_job)
- `e2e/playwright/docker-compose.upgrade.yml` (container) --[BUILT_BY]--> `e2e.yml#playwright` (ci_job)
- `e2e/playwright/docker-compose.upgrade.yml` (container) --[BUILT_BY]--> `e2e.yml#real-cloud-parity` (ci_job)
- `e2e/playwright/docker-compose.upgrade.yml` (container) --[BUILT_BY]--> `e2e.yml#real-jira` (ci_job)
- `e2e/playwright/docker-compose.upgrade.yml` (container) --[BUILT_BY]--> `e2e.yml#visual` (ci_job)
- `e2e/playwright/docker-compose.yml` (container) --[BUILT_BY]--> `e2e-upgrade.yml#upgrade` (ci_job)
- `e2e/playwright/docker-compose.yml` (container) --[BUILT_BY]--> `e2e.yml#contract-drift` (ci_job)
- `e2e/playwright/docker-compose.yml` (container) --[BUILT_BY]--> `e2e.yml#playwright` (ci_job)
- `e2e/playwright/docker-compose.yml` (container) --[BUILT_BY]--> `e2e.yml#real-cloud-parity` (ci_job)
- `e2e/playwright/docker-compose.yml` (container) --[BUILT_BY]--> `e2e.yml#real-jira` (ci_job)
- `e2e/playwright/docker-compose.yml` (container) --[BUILT_BY]--> `e2e.yml#visual` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-plugin-jira
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost-plugin-jira (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (3 workflows · 8 jobs)"]
    direction TB
    subgraph sg_wf_0_ci["ci (2 jobs)"]
      direction TB
      wf_0_ci(["Trigger: ci"]):::atlasWorkflow
      job_0_plugin_ci["plugin-ci"]:::atlasJob
      job_0_dist["dist"]:::atlasJob
      wf_0_ci --> job_0_plugin_ci
      wf_0_ci --> job_0_dist
    end
    pipeline_root --> wf_0_ci
    subgraph sg_wf_2_e2e_upgrade["e2e-upgrade (1 jobs)"]
      direction TB
      wf_2_e2e_upgrade(["Trigger: e2e-upgrade"]):::atlasWorkflow
      job_2_upgrade["upgrade"]:::atlasJob
      wf_2_e2e_upgrade --> job_2_upgrade
    end
    pipeline_root --> wf_2_e2e_upgrade
    subgraph sg_wf_3_e2e["e2e (5 jobs)"]
      direction TB
      wf_3_e2e(["Trigger: e2e"]):::atlasWorkflow
      job_3_playwright["playwright"]:::atlasJob
      job_3_visual["visual"]:::atlasJob
      job_3_contract_drift["contract-drift"]:::atlasJob
      wf_3_e2e --> job_3_playwright
      wf_3_e2e --> job_3_visual
      wf_3_e2e --> job_3_contract_drift
    end
    pipeline_root --> wf_3_e2e
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_1_CodeQL["CodeQL (1 jobs)"]
      direction TB
      wf_1_CodeQL(["Trigger: CodeQL"]):::atlasWorkflow
      job_1_analyze["analyze"]:::atlasJob
      wf_1_CodeQL --> job_1_analyze
    end
    pipeline_root --> wf_1_CodeQL
  end
```
