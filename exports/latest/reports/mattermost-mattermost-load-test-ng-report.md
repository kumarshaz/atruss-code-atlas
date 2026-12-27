---
title: Architecture — mattermost/mattermost-load-test-ng
description: Arc42 and Pipeline report for mattermost/mattermost-load-test-ng
---

# Repository Architecture Analysis: mattermost/mattermost-load-test-ng

## Metadata
- **SHA**: `1292ff83301b1c7978697232888edde17af19d80`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.54
- **avg_cyclomatic_complexity**: 3.35
- **component_count**: 253
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 4.52
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 291
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 100 entry(ies)
- **loc**: 57589
- **max_cognitive_complexity**: 18
- **max_cyclomatic_complexity**: 19
- **sloc**: 45500
- **test_file_count**: 89

# Architecture: mattermost/mattermost-load-test-ng

## Context
- **Repository**: `mattermost/mattermost-load-test-ng`
- **SHA**: `1292ff83301b1c7978697232888edde17af19d80`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-load-test-ng
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["mattermost/mattermost-load-test-ng (253 components)"]):::atlasRoot
    subgraph sg_dir_0_loadtest["loadtest (90)"]
      direction TB
      dir_0_loadtest["loadtest (90)"]:::atlasCategory
      sub_0_0_control["control (47)"]:::atlasWorkflow
      dir_0_loadtest --> sub_0_0_control
      sub_0_1_user["user (17)"]:::atlasWorkflow
      dir_0_loadtest --> sub_0_1_user
      sub_0_2_store["store (10)"]:::atlasWorkflow
      dir_0_loadtest --> sub_0_2_store
      sub_0_more["+3 more submodules (16)"]:::atlasMore
      dir_0_loadtest --> sub_0_more
    end
    repo_root --> dir_0_loadtest
    subgraph sg_dir_1_deployment["deployment (69)"]
      direction TB
      dir_1_deployment["deployment (69)"]:::atlasCategory
      sub_1_0_terraform["terraform (37)"]:::atlasWorkflow
      dir_1_deployment --> sub_1_0_terraform
      sub_1_1_export["export (24)"]:::atlasWorkflow
      dir_1_deployment --> sub_1_1_export
      sub_1_2__module_root_["(module root) (5)"]:::atlasWorkflow
      dir_1_deployment --> sub_1_2__module_root_
      sub_1_more["+1 more submodules (3)"]:::atlasMore
      dir_1_deployment --> sub_1_more
    end
    repo_root --> dir_1_deployment
    subgraph sg_dir_2_cmd["cmd (31)"]
      direction TB
      dir_2_cmd["cmd (31)"]:::atlasCategory
      sub_2_0_ltctl["ltctl (11)"]:::atlasWorkflow
      dir_2_cmd --> sub_2_0_ltctl
      sub_2_1_metricswatcher["metricswatcher (6)"]:::atlasWorkflow
      dir_2_cmd --> sub_2_1_metricswatcher
      sub_2_2_ltagent["ltagent (3)"]:::atlasWorkflow
      dir_2_cmd --> sub_2_2_ltagent
      sub_2_more["+7 more submodules (11)"]:::atlasMore
      dir_2_cmd --> sub_2_more
    end
    repo_root --> dir_2_cmd
    subgraph sg_dir_3_coordinator["coordinator (22)"]
      direction TB
      dir_3_coordinator["coordinator (22)"]:::atlasCategory
      sub_3_0__module_root_["(module root) (9)"]:::atlasWorkflow
      dir_3_coordinator --> sub_3_0__module_root_
      sub_3_1_performance["performance (8)"]:::atlasWorkflow
      dir_3_coordinator --> sub_3_1_performance
      sub_3_2_cluster["cluster (5)"]:::atlasWorkflow
      dir_3_coordinator --> sub_3_2_cluster
    end
    repo_root --> dir_3_coordinator
    subgraph sg_dir_4_api["api (12)"]
      direction TB
      dir_4_api["api (12)"]:::atlasCategory
      sub_4_0__module_root_["(module root) (8)"]:::atlasWorkflow
      dir_4_api --> sub_4_0__module_root_
      sub_4_1_client["client (4)"]:::atlasWorkflow
      dir_4_api --> sub_4_1_client
    end
    repo_root --> dir_4_api
    dir_other_modules["+11 more modules (29)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 253 across 16 module group(s):

- **Module `loadtest`** (90 components — module: 90)
- **Module `deployment`** (69 components — module: 69)
- **Module `cmd`** (31 components — module: 31)
- **Module `coordinator`** (22 components — module: 22)
- **Module `api`** (12 components — module: 12)
- **Module `defaults`** (10 components — module: 10)
- **Module `comparison`** (7 components — module: 7)
- **Module `version`** (3 components — module: 3)
- **Module `examples`** (2 components — module: 2)
- **Module `browser`** (1 components — MODULE: 1)
- **Module `browserlib`** (1 components — MODULE: 1)
- **Module `lambda`** (1 components — MODULE: 1)

- **@mattermost/loadtest-browser-lib** (`browserlib/package.json`): MODULE
- **actions** (`loadtest/control/actions.go`): module
- **actions** (`loadtest/control/gencontroller/actions.go`): module
- **actions** (`loadtest/control/noopcontroller/actions.go`): module
- **actions** (`loadtest/control/simplecontroller/actions.go`): module
- **actions** (`loadtest/control/simulcontroller/actions.go`): module
- **actions** (`loadtest/user/userentity/actions.go`): module
- **actions_reaction_test** (`loadtest/control/simulcontroller/actions_reaction_test.go`): module
- **actions_scroll_channel_test** (`loadtest/control/simulcontroller/actions_scroll_channel_test.go`): module
- **actions_search_group_channels_test** (`loadtest/control/simulcontroller/actions_search_group_channels_test.go`): module
- **agent** (`api/agent.go`): module
- **agent** (`api/client/agent/agent.go`): module
- **agent** (`deployment/terraform/agent.go`): module
- **agent_client_test** (`api/agent_client_test.go`): module
- **agent_test** (`api/agent_test.go`): module
- **agent_test** (`api/client/agent/agent_test.go`): module
- **api** (`coordinator/performance/prometheus/api.go`): module
- **assets** (`deployment/terraform/assets.go`): module
- **assets_test** (`deployment/terraform/assets_test.go`): module
- **aws_cloudwatch** (`deployment/export/aws_cloudwatch.go`): module
- **aws_pi** (`deployment/export/aws_pi.go`): module
- **aws_pi_test** (`deployment/export/aws_pi_test.go`): module
- **aws_rds** (`deployment/export/aws_rds.go`): module
- **aws_rds_test** (`deployment/export/aws_rds_test.go`): module
- **bookmarks** (`loadtest/control/simulcontroller/bookmarks.go`): module
- **bookmarks** (`loadtest/user/userentity/bookmarks.go`): module
- **client** (`loadtest/user/websocket/client.go`): module
- **client_test** (`api/client_test.go`): module
- **client_test** (`loadtest/user/websocket/client_test.go`): module
- **cloudwatchlogs** (`deployment/terraform/cloudwatchlogs.go`): module
- **cloudwatchlogs_test** (`deployment/terraform/cloudwatchlogs_test.go`): module
- **cluster** (`coordinator/cluster/cluster.go`): module
- **collect** (`cmd/ltctl/collect.go`): module
- **collect** (`deployment/export/collect.go`): module
- **compare** (`loadtest/report/compare.go`): module
- **compare_test** (`loadtest/report/compare_test.go`): module
- **comparison** (`cmd/ltctl/comparison.go`): module
- **comparison** (`comparison/comparison.go`): module
- **comparison_test** (`cmd/ltctl/comparison_test.go`): module
- **comparison_test** (`comparison/comparison_test.go`): module
- **config** (`cmd/metricswatcher/config/config.go`): module
- **config** (`comparison/config.go`): module
- **config** (`coordinator/cluster/config.go`): module
- **config** (`coordinator/config.go`): module
- **config** (`coordinator/performance/config.go`): module
- **config** (`coordinator/performance/prometheus/config.go`): module
- **config** (`deployment/config.go`): module
- **config** (`examples/api/config.go`): module
- **config** (`loadtest/config.go`): module
- **config** (`loadtest/control/browsercontroller/config.go`): module
- **config** (`loadtest/control/gencontroller/config.go`): module
- **config** (`loadtest/control/simplecontroller/config.go`): module
- **config** (`loadtest/control/simulcontroller/config.go`): module
- **config** (`loadtest/store/memstore/config.go`): module
- **config_test** (`comparison/config_test.go`): module
- **config_test** (`coordinator/config_test.go`): module
- **config_test** (`deployment/config_test.go`): module
- **constants** (`deployment/constants.go`): module
- **controller** (`loadtest/control/browsercontroller/controller.go`): module
- **controller** (`loadtest/control/clustercontroller/controller.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (70.87/100)
- **Technical Debt Score**: 29.13
- **Estimated Remediation Effort**: 350.19h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `B` | 85.82 | 0.20 | avg_cc=3.35, max_cc=19, duplication=4.52%, dead_code=0 |
| Dependency Health | `A` | 96.03 | 0.15 | dependencies=994, outdated=0, vulnerable=79, has_lockfile=True |
| Maintainability | `A` | 95.00 | 0.15 | avg_cognitive=2.54, max_cognitive=18, fitness_violations=0, oversized_files=1 |
| Pipeline Health | `A` | 97.00 | 0.15 | workflows=1, operational_antipatterns=1, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=334, secrets=2, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 994 | **Vulnerabilities**: 334 | **Secrets**: 2

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-247c-9743-5963`** `fastify` `5.8.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-247c-9743-5963`** `fastify` `5.6.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-32h7-7j94-8fc2`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20261201094107-02f14745260f` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3487-3j7c-7gwj`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20261201094107-02f14745260f` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.18.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3f7j-7jwc-fxfj`** `systeminformation` `5.31.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3f7j-7jwc-fxfj`** `systeminformation` `5.30.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g35-v53r-gpxc`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20261201094107-02f14745260f` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `5.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-444r-cwp2-x5xf`** `fastify` `5.8.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-444r-cwp2-x5xf`** `fastify` `5.6.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `2.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `2.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4c8g-83qw-93j6`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `deployment/terraform/assets/mattermost-realm.json:958` (`"secret": "qbdU***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `deployment/terraform/assets/mattermost-realm.json:1087` (`"saml.signing.private.key": "MIIE***REDACTED***",`)

### Inventory Sample
- `github.com/Nerzal/gocloak/v13` `13.9.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2` `1.49.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/config` `1.33.24` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.6` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/cloudwatch` `1.77.1` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/cloudwatchlogs` `1.92.5` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/ec2` `1.352.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/iam` `1.69.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/lambda` `1.118.3` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/pi` `1.46.12` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/rds` `1.135.1` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/s3` `1.117.1` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/sts` `1.53.3` (golang, `go.mod`)
- `github.com/blang/semver` `3.5.1+incompatible` (golang, `go.mod`)
- `github.com/fatih/color` `1.19.0` (golang, `go.mod`)
- `github.com/gavv/httpexpect` `2.0.0+incompatible` (golang, `go.mod`)
- `github.com/gliderlabs/ssh` `0.1.1` (golang, `go.mod`)
- `github.com/gocolly/colly/v2` `2.3.0` (golang, `go.mod`)
- `github.com/gorilla/mux` `1.8.1` (golang, `go.mod`)
- `github.com/gorilla/websocket` `1.5.3` (golang, `go.mod`)
- `github.com/grafana/alloy/syntax` `0.1.3` (golang, `go.mod`)
- `github.com/graph-gophers/graphql-go` `1.11.2` (golang, `go.mod`)
- `github.com/klauspost/compress` `1.20.3` (golang, `go.mod`)
- `github.com/lib/pq` `1.12.3` (golang, `go.mod`)
- `github.com/mattermost/mattermost-plugin-agents/loadtest/controller` `0.0.0-20261127203155-650fab320e65` (golang, `go.mod`)
- `github.com/mattermost/mattermost-plugin-playbooks` `1.41.1-0.20261005142514-61d434666dca` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.6.2-0.20261201101743-e7d32f9da03c` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/v8` `8.0.0-20261201094107-02f14745260f` (golang, `go.mod`)
- `github.com/opensearch-project/opensearch-go/v4` `4.8.2` (golang, `go.mod`)
- `github.com/pelletier/go-toml/v2` `2.4.3` (golang, `go.mod`)
- ... (+964 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_2ce95fcd_e795_425d_81f5_416c78ef4040["2ce95fcd-e795-425d-81f5-416c78ef4040"]:::atlasCategory
        mod_browser["browser"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_deployment_terraform_assets_cluster_tf["deployment/terraform/assets/cluster.tf"]:::atlasWorkflow
        art_deployment_terraform_assets_outputs_tf["deployment/terraform/assets/outputs.tf"]:::atlasWorkflow
        art_deployment_terraform_assets_variables_tf["deployment/terraform/assets/variables.tf"]:::atlasWorkflow
    end
    mod_2ce95fcd_e795_425d_81f5_416c78ef4040 -->|PACKAGED_BY| art_Dockerfile
    mod_browser -->|PACKAGED_BY| art_deployment_terraform_assets_cluster_tf
    mod_browser -->|PACKAGED_BY| art_deployment_terraform_assets_outputs_tf
    mod_browser -->|PACKAGED_BY| art_deployment_terraform_assets_variables_tf
```

- `2ce95fcd-e795-425d-81f5-416c78ef4040` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `browser` (code_module) --[PACKAGED_BY]--> `deployment/terraform/assets/cluster.tf` (iac)
- `browser` (code_module) --[PACKAGED_BY]--> `deployment/terraform/assets/outputs.tf` (iac)
- `browser` (code_module) --[PACKAGED_BY]--> `deployment/terraform/assets/variables.tf` (iac)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-load-test-ng
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph ci_0["ci"]
    direction TB
    0_verify["verify"]:::atlasJob
  end
```
