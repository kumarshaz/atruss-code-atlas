---
title: Architecture — goharbor/acceleration-service
description: Arc42 and Pipeline report for goharbor/acceleration-service
---

# Repository Architecture Analysis: goharbor/acceleration-service

## Metadata
- **SHA**: `e6d9bc66bfd9bb5a19f47f1f7478fe41b98f4ddf`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 49
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 49
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Gin / Echo / Fiber
- **import_edges**: 0 entry(ies)
- **loc**: 6933
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 5187
- **test_file_count**: 7

# Architecture: goharbor/acceleration-service

## Context
- **Repository**: `goharbor/acceleration-service`
- **SHA**: `e6d9bc66bfd9bb5a19f47f1f7478fe41b98f4ddf`
- **Ecosystem**: Go
- **Framework**: Go Gin / Echo / Fiber

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — goharbor/acceleration-service
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["goharbor/acceleration-service (49 components)"]):::atlasRoot
    subgraph sg_dir_0_pkg["pkg (47)"]
      direction TB
      dir_0_pkg["pkg (47)"]:::atlasCategory
      sub_0_0_driver["driver (10)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_0_driver
      sub_0_1_content["content (8)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_1_content
      sub_0_2_adapter["adapter (5)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_2_adapter
      sub_0_more["+15 more submodules (24)"]:::atlasMore
      dir_0_pkg --> sub_0_more
    end
    repo_root --> dir_0_pkg
    dir_1_cmd["cmd (2)"]:::atlasCategory
    repo_root --> dir_1_cmd
```

## Component Details
- **main** (`cmd/accelctl/main.go`): module
- **main** (`cmd/acceld/main.go`): module
- **adapter** (`pkg/adapter/adapter.go`): module
- **rule** (`pkg/adapter/rule.go`): module
- **rule_test** (`pkg/adapter/rule_test.go`): module
- **worker** (`pkg/adapter/worker.go`): module
- **annotation** (`pkg/adapter/annotation/annotation.go`): module
- **cache** (`pkg/cache/cache.go`): module
- **cache_test** (`pkg/cache/cache_test.go`): module
- **client** (`pkg/client/client.go`): module
- **convert** (`pkg/client/convert.go`): module
- **config** (`pkg/config/config.go`): module
- **bucket** (`pkg/content/bucket.go`): module
- **cache_test** (`pkg/content/cache_test.go`): module
- **content** (`pkg/content/content.go`): module
- **content_test** (`pkg/content/content_test.go`): module
- **lease** (`pkg/content/lease.go`): module
- **local** (`pkg/content/local.go`): module
- **ported** (`pkg/content/ported.go`): module
- **provider** (`pkg/content/provider.go`): module
- **converter** (`pkg/converter/converter.go`): module
- **metric** (`pkg/converter/metric.go`): module
- **opts** (`pkg/converter/opts.go`): module
- **daemon** (`pkg/daemon/daemon.go`): module
- **driver** (`pkg/driver/driver.go`): module
- **estargz** (`pkg/driver/estargz/estargz.go`): module
- **nydus** (`pkg/driver/nydus/nydus.go`): module
- **nydus_test** (`pkg/driver/nydus/nydus_test.go`): module
- **parser** (`pkg/driver/nydus/parser/parser.go`): module
- **archive** (`pkg/driver/nydus/utils/archive.go`): module
- **archive_test** (`pkg/driver/nydus/utils/archive_test.go`): module
- **constant** (`pkg/driver/nydus/utils/constant.go`): module
- **utils** (`pkg/driver/nydus/utils/utils.go`): module
- **utils_test** (`pkg/driver/nydus/utils/utils_test.go`): module
- **errors** (`pkg/errdefs/errors.go`): module
- **handler** (`pkg/handler/handler.go`): module
- **metrics** (`pkg/metrics/metrics.go`): module
- **model** (`pkg/model/model.go`): module
- **platformutil** (`pkg/platformutil/platformutil.go`): module
- **ported** (`pkg/remote/ported.go`): module
- **resolve** (`pkg/remote/resolve.go`): module
- **health** (`pkg/router/health.go`): module
- **router** (`pkg/router/router.go`): module
- **task_create** (`pkg/router/task_create.go`): module
- **task_list** (`pkg/router/task_list.go`): module
- **server** (`pkg/server/server.go`): module
- **util** (`pkg/server/util/util.go`): module
- **manager** (`pkg/task/manager.go`): module
- **utils** (`pkg/utils/utils.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (59.27/100)
- **Technical Debt Score**: 40.73
- **Estimated Remediation Effort**: 196.18h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `C` | 77.80 | 0.15 | dependencies=118, outdated=0, vulnerable=17, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 14.00 | 0.15 | workflows=6, operational_antipatterns=16, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=145, secrets=0, pipeline_security_findings=20 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 118 | **Vulnerabilities**: 145 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23wf-92cp-8pcj`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-246p-cpwv-v3jq`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-259r-337f-4rfw`** `github.com/klauspost/compress` `1.17.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-265r-hfxg-fhmg`** `github.com/containerd/containerd/v2` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2ffq-g2xg-c22p`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v4p-qf9q-27wj`** `google.golang.org/grpc` `1.67.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-375p-5qhx-8wq4`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3pmx-cf9f-34xr`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-45gg-vh54-h5m9`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w3g-jfj2-cw2q`** `github.com/go-jose/go-jose/v4` `4.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5cgq-3rg8-m6cv`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5cv4-jp36-h3mw`** `golang.org/x/net` `0.30.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-78h2-9frx-2jm8`** `github.com/go-jose/go-jose/v4` `4.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-78mq-xcr3-xm33`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7jxh-36q5-gcqv`** `github.com/containerd/containerd/v2` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-89gr-r52h-f8rx`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-99jh-6h7p-pp36`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9m57-25v3-79x9`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6gw-w398-hv78`** `github.com/go-jose/go-jose/v4` `4.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cgrx-mc8f-2prm`** `github.com/opencontainers/selinux` `1.11.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cxf3-9h37-7rr8`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cxfp-7pvr-95ff`** `github.com/containerd/containerd/v2` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f48p-c9v4-h7xv`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f5wc-c3c7-36mc`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f6x5-jh6r-wrfv`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h7wr-284f-5qvc`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h9g5-28mm-hx3g`** `github.com/labstack/echo/v4` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hcg3-q754-cr77`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hrxh-6v49-42gf`** `google.golang.org/grpc` `1.67.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j5w8-q4qc-rx2x`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jpcc-p29g-p8mq`** `github.com/containerd/containerd/v2` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jppx-rxg9-jmrx`** `golang.org/x/crypto` `0.28.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6hq-p25p-ffr2`** `github.com/containerd/containerd/v2` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mgcc-cww5-fp2q`** `github.com/go-jose/go-jose/v4` `4.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh63-6h87-95cp`** `github.com/golang-jwt/jwt` `3.2.2+incompatible` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mjcv-p78q-w5fw`** `github.com/moby/sys/user` `0.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-p436-gjf2-799p`** `github.com/docker/cli` `27.3.1+incompatible` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-p77j-4mvh-x3m3`** `google.golang.org/grpc` `1.67.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pg57-6jwg-q645`** `github.com/containerd/containerd/v2` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pwhc-rpq9-4c8w`** `github.com/containerd/containerd/v2` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/containerd/containerd/v2` `2.0.2` (golang, `go.mod`)
- `github.com/containerd/errdefs` `1.0.0` (golang, `go.mod`)
- `github.com/containerd/log` `0.1.0` (golang, `go.mod`)
- `github.com/containerd/nydus-snapshotter` `0.15.7` (golang, `go.mod`)
- `github.com/containerd/platforms` `1.0.0-rc.1` (golang, `go.mod`)
- `github.com/containerd/stargz-snapshotter` `0.16.3` (golang, `go.mod`)
- `github.com/containerd/stargz-snapshotter/estargz` `0.16.3` (golang, `go.mod`)
- `github.com/distribution/reference` `0.6.0` (golang, `go.mod`)
- `github.com/docker/cli` `27.3.1+incompatible` (golang, `go.mod`)
- `github.com/dustin/go-humanize` `1.0.1` (golang, `go.mod`)
- `github.com/google/uuid` `1.6.0` (golang, `go.mod`)
- `github.com/hashicorp/golang-lru/v2` `2.0.7` (golang, `go.mod`)
- `github.com/labstack/echo-contrib` `0.17.1` (golang, `go.mod`)
- `github.com/labstack/echo/v4` `4.12.0` (golang, `go.mod`)
- `github.com/labstack/gommon` `0.4.2` (golang, `go.mod`)
- `github.com/opencontainers/go-digest` `1.0.0` (golang, `go.mod`)
- `github.com/opencontainers/image-spec` `1.1.0` (golang, `go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/prometheus/client_golang` `1.20.5` (golang, `go.mod`)
- `github.com/sirupsen/logrus` `1.9.3` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.10.0` (golang, `go.mod`)
- `github.com/urfave/cli/v2` `2.27.5` (golang, `go.mod`)
- `go.etcd.io/bbolt` `1.3.11` (golang, `go.mod`)
- `golang.org/x/sync` `0.9.0` (golang, `go.mod`)
- `gopkg.in/yaml.v3` `3.0.1` (golang, `go.mod`)
- `github.com/AdaLogics/go-fuzz-headers` `0.0.0-20240806141605-e8a1dd7889d6` (golang, `go.mod`)
- `github.com/AdamKorcz/go-118-fuzz-build` `0.0.0-20231105174938-2b5cbb29f3e2` (golang, `go.mod`)
- `github.com/Microsoft/go-winio` `0.6.2` (golang, `go.mod`)
- `github.com/Microsoft/hcsshim` `0.12.9` (golang, `go.mod`)
- `github.com/aliyun/aliyun-oss-go-sdk` `3.0.2+incompatible` (golang, `go.mod`)
- ... (+88 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_ac6db7ff_adea_40f4_9640_a01c25cc2814["ac6db7ff-adea-40f4-9640-a01c25cc2814"]:::atlasCategory
        mod_script_release["script/release"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_script_release_Dockerfile["script/release/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_release_yml_build_image["release.yml#build_image"]:::atlasJob
    end
    mod_ac6db7ff_adea_40f4_9640_a01c25cc2814 -->|BUILT_BY| job_release_yml_build_image
    mod_script_release -->|PACKAGED_BY| art_script_release_Dockerfile
    art_script_release_Dockerfile -->|BUILT_BY| job_release_yml_build_image
```

- `ac6db7ff-adea-40f4-9640-a01c25cc2814` (code_module) --[BUILT_BY]--> `release.yml#build_image` (ci_job)
- `script/release` (code_module) --[PACKAGED_BY]--> `script/release/Dockerfile` (container)
- `script/release/Dockerfile` (container) --[BUILT_BY]--> `release.yml#build_image` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — goharbor/acceleration-service
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["goharbor/acceleration-service (6 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (5 workflows · 8 jobs)"]
    direction TB
    subgraph sg_wf_0_Concurrent_Test["Concurrent Test (2 jobs)"]
      direction TB
      wf_0_Concurrent_Test(["Trigger: Concurrent Test"]):::atlasWorkflow
      job_0_concurrent_test_same["concurrent_test_same"]:::atlasJob
      job_0_concurrent_test_diff["concurrent_test_diff"]:::atlasJob
      wf_0_Concurrent_Test --> job_0_concurrent_test_same
      wf_0_Concurrent_Test --> job_0_concurrent_test_diff
    end
    pipeline_root --> wf_0_Concurrent_Test
    subgraph sg_wf_1_DCO_Check["DCO Check (1 jobs)"]
      direction TB
      wf_1_DCO_Check(["Trigger: DCO Check"]):::atlasWorkflow
      job_1_dco_check["dco_check"]:::atlasJob
      wf_1_DCO_Check --> job_1_dco_check
    end
    pipeline_root --> wf_1_DCO_Check
    subgraph sg_wf_2_Integration_Test["Integration Test (3 jobs)"]
      direction TB
      wf_2_Integration_Test(["Trigger: Integration Test"]):::atlasWorkflow
      job_2_accel_check["accel_check"]:::atlasJob
      job_2_accel_build["accel_build"]:::atlasJob
      job_2_integration_test["integration_test"]:::atlasJob
      wf_2_Integration_Test --> job_2_accel_check
      wf_2_Integration_Test --> job_2_accel_build
      job_2_accel_build --> job_2_integration_test
    end
    pipeline_root --> wf_2_Integration_Test
    subgraph sg_wf_4_Unit_Test["Unit Test (1 jobs)"]
      direction TB
      wf_4_Unit_Test(["Trigger: Unit Test"]):::atlasWorkflow
      job_4_unit_test["unit_test"]:::atlasJob
      wf_4_Unit_Test --> job_4_unit_test
    end
    pipeline_root --> wf_4_Unit_Test
    subgraph sg_wf_5_Webhook_Test["Webhook Test (1 jobs)"]
      direction TB
      wf_5_Webhook_Test(["Trigger: Webhook Test"]):::atlasWorkflow
      job_5_webhook_test["webhook_test"]:::atlasJob
      wf_5_Webhook_Test --> job_5_webhook_test
    end
    pipeline_root --> wf_5_Webhook_Test
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (1 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_3_Release["Release (5 jobs)"]
      direction TB
      wf_3_Release(["Trigger: Release"]):::atlasWorkflow
      job_3_build_image["build_image"]:::atlasJob
      job_3_release_image["release_image"]:::atlasJob
      job_3_test_image["test_image"]:::atlasJob
      wf_3_Release --> job_3_build_image
      job_3_build_image --> job_3_release_image
      job_3_release_image --> job_3_test_image
    end
    pipeline_root --> wf_3_Release
  end
```
