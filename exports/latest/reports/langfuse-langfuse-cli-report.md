---
title: Architecture — langfuse/langfuse-cli
description: Arc42 and Pipeline report for langfuse/langfuse-cli
---

# Repository Architecture Analysis: langfuse/langfuse-cli

## Metadata
- **SHA**: `c19b795e8c6dff792d9d9c8020e8603006f6ce5c`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 6.57
- **avg_cyclomatic_complexity**: 6.05
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 65.59
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 60
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: TypeScript
- **import_edges**: 100 entry(ies)
- **loc**: 11147
- **max_cognitive_complexity**: 128
- **max_cyclomatic_complexity**: 72
- **sloc**: 10222
- **test_file_count**: 19

# Architecture: langfuse/langfuse-cli

## Context
- **Repository**: `langfuse/langfuse-cli`
- **SHA**: `c19b795e8c6dff792d9d9c8020e8603006f6ce5c`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — langfuse/langfuse-cli
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _langfuse_cli["@langfuse/cli : MODULE"]:::atlasJob
```

## Component Details
- **@langfuse/cli** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (40.82/100)
- **Technical Debt Score**: 59.18
- **Estimated Remediation Effort**: 62.41h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 37.80 | 0.20 | avg_cc=6.05, max_cc=72, duplication=65.59%, dead_code=0 |
| Dependency Health | `C` | 79.44 | 0.15 | dependencies=9, outdated=0, vulnerable=1, has_lockfile=False |
| Maintainability | `F` | 37.29 | 0.15 | avg_cognitive=6.57, max_cognitive=128, fitness_violations=3, oversized_files=3 |
| Pipeline Health | `F` | 35.00 | 0.15 | workflows=4, operational_antipatterns=10, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=1, secrets=0, pipeline_security_findings=8 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (65.59) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (128.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (72.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 9 | **Vulnerabilities**: 1 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@apidevtools/swagger-parser` `12.1.0` (npm, `package.json`)
- `@types/bun` `1.4.4` (npm, `package.json`)
- `@types/semver` `7.8.0` (npm, `package.json`)
- `ajv` `8.17.1` (npm, `package.json`)
- `ajv-formats` `3.0.1` (npm, `package.json`)
- `semver` `7.8.6` (npm, `package.json`)
- `typescript` `7.0.2` (npm, `package.json`)
- `yaml` `2.9.1` (npm, `package.json`)
- `zod` `4.6.7` (npm, `package.json`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_ae092018_0d17_40b8_94c6_a7646e03db1a["ae092018-0d17-40b8-94c6-a7646e03db1a"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_beta_release_yml_beta_version["beta-release.yml#beta-version"]:::atlasJob
        job_beta_release_yml_preparation["beta-release.yml#preparation"]:::atlasJob
        job_beta_release_yml_publish["beta-release.yml#publish"]:::atlasJob
        job_ci_yml_conformance["ci.yml#conformance"]:::atlasJob
        job_release_yml_publish["release.yml#publish"]:::atlasJob
        job_zizmor_yml_zizmor["zizmor.yml#zizmor"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_npm_publish["npm-publish"]:::atlasTarget
        env_npm_publish_beta["npm-publish-beta"]:::atlasTarget
    end
    job_beta_release_yml_publish -->|DEPLOYS_TO| env_npm_publish_beta
    job_release_yml_publish -->|DEPLOYS_TO| env_npm_publish
    mod_ae092018_0d17_40b8_94c6_a7646e03db1a -->|BUILT_BY| job_beta_release_yml_beta_version
    mod_ae092018_0d17_40b8_94c6_a7646e03db1a -->|BUILT_BY| job_ci_yml_conformance
    mod_ae092018_0d17_40b8_94c6_a7646e03db1a -->|BUILT_BY| job_zizmor_yml_zizmor
    mod_ae092018_0d17_40b8_94c6_a7646e03db1a -->|DEPLOYED_BY| job_beta_release_yml_preparation
    mod_ae092018_0d17_40b8_94c6_a7646e03db1a -->|DEPLOYED_BY| job_beta_release_yml_publish
    mod_ae092018_0d17_40b8_94c6_a7646e03db1a -->|DEPLOYED_BY| job_release_yml_publish
```

- `beta-release.yml#publish` (ci_job) --[DEPLOYS_TO]--> `npm-publish-beta` (environment)
- `release.yml#publish` (ci_job) --[DEPLOYS_TO]--> `npm-publish` (environment)
- `ae092018-0d17-40b8-94c6-a7646e03db1a` (code_module) --[BUILT_BY]--> `beta-release.yml#beta-version` (ci_job)
- `ae092018-0d17-40b8-94c6-a7646e03db1a` (code_module) --[BUILT_BY]--> `ci.yml#conformance` (ci_job)
- `ae092018-0d17-40b8-94c6-a7646e03db1a` (code_module) --[BUILT_BY]--> `zizmor.yml#zizmor` (ci_job)
- `ae092018-0d17-40b8-94c6-a7646e03db1a` (code_module) --[DEPLOYED_BY]--> `beta-release.yml#preparation` (ci_job)
- `ae092018-0d17-40b8-94c6-a7646e03db1a` (code_module) --[DEPLOYED_BY]--> `beta-release.yml#publish` (ci_job)
- `ae092018-0d17-40b8-94c6-a7646e03db1a` (code_module) --[DEPLOYED_BY]--> `release.yml#publish` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — langfuse/langfuse-cli
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["langfuse/langfuse-cli (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (2 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_0_Beta_release["Beta release (3 jobs)"]
      direction TB
      wf_0_Beta_release(["Trigger: Beta release"]):::atlasWorkflow
      job_0_beta_version["beta-version"]:::atlasJob
      job_0_preparation["preparation"]:::atlasJob
      job_0_publish["publish"]:::atlasJob
      wf_0_Beta_release --> job_0_beta_version
      job_0_beta_version --> job_0_preparation
      job_0_preparation --> job_0_publish
    end
    pipeline_root --> wf_0_Beta_release
    subgraph sg_wf_2_Release["Release (1 jobs)"]
      direction TB
      wf_2_Release(["Trigger: Release"]):::atlasWorkflow
      job_2_publish["publish"]:::atlasJob
      wf_2_Release --> job_2_publish
    end
    pipeline_root --> wf_2_Release
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_CI["CI (1 jobs)"]
      direction TB
      wf_1_CI(["Trigger: CI"]):::atlasWorkflow
      job_1_conformance["conformance"]:::atlasJob
      wf_1_CI --> job_1_conformance
    end
    pipeline_root --> wf_1_CI
    subgraph sg_wf_3_Check_GitHub_Actions["Check GitHub Actions (1 jobs)"]
      direction TB
      wf_3_Check_GitHub_Actions(["Trigger: Check GitHub Actions"]):::atlasWorkflow
      job_3_zizmor["zizmor"]:::atlasJob
      wf_3_Check_GitHub_Actions --> job_3_zizmor
    end
    pipeline_root --> wf_3_Check_GitHub_Actions
  end
```
