---
title: Architecture — bitwarden/passkeys-index
description: Arc42 and Pipeline report for bitwarden/passkeys-index
---

# Repository Architecture Analysis: bitwarden/passkeys-index

## Metadata
- **SHA**: `efb7d89f1d2fab534a92e19c35690f0ea8b13599`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.75
- **avg_cyclomatic_complexity**: 2.0
- **component_count**: 2
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 28.57
- **file_complexities**: 8 entry(ies)
- **files_analyzed**: 8
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Astro
- **import_edges**: 13 entry(ies)
- **loc**: 197
- **max_cognitive_complexity**: 9
- **max_cyclomatic_complexity**: 6
- **sloc**: 161

# Architecture: bitwarden/passkeys-index

## Context
- **Repository**: `bitwarden/passkeys-index`
- **SHA**: `efb7d89f1d2fab534a92e19c35690f0ea8b13599`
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

- **Overall Grade**: `D` (61.41/100)
- **Technical Debt Score**: 38.59
- **Estimated Remediation Effort**: 39.36h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.00, max_cc=6, duplication=28.57%, dead_code=0 |
| Dependency Health | `A` | 99.39 | 0.15 | dependencies=653, outdated=0, vulnerable=8, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=1.75, max_cognitive=9, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `C` | 76.00 | 0.15 | workflows=1, operational_antipatterns=4, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=19, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (28.57) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 653 | **Vulnerabilities**: 19 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-98hj-9722-w3j8`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-98hj-9722-w3j8`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9j36-46c5-8qff`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-grv7-fg5c-xmjg`** `braces` `3.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hrxw-jjj6-2g2j`** `dompurify` `3.4.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh32-jxcr-mh9f`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mh32-jxcr-mh9f`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mpr7-6m5w-76rw`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mpr7-6m5w-76rw`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r3h5-4585-7x3w`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r3h5-4585-7x3w`** `astro` `7.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@astrojs/check` `0.9.10` (npm, `package-lock.json`)
- `@astrojs/check` `0.9.10` (npm, `package.json`)
- `@astrojs/mdx` `7.0.5` (npm, `package-lock.json`)
- `@astrojs/mdx` `7.0.5` (npm, `package.json`)
- `@fontsource/dm-sans` `5.1.0` (npm, `package-lock.json`)
- `@fontsource/dm-sans` `5.1.0` (npm, `package.json`)
- `astro` `7.2.8` (npm, `package-lock.json`)
- `astro` `7.2.8` (npm, `package.json`)
- `astro-seo` `0.8.4` (npm, `package-lock.json`)
- `astro-seo` `0.8.4` (npm, `package.json`)
- `autoprefixer` `10.5.4` (npm, `package-lock.json`)
- `autoprefixer` `10.5.4` (npm, `package.json`)
- `classnames` `2.5.1` (npm, `package-lock.json`)
- `classnames` `2.5.1` (npm, `package.json`)
- `isomorphic-dompurify` `4.8.0` (npm, `package-lock.json`)
- `isomorphic-dompurify` `4.8.0` (npm, `package.json`)
- `marked` `15.0.4` (npm, `package-lock.json`)
- `marked` `15.0.4` (npm, `package.json`)
- `postcss` `8.5.25` (npm, `package-lock.json`)
- `postcss` `8.5.25` (npm, `package.json`)
- `prettier` `3.10.1` (npm, `package-lock.json`)
- `prettier` `3.10.1` (npm, `package.json`)
- `tailwindcss` `3.4.17` (npm, `package-lock.json`)
- `tailwindcss` `3.4.17` (npm, `package.json`)
- `typescript` `5.7.2` (npm, `package-lock.json`)
- `typescript` `5.7.2` (npm, `package.json`)
- `@alloc/quick-lru` `5.3.0` (npm, `package-lock.json`)
- `@astrojs/astro2tsx` `0.1.4` (npm, `package-lock.json`)
- `@astrojs/check` `0.5.10` (npm, `package-lock.json`)
- `@astrojs/compiler-binding` `0.4.1` (npm, `package-lock.json`)
- ... (+623 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_9c24814f_8dc8_4851_8735_7814bdaa9389["9c24814f-8dc8-4851-8735-7814bdaa9389"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_deploy_yml_build["deploy.yml#build"]:::atlasJob
        job_deploy_yml_deploy["deploy.yml#deploy"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_github_pages["github-pages"]:::atlasTarget
    end
    job_deploy_yml_deploy -->|DEPLOYS_TO| env_github_pages
    mod_9c24814f_8dc8_4851_8735_7814bdaa9389 -->|BUILT_BY| job_deploy_yml_build
    mod_9c24814f_8dc8_4851_8735_7814bdaa9389 -->|DEPLOYED_BY| job_deploy_yml_deploy
```

- `deploy.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `9c24814f-8dc8-4851-8735-7814bdaa9389` (code_module) --[BUILT_BY]--> `deploy.yml#build` (ci_job)
- `9c24814f-8dc8-4851-8735-7814bdaa9389` (code_module) --[DEPLOYED_BY]--> `deploy.yml#deploy` (ci_job)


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
