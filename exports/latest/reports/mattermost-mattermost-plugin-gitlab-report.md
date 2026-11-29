---
title: Architecture — mattermost/mattermost-plugin-gitlab
description: Arc42 and Pipeline report for mattermost/mattermost-plugin-gitlab
---

# Repository Architecture Analysis: mattermost/mattermost-plugin-gitlab

## Metadata
- **SHA**: `6262e498993e3d918355568bff5c4c0892676622`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.58
- **avg_cyclomatic_complexity**: 2.24
- **component_count**: 12
- **dead_code_count**: 6
- **dead_code_symbols**: 6 entry(ies)
- **duplication_pct**: 70.68
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 96
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 8712
- **max_cognitive_complexity**: 33
- **max_cyclomatic_complexity**: 33
- **sloc**: 6774
- **test_file_count**: 51

# Architecture: mattermost/mattermost-plugin-gitlab

## Context
- **Repository**: `mattermost/mattermost-plugin-gitlab`
- **SHA**: `6262e498993e3d918355568bff5c4c0892676622`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-plugin-gitlab
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    mattermost_plugin_gitlab_e2e["mattermost-plugin-gitlab-e2e : MODULE"]:::atlasJob
    gitlab["gitlab : MODULE"]:::atlasJob
    Client["Client : SERVICE"]:::atlasJob
    CreateIssuePostMenuAction["CreateIssuePostMenuAction : UI_COMPONENT"]:::atlasJob
    GitLabIssuesIcon["GitLabIssuesIcon : UI_COMPONENT"]:::atlasJob
    GitLabMergeRequestIcon["GitLabMergeRequestIcon : UI_COMPONENT"]:::atlasJob
    GitLabReviewsIcon["GitLabReviewsIcon : UI_COMPONENT"]:::atlasJob
    GitLabTodosIcon["GitLabTodosIcon : UI_COMPONENT"]:::atlasJob
    GitLabMergeRequestClosedIcon["GitLabMergeRequestClosedIcon : UI_COMPONENT"]:::atlasJob
    GitLabMergedIcon["GitLabMergedIcon : UI_COMPONENT"]:::atlasJob
    GitLabIssueClosedIcon["GitLabIssueClosedIcon : UI_COMPONENT"]:::atlasJob
    GitLabIssueOpenIcon["GitLabIssueOpenIcon : UI_COMPONENT"]:::atlasJob
    repo_root(["mattermost/mattermost-plugin-gitlab"]):::atlasRoot
    repo_root --> Client
    repo_root --> CreateIssuePostMenuAction
    repo_root --> GitLabIssueClosedIcon
    repo_root --> GitLabIssueOpenIcon
    repo_root --> GitLabIssuesIcon
    repo_root --> GitLabMergeRequestClosedIcon
    repo_root --> GitLabMergeRequestIcon
    repo_root --> GitLabMergedIcon
    repo_root --> GitLabReviewsIcon
    repo_root --> GitLabTodosIcon
    repo_root --> gitlab
    repo_root --> mattermost_plugin_gitlab_e2e
```

## Component Details
- **mattermost-plugin-gitlab-e2e** (`e2e/playwright/package.json`): MODULE
- **gitlab** (`webapp/package.json`): MODULE
- **Client** (`webapp/src/client/client.ts`): SERVICE
- **CreateIssuePostMenuAction** (`webapp/src/components/post_options/create_issue.tsx`): UI_COMPONENT
- **GitLabIssuesIcon** (`webapp/src/utils/icons.tsx`): UI_COMPONENT
- **GitLabMergeRequestIcon** (`webapp/src/utils/icons.tsx`): UI_COMPONENT
- **GitLabReviewsIcon** (`webapp/src/utils/icons.tsx`): UI_COMPONENT
- **GitLabTodosIcon** (`webapp/src/utils/icons.tsx`): UI_COMPONENT
- **GitLabMergeRequestClosedIcon** (`webapp/src/utils/icons.tsx`): UI_COMPONENT
- **GitLabMergedIcon** (`webapp/src/utils/icons.tsx`): UI_COMPONENT
- **GitLabIssueClosedIcon** (`webapp/src/utils/icons.tsx`): UI_COMPONENT
- **GitLabIssueOpenIcon** (`webapp/src/utils/icons.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (56.91/100)
- **Technical Debt Score**: 43.09
- **Estimated Remediation Effort**: 65.91h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 38.00 | 0.20 | avg_cc=2.24, max_cc=33, duplication=70.68%, dead_code=6 |
| Dependency Health | `A` | 99.23 | 0.15 | dependencies=1372, outdated=0, vulnerable=21, has_lockfile=True |
| Maintainability | `D` | 62.50 | 0.15 | avg_cognitive=1.58, max_cognitive=33, fitness_violations=3, oversized_files=0 |
| Pipeline Health | `A` | 97.00 | 0.15 | workflows=3, operational_antipatterns=1, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=30, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (70.68) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (33.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (33.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1372 | **Vulnerabilities**: 30 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.16` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-477h-4r7f-fvrx`** `pbkdf2` `3.1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.30.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p2g-fcmc-qvqq`** `image-size` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pm8-86m8-9m6r`** `basic-ftp` `5.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7pqw-9j4j-h8q3`** `extract-zip` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c475-qrg2-pj4r`** `basic-ftp` `5.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jmr9-qjv8-65gv`** `extract-zip` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r4jh-29pc-gfqr`** `basic-ftp` `5.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3rx-r6r6-pgpr`** `image-size` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w5hq-g745-h8pq`** `uuid` `13.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w5hq-g745-h8pq`** `uuid` `8.3.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5932`** `golang.org/x/crypto` `0.55.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6179`** `golang.org/x/mod` `0.38.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6180`** `golang.org/x/mod` `0.38.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6278`** `github.com/gorilla/websocket` `1.5.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6354`** `golang.org/x/crypto` `0.55.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6355`** `golang.org/x/crypto` `0.55.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6603`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6610`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6611`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6612`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6617`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6860`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6866`** `golang.org/x/net` `0.58.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/Masterminds/semver/v3` `3.4.0` (golang, `go.mod`)
- `github.com/gorilla/mux` `1.8.1` (golang, `go.mod`)
- `github.com/hashicorp/go-multierror` `1.1.1` (golang, `go.mod`)
- `github.com/mattermost/mattermost-plugin-agents` `1.14.1-0.20260508173910-8219eb13bd4e` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.3.1-0.20260402155910-d9d71af83e3f` (golang, `go.mod`)
- `github.com/microcosm-cc/bluemonday` `1.0.27` (golang, `go.mod`)
- `github.com/modelcontextprotocol/go-sdk` `1.4.1` (golang, `go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.11.1` (golang, `go.mod`)
- `github.com/xanzy/go-gitlab` `0.97.0` (golang, `go.mod`)
- `go.uber.org/mock` `0.4.0` (golang, `go.mod`)
- `golang.org/x/oauth2` `0.36.0` (golang, `go.mod`)
- `golang.org/x/sync` `0.22.0` (golang, `go.mod`)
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
- `@babel/preset-react` `7.26.3` (npm, `webapp/package.json`)
- ... (+1342 more dependencies)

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
        mod_e2e_playwright["e2e/playwright"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__cursor_Dockerfile[".cursor/Dockerfile"]:::atlasWorkflow
        art_e2e_playwright_docker_compose_yml["e2e/playwright/docker-compose.yml"]:::atlasWorkflow
    end
    mod__cursor -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_playwright -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_playwright -->|PACKAGED_BY| art_e2e_playwright_docker_compose_yml
```

- `.cursor` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e/playwright` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e/playwright` (code_module) --[PACKAGED_BY]--> `e2e/playwright/docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-plugin-gitlab
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost-plugin-gitlab"]):::atlasRoot
  subgraph ci_0["ci"]
    direction TB
    0_plugin_ci["plugin-ci"]:::atlasJob
  end
  pipeline_root --> 0_plugin_ci
  subgraph CodeQL_1["CodeQL"]
    direction TB
    1_analyze["analyze"]:::atlasJob
  end
  pipeline_root --> 1_analyze
  subgraph e2e_2["e2e"]
    direction TB
    2_playwright["playwright"]:::atlasJob
  end
  pipeline_root --> 2_playwright
```
