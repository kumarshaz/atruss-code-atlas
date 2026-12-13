---
title: Architecture — mattermost/mattermost-plugin-google-calendar
description: Arc42 and Pipeline report for mattermost/mattermost-plugin-google-calendar
---

# Repository Architecture Analysis: mattermost/mattermost-plugin-google-calendar

## Metadata
- **SHA**: `437da55ff9a9e6af154769cf298723251ef8b759`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.24
- **avg_cyclomatic_complexity**: 3.59
- **component_count**: 9
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 64.26
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 88
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 10482
- **max_cognitive_complexity**: 98
- **max_cyclomatic_complexity**: 62
- **sloc**: 7804
- **test_file_count**: 27

# Architecture: mattermost/mattermost-plugin-google-calendar

## Context
- **Repository**: `mattermost/mattermost-plugin-google-calendar`
- **SHA**: `437da55ff9a9e6af154769cf298723251ef8b759`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-plugin-google-calendar
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    fake_google["fake-google : MODULE"]:::atlasJob
    mattermost_plugin_google_calendar_e2e["mattermost-plugin-google-calendar-e2e : MODULE"]:::atlasJob
    webapp["webapp : MODULE"]:::atlasJob
    AttendeeSelector["AttendeeSelector : UI_COMPONENT"]:::atlasJob
    ChannelSelector["ChannelSelector : UI_COMPONENT"]:::atlasJob
    DateInput["DateInput : UI_COMPONENT"]:::atlasJob
    TimeSelector["TimeSelector : UI_COMPONENT"]:::atlasJob
    CreateEventForm["CreateEventForm : UI_COMPONENT"]:::atlasJob
    CreateEventModal["CreateEventModal : UI_COMPONENT"]:::atlasJob
    repo_root(["mattermost/mattermost-plugin-google-calendar"]):::atlasRoot
    repo_root --> AttendeeSelector
    repo_root --> DateInput
    repo_root --> TimeSelector
    repo_root --> fake_google
    repo_root --> mattermost_plugin_google_calendar_e2e
    repo_root --> webapp
    CreateEventForm --> ChannelSelector
    CreateEventModal --> CreateEventForm
```

## Component Details
- **fake-google** (`e2e/playwright/fake-google/package.json`): MODULE
- **mattermost-plugin-google-calendar-e2e** (`e2e/playwright/package.json`): MODULE
- **webapp** (`webapp/package.json`): MODULE
- **AttendeeSelector** (`webapp/src/components/attendee_selector.tsx`): UI_COMPONENT
- **ChannelSelector** (`webapp/src/components/channel_selector.tsx`): UI_COMPONENT
- **DateInput** (`webapp/src/components/date_input.tsx`): UI_COMPONENT
- **TimeSelector** (`webapp/src/components/time_selector.tsx`): UI_COMPONENT
- **CreateEventForm** (`webapp/src/components/modals/create_event_form.tsx`): UI_COMPONENT (deps: ChannelSelector)
- **CreateEventModal** (`webapp/src/components/modals/create_event_modal.tsx`): UI_COMPONENT (deps: CreateEventForm)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (57.31/100)
- **Technical Debt Score**: 42.69
- **Estimated Remediation Effort**: 70.77h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 45.64 | 0.20 | avg_cc=3.59, max_cc=62, duplication=64.26%, dead_code=1 |
| Dependency Health | `A` | 99.24 | 0.15 | dependencies=1313, outdated=0, vulnerable=20, has_lockfile=True |
| Maintainability | `F` | 52.00 | 0.15 | avg_cognitive=3.24, max_cognitive=98, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `A` | 100.00 | 0.15 | workflows=3, operational_antipatterns=0, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=41, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (64.26) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (98.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (62.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1313 | **Vulnerabilities**: 41 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.22.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.96.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.96.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5p2g-fcmc-qvqq`** `image-size` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pm8-86m8-9m6r`** `basic-ftp` `5.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7pqw-9j4j-h8q3`** `extract-zip` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8fgc-7cc6-rx7x`** `webpack` `5.96.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8fgc-7cc6-rx7x`** `webpack` `5.96.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c475-qrg2-pj4r`** `basic-ftp` `5.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `7.2.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `7.2.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jmr9-qjv8-65gv`** `extract-zip` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6qr-m48x-3xhh`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6qr-m48x-3xhh`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r4jh-29pc-gfqr`** `basic-ftp` `5.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3gc-668g-rf8f`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3gc-668g-rf8f`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3rx-r6r6-pgpr`** `image-size` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w5hq-g745-h8pq`** `uuid` `13.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5932`** `golang.org/x/crypto` `0.55.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6179`** `golang.org/x/mod` `0.38.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6180`** `golang.org/x/mod` `0.38.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6354`** `golang.org/x/crypto` `0.55.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6355`** `golang.org/x/crypto` `0.55.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6603`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6610`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6611`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6612`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6617`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6814`** `github.com/beevik/etree` `1.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6815`** `github.com/beevik/etree` `1.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6816`** `github.com/beevik/etree` `1.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6817`** `github.com/beevik/etree` `1.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6821`** `github.com/russellhaering/goxmldsig` `1.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6860`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6866`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-7051`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/mattermost/mattermost-plugin-mscalendar` `1.7.0` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.3.0` (golang, `go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.12.1` (golang, `go.mod`)
- `golang.org/x/oauth2` `0.36.0` (golang, `go.mod`)
- `google.golang.org/api` `0.266.0` (golang, `go.mod`)
- `@babel/cli` `7.20.7` (npm, `webapp/package-lock.json`)
- `@babel/cli` `7.20.7` (npm, `webapp/package.json`)
- `@babel/core` `7.29.6` (npm, `webapp/package-lock.json`)
- `@babel/core` `7.29.6` (npm, `webapp/package.json`)
- `@babel/eslint-parser` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/eslint-parser` `7.25.9` (npm, `webapp/package.json`)
- `@babel/plugin-syntax-dynamic-import` `7.8.3` (npm, `webapp/package-lock.json`)
- `@babel/plugin-syntax-dynamic-import` `7.8.3` (npm, `webapp/package.json`)
- `@babel/plugin-transform-class-properties` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/plugin-transform-class-properties` `7.25.9` (npm, `webapp/package.json`)
- `@babel/plugin-transform-object-rest-spread` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/plugin-transform-object-rest-spread` `7.25.9` (npm, `webapp/package.json`)
- `@babel/plugin-transform-optional-chaining` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/plugin-transform-optional-chaining` `7.25.9` (npm, `webapp/package.json`)
- `@babel/preset-env` `7.26.0` (npm, `webapp/package-lock.json`)
- `@babel/preset-env` `7.26.0` (npm, `webapp/package.json`)
- `@babel/preset-react` `7.26.3` (npm, `webapp/package-lock.json`)
- `@babel/preset-react` `7.26.3` (npm, `webapp/package.json`)
- `@babel/preset-typescript` `7.26.0` (npm, `webapp/package-lock.json`)
- `@babel/preset-typescript` `7.26.0` (npm, `webapp/package.json`)
- `@babel/runtime` `7.28.4` (npm, `webapp/package-lock.json`)
- `@babel/runtime` `7.28.4` (npm, `webapp/package.json`)
- `@emotion/babel-preset-css-prop` `11.12.0` (npm, `webapp/package-lock.json`)
- `@emotion/babel-preset-css-prop` `11.12.0` (npm, `webapp/package.json`)
- ... (+1283 more dependencies)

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
        mod_2ed60f69_f4c5_4c58_90f8_d6e3fa8ef1f3["2ed60f69-f4c5-4c58-90f8-d6e3fa8ef1f3"]:::atlasCategory
        mod_e2e_playwright["e2e/playwright"]:::atlasCategory
        mod_e2e_playwright_fake_google["e2e/playwright/fake-google"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__cursor_Dockerfile[".cursor/Dockerfile"]:::atlasWorkflow
        art_e2e_playwright_docker_compose_visual_yml["e2e/playwright/docker-compose.visual.yml"]:::atlasWorkflow
        art_e2e_playwright_docker_compose_yml["e2e/playwright/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_e2e_contract_drift_yml_check["e2e-contract-drift.yml#check"]:::atlasJob
        job_e2e_yml_fake_google["e2e.yml#fake-google"]:::atlasJob
        job_e2e_yml_visual["e2e.yml#visual"]:::atlasJob
    end
    mod__cursor -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_2ed60f69_f4c5_4c58_90f8_d6e3fa8ef1f3 -->|BUILT_BY| job_e2e_yml_fake_google
    mod_2ed60f69_f4c5_4c58_90f8_d6e3fa8ef1f3 -->|BUILT_BY| job_e2e_yml_visual
    mod_e2e_playwright -->|BUILT_BY| job_e2e_contract_drift_yml_check
    mod_e2e_playwright -->|BUILT_BY| job_e2e_yml_fake_google
    mod_e2e_playwright -->|BUILT_BY| job_e2e_yml_visual
    mod_e2e_playwright -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_playwright -->|PACKAGED_BY| art_e2e_playwright_docker_compose_visual_yml
    mod_e2e_playwright -->|PACKAGED_BY| art_e2e_playwright_docker_compose_yml
    mod_e2e_playwright_fake_google -->|PACKAGED_BY| art_e2e_playwright_docker_compose_yml
    art_e2e_playwright_docker_compose_visual_yml -->|BUILT_BY| job_e2e_contract_drift_yml_check
    art_e2e_playwright_docker_compose_visual_yml -->|BUILT_BY| job_e2e_yml_fake_google
    art_e2e_playwright_docker_compose_yml -->|BUILT_BY| job_e2e_contract_drift_yml_check
    art_e2e_playwright_docker_compose_yml -->|BUILT_BY| job_e2e_yml_fake_google
```

- `.cursor` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `2ed60f69-f4c5-4c58-90f8-d6e3fa8ef1f3` (code_module) --[BUILT_BY]--> `e2e.yml#fake-google` (ci_job)
- `2ed60f69-f4c5-4c58-90f8-d6e3fa8ef1f3` (code_module) --[BUILT_BY]--> `e2e.yml#visual` (ci_job)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e-contract-drift.yml#check` (ci_job)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e.yml#fake-google` (ci_job)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e.yml#visual` (ci_job)
- `e2e/playwright` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e/playwright` (code_module) --[PACKAGED_BY]--> `e2e/playwright/docker-compose.visual.yml` (container)
- `e2e/playwright` (code_module) --[PACKAGED_BY]--> `e2e/playwright/docker-compose.yml` (container)
- `e2e/playwright/fake-google` (code_module) --[PACKAGED_BY]--> `e2e/playwright/docker-compose.yml` (container)
- `e2e/playwright/docker-compose.visual.yml` (container) --[BUILT_BY]--> `e2e-contract-drift.yml#check` (ci_job)
- `e2e/playwright/docker-compose.visual.yml` (container) --[BUILT_BY]--> `e2e.yml#fake-google` (ci_job)
- `e2e/playwright/docker-compose.yml` (container) --[BUILT_BY]--> `e2e-contract-drift.yml#check` (ci_job)
- `e2e/playwright/docker-compose.yml` (container) --[BUILT_BY]--> `e2e.yml#fake-google` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-plugin-google-calendar
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost-plugin-google-calendar"]):::atlasRoot
  subgraph ci_0["ci"]
    direction TB
    0_plugin_ci["plugin-ci"]:::atlasJob
    0_dist["dist"]:::atlasJob
  end
  pipeline_root --> 0_plugin_ci
  subgraph e2e_contract_drift_1["e2e-contract-drift"]
    direction TB
    1_check["check"]:::atlasJob
  end
  pipeline_root --> 1_check
  subgraph e2e_2["e2e"]
    direction TB
    2_fake_google["fake-google"]:::atlasJob
    2_visual["visual"]:::atlasJob
  end
  pipeline_root --> 2_fake_google
```
