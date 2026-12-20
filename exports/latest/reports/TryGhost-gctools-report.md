---
title: Architecture — TryGhost/gctools
description: Arc42 and Pipeline report for TryGhost/gctools
---

# Repository Architecture Analysis: TryGhost/gctools

## Metadata
- **SHA**: `f7207277c88fd25ad0eeb7b58445675033b766f9`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 5.23
- **avg_cyclomatic_complexity**: 3.97
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 89.33
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 194
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 29954
- **max_cognitive_complexity**: 242
- **max_cyclomatic_complexity**: 87
- **sloc**: 25010
- **test_file_count**: 41

# Architecture: TryGhost/gctools

## Context
- **Repository**: `TryGhost/gctools`
- **SHA**: `f7207277c88fd25ad0eeb7b58445675033b766f9`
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

- **Overall Grade**: `C` (74.27/100)
- **Technical Debt Score**: 25.73
- **Estimated Remediation Effort**: 31.30h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 46.12 | 0.20 | avg_cc=3.97, max_cc=87, duplication=89.33%, dead_code=0 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=29, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `F` | 51.31 | 0.15 | avg_cognitive=5.23, max_cognitive=242, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `A` | 94.00 | 0.15 | workflows=1, operational_antipatterns=2, parallel_branches=False |
| Security | `A` | 100.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (89.33) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (242.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (87.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 29 | **Vulnerabilities**: 0 | **Secrets**: 0

### Inventory Sample
- `@inquirer/confirm` `8.0.0` (npm, `package.json`)
- `@tryghost/admin-api` `1.14.17` (npm, `package.json`)
- `@tryghost/errors` `3.4.8` (npm, `package.json`)
- `@tryghost/listr-smart-renderer` `0.16.11` (npm, `package.json`)
- `@tryghost/mg-assetscraper-db` `0.14.11` (npm, `package.json`)
- `@tryghost/mg-fs-utils` `0.27.11` (npm, `package.json`)
- `@tryghost/mg-ghost-authors` `0.11.11` (npm, `package.json`)
- `@tryghost/pretty-cli` `3.4.4` (npm, `package.json`)
- `@tryghost/string` `0.3.11` (npm, `package.json`)
- `@tryghost/zip` `4.1.0` (npm, `package.json`)
- `axios` `1.22.0` (npm, `package.json`)
- `bluebird` `3.7.2` (npm, `package.json`)
- `chalk` `6.0.1` (npm, `package.json`)
- `cli-progress` `3.12.0` (npm, `package.json`)
- `file-type` `22.3.0` (npm, `package.json`)
- `fs-extra` `11.4.1` (npm, `package.json`)
- `glob` `15.0.5` (npm, `package.json`)
- `heic-convert` `2.1.0` (npm, `package.json`)
- `inquirer` `16.0.0` (npm, `package.json`)
- `inquirer-datepicker-prompt` `0.4.3` (npm, `package.json`)
- `inquirer-search-checkbox` `1.0.0` (npm, `package.json`)
- `jsonwebtoken` `9.0.3` (npm, `package.json`)
- `lodash` `4.18.1` (npm, `package.json`)
- `lorem-ipsum` `3.0.0` (npm, `package.json`)
- `oxfmt` `0.83.0` (npm, `package.json`)
- `oxlint` `1.98.0` (npm, `package.json`)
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
        mod_afeb752c_5652_4e75_a31f_94668bbc3402["afeb752c-5652-4e75-a31f-94668bbc3402"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_test_yml_build["test.yml#build"]:::atlasJob
        job_test_yml_required_checks_pass["test.yml#required-checks-pass"]:::atlasJob
    end
    mod_afeb752c_5652_4e75_a31f_94668bbc3402 -->|BUILT_BY| job_test_yml_build
    mod_afeb752c_5652_4e75_a31f_94668bbc3402 -->|BUILT_BY| job_test_yml_required_checks_pass
```

- `afeb752c-5652-4e75-a31f-94668bbc3402` (code_module) --[BUILT_BY]--> `test.yml#build` (ci_job)
- `afeb752c-5652-4e75-a31f-94668bbc3402` (code_module) --[BUILT_BY]--> `test.yml#required-checks-pass` (ci_job)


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
