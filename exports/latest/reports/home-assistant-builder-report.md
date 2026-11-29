---
title: Architecture — home-assistant/builder
description: Arc42 and Pipeline report for home-assistant/builder
---

# Repository Architecture Analysis: home-assistant/builder

## Metadata
- **SHA**: `594133230c4f996d378a8e84a25e882d5d0cb81a`
- **Primary Ecosystem**: Container / Helm / IaC

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 1
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Container
- **import_edges**: 0 entry(ies)
- **loc**: 14
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 14
- **test_file_count**: 2

# Architecture: home-assistant/builder

## Context
- **Repository**: `home-assistant/builder`
- **SHA**: `594133230c4f996d378a8e84a25e882d5d0cb81a`
- **Ecosystem**: Container / Helm / IaC
- **Framework**: Container

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — home-assistant/builder
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    config["config : module"]:::atlasJob
```

## Component Details
- **config** (`.github/tests/app/config.yaml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (62.00/100)
- **Technical Debt Score**: 38.00
- **Estimated Remediation Effort**: 35.50h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 90.00 | 0.15 | dependencies=0 (no manifests parsed) |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 20.00 | 0.15 | workflows=4, operational_antipatterns=12, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=10 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__github_tests_app[".github/tests/app"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__github_tests_app_Dockerfile[".github/tests/app/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_actions_lock_yml_verify["actions-lock.yml#verify"]:::atlasJob
        job_release_drafter_yml_update_release_draft["release-drafter.yml#update_release_draft"]:::atlasJob
        job_test_actions_yml_app["test-actions.yml#app"]:::atlasJob
        job_test_actions_yml_check_publish["test-actions.yml#check_publish"]:::atlasJob
        job_test_actions_yml_skip_existing["test-actions.yml#skip_existing"]:::atlasJob
        job_test_build_app_yml_build["test-build-app.yml#build"]:::atlasJob
        job_test_build_app_yml_manifest["test-build-app.yml#manifest"]:::atlasJob
        job_test_build_app_yml_prepare["test-build-app.yml#prepare"]:::atlasJob
    end
    mod__github_tests_app -->|BUILT_BY| job_actions_lock_yml_verify
    mod__github_tests_app -->|BUILT_BY| job_test_actions_yml_app
    mod__github_tests_app -->|BUILT_BY| job_test_actions_yml_skip_existing
    mod__github_tests_app -->|BUILT_BY| job_test_build_app_yml_build
    mod__github_tests_app -->|BUILT_BY| job_test_build_app_yml_prepare
    mod__github_tests_app -->|DEPLOYED_BY| job_release_drafter_yml_update_release_draft
    mod__github_tests_app -->|DEPLOYED_BY| job_test_actions_yml_check_publish
    mod__github_tests_app -->|DEPLOYED_BY| job_test_build_app_yml_manifest
    mod__github_tests_app -->|PACKAGED_BY| art__github_tests_app_Dockerfile
    art__github_tests_app_Dockerfile -->|BUILT_BY| job_test_actions_yml_skip_existing
    art__github_tests_app_Dockerfile -->|DEPLOYED_BY| job_release_drafter_yml_update_release_draft
    art__github_tests_app_Dockerfile -->|DEPLOYED_BY| job_test_actions_yml_check_publish
    art__github_tests_app_Dockerfile -->|DEPLOYED_BY| job_test_build_app_yml_manifest
```

- `.github/tests/app` (code_module) --[BUILT_BY]--> `actions-lock.yml#verify` (ci_job)
- `.github/tests/app` (code_module) --[BUILT_BY]--> `test-actions.yml#app` (ci_job)
- `.github/tests/app` (code_module) --[BUILT_BY]--> `test-actions.yml#skip_existing` (ci_job)
- `.github/tests/app` (code_module) --[BUILT_BY]--> `test-build-app.yml#build` (ci_job)
- `.github/tests/app` (code_module) --[BUILT_BY]--> `test-build-app.yml#prepare` (ci_job)
- `.github/tests/app` (code_module) --[DEPLOYED_BY]--> `release-drafter.yml#update_release_draft` (ci_job)
- `.github/tests/app` (code_module) --[DEPLOYED_BY]--> `test-actions.yml#check_publish` (ci_job)
- `.github/tests/app` (code_module) --[DEPLOYED_BY]--> `test-build-app.yml#manifest` (ci_job)
- `.github/tests/app` (code_module) --[PACKAGED_BY]--> `.github/tests/app/Dockerfile` (container)
- `.github/tests/app/Dockerfile` (container) --[BUILT_BY]--> `test-actions.yml#skip_existing` (ci_job)
- `.github/tests/app/Dockerfile` (container) --[DEPLOYED_BY]--> `release-drafter.yml#update_release_draft` (ci_job)
- `.github/tests/app/Dockerfile` (container) --[DEPLOYED_BY]--> `test-actions.yml#check_publish` (ci_job)
- `.github/tests/app/Dockerfile` (container) --[DEPLOYED_BY]--> `test-build-app.yml#manifest` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — home-assistant/builder
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["home-assistant/builder (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (1 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_3_Build_test_app["Build test app (3 jobs)"]
      direction TB
      wf_3_Build_test_app(["Trigger: Build test app"]):::atlasWorkflow
      job_3_prepare["prepare"]:::atlasJob
      job_3_build["build"]:::atlasJob
      job_3_manifest["manifest"]:::atlasJob
      wf_3_Build_test_app --> job_3_prepare
      job_3_prepare --> job_3_build
      job_3_prepare --> job_3_manifest
      job_3_build --> job_3_manifest
    end
    pipeline_root --> wf_3_Build_test_app
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_1_Release_Drafter["Release Drafter (1 jobs)"]
      direction TB
      wf_1_Release_Drafter(["Trigger: Release Drafter"]):::atlasWorkflow
      job_1_update_release_draft["update_release_draft"]:::atlasJob
      wf_1_Release_Drafter --> job_1_update_release_draft
    end
    pipeline_root --> wf_1_Release_Drafter
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_2_Test_actions["Test actions (3 jobs)"]
      direction TB
      wf_2_Test_actions(["Trigger: Test actions"]):::atlasWorkflow
      job_2_check_publish["check_publish"]:::atlasJob
      job_2_app["app"]:::atlasJob
      job_2_skip_existing["skip_existing"]:::atlasJob
      wf_2_Test_actions --> job_2_check_publish
      job_2_check_publish --> job_2_app
      job_2_check_publish --> job_2_skip_existing
      job_2_app --> job_2_skip_existing
    end
    pipeline_root --> wf_2_Test_actions
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_0_Verify_actions_lockfile["Verify actions lockfile (1 jobs)"]
      direction TB
      wf_0_Verify_actions_lockfile(["Trigger: Verify actions lockfile"]):::atlasWorkflow
      job_0_verify["verify"]:::atlasJob
      wf_0_Verify_actions_lockfile --> job_0_verify
    end
    pipeline_root --> wf_0_Verify_actions_lockfile
  end
```
