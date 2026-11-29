---
title: Architecture — bitwarden/passkeys-index
description: Arc42 and Pipeline report for bitwarden/passkeys-index
---

# Repository Architecture Analysis: bitwarden/passkeys-index

## Metadata
- **SHA**: `25acc4a1560d18dbbf205701d614441349f48378`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.64
- **avg_cyclomatic_complexity**: 1.91
- **component_count**: 2
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 35.31
- **file_complexities**: 7 entry(ies)
- **files_analyzed**: 7
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Astro
- **import_edges**: 10 entry(ies)
- **loc**: 151
- **max_cognitive_complexity**: 9
- **max_cyclomatic_complexity**: 6
- **sloc**: 132

# Architecture: bitwarden/passkeys-index

## Context
- **Repository**: `bitwarden/passkeys-index`
- **SHA**: `25acc4a1560d18dbbf205701d614441349f48378`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Astro

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — bitwarden/passkeys-index
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    site["site : MODULE"]:::atlasJob
    API_v1_data_json["API_v1_data.json : API_ROUTE"]:::atlasJob
```

## Component Details
- **site** (`package.json`): MODULE
- **API_v1_data.json** (`src/pages/api/v1/data.json.ts`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (72.97/100)
- **Technical Debt Score**: 27.03
- **Estimated Remediation Effort**: 22.82h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=1.91, max_cc=6, duplication=35.31%, dead_code=0 |
| Dependency Health | `B` | 80.45 | 0.15 | dependencies=11, outdated=0, vulnerable=1, has_lockfile=False |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=1.64, max_cognitive=9, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `C` | 76.00 | 0.15 | workflows=1, operational_antipatterns=4, parallel_branches=False |
| Security | `C` | 72.00 | 0.20 | vulnerabilities=4, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (35.31) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 11 | **Vulnerabilities**: 4 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-98hj-9722-w3j8`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mh32-jxcr-mh9f`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mpr7-6m5w-76rw`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r3h5-4585-7x3w`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@astrojs/check` `0.9.10` (npm, `package.json`)
- `@astrojs/mdx` `7.0.5` (npm, `package.json`)
- `@fontsource/dm-sans` `5.1.0` (npm, `package.json`)
- `astro` `7.2.8` (npm, `package.json`)
- `astro-seo` `0.8.4` (npm, `package.json`)
- `autoprefixer` `10.5.4` (npm, `package.json`)
- `classnames` `2.5.1` (npm, `package.json`)
- `marked` `15.0.4` (npm, `package.json`)
- `postcss` `8.5.25` (npm, `package.json`)
- `tailwindcss` `3.4.17` (npm, `package.json`)
- `typescript` `5.7.2` (npm, `package.json`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_00d31c50_b324_4b24_a2bf_ad312913f0ae["00d31c50-b324-4b24-a2bf-ad312913f0ae"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_deploy_yml_build["deploy.yml#build"]:::atlasJob
        job_deploy_yml_deploy["deploy.yml#deploy"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_github_pages["github-pages"]:::atlasTarget
    end
    job_deploy_yml_deploy -->|DEPLOYS_TO| env_github_pages
    mod_00d31c50_b324_4b24_a2bf_ad312913f0ae -->|BUILT_BY| job_deploy_yml_build
    mod_00d31c50_b324_4b24_a2bf_ad312913f0ae -->|DEPLOYED_BY| job_deploy_yml_deploy
```

- `deploy.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `00d31c50-b324-4b24-a2bf-ad312913f0ae` (code_module) --[BUILT_BY]--> `deploy.yml#build` (ci_job)
- `00d31c50-b324-4b24-a2bf-ad312913f0ae` (code_module) --[DEPLOYED_BY]--> `deploy.yml#deploy` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — bitwarden/passkeys-index
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph Deploy_to_GitHub_Pages_0["Deploy to GitHub Pages"]
    direction TB
    0_build["build"]:::atlasJob
    0_deploy["deploy"]:::atlasJob
    0_build --> 0_deploy
  end
```
