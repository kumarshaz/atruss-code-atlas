---
title: Architecture — zulip/zulipbot
description: Arc42 and Pipeline report for zulip/zulipbot
---

# Repository Architecture Analysis: zulip/zulipbot

## Metadata
- **SHA**: `abb73df186108c71b457d2a7216dce488179df6a`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.43
- **avg_cyclomatic_complexity**: 3.85
- **component_count**: 2
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 75.95
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 38
- **fitness_passed**: False
- **fitness_violation_count**: 2
- **framework**: Express / Node API
- **import_edges**: 100 entry(ies)
- **loc**: 4576
- **max_cognitive_complexity**: 26
- **max_cyclomatic_complexity**: 19
- **sloc**: 3802
- **test_file_count**: 12

# Architecture: zulip/zulipbot

## Context
- **Repository**: `zulip/zulipbot`
- **SHA**: `abb73df186108c71b457d2a7216dce488179df6a`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Express / Node API

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — zulip/zulipbot
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    zulipbot["zulipbot : MODULE"]:::atlasJob
    GET_root["GET_root : API_ROUTE"]:::atlasJob
```

## Component Details
- **zulipbot** (`package.json`): MODULE
- **GET_root** (`src/index.ts`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (75.12/100)
- **Technical Debt Score**: 24.88
- **Estimated Remediation Effort**: 29.91h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `D` | 65.60 | 0.20 | avg_cc=3.85, max_cc=19, duplication=75.95%, dead_code=0 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=20, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `C` | 79.00 | 0.15 | avg_cognitive=3.43, max_cognitive=26, fitness_violations=2, oversized_files=0 |
| Pipeline Health | `A` | 94.00 | 0.15 | workflows=2, operational_antipatterns=2, parallel_branches=False |
| Security | `D` | 64.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (75.95) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (26.0) exceeds policy threshold (25.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 20 | **Vulnerabilities**: 0 | **Secrets**: 0

### Inventory Sample
- `@octokit/plugin-retry` `8.1.1` (npm, `package.json`)
- `@octokit/plugin-throttling` `11.0.5` (npm, `package.json`)
- `@octokit/request-error` `7.1.2` (npm, `package.json`)
- `@octokit/rest` `22.0.1` (npm, `package.json`)
- `@octokit/webhooks` `14.2.0` (npm, `package.json`)
- `@types/express` `5.0.6` (npm, `package.json`)
- `@types/lodash` `4.17.27` (npm, `package.json`)
- `@types/node` `22.20.5` (npm, `package.json`)
- `@typescript/native` `7.0.2` (npm, `package.json`)
- `eslint` `10.14.0` (npm, `package.json`)
- `eslint-config-prettier` `10.1.8` (npm, `package.json`)
- `eslint-config-xo` `7.0.0` (npm, `package.json`)
- `express` `5.3.0` (npm, `package.json`)
- `lodash` `4.18.1` (npm, `package.json`)
- `nock` `15.0.6` (npm, `package.json`)
- `partial-mock` `1.1.0` (npm, `package.json`)
- `prettier` `3.9.10` (npm, `package.json`)
- `ts-extras` `2.0.0` (npm, `package.json`)
- `type-fest` `5.10.0` (npm, `package.json`)
- `typescript` `6.0.2` (npm, `package.json`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_20705975_f06f_4997_94bb_fdb5ae79efe2["20705975-f06f-4997-94bb-fdb5ae79efe2"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_node_js_yml_build["node.js.yml#build"]:::atlasJob
        job_zizmor_yml_zizmor["zizmor.yml#zizmor"]:::atlasJob
    end
    mod_20705975_f06f_4997_94bb_fdb5ae79efe2 -->|BUILT_BY| job_node_js_yml_build
    mod_20705975_f06f_4997_94bb_fdb5ae79efe2 -->|BUILT_BY| job_zizmor_yml_zizmor
```

- `20705975-f06f-4997-94bb-fdb5ae79efe2` (code_module) --[BUILT_BY]--> `node.js.yml#build` (ci_job)
- `20705975-f06f-4997-94bb-fdb5ae79efe2` (code_module) --[BUILT_BY]--> `zizmor.yml#zizmor` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — zulip/zulipbot
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["zulip/zulipbot"]):::atlasRoot
  subgraph Node_js_CI_0["Node.js CI"]
    direction TB
    0_build["build"]:::atlasJob
  end
  pipeline_root --> 0_build
  subgraph GitHub_Actions_Security_Analysis_with_zizmor_1["GitHub Actions Security Analysis with zizmor"]
    direction TB
    1_zizmor["zizmor"]:::atlasJob
  end
  pipeline_root --> 1_zizmor
```
