---
title: Architecture — grafana/beyla
description: Arc42 and Pipeline report for grafana/beyla
---

# Repository Architecture Analysis: grafana/beyla

## Metadata
- **SHA**: `7a8fa41f300408067a6a3f361febf28fedfbf8e0`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 1.0
- **component_count**: 283
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.13
- **file_complexities**: 2 entry(ies)
- **files_analyzed**: 289
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 6 entry(ies)
- **loc**: 44351
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 1
- **sloc**: 37136
- **test_file_count**: 231

# Architecture: grafana/beyla

## Context
- **Repository**: `grafana/beyla`
- **SHA**: `7a8fa41f300408067a6a3f361febf28fedfbf8e0`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — grafana/beyla
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["grafana/beyla (283 components)"]):::atlasRoot
    subgraph sg_dir_0_pkg["pkg (167)"]
      direction TB
      dir_0_pkg["pkg (167)"]:::atlasCategory
      sub_0_0_internal["internal (59)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_0_internal
      sub_0_1_export["export (36)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_1_export
      sub_0_2_webhook["webhook (32)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_2_webhook
      sub_0_more["+7 more submodules (40)"]:::atlasMore
      dir_0_pkg --> sub_0_more
    end
    repo_root --> dir_0_pkg
    subgraph sg_dir_1_internal["internal (35)"]
      direction TB
      dir_1_internal["internal (35)"]:::atlasCategory
      sub_1_0_test["test (33)"]:::atlasWorkflow
      dir_1_internal --> sub_1_0_test
      sub_1_1_testgenerated["testgenerated (1)"]:::atlasWorkflow
      dir_1_internal --> sub_1_1_testgenerated
      sub_1_2_tools["tools (1)"]:::atlasWorkflow
      dir_1_internal --> sub_1_2_tools
    end
    repo_root --> dir_1_internal
    subgraph sg_dir_2_sdk["sdk (35)"]
      direction TB
      dir_2_sdk["sdk (35)"]:::atlasCategory
      sub_2_0_packaging_installer_internal["packaging/installer/internal (34)"]:::atlasWorkflow
      dir_2_sdk --> sub_2_0_packaging_installer_internal
      sub_2_1_packaging_installer["packaging/installer (1)"]:::atlasWorkflow
      dir_2_sdk --> sub_2_1_packaging_installer
    end
    repo_root --> dir_2_sdk
    subgraph sg_dir_3_charts["charts (21)"]
      direction TB
      dir_3_charts["charts (21)"]:::atlasCategory
      sub_3_0_beyla_templates["beyla/templates (11)"]:::atlasWorkflow
      dir_3_charts --> sub_3_0_beyla_templates
      sub_3_1_beyla_tests["beyla/tests (8)"]:::atlasWorkflow
      dir_3_charts --> sub_3_1_beyla_tests
      sub_3_2_beyla["beyla (2)"]:::atlasWorkflow
      dir_3_charts --> sub_3_2_beyla
    end
    repo_root --> dir_3_charts
    subgraph sg_dir_4_cmd["cmd (14)"]
      direction TB
      dir_4_cmd["cmd (14)"]:::atlasCategory
      sub_4_0_beyla["beyla (8)"]:::atlasWorkflow
      dir_4_cmd --> sub_4_0_beyla
      sub_4_1_k8s_cache["k8s-cache (4)"]:::atlasWorkflow
      dir_4_cmd --> sub_4_1_k8s_cache
      sub_4_2_beyla_schema["beyla-schema (2)"]:::atlasWorkflow
      dir_4_cmd --> sub_4_2_beyla_schema
    end
    repo_root --> dir_4_cmd
    dir_other_modules["+2 more modules (11)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 283 across 7 module group(s):

- **Module `pkg`** (167 components — module: 167)
- **Module `internal`** (35 components — module: 29, API_ROUTE: 6)
- **Module `sdk`** (35 components — module: 35)
- **Module `charts`** (21 components — module: 21)
- **Module `cmd`** (14 components — module: 14)
- **Module `examples`** (9 components — module: 8, MODULE: 1)
- **Module `scripts`** (2 components — module: 2)

- **Chart** (`charts/beyla/Chart.yaml`): module
- **adminlink_test** (`sdk/packaging/installer/internal/installer/adminlink_test.go`): module
- **amd** (`pkg/internal/infraolly/gpu/amd.go`): module
- **application_metrics** (`pkg/internal/pipe/application_metrics.go`): module
- **application_metrics_test** (`pkg/internal/pipe/application_metrics_test.go`): module
- **appolly** (`pkg/internal/appolly/appolly.go`): module
- **appolly_test** (`pkg/internal/appolly/appolly_test.go`): module
- **archive** (`sdk/packaging/installer/internal/installer/archive.go`): module
- **archive_test** (`sdk/packaging/installer/internal/installer/archive_test.go`): module
- **atomic** (`sdk/packaging/installer/internal/installer/atomic.go`): module
- **attr_defaults_test** (`pkg/export/extraattributes/attr_defaults_test.go`): module
- **attr_defs** (`pkg/export/extraattributes/attr_defs.go`): module
- **attrs** (`pkg/export/extraattributes/names/attrs.go`): module
- **beyla** (`pkg/components/beyla.go`): module
- **beyla-config** (`examples/greeting-apps/configs/beyla-config.yml`): module
- **beyla_helpers** (`internal/test/beyla_extensions/beyla_helpers.go`): module
- **beyla_test** (`pkg/components/beyla_test.go`): module
- **beyla_test_linux** (`pkg/components/beyla_test_linux.go`): module
- **build** (`internal/test/tools/docker/build.go`): module
- **buildinfo** (`pkg/buildinfo/buildinfo.go`): module
- **cache-deployment** (`charts/beyla/templates/cache-deployment.yaml`): module
- **cache-deployment** (`charts/beyla/tests/unit/cache-deployment.yaml`): module
- **cache-service** (`charts/beyla/templates/cache-service.yaml`): module
- **channels** (`pkg/internal/testutil/channels.go`): module
- **cluster-role** (`charts/beyla/templates/cluster-role.yaml`): module
- **cluster-role-binding** (`charts/beyla/templates/cluster-role-binding.yaml`): module
- **cmd** (`pkg/internal/helpers/cmd.go`): module
- **cmd_test** (`pkg/internal/helpers/cmd_test.go`): module
- **collect** (`pkg/internal/infraolly/process/collect.go`): module
- **collector** (`pkg/internal/infraolly/gpu/collector.go`): module
- **collector** (`pkg/test/collector/collector.go`): module
- **command** (`sdk/packaging/installer/internal/installer/command.go`): module
- **command_test** (`sdk/packaging/installer/internal/installer/command_test.go`): module
- **common** (`pkg/export/otel/common.go`): module
- **common_test** (`pkg/export/otel/common_test.go`): module
- **compose** (`internal/test/tools/docker/compose.go`): module
- **config** (`cmd/k8s-cache/cfg/config.go`): module
- **config** (`internal/test/integration/config.go`): module
- **config** (`pkg/beyla/config.go`): module
- **config** (`pkg/config/config.go`): module
- **config_files** (`pkg/beyla/config_files.go`): module
- **config_files_test** (`pkg/beyla/config_files_test.go`): module
- **config_genai** (`pkg/beyla/config_genai.go`): module
- **config_genai_test** (`pkg/beyla/config_genai_test.go`): module
- **config_gpu_test** (`pkg/beyla/config_gpu_test.go`): module
- **config_instrument_all_local_test** (`pkg/beyla/config_instrument_all_local_test.go`): module
- **config_obi** (`pkg/beyla/config_obi.go`): module
- **config_obi_test** (`pkg/beyla/config_obi_test.go`): module
- **config_refresh** (`pkg/beyla/config_refresh.go`): module
- **config_refresh_test** (`pkg/beyla/config_refresh_test.go`): module
- **config_reload_beyla_test** (`internal/test/beyla_extensions/config_reload_beyla_test.go`): module
- **config_service_identity** (`pkg/beyla/config_service_identity.go`): module
- **config_service_identity_test** (`pkg/beyla/config_service_identity_test.go`): module
- **config_survey_test** (`pkg/beyla/config_survey_test.go`): module
- **config_test** (`cmd/k8s-cache/cfg/config_test.go`): module
- **config_test** (`pkg/beyla/config_test.go`): module
- **config_v1_features_test** (`pkg/beyla/config_v1_features_test.go`): module
- **config_v2_load_test** (`pkg/beyla/config_v2_load_test.go`): module
- **configbridge** (`scripts/obi-configbridge/configbridge.go`): module
- **configmap** (`charts/beyla/templates/configmap.yaml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.42/100)
- **Technical Debt Score**: 39.58
- **Estimated Remediation Effort**: 93.42h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 99.81 | 0.20 | avg_cc=1.00, max_cc=1, duplication=0.13%, dead_code=0 |
| Dependency Health | `A` | 99.70 | 0.15 | dependencies=665, outdated=0, vulnerable=4, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=36, operational_antipatterns=58, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=14, secrets=2, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 665 | **Vulnerabilities**: 14 | **Secrets**: 2

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2qf-rxjj-qqgw`** `semver` `5.7.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `7.2.3` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh99-v99m-4gvg`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q2hr-2g5m-vwhr`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qhr7-859c-m2p7`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `5.7.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rgw5-rvv9-x895`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v6h2-p8h4-qcjw`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `sdk/packaging/installer/internal/installer/provisioning_test.go:14` (`secretLine      = "GCLO***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `vendor/github.com/AzureAD/microsoft-authentication-library-for-go/apps/internal/oauth/ops/authority/authorizetype_string.go:24` (`const _AuthorizeType_name = "ATUn***REDACTED***"`)

### Inventory Sample
- `annotated-doc` `0.0.7` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `annotated-types` `0.8.0` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `anyio` `4.16.0` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `certifi` `2026.10.19` (PyPI, `sdk/components/python/requirements.extra.txt`)
- `certifi` `2026.11.20` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `charset-normalizer` `3.5.3` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `click` `8.5.1` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `codespell` `2.4.3` (PyPI, `vendor/go.opentelemetry.io/otel/requirements.txt`)
- `fastapi` `0.168.1` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `h11` `0.16.0` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `idna` `3.15` (PyPI, `sdk/components/python/requirements.extra.txt`)
- `idna` `3.22` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `opentelemetry-api` `1.46.1` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `pydantic` `2.14.4` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `pydantic-core` `2.50.5` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `requests` `2.33.0` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `requests` `2.33.0` (PyPI, `sdk/components/python/requirements.extra.txt`)
- `starlette` `1.10.0` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `typing-extensions` `4.16.0` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `typing-inspection` `0.4.5` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `urllib3` `2.8.0` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `uvicorn` `0.57.0` (PyPI, `internal/test/integration/components/openai/requirements.txt`)
- `opentelemetry-auto-instrumentation` `*` (gem, `sdk/components/ruby/Gemfile`)
- `github.com/aws/aws-sdk-go-v2` `1.49.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.7` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/route53` `1.73.3` (golang, `go.mod`)
- `github.com/caarlos0/env/v11` `11.4.2` (golang, `go.mod`)
- `github.com/cilium/ebpf` `0.22.0` (golang, `go.mod`)
- `github.com/ebitengine/purego` `0.11.3` (golang, `go.mod`)
- `github.com/goccy/go-json` `0.12.0` (golang, `go.mod`)
- ... (+635 more dependencies)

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
        mod_bb640779_19a9_4658_90b3_97a5782a080c["bb640779-19a9-4658-90b3-97a5782a080c"]:::atlasCategory
        mod_charts_beyla["charts/beyla"]:::atlasCategory
        mod_examples_greeting_apps["examples/greeting-apps"]:::atlasCategory
        mod_examples_quickstart_nodejs["examples/quickstart/nodejs"]:::atlasCategory
        mod_internal_test_beyla_extensions_components_beyla["internal/test/beyla_extensions/components/beyla"]:::atlasCategory
        mod_internal_test_beyla_extensions_components_beyla_k8s_cache["internal/test/beyla_extensions/components/beyla-k8s-cache"]:::atlasCategory
        mod_internal_test_beyla_extensions_components_mongo["internal/test/beyla_extensions/components/mongo"]:::atlasCategory
        mod_internal_test_integration_components_beyla["internal/test/integration/components/beyla"]:::atlasCategory
        mod_internal_test_integration_components_local_process["internal/test/integration/components/local-process"]:::atlasCategory
        mod_internal_test_integration_components_openai["internal/test/integration/components/openai"]:::atlasCategory
        mod_internal_test_integration_components_openai_mock_server["internal/test/integration/components/openai/mock-server"]:::atlasCategory
        mod_internal_test_integration_components_survey["internal/test/integration/components/survey"]:::atlasCategory
        mod_internal_tools["internal/tools"]:::atlasCategory
        mod_scripts_obi_configbridge["scripts/obi-configbridge"]:::atlasCategory
        mod_sdk_components_nodejs["sdk/components/nodejs"]:::atlasCategory
        mod_sdk_components_python["sdk/components/python"]:::atlasCategory
        mod_sdk_components_ruby["sdk/components/ruby"]:::atlasCategory
        mod_sdk_packaging_docker["sdk/packaging/docker"]:::atlasCategory
        mod_sdk_packaging_installer["sdk/packaging/installer"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_____matrix_file___["${{ matrix.file }}"]:::atlasWorkflow
        art__devcontainer_Dockerfile[".devcontainer/Dockerfile"]:::atlasWorkflow
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_examples_greeting_apps_docker_compose_yaml["examples/greeting-apps/docker-compose.yaml"]:::atlasWorkflow
        art_examples_k8s_unprivileged_yaml["examples/k8s/unprivileged.yaml"]:::atlasWorkflow
        art_internal_test_beyla_extensions_components_beyla_k8s_cache_Dockerfile["internal/test/beyla_extensions/components/beyla-k8s-cache/Dockerfile"]:::atlasWorkflow
        art_internal_test_beyla_extensions_components_beyla_Dockerfile["internal/test/beyla_extensions/components/beyla/Dockerfile"]:::atlasWorkflow
        art_internal_test_beyla_extensions_components_mongo_Dockerfile["internal/test/beyla_extensions/components/mongo/Dockerfile"]:::atlasWorkflow
        art_internal_test_beyla_extensions_docker_compose_client_promscrape_yml["internal/test/beyla_extensions/docker-compose-client-promscrape.yml"]:::atlasWorkflow
        art_internal_test_beyla_extensions_docker_compose_config_reload_instrument_all_local_yml["internal/test/beyla_extensions/docker-compose-config-reload-instrument-all-local.yml"]:::atlasWorkflow
        art_internal_test_beyla_extensions_docker_compose_python_sql_yml["internal/test/beyla_extensions/docker-compose-python-sql.yml"]:::atlasWorkflow
        art_internal_test_beyla_extensions_k8s_manifests_06_beyla_all_processes_yml["internal/test/beyla_extensions/k8s/manifests/06-beyla-all-processes.yml"]:::atlasWorkflow
        art_internal_test_beyla_extensions_k8s_manifests_06_beyla_daemonset_topology_extern_yml["internal/test/beyla_extensions/k8s/manifests/06-beyla-daemonset-topology-extern.yml"]:::atlasWorkflow
        art_internal_test_integration_components_beyla_Dockerfile["internal/test/integration/components/beyla/Dockerfile"]:::atlasWorkflow
        art_internal_test_integration_components_local_process_Dockerfile["internal/test/integration/components/local-process/Dockerfile"]:::atlasWorkflow
        art_internal_test_integration_components_openai_Dockerfile["internal/test/integration/components/openai/Dockerfile"]:::atlasWorkflow
        art_internal_test_integration_components_openai_mock_server_Dockerfile["internal/test/integration/components/openai/mock-server/Dockerfile"]:::atlasWorkflow
        art_internal_test_integration_components_survey_Dockerfile["internal/test/integration/components/survey/Dockerfile"]:::atlasWorkflow
        art_internal_test_integration_compose_docker_compose_instrument_all_local_yml["internal/test/integration/compose/docker-compose-instrument-all-local.yml"]:::atlasWorkflow
        art_internal_test_integration_compose_docker_compose_multiple_configs_yml["internal/test/integration/compose/docker-compose-multiple-configs.yml"]:::atlasWorkflow
        art_internal_test_integration_compose_docker_compose_process_yml["internal/test/integration/compose/docker-compose-process.yml"]:::atlasWorkflow
        art_internal_test_integration_compose_docker_compose_sigil_yml["internal/test/integration/compose/docker-compose-sigil.yml"]:::atlasWorkflow
        art_internal_test_integration_compose_docker_compose_survey_options_yml["internal/test/integration/compose/docker-compose-survey-options.yml"]:::atlasWorkflow
        art_internal_test_integration_compose_docker_compose_webhook_yml["internal/test/integration/compose/docker-compose-webhook.yml"]:::atlasWorkflow
        art_sdk_components_nodejs_Dockerfile["sdk/components/nodejs/Dockerfile"]:::atlasWorkflow
        art_sdk_components_python_Dockerfile["sdk/components/python/Dockerfile"]:::atlasWorkflow
        art_sdk_components_ruby_Dockerfile["sdk/components/ruby/Dockerfile"]:::atlasWorkflow
        art_sdk_packaging_docker_Dockerfile["sdk/packaging/docker/Dockerfile"]:::atlasWorkflow
        art_sdk_packaging_installer_Dockerfile["sdk/packaging/installer/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_alloy_beyla_image_yml_build["build-alloy-beyla-image.yml#build"]:::atlasJob
        job_devcontainer_smoke_yml_smoke["devcontainer-smoke.yml#smoke"]:::atlasJob
        job_grot_handoff_approval_test_yml_approval["grot-handoff-approval-test.yml#approval"]:::atlasJob
        job_helm_chart_bump_yml_bump_chart["helm-chart-bump.yml#bump-chart"]:::atlasJob
        job_helm_test_yml_lint_helm_chart["helm-test.yml#lint-helm-chart"]:::atlasJob
        job_helm_test_yml_run_integration_tests["helm-test.yml#run-integration-tests"]:::atlasJob
        job_helm_test_yml_run_pod_label_upgrade_test["helm-test.yml#run-pod-label-upgrade-test"]:::atlasJob
        job_promote_patch_to_stable_yml_promote["promote-patch-to-stable.yml#promote"]:::atlasJob
        job_publish_gar_main_yml_build["publish_gar_main.yml#build"]:::atlasJob
        job_publish_gar_pre_release_yml_build["publish_gar_pre_release.yml#build"]:::atlasJob
        job_publish_gar_release_yml_build["publish_gar_release.yml#build"]:::atlasJob
        job_publish_inject_sdk_image_yml_build["publish_inject_sdk_image.yml#build"]:::atlasJob
        job_pull_request_beyla_integration_tests_yml_test["pull_request_beyla_integration_tests.yml#test"]:::atlasJob
        job_pull_request_integration_tests_yml_test["pull_request_integration_tests.yml#test"]:::atlasJob
        job_pull_request_test_docker_build_yml_build["pull_request_test_docker_build.yml#build"]:::atlasJob
        job_workflow_integration_tests_vm_yml_prep["workflow_integration_tests_vm.yml#prep"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_azure["azure"]:::atlasTarget
        env_grot_handoff_test["grot-handoff-test"]:::atlasTarget
        env_kubernetes["kubernetes"]:::atlasTarget
    end
    job_grot_handoff_approval_test_yml_approval -->|DEPLOYS_TO| env_grot_handoff_test
    job_helm_chart_bump_yml_bump_chart -->|DEPLOYS_TO| env_kubernetes
    job_helm_test_yml_lint_helm_chart -->|DEPLOYS_TO| env_kubernetes
    job_helm_test_yml_run_integration_tests -->|DEPLOYS_TO| env_azure
    job_helm_test_yml_run_pod_label_upgrade_test -->|DEPLOYS_TO| env_azure
    job_promote_patch_to_stable_yml_promote -->|DEPLOYS_TO| env_kubernetes
    mod__devcontainer -->|BUILT_BY| job_devcontainer_smoke_yml_smoke
    mod__devcontainer -->|PACKAGED_BY| art__devcontainer_Dockerfile
    mod_bb640779_19a9_4658_90b3_97a5782a080c -->|BUILT_BY| job_build_alloy_beyla_image_yml_build
    mod_bb640779_19a9_4658_90b3_97a5782a080c -->|BUILT_BY| job_publish_gar_main_yml_build
    mod_bb640779_19a9_4658_90b3_97a5782a080c -->|BUILT_BY| job_publish_gar_pre_release_yml_build
    mod_bb640779_19a9_4658_90b3_97a5782a080c -->|BUILT_BY| job_publish_gar_release_yml_build
    mod_bb640779_19a9_4658_90b3_97a5782a080c -->|BUILT_BY| job_pull_request_beyla_integration_tests_yml_test
    mod_bb640779_19a9_4658_90b3_97a5782a080c -->|BUILT_BY| job_pull_request_integration_tests_yml_test
    mod_bb640779_19a9_4658_90b3_97a5782a080c -->|BUILT_BY| job_pull_request_test_docker_build_yml_build
    mod_bb640779_19a9_4658_90b3_97a5782a080c -->|PACKAGED_BY| art_____matrix_file___
    mod_bb640779_19a9_4658_90b3_97a5782a080c -->|PACKAGED_BY| art_Dockerfile
    mod_charts_beyla -->|BUILT_BY| job_helm_chart_bump_yml_bump_chart
    mod_charts_beyla -->|DEPLOYED_BY| job_helm_test_yml_run_pod_label_upgrade_test
    mod_charts_beyla -->|PACKAGED_BY| art_Dockerfile
    mod_charts_beyla -->|PACKAGED_BY| art_examples_greeting_apps_docker_compose_yaml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_beyla_k8s_cache_Dockerfile
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_beyla_Dockerfile
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_client_promscrape_yml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_python_sql_yml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_integration_components_beyla_Dockerfile
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_instrument_all_local_yml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_multiple_configs_yml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_process_yml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_sigil_yml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_survey_options_yml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_webhook_yml
    mod_charts_beyla -->|PACKAGED_BY| art_sdk_components_nodejs_Dockerfile
    mod_charts_beyla -->|PACKAGED_BY| art_sdk_components_python_Dockerfile
    mod_charts_beyla -->|PACKAGED_BY| art_sdk_components_ruby_Dockerfile
    mod_charts_beyla -->|PACKAGED_BY| art_sdk_packaging_docker_Dockerfile
    mod_charts_beyla -->|PACKAGED_BY| art_sdk_packaging_installer_Dockerfile
    mod_charts_beyla -->|PACKAGED_BY| art_examples_k8s_unprivileged_yaml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_all_processes_yml
    mod_charts_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_daemonset_topology_extern_yml
    mod_examples_greeting_apps -->|PACKAGED_BY| art_examples_greeting_apps_docker_compose_yaml
    mod_examples_quickstart_nodejs -->|PACKAGED_BY| art_sdk_components_nodejs_Dockerfile
    mod_examples_quickstart_nodejs -->|PACKAGED_BY| art_sdk_packaging_installer_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|BUILT_BY| job_pull_request_integration_tests_yml_test
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_examples_greeting_apps_docker_compose_yaml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_beyla_k8s_cache_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_beyla_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_client_promscrape_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_config_reload_instrument_all_local_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_python_sql_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_integration_components_beyla_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_instrument_all_local_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_multiple_configs_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_process_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_sigil_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_survey_options_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_webhook_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_sdk_components_nodejs_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_sdk_components_python_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_sdk_components_ruby_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_sdk_packaging_docker_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_sdk_packaging_installer_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_examples_k8s_unprivileged_yaml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_all_processes_yml
    mod_internal_test_beyla_extensions_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_daemonset_topology_extern_yml
    mod_internal_test_beyla_extensions_components_beyla_k8s_cache -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_beyla_k8s_cache_Dockerfile
    mod_internal_test_beyla_extensions_components_beyla_k8s_cache -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_client_promscrape_yml
    mod_internal_test_beyla_extensions_components_beyla_k8s_cache -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_config_reload_instrument_all_local_yml
    mod_internal_test_beyla_extensions_components_beyla_k8s_cache -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_python_sql_yml
    mod_internal_test_beyla_extensions_components_mongo -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_mongo_Dockerfile
    mod_internal_test_beyla_extensions_components_mongo -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_client_promscrape_yml
    mod_internal_test_beyla_extensions_components_mongo -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_config_reload_instrument_all_local_yml
    mod_internal_test_beyla_extensions_components_mongo -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_python_sql_yml
    mod_internal_test_integration_components_beyla -->|BUILT_BY| job_pull_request_beyla_integration_tests_yml_test
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_Dockerfile
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_examples_greeting_apps_docker_compose_yaml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_beyla_k8s_cache_Dockerfile
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_beyla_Dockerfile
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_client_promscrape_yml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_python_sql_yml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_integration_components_beyla_Dockerfile
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_instrument_all_local_yml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_multiple_configs_yml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_process_yml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_sigil_yml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_survey_options_yml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_webhook_yml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_sdk_components_nodejs_Dockerfile
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_sdk_components_python_Dockerfile
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_sdk_components_ruby_Dockerfile
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_sdk_packaging_docker_Dockerfile
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_sdk_packaging_installer_Dockerfile
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_examples_k8s_unprivileged_yaml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_all_processes_yml
    mod_internal_test_integration_components_beyla -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_daemonset_topology_extern_yml
    mod_internal_test_integration_components_local_process -->|PACKAGED_BY| art_internal_test_integration_components_local_process_Dockerfile
    mod_internal_test_integration_components_local_process -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_instrument_all_local_yml
    mod_internal_test_integration_components_openai -->|PACKAGED_BY| art_internal_test_integration_components_openai_Dockerfile
    mod_internal_test_integration_components_openai -->|PACKAGED_BY| art_internal_test_integration_components_openai_mock_server_Dockerfile
    mod_internal_test_integration_components_openai -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_sigil_yml
    mod_internal_test_integration_components_openai_mock_server -->|PACKAGED_BY| art_internal_test_integration_components_openai_mock_server_Dockerfile
    mod_internal_test_integration_components_openai_mock_server -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_sigil_yml
    mod_internal_test_integration_components_survey -->|PACKAGED_BY| art_internal_test_integration_components_survey_Dockerfile
    mod_internal_test_integration_components_survey -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_survey_options_yml
    mod_internal_tools -->|PACKAGED_BY| art_Dockerfile
    mod_scripts_obi_configbridge -->|PACKAGED_BY| art_Dockerfile
    mod_sdk_components_nodejs -->|PACKAGED_BY| art_sdk_components_nodejs_Dockerfile
    mod_sdk_components_nodejs -->|PACKAGED_BY| art_sdk_packaging_installer_Dockerfile
    mod_sdk_components_python -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_python_sql_yml
    mod_sdk_components_python -->|PACKAGED_BY| art_internal_test_integration_components_local_process_Dockerfile
    mod_sdk_components_python -->|PACKAGED_BY| art_internal_test_integration_components_openai_Dockerfile
    mod_sdk_components_python -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_instrument_all_local_yml
    mod_sdk_components_python -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_multiple_configs_yml
    mod_sdk_components_python -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_process_yml
    mod_sdk_components_python -->|PACKAGED_BY| art_sdk_components_python_Dockerfile
    mod_sdk_components_python -->|PACKAGED_BY| art_sdk_packaging_docker_Dockerfile
    mod_sdk_components_python -->|PACKAGED_BY| art_sdk_packaging_installer_Dockerfile
    mod_sdk_components_ruby -->|PACKAGED_BY| art_sdk_components_ruby_Dockerfile
    mod_sdk_components_ruby -->|PACKAGED_BY| art_sdk_packaging_docker_Dockerfile
    mod_sdk_components_ruby -->|PACKAGED_BY| art_sdk_packaging_installer_Dockerfile
    mod_sdk_packaging_docker -->|BUILT_BY| job_publish_inject_sdk_image_yml_build
    mod_sdk_packaging_docker -->|PACKAGED_BY| art__devcontainer_Dockerfile
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_beyla_k8s_cache_Dockerfile
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_beyla_extensions_components_beyla_Dockerfile
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_client_promscrape_yml
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_beyla_extensions_docker_compose_python_sql_yml
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_integration_components_beyla_Dockerfile
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_instrument_all_local_yml
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_multiple_configs_yml
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_process_yml
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_sigil_yml
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_survey_options_yml
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_internal_test_integration_compose_docker_compose_webhook_yml
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_sdk_components_nodejs_Dockerfile
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_sdk_components_python_Dockerfile
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_sdk_components_ruby_Dockerfile
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_sdk_packaging_docker_Dockerfile
    mod_sdk_packaging_docker -->|PACKAGED_BY| art_sdk_packaging_installer_Dockerfile
    mod_sdk_packaging_installer -->|PACKAGED_BY| art_sdk_packaging_installer_Dockerfile
    art__devcontainer_Dockerfile -->|BUILT_BY| job_devcontainer_smoke_yml_smoke
    art_Dockerfile -->|BUILT_BY| job_build_alloy_beyla_image_yml_build
    art_Dockerfile -->|BUILT_BY| job_devcontainer_smoke_yml_smoke
    art_Dockerfile -->|BUILT_BY| job_publish_gar_main_yml_build
    art_Dockerfile -->|BUILT_BY| job_publish_gar_pre_release_yml_build
    art_Dockerfile -->|BUILT_BY| job_publish_gar_release_yml_build
    art_Dockerfile -->|BUILT_BY| job_pull_request_beyla_integration_tests_yml_test
    art_Dockerfile -->|BUILT_BY| job_pull_request_integration_tests_yml_test
    art_Dockerfile -->|BUILT_BY| job_pull_request_test_docker_build_yml_build
    art_Dockerfile -->|BUILT_BY| job_workflow_integration_tests_vm_yml_prep
    art_internal_test_beyla_extensions_components_beyla_Dockerfile -->|BUILT_BY| job_pull_request_integration_tests_yml_test
    art_internal_test_beyla_extensions_components_beyla_Dockerfile -->|PACKAGED_BY| art_examples_k8s_unprivileged_yaml
    art_internal_test_beyla_extensions_components_beyla_Dockerfile -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_all_processes_yml
    art_internal_test_beyla_extensions_components_beyla_Dockerfile -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_daemonset_topology_extern_yml
    art_internal_test_beyla_extensions_docker_compose_client_promscrape_yml -->|BUILT_BY| job_pull_request_integration_tests_yml_test
    art_internal_test_beyla_extensions_docker_compose_config_reload_instrument_all_local_yml -->|BUILT_BY| job_pull_request_integration_tests_yml_test
    art_internal_test_beyla_extensions_docker_compose_python_sql_yml -->|BUILT_BY| job_pull_request_integration_tests_yml_test
    art_internal_test_integration_components_beyla_Dockerfile -->|BUILT_BY| job_pull_request_beyla_integration_tests_yml_test
    art_internal_test_integration_components_beyla_Dockerfile -->|PACKAGED_BY| art_examples_k8s_unprivileged_yaml
    art_internal_test_integration_components_beyla_Dockerfile -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_all_processes_yml
    art_internal_test_integration_components_beyla_Dockerfile -->|PACKAGED_BY| art_internal_test_beyla_extensions_k8s_manifests_06_beyla_daemonset_topology_extern_yml
    art_sdk_packaging_docker_Dockerfile -->|BUILT_BY| job_publish_inject_sdk_image_yml_build
```

- `grot-handoff-approval-test.yml#approval` (ci_job) --[DEPLOYS_TO]--> `grot-handoff-test` (environment)
- `helm-chart-bump.yml#bump-chart` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `helm-test.yml#lint-helm-chart` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `helm-test.yml#run-integration-tests` (ci_job) --[DEPLOYS_TO]--> `azure` (environment)
- `helm-test.yml#run-pod-label-upgrade-test` (ci_job) --[DEPLOYS_TO]--> `azure` (environment)
- `promote-patch-to-stable.yml#promote` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `.devcontainer` (code_module) --[BUILT_BY]--> `devcontainer-smoke.yml#smoke` (ci_job)
- `.devcontainer` (code_module) --[PACKAGED_BY]--> `.devcontainer/Dockerfile` (container)
- `bb640779-19a9-4658-90b3-97a5782a080c` (code_module) --[BUILT_BY]--> `build-alloy-beyla-image.yml#build` (ci_job)
- `bb640779-19a9-4658-90b3-97a5782a080c` (code_module) --[BUILT_BY]--> `publish_gar_main.yml#build` (ci_job)
- `bb640779-19a9-4658-90b3-97a5782a080c` (code_module) --[BUILT_BY]--> `publish_gar_pre_release.yml#build` (ci_job)
- `bb640779-19a9-4658-90b3-97a5782a080c` (code_module) --[BUILT_BY]--> `publish_gar_release.yml#build` (ci_job)
- `bb640779-19a9-4658-90b3-97a5782a080c` (code_module) --[BUILT_BY]--> `pull_request_beyla_integration_tests.yml#test` (ci_job)
- `bb640779-19a9-4658-90b3-97a5782a080c` (code_module) --[BUILT_BY]--> `pull_request_integration_tests.yml#test` (ci_job)
- `bb640779-19a9-4658-90b3-97a5782a080c` (code_module) --[BUILT_BY]--> `pull_request_test_docker_build.yml#build` (ci_job)
- `bb640779-19a9-4658-90b3-97a5782a080c` (code_module) --[PACKAGED_BY]--> `${{ matrix.file }}` (container)
- `bb640779-19a9-4658-90b3-97a5782a080c` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `charts/beyla` (code_module) --[BUILT_BY]--> `helm-chart-bump.yml#bump-chart` (ci_job)
- `charts/beyla` (code_module) --[DEPLOYED_BY]--> `helm-test.yml#run-pod-label-upgrade-test` (ci_job)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `examples/greeting-apps/docker-compose.yaml` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/beyla_extensions/components/beyla-k8s-cache/Dockerfile` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/beyla_extensions/components/beyla/Dockerfile` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/beyla_extensions/docker-compose-client-promscrape.yml` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/beyla_extensions/docker-compose-python-sql.yml` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/integration/components/beyla/Dockerfile` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/integration/compose/docker-compose-instrument-all-local.yml` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/integration/compose/docker-compose-multiple-configs.yml` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/integration/compose/docker-compose-process.yml` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/integration/compose/docker-compose-sigil.yml` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/integration/compose/docker-compose-survey-options.yml` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/integration/compose/docker-compose-webhook.yml` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `sdk/components/nodejs/Dockerfile` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `sdk/components/python/Dockerfile` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `sdk/components/ruby/Dockerfile` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `sdk/packaging/docker/Dockerfile` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `sdk/packaging/installer/Dockerfile` (container)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `examples/k8s/unprivileged.yaml` (iac)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/beyla_extensions/k8s/manifests/06-beyla-all-processes.yml` (iac)
- `charts/beyla` (code_module) --[PACKAGED_BY]--> `internal/test/beyla_extensions/k8s/manifests/06-beyla-daemonset-topology-extern.yml` (iac)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — grafana/beyla
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["grafana/beyla (36 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (16 workflows · 58 jobs)"]
    direction TB
    subgraph sg_wf_1_Fix_OBI_submodule_CI["Fix OBI submodule CI (5 jobs)"]
      direction TB
      wf_1_Fix_OBI_submodule_CI(["Trigger: Fix OBI submodule CI"]):::atlasWorkflow
      job_1_wait_for_ci["wait-for-ci"]:::atlasJob
      job_1_triage["triage"]:::atlasJob
      job_1_plan["plan"]:::atlasJob
      wf_1_Fix_OBI_submodule_CI --> job_1_wait_for_ci
      job_1_wait_for_ci --> job_1_triage
      job_1_triage --> job_1_plan
    end
    pipeline_root --> wf_1_Fix_OBI_submodule_CI
    subgraph sg_wf_17_Pull_request_checks["Pull request checks (7 jobs)"]
      direction TB
      wf_17_Pull_request_checks(["Trigger: Pull request checks"]):::atlasWorkflow
      job_17_vendor_obi_macos["vendor-obi-macos"]:::atlasJob
      job_17_release_reconciliation_tests["release-reconciliation-tests"]:::atlasJob
      job_17_generate["generate"]:::atlasJob
      wf_17_Pull_request_checks --> job_17_vendor_obi_macos
      wf_17_Pull_request_checks --> job_17_release_reconciliation_tests
      wf_17_Pull_request_checks --> job_17_generate
    end
    pipeline_root --> wf_17_Pull_request_checks
    subgraph sg_wf_23_PR_OATS_test["PR OATS test (6 jobs)"]
      direction TB
      wf_23_PR_OATS_test(["Trigger: PR OATS test"]):::atlasWorkflow
      job_23_scope["scope"]:::atlasJob
      job_23_build_java_agent["build-java-agent"]:::atlasJob
      job_23_test_matrix["test-matrix"]:::atlasJob
      wf_23_PR_OATS_test --> job_23_scope
      job_23_scope --> job_23_build_java_agent
      job_23_scope --> job_23_test_matrix
    end
    pipeline_root --> wf_23_PR_OATS_test
    subgraph sg_wf_35_Pull_request_integration_tests_on_VM["Pull request integration tests on VM (6 jobs)"]
      direction TB
      wf_35_Pull_request_integration_tests_on_VM(["Trigger: Pull request integration tests on VM"]):::atlasWorkflow
      job_35_scope["scope"]:::atlasJob
      job_35_build_java_agent["build-java-agent"]:::atlasJob
      job_35_vm_test_matrix["vm-test-matrix"]:::atlasJob
      wf_35_Pull_request_integration_tests_on_VM --> job_35_scope
      job_35_scope --> job_35_build_java_agent
      job_35_scope --> job_35_vm_test_matrix
    end
    pipeline_root --> wf_35_Pull_request_integration_tests_on_VM
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (14 workflows · 24 jobs)"]
    direction TB
    subgraph sg_wf_12_Promote_patch_to_stable_release["Promote patch to stable release (4 jobs)"]
      direction TB
      wf_12_Promote_patch_to_stable_release(["Trigger: Promote patch to stable release"]):::atlasWorkflow
      job_12_validate["validate"]:::atlasJob
      job_12_promote["promote"]:::atlasJob
      job_12_bump_helm_chart["bump-helm-chart"]:::atlasJob
      wf_12_Promote_patch_to_stable_release --> job_12_validate
      job_12_validate --> job_12_promote
      job_12_validate --> job_12_bump_helm_chart
      job_12_promote --> job_12_bump_helm_chart
    end
    pipeline_root --> wf_12_Promote_patch_to_stable_release
    subgraph sg_wf_16_Publish_inject_sdk_image["Publish inject-sdk-image (3 jobs)"]
      direction TB
      wf_16_Publish_inject_sdk_image(["Trigger: Publish inject-sdk-image"]):::atlasWorkflow
      job_16_resolve_version["resolve-version"]:::atlasJob
      wf_16_Publish_inject_sdk_image --> job_16_resolve_version
    end
    pipeline_root --> wf_16_Publish_inject_sdk_image
    wf_27_Release_binaries["Release binaries (4 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_27_Release_binaries
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (6 workflows · 14 jobs)"]
    direction TB
    wf_3_Build_alloy_beyla_image["Build alloy-beyla image (2 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_3_Build_alloy_beyla_image
    wf_11_Helm_Test["Helm Test (6 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_11_Helm_Test
    wf_34_Documentation_CI["Documentation CI (3 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_34_Documentation_CI
  end
  wf_more["+26 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
