---
title: Architecture — argoproj/argo-rollouts
description: Arc42 and Pipeline report for argoproj/argo-rollouts
---

# Repository Architecture Analysis: argoproj/argo-rollouts

## Metadata
- **SHA**: `cd933957e7e44f991acb7c1be92d24d6f2e1c39d`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 300
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 487
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 248277
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 221061
- **test_file_count**: 285

# Architecture: argoproj/argo-rollouts

## Context
- **Repository**: `argoproj/argo-rollouts`
- **SHA**: `cd933957e7e44f991acb7c1be92d24d6f2e1c39d`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — argoproj/argo-rollouts
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["argoproj/argo-rollouts (300 components)"]):::atlasRoot
    subgraph sg_dir_0_pkg["pkg (121)"]
      direction TB
      dir_0_pkg["pkg (121)"]:::atlasCategory
      sub_0_0_kubectl_argo_rollouts["kubectl-argo-rollouts (55)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_0_kubectl_argo_rollouts
      sub_0_1_client["client (41)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_1_client
      sub_0_2_apis["apis (19)"]:::atlasWorkflow
      dir_0_pkg --> sub_0_2_apis
      sub_0_more["+2 more submodules (6)"]:::atlasMore
      dir_0_pkg --> sub_0_more
    end
    repo_root --> dir_0_pkg
    subgraph sg_dir_1_metricproviders["metricproviders (44)"]
      direction TB
      dir_1_metricproviders["metricproviders (44)"]:::atlasCategory
      sub_1_0_datadog["datadog (6)"]:::atlasWorkflow
      dir_1_metricproviders --> sub_1_0_datadog
      sub_1_1_graphite["graphite (5)"]:::atlasWorkflow
      dir_1_metricproviders --> sub_1_1_graphite
      sub_1_2_plugin["plugin (5)"]:::atlasWorkflow
      dir_1_metricproviders --> sub_1_2_plugin
      sub_1_more["+11 more submodules (28)"]:::atlasMore
      dir_1_metricproviders --> sub_1_more
    end
    repo_root --> dir_1_metricproviders
    subgraph sg_dir_2_rollout["rollout (39)"]
      direction TB
      dir_2_rollout["rollout (39)"]:::atlasCategory
      sub_2_0__module_root_["(module root) (33)"]:::atlasWorkflow
      dir_2_rollout --> sub_2_0__module_root_
      sub_2_1_steps["steps (5)"]:::atlasWorkflow
      dir_2_rollout --> sub_2_1_steps
      sub_2_2_mocks["mocks (1)"]:::atlasWorkflow
      dir_2_rollout --> sub_2_2_mocks
    end
    repo_root --> dir_2_rollout
    subgraph sg_dir_3_manifests["manifests (37)"]
      direction TB
      dir_3_manifests["manifests (37)"]:::atlasCategory
      sub_3_0_notifications["notifications (11)"]:::atlasWorkflow
      dir_3_manifests --> sub_3_0_notifications
      sub_3_1_base["base (7)"]:::atlasWorkflow
      dir_3_manifests --> sub_3_1_base
      sub_3_2_crds["crds (7)"]:::atlasWorkflow
      dir_3_manifests --> sub_3_2_crds
      sub_3_more["+3 more submodules (12)"]:::atlasMore
      dir_3_manifests --> sub_3_more
    end
    repo_root --> dir_3_manifests
    subgraph sg_dir_4_controller["controller (19)"]
      direction TB
      dir_4_controller["controller (19)"]:::atlasCategory
      sub_4_0_metrics["metrics (14)"]:::atlasWorkflow
      dir_4_controller --> sub_4_0_metrics
      sub_4_1__module_root_["(module root) (5)"]:::atlasWorkflow
      dir_4_controller --> sub_4_1__module_root_
    end
    repo_root --> dir_4_controller
    dir_other_modules["+8 more modules (40)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 300 across 13 module group(s):

- **Module `pkg`** (121 components — module: 121)
- **Module `metricproviders`** (44 components — module: 44)
- **Module `rollout`** (39 components — module: 39)
- **Module `manifests`** (37 components — module: 37)
- **Module `controller`** (19 components — module: 19)
- **Module `examples`** (11 components — module: 11)
- **Module `experiments`** (10 components — module: 10)
- **Module `analysis`** (5 components — module: 5)
- **Module `cmd`** (4 components — module: 4)
- **Module `ingress`** (4 components — module: 4)
- **Module `hack`** (3 components — module: 3)
- **Module `docs`** (2 components — module: 2)

- **Chart** (`examples/helm-blue-green/Chart.yaml`): module
- **MetricsRecorder** (`controller/metrics/mocks/MetricsRecorder.go`): module
- **Provider** (`metricproviders/mocks/Provider.go`): module
- **Resolver** (`rollout/steps/plugin/mocks/Resolver.go`): module
- **TrafficRoutingReconciler** (`rollout/mocks/TrafficRoutingReconciler.go`): module
- **abort** (`pkg/kubectl-argo-rollouts/cmd/abort/abort.go`): module
- **abort_test** (`pkg/kubectl-argo-rollouts/cmd/abort/abort_test.go`): module
- **add-namespaced-flag** (`manifests/namespace-install/add-namespaced-flag.yaml`): module
- **alb** (`ingress/alb.go`): module
- **alb_test** (`ingress/alb_test.go`): module
- **analysis** (`analysis/analysis.go`): module
- **analysis** (`controller/metrics/analysis.go`): module
- **analysis** (`rollout/analysis.go`): module
- **analysis-run-crd** (`manifests/crds/analysis-run-crd.yaml`): module
- **analysis-template-crd** (`manifests/crds/analysis-template-crd.yaml`): module
- **analysis_test** (`analysis/analysis_test.go`): module
- **analysis_test** (`controller/metrics/analysis_test.go`): module
- **analysis_test** (`rollout/analysis_test.go`): module
- **analysis_types** (`pkg/apis/rollouts/v1alpha1/analysis_types.go`): module
- **analysisrun** (`pkg/client/clientset/versioned/typed/rollouts/v1alpha1/analysisrun.go`): module
- **analysisrun** (`pkg/client/informers/externalversions/rollouts/v1alpha1/analysisrun.go`): module
- **analysisrun** (`pkg/client/listers/rollouts/v1alpha1/analysisrun.go`): module
- **analysisrun_info** (`pkg/kubectl-argo-rollouts/info/analysisrun_info.go`): module
- **analysisrun_test** (`experiments/analysisrun_test.go`): module
- **analysistemplate** (`pkg/client/clientset/versioned/typed/rollouts/v1alpha1/analysistemplate.go`): module
- **analysistemplate** (`pkg/client/informers/externalversions/rollouts/v1alpha1/analysistemplate.go`): module
- **analysistemplate** (`pkg/client/listers/rollouts/v1alpha1/analysistemplate.go`): module
- **api** (`metricproviders/graphite/api.go`): module
- **api_test** (`metricproviders/graphite/api_test.go`): module
- **argo-rollouts-aggregate-roles** (`manifests/base/argo-rollouts-aggregate-roles.yaml`): module
- **argo-rollouts-clusterrolebinding** (`manifests/cluster-install/argo-rollouts-clusterrolebinding.yaml`): module
- **argo-rollouts-config** (`manifests/base/argo-rollouts-config.yaml`): module
- **argo-rollouts-deployment** (`manifests/base/argo-rollouts-deployment.yaml`): module
- **argo-rollouts-metrics-service** (`manifests/base/argo-rollouts-metrics-service.yaml`): module
- **argo-rollouts-notification-configmap** (`manifests/notifications/argo-rollouts-notification-configmap.yaml`): module
- **argo-rollouts-notification-secret** (`manifests/base/argo-rollouts-notification-secret.yaml`): module
- **argo-rollouts-rolebinding** (`manifests/namespace-install/argo-rollouts-rolebinding.yaml`): module
- **argo-rollouts-sa** (`manifests/base/argo-rollouts-sa.yaml`): module
- **bluegreen** (`rollout/bluegreen.go`): module
- **bluegreen_test** (`rollout/bluegreen_test.go`): module
- **canary** (`rollout/canary.go`): module
- **canary_test** (`rollout/canary_test.go`): module
- **client** (`controller/metrics/client.go`): module
- **client** (`metricproviders/plugin/client/client.go`): module
- **client** (`rollout/steps/plugin/client/client.go`): module
- **client_test** (`controller/metrics/client_test.go`): module
- **clientset** (`pkg/client/clientset/versioned/clientset.go`): module
- **clientset_generated** (`pkg/client/clientset/versioned/fake/clientset_generated.go`): module
- **cloudwatch** (`metricproviders/cloudwatch/cloudwatch.go`): module
- **cloudwatch_test** (`metricproviders/cloudwatch/cloudwatch_test.go`): module
- **cluster-analysis-template-crd** (`manifests/crds/cluster-analysis-template-crd.yaml`): module
- **clusteranalysistemplate** (`pkg/client/clientset/versioned/typed/rollouts/v1alpha1/clusteranalysistemplate.go`): module
- **clusteranalysistemplate** (`pkg/client/informers/externalversions/rollouts/v1alpha1/clusteranalysistemplate.go`): module
- **clusteranalysistemplate** (`pkg/client/listers/rollouts/v1alpha1/clusteranalysistemplate.go`): module
- **clusterrole-to-role** (`manifests/namespace-install/clusterrole-to-role.yaml`): module
- **cmd** (`pkg/kubectl-argo-rollouts/cmd/cmd.go`): module
- **cmd_test** (`pkg/kubectl-argo-rollouts/cmd/cmd_test.go`): module
- **completion** (`pkg/kubectl-argo-rollouts/cmd/completion/completion.go`): module
- **completion** (`pkg/kubectl-argo-rollouts/util/completion/completion.go`): module
- **completion_test** (`pkg/kubectl-argo-rollouts/cmd/completion/completion_test.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.14/100)
- **Technical Debt Score**: 39.86
- **Estimated Remediation Effort**: 324.46h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 97.58 | 0.15 | dependencies=2000, outdated=0, vulnerable=97, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=13, operational_antipatterns=31, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=255, secrets=6, pipeline_security_findings=17 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2000 | **Vulnerabilities**: 255 | **Secrets**: 6

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.1.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g46-22mc-6gwp`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2p49-hgcm-8545`** `svgo` `1.3.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2p49-hgcm-8545`** `svgo` `2.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vgq-wchc-25w7`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2wm5-q62r-hmrv`** `colord` `2.9.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `6.1.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `7.4.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `7.5.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.20.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `7.4.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jfq-g458-7qm9`** `tar` `6.1.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `7.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4487-j8r4-4g2f`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4642-5mcj-2rqw`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `1.10.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `1.10.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4c8g-83qw-93j6`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.15.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.29.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.29.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4v9v-hfq4-rm2v`** `webpack-dev-server` `4.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4v9v-hfq4-rm2v`** `webpack-dev-server` `4.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4vpr-x523-8j87`** `svgo` `1.3.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4vpr-x523-8j87`** `svgo` `2.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.23.3` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `docs/generated/notification-services/github.md:48` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `examples/rollout-secret.yaml:42` (`secretUrl: aHR0***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/e2e/functional/rollout-bg-analysis-withArgs.yaml:47` (`secretUrl: aHR0***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/e2e/functional/rollout-secret-withArgs.yaml:48` (`secretUrl: aHR0***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/e2e/functional/rollout-secret.yaml:37` (`secretUrl: aHR0***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/e2e/functional/rollout-shared-secret.yaml:43` (`secretUrl: aHR0***REDACTED***`)

### Inventory Sample
- `jinja2` `3.1.2` (PyPI, `docs/requirements.txt`)
- `markdown` `3.3.7` (PyPI, `docs/requirements.txt`)
- `markdown_include` `0.8.0` (PyPI, `docs/requirements.txt`)
- `mkdocs` `1.4.2` (PyPI, `docs/requirements.txt`)
- `mkdocs-material` `8.5.11` (PyPI, `docs/requirements.txt`)
- `pygments` `2.13.0` (PyPI, `docs/requirements.txt`)
- `github.com/argoproj/notifications-engine` `0.5.1-0.20260503100631-0cff13b8a717` (golang, `go.mod`)
- `github.com/argoproj/pkg` `0.13.6` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2` `1.48.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/config` `1.33.18` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/cloudwatch` `1.76.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/elasticloadbalancingv2` `1.64.0` (golang, `go.mod`)
- `github.com/aws/smithy-go` `1.28.11` (golang, `go.mod`)
- `github.com/blang/semver` `3.5.1+incompatible` (golang, `go.mod`)
- `github.com/bombsimon/logrusr/v4` `4.2.0` (golang, `go.mod`)
- `github.com/evanphx/json-patch/v5` `5.9.11` (golang, `go.mod`)
- `github.com/expr-lang/expr` `1.18.1` (golang, `go.mod`)
- `github.com/go-logr/logr` `1.4.4` (golang, `go.mod`)
- `github.com/gogo/protobuf` `1.3.2` (golang, `go.mod`)
- `github.com/golang/mock` `1.6.0` (golang, `go.mod`)
- `github.com/golang/protobuf` `1.5.4` (golang, `go.mod`)
- `github.com/google/uuid` `1.6.0` (golang, `go.mod`)
- `github.com/grpc-ecosystem/grpc-gateway` `1.16.0` (golang, `go.mod`)
- `github.com/hashicorp/go-plugin` `1.8.0` (golang, `go.mod`)
- `github.com/influxdata/influxdb-client-go/v2` `2.14.0` (golang, `go.mod`)
- `github.com/juju/ansiterm` `1.0.0` (golang, `go.mod`)
- `github.com/machinebox/graphql` `0.2.2` (golang, `go.mod`)
- `github.com/mitchellh/mapstructure` `1.5.0` (golang, `go.mod`)
- `github.com/newrelic/newrelic-client-go/v2` `2.97.5` (golang, `go.mod`)
- `github.com/prometheus/client_golang` `1.24.0` (golang, `go.mod`)
- ... (+1970 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_fcf9b878_40f6_4447_816e_b836938e8b1e["fcf9b878-40f6-4447-816e-b836938e8b1e"]:::atlasCategory
        mod_manifests_crds["manifests/crds"]:::atlasCategory
        mod_manifests_role["manifests/role"]:::atlasCategory
        mod_test_kustomize_rollout["test/kustomize/rollout"]:::atlasCategory
        mod_ui["ui"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_Dockerfile_dev["Dockerfile.dev"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_cherry_pick_single_yml_cherry_pick["cherry-pick-single.yml#cherry-pick"]:::atlasJob
        job_image_reuse_yaml_publish["image-reuse.yaml#publish"]:::atlasJob
        job_release_yaml_generate_sbom["release.yaml#generate-sbom"]:::atlasJob
        job_testing_yaml_test_e2e["testing.yaml#test-e2e"]:::atlasJob
        job_testing_yaml_test_ui["testing.yaml#test-ui"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_kubernetes["kubernetes"]:::atlasTarget
    end
    job_testing_yaml_test_e2e -->|DEPLOYS_TO| env_kubernetes
    mod_fcf9b878_40f6_4447_816e_b836938e8b1e -->|DEPLOYED_BY| job_image_reuse_yaml_publish
    mod_fcf9b878_40f6_4447_816e_b836938e8b1e -->|PACKAGED_BY| art_Dockerfile
    mod_fcf9b878_40f6_4447_816e_b836938e8b1e -->|PACKAGED_BY| art_Dockerfile_dev
    mod_manifests_crds -->|DEPLOYED_BY| job_testing_yaml_test_e2e
    mod_manifests_role -->|PACKAGED_BY| art_Dockerfile
    mod_manifests_role -->|PACKAGED_BY| art_Dockerfile_dev
    mod_test_kustomize_rollout -->|PACKAGED_BY| art_Dockerfile
    mod_test_kustomize_rollout -->|PACKAGED_BY| art_Dockerfile_dev
    mod_ui -->|BUILT_BY| job_cherry_pick_single_yml_cherry_pick
    mod_ui -->|BUILT_BY| job_release_yaml_generate_sbom
    mod_ui -->|BUILT_BY| job_testing_yaml_test_ui
    mod_ui -->|DEPLOYED_BY| job_testing_yaml_test_e2e
    mod_ui -->|PACKAGED_BY| art_Dockerfile
    mod_ui -->|PACKAGED_BY| art_Dockerfile_dev
    art_Dockerfile -->|BUILT_BY| job_image_reuse_yaml_publish
```

- `testing.yaml#test-e2e` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `fcf9b878-40f6-4447-816e-b836938e8b1e` (code_module) --[DEPLOYED_BY]--> `image-reuse.yaml#publish` (ci_job)
- `fcf9b878-40f6-4447-816e-b836938e8b1e` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `fcf9b878-40f6-4447-816e-b836938e8b1e` (code_module) --[PACKAGED_BY]--> `Dockerfile.dev` (container)
- `manifests/crds` (code_module) --[DEPLOYED_BY]--> `testing.yaml#test-e2e` (ci_job)
- `manifests/role` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `manifests/role` (code_module) --[PACKAGED_BY]--> `Dockerfile.dev` (container)
- `test/kustomize/rollout` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `test/kustomize/rollout` (code_module) --[PACKAGED_BY]--> `Dockerfile.dev` (container)
- `ui` (code_module) --[BUILT_BY]--> `cherry-pick-single.yml#cherry-pick` (ci_job)
- `ui` (code_module) --[BUILT_BY]--> `release.yaml#generate-sbom` (ci_job)
- `ui` (code_module) --[BUILT_BY]--> `testing.yaml#test-ui` (ci_job)
- `ui` (code_module) --[DEPLOYED_BY]--> `testing.yaml#test-e2e` (ci_job)
- `ui` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `ui` (code_module) --[PACKAGED_BY]--> `Dockerfile.dev` (container)
- `Dockerfile` (container) --[BUILT_BY]--> `image-reuse.yaml#publish` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — argoproj/argo-rollouts
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["argoproj/argo-rollouts (13 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (6 workflows · 12 jobs)"]
    direction TB
    subgraph sg_wf_2_Cherry_Pick["Cherry Pick (2 jobs)"]
      direction TB
      wf_2_Cherry_Pick(["Trigger: Cherry Pick"]):::atlasWorkflow
      job_2_find_labels["find-labels"]:::atlasJob
      job_2_cherry_pick["cherry-pick"]:::atlasJob
      wf_2_Cherry_Pick --> job_2_find_labels
      job_2_find_labels --> job_2_cherry_pick
    end
    pipeline_root --> wf_2_Cherry_Pick
    subgraph sg_wf_4_Docker["Docker (3 jobs)"]
      direction TB
      wf_4_Docker(["Trigger: Docker"]):::atlasWorkflow
      job_4_set_vars["set-vars"]:::atlasJob
      job_4_build_and_push_controller_image["build-and-push-controller-image"]:::atlasJob
      job_4_build_and_push_plugin_image["build-and-push-plugin-image"]:::atlasJob
      wf_4_Docker --> job_4_set_vars
      job_4_set_vars --> job_4_build_and_push_controller_image
      job_4_set_vars --> job_4_build_and_push_plugin_image
    end
    pipeline_root --> wf_4_Docker
    subgraph sg_wf_5_Go["Go (4 jobs)"]
      direction TB
      wf_5_Go(["Trigger: Go"]):::atlasWorkflow
      job_5_changes["changes"]:::atlasJob
      job_5_lint_go["lint-go"]:::atlasJob
      job_5_build["build"]:::atlasJob
      wf_5_Go --> job_5_changes
      job_5_changes --> job_5_lint_go
      job_5_changes --> job_5_build
    end
    pipeline_root --> wf_5_Go
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (3 workflows · 11 jobs)"]
    direction TB
    subgraph sg_wf_0_Update_Changelog["Update Changelog (1 jobs)"]
      direction TB
      wf_0_Update_Changelog(["Trigger: Update Changelog"]):::atlasWorkflow
      job_0_updateChangelog["updateChangelog"]:::atlasJob
      wf_0_Update_Changelog --> job_0_updateChangelog
    end
    pipeline_root --> wf_0_Update_Changelog
    subgraph sg_wf_6_Publish_and_Sign_Container_Image["Publish and Sign Container Image (1 jobs)"]
      direction TB
      wf_6_Publish_and_Sign_Container_Image(["Trigger: Publish and Sign Container Image"]):::atlasWorkflow
      job_6_publish["publish"]:::atlasJob
      wf_6_Publish_and_Sign_Container_Image --> job_6_publish
    end
    pipeline_root --> wf_6_Publish_and_Sign_Container_Image
    subgraph sg_wf_8_Release["Release (9 jobs)"]
      direction TB
      wf_8_Release(["Trigger: Release"]):::atlasWorkflow
      job_8_set_registry_namespace["set-registry-namespace"]:::atlasJob
      job_8_controller_image["controller-image"]:::atlasJob
      job_8_plugin_image["plugin-image"]:::atlasJob
      wf_8_Release --> job_8_set_registry_namespace
      job_8_set_registry_namespace --> job_8_controller_image
      job_8_set_registry_namespace --> job_8_plugin_image
    end
    pipeline_root --> wf_8_Release
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_9_Close_stale_issues_and_PRs["Close stale issues and PRs (1 jobs)"]
      direction TB
      wf_9_Close_stale_issues_and_PRs(["Trigger: Close stale issues and PRs"]):::atlasWorkflow
      job_9_stale["stale"]:::atlasJob
      wf_9_Close_stale_issues_and_PRs --> job_9_stale
    end
    pipeline_root --> wf_9_Close_stale_issues_and_PRs
    subgraph sg_wf_12_Close_stale_issues_and_PRs_waiting_for_response["Close stale issues and PRs waiting for response (1 jobs)"]
      direction TB
      wf_12_Close_stale_issues_and_PRs_waiting_for_response(["Trigger: Close stale issues and PRs waiting for response"]):::atlasWorkflow
      job_12_stale["stale"]:::atlasJob
      wf_12_Close_stale_issues_and_PRs_waiting_for_response --> job_12_stale
    end
    pipeline_root --> wf_12_Close_stale_issues_and_PRs_waiting_for_response
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_1_Cherry_Pick_Single["Cherry Pick Single (1 jobs)"]
      direction TB
      wf_1_Cherry_Pick_Single(["Trigger: Cherry Pick Single"]):::atlasWorkflow
      job_1_cherry_pick["cherry-pick"]:::atlasJob
      wf_1_Cherry_Pick_Single --> job_1_cherry_pick
    end
    pipeline_root --> wf_1_Cherry_Pick_Single
  end
  subgraph sg_grp_4_Scheduled___Manual["Scheduled & Manual (1 workflows · 7 jobs)"]
    direction TB
    wf_11_Testing["Testing (7 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_11_Testing
  end
  wf_more["+3 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
