---
title: Architecture — home-assistant/operating-system
description: Arc42 and Pipeline report for home-assistant/operating-system
---

# Repository Architecture Analysis: home-assistant/operating-system

## Metadata
- **SHA**: `a43060f01944c2ffe3086c29e3535c30fc70bbd8`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 6.42
- **avg_cyclomatic_complexity**: 4.52
- **component_count**: 0
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 55.08
- **file_complexities**: 8 entry(ies)
- **files_analyzed**: 8
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 65 entry(ies)
- **loc**: 8098
- **max_cognitive_complexity**: 89
- **max_cyclomatic_complexity**: 45
- **sloc**: 5120
- **test_file_count**: 12

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (39.09/100)
- **Technical Debt Score**: 60.91
- **Estimated Remediation Effort**: 79.99h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 41.92 | 0.20 | avg_cc=4.52, max_cc=45, duplication=55.08%, dead_code=1 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=3, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `F` | 47.74 | 0.15 | avg_cognitive=6.42, max_cognitive=89, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `F` | 2.00 | 0.15 | workflows=11, operational_antipatterns=18, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=0, secrets=1, pipeline_security_findings=21 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (55.08) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (89.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (45.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 3 | **Vulnerabilities**: 0 | **Secrets**: 1

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `.github/workflows/build.yaml:330` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `labgrid` `26.1` (PyPI, `tests/requirements.txt`)
- `pytest-dependency` `0.6.1` (PyPI, `tests/requirements.txt`)
- `pytest-timeout` `2.4.0` (PyPI, `tests/requirements.txt`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_8921a89e_740a_4a40_94a2_fd89a97578a7["8921a89e-740a-4a40-94a2-fd89a97578a7"]:::atlasCategory
        mod_tests["tests"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_artifacts_index_yaml_build_index["artifacts-index.yaml#build-index"]:::atlasJob
        job_build_yaml_build["build.yaml#build"]:::atlasJob
        job_build_yaml_bump_version["build.yaml#bump_version"]:::atlasJob
        job_build_yaml_prepare["build.yaml#prepare"]:::atlasJob
        job_build_yaml_sign["build.yaml#sign"]:::atlasJob
        job_pr_checks_yml_linters["pr-checks.yml#linters"]:::atlasJob
        job_test_yaml_test["test.yaml#test"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_____needs_prepare_outputs_channel___["${{ needs.prepare.outputs.channel }}"]:::atlasTarget
        env_aws["aws"]:::atlasTarget
    end
    job_artifacts_index_yaml_build_index -->|DEPLOYS_TO| env_aws
    job_build_yaml_build -->|DEPLOYS_TO| env_aws
    job_build_yaml_bump_version -->|DEPLOYS_TO| env_____needs_prepare_outputs_channel___
    job_build_yaml_sign -->|DEPLOYS_TO| env_aws
    mod_8921a89e_740a_4a40_94a2_fd89a97578a7 -->|BUILT_BY| job_build_yaml_prepare
    mod_8921a89e_740a_4a40_94a2_fd89a97578a7 -->|BUILT_BY| job_pr_checks_yml_linters
    mod_8921a89e_740a_4a40_94a2_fd89a97578a7 -->|PACKAGED_BY| art_Dockerfile
    mod_tests -->|BUILT_BY| job_test_yaml_test
    art_Dockerfile -->|BUILT_BY| job_build_yaml_prepare
    art_Dockerfile -->|BUILT_BY| job_pr_checks_yml_linters
```

- `artifacts-index.yaml#build-index` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `build.yaml#build` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `build.yaml#bump_version` (ci_job) --[DEPLOYS_TO]--> `${{ needs.prepare.outputs.channel }}` (environment)
- `build.yaml#sign` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `8921a89e-740a-4a40-94a2-fd89a97578a7` (code_module) --[BUILT_BY]--> `build.yaml#prepare` (ci_job)
- `8921a89e-740a-4a40-94a2-fd89a97578a7` (code_module) --[BUILT_BY]--> `pr-checks.yml#linters` (ci_job)
- `8921a89e-740a-4a40-94a2-fd89a97578a7` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `tests` (code_module) --[BUILT_BY]--> `test.yaml#test` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `build.yaml#prepare` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `pr-checks.yml#linters` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — home-assistant/operating-system
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["home-assistant/operating-system (11 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_2_OS_build__PR_["OS build (PR) (1 jobs)"]
      direction TB
      wf_2_OS_build__PR_(["Trigger: OS build (PR)"]):::atlasWorkflow
      job_2_build["build"]:::atlasJob
      wf_2_OS_build__PR_ --> job_2_build
    end
    pipeline_root --> wf_2_OS_build__PR_
    subgraph sg_wf_6_PR_checks["PR checks (1 jobs)"]
      direction TB
      wf_6_PR_checks(["Trigger: PR checks"]):::atlasWorkflow
      job_6_linters["linters"]:::atlasJob
      wf_6_PR_checks --> job_6_linters
    end
    pipeline_root --> wf_6_PR_checks
    subgraph sg_wf_9_OS_test__PR_["OS test (PR) (2 jobs)"]
      direction TB
      wf_9_OS_test__PR_(["Trigger: OS test (PR)"]):::atlasWorkflow
      job_9_version["version"]:::atlasJob
      job_9_test["test"]:::atlasJob
      wf_9_OS_test__PR_ --> job_9_version
      job_9_version --> job_9_test
    end
    pipeline_root --> wf_9_OS_test__PR_
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_5_Lock["Lock (1 jobs)"]
      direction TB
      wf_5_Lock(["Trigger: Lock"]):::atlasWorkflow
      job_5_lock["lock"]:::atlasJob
      wf_5_Lock --> job_5_lock
    end
    pipeline_root --> wf_5_Lock
    subgraph sg_wf_8_Stale["Stale (1 jobs)"]
      direction TB
      wf_8_Stale(["Trigger: Stale"]):::atlasWorkflow
      job_8_stale["stale"]:::atlasJob
      wf_8_Stale --> job_8_stale
    end
    pipeline_root --> wf_8_Stale
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (2 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_3_OS_build["OS build (6 jobs)"]
      direction TB
      wf_3_OS_build(["Trigger: OS build"]):::atlasWorkflow
      job_3_prepare["prepare"]:::atlasJob
      job_3_build["build"]:::atlasJob
      job_3_test["test"]:::atlasJob
      wf_3_OS_build --> job_3_prepare
      job_3_prepare --> job_3_build
      job_3_build --> job_3_test
      job_3_prepare --> job_3_test
    end
    pipeline_root --> wf_3_OS_build
    subgraph sg_wf_7_Release_Drafter["Release Drafter (1 jobs)"]
      direction TB
      wf_7_Release_Drafter(["Trigger: Release Drafter"]):::atlasWorkflow
      job_7_update_release_draft["update_release_draft"]:::atlasJob
      wf_7_Release_Drafter --> job_7_update_release_draft
    end
    pipeline_root --> wf_7_Release_Drafter
  end
  subgraph sg_grp_3_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Update_artifacts_index["Update artifacts index (1 jobs)"]
      direction TB
      wf_1_Update_artifacts_index(["Trigger: Update artifacts index"]):::atlasWorkflow
      job_1_build_index["build-index"]:::atlasJob
      wf_1_Update_artifacts_index --> job_1_build_index
    end
    pipeline_root --> wf_1_Update_artifacts_index
    subgraph sg_wf_10_Test_HAOS_image["Test HAOS image (1 jobs)"]
      direction TB
      wf_10_Test_HAOS_image(["Trigger: Test HAOS image"]):::atlasWorkflow
      job_10_test["test"]:::atlasJob
      wf_10_Test_HAOS_image --> job_10_test
    end
    pipeline_root --> wf_10_Test_HAOS_image
  end
  subgraph sg_grp_4_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_Label_Actions["Label Actions (1 jobs)"]
      direction TB
      wf_4_Label_Actions(["Trigger: Label Actions"]):::atlasWorkflow
      job_4_action["action"]:::atlasJob
      wf_4_Label_Actions --> job_4_action
    end
    pipeline_root --> wf_4_Label_Actions
  end
  wf_more["+1 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
