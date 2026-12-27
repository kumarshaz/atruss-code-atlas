---
title: Architecture — grafana/mimir
description: Arc42 and Pipeline report for grafana/mimir
---

# Repository Architecture Analysis: grafana/mimir

## Metadata
- **SHA**: `d129ab149bea349b0178581b22ab5778d5982d29`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 303
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 1916
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 747007
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 603080
- **test_file_count**: 827

# Architecture: grafana/mimir

## Context
- **Repository**: `grafana/mimir`
- **SHA**: `d129ab149bea349b0178581b22ab5778d5982d29`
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
    repo_root(["grafana/mimir (303 components)"]):::atlasRoot
    subgraph sg_dir_0_pkg["pkg (184)"]
      direction TB
      dir_0_pkg["pkg (184)"]:::atlasCategory
      sub_0_0_compactor["compactor (55)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_0_compactor
      sub_0_1_alertmanager["alertmanager (45)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_1_alertmanager
      sub_0_2_blockbuilder["blockbuilder (29)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_2_blockbuilder
      sub_0_more["+5 more submodules (55)"]:::atlasMore
      dir_0_pkg --> sub_0_more
    end
    repo_root --> dir_0_pkg
    subgraph sg_dir_1_integration["integration (58)"]
      direction TB
      dir_1_integration["integration (58)"]:::atlasCategory
      sub_1_0__module_root_["(module root) (49)"]:::atlasWorkflow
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
    dir_4_docs["docs (6)"]:::atlasCategory
    repo_root --> dir_4_docs
    dir_other_modules["+1 more modules (2)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 303 across 6 module group(s):

- **Module `pkg`** (184 components — module: 184)
- **Module `integration`** (58 components — module: 58)
- **Module `development`** (46 components — module: 46)
- **Module `cmd`** (7 components — module: 7)
- **Module `docs`** (6 components — module: 6)
- **Module `operations`** (2 components — module: 2)

- **action** (`operations/mimir-rules-action/action.yaml`): module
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
- **compactor** (`pkg/compactor/compactor.go`): module
- **compactor_compartments_test** (`pkg/compactor/compactor_compartments_test.go`): module
- **compactor_http** (`pkg/compactor/compactor_http.go`): module
- **compactor_ring** (`pkg/compactor/compactor_ring.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.44/100)
- **Technical Debt Score**: 39.56
- **Estimated Remediation Effort**: 58.39h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 99.60 | 0.15 | dependencies=743, outdated=0, vulnerable=6, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=12, operational_antipatterns=33, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=17, secrets=2, pipeline_security_findings=5 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 743 | **Vulnerabilities**: 17 | **Secrets**: 2

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `2.8.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `2.8.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `2.8.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8rm2-7qqf-34qm`** `github.com/prometheus/prometheus` `1.99.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-9j36-46c5-8qff`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `2.8.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `2.8.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wp8c-jm64-5g84`** `parse5` `7.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5264`** `github.com/prometheus/prometheus` `1.99.0` (fixed: `none`, REACHABLE_FROM_CI)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `cmd/mimir/main_test.go:369` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `docs/sources/mimir/configure/configure-object-storage-backend.md:112` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `codespell` `2.4.3` (PyPI, `vendor/go.opentelemetry.io/otel/requirements.txt`)
- `cloud.google.com/go/storage` `1.62.3` (golang, `go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/storage/azblob` `1.8.4` (golang, `go.mod`)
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
- `github.com/failsafe-go/failsafe-go` `0.9.8` (golang, `go.mod`)
- `github.com/felixge/fgprof` `0.9.5` (golang, `go.mod`)
- `github.com/go-kit/log` `0.2.1` (golang, `go.mod`)
- `github.com/go-kit/log` `0.2.1` (golang, `operations/mimir-mixin-tools/screenshots/go.mod`)
- `github.com/go-logfmt/logfmt` `0.6.1` (golang, `go.mod`)
- `github.com/go-openapi/strfmt` `0.27.5` (golang, `go.mod`)
- `github.com/go-openapi/swag/jsonutils` `0.29.3` (golang, `go.mod`)
- `github.com/gogo/protobuf` `1.3.2` (golang, `go.mod`)
- `github.com/gogo/status` `1.1.1` (golang, `go.mod`)
- `github.com/golang/protobuf` `1.5.4` (golang, `go.mod`)
- `github.com/golang/snappy` `1.0.0` (golang, `go.mod`)
- `github.com/google/go-cmp` `0.7.0` (golang, `go.mod`)
- ... (+713 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_ccf46e2a_6bad_4d49_82d5_10a1b3558ae9["ccf46e2a-6bad-4d49-82d5-10a1b3558ae9"]:::atlasCategory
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
        art_mimir_build_image_Dockerfile["mimir-build-image/Dockerfile"]:::atlasWorkflow
        art_operations_mimir_mixin_tools_screenshots_Dockerfile["operations/mimir-mixin-tools/screenshots/Dockerfile"]:::atlasWorkflow
        art_operations_mimir_rules_action_Dockerfile["operations/mimir-rules-action/Dockerfile"]:::atlasWorkflow
        art_packaging_deb_debian_systemd_Dockerfile["packaging/deb/debian-systemd/Dockerfile"]:::atlasWorkflow
        art_packaging_rpm_centos_systemd_Dockerfile["packaging/rpm/centos-systemd/Dockerfile"]:::atlasWorkflow
        art_tools_copyblocks_Dockerfile["tools/copyblocks/Dockerfile"]:::atlasWorkflow
        art_tools_usage_tracker_load_generator_Dockerfile["tools/usage-tracker-load-generator/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_push_mimir_build_image_yml_prepare["push-mimir-build-image.yml#prepare"]:::atlasJob
        job_test_build_deploy_yml_build_race_enabled_image["test-build-deploy.yml#build-race-enabled-image"]:::atlasJob
    end
    mod_ccf46e2a_6bad_4d49_82d5_10a1b3558ae9 -->|PACKAGED_BY| art_development_mimir_monolithic_mode_with_swift_storage_docker_compose_yml
    mod_ccf46e2a_6bad_4d49_82d5_10a1b3558ae9 -->|PACKAGED_BY| art_development_mimir_monolithic_mode_docker_compose_yml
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
    mod_operations_mimir_mixin_tools_screenshots -->|PACKAGED_BY| art_operations_mimir_mixin_tools_screenshots_Dockerfile
    mod_operations_mimir_rules_action -->|PACKAGED_BY| art_operations_mimir_rules_action_Dockerfile
    mod_packaging_deb_debian_systemd -->|PACKAGED_BY| art_packaging_deb_debian_systemd_Dockerfile
    mod_packaging_rpm_centos_systemd -->|PACKAGED_BY| art_packaging_rpm_centos_systemd_Dockerfile
    mod_tools_copyblocks -->|PACKAGED_BY| art_tools_copyblocks_Dockerfile
    mod_tools_usage_tracker_load_generator -->|PACKAGED_BY| art_tools_usage_tracker_load_generator_Dockerfile
    art_cmd_mimir_Dockerfile -->|BUILT_BY| job_test_build_deploy_yml_build_race_enabled_image
    art_mimir_build_image_Dockerfile -->|BUILT_BY| job_push_mimir_build_image_yml_prepare
```

- `ccf46e2a-6bad-4d49-82d5-10a1b3558ae9` (code_module) --[PACKAGED_BY]--> `development/mimir-monolithic-mode-with-swift-storage/docker-compose.yml` (container)
- `ccf46e2a-6bad-4d49-82d5-10a1b3558ae9` (code_module) --[PACKAGED_BY]--> `development/mimir-monolithic-mode/docker-compose.yml` (container)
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
- `operations/mimir-mixin-tools/screenshots` (code_module) --[PACKAGED_BY]--> `operations/mimir-mixin-tools/screenshots/Dockerfile` (container)
- `operations/mimir-rules-action` (code_module) --[PACKAGED_BY]--> `operations/mimir-rules-action/Dockerfile` (container)
- `packaging/deb/debian-systemd` (code_module) --[PACKAGED_BY]--> `packaging/deb/debian-systemd/Dockerfile` (container)
- `packaging/rpm/centos-systemd` (code_module) --[PACKAGED_BY]--> `packaging/rpm/centos-systemd/Dockerfile` (container)
- `tools/copyblocks` (code_module) --[PACKAGED_BY]--> `tools/copyblocks/Dockerfile` (container)
- `tools/usage-tracker-load-generator` (code_module) --[PACKAGED_BY]--> `tools/usage-tracker-load-generator/Dockerfile` (container)
- `cmd/mimir/Dockerfile` (container) --[BUILT_BY]--> `test-build-deploy.yml#build-race-enabled-image` (ci_job)
- `mimir-build-image/Dockerfile` (container) --[BUILT_BY]--> `push-mimir-build-image.yml#prepare` (ci_job)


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
  pipeline_root(["grafana/mimir (12 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (7 workflows · 31 jobs)"]
    direction TB
    subgraph sg_wf_0_Backport_PR_Creator["Backport PR Creator (1 jobs)"]
      direction TB
      wf_0_Backport_PR_Creator(["Trigger: Backport PR Creator"]):::atlasWorkflow
      job_0_main["main"]:::atlasJob
      wf_0_Backport_PR_Creator --> job_0_main
    end
    pipeline_root --> wf_0_Backport_PR_Creator
    subgraph sg_wf_1_Changelog_Check["Changelog Check (1 jobs)"]
      direction TB
      wf_1_Changelog_Check(["Trigger: Changelog Check"]):::atlasWorkflow
      job_1_check_changelog["check-changelog"]:::atlasJob
      wf_1_Changelog_Check --> job_1_check_changelog
    end
    pipeline_root --> wf_1_Changelog_Check
    subgraph sg_wf_6_Build_and_Push_mimir_build_image["Build and Push mimir-build-image (3 jobs)"]
      direction TB
      wf_6_Build_and_Push_mimir_build_image(["Trigger: Build and Push mimir-build-image"]):::atlasWorkflow
      job_6_prepare["prepare"]:::atlasJob
      job_6_build_push_multiarch["build-push-multiarch"]:::atlasJob
      job_6_build_and_push["build_and_push"]:::atlasJob
      wf_6_Build_and_Push_mimir_build_image --> job_6_prepare
      job_6_prepare --> job_6_build_push_multiarch
      job_6_prepare --> job_6_build_and_push
      job_6_build_push_multiarch --> job_6_build_and_push
    end
    pipeline_root --> wf_6_Build_and_Push_mimir_build_image
    subgraph sg_wf_8_ci["ci (23 jobs)"]
      direction TB
      wf_8_ci(["Trigger: ci"]):::atlasWorkflow
      job_8_prepare["prepare"]:::atlasJob
      job_8_goversion["goversion"]:::atlasJob
      job_8_lint["lint"]:::atlasJob
      wf_8_ci --> job_8_prepare
      job_8_prepare --> job_8_goversion
      job_8_prepare --> job_8_lint
    end
    pipeline_root --> wf_8_ci
    subgraph sg_wf_10_Update_vendored_version_in_grafana_backend_enterprise["Update vendored version in grafana/backend-enterprise (1 jobs)"]
      direction TB
      wf_10_Update_vendored_version_in_grafana_backend_enterprise(["Trigger: Update vendored version in grafana/backend-enterprise"]):::atlasWorkflow
      job_10_trigger["trigger"]:::atlasJob
      wf_10_Update_vendored_version_in_grafana_backend_enterprise --> job_10_trigger
    end
    pipeline_root --> wf_10_Update_vendored_version_in_grafana_backend_enterprise
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_5_Flaky_Tests_Detection["Flaky Tests Detection (1 jobs)"]
      direction TB
      wf_5_Flaky_Tests_Detection(["Trigger: Flaky Tests Detection"]):::atlasWorkflow
      job_5_analyze_flaky_tests["analyze-flaky-tests"]:::atlasJob
      wf_5_Flaky_Tests_Detection --> job_5_analyze_flaky_tests
    end
    pipeline_root --> wf_5_Flaky_Tests_Detection
    subgraph sg_wf_11_Update_mimir_prometheus_dependency["Update mimir-prometheus dependency (1 jobs)"]
      direction TB
      wf_11_Update_mimir_prometheus_dependency(["Trigger: Update mimir-prometheus dependency"]):::atlasWorkflow
      job_11_update_mimir_prometheus["update-mimir-prometheus"]:::atlasJob
      wf_11_Update_mimir_prometheus_dependency --> job_11_update_mimir_prometheus
    end
    pipeline_root --> wf_11_Update_mimir_prometheus_dependency
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_3_CodeQL["CodeQL (1 jobs)"]
      direction TB
      wf_3_CodeQL(["Trigger: CodeQL"]):::atlasWorkflow
      job_3_analyze["analyze"]:::atlasJob
      wf_3_CodeQL --> job_3_analyze
    end
    pipeline_root --> wf_3_CodeQL
    subgraph sg_wf_7_Label_and_close_stale_PRs["Label and close stale PRs (1 jobs)"]
      direction TB
      wf_7_Label_and_close_stale_PRs(["Trigger: Label and close stale PRs"]):::atlasWorkflow
      job_7_stale["stale"]:::atlasJob
      wf_7_Label_and_close_stale_PRs --> job_7_stale
    end
    pipeline_root --> wf_7_Label_and_close_stale_PRs
  end
  subgraph sg_grp_3_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_Deploy_pr_preview__Mimir_["Deploy pr preview (Mimir) (1 jobs)"]
      direction TB
      wf_4_Deploy_pr_preview__Mimir_(["Trigger: Deploy pr preview (Mimir)"]):::atlasWorkflow
      job_4_deploy_pr_preview["deploy-pr-preview"]:::atlasJob
      wf_4_Deploy_pr_preview__Mimir_ --> job_4_deploy_pr_preview
    end
    pipeline_root --> wf_4_Deploy_pr_preview__Mimir_
  end
  wf_more["+2 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
