---
title: Architecture — appwrite/mcp
description: Arc42 and Pipeline report for appwrite/mcp
---

# Repository Architecture Analysis: appwrite/mcp

## Metadata
- **SHA**: `36768c941f66b379af5d4b3a2421e896c3df18ab`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.16
- **avg_cyclomatic_complexity**: 2.63
- **component_count**: 17
- **dead_code_count**: 5
- **dead_code_symbols**: 5 entry(ies)
- **duplication_pct**: 72.05
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 95
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 33408
- **max_cognitive_complexity**: 136
- **max_cyclomatic_complexity**: 100
- **sloc**: 28238
- **test_file_count**: 53

# Architecture: appwrite/mcp

## Context
- **Repository**: `appwrite/mcp`
- **SHA**: `36768c941f66b379af5d4b3a2421e896c3df18ab`
- **Ecosystem**: Python
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — appwrite/mcp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    Service["Service : SERVICE"]:::atlasJob
    ToolManager["ToolManager : SERVICE"]:::atlasJob
    Provider["Provider : DATA_ACCESS_LAYER"]:::atlasJob
    Payload["Payload : DATA_ACCESS_LAYER"]:::atlasJob
    FunctionsService["FunctionsService : SERVICE"]:::atlasJob
    FailingSdkService["FailingSdkService : SERVICE"]:::atlasJob
    SuccessfulSdkService["SuccessfulSdkService : SERVICE"]:::atlasJob
    FailingService["FailingService : SERVICE"]:::atlasJob
    SuccessfulService["SuccessfulService : SERVICE"]:::atlasJob
    FirstService["FirstService : SERVICE"]:::atlasJob
    SecondService["SecondService : SERVICE"]:::atlasJob
    AvatarService["AvatarService : SERVICE"]:::atlasJob
    StorageService["StorageService : SERVICE"]:::atlasJob
    UsersService["UsersService : SERVICE"]:::atlasJob
    ExampleService["ExampleService : SERVICE"]:::atlasJob
    BinaryService["BinaryService : SERVICE"]:::atlasJob
    QueryService["QueryService : SERVICE"]:::atlasJob
    repo_root(["appwrite/mcp"]):::atlasRoot
    repo_root --> Payload
    repo_root --> Provider
    AvatarService --> ToolManager
    BinaryService --> Service
    ExampleService --> Service
    FailingSdkService --> ToolManager
    FailingService --> ToolManager
    FirstService --> ToolManager
    FunctionsService --> ToolManager
    QueryService --> Service
    SecondService --> ToolManager
    StorageService --> ToolManager
    SuccessfulSdkService --> ToolManager
    SuccessfulService --> ToolManager
    ToolManager --> Service
    UsersService --> ToolManager
```

## Component Details
- **Service** (`src/mcp_server_appwrite/service.py`): SERVICE
- **ToolManager** (`src/mcp_server_appwrite/tool_manager.py`): SERVICE (deps: Service)
- **Provider** (`tests/unit/test_error_classification.py`): DATA_ACCESS_LAYER
- **Payload** (`tests/unit/test_error_monitoring.py`): DATA_ACCESS_LAYER
- **FunctionsService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **FailingSdkService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **SuccessfulSdkService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **FailingService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **SuccessfulService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **FirstService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **SecondService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **AvatarService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **StorageService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **UsersService** (`tests/unit/test_server.py`): SERVICE (deps: ToolManager)
- **ExampleService** (`tests/unit/test_service.py`): SERVICE (deps: Service)
- **BinaryService** (`tests/unit/test_service.py`): SERVICE (deps: Service)
- **QueryService** (`tests/unit/test_service.py`): SERVICE (deps: Service)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (38.06/100)
- **Technical Debt Score**: 61.94
- **Estimated Remediation Effort**: 152.64h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 40.00 | 0.20 | avg_cc=2.63, max_cc=100, duplication=72.05%, dead_code=5 |
| Dependency Health | `A` | 93.42 | 0.15 | dependencies=114, outdated=0, vulnerable=15, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=2.16, max_cognitive=136, fitness_violations=3, oversized_files=13 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=5, operational_antipatterns=21, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=70, secrets=3, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (72.05) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (136.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (100.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 114 | **Vulnerabilities**: 70 | **Secrets**: 3

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2c2j-9gv5-cj73`** `starlette` `0.40.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2gx3-rcp4-g85q`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-42vr-xj54-vc7v`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-537c-gmf6-5ccf`** `cryptography` `44.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5p39-cfhj-2xmp`** `anyio` `4.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6q48-6c7w-9gw2`** `certifi` `2025.1.31` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-752w-5fwx-jx9f`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-79v4-65xg-pq4g`** `cryptography` `44.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7f5h-v6xp-fcq8`** `starlette` `0.40.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-82r6-8w77-94w6`** `anyio` `4.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-82w8-qh3p-5jfq`** `starlette` `0.40.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-86qp-5c8j-p5mr`** `starlette` `0.40.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-993g-76c3-p5m4`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9v7f-9g4p-ffgj`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-ffc3-869f-jxw9`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fhv5-28vv-h8m8`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g6cj-pr64-35w5`** `cryptography` `44.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g92j-qhmh-64v2`** `sentry-sdk` `2.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hxm8-2xgr-2p9m`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jp82-jpqv-5vv3`** `starlette` `0.40.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jq35-7prp-9v3f`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jwrc-g2q2-pq5p`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jwv3-5hgf-82ww`** `cryptography` `44.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-m959-cc7f-wv43`** `cryptography` `44.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mf5v-w3w3-f6cg`** `opentelemetry-api` `1.28` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mf9w-mj56-hr94`** `python-dotenv` `1.0.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-p4g4-x82p-q773`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pxh4-856f-4h89`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r6ph-v2qm-q3c2`** `cryptography` `44.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-w6j9-cwv2-h6wq`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-w7vc-732c-9m39`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-wqp7-x3pw-xc5r`** `starlette` `0.40.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-x33g-cr3x-6449`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-x746-7m8f-x49c`** `starlette` `0.40.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-xcq7-p3pf-p88h`** `opentelemetry-api` `1.28` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xgmm-8j9v-c9wx`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2025-183`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-120`** `pyjwt` `2.9.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1284`** `cryptography` `44.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-161`** `starlette` `0.40.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `tests/e2e/support.py:2085` (`"password": "$arg***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `tests/unit/fixtures/jwe-v1.json:38` (`"secret": "whse***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `tests/unit/fixtures/jwe-v1.json:47` (`"token": "eyJh***REDACTED***"`)

### Inventory Sample
- `anyio` `4.0.0` (PyPI, `pyproject.toml`)
- `anyio` `4.14.2` (PyPI, `uv.lock`)
- `appwrite-console` `0.20.0` (PyPI, `pyproject.toml`)
- `appwrite-console` `0.20.0` (PyPI, `uv.lock`)
- `argon2-cffi` `23.1.0` (PyPI, `pyproject.toml`)
- `argon2-cffi` `25.1.0` (PyPI, `uv.lock`)
- `bcrypt` `4.1.2` (PyPI, `pyproject.toml`)
- `bcrypt` `5.0.0` (PyPI, `uv.lock`)
- `black` `26.10.1` (PyPI, `pyproject.toml`)
- `black` `26.10.1` (PyPI, `uv.lock`)
- `cryptography` `44.0.0` (PyPI, `pyproject.toml`)
- `cryptography` `50.0.2` (PyPI, `uv.lock`)
- `docstring-parser` `0.16` (PyPI, `pyproject.toml`)
- `docstring-parser` `0.16` (PyPI, `uv.lock`)
- `httpcore` `1.0` (PyPI, `pyproject.toml`)
- `httpcore` `1.0.9` (PyPI, `uv.lock`)
- `httpx` `0.27.0` (PyPI, `pyproject.toml`)
- `httpx` `0.28.1` (PyPI, `uv.lock`)
- `jsonschema` `4.26` (PyPI, `pyproject.toml`)
- `jsonschema` `4.26.0` (PyPI, `uv.lock`)
- `mcp` `2.3` (PyPI, `pyproject.toml`)
- `mcp` `2.3.0` (PyPI, `uv.lock`)
- `mcp-event-subscriptions` `0.1.0a2` (PyPI, `pyproject.toml`)
- `mcp-event-subscriptions` `0.1.0a2` (PyPI, `uv.lock`)
- `numpy` `2.0` (PyPI, `pyproject.toml`)
- `numpy` `2.5.0` (PyPI, `uv.lock`)
- `openai` `1.40` (PyPI, `pyproject.toml`)
- `openai` `2.43.0` (PyPI, `uv.lock`)
- `opentelemetry-api` `1.28` (PyPI, `pyproject.toml`)
- `opentelemetry-api` `1.45.2` (PyPI, `uv.lock`)
- ... (+84 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81["7dd48440-1324-44c8-bfa7-ec1ace9ddf81"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_docker["ci.yml#docker"]:::atlasJob
        job_ci_yml_e2e["ci.yml#e2e"]:::atlasJob
        job_ci_yml_integration["ci.yml#integration"]:::atlasJob
        job_ci_yml_lint["ci.yml#lint"]:::atlasJob
        job_ci_yml_unit["ci.yml#unit"]:::atlasJob
        job_production_yml_build["production.yml#build"]:::atlasJob
        job_production_yml_deploy["production.yml#deploy"]:::atlasJob
        job_publish_yml_publish["publish.yml#publish"]:::atlasJob
        job_publish_yml_publish_mcp_registry["publish.yml#publish-mcp-registry"]:::atlasJob
        job_staging_yml_build["staging.yml#build"]:::atlasJob
        job_staging_yml_deploy["staging.yml#deploy"]:::atlasJob
        job_update_docs_index_yml_update["update-docs-index.yml#update"]:::atlasJob
    end
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|BUILT_BY| job_ci_yml_docker
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|BUILT_BY| job_ci_yml_e2e
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|BUILT_BY| job_ci_yml_integration
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|BUILT_BY| job_ci_yml_lint
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|BUILT_BY| job_ci_yml_unit
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|BUILT_BY| job_production_yml_build
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|BUILT_BY| job_staging_yml_build
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|BUILT_BY| job_update_docs_index_yml_update
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|DEPLOYED_BY| job_production_yml_deploy
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|DEPLOYED_BY| job_publish_yml_publish
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|DEPLOYED_BY| job_publish_yml_publish_mcp_registry
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|DEPLOYED_BY| job_staging_yml_deploy
    mod_7dd48440_1324_44c8_bfa7_ec1ace9ddf81 -->|PACKAGED_BY| art_Dockerfile
    art_Dockerfile -->|BUILT_BY| job_production_yml_build
    art_Dockerfile -->|BUILT_BY| job_staging_yml_build
    art_Dockerfile -->|DEPLOYED_BY| job_production_yml_deploy
    art_Dockerfile -->|DEPLOYED_BY| job_publish_yml_publish
    art_Dockerfile -->|DEPLOYED_BY| job_publish_yml_publish_mcp_registry
    art_Dockerfile -->|DEPLOYED_BY| job_staging_yml_deploy
```

- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[BUILT_BY]--> `ci.yml#docker` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[BUILT_BY]--> `ci.yml#e2e` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[BUILT_BY]--> `ci.yml#integration` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[BUILT_BY]--> `ci.yml#lint` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[BUILT_BY]--> `ci.yml#unit` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[BUILT_BY]--> `production.yml#build` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[BUILT_BY]--> `staging.yml#build` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[BUILT_BY]--> `update-docs-index.yml#update` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[DEPLOYED_BY]--> `production.yml#deploy` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish-mcp-registry` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[DEPLOYED_BY]--> `staging.yml#deploy` (ci_job)
- `7dd48440-1324-44c8-bfa7-ec1ace9ddf81` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `Dockerfile` (container) --[BUILT_BY]--> `production.yml#build` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `staging.yml#build` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `production.yml#deploy` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `publish.yml#publish` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `publish.yml#publish-mcp-registry` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `staging.yml#deploy` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — appwrite/mcp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["appwrite/mcp (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (3 workflows · 6 jobs)"]
    direction TB
    subgraph sg_wf_1_Production_deployment["Production deployment (2 jobs)"]
      direction TB
      wf_1_Production_deployment(["Trigger: Production deployment"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      job_1_deploy["deploy"]:::atlasJob
      wf_1_Production_deployment --> job_1_build
      job_1_build --> job_1_deploy
    end
    pipeline_root --> wf_1_Production_deployment
    subgraph sg_wf_2_Publish["Publish (2 jobs)"]
      direction TB
      wf_2_Publish(["Trigger: Publish"]):::atlasWorkflow
      job_2_publish["publish"]:::atlasJob
      job_2_publish_mcp_registry["publish-mcp-registry"]:::atlasJob
      wf_2_Publish --> job_2_publish
      job_2_publish --> job_2_publish_mcp_registry
    end
    pipeline_root --> wf_2_Publish
    subgraph sg_wf_3_Staging_deployment["Staging deployment (2 jobs)"]
      direction TB
      wf_3_Staging_deployment(["Trigger: Staging deployment"]):::atlasWorkflow
      job_3_build["build"]:::atlasJob
      job_3_deploy["deploy"]:::atlasJob
      wf_3_Staging_deployment --> job_3_build
      job_3_build --> job_3_deploy
    end
    pipeline_root --> wf_3_Staging_deployment
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (1 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_0_CI["CI (5 jobs)"]
      direction TB
      wf_0_CI(["Trigger: CI"]):::atlasWorkflow
      job_0_lint["lint"]:::atlasJob
      job_0_unit["unit"]:::atlasJob
      job_0_e2e["e2e"]:::atlasJob
      wf_0_CI --> job_0_lint
      wf_0_CI --> job_0_unit
      wf_0_CI --> job_0_e2e
    end
    pipeline_root --> wf_0_CI
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_Docs["Docs (1 jobs)"]
      direction TB
      wf_4_Docs(["Trigger: Docs"]):::atlasWorkflow
      job_4_update["update"]:::atlasJob
      wf_4_Docs --> job_4_update
    end
    pipeline_root --> wf_4_Docs
  end
```
