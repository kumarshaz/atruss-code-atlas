---
title: Architecture — langfuse/skills
description: Arc42 and Pipeline report for langfuse/skills
---

# Repository Architecture Analysis: langfuse/skills

## Metadata
- **SHA**: `d3b712390e7ac647575c5c898bd24c3bdb82c227`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.33
- **avg_cyclomatic_complexity**: 5.33
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 1 entry(ies)
- **files_analyzed**: 1
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Unknown
- **import_edges**: 9 entry(ies)
- **loc**: 108
- **max_cognitive_complexity**: 5
- **max_cyclomatic_complexity**: 12
- **sloc**: 98

# Architecture: langfuse/skills

## Context
- **Repository**: `langfuse/skills`
- **SHA**: `d3b712390e7ac647575c5c898bd24c3bdb82c227`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — langfuse/skills
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    halo_skill_publishing["halo-skill-publishing : MODULE"]:::atlasJob
```

## Component Details
- **halo-skill-publishing** (`halo-skill-publishing/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (72.04/100)
- **Technical Debt Score**: 27.96
- **Estimated Remediation Effort**: 23.49h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 90.68 | 0.20 | avg_cc=5.33, max_cc=12, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 100.00 | 0.15 | dependencies=4, outdated=0, vulnerable=0, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=2.33, max_cognitive=5, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 36.00 | 0.15 | workflows=2, operational_antipatterns=7, parallel_branches=True |
| Security | `F` | 40.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=5 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=False |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 4 | **Vulnerabilities**: 0 | **Secrets**: 0

### Inventory Sample
- `@langfuse/cli` `1.3.0-beta.3` (npm, `halo-skill-publishing/package-lock.json`)
- `@langfuse/cli` `1.3.0-beta.3` (npm, `halo-skill-publishing/package.json`)
- `yaml` `2.9.0` (npm, `halo-skill-publishing/package-lock.json`)
- `yaml` `2.9.0` (npm, `halo-skill-publishing/package.json`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_halo_skill_publishing["halo-skill-publishing"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_sync_halo_skills_yml_prepare["sync-halo-skills.yml#prepare"]:::atlasJob
        job_sync_halo_skills_yml_publish_eu["sync-halo-skills.yml#publish-eu"]:::atlasJob
        job_sync_halo_skills_yml_publish_hipaa["sync-halo-skills.yml#publish-hipaa"]:::atlasJob
        job_sync_halo_skills_yml_publish_jp["sync-halo-skills.yml#publish-jp"]:::atlasJob
        job_sync_halo_skills_yml_publish_staging["sync-halo-skills.yml#publish-staging"]:::atlasJob
        job_sync_halo_skills_yml_publish_us["sync-halo-skills.yml#publish-us"]:::atlasJob
        job_zizmor_yml_zizmor["zizmor.yml#zizmor"]:::atlasJob
    end
    mod_halo_skill_publishing -->|BUILT_BY| job_sync_halo_skills_yml_prepare
    mod_halo_skill_publishing -->|BUILT_BY| job_zizmor_yml_zizmor
    mod_halo_skill_publishing -->|DEPLOYED_BY| job_sync_halo_skills_yml_publish_eu
    mod_halo_skill_publishing -->|DEPLOYED_BY| job_sync_halo_skills_yml_publish_hipaa
    mod_halo_skill_publishing -->|DEPLOYED_BY| job_sync_halo_skills_yml_publish_jp
    mod_halo_skill_publishing -->|DEPLOYED_BY| job_sync_halo_skills_yml_publish_staging
    mod_halo_skill_publishing -->|DEPLOYED_BY| job_sync_halo_skills_yml_publish_us
```

- `halo-skill-publishing` (code_module) --[BUILT_BY]--> `sync-halo-skills.yml#prepare` (ci_job)
- `halo-skill-publishing` (code_module) --[BUILT_BY]--> `zizmor.yml#zizmor` (ci_job)
- `halo-skill-publishing` (code_module) --[DEPLOYED_BY]--> `sync-halo-skills.yml#publish-eu` (ci_job)
- `halo-skill-publishing` (code_module) --[DEPLOYED_BY]--> `sync-halo-skills.yml#publish-hipaa` (ci_job)
- `halo-skill-publishing` (code_module) --[DEPLOYED_BY]--> `sync-halo-skills.yml#publish-jp` (ci_job)
- `halo-skill-publishing` (code_module) --[DEPLOYED_BY]--> `sync-halo-skills.yml#publish-staging` (ci_job)
- `halo-skill-publishing` (code_module) --[DEPLOYED_BY]--> `sync-halo-skills.yml#publish-us` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — langfuse/skills
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["langfuse/skills"]):::atlasRoot
  subgraph Sync_Halo_skills_0["Sync Halo skills"]
    direction TB
    0_prepare["prepare"]:::atlasJob
    0_publish_staging["publish-staging"]:::atlasJob
    0_prepare --> 0_publish_staging
    0_publish_eu["publish-eu"]:::atlasJob
    0_prepare --> 0_publish_eu
    0_publish_us["publish-us"]:::atlasJob
    0_prepare --> 0_publish_us
    0_publish_jp["publish-jp"]:::atlasJob
    0_prepare --> 0_publish_jp
    0_publish_hipaa["publish-hipaa"]:::atlasJob
    0_prepare --> 0_publish_hipaa
  end
  pipeline_root --> 0_prepare
  subgraph Check_GitHub_Actions_1["Check GitHub Actions"]
    direction TB
    1_zizmor["zizmor"]:::atlasJob
  end
  pipeline_root --> 1_zizmor
```
