---
title: Architecture — TryGhost/Starter
description: Arc42 and Pipeline report for TryGhost/Starter
---

# Repository Architecture Analysis: TryGhost/Starter

## Metadata
- **SHA**: `7ffb32be3ea577b1d94c060a2634845244a92c0b`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.33
- **avg_cyclomatic_complexity**: 3.71
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 38.68
- **file_complexities**: 5 entry(ies)
- **files_analyzed**: 5
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Unknown
- **import_edges**: 13 entry(ies)
- **loc**: 144
- **max_cognitive_complexity**: 17
- **max_cyclomatic_complexity**: 8
- **sloc**: 100

# Architecture: TryGhost/Starter

## Context
- **Repository**: `TryGhost/Starter`
- **SHA**: `7ffb32be3ea577b1d94c060a2634845244a92c0b`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — TryGhost/Starter
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    ghost_starter_theme["ghost-starter-theme : MODULE"]:::atlasJob
```

## Component Details
- **ghost-starter-theme** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `B` (84.08/100)
- **Technical Debt Score**: 15.92
- **Estimated Remediation Effort**: 16.22h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 72.16 | 0.20 | avg_cc=3.71, max_cc=8, duplication=38.68%, dead_code=0 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=14, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=4.33, max_cognitive=17, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `B` | 82.00 | 0.15 | workflows=2, operational_antipatterns=5, parallel_branches=False |
| Security | `A` | 100.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (38.68) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 14 | **Vulnerabilities**: 0 | **Secrets**: 0

### Inventory Sample
- `@babel/core` `8.1.5` (npm, `package.json`)
- `@babel/preset-env` `8.1.5` (npm, `package.json`)
- `@rollup/plugin-babel` `7.2.0` (npm, `package.json`)
- `@rollup/plugin-commonjs` `29.0.3` (npm, `package.json`)
- `@rollup/plugin-node-resolve` `16.0.3` (npm, `package.json`)
- `@rollup/plugin-terser` `1.0.2` (npm, `package.json`)
- `bestzip` `4.0.4` (npm, `package.json`)
- `gscan` `6.7.0` (npm, `package.json`)
- `postcss` `8.5.34` (npm, `package.json`)
- `postcss-import` `17.0.1` (npm, `package.json`)
- `postcss-preset-env` `11.6.3` (npm, `package.json`)
- `rollup` `4.69.3` (npm, `package.json`)
- `rollup-plugin-livereload` `2.0.5` (npm, `package.json`)
- `rollup-plugin-postcss` `4.0.2` (npm, `package.json`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_d6c241e3_0c9c_4e38_979e_ffaf0b31fd63["d6c241e3-0c9c-4e38-979e-ffaf0b31fd63"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_deploy_theme_yml_deploy["deploy-theme.yml#deploy"]:::atlasJob
        job_deploy_theme_yml_test["deploy-theme.yml#test"]:::atlasJob
        job_test_yml_required_checks_pass["test.yml#required-checks-pass"]:::atlasJob
        job_test_yml_test["test.yml#test"]:::atlasJob
    end
    mod_d6c241e3_0c9c_4e38_979e_ffaf0b31fd63 -->|BUILT_BY| job_deploy_theme_yml_test
    mod_d6c241e3_0c9c_4e38_979e_ffaf0b31fd63 -->|BUILT_BY| job_test_yml_required_checks_pass
    mod_d6c241e3_0c9c_4e38_979e_ffaf0b31fd63 -->|BUILT_BY| job_test_yml_test
    mod_d6c241e3_0c9c_4e38_979e_ffaf0b31fd63 -->|DEPLOYED_BY| job_deploy_theme_yml_deploy
```

- `d6c241e3-0c9c-4e38-979e-ffaf0b31fd63` (code_module) --[BUILT_BY]--> `deploy-theme.yml#test` (ci_job)
- `d6c241e3-0c9c-4e38-979e-ffaf0b31fd63` (code_module) --[BUILT_BY]--> `test.yml#required-checks-pass` (ci_job)
- `d6c241e3-0c9c-4e38-979e-ffaf0b31fd63` (code_module) --[BUILT_BY]--> `test.yml#test` (ci_job)
- `d6c241e3-0c9c-4e38-979e-ffaf0b31fd63` (code_module) --[DEPLOYED_BY]--> `deploy-theme.yml#deploy` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — TryGhost/Starter
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["TryGhost/Starter"]):::atlasRoot
  subgraph Deploy_Theme_0["Deploy Theme"]
    direction TB
    0_test["test"]:::atlasJob
    0_deploy["deploy"]:::atlasJob
    0_test --> 0_deploy
  end
  pipeline_root --> 0_test
  subgraph Test_1["Test"]
    direction TB
    1_test["test"]:::atlasJob
    1_required_checks_pass["required-checks-pass"]:::atlasJob
    1_test --> 1_required_checks_pass
  end
  pipeline_root --> 1_test
```
