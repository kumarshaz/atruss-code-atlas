---
title: Architecture — mattermost/docker
description: Arc42 and Pipeline report for mattermost/docker
---

# Repository Architecture Analysis: mattermost/docker

## Metadata
- **SHA**: `7ead5a1af03ee3641302386b85faf2c8580b4296`
- **Primary Ecosystem**: Container / Helm / IaC

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 5
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 5
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Docker Compose
- **import_edges**: 0 entry(ies)
- **loc**: 208
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 153

# Architecture: mattermost/docker

## Context
- **Repository**: `mattermost/docker`
- **SHA**: `7ead5a1af03ee3641302386b85faf2c8580b4296`
- **Ecosystem**: Container / Helm / IaC
- **Framework**: Docker Compose

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/docker
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    docker_compose_nginx["docker-compose.nginx : module"]:::atlasJob
    docker_compose_without_nginx["docker-compose.without-nginx : module"]:::atlasJob
    docker_compose["docker-compose : module"]:::atlasJob
    docker_test["docker-test : module"]:::atlasJob
    shellcheck["shellcheck : module"]:::atlasJob
    repo_root(["mattermost/docker"]):::atlasRoot
    repo_root --> docker_compose
    repo_root --> docker_compose_nginx
    repo_root --> docker_compose_without_nginx
    repo_root --> docker_test
    repo_root --> shellcheck
```

## Component Details
- **docker-compose.nginx** (`docker-compose.nginx.yml`): module
- **docker-compose.without-nginx** (`docker-compose.without-nginx.yml`): module
- **docker-compose** (`docker-compose.yml`): module
- **docker-test** (`.github/workflows/docker-test.yml`): module
- **shellcheck** (`.github/workflows/shellcheck.yml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `B` (86.95/100)
- **Technical Debt Score**: 13.05
- **Estimated Remediation Effort**: 8.76h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 90.00 | 0.15 | dependencies=0 (no manifests parsed) |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `B` | 85.00 | 0.15 | workflows=2, operational_antipatterns=4, parallel_branches=False |
| Security | `C` | 76.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=False |

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_3e5c3d1b_9e85_4b78_b94d_ced17df2a378["3e5c3d1b-9e85-4b78-b94d-ced17df2a378"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_docker_compose_nginx_yml["docker-compose.nginx.yml"]:::atlasWorkflow
        art_docker_compose_without_nginx_yml["docker-compose.without-nginx.yml"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_docker_test_yml_test_docker_deployment["docker-test.yml#test-docker-deployment"]:::atlasJob
        job_docker_test_yml_validate_compose_files["docker-test.yml#validate-compose-files"]:::atlasJob
        job_shellcheck_yml_shellcheck["shellcheck.yml#shellcheck"]:::atlasJob
    end
    mod_3e5c3d1b_9e85_4b78_b94d_ced17df2a378 -->|BUILT_BY| job_shellcheck_yml_shellcheck
    mod_3e5c3d1b_9e85_4b78_b94d_ced17df2a378 -->|PACKAGED_BY| art_docker_compose_nginx_yml
    mod_3e5c3d1b_9e85_4b78_b94d_ced17df2a378 -->|PACKAGED_BY| art_docker_compose_without_nginx_yml
    mod_3e5c3d1b_9e85_4b78_b94d_ced17df2a378 -->|PACKAGED_BY| art_docker_compose_yml
    art_docker_compose_nginx_yml -->|BUILT_BY| job_docker_test_yml_validate_compose_files
    art_docker_compose_without_nginx_yml -->|BUILT_BY| job_docker_test_yml_validate_compose_files
    art_docker_compose_without_nginx_yml -->|DEPLOYED_BY| job_docker_test_yml_test_docker_deployment
    art_docker_compose_yml -->|BUILT_BY| job_docker_test_yml_validate_compose_files
    art_docker_compose_yml -->|DEPLOYED_BY| job_docker_test_yml_test_docker_deployment
```

- `3e5c3d1b-9e85-4b78-b94d-ced17df2a378` (code_module) --[BUILT_BY]--> `shellcheck.yml#shellcheck` (ci_job)
- `3e5c3d1b-9e85-4b78-b94d-ced17df2a378` (code_module) --[PACKAGED_BY]--> `docker-compose.nginx.yml` (container)
- `3e5c3d1b-9e85-4b78-b94d-ced17df2a378` (code_module) --[PACKAGED_BY]--> `docker-compose.without-nginx.yml` (container)
- `3e5c3d1b-9e85-4b78-b94d-ced17df2a378` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `docker-compose.nginx.yml` (container) --[BUILT_BY]--> `docker-test.yml#validate-compose-files` (ci_job)
- `docker-compose.without-nginx.yml` (container) --[BUILT_BY]--> `docker-test.yml#validate-compose-files` (ci_job)
- `docker-compose.without-nginx.yml` (container) --[DEPLOYED_BY]--> `docker-test.yml#test-docker-deployment` (ci_job)
- `docker-compose.yml` (container) --[BUILT_BY]--> `docker-test.yml#validate-compose-files` (ci_job)
- `docker-compose.yml` (container) --[DEPLOYED_BY]--> `docker-test.yml#test-docker-deployment` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/docker
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/docker"]):::atlasRoot
  subgraph Docker_Test_0["Docker Test"]
    direction TB
    0_validate_compose_files["validate-compose-files"]:::atlasJob
    0_test_docker_deployment["test-docker-deployment"]:::atlasJob
    0_validate_compose_files --> 0_test_docker_deployment
  end
  pipeline_root --> 0_validate_compose_files
  subgraph ShellCheck_1["ShellCheck"]
    direction TB
    1_shellcheck["shellcheck"]:::atlasJob
  end
  pipeline_root --> 1_shellcheck
```
