---
title: Architecture — bitwarden/self-host
description: Arc42 and Pipeline report for bitwarden/self-host
---

# Repository Architecture Analysis: bitwarden/self-host

## Metadata
- **SHA**: `7332656c870cdb4bf925ae03f084ccb18a81bf0f`
- **Primary Ecosystem**: Container / Helm / IaC

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 2
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 2
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Docker Compose
- **import_edges**: 0 entry(ies)
- **loc**: 98
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 40

# Architecture: bitwarden/self-host

## Context
- **Repository**: `bitwarden/self-host`
- **SHA**: `7332656c870cdb4bf925ae03f084ccb18a81bf0f`
- **Ecosystem**: Container / Helm / IaC
- **Framework**: Docker Compose

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — bitwarden/self-host
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    docker_compose["docker-compose : module"]:::atlasJob
    config["config : module"]:::atlasJob
```

## Component Details
- **docker-compose** (`bitwarden-lite/docker-compose.yml`): module
- **config** (`bitwarden-lite/hbs/config.yaml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (76.75/100)
- **Technical Debt Score**: 23.25
- **Estimated Remediation Effort**: 14.81h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 90.00 | 0.15 | dependencies=0 (no manifests parsed) |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `C` | 79.00 | 0.15 | workflows=5, operational_antipatterns=4, parallel_branches=False |
| Security | `F` | 52.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=4 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_bitwarden_lite["bitwarden-lite"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_bitwarden_lite_Dockerfile["bitwarden-lite/Dockerfile"]:::atlasWorkflow
        art_bitwarden_lite_docker_compose_yml["bitwarden-lite/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_auto_label_pr_sdlc_yml_label["auto-label-pr-sdlc.yml#label"]:::atlasJob
        job_build_bitwarden_lite_yml_build_docker["build-bitwarden-lite.yml#build-docker"]:::atlasJob
        job_build_bitwarden_lite_yml_setup["build-bitwarden-lite.yml#setup"]:::atlasJob
        job_cleanup_container_images_yml_cleanup_images["cleanup-container-images.yml#cleanup-images"]:::atlasJob
        job_enforce_pr_labels_sdlc_yml_enforce_label["enforce-pr-labels-sdlc.yml#enforce-label"]:::atlasJob
        job_review_code_yml_review["review-code.yml#review"]:::atlasJob
    end
    mod_bitwarden_lite -->|BUILT_BY| job_auto_label_pr_sdlc_yml_label
    mod_bitwarden_lite -->|BUILT_BY| job_build_bitwarden_lite_yml_setup
    mod_bitwarden_lite -->|BUILT_BY| job_cleanup_container_images_yml_cleanup_images
    mod_bitwarden_lite -->|BUILT_BY| job_enforce_pr_labels_sdlc_yml_enforce_label
    mod_bitwarden_lite -->|BUILT_BY| job_review_code_yml_review
    mod_bitwarden_lite -->|PACKAGED_BY| art_bitwarden_lite_Dockerfile
    mod_bitwarden_lite -->|PACKAGED_BY| art_bitwarden_lite_docker_compose_yml
    art_bitwarden_lite_Dockerfile -->|BUILT_BY| job_build_bitwarden_lite_yml_build_docker
```

- `bitwarden-lite` (code_module) --[BUILT_BY]--> `auto-label-pr-sdlc.yml#label` (ci_job)
- `bitwarden-lite` (code_module) --[BUILT_BY]--> `build-bitwarden-lite.yml#setup` (ci_job)
- `bitwarden-lite` (code_module) --[BUILT_BY]--> `cleanup-container-images.yml#cleanup-images` (ci_job)
- `bitwarden-lite` (code_module) --[BUILT_BY]--> `enforce-pr-labels-sdlc.yml#enforce-label` (ci_job)
- `bitwarden-lite` (code_module) --[BUILT_BY]--> `review-code.yml#review` (ci_job)
- `bitwarden-lite` (code_module) --[PACKAGED_BY]--> `bitwarden-lite/Dockerfile` (container)
- `bitwarden-lite` (code_module) --[PACKAGED_BY]--> `bitwarden-lite/docker-compose.yml` (container)
- `bitwarden-lite/Dockerfile` (container) --[BUILT_BY]--> `build-bitwarden-lite.yml#build-docker` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — bitwarden/self-host
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["bitwarden/self-host (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Label_PR["Label PR (1 jobs)"]
      direction TB
      wf_0_Label_PR(["Trigger: Label PR"]):::atlasWorkflow
      job_0_label["label"]:::atlasJob
      wf_0_Label_PR --> job_0_label
    end
    pipeline_root --> wf_0_Label_PR
    subgraph sg_wf_3_SDLC___Enforce_PR_labels["SDLC / Enforce PR labels (1 jobs)"]
      direction TB
      wf_3_SDLC___Enforce_PR_labels(["Trigger: SDLC / Enforce PR labels"]):::atlasWorkflow
      job_3_enforce_label["enforce-label"]:::atlasJob
      wf_3_SDLC___Enforce_PR_labels --> job_3_enforce_label
    end
    pipeline_root --> wf_3_SDLC___Enforce_PR_labels
    subgraph sg_wf_4_Code_Review["Code Review (1 jobs)"]
      direction TB
      wf_4_Code_Review(["Trigger: Code Review"]):::atlasWorkflow
      job_4_review["review"]:::atlasJob
      wf_4_Code_Review --> job_4_review
    end
    pipeline_root --> wf_4_Code_Review
  end
  subgraph sg_grp_1_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_2_Cleanup_Container_Images["Cleanup Container Images (1 jobs)"]
      direction TB
      wf_2_Cleanup_Container_Images(["Trigger: Cleanup Container Images"]):::atlasWorkflow
      job_2_cleanup_images["cleanup-images"]:::atlasJob
      wf_2_Cleanup_Container_Images --> job_2_cleanup_images
    end
    pipeline_root --> wf_2_Cleanup_Container_Images
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Build_Bitwarden_lite["Build Bitwarden lite (2 jobs)"]
      direction TB
      wf_1_Build_Bitwarden_lite(["Trigger: Build Bitwarden lite"]):::atlasWorkflow
      job_1_setup["setup"]:::atlasJob
      job_1_build_docker["build-docker"]:::atlasJob
      wf_1_Build_Bitwarden_lite --> job_1_setup
      job_1_setup --> job_1_build_docker
    end
    pipeline_root --> wf_1_Build_Bitwarden_lite
  end
```
