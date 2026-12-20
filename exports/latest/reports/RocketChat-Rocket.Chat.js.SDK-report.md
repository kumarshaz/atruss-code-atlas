---
title: Architecture — RocketChat/Rocket.Chat.js.SDK
description: Arc42 and Pipeline report for RocketChat/Rocket.Chat.js.SDK
---

# Repository Architecture Analysis: RocketChat/Rocket.Chat.js.SDK

## Metadata
- **SHA**: `e90a19ffff954c4f86a337940de19cc6b29d0be8`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.38
- **avg_cyclomatic_complexity**: 1.38
- **component_count**: 4
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 77.23
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 63
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: TypeScript
- **import_edges**: 100 entry(ies)
- **loc**: 9347
- **max_cognitive_complexity**: 7
- **max_cyclomatic_complexity**: 9
- **sloc**: 6855
- **test_file_count**: 44

# Architecture: RocketChat/Rocket.Chat.js.SDK

## Context
- **Repository**: `RocketChat/Rocket.Chat.js.SDK`
- **SHA**: `e90a19ffff954c4f86a337940de19cc6b29d0be8`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — RocketChat/Rocket.Chat.js.SDK
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _rocket_chat_sdk["@rocket.chat/sdk : MODULE"]:::atlasJob
    Client["Client : SERVICE"]:::atlasJob
    RocketChatClient["RocketChatClient : SERVICE"]:::atlasJob
    FakeClient["FakeClient : SERVICE"]:::atlasJob
    FakeClient --> Client
```

## Component Details
- **@rocket.chat/sdk** (`package.json`): MODULE
- **Client** (`lib/api/api.ts`): SERVICE
- **RocketChatClient** (`lib/clients/Rocketchat.ts`): SERVICE
- **FakeClient** (`test/fakeClient.ts`): SERVICE (deps: Client)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (65.54/100)
- **Technical Debt Score**: 34.46
- **Estimated Remediation Effort**: 58.31h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 73.00 | 0.20 | avg_cc=1.38, max_cc=9, duplication=77.23%, dead_code=1 |
| Dependency Health | `A` | 98.59 | 0.15 | dependencies=568, outdated=0, vulnerable=16, has_lockfile=True |
| Maintainability | `C` | 74.00 | 0.15 | avg_cognitive=0.38, max_cognitive=7, fitness_violations=1, oversized_files=5 |
| Pipeline Health | `A` | 97.00 | 0.15 | workflows=1, operational_antipatterns=1, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=23, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (77.23) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 568 | **Vulnerabilities**: 23 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.15.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `2.1.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `7.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6qr-m48x-3xhh`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q2hr-2g5m-vwhr`** `brace-expansion` `2.1.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q2hr-2g5m-vwhr`** `brace-expansion` `1.1.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qhr7-859c-m2p7`** `brace-expansion` `2.1.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qhr7-859c-m2p7`** `brace-expansion` `1.1.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3gc-668g-rf8f`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@babel/core` `8.0.1` (npm, `package-lock.json`)
- `@babel/core` `8.0.1` (npm, `package.json`)
- `@babel/preset-env` `8.0.2` (npm, `package-lock.json`)
- `@babel/preset-env` `8.0.2` (npm, `package.json`)
- `@babel/preset-typescript` `8.0.1` (npm, `package-lock.json`)
- `@babel/preset-typescript` `8.0.1` (npm, `package.json`)
- `@types/jest` `30.0.0` (npm, `package-lock.json`)
- `@types/jest` `30.0.0` (npm, `package.json`)
- `@types/node` `25.0.3` (npm, `package.json`)
- `@types/node` `25.9.5` (npm, `package-lock.json`)
- `babel-jest` `30.4.1` (npm, `package-lock.json`)
- `babel-jest` `30.4.1` (npm, `package.json`)
- `jest` `30.4.2` (npm, `package-lock.json`)
- `jest` `30.4.2` (npm, `package.json`)
- `js-sha256` `0.9.0` (npm, `package-lock.json`)
- `js-sha256` `0.9.0` (npm, `package.json`)
- `oxlint` `1.75.0` (npm, `package.json`)
- `oxlint` `1.78.0` (npm, `package-lock.json`)
- `tiny-events` `1.0.1` (npm, `package-lock.json`)
- `tiny-events` `1.0.1` (npm, `package.json`)
- `typescript` `7.0.2` (npm, `package-lock.json`)
- `typescript` `7.0.2` (npm, `package.json`)
- `universal-websocket-client` `1.0.2` (npm, `package.json`)
- `universal-websocket-client` `1.0.3` (npm, `package-lock.json`)
- `@babel/code-frame` `7.29.7` (npm, `package-lock.json`)
- `@babel/code-frame` `7.29.7` (npm, `package-lock.json`)
- `@babel/code-frame` `7.29.7` (npm, `package-lock.json`)
- `@babel/code-frame` `7.29.7` (npm, `package-lock.json`)
- `@babel/code-frame` `7.29.7` (npm, `package-lock.json`)
- `@babel/code-frame` `7.29.7` (npm, `package-lock.json`)
- ... (+538 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_3c4579c3_e6b7_4929_b51f_0e7da77ebd69["3c4579c3-e6b7-4929-b51f-0e7da77ebd69"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_checks["ci.yml#checks"]:::atlasJob
    end
    mod_3c4579c3_e6b7_4929_b51f_0e7da77ebd69 -->|BUILT_BY| job_ci_yml_checks
```

- `3c4579c3-e6b7-4929-b51f-0e7da77ebd69` (code_module) --[BUILT_BY]--> `ci.yml#checks` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — RocketChat/Rocket.Chat.js.SDK
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph CI_0["CI"]
    direction TB
    0_checks["checks"]:::atlasJob
  end
```
