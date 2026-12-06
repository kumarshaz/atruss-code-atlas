---
title: Architecture — mattermost/mattermost-plugin-starter-template
description: Arc42 and Pipeline report for mattermost/mattermost-plugin-starter-template
---

# Repository Architecture Analysis: mattermost/mattermost-plugin-starter-template

## Metadata
- **SHA**: `2935a6c201a354c9a2ae1adaffb0ac4ca3310263`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.09
- **avg_cyclomatic_complexity**: 2.08
- **component_count**: 17
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 32.75
- **file_complexities**: 17 entry(ies)
- **files_analyzed**: 30
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Go Service
- **import_edges**: 100 entry(ies)
- **loc**: 3661
- **max_cognitive_complexity**: 10
- **max_cyclomatic_complexity**: 11
- **sloc**: 2486
- **test_file_count**: 10

# Architecture: mattermost/mattermost-plugin-starter-template

## Context
- **Repository**: `mattermost/mattermost-plugin-starter-template`
- **SHA**: `2935a6c201a354c9a2ae1adaffb0ac4ca3310263`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-plugin-starter-template
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    configuration["configuration : module"]:::atlasJob
    job["job : module"]:::atlasJob
    main["main : module"]:::atlasJob
    plugin["plugin : module"]:::atlasJob
    api["api : module"]:::atlasJob
    api_test["api_test : module"]:::atlasJob
    channelstatus["channelstatus : module"]:::atlasJob
    channelstatus_test["channelstatus_test : module"]:::atlasJob
    command["command : module"]:::atlasJob
    command_test["command_test : module"]:::atlasJob
    mock_commands["mock_commands : module"]:::atlasJob
    kvstore["kvstore : module"]:::atlasJob
    mock_kvstore["mock_kvstore : module"]:::atlasJob
    webapp["webapp : MODULE"]:::atlasJob
    STATUS_OPTIONS["STATUS_OPTIONS : UI_COMPONENT"]:::atlasJob
    ChannelStatusSidebar["ChannelStatusSidebar : UI_COMPONENT"]:::atlasJob
    ChannelStatusTag["ChannelStatusTag : UI_COMPONENT"]:::atlasJob
    repo_root(["mattermost/mattermost-plugin-starter-template"]):::atlasRoot
    repo_root --> ChannelStatusSidebar
    repo_root --> ChannelStatusTag
    repo_root --> STATUS_OPTIONS
    repo_root --> api
    repo_root --> api_test
    repo_root --> channelstatus
    repo_root --> channelstatus_test
    repo_root --> command
    repo_root --> command_test
    repo_root --> configuration
    repo_root --> job
    repo_root --> kvstore
    repo_root --> main
    repo_root --> mock_commands
    repo_root --> mock_kvstore
    repo_root --> plugin
    repo_root --> webapp
```

## Component Details
- **configuration** (`server/configuration.go`): module
- **job** (`server/job.go`): module
- **main** (`server/main.go`): module
- **plugin** (`server/plugin.go`): module
- **api** (`server/api/api.go`): module
- **api_test** (`server/api/api_test.go`): module
- **channelstatus** (`server/channelstatus/channelstatus.go`): module
- **channelstatus_test** (`server/channelstatus/channelstatus_test.go`): module
- **command** (`server/command/command.go`): module
- **command_test** (`server/command/command_test.go`): module
- **mock_commands** (`server/command/mocks/mock_commands.go`): module
- **kvstore** (`server/store/kvstore/kvstore.go`): module
- **mock_kvstore** (`server/store/kvstore/mocks/mock_kvstore.go`): module
- **webapp** (`webapp/package.json`): MODULE
- **STATUS_OPTIONS** (`webapp/src/channel_status/statuses.ts`): UI_COMPONENT
- **ChannelStatusSidebar** (`webapp/src/components/channel_status_sidebar/channel_status_sidebar.tsx`): UI_COMPONENT
- **ChannelStatusTag** (`webapp/src/components/channel_status_tag/channel_status_tag.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (67.70/100)
- **Technical Debt Score**: 32.30
- **Estimated Remediation Effort**: 46.38h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 73.00 | 0.20 | avg_cc=2.08, max_cc=11, duplication=32.75%, dead_code=1 |
| Dependency Health | `A` | 98.97 | 0.15 | dependencies=1019, outdated=0, vulnerable=21, has_lockfile=True |
| Maintainability | `B` | 89.00 | 0.15 | avg_cognitive=1.09, max_cognitive=10, fitness_violations=1, oversized_files=1 |
| Pipeline Health | `A` | 96.00 | 0.15 | workflows=3, operational_antipatterns=3, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=27, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (32.75) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1019 | **Vulnerabilities**: 27 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.22.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `13.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jpm-p5cq-9q44`** `terser` `5.51.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `13.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `7.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6qr-m48x-3xhh`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `13.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3gc-668g-rf8f`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w74x-v6f9-j3xg`** `fast-uri` `3.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wjr9-j795-jxcr`** `fast-uri` `3.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xhq7-xmqj-769h`** `fast-uri` `3.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5932`** `golang.org/x/crypto` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6278`** `github.com/gorilla/websocket` `1.5.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6860`** `golang.org/x/net` `0.61.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6866`** `golang.org/x/net` `0.61.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/gorilla/mux` `1.8.1` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.6.0` (golang, `go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.12.1` (golang, `go.mod`)
- `go.uber.org/mock` `0.6.0` (golang, `go.mod`)
- `@babel/core` `7.29.7` (npm, `webapp/package-lock.json`)
- `@babel/core` `7.29.7` (npm, `webapp/package.json`)
- `@babel/preset-env` `7.29.7` (npm, `webapp/package-lock.json`)
- `@babel/preset-env` `7.29.7` (npm, `webapp/package.json`)
- `@babel/preset-react` `7.29.7` (npm, `webapp/package-lock.json`)
- `@babel/preset-react` `7.29.7` (npm, `webapp/package.json`)
- `@babel/preset-typescript` `7.29.7` (npm, `webapp/package-lock.json`)
- `@babel/preset-typescript` `7.29.7` (npm, `webapp/package.json`)
- `@mattermost/client` `11.9.0` (npm, `webapp/package-lock.json`)
- `@mattermost/client` `11.9.0` (npm, `webapp/package.json`)
- `@mattermost/compass-icons` `0.1.63` (npm, `webapp/package-lock.json`)
- `@mattermost/compass-icons` `0.1.63` (npm, `webapp/package.json`)
- `@mattermost/compass-ui` `0.1.0-alpha.15` (npm, `webapp/package-lock.json`)
- `@mattermost/compass-ui` `0.1.0-alpha.15` (npm, `webapp/package.json`)
- `@mattermost/eslint-plugin` `1.1.0-0` (npm, `webapp/package-lock.json`)
- `@mattermost/eslint-plugin` `1.1.0-0` (npm, `webapp/package.json`)
- `@mattermost/types` `11.9.0` (npm, `webapp/package-lock.json`)
- `@mattermost/types` `11.9.0` (npm, `webapp/package.json`)
- `@testing-library/dom` `10.4.2` (npm, `webapp/package-lock.json`)
- `@testing-library/dom` `10.4.2` (npm, `webapp/package.json`)
- `@testing-library/jest-dom` `6.10.0` (npm, `webapp/package-lock.json`)
- `@testing-library/jest-dom` `6.10.0` (npm, `webapp/package.json`)
- `@testing-library/react` `16.3.3` (npm, `webapp/package-lock.json`)
- `@testing-library/react` `16.3.3` (npm, `webapp/package.json`)
- `@testing-library/user-event` `14.6.8` (npm, `webapp/package-lock.json`)
- ... (+989 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-plugin-starter-template
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost-plugin-starter-template"]):::atlasRoot
  subgraph ci_0["ci"]
    direction TB
    0_plugin_ci["plugin-ci"]:::atlasJob
    0_min_server_version["min-server-version"]:::atlasJob
  end
  pipeline_root --> 0_plugin_ci
  subgraph CodeQL_1["CodeQL"]
    direction TB
    1_analyze["analyze"]:::atlasJob
  end
  pipeline_root --> 1_analyze
  subgraph Scorecards_supply_chain_security_2["Scorecards supply-chain security"]
    direction TB
    2_analysis["analysis"]:::atlasJob
  end
  pipeline_root --> 2_analysis
```
