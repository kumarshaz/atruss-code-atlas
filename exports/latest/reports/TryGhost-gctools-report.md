---
title: Architecture — TryGhost/gctools
description: Arc42 and Pipeline report for TryGhost/gctools
---

# Repository Architecture Analysis: TryGhost/gctools

## Metadata
- **SHA**: `e2f4427720181d0c2242ef5bb25643e4ac4cbfdd`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 5.23
- **avg_cyclomatic_complexity**: 3.96
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 89.39
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 194
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 29564
- **max_cognitive_complexity**: 242
- **max_cyclomatic_complexity**: 87
- **sloc**: 24689
- **test_file_count**: 41

# Architecture: TryGhost/gctools

## Context
- **Repository**: `TryGhost/gctools`
- **SHA**: `e2f4427720181d0c2242ef5bb25643e4ac4cbfdd`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — TryGhost/gctools
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    gctools["gctools : MODULE"]:::atlasJob
```

## Component Details
- **gctools** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (74.28/100)
- **Technical Debt Score**: 25.72
- **Estimated Remediation Effort**: 31.31h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 46.16 | 0.20 | avg_cc=3.96, max_cc=87, duplication=89.39%, dead_code=0 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=29, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `F` | 51.31 | 0.15 | avg_cognitive=5.23, max_cognitive=242, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `A` | 94.00 | 0.15 | workflows=1, operational_antipatterns=2, parallel_branches=False |
| Security | `A` | 100.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (89.39) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (242.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (87.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 29 | **Vulnerabilities**: 0 | **Secrets**: 0

### Inventory Sample
- `@inquirer/confirm` `7.0.0` (npm, `package.json`)
- `@tryghost/admin-api` `1.14.17` (npm, `package.json`)
- `@tryghost/errors` `3.4.8` (npm, `package.json`)
- `@tryghost/listr-smart-renderer` `0.16.9` (npm, `package.json`)
- `@tryghost/mg-assetscraper-db` `0.14.9` (npm, `package.json`)
- `@tryghost/mg-fs-utils` `0.27.9` (npm, `package.json`)
- `@tryghost/mg-ghost-authors` `0.11.9` (npm, `package.json`)
- `@tryghost/pretty-cli` `3.4.4` (npm, `package.json`)
- `@tryghost/string` `0.3.11` (npm, `package.json`)
- `@tryghost/zip` `4.1.0` (npm, `package.json`)
- `axios` `1.22.0` (npm, `package.json`)
- `bluebird` `3.7.2` (npm, `package.json`)
- `chalk` `6.0.1` (npm, `package.json`)
- `cli-progress` `3.12.0` (npm, `package.json`)
- `file-type` `22.3.0` (npm, `package.json`)
- `fs-extra` `11.4.1` (npm, `package.json`)
- `glob` `15.0.3` (npm, `package.json`)
- `heic-convert` `2.1.0` (npm, `package.json`)
- `inquirer` `15.0.0` (npm, `package.json`)
- `inquirer-datepicker-prompt` `0.4.3` (npm, `package.json`)
- `inquirer-search-checkbox` `1.0.0` (npm, `package.json`)
- `jsonwebtoken` `9.0.3` (npm, `package.json`)
- `lodash` `4.18.1` (npm, `package.json`)
- `lorem-ipsum` `3.0.0` (npm, `package.json`)
- `oxfmt` `0.82.0` (npm, `package.json`)
- `oxlint` `1.97.0` (npm, `package.json`)
- `superbytes` `2.1.0` (npm, `package.json`)
- `title-case` `4.3.2` (npm, `package.json`)
- `tty-table` `7.2.3` (npm, `package.json`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_4c5c2218_8d64_4841_9b46_355dd20eb2f0["4c5c2218-8d64-4841-9b46-355dd20eb2f0"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_test_yml_build["test.yml#build"]:::atlasJob
        job_test_yml_required_checks_pass["test.yml#required-checks-pass"]:::atlasJob
    end
    mod_4c5c2218_8d64_4841_9b46_355dd20eb2f0 -->|BUILT_BY| job_test_yml_build
    mod_4c5c2218_8d64_4841_9b46_355dd20eb2f0 -->|BUILT_BY| job_test_yml_required_checks_pass
```

- `4c5c2218-8d64-4841-9b46-355dd20eb2f0` (code_module) --[BUILT_BY]--> `test.yml#build` (ci_job)
- `4c5c2218-8d64-4841-9b46-355dd20eb2f0` (code_module) --[BUILT_BY]--> `test.yml#required-checks-pass` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — TryGhost/gctools
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph Test_0["Test"]
    direction TB
    0_build["build"]:::atlasJob
    0_required_checks_pass["required-checks-pass"]:::atlasJob
    0_build --> 0_required_checks_pass
  end
```
