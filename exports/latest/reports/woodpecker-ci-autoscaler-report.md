---
title: Architecture — woodpecker-ci/autoscaler
description: Arc42 and Pipeline report for woodpecker-ci/autoscaler
---

# Repository Architecture Analysis: woodpecker-ci/autoscaler

## Metadata
- **SHA**: `7b5d1e9aab03ae8e3295417cc599d32e29d4f1fc`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 93
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 93
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 28829
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 23141
- **test_file_count**: 30

# Architecture: woodpecker-ci/autoscaler

## Context
- **Repository**: `woodpecker-ci/autoscaler`
- **SHA**: `7b5d1e9aab03ae8e3295417cc599d32e29d4f1fc`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — woodpecker-ci/autoscaler
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["woodpecker-ci/autoscaler (93 components)"]):::atlasRoot
    subgraph sg_dir_0_providers["providers (54)"]
      direction TB
      dir_0_providers["providers (54)"]:::atlasCategory
      sub_0_0_hetznercloud["hetznercloud (14)"]:::atlasWorkflow
      dir_0_providers --> sub_0_0_hetznercloud
      sub_0_1_aws["aws (11)"]:::atlasWorkflow
      dir_0_providers --> sub_0_1_aws
      sub_0_2_oracle["oracle (11)"]:::atlasWorkflow
      dir_0_providers --> sub_0_2_oracle
      sub_0_more["+5 more submodules (18)"]:::atlasMore
      dir_0_providers --> sub_0_more
    end
    repo_root --> dir_0_providers
    subgraph sg_dir_1_engine["engine (18)"]
      direction TB
      dir_1_engine["engine (18)"]:::atlasCategory
      sub_1_0__module_root_["(module root) (14)"]:::atlasWorkflow
      dir_1_engine --> sub_1_0__module_root_
      sub_1_1_inits["inits (2)"]:::atlasWorkflow
      dir_1_engine --> sub_1_1_inits
      sub_1_2_types["types (2)"]:::atlasWorkflow
      dir_1_engine --> sub_1_2_types
    end
    repo_root --> dir_1_engine
    dir_2_e2e["e2e (9)"]:::atlasCategory
    repo_root --> dir_2_e2e
    dir_3_utils["utils (6)"]:::atlasCategory
    repo_root --> dir_3_utils
    dir_4_cmd["cmd (2)"]:::atlasCategory
    repo_root --> dir_4_cmd
    dir_other_modules["+3 more modules (4)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 93 across 8 module group(s):

- **Module `providers`** (54 components — module: 54)
- **Module `engine`** (18 components — module: 18)
- **Module `e2e`** (9 components — module: 9)
- **Module `utils`** (6 components — module: 6)
- **Module `cmd`** (2 components — module: 2)
- **Module `server`** (2 components — module: 2)
- **Module `config`** (1 components — module: 1)
- **Module `version`** (1 components — module: 1)

- **agents** (`engine/agents.go`): module
- **api** (`providers/aws/ec2api/api.go`): module
- **api** (`providers/hetznercloud/hcapi/api.go`): module
- **api** (`providers/oracle/ociapi/api.go`): module
- **autoscaler** (`engine/autoscaler.go`): module
- **autoscaler_test** (`engine/autoscaler_test.go`): module
- **billing** (`engine/billing.go`): module
- **billing_test** (`e2e/billing_test.go`): module
- **buckets** (`engine/buckets.go`): module
- **buckets_test** (`engine/buckets_test.go`): module
- **capabilities_test** (`e2e/capabilities_test.go`): module
- **cleanup** (`engine/cleanup.go`): module
- **cleanup_test** (`e2e/cleanup_test.go`): module
- **client** (`server/client.go`): module
- **cloudinit** (`engine/inits/cloudinit/cloudinit.go`): module
- **cloudinit_test** (`engine/inits/cloudinit/cloudinit_test.go`): module
- **config** (`config/config.go`): module
- **const** (`engine/const.go`): module
- **credentials_test** (`providers/aws/credentials_test.go`): module
- **fakes_test** (`e2e/fakes_test.go`): module
- **flags** (`cmd/woodpecker-autoscaler/flags.go`): module
- **flags** (`providers/aws/flags.go`): module
- **flags** (`providers/digitalocean/flags.go`): module
- **flags** (`providers/hetznercloud/flags.go`): module
- **flags** (`providers/linode/flags.go`): module
- **flags** (`providers/openstack/flags.go`): module
- **flags** (`providers/oracle/flags.go`): module
- **flags** (`providers/scaleway/flags.go`): module
- **flags** (`providers/vultr/flags.go`): module
- **harness_test** (`e2e/harness_test.go`): module
- **helper** (`providers/aws/helper.go`): module
- **helper** (`providers/hetznercloud/helper.go`): module
- **helper** (`providers/linode/helper.go`): module
- **helper** (`providers/openstack/helper.go`): module
- **helper** (`providers/oracle/helper.go`): module
- **helper** (`providers/scaleway/helper.go`): module
- **helper** (`providers/vultr/helper.go`): module
- **helper_test** (`providers/aws/helper_test.go`): module
- **helper_test** (`providers/hetznercloud/helper_test.go`): module
- **helper_test** (`providers/oracle/helper_test.go`): module
- **helper_test** (`providers/vultr/helper_test.go`): module
- **image** (`providers/aws/image.go`): module
- **image_test** (`providers/aws/image_test.go`): module
- **labels** (`engine/labels.go`): module
- **labels_test** (`engine/labels_test.go`): module
- **lifecycle_test** (`e2e/lifecycle_test.go`): module
- **limits_test** (`e2e/limits_test.go`): module
- **main** (`cmd/woodpecker-autoscaler/main.go`): module
- **mock_Client** (`providers/aws/ec2api/mocks/mock_Client.go`): module
- **mock_Client** (`providers/hetznercloud/hcapi/mocks/mock_Client.go`): module
- **mock_Client** (`server/mocks/mock_Client.go`): module
- **mock_ComputeClient** (`providers/oracle/ociapi/mocks/mock_ComputeClient.go`): module
- **mock_FirewallClient** (`providers/hetznercloud/hcapi/mocks/mock_FirewallClient.go`): module
- **mock_IdentityClient** (`providers/oracle/ociapi/mocks/mock_IdentityClient.go`): module
- **mock_ImageClient** (`providers/hetznercloud/hcapi/mocks/mock_ImageClient.go`): module
- **mock_NetworkClient** (`providers/hetznercloud/hcapi/mocks/mock_NetworkClient.go`): module
- **mock_NetworkClient** (`providers/oracle/ociapi/mocks/mock_NetworkClient.go`): module
- **mock_Provider** (`engine/types/mocks/mock_Provider.go`): module
- **mock_SSHKeyClient** (`providers/hetznercloud/hcapi/mocks/mock_SSHKeyClient.go`): module
- **mock_ServerClient** (`providers/hetznercloud/hcapi/mocks/mock_ServerClient.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (79.25/100)
- **Technical Debt Score**: 20.75
- **Estimated Remediation Effort**: 7.19h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=54, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `C` | 75.00 | 0.20 | vulnerabilities=0, secrets=1, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 54 | **Vulnerabilities**: 0 | **Secrets**: 1

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `providers/oracle/helper_test.go:367` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `github.com/aws/aws-sdk-go-v2` `1.48.2` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/config` `1.33.23` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.5` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/ec2` `1.351.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/sts` `1.53.2` (golang, `go.mod`)
- `github.com/aws/smithy-go` `1.28.11` (golang, `go.mod`)
- `github.com/digitalocean/godo` `1.247.0` (golang, `go.mod`)
- `github.com/docker/go-units` `0.5.0` (golang, `go.mod`)
- `github.com/gophercloud/gophercloud/v2` `2.16.0` (golang, `go.mod`)
- `github.com/hetznercloud/hcloud-go/v2` `2.53.0` (golang, `go.mod`)
- `github.com/joho/godotenv` `1.5.1` (golang, `go.mod`)
- `github.com/linode/linodego/v2` `2.11.0` (golang, `go.mod`)
- `github.com/oracle/oci-go-sdk/v65` `65.132.0` (golang, `go.mod`)
- `github.com/rs/zerolog` `1.35.1` (golang, `go.mod`)
- `github.com/scaleway/scaleway-sdk-go` `1.41.0` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.12.1` (golang, `go.mod`)
- `github.com/urfave/cli/v3` `3.14.0` (golang, `go.mod`)
- `github.com/vultr/govultr/v3` `3.34.0` (golang, `go.mod`)
- `go.woodpecker-ci.org/woodpecker/v3` `3.21.0` (golang, `go.mod`)
- `golang.org/x/crypto` `0.59.0` (golang, `go.mod`)
- `golang.org/x/net` `0.63.0` (golang, `go.mod`)
- `golang.org/x/oauth2` `0.38.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/feature/ec2/imds` `1.20.11` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/internal/configsources` `1.5.14` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/internal/endpoints/v2` `2.8.14` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/internal/v4a` `1.5.14` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/internal/accept-encoding` `1.13.27` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/internal/presigned-url` `1.14.14` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/signin` `1.14.2` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/sso` `1.39.7` (golang, `go.mod`)
- ... (+24 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_docker["docker"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_docker_Dockerfile["docker/Dockerfile"]:::atlasWorkflow
        art_docker_Dockerfile_make["docker/Dockerfile.make"]:::atlasWorkflow
    end
    mod_docker -->|PACKAGED_BY| art_docker_Dockerfile
    mod_docker -->|PACKAGED_BY| art_docker_Dockerfile_make
```

- `docker` (code_module) --[PACKAGED_BY]--> `docker/Dockerfile` (container)
- `docker` (code_module) --[PACKAGED_BY]--> `docker/Dockerfile.make` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — woodpecker-ci/autoscaler
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
