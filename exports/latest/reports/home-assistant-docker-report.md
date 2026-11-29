---
title: Architecture — home-assistant/docker
description: Arc42 and Pipeline report for home-assistant/docker
---

# Repository Architecture Analysis: home-assistant/docker

## Metadata
- **SHA**: `30a208f71595c3e39d224f0ece075fd709987237`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 0
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 0
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Unknown
- **import_edges**: 0 entry(ies)
- **loc**: 0
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 0

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (65.15/100)
- **Technical Debt Score**: 34.85
- **Estimated Remediation Effort**: 33.21h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=3, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 46.00 | 0.15 | workflows=5, operational_antipatterns=10, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=11 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=False |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 3 | **Vulnerabilities**: 0 | **Secrets**: 0

### Inventory Sample
- `Brotli` `1.2.1` (PyPI, `requirements.txt`)
- `mysqlclient` `2.3.2` (PyPI, `requirements.txt`)
- `psycopg2` `2.9.13` (PyPI, `requirements.txt`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__devcontainer[".devcontainer"]:::atlasCategory
        mod_7d51e710_4cd9_45b0_a62f_c3dea358b6f2["7d51e710-4cd9-45b0-a62f-c3dea358b6f2"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__devcontainer_Dockerfile[".devcontainer/Dockerfile"]:::atlasWorkflow
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    mod__devcontainer -->|PACKAGED_BY| art__devcontainer_Dockerfile
    mod_7d51e710_4cd9_45b0_a62f_c3dea358b6f2 -->|PACKAGED_BY| art_Dockerfile
```

- `.devcontainer` (code_module) --[PACKAGED_BY]--> `.devcontainer/Dockerfile` (container)
- `7d51e710-4cd9-45b0-a62f-c3dea358b6f2` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — home-assistant/docker
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["home-assistant/docker (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_2_hadolint["hadolint (1 jobs)"]
      direction TB
      wf_2_hadolint(["Trigger: hadolint"]):::atlasWorkflow
      job_2_golangci["golangci"]:::atlasJob
      wf_2_hadolint --> job_2_golangci
    end
    pipeline_root --> wf_2_hadolint
    subgraph sg_wf_4_Shellcheck["Shellcheck (1 jobs)"]
      direction TB
      wf_4_Shellcheck(["Trigger: Shellcheck"]):::atlasWorkflow
      job_4_shellcheck["shellcheck"]:::atlasJob
      wf_4_Shellcheck --> job_4_shellcheck
    end
    pipeline_root --> wf_4_Shellcheck
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_1_Build_base_images["Build base images (3 jobs)"]
      direction TB
      wf_1_Build_base_images(["Trigger: Build base images"]):::atlasWorkflow
      job_1_init["init"]:::atlasJob
      job_1_build["build"]:::atlasJob
      job_1_manifest["manifest"]:::atlasJob
      wf_1_Build_base_images --> job_1_init
      job_1_init --> job_1_build
      job_1_init --> job_1_manifest
      job_1_build --> job_1_manifest
    end
    pipeline_root --> wf_1_Build_base_images
    subgraph sg_wf_3_Release_Drafter["Release Drafter (1 jobs)"]
      direction TB
      wf_3_Release_Drafter(["Trigger: Release Drafter"]):::atlasWorkflow
      job_3_update_release_draft["update_release_draft"]:::atlasJob
      wf_3_Release_Drafter --> job_3_update_release_draft
    end
    pipeline_root --> wf_3_Release_Drafter
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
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
