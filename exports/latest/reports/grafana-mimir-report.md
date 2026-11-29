---
title: Architecture — grafana/mimir
description: Arc42 and Pipeline report for grafana/mimir
---

# Repository Architecture Analysis: grafana/mimir

## Metadata
- **SHA**: `0a49ba1d84f14b3581a41a9f02260f6df02982ae`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 306
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 1878
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 726785
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 586078
- **test_file_count**: 3221

# Architecture: grafana/mimir

## Context
- **Repository**: `grafana/mimir`
- **SHA**: `0a49ba1d84f14b3581a41a9f02260f6df02982ae`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — grafana/mimir
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["grafana/mimir (306 components)"]):::atlasRoot
    subgraph sg_dir_0_pkg["pkg (183)"]
      direction TB
      dir_0_pkg["pkg (183)"]:::atlasCategory
      sub_0_0_compactor["compactor (55)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_0_compactor
      sub_0_1_alertmanager["alertmanager (45)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_1_alertmanager
      sub_0_2_blockbuilder["blockbuilder (29)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_2_blockbuilder
      sub_0_more["+6 more submodules (54)"]:::atlasMore
      dir_0_pkg --> sub_0_more
    end
    repo_root --> dir_0_pkg
    subgraph sg_dir_1_integration["integration (57)"]
      direction TB
      dir_1_integration["integration (57)"]:::atlasCategory
      sub_1_0__module_root_["(module root) (48)"]:::atlasWorkflow
      dir_1_integration --> sub_1_0__module_root_
      sub_1_1_e2emimir["e2emimir (7)"]:::atlasWorkflow
      dir_1_integration --> sub_1_1_e2emimir
      sub_1_2_ca["ca (1)"]:::atlasWorkflow
      dir_1_integration --> sub_1_2_ca
      sub_1_more["+1 more submodules (1)"]:::atlasMore
      dir_1_integration --> sub_1_more
    end
    repo_root --> dir_1_integration
    subgraph sg_dir_2_development["development (46)"]
      direction TB
      dir_2_development["development (46)"]:::atlasCategory
      sub_2_0_mimir_microservices_mode["mimir-microservices-mode (13)"]:::atlasWorkflow
      dir_2_development --> sub_2_0_mimir_microservices_mode
      sub_2_1_mimir_monolithic_mode["mimir-monolithic-mode (10)"]:::atlasWorkflow
      dir_2_development --> sub_2_1_mimir_monolithic_mode
      sub_2_2_mimir_compartments["mimir-compartments (9)"]:::atlasWorkflow
      dir_2_development --> sub_2_2_mimir_compartments
      sub_2_more["+2 more submodules (14)"]:::atlasMore
      dir_2_development --> sub_2_more
    end
    repo_root --> dir_2_development
    dir_3_cmd["cmd (7)"]:::atlasCategory
    repo_root --> dir_3_cmd
    dir_4_operations["operations (7)"]:::atlasCategory
    repo_root --> dir_4_operations
    dir_other_modules["+1 more modules (6)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 306 across 6 module group(s):

- **Module `pkg`** (183 components — module: 183)
- **Module `integration`** (57 components — module: 57)
- **Module `development`** (46 components — module: 46)
- **Module `cmd`** (7 components — module: 7)
- **Module `operations`** (7 components — module: 7)
- **Module `docs`** (6 components — module: 6)

- **active_tracker** (`pkg/costattribution/active_tracker.go`): module
- **active_tracker_test** (`pkg/costattribution/active_tracker_test.go`): module
- **activity_tracking** (`pkg/api/activity_tracking.go`): module
- **activity_tracking_test** (`pkg/api/activity_tracking_test.go`): module
- **alertmanager** (`development/mimir-microservices-mode/config/alertmanager.yaml`): module
- **alertmanager** (`pkg/alertmanager/alertmanager.go`): module
- **alertmanager-fallback-config** (`development/mimir-compartments/config/alertmanager-fallback-config.yaml`): module
- **alertmanager-fallback-config** (`development/mimir-ingest-storage/config/alertmanager-fallback-config.yaml`): module
- **alertmanager-fallback-config** (`docs/sources/mimir/get-started/play-with-grafana-mimir/config/alertmanager-fallback-config.yaml`): module
- **alertmanager.pb** (`pkg/alertmanager/alertmanagerpb/alertmanager.pb.go`): module
- **alertmanager_client** (`pkg/alertmanager/alertmanager_client.go`): module
- **alertmanager_config** (`pkg/alertmanager/alertmanager_config.go`): module
- **alertmanager_config_test** (`pkg/alertmanager/alertmanager_config_test.go`): module
- **alertmanager_grpc.pb** (`pkg/alertmanager/alertmanagerpb/alertmanager_grpc.pb.go`): module
- **alertmanager_http** (`pkg/alertmanager/alertmanager_http.go`): module
- **alertmanager_http_test** (`pkg/alertmanager/alertmanager_http_test.go`): module
- **alertmanager_metrics** (`pkg/alertmanager/alertmanager_metrics.go`): module
- **alertmanager_metrics_test** (`pkg/alertmanager/alertmanager_metrics_test.go`): module
- **alertmanager_ring** (`pkg/alertmanager/alertmanager_ring.go`): module
- **alertmanager_ring_test** (`pkg/alertmanager/alertmanager_ring_test.go`): module
- **alertmanager_template** (`pkg/alertmanager/alertmanager_template.go`): module
- **alertmanager_template_test** (`pkg/alertmanager/alertmanager_template_test.go`): module
- **alertmanager_test** (`integration/alertmanager_test.go`): module
- **alertmanager_test** (`pkg/alertmanager/alertmanager_test.go`): module
- **alerts.pb** (`pkg/alertmanager/alertspb/alerts.pb.go`): module
- **api** (`pkg/alertmanager/api.go`): module
- **api** (`pkg/api/api.go`): module
- **api_endpoints_test** (`integration/api_endpoints_test.go`): module
- **api_test** (`pkg/alertmanager/api_test.go`): module
- **api_test** (`pkg/api/api_test.go`): module
- **asserts** (`integration/asserts.go`): module
- **asserts_test** (`integration/asserts_test.go`): module
- **backfill_test** (`integration/backfill_test.go`): module
- **backward_compatibility** (`integration/backward_compatibility.go`): module
- **backward_compatibility_test** (`integration/backward_compatibility_test.go`): module
- **batch_caching_meta_fetcher** (`pkg/compactor/batch_caching_meta_fetcher.go`): module
- **batch_caching_meta_fetcher_test** (`pkg/compactor/batch_caching_meta_fetcher_test.go`): module
- **block_upload** (`pkg/compactor/block_upload.go`): module
- **block_upload_test** (`pkg/compactor/block_upload_test.go`): module
- **blockbuilder** (`pkg/blockbuilder/blockbuilder.go`): module
- **blockbuilder_test** (`pkg/blockbuilder/blockbuilder_test.go`): module
- **blocks_cleaner** (`pkg/compactor/blocks_cleaner.go`): module
- **blocks_cleaner_test** (`pkg/compactor/blocks_cleaner_test.go`): module
- **bucket_client** (`pkg/alertmanager/alertstore/bucketclient/bucket_client.go`): module
- **bucket_client_test** (`pkg/alertmanager/alertstore/bucketclient/bucket_client_test.go`): module
- **bucket_compactor** (`pkg/compactor/bucket_compactor.go`): module
- **bucket_compactor_e2e_test** (`pkg/compactor/bucket_compactor_e2e_test.go`): module
- **bucket_compactor_test** (`pkg/compactor/bucket_compactor_test.go`): module
- **ca** (`integration/ca/ca.go`): module
- **certs** (`integration/certs.go`): module
- **client** (`integration/e2emimir/client.go`): module
- **client** (`pkg/blockbuilder/schedulerpb/client.go`): module
- **client** (`pkg/continuoustest/client.go`): module
- **client_test** (`pkg/blockbuilder/schedulerpb/client_test.go`): module
- **client_test** (`pkg/continuoustest/client_test.go`): module
- **common-config** (`operations/compare-helm-with-jsonnet/components/config/common-config.yaml`): module
- **compactor** (`pkg/compactor/compactor.go`): module
- **compactor_compartments_test** (`pkg/compactor/compactor_compartments_test.go`): module
- **compactor_http** (`pkg/compactor/compactor_http.go`): module
- **compactor_ring** (`pkg/compactor/compactor_ring.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.37/100)
- **Technical Debt Score**: 39.63
- **Estimated Remediation Effort**: 67.91h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 99.13 | 0.15 | dependencies=750, outdated=0, vulnerable=13, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=19, operational_antipatterns=48, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=14, secrets=2, pipeline_security_findings=6 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 750 | **Vulnerabilities**: 14 | **Secrets**: 2

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-8rm2-7qqf-34qm`** `github.com/prometheus/prometheus` `1.99.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-hjf4-fphr-2h65`** `go.opentelemetry.io/otel/sdk/log` `0.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7gw-24fr-5p69`** `go.opentelemetry.io/otel/sdk` `1.45.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7gw-24fr-5p69`** `go.opentelemetry.io/otel/sdk/log` `0.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7gw-24fr-5p69`** `go.opentelemetry.io/otel/trace` `1.45.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w34q-cm8f-9c5x`** `go.opentelemetry.io/otel/exporters/otlp/otlplog/otlploggrpc` `0.15.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5264`** `github.com/prometheus/prometheus` `1.99.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GO-2026-6508`** `go.opentelemetry.io/otel/exporters/otlp/otlplog/otlploggrpc` `0.15.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6615`** `go.opentelemetry.io/otel/sdk/log` `0.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6940`** `github.com/gobwas/ws` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6974`** `go.opentelemetry.io/otel/sdk` `1.45.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6974`** `go.opentelemetry.io/otel/sdk/log` `0.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6974`** `go.opentelemetry.io/otel/trace` `1.45.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6975`** `go.opentelemetry.io/otel` `1.45.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `cmd/mimir/main_test.go:369` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `docs/sources/mimir/configure/configure-object-storage-backend.md:102` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `codespell` `2.4.3` (PyPI, `vendor/go.opentelemetry.io/otel/requirements.txt`)
- `cloud.google.com/go/storage` `1.62.3` (golang, `go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/storage/azblob` `1.8.3` (golang, `go.mod`)
- `github.com/DmitriyVTitov/size` `1.5.0` (golang, `go.mod`)
- `github.com/alecthomas/chroma/v2` `2.27.0` (golang, `go.mod`)
- `github.com/alecthomas/kingpin/v2` `2.4.0` (golang, `go.mod`)
- `github.com/alecthomas/units` `0.0.0-20240927000941-0f3dac36c52b` (golang, `go.mod`)
- `github.com/antithesishq/antithesis-sdk-go` `0.9.0-default-no-op` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/s3` `1.104.0` (golang, `go.mod`)
- `github.com/benbjohnson/clock` `1.3.5` (golang, `go.mod`)
- `github.com/cespare/xxhash/v2` `2.3.0` (golang, `go.mod`)
- `github.com/chromedp/cdproto` `0.0.0-20260321001828-e3e3800016bc` (golang, `operations/mimir-mixin-tools/screenshots/go.mod`)
- `github.com/chromedp/chromedp` `0.15.1` (golang, `operations/mimir-mixin-tools/screenshots/go.mod`)
- `github.com/cortexproject/promqlsmith` `0.0.0-20260205231645-0c8ef5fe46a5` (golang, `go.mod`)
- `github.com/dennwc/varint` `1.0.0` (golang, `go.mod`)
- `github.com/dustin/go-humanize` `1.0.1` (golang, `go.mod`)
- `github.com/edsrzf/mmap-go` `1.2.1-0.20241212181136-fad1cd13edbd` (golang, `go.mod`)
- `github.com/facette/natsort` `0.0.0-20181210072756-2cd4dd1e2dcb` (golang, `go.mod`)
- `github.com/failsafe-go/failsafe-go` `0.9.6` (golang, `go.mod`)
- `github.com/felixge/fgprof` `0.9.5` (golang, `go.mod`)
- `github.com/go-kit/log` `0.2.1` (golang, `go.mod`)
- `github.com/go-kit/log` `0.2.1` (golang, `operations/mimir-mixin-tools/screenshots/go.mod`)
- `github.com/go-logfmt/logfmt` `0.6.1` (golang, `go.mod`)
- `github.com/go-openapi/strfmt` `0.27.4` (golang, `go.mod`)
- `github.com/go-openapi/swag/jsonutils` `0.29.2` (golang, `go.mod`)
- `github.com/gogo/protobuf` `1.3.2` (golang, `go.mod`)
- `github.com/gogo/status` `1.1.1` (golang, `go.mod`)
- `github.com/golang/protobuf` `1.5.4` (golang, `go.mod`)
- `github.com/golang/snappy` `1.0.0` (golang, `go.mod`)
- `github.com/google/go-cmp` `0.7.0` (golang, `go.mod`)
- ... (+720 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_c6c0c4f4_9b77_4854_99d7_1113a71d9d02["c6c0c4f4-9b77-4854-99d7-1113a71d9d02"]:::atlasCategory
        mod_cmd_metaconvert["cmd/metaconvert"]:::atlasCategory
        mod_cmd_mimir["cmd/mimir"]:::atlasCategory
        mod_cmd_mimirtool["cmd/mimirtool"]:::atlasCategory
        mod_cmd_query_tee["cmd/query-tee"]:::atlasCategory
        mod_development_mimir_compartments["development/mimir-compartments"]:::atlasCategory
        mod_development_mimir_ingest_storage["development/mimir-ingest-storage"]:::atlasCategory
        mod_development_mimir_microservices_mode["development/mimir-microservices-mode"]:::atlasCategory
        mod_development_mimir_monolithic_mode["development/mimir-monolithic-mode"]:::atlasCategory
        mod_development_mimir_monolithic_mode_with_swift_storage["development/mimir-monolithic-mode-with-swift-storage"]:::atlasCategory
        mod_docs_sources_mimir_get_started_play_with_grafana_mimir["docs/sources/mimir/get-started/play-with-grafana-mimir"]:::atlasCategory
        mod_mimir_build_image["mimir-build-image"]:::atlasCategory
        mod_operations_compare_helm_with_jsonnet_components_config["operations/compare-helm-with-jsonnet/components/config"]:::atlasCategory
        mod_operations_helm_charts_mimir_distributed["operations/helm/charts/mimir-distributed"]:::atlasCategory
        mod_operations_mimir_mixin_tools_screenshots["operations/mimir-mixin-tools/screenshots"]:::atlasCategory
        mod_operations_mimir_rules_action["operations/mimir-rules-action"]:::atlasCategory
        mod_packaging_deb_debian_systemd["packaging/deb/debian-systemd"]:::atlasCategory
        mod_packaging_rpm_centos_systemd["packaging/rpm/centos-systemd"]:::atlasCategory
        mod_tools_copyblocks["tools/copyblocks"]:::atlasCategory
        mod_tools_usage_tracker_load_generator["tools/usage-tracker-load-generator"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_cmd_metaconvert_Dockerfile["cmd/metaconvert/Dockerfile"]:::atlasWorkflow
        art_cmd_mimir_Dockerfile["cmd/mimir/Dockerfile"]:::atlasWorkflow
        art_cmd_mimirtool_Dockerfile["cmd/mimirtool/Dockerfile"]:::atlasWorkflow
        art_cmd_query_tee_Dockerfile["cmd/query-tee/Dockerfile"]:::atlasWorkflow
        art_development_mimir_compartments_docker_compose_yml["development/mimir-compartments/docker-compose.yml"]:::atlasWorkflow
        art_development_mimir_ingest_storage_docker_compose_yml["development/mimir-ingest-storage/docker-compose.yml"]:::atlasWorkflow
        art_development_mimir_microservices_mode_docker_compose_yml["development/mimir-microservices-mode/docker-compose.yml"]:::atlasWorkflow
        art_development_mimir_monolithic_mode_with_swift_storage_docker_compose_yml["development/mimir-monolithic-mode-with-swift-storage/docker-compose.yml"]:::atlasWorkflow
        art_development_mimir_monolithic_mode_docker_compose_yml["development/mimir-monolithic-mode/docker-compose.yml"]:::atlasWorkflow
        art_docs_sources_mimir_get_started_play_with_grafana_mimir_docker_compose_yml["docs/sources/mimir/get-started/play-with-grafana-mimir/docker-compose.yml"]:::atlasWorkflow
        art_jb_linux_amd64["jb-linux-amd64"]:::atlasWorkflow
        art_mimir_build_image_Dockerfile["mimir-build-image/Dockerfile"]:::atlasWorkflow
        art_operations_mimir_mixin_tools_screenshots_Dockerfile["operations/mimir-mixin-tools/screenshots/Dockerfile"]:::atlasWorkflow
        art_operations_mimir_rules_action_Dockerfile["operations/mimir-rules-action/Dockerfile"]:::atlasWorkflow
        art_packaging_deb_debian_systemd_Dockerfile["packaging/deb/debian-systemd/Dockerfile"]:::atlasWorkflow
        art_packaging_rpm_centos_systemd_Dockerfile["packaging/rpm/centos-systemd/Dockerfile"]:::atlasWorkflow
        art_tk_linux_amd64["tk-linux-amd64"]:::atlasWorkflow
        art_tools_copyblocks_Dockerfile["tools/copyblocks/Dockerfile"]:::atlasWorkflow
        art_tools_usage_tracker_load_generator_Dockerfile["tools/usage-tracker-load-generator/Dockerfile"]:::atlasWorkflow
        art_yq_linux_amd64["yq_linux_amd64"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_changelog_check_yml_check_changelog["changelog-check.yml#check-changelog"]:::atlasJob
        job_compare_helm_with_jsonnet_yml_compare_manifests["compare-helm-with-jsonnet.yml#compare-manifests"]:::atlasJob
        job_push_mimir_build_image_yml_prepare["push-mimir-build-image.yml#prepare"]:::atlasJob
        job_test_build_deploy_yml_build_race_enabled_image["test-build-deploy.yml#build-race-enabled-image"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_kubernetes["kubernetes"]:::atlasTarget
    end
    job_changelog_check_yml_check_changelog -->|DEPLOYS_TO| env_kubernetes
    mod_c6c0c4f4_9b77_4854_99d7_1113a71d9d02 -->|BUILT_BY| job_compare_helm_with_jsonnet_yml_compare_manifests
    mod_c6c0c4f4_9b77_4854_99d7_1113a71d9d02 -->|PACKAGED_BY| art_development_mimir_monolithic_mode_with_swift_storage_docker_compose_yml
    mod_c6c0c4f4_9b77_4854_99d7_1113a71d9d02 -->|PACKAGED_BY| art_development_mimir_monolithic_mode_docker_compose_yml
    mod_c6c0c4f4_9b77_4854_99d7_1113a71d9d02 -->|PACKAGED_BY| art_jb_linux_amd64
    mod_c6c0c4f4_9b77_4854_99d7_1113a71d9d02 -->|PACKAGED_BY| art_tk_linux_amd64
    mod_c6c0c4f4_9b77_4854_99d7_1113a71d9d02 -->|PACKAGED_BY| art_yq_linux_amd64
    mod_cmd_metaconvert -->|PACKAGED_BY| art_cmd_metaconvert_Dockerfile
    mod_cmd_mimir -->|BUILT_BY| job_test_build_deploy_yml_build_race_enabled_image
    mod_cmd_mimir -->|PACKAGED_BY| art_cmd_metaconvert_Dockerfile
    mod_cmd_mimir -->|PACKAGED_BY| art_cmd_mimir_Dockerfile
    mod_cmd_mimir -->|PACKAGED_BY| art_cmd_mimirtool_Dockerfile
    mod_cmd_mimir -->|PACKAGED_BY| art_cmd_query_tee_Dockerfile
    mod_cmd_mimir -->|PACKAGED_BY| art_development_mimir_compartments_docker_compose_yml
    mod_cmd_mimir -->|PACKAGED_BY| art_development_mimir_ingest_storage_docker_compose_yml
    mod_cmd_mimir -->|PACKAGED_BY| art_development_mimir_microservices_mode_docker_compose_yml
    mod_cmd_mimir -->|PACKAGED_BY| art_development_mimir_monolithic_mode_with_swift_storage_docker_compose_yml
    mod_cmd_mimir -->|PACKAGED_BY| art_development_mimir_monolithic_mode_docker_compose_yml
    mod_cmd_mimir -->|PACKAGED_BY| art_docs_sources_mimir_get_started_play_with_grafana_mimir_docker_compose_yml
    mod_cmd_mimir -->|PACKAGED_BY| art_mimir_build_image_Dockerfile
    mod_cmd_mimir -->|PACKAGED_BY| art_operations_mimir_mixin_tools_screenshots_Dockerfile
    mod_cmd_mimir -->|PACKAGED_BY| art_operations_mimir_rules_action_Dockerfile
    mod_cmd_mimir -->|PACKAGED_BY| art_tools_copyblocks_Dockerfile
    mod_cmd_mimir -->|PACKAGED_BY| art_tools_usage_tracker_load_generator_Dockerfile
    mod_cmd_mimirtool -->|PACKAGED_BY| art_cmd_mimirtool_Dockerfile
    mod_cmd_mimirtool -->|PACKAGED_BY| art_operations_mimir_rules_action_Dockerfile
    mod_cmd_query_tee -->|PACKAGED_BY| art_cmd_query_tee_Dockerfile
    mod_development_mimir_compartments -->|PACKAGED_BY| art_development_mimir_compartments_docker_compose_yml
    mod_development_mimir_ingest_storage -->|PACKAGED_BY| art_development_mimir_ingest_storage_docker_compose_yml
    mod_development_mimir_microservices_mode -->|PACKAGED_BY| art_development_mimir_microservices_mode_docker_compose_yml
    mod_development_mimir_monolithic_mode -->|PACKAGED_BY| art_development_mimir_monolithic_mode_docker_compose_yml
    mod_development_mimir_monolithic_mode_with_swift_storage -->|PACKAGED_BY| art_development_mimir_monolithic_mode_with_swift_storage_docker_compose_yml
    mod_docs_sources_mimir_get_started_play_with_grafana_mimir -->|PACKAGED_BY| art_docs_sources_mimir_get_started_play_with_grafana_mimir_docker_compose_yml
    mod_mimir_build_image -->|BUILT_BY| job_push_mimir_build_image_yml_prepare
    mod_mimir_build_image -->|PACKAGED_BY| art_mimir_build_image_Dockerfile
    mod_mimir_build_image -->|PACKAGED_BY| art_operations_mimir_mixin_tools_screenshots_Dockerfile
    mod_operations_compare_helm_with_jsonnet_components_config -->|PACKAGED_BY| art_development_mimir_compartments_docker_compose_yml
    mod_operations_compare_helm_with_jsonnet_components_config -->|PACKAGED_BY| art_development_mimir_ingest_storage_docker_compose_yml
    mod_operations_compare_helm_with_jsonnet_components_config -->|PACKAGED_BY| art_development_mimir_microservices_mode_docker_compose_yml
    mod_operations_compare_helm_with_jsonnet_components_config -->|PACKAGED_BY| art_development_mimir_monolithic_mode_with_swift_storage_docker_compose_yml
    mod_operations_compare_helm_with_jsonnet_components_config -->|PACKAGED_BY| art_development_mimir_monolithic_mode_docker_compose_yml
    mod_operations_compare_helm_with_jsonnet_components_config -->|PACKAGED_BY| art_docs_sources_mimir_get_started_play_with_grafana_mimir_docker_compose_yml
    mod_operations_compare_helm_with_jsonnet_components_config -->|PACKAGED_BY| art_mimir_build_image_Dockerfile
    mod_operations_helm_charts_mimir_distributed -->|BUILT_BY| job_changelog_check_yml_check_changelog
    mod_operations_helm_charts_mimir_distributed -->|BUILT_BY| job_compare_helm_with_jsonnet_yml_compare_manifests
    mod_operations_mimir_mixin_tools_screenshots -->|PACKAGED_BY| art_operations_mimir_mixin_tools_screenshots_Dockerfile
    mod_operations_mimir_rules_action -->|PACKAGED_BY| art_operations_mimir_rules_action_Dockerfile
    mod_packaging_deb_debian_systemd -->|PACKAGED_BY| art_packaging_deb_debian_systemd_Dockerfile
    mod_packaging_rpm_centos_systemd -->|PACKAGED_BY| art_packaging_rpm_centos_systemd_Dockerfile
    mod_tools_copyblocks -->|PACKAGED_BY| art_tools_copyblocks_Dockerfile
    mod_tools_usage_tracker_load_generator -->|PACKAGED_BY| art_tools_usage_tracker_load_generator_Dockerfile
    art_cmd_mimir_Dockerfile -->|BUILT_BY| job_test_build_deploy_yml_build_race_enabled_image
    art_mimir_build_image_Dockerfile -->|BUILT_BY| job_push_mimir_build_image_yml_prepare
```

- `changelog-check.yml#check-changelog` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `c6c0c4f4-9b77-4854-99d7-1113a71d9d02` (code_module) --[BUILT_BY]--> `compare-helm-with-jsonnet.yml#compare-manifests` (ci_job)
- `c6c0c4f4-9b77-4854-99d7-1113a71d9d02` (code_module) --[PACKAGED_BY]--> `development/mimir-monolithic-mode-with-swift-storage/docker-compose.yml` (container)
- `c6c0c4f4-9b77-4854-99d7-1113a71d9d02` (code_module) --[PACKAGED_BY]--> `development/mimir-monolithic-mode/docker-compose.yml` (container)
- `c6c0c4f4-9b77-4854-99d7-1113a71d9d02` (code_module) --[PACKAGED_BY]--> `jb-linux-amd64` (container)
- `c6c0c4f4-9b77-4854-99d7-1113a71d9d02` (code_module) --[PACKAGED_BY]--> `tk-linux-amd64` (container)
- `c6c0c4f4-9b77-4854-99d7-1113a71d9d02` (code_module) --[PACKAGED_BY]--> `yq_linux_amd64` (container)
- `cmd/metaconvert` (code_module) --[PACKAGED_BY]--> `cmd/metaconvert/Dockerfile` (container)
- `cmd/mimir` (code_module) --[BUILT_BY]--> `test-build-deploy.yml#build-race-enabled-image` (ci_job)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `cmd/metaconvert/Dockerfile` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `cmd/mimir/Dockerfile` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `cmd/mimirtool/Dockerfile` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `cmd/query-tee/Dockerfile` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `development/mimir-compartments/docker-compose.yml` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `development/mimir-ingest-storage/docker-compose.yml` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `development/mimir-microservices-mode/docker-compose.yml` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `development/mimir-monolithic-mode-with-swift-storage/docker-compose.yml` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `development/mimir-monolithic-mode/docker-compose.yml` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `docs/sources/mimir/get-started/play-with-grafana-mimir/docker-compose.yml` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `mimir-build-image/Dockerfile` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `operations/mimir-mixin-tools/screenshots/Dockerfile` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `operations/mimir-rules-action/Dockerfile` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `tools/copyblocks/Dockerfile` (container)
- `cmd/mimir` (code_module) --[PACKAGED_BY]--> `tools/usage-tracker-load-generator/Dockerfile` (container)
- `cmd/mimirtool` (code_module) --[PACKAGED_BY]--> `cmd/mimirtool/Dockerfile` (container)
- `cmd/mimirtool` (code_module) --[PACKAGED_BY]--> `operations/mimir-rules-action/Dockerfile` (container)
- `cmd/query-tee` (code_module) --[PACKAGED_BY]--> `cmd/query-tee/Dockerfile` (container)
- `development/mimir-compartments` (code_module) --[PACKAGED_BY]--> `development/mimir-compartments/docker-compose.yml` (container)
- `development/mimir-ingest-storage` (code_module) --[PACKAGED_BY]--> `development/mimir-ingest-storage/docker-compose.yml` (container)
- `development/mimir-microservices-mode` (code_module) --[PACKAGED_BY]--> `development/mimir-microservices-mode/docker-compose.yml` (container)
- `development/mimir-monolithic-mode` (code_module) --[PACKAGED_BY]--> `development/mimir-monolithic-mode/docker-compose.yml` (container)
- `development/mimir-monolithic-mode-with-swift-storage` (code_module) --[PACKAGED_BY]--> `development/mimir-monolithic-mode-with-swift-storage/docker-compose.yml` (container)
- `docs/sources/mimir/get-started/play-with-grafana-mimir` (code_module) --[PACKAGED_BY]--> `docs/sources/mimir/get-started/play-with-grafana-mimir/docker-compose.yml` (container)
- `mimir-build-image` (code_module) --[BUILT_BY]--> `push-mimir-build-image.yml#prepare` (ci_job)
- `mimir-build-image` (code_module) --[PACKAGED_BY]--> `mimir-build-image/Dockerfile` (container)
- `mimir-build-image` (code_module) --[PACKAGED_BY]--> `operations/mimir-mixin-tools/screenshots/Dockerfile` (container)
- `operations/compare-helm-with-jsonnet/components/config` (code_module) --[PACKAGED_BY]--> `development/mimir-compartments/docker-compose.yml` (container)
- `operations/compare-helm-with-jsonnet/components/config` (code_module) --[PACKAGED_BY]--> `development/mimir-ingest-storage/docker-compose.yml` (container)
- `operations/compare-helm-with-jsonnet/components/config` (code_module) --[PACKAGED_BY]--> `development/mimir-microservices-mode/docker-compose.yml` (container)
- `operations/compare-helm-with-jsonnet/components/config` (code_module) --[PACKAGED_BY]--> `development/mimir-monolithic-mode-with-swift-storage/docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — grafana/mimir
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["grafana/mimir (19 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (11 workflows · 43 jobs)"]
    direction TB
    subgraph sg_wf_9_helm_ci["helm-ci (4 jobs)"]
      direction TB
      wf_9_helm_ci(["Trigger: helm-ci"]):::atlasWorkflow
      job_9_call_lint["call-lint"]:::atlasJob
      job_9_call_lint_test["call-lint-test"]:::atlasJob
      job_9_prepare["prepare"]:::atlasJob
      wf_9_helm_ci --> job_9_call_lint
      wf_9_helm_ci --> job_9_call_lint_test
      wf_9_helm_ci --> job_9_prepare
    end
    pipeline_root --> wf_9_helm_ci
    subgraph sg_wf_12_Build_and_Push_mimir_build_image["Build and Push mimir-build-image (3 jobs)"]
      direction TB
      wf_12_Build_and_Push_mimir_build_image(["Trigger: Build and Push mimir-build-image"]):::atlasWorkflow
      job_12_prepare["prepare"]:::atlasJob
      job_12_build_push_multiarch["build-push-multiarch"]:::atlasJob
      job_12_build_and_push["build_and_push"]:::atlasJob
      wf_12_Build_and_Push_mimir_build_image --> job_12_prepare
      job_12_prepare --> job_12_build_push_multiarch
      job_12_prepare --> job_12_build_and_push
      job_12_build_push_multiarch --> job_12_build_and_push
    end
    pipeline_root --> wf_12_Build_and_Push_mimir_build_image
    subgraph sg_wf_15_ci["ci (24 jobs)"]
      direction TB
      wf_15_ci(["Trigger: ci"]):::atlasWorkflow
      job_15_prepare["prepare"]:::atlasJob
      job_15_goversion["goversion"]:::atlasJob
      job_15_lint["lint"]:::atlasJob
      wf_15_ci --> job_15_prepare
      job_15_prepare --> job_15_goversion
      job_15_prepare --> job_15_lint
    end
    pipeline_root --> wf_15_ci
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_5_Deploy_pr_preview__Helm_charts_["Deploy pr preview (Helm charts) (1 jobs)"]
      direction TB
      wf_5_Deploy_pr_preview__Helm_charts_(["Trigger: Deploy pr preview (Helm charts)"]):::atlasWorkflow
      job_5_deploy_pr_preview["deploy-pr-preview"]:::atlasJob
      wf_5_Deploy_pr_preview__Helm_charts_ --> job_5_deploy_pr_preview
    end
    pipeline_root --> wf_5_Deploy_pr_preview__Helm_charts_
    subgraph sg_wf_6_Deploy_pr_preview__Mimir_["Deploy pr preview (Mimir) (1 jobs)"]
      direction TB
      wf_6_Deploy_pr_preview__Mimir_(["Trigger: Deploy pr preview (Mimir)"]):::atlasWorkflow
      job_6_deploy_pr_preview["deploy-pr-preview"]:::atlasJob
      wf_6_Deploy_pr_preview__Mimir_ --> job_6_deploy_pr_preview
    end
    pipeline_root --> wf_6_Deploy_pr_preview__Mimir_
    subgraph sg_wf_10_helm_release["helm-release (1 jobs)"]
      direction TB
      wf_10_helm_release(["Trigger: helm-release"]):::atlasWorkflow
      job_10_call_update_helm_repo["call-update-helm-repo"]:::atlasJob
      wf_10_helm_release --> job_10_call_update_helm_repo
    end
    pipeline_root --> wf_10_helm_release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_7_Flaky_Tests_Detection["Flaky Tests Detection (1 jobs)"]
      direction TB
      wf_7_Flaky_Tests_Detection(["Trigger: Flaky Tests Detection"]):::atlasWorkflow
      job_7_analyze_flaky_tests["analyze-flaky-tests"]:::atlasJob
      wf_7_Flaky_Tests_Detection --> job_7_analyze_flaky_tests
    end
    pipeline_root --> wf_7_Flaky_Tests_Detection
    subgraph sg_wf_18_Update_mimir_prometheus_dependency["Update mimir-prometheus dependency (1 jobs)"]
      direction TB
      wf_18_Update_mimir_prometheus_dependency(["Trigger: Update mimir-prometheus dependency"]):::atlasWorkflow
      job_18_update_mimir_prometheus["update-mimir-prometheus"]:::atlasJob
      wf_18_Update_mimir_prometheus_dependency --> job_18_update_mimir_prometheus
    end
    pipeline_root --> wf_18_Update_mimir_prometheus_dependency
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_3_CodeQL["CodeQL (1 jobs)"]
      direction TB
      wf_3_CodeQL(["Trigger: CodeQL"]):::atlasWorkflow
      job_3_analyze["analyze"]:::atlasJob
      wf_3_CodeQL --> job_3_analyze
    end
    pipeline_root --> wf_3_CodeQL
    subgraph sg_wf_14_Label_and_close_stale_PRs["Label and close stale PRs (1 jobs)"]
      direction TB
      wf_14_Label_and_close_stale_PRs(["Trigger: Label and close stale PRs"]):::atlasWorkflow
      job_14_stale["stale"]:::atlasJob
      wf_14_Label_and_close_stale_PRs --> job_14_stale
    end
    pipeline_root --> wf_14_Label_and_close_stale_PRs
  end
  wf_more["+9 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
