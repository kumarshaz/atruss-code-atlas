---
title: Architecture — home-assistant/supervisor
description: Arc42 and Pipeline report for home-assistant/supervisor
---

# Repository Architecture Analysis: home-assistant/supervisor

## Metadata
- **SHA**: `f5fedf8b8d65e64139515f95eb6ba3175082a80a`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.96
- **avg_cyclomatic_complexity**: 1.75
- **component_count**: 27
- **dead_code_count**: 6
- **dead_code_symbols**: 6 entry(ies)
- **duplication_pct**: 89.01
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 623
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Django
- **import_edges**: 100 entry(ies)
- **loc**: 148487
- **max_cognitive_complexity**: 55
- **max_cyclomatic_complexity**: 41
- **sloc**: 119289
- **test_file_count**: 364

# Architecture: home-assistant/supervisor

## Context
- **Repository**: `home-assistant/supervisor`
- **SHA**: `f5fedf8b8d65e64139515f95eb6ba3175082a80a`
- **Ecosystem**: Python
- **Framework**: Django

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — home-assistant/supervisor
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["home-assistant/supervisor (27 components)"]):::atlasRoot
    subgraph sg_dir_0_supervisor["supervisor (17)"]
      direction TB
      dir_0_supervisor["supervisor (17)"]:::atlasCategory
      sub_0_0_host["host (3)"]:::atlasWorkflow
      dir_0_supervisor --> sub_0_0_host
      sub_0_1_services["services (3)"]:::atlasWorkflow
      dir_0_supervisor --> sub_0_1_services
      sub_0_2_dbus["dbus (2)"]:::atlasWorkflow
      dir_0_supervisor --> sub_0_2_dbus
      sub_0_more["+8 more submodules (9)"]:::atlasMore
      dir_0_supervisor --> sub_0_more
    end
    repo_root --> dir_0_supervisor
    subgraph sg_dir_1_tests["tests (10)"]
      direction TB
      dir_1_tests["tests (10)"]:::atlasCategory
      sub_1_0_fixtures["fixtures (6)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_fixtures
      sub_1_1_dbus_service_mocks["dbus_service_mocks (3)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1_dbus_service_mocks
      sub_1_2_dbus["dbus (1)"]:::atlasWorkflow
      dir_1_tests --> sub_1_2_dbus
    end
    repo_root --> dir_1_tests
    sub_0_0_host -.->|"1 dep"| sub_0_1_services
    sub_0_2_dbus -.->|"1 dep"| sub_0_0_host
    sub_0_2_dbus -.->|"1 dep"| sub_1_1_dbus_service_mocks
```

## Component Details
- **CpuArchManager** (`supervisor/arch.py`): SERVICE
- **BackupManager** (`supervisor/backups/manager.py`): SERVICE
- **DBusManager** (`supervisor/dbus/manager.py`): SERVICE (deps: NetworkManager, UDisks2Manager)
- **BoardManager** (`supervisor/dbus/agent/boards/__init__.py`): SERVICE
- **HardwareManager** (`supervisor/hardware/manager.py`): SERVICE
- **FirewallManager** (`supervisor/host/firewall.py`): SERVICE
- **HostManager** (`supervisor/host/manager.py`): SERVICE (deps: FirewallManager, NetworkManager, ServiceManager)
- **NetworkManager** (`supervisor/host/network.py`): SERVICE
- **JobManager** (`supervisor/jobs/__init__.py`): SERVICE
- **PluginManager** (`supervisor/plugins/manager.py`): SERVICE
- **ResolutionManager** (`supervisor/resolution/module.py`): SERVICE
- **EvaluateNetworkManager** (`supervisor/resolution/evaluations/network_manager.py`): SERVICE
- **ServiceManager** (`supervisor/services/__init__.py`): SERVICE (deps: MQTTService, MySQLService)
- **MQTTService** (`supervisor/services/modules/mqtt.py`): SERVICE
- **MySQLService** (`supervisor/services/modules/mysql.py`): SERVICE
- **StoreManager** (`supervisor/store/__init__.py`): SERVICE
- **BlockBusterManager** (`supervisor/utils/blockbuster.py`): SERVICE
- **NoPropertiesService** (`tests/dbus/test_interface.py`): SERVICE
- **DnsManager** (`tests/dbus_service_mocks/network_dns_manager.py`): SERVICE
- **NetworkManager** (`tests/dbus_service_mocks/network_manager.py`): SERVICE
- **UDisks2Manager** (`tests/dbus_service_mocks/udisks2_manager.py`): SERVICE
- **build** (`tests/fixtures/apps/local/example/build.yaml`): module
- **config** (`tests/fixtures/apps/local/example/config.yaml`): module
- **build** (`tests/fixtures/apps/local/example_image/build.yaml`): module
- **config** (`tests/fixtures/apps/local/example_image/config.yaml`): module
- **build** (`tests/fixtures/apps/local/ssh/build.yaml`): module
- **config** (`tests/fixtures/apps/local/ssh/config.yaml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (36.40/100)
- **Technical Debt Score**: 63.60
- **Estimated Remediation Effort**: 126.20h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 38.00 | 0.20 | avg_cc=1.75, max_cc=41, duplication=89.01%, dead_code=6 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=42, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=0.96, max_cognitive=55, fitness_violations=3, oversized_files=19 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=9, operational_antipatterns=29, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=26 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (89.01) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (55.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (41.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 42 | **Vulnerabilities**: 0 | **Secrets**: 0

### Inventory Sample
- `PyYAML` `6.0.5` (PyPI, `requirements.txt`)
- `aiodns` `4.0.4` (PyPI, `requirements.txt`)
- `aiodocker` `0.27.0` (PyPI, `requirements.txt`)
- `aiohttp` `3.14.5` (PyPI, `requirements.txt`)
- `astroid` `4.4.1` (PyPI, `requirements_tests.txt`)
- `atomicwrites-homeassistant` `1.4.1` (PyPI, `requirements.txt`)
- `attrs` `26.1.0` (PyPI, `requirements.txt`)
- `awesomeversion` `25.8.0` (PyPI, `requirements.txt`)
- `blockbuster` `1.5.29` (PyPI, `requirements.txt`)
- `brotli` `1.2.1` (PyPI, `requirements.txt`)
- `ciso8601` `2.4.1` (PyPI, `requirements.txt`)
- `colorlog` `6.12.0` (PyPI, `requirements.txt`)
- `coverage` `7.18.0` (PyPI, `requirements_tests.txt`)
- `cpe` `1.3.1` (PyPI, `requirements.txt`)
- `cryptography` `51.0.1` (PyPI, `requirements.txt`)
- `dbus-fast` `5.2.0` (PyPI, `requirements.txt`)
- `debugpy` `1.8.22` (PyPI, `requirements.txt`)
- `deepmerge` `4.0.1` (PyPI, `requirements.txt`)
- `gitpython` `3.2.1` (PyPI, `requirements.txt`)
- `jinja2` `3.1.6` (PyPI, `requirements.txt`)
- `log-rate-limit` `1.4.2` (PyPI, `requirements.txt`)
- `meteorjson` `3.13.0` (PyPI, `requirements.txt`)
- `mypy` `2.5.0` (PyPI, `requirements_tests.txt`)
- `pre-commit` `4.7.0` (PyPI, `requirements_tests.txt`)
- `pulsectl` `24.12.0` (PyPI, `requirements.txt`)
- `pyjournalexport` `0.1.2` (PyPI, `requirements.txt`)
- `pylint` `4.2.0` (PyPI, `requirements_tests.txt`)
- `pytest` `9.2.0` (PyPI, `requirements_tests.txt`)
- `pytest-aiohttp` `1.1.1` (PyPI, `requirements_tests.txt`)
- `pytest-asyncio` `1.5.0` (PyPI, `requirements_tests.txt`)
- ... (+12 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_6ea5e468_36e1_4b97_9472_06bd99d8eecd["6ea5e468-36e1-4b97-9472-06bd99d8eecd"]:::atlasCategory
        mod_tests_fixtures_apps_local_example["tests/fixtures/apps/local/example"]:::atlasCategory
        mod_tests_fixtures_apps_local_example_image["tests/fixtures/apps/local/example_image"]:::atlasCategory
        mod_tests_fixtures_apps_local_ssh["tests/fixtures/apps/local/ssh"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_tests_fixtures_apps_local_example_Dockerfile_aarch64["tests/fixtures/apps/local/example/Dockerfile.aarch64"]:::atlasWorkflow
        art_tests_fixtures_apps_local_example_image_Dockerfile_aarch64["tests/fixtures/apps/local/example_image/Dockerfile.aarch64"]:::atlasWorkflow
        art_tests_fixtures_apps_local_ssh_Dockerfile_aarch64["tests/fixtures/apps/local/ssh/Dockerfile.aarch64"]:::atlasWorkflow
    end
    mod_6ea5e468_36e1_4b97_9472_06bd99d8eecd -->|PACKAGED_BY| art_Dockerfile
    mod_tests_fixtures_apps_local_example -->|PACKAGED_BY| art_tests_fixtures_apps_local_example_Dockerfile_aarch64
    mod_tests_fixtures_apps_local_example_image -->|PACKAGED_BY| art_tests_fixtures_apps_local_example_image_Dockerfile_aarch64
    mod_tests_fixtures_apps_local_ssh -->|PACKAGED_BY| art_tests_fixtures_apps_local_ssh_Dockerfile_aarch64
```

- `6ea5e468-36e1-4b97-9472-06bd99d8eecd` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `tests/fixtures/apps/local/example` (code_module) --[PACKAGED_BY]--> `tests/fixtures/apps/local/example/Dockerfile.aarch64` (container)
- `tests/fixtures/apps/local/example_image` (code_module) --[PACKAGED_BY]--> `tests/fixtures/apps/local/example_image/Dockerfile.aarch64` (container)
- `tests/fixtures/apps/local/ssh` (code_module) --[PACKAGED_BY]--> `tests/fixtures/apps/local/ssh/Dockerfile.aarch64` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — home-assistant/supervisor
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["home-assistant/supervisor (9 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (3 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_1_Build_supervisor["Build supervisor (5 jobs)"]
      direction TB
      wf_1_Build_supervisor(["Trigger: Build supervisor"]):::atlasWorkflow
      job_1_init["init"]:::atlasJob
      job_1_build["build"]:::atlasJob
      job_1_manifest["manifest"]:::atlasJob
      wf_1_Build_supervisor --> job_1_init
      job_1_init --> job_1_build
      job_1_init --> job_1_manifest
      job_1_build --> job_1_manifest
    end
    pipeline_root --> wf_1_Build_supervisor
    subgraph sg_wf_5_Release_Drafter["Release Drafter (1 jobs)"]
      direction TB
      wf_5_Release_Drafter(["Trigger: Release Drafter"]):::atlasWorkflow
      job_5_update_release_draft["update_release_draft"]:::atlasJob
      wf_5_Release_Drafter --> job_5_update_release_draft
    end
    pipeline_root --> wf_5_Release_Drafter
    subgraph sg_wf_7_Sentry_Release["Sentry Release (1 jobs)"]
      direction TB
      wf_7_Sentry_Release(["Trigger: Sentry Release"]):::atlasWorkflow
      job_7_createSentryRelease["createSentryRelease"]:::atlasJob
      wf_7_Sentry_Release --> job_7_createSentryRelease
    end
    pipeline_root --> wf_7_Sentry_Release
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Verify_actions_lockfile["Verify actions lockfile (1 jobs)"]
      direction TB
      wf_0_Verify_actions_lockfile(["Trigger: Verify actions lockfile"]):::atlasWorkflow
      job_0_verify["verify"]:::atlasJob
      wf_0_Verify_actions_lockfile --> job_0_verify
    end
    pipeline_root --> wf_0_Verify_actions_lockfile
    subgraph sg_wf_4_Lock["Lock (1 jobs)"]
      direction TB
      wf_4_Lock(["Trigger: Lock"]):::atlasWorkflow
      job_4_lock["lock"]:::atlasJob
      wf_4_Lock --> job_4_lock
    end
    pipeline_root --> wf_4_Lock
    subgraph sg_wf_8_Stale["Stale (1 jobs)"]
      direction TB
      wf_8_Stale(["Trigger: Stale"]):::atlasWorkflow
      job_8_stale["stale"]:::atlasJob
      wf_8_Stale --> job_8_stale
    end
    pipeline_root --> wf_8_Stale
  end
  subgraph sg_grp_2_CI___Verification["CI & Verification (2 workflows · 15 jobs)"]
    direction TB
    subgraph sg_wf_2_Check_PR["Check PR (1 jobs)"]
      direction TB
      wf_2_Check_PR(["Trigger: Check PR"]):::atlasWorkflow
      job_2_init["init"]:::atlasJob
      wf_2_Check_PR --> job_2_init
    end
    pipeline_root --> wf_2_Check_PR
    subgraph sg_wf_3_CI["CI (14 jobs)"]
      direction TB
      wf_3_CI(["Trigger: CI"]):::atlasWorkflow
      job_3_prepare["prepare"]:::atlasJob
      job_3_lint_ruff_format["lint-ruff-format"]:::atlasJob
      job_3_lint_ruff["lint-ruff"]:::atlasJob
      wf_3_CI --> job_3_prepare
      job_3_prepare --> job_3_lint_ruff_format
      job_3_prepare --> job_3_lint_ruff
    end
    pipeline_root --> wf_3_CI
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_6_Restrict_task_creation["Restrict task creation (1 jobs)"]
      direction TB
      wf_6_Restrict_task_creation(["Trigger: Restrict task creation"]):::atlasWorkflow
      job_6_check_authorization["check-authorization"]:::atlasJob
      wf_6_Restrict_task_creation --> job_6_check_authorization
    end
    pipeline_root --> wf_6_Restrict_task_creation
  end
```
