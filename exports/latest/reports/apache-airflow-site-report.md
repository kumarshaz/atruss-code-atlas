---
title: Architecture — apache/airflow-site
description: Arc42 and Pipeline report for apache/airflow-site
---

# Repository Architecture Analysis: apache/airflow-site

## Metadata
- **SHA**: `2e22d64b567b3378c13326cc03ee7129df5659a6`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.42
- **avg_cyclomatic_complexity**: 3.52
- **component_count**: 1
- **dead_code_count**: 16
- **dead_code_symbols**: 16 entry(ies)
- **duplication_pct**: 77.49
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 39
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 2554
- **max_cognitive_complexity**: 133
- **max_cyclomatic_complexity**: 64
- **sloc**: 1564

# Architecture: apache/airflow-site

## Context
- **Repository**: `apache/airflow-site`
- **SHA**: `2e22d64b567b3378c13326cc03ee7129df5659a6`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — apache/airflow-site
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    apache_airflow_site["apache-airflow-site : MODULE"]:::atlasJob
```

## Component Details
- **apache-airflow-site** (`landing-pages/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (50.05/100)
- **Technical Debt Score**: 49.95
- **Estimated Remediation Effort**: 68.99h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 27.92 | 0.20 | avg_cc=3.52, max_cc=64, duplication=77.49%, dead_code=16 |
| Dependency Health | `A` | 99.46 | 0.15 | dependencies=1020, outdated=0, vulnerable=11, has_lockfile=True |
| Maintainability | `F` | 57.00 | 0.15 | avg_cognitive=3.42, max_cognitive=133, fitness_violations=3, oversized_files=0 |
| Pipeline Health | `C` | 70.00 | 0.15 | workflows=3, operational_antipatterns=6, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=28, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (77.49) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (133.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (64.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1020 | **Vulnerabilities**: 28 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8988-9cw3-xx77`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9j36-46c5-8qff`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c3cf-rq9c-2hg9`** `docutils` `0.21.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gc5v-m9x4-r6x2`** `requests` `2.32.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gh4c-6fx4-qh6g`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mf9v-mfxr-j63j`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qccp-gfcp-xxvc`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `5.7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `5.7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v94f-35v7-v735`** `docutils` `0.21.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vxq7-64xx-v4gw`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-141`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-142`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-2275`** `requests` `2.32.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4175`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4176`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4177`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `sphinx` `7` (PyPI, `sphinx_airflow_theme/pyproject.toml`)
- `sphinx` `7.4.7` (PyPI, `sphinx_airflow_theme/uv.lock`)
- `sphinx` `8.1.3` (PyPI, `sphinx_airflow_theme/uv.lock`)
- `sphinx` `8.2.3` (PyPI, `sphinx_airflow_theme/uv.lock`)
- `@babel/core` `8.1.8` (npm, `landing-pages/package-lock.json`)
- `@babel/core` `8.1.8` (npm, `landing-pages/package.json`)
- `@babel/preset-env` `8.1.5` (npm, `landing-pages/package-lock.json`)
- `@babel/preset-env` `8.1.5` (npm, `landing-pages/package.json`)
- `@babel/register` `8.1.8` (npm, `landing-pages/package-lock.json`)
- `@babel/register` `8.1.8` (npm, `landing-pages/package.json`)
- `@eslint/js` `10.0.1` (npm, `landing-pages/package-lock.json`)
- `@eslint/js` `10.0.1` (npm, `landing-pages/package.json`)
- `assets-webpack-plugin` `7.1.1` (npm, `landing-pages/package-lock.json`)
- `assets-webpack-plugin` `7.1.1` (npm, `landing-pages/package.json`)
- `autoprefixer` `10.7.1` (npm, `landing-pages/package-lock.json`)
- `autoprefixer` `10.7.1` (npm, `landing-pages/package.json`)
- `babel-loader` `10.1.1` (npm, `landing-pages/package-lock.json`)
- `babel-loader` `10.1.1` (npm, `landing-pages/package.json`)
- `clean-webpack-plugin` `4.0.0` (npm, `landing-pages/package-lock.json`)
- `clean-webpack-plugin` `4.0.0` (npm, `landing-pages/package.json`)
- `cross-env` `10.1.0` (npm, `landing-pages/package-lock.json`)
- `cross-env` `10.1.0` (npm, `landing-pages/package.json`)
- `css-loader` `7.1.5` (npm, `landing-pages/package-lock.json`)
- `css-loader` `7.1.5` (npm, `landing-pages/package.json`)
- `css-minimizer-webpack-plugin` `8.0.0` (npm, `landing-pages/package-lock.json`)
- `css-minimizer-webpack-plugin` `8.0.0` (npm, `landing-pages/package.json`)
- `eslint` `10.17.0` (npm, `landing-pages/package-lock.json`)
- `eslint` `10.17.0` (npm, `landing-pages/package.json`)
- `eslint-plugin-import` `2.32.0` (npm, `landing-pages/package-lock.json`)
- `eslint-plugin-import` `2.32.0` (npm, `landing-pages/package.json`)
- ... (+990 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_73e5e53f_68f2_413f_b517_b6227640702b["73e5e53f-68f2-413f-b517-b6227640702b"]:::atlasCategory
        mod_sphinx_airflow_theme["sphinx_airflow_theme"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_yml_build["build.yml#build"]:::atlasJob
    end
    mod_73e5e53f_68f2_413f_b517_b6227640702b -->|PACKAGED_BY| art_Dockerfile
    mod_sphinx_airflow_theme -->|BUILT_BY| job_build_yml_build
```

- `73e5e53f-68f2-413f-b517-b6227640702b` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `sphinx_airflow_theme` (code_module) --[BUILT_BY]--> `build.yml#build` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — apache/airflow-site
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["apache/airflow-site"]):::atlasRoot
  subgraph ASF_Allowlist_Check_0["ASF Allowlist Check"]
    direction TB
    0_asf_allowlist_check["asf-allowlist-check"]:::atlasJob
  end
  pipeline_root --> 0_asf_allowlist_check
  subgraph Build_docs_1["Build docs"]
    direction TB
    1_build["build"]:::atlasJob
    1_publish["publish"]:::atlasJob
    1_build --> 1_publish
  end
  pipeline_root --> 1_build
  subgraph Reset_staging_to_main_2["Reset staging to main"]
    direction TB
    2_reset_staging["reset-staging"]:::atlasJob
  end
  pipeline_root --> 2_reset_staging
```
