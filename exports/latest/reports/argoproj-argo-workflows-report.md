---
title: Architecture — argoproj/argo-workflows
description: Arc42 and Pipeline report for argoproj/argo-workflows
---

# Repository Architecture Analysis: argoproj/argo-workflows

## Metadata
- **SHA**: `84d494489c5124e3a72f721d9cbffad908525169`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.32
- **avg_cyclomatic_complexity**: 4.0
- **component_count**: 290
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.15
- **file_complexities**: 10 entry(ies)
- **files_analyzed**: 1328
- **fitness_passed**: False
- **fitness_violation_count**: 2
- **framework**: Go Service
- **import_edges**: 73 entry(ies)
- **loc**: 555831
- **max_cognitive_complexity**: 39
- **max_cyclomatic_complexity**: 35
- **sloc**: 499475
- **test_file_count**: 973

# Architecture: argoproj/argo-workflows

## Context
- **Repository**: `argoproj/argo-workflows`
- **SHA**: `84d494489c5124e3a72f721d9cbffad908525169`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — argoproj/argo-workflows
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["argoproj/argo-workflows (290 components)"]):::atlasRoot
    subgraph sg_dir_0_cmd["cmd (140)"]
      direction TB
      dir_0_cmd["cmd (140)"]:::atlasCategory
      sub_0_0_argo["argo (101)"]:::atlasWorkflow
      dir_0_cmd --> sub_0_0_argo
      sub_0_1_argoexec["argoexec (38)"]:::atlasWorkflow
      dir_0_cmd --> sub_0_1_argoexec
      sub_0_2_workflow_controller["workflow-controller (1)"]:::atlasWorkflow
      dir_0_cmd --> sub_0_2_workflow_controller
    end
    repo_root --> dir_0_cmd
    subgraph sg_dir_1_pkg["pkg (44)"]
      direction TB
      dir_1_pkg["pkg (44)"]:::atlasCategory
      sub_1_0_apiclient["apiclient (27)"]:::atlasWorkflow
      dir_1_pkg --> sub_1_0_apiclient
      sub_1_1_apiclient_eventsource["apiclient/eventsource (4)"]:::atlasWorkflow
      dir_1_pkg --> sub_1_1_apiclient_eventsource
      sub_1_2_apiclient_artifact["apiclient/artifact (3)"]:::atlasWorkflow
      dir_1_pkg --> sub_1_2_apiclient_artifact
      sub_1_more["+4 more submodules (10)"]:::atlasMore
      dir_1_pkg --> sub_1_more
    end
    repo_root --> dir_1_pkg
    subgraph sg_dir_2_manifests["manifests (38)"]
      direction TB
      dir_2_manifests["manifests (38)"]:::atlasCategory
      sub_2_0_base["base (27)"]:::atlasWorkflow
      dir_2_manifests --> sub_2_0_base
      sub_2_1_cluster_install_no_crds["cluster-install-no-crds (10)"]:::atlasWorkflow
      dir_2_manifests --> sub_2_1_cluster_install_no_crds
      sub_2_2_cluster_install["cluster-install (1)"]:::atlasWorkflow
      dir_2_manifests --> sub_2_2_cluster_install
    end
    repo_root --> dir_2_manifests
    subgraph sg_dir_3_hack["hack (28)"]
      direction TB
      dir_3_hack["hack (28)"]:::atlasCategory
      sub_3_0_docs["docs (7)"]:::atlasWorkflow
      dir_3_hack --> sub_3_0_docs
      sub_3_1_api["api (6)"]:::atlasWorkflow
      dir_3_hack --> sub_3_1_api
      sub_3_2_featuregen["featuregen (5)"]:::atlasWorkflow
      dir_3_hack --> sub_3_2_featuregen
      sub_3_more["+5 more submodules (10)"]:::atlasMore
      dir_3_hack --> sub_3_more
    end
    repo_root --> dir_3_hack
    subgraph sg_dir_4_persist["persist (16)"]
      direction TB
      dir_4_persist["persist (16)"]:::atlasCategory
      sub_4_0_sqldb["sqldb (14)"]:::atlasWorkflow
      dir_4_persist --> sub_4_0_sqldb
      sub_4_1_sqldb_mocks["sqldb/mocks (2)"]:::atlasWorkflow
      dir_4_persist --> sub_4_1_sqldb_mocks
    end
    repo_root --> dir_4_persist
    dir_other_modules["+7 more modules (24)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 290 across 12 module group(s):

- **Module `cmd`** (140 components — module: 140)
- **Module `pkg`** (44 components — module: 44)
- **Module `manifests`** (38 components — module: 38)
- **Module `hack`** (28 components — module: 28)
- **Module `persist`** (16 components — module: 16)
- **Module `config`** (15 components — module: 15)
- **Module `examples`** (3 components — module: 3)
- **Module `errors`** (2 components — module: 2)
- **Module `(root)`** (1 components — module: 1)
- **Module `.github`** (1 components — MODULE: 1)
- **Module `api`** (1 components — module: 1)
- **Module `dev`** (1 components — MODULE: 1)

- **MockWriter** (`cmd/argo/lint/mocks/MockWriter.go`): module
- **OffloadNodeStatusRepo** (`persist/sqldb/mocks/OffloadNodeStatusRepo.go`): module
- **WorkflowArchive** (`persist/sqldb/mocks/WorkflowArchive.go`): module
- **abstract-intermediary** (`pkg/apiclient/abstract-intermediary.go`): module
- **agent** (`cmd/argoexec/commands/agent.go`): module
- **apiclient** (`pkg/apiclient/apiclient.go`): module
- **apiclient_test** (`pkg/apiclient/apiclient_test.go`): module
- **archived-workflows-service-client** (`pkg/apiclient/http1/archived-workflows-service-client.go`): module
- **archived_workflow_labels** (`persist/sqldb/archived_workflow_labels.go`): module
- **archived_workflow_labels_test** (`persist/sqldb/archived_workflow_labels_test.go`): module
- **argo-kube-client** (`pkg/apiclient/argo-kube-client.go`): module
- **argo-kube-cluster-workflow-template-service-client** (`pkg/apiclient/argo-kube-cluster-workflow-template-service-client.go`): module
- **argo-kube-cron-workflow-service-client** (`pkg/apiclient/argo-kube-cron-workflow-service-client.go`): module
- **argo-kube-sync-service-client** (`pkg/apiclient/argo-kube-sync-service-client.go`): module
- **argo-kube-workflow-service-client** (`pkg/apiclient/argo-kube-workflow-service-client.go`): module
- **argo-kube-workflow-template-service-client** (`pkg/apiclient/argo-kube-workflow-template-service-client.go`): module
- **argo-server-client** (`pkg/apiclient/argo-server-client.go`): module
- **argo-server-clusterole** (`manifests/cluster-install-no-crds/argo-server-rbac/argo-server-clusterole.yaml`): module
- **argo-server-clusterolebinding** (`manifests/cluster-install-no-crds/argo-server-rbac/argo-server-clusterolebinding.yaml`): module
- **argo-server-deployment** (`manifests/base/argo-server/argo-server-deployment.yaml`): module
- **argo-server-opts** (`pkg/apiclient/argo-server-opts.go`): module
- **argo-server-opts_test** (`pkg/apiclient/argo-server-opts_test.go`): module
- **argo-server-sa** (`manifests/base/argo-server/argo-server-sa.yaml`): module
- **argo-server-service** (`manifests/base/argo-server/argo-server-service.yaml`): module
- **argo-workflows** (`dev/nix/package.json`): MODULE
- **argoproj.io_clusterworkflowtemplates** (`manifests/base/crds/full/argoproj.io_clusterworkflowtemplates.yaml`): module
- **argoproj.io_clusterworkflowtemplates** (`manifests/base/crds/minimal/argoproj.io_clusterworkflowtemplates.yaml`): module
- **argoproj.io_cronworkflows** (`manifests/base/crds/full/argoproj.io_cronworkflows.yaml`): module
- **argoproj.io_cronworkflows** (`manifests/base/crds/minimal/argoproj.io_cronworkflows.yaml`): module
- **argoproj.io_workflowartifactgctasks** (`manifests/base/crds/full/argoproj.io_workflowartifactgctasks.yaml`): module
- **argoproj.io_workflowartifactgctasks** (`manifests/base/crds/minimal/argoproj.io_workflowartifactgctasks.yaml`): module
- **argoproj.io_workfloweventbindings** (`manifests/base/crds/full/argoproj.io_workfloweventbindings.yaml`): module
- **argoproj.io_workfloweventbindings** (`manifests/base/crds/minimal/argoproj.io_workfloweventbindings.yaml`): module
- **argoproj.io_workflows** (`manifests/base/crds/full/argoproj.io_workflows.yaml`): module
- **argoproj.io_workflows** (`manifests/base/crds/minimal/argoproj.io_workflows.yaml`): module
- **argoproj.io_workflowtaskresults** (`manifests/base/crds/full/argoproj.io_workflowtaskresults.yaml`): module
- **argoproj.io_workflowtaskresults** (`manifests/base/crds/minimal/argoproj.io_workflowtaskresults.yaml`): module
- **argoproj.io_workflowtasksets** (`manifests/base/crds/full/argoproj.io_workflowtasksets.yaml`): module
- **argoproj.io_workflowtasksets** (`manifests/base/crds/minimal/argoproj.io_workflowtasksets.yaml`): module
- **argoproj.io_workflowtemplates** (`manifests/base/crds/full/argoproj.io_workflowtemplates.yaml`): module
- **argoproj.io_workflowtemplates** (`manifests/base/crds/minimal/argoproj.io_workflowtemplates.yaml`): module
- **artifact.pb** (`pkg/apiclient/artifact/artifact.pb.go`): module
- **artifact.pb.gw** (`pkg/apiclient/artifact/artifact.pb.gw.go`): module
- **artifact_grpc.pb** (`pkg/apiclient/artifact/artifact_grpc.pb.go`): module
- **artifact_plugin_init** (`cmd/argoexec/commands/artifact_plugin_init.go`): module
- **artifact_plugin_sidecar** (`cmd/argoexec/commands/artifact_plugin_sidecar.go`): module
- **backfill** (`cmd/argo/commands/cron/backfill.go`): module
- **backfill_nodes** (`persist/sqldb/backfill_nodes.go`): module
- **build** (`cmd/argo/commands/executorplugin/build.go`): module
- **cli** (`hack/docs/cli.go`): module
- **cluster-workflow-template.pb** (`pkg/apiclient/clusterworkflowtemplate/cluster-workflow-template.pb.go`): module
- **cluster-workflow-template.pb.gw** (`pkg/apiclient/clusterworkflowtemplate/cluster-workflow-template.pb.gw.go`): module
- **cluster-workflow-template_grpc.pb** (`pkg/apiclient/clusterworkflowtemplate/cluster-workflow-template_grpc.pb.go`): module
- **common** (`cmd/argo/commands/common/common.go`): module
- **common_test** (`cmd/argo/commands/common/common_test.go`): module
- **completion** (`cmd/argo/commands/completion.go`): module
- **components** (`hack/featuregen/components.go`): module
- **config** (`config/config.go`): module
- **config** (`hack/proto-export/config.go`): module
- **config_test** (`config/config_test.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (49.65/100)
- **Technical Debt Score**: 50.35
- **Estimated Remediation Effort**: 73.12h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 70.78 | 0.20 | avg_cc=4.00, max_cc=35, duplication=0.15%, dead_code=0 |
| Dependency Health | `A` | 99.64 | 0.15 | dependencies=845, outdated=0, vulnerable=6, has_lockfile=True |
| Maintainability | `D` | 63.00 | 0.15 | avg_cognitive=3.32, max_cognitive=39, fitness_violations=2, oversized_files=0 |
| Pipeline Health | `F` | 4.00 | 0.15 | workflows=18, operational_antipatterns=28, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=21, secrets=5, pipeline_security_findings=9 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (39.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (35.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 845 | **Vulnerabilities**: 21 | **Secrets**: 5

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.30.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4v9v-hfq4-rm2v`** `webpack-dev-server` `5.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.22.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-62q4-447f-wv8h`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-79cf-xcqc-c78w`** `webpack-dev-server` `5.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8fgc-7cc6-rx7x`** `webpack` `5.104.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9jgg-88mc-972h`** `webpack-dev-server` `5.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9xwg-3r6f-jcx2`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f5vj-f2hx-8m93`** `webpack-dev-server` `5.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gm37-52c6-37mw`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jh85-wwv9-24hv`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m28w-2pqf-7qgj`** `webpack-dev-server` `5.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mx8g-39q3-5c79`** `webpack-dev-server` `5.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r6h4-mm7h-8pmq`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xvg9-69gf-fjrf`** `mkdocs-material` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-1824`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-1825`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-2999`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-3609`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-3654`** `pymdown-extensions` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-3864`** `mkdocs-material` `` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `manifests/components/sso/dex/dex-cm.yaml:62` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `manifests/quick-start/base/httpbin/my-httpbin-cred-secret.yaml:46` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/auth/serviceaccount/claims_test.go:13` (`const token = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/auth/serviceaccount/claims_test.go:19` (`const token2 = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/e2e/azure/deploy-azurite.yaml:9` (`account-access-key: RWJ5***REDACTED***`)

### Inventory Sample
- `io.argoproj.workflow:argo-client-java` `0.0.0-SNAPSHOT` (Maven, `sdks/java/tests/pom.xml`)
- `junit:junit` `4.13.2` (Maven, `sdks/java/tests/pom.xml`)
- `mkdocs-material` `*` (PyPI, `docs/requirements.txt`)
- `mkdocs-redirects` `*` (PyPI, `docs/requirements.txt`)
- `properdocs` `1.6.7` (PyPI, `docs/requirements.txt`)
- `pymdown-extensions` `*` (PyPI, `docs/requirements.txt`)
- `cloud.google.com/go/storage` `1.71.1` (golang, `go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/azcore` `1.24.1` (golang, `go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/azidentity` `1.15.0` (golang, `go.mod`)
- `github.com/Azure/azure-sdk-for-go/sdk/storage/azblob` `1.8.4` (golang, `go.mod`)
- `github.com/Knetic/govaluate` `3.0.1-0.20250325060307-7625b7f8c03d+incompatible` (golang, `go.mod`)
- `github.com/Masterminds/sprig/v3` `3.3.0` (golang, `go.mod`)
- `github.com/TwiN/go-color` `1.4.1` (golang, `go.mod`)
- `github.com/XSAM/otelsql` `0.44.0` (golang, `go.mod`)
- `github.com/alibabacloud-go/tea` `1.5.4` (golang, `go.mod`)
- `github.com/aliyun/aliyun-oss-go-sdk` `3.0.2+incompatible` (golang, `go.mod`)
- `github.com/aliyun/credentials-go` `1.4.14` (golang, `go.mod`)
- `github.com/andybalholm/brotli` `1.3.0` (golang, `go.mod`)
- `github.com/argoproj/argo-events` `1.9.13` (golang, `go.mod`)
- `github.com/argoproj/argo-workflows/v4` `4.1.7` (golang, `sdks/go/alternate_auth/go.mod`)
- `github.com/argoproj/argo-workflows/v4` `4.1.7` (golang, `sdks/go/basic-workflow/go.mod`)
- `github.com/argoproj/argo-workflows/v4` `4.1.7` (golang, `sdks/go/grpc-client/go.mod`)
- `github.com/argoproj/argo-workflows/v4` `4.1.7` (golang, `sdks/go/watch-workflow/go.mod`)
- `github.com/argoproj/argo-workflows/v4` `4.1.7` (golang, `sdks/go/workflow-template/go.mod`)
- `github.com/argoproj/pkg` `0.13.7-0.20250123033407-65f2d4777bfd` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/config` `1.33.30` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.11` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/feature/rds/auth` `1.7.16` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go-v2/service/sts` `1.56.1` (golang, `go.mod`)
- `github.com/blushft/go-diagrams` `0.0.0-20250322201119-d91ac4ca5de4` (golang, `go.mod`)
- ... (+815 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__devcontainer_builder[".devcontainer/builder"]:::atlasCategory
        mod__github_pr_readiness[".github/pr-readiness"]:::atlasCategory
        mod__oss_scanner[".oss-scanner"]:::atlasCategory
        mod_3b3396ee_629b_494c_a757_3d5dada4a116["3b3396ee-629b-494c-a757-3d5dada4a116"]:::atlasCategory
        mod_dev_nix["dev/nix"]:::atlasCategory
        mod_docs["docs"]:::atlasCategory
        mod_manifests_base_argo_server["manifests/base/argo-server"]:::atlasCategory
        mod_manifests_base_crds_full["manifests/base/crds/full"]:::atlasCategory
        mod_manifests_base_workflow_controller["manifests/base/workflow-controller"]:::atlasCategory
        mod_manifests_components_sso_dex["manifests/components/sso/dex"]:::atlasCategory
        mod_manifests_quick_start_base["manifests/quick-start/base"]:::atlasCategory
        mod_sdks_java_tests["sdks/java/tests"]:::atlasCategory
        mod_test_e2e_images_argosay_v1["test/e2e/images/argosay/v1"]:::atlasCategory
        mod_test_e2e_images_argosay_v2["test/e2e/images/argosay/v2"]:::atlasCategory
        mod_test_e2e_manifests_components_base["test/e2e/manifests/components/base"]:::atlasCategory
        mod_ui["ui"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__devcontainer_builder_Dockerfile[".devcontainer/builder/Dockerfile"]:::atlasWorkflow
        art__oss_scanner_Dockerfile[".oss-scanner/Dockerfile"]:::atlasWorkflow
        art__oss_scanner_Dockerfile_dockerignore[".oss-scanner/Dockerfile.dockerignore"]:::atlasWorkflow
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_Dockerfile_windows["Dockerfile.windows"]:::atlasWorkflow
        art_test_e2e_images_argosay_v1_Dockerfile["test/e2e/images/argosay/v1/Dockerfile"]:::atlasWorkflow
        art_test_e2e_images_argosay_v2_Dockerfile["test/e2e/images/argosay/v2/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_cherry_pick_single_yml_cherry_pick["cherry-pick-single.yml#cherry-pick"]:::atlasJob
        job_ci_build_yaml_e2e_tests["ci-build.yaml#e2e-tests"]:::atlasJob
        job_ci_build_yaml_e2e_tests_composite_result["ci-build.yaml#e2e-tests-composite-result"]:::atlasJob
        job_ci_build_yaml_e2e_ui["ci-build.yaml#e2e-ui"]:::atlasJob
        job_ci_build_yaml_tests_windows["ci-build.yaml#tests-windows"]:::atlasJob
        job_ci_build_yaml_ui["ci-build.yaml#ui"]:::atlasJob
        job_devcontainer_yaml_build["devcontainer.yaml#build"]:::atlasJob
        job_docs_yaml_docs["docs.yaml#docs"]:::atlasJob
        job_pr_feature_yaml_feature_pr_handling["pr-feature.yaml#feature-pr-handling"]:::atlasJob
        job_pr_readiness_test_yaml_test["pr-readiness-test.yaml#test"]:::atlasJob
        job_release_yaml_build_linux["release.yaml#build-linux"]:::atlasJob
        job_release_yaml_build_ui["release.yaml#build-ui"]:::atlasJob
        job_release_yaml_build_windows["release.yaml#build-windows"]:::atlasJob
        job_release_yaml_publish_release["release.yaml#publish-release"]:::atlasJob
        job_retest_yaml_retest["retest.yaml#retest"]:::atlasJob
        job_sdks_yaml_sdks["sdks.yaml#sdks"]:::atlasJob
        job_snyk_yml_golang["snyk.yml#golang"]:::atlasJob
        job_snyk_yml_node["snyk.yml#node"]:::atlasJob
        job_update_gomod2nix_yml_gomod2nix["update-gomod2nix.yml#gomod2nix"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_kubernetes["kubernetes"]:::atlasTarget
        env_maven_central["maven-central"]:::atlasTarget
    end
    job_ci_build_yaml_e2e_tests -->|DEPLOYS_TO| env_kubernetes
    job_sdks_yaml_sdks -->|DEPLOYS_TO| env_maven_central
    mod__devcontainer_builder -->|PACKAGED_BY| art__devcontainer_builder_Dockerfile
    mod__devcontainer_builder -->|PACKAGED_BY| art_Dockerfile
    mod__devcontainer_builder -->|PACKAGED_BY| art_Dockerfile_windows
    mod__github_pr_readiness -->|BUILT_BY| job_pr_readiness_test_yaml_test
    mod__oss_scanner -->|PACKAGED_BY| art__oss_scanner_Dockerfile
    mod__oss_scanner -->|PACKAGED_BY| art__oss_scanner_Dockerfile_dockerignore
    mod_3b3396ee_629b_494c_a757_3d5dada4a116 -->|BUILT_BY| job_release_yaml_build_linux
    mod_3b3396ee_629b_494c_a757_3d5dada4a116 -->|BUILT_BY| job_release_yaml_build_windows
    mod_3b3396ee_629b_494c_a757_3d5dada4a116 -->|PACKAGED_BY| art_Dockerfile
    mod_3b3396ee_629b_494c_a757_3d5dada4a116 -->|PACKAGED_BY| art_Dockerfile_windows
    mod_dev_nix -->|BUILT_BY| job_update_gomod2nix_yml_gomod2nix
    mod_docs -->|BUILT_BY| job_docs_yaml_docs
    mod_docs -->|BUILT_BY| job_pr_feature_yaml_feature_pr_handling
    mod_docs -->|PACKAGED_BY| art__devcontainer_builder_Dockerfile
    mod_docs -->|PACKAGED_BY| art__oss_scanner_Dockerfile_dockerignore
    mod_manifests_base_argo_server -->|PACKAGED_BY| art__oss_scanner_Dockerfile
    mod_manifests_base_crds_full -->|PACKAGED_BY| art_Dockerfile
    mod_manifests_base_workflow_controller -->|PACKAGED_BY| art__oss_scanner_Dockerfile
    mod_manifests_base_workflow_controller -->|PACKAGED_BY| art_Dockerfile
    mod_manifests_components_sso_dex -->|PACKAGED_BY| art__oss_scanner_Dockerfile
    mod_manifests_components_sso_dex -->|PACKAGED_BY| art_Dockerfile
    mod_manifests_quick_start_base -->|PACKAGED_BY| art__devcontainer_builder_Dockerfile
    mod_manifests_quick_start_base -->|PACKAGED_BY| art__oss_scanner_Dockerfile
    mod_manifests_quick_start_base -->|PACKAGED_BY| art_Dockerfile
    mod_manifests_quick_start_base -->|PACKAGED_BY| art_Dockerfile_windows
    mod_manifests_quick_start_base -->|PACKAGED_BY| art_test_e2e_images_argosay_v1_Dockerfile
    mod_sdks_java_tests -->|PACKAGED_BY| art__oss_scanner_Dockerfile
    mod_test_e2e_images_argosay_v1 -->|PACKAGED_BY| art_Dockerfile
    mod_test_e2e_images_argosay_v1 -->|PACKAGED_BY| art_test_e2e_images_argosay_v1_Dockerfile
    mod_test_e2e_images_argosay_v1 -->|PACKAGED_BY| art_test_e2e_images_argosay_v2_Dockerfile
    mod_test_e2e_images_argosay_v2 -->|PACKAGED_BY| art_test_e2e_images_argosay_v2_Dockerfile
    mod_test_e2e_manifests_components_base -->|PACKAGED_BY| art__devcontainer_builder_Dockerfile
    mod_test_e2e_manifests_components_base -->|PACKAGED_BY| art__oss_scanner_Dockerfile
    mod_test_e2e_manifests_components_base -->|PACKAGED_BY| art_Dockerfile
    mod_test_e2e_manifests_components_base -->|PACKAGED_BY| art_Dockerfile_windows
    mod_test_e2e_manifests_components_base -->|PACKAGED_BY| art_test_e2e_images_argosay_v1_Dockerfile
    mod_ui -->|BUILT_BY| job_cherry_pick_single_yml_cherry_pick
    mod_ui -->|BUILT_BY| job_ci_build_yaml_e2e_tests
    mod_ui -->|BUILT_BY| job_ci_build_yaml_e2e_tests_composite_result
    mod_ui -->|BUILT_BY| job_ci_build_yaml_e2e_ui
    mod_ui -->|BUILT_BY| job_ci_build_yaml_tests_windows
    mod_ui -->|BUILT_BY| job_ci_build_yaml_ui
    mod_ui -->|BUILT_BY| job_devcontainer_yaml_build
    mod_ui -->|BUILT_BY| job_release_yaml_build_linux
    mod_ui -->|BUILT_BY| job_release_yaml_build_ui
    mod_ui -->|BUILT_BY| job_retest_yaml_retest
    mod_ui -->|BUILT_BY| job_snyk_yml_golang
    mod_ui -->|BUILT_BY| job_snyk_yml_node
    mod_ui -->|DEPLOYED_BY| job_release_yaml_build_windows
    mod_ui -->|DEPLOYED_BY| job_release_yaml_publish_release
    mod_ui -->|PACKAGED_BY| art__devcontainer_builder_Dockerfile
    mod_ui -->|PACKAGED_BY| art__oss_scanner_Dockerfile
    mod_ui -->|PACKAGED_BY| art__oss_scanner_Dockerfile_dockerignore
    mod_ui -->|PACKAGED_BY| art_Dockerfile
    mod_ui -->|PACKAGED_BY| art_Dockerfile_windows
    art_Dockerfile -->|DEPLOYED_BY| job_release_yaml_build_windows
    art_Dockerfile_windows -->|BUILT_BY| job_release_yaml_build_windows
    art_Dockerfile_windows -->|DEPLOYED_BY| job_release_yaml_build_windows
```

- `ci-build.yaml#e2e-tests` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `sdks.yaml#sdks` (ci_job) --[DEPLOYS_TO]--> `maven-central` (environment)
- `.devcontainer/builder` (code_module) --[PACKAGED_BY]--> `.devcontainer/builder/Dockerfile` (container)
- `.devcontainer/builder` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `.devcontainer/builder` (code_module) --[PACKAGED_BY]--> `Dockerfile.windows` (container)
- `.github/pr-readiness` (code_module) --[BUILT_BY]--> `pr-readiness-test.yaml#test` (ci_job)
- `.oss-scanner` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile` (container)
- `.oss-scanner` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile.dockerignore` (container)
- `3b3396ee-629b-494c-a757-3d5dada4a116` (code_module) --[BUILT_BY]--> `release.yaml#build-linux` (ci_job)
- `3b3396ee-629b-494c-a757-3d5dada4a116` (code_module) --[BUILT_BY]--> `release.yaml#build-windows` (ci_job)
- `3b3396ee-629b-494c-a757-3d5dada4a116` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `3b3396ee-629b-494c-a757-3d5dada4a116` (code_module) --[PACKAGED_BY]--> `Dockerfile.windows` (container)
- `dev/nix` (code_module) --[BUILT_BY]--> `update-gomod2nix.yml#gomod2nix` (ci_job)
- `docs` (code_module) --[BUILT_BY]--> `docs.yaml#docs` (ci_job)
- `docs` (code_module) --[BUILT_BY]--> `pr-feature.yaml#feature-pr-handling` (ci_job)
- `docs` (code_module) --[PACKAGED_BY]--> `.devcontainer/builder/Dockerfile` (container)
- `docs` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile.dockerignore` (container)
- `manifests/base/argo-server` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile` (container)
- `manifests/base/crds/full` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `manifests/base/workflow-controller` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile` (container)
- `manifests/base/workflow-controller` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `manifests/components/sso/dex` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile` (container)
- `manifests/components/sso/dex` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `manifests/quick-start/base` (code_module) --[PACKAGED_BY]--> `.devcontainer/builder/Dockerfile` (container)
- `manifests/quick-start/base` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile` (container)
- `manifests/quick-start/base` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `manifests/quick-start/base` (code_module) --[PACKAGED_BY]--> `Dockerfile.windows` (container)
- `manifests/quick-start/base` (code_module) --[PACKAGED_BY]--> `test/e2e/images/argosay/v1/Dockerfile` (container)
- `sdks/java/tests` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile` (container)
- `test/e2e/images/argosay/v1` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `test/e2e/images/argosay/v1` (code_module) --[PACKAGED_BY]--> `test/e2e/images/argosay/v1/Dockerfile` (container)
- `test/e2e/images/argosay/v1` (code_module) --[PACKAGED_BY]--> `test/e2e/images/argosay/v2/Dockerfile` (container)
- `test/e2e/images/argosay/v2` (code_module) --[PACKAGED_BY]--> `test/e2e/images/argosay/v2/Dockerfile` (container)
- `test/e2e/manifests/components/base` (code_module) --[PACKAGED_BY]--> `.devcontainer/builder/Dockerfile` (container)
- `test/e2e/manifests/components/base` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile` (container)
- `test/e2e/manifests/components/base` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `test/e2e/manifests/components/base` (code_module) --[PACKAGED_BY]--> `Dockerfile.windows` (container)
- `test/e2e/manifests/components/base` (code_module) --[PACKAGED_BY]--> `test/e2e/images/argosay/v1/Dockerfile` (container)
- `ui` (code_module) --[BUILT_BY]--> `cherry-pick-single.yml#cherry-pick` (ci_job)
- `ui` (code_module) --[BUILT_BY]--> `ci-build.yaml#e2e-tests` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — argoproj/argo-workflows
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["argoproj/argo-workflows (18 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (12 workflows · 22 jobs)"]
    direction TB
    subgraph sg_wf_0_Changelog["Changelog (1 jobs)"]
      direction TB
      wf_0_Changelog(["Trigger: Changelog"]):::atlasWorkflow
      job_0_generate_changelog["generate_changelog"]:::atlasJob
      wf_0_Changelog --> job_0_generate_changelog
    end
    pipeline_root --> wf_0_Changelog
    subgraph sg_wf_2_Cherry_Pick["Cherry Pick (2 jobs)"]
      direction TB
      wf_2_Cherry_Pick(["Trigger: Cherry Pick"]):::atlasWorkflow
      job_2_find_labels["find-labels"]:::atlasJob
      job_2_cherry_pick["cherry-pick"]:::atlasJob
      wf_2_Cherry_Pick --> job_2_find_labels
      job_2_find_labels --> job_2_cherry_pick
    end
    pipeline_root --> wf_2_Cherry_Pick
    subgraph sg_wf_3_CI["CI (10 jobs)"]
      direction TB
      wf_3_CI(["Trigger: CI"]):::atlasWorkflow
      job_3_changed_files["changed-files"]:::atlasJob
      job_3_tests["tests"]:::atlasJob
      job_3_tests_windows["tests-windows"]:::atlasJob
      wf_3_CI --> job_3_changed_files
      job_3_changed_files --> job_3_tests
      job_3_changed_files --> job_3_tests_windows
    end
    pipeline_root --> wf_3_CI
    subgraph sg_wf_13_Detect_and_Trigger_Retest["Detect and Trigger Retest (1 jobs)"]
      direction TB
      wf_13_Detect_and_Trigger_Retest(["Trigger: Detect and Trigger Retest"]):::atlasWorkflow
      job_13_retest["retest"]:::atlasJob
      wf_13_Detect_and_Trigger_Retest --> job_13_retest
    end
    pipeline_root --> wf_13_Detect_and_Trigger_Retest
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_14_SDKs["SDKs (1 jobs)"]
      direction TB
      wf_14_SDKs(["Trigger: SDKs"]):::atlasWorkflow
      job_14_sdks["sdks"]:::atlasJob
      wf_14_SDKs --> job_14_sdks
    end
    pipeline_root --> wf_14_SDKs
    subgraph sg_wf_15_Snyk["Snyk (2 jobs)"]
      direction TB
      wf_15_Snyk(["Trigger: Snyk"]):::atlasWorkflow
      job_15_golang["golang"]:::atlasJob
      job_15_node["node"]:::atlasJob
      wf_15_Snyk --> job_15_golang
      wf_15_Snyk --> job_15_node
    end
    pipeline_root --> wf_15_Snyk
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_4_Approve_and_enable_auto_merge_for_dependabot["Approve and enable auto-merge for dependabot (1 jobs)"]
      direction TB
      wf_4_Approve_and_enable_auto_merge_for_dependabot(["Trigger: Approve and enable auto-merge for dependabot"]):::atlasWorkflow
      job_4_review["review"]:::atlasJob
      wf_4_Approve_and_enable_auto_merge_for_dependabot --> job_4_review
    end
    pipeline_root --> wf_4_Approve_and_enable_auto_merge_for_dependabot
    subgraph sg_wf_16_Mark_stale_issues_and_pull_requests["Mark stale issues and pull requests (1 jobs)"]
      direction TB
      wf_16_Mark_stale_issues_and_pull_requests(["Trigger: Mark stale issues and pull requests"]):::atlasWorkflow
      job_16_stale["stale"]:::atlasJob
      wf_16_Mark_stale_issues_and_pull_requests --> job_16_stale
    end
    pipeline_root --> wf_16_Mark_stale_issues_and_pull_requests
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
  subgraph sg_grp_4_Release___Deploy["Release & Deploy (1 workflows · 8 jobs)"]
    direction TB
    subgraph sg_wf_11_Release["Release (8 jobs)"]
      direction TB
      wf_11_Release(["Trigger: Release"]):::atlasWorkflow
      job_11_build_linux["build-linux"]:::atlasJob
      job_11_build_windows["build-windows"]:::atlasJob
      job_11_push_images["push-images"]:::atlasJob
      wf_11_Release --> job_11_build_linux
      wf_11_Release --> job_11_build_windows
      job_11_build_linux --> job_11_push_images
      job_11_build_windows --> job_11_push_images
    end
    pipeline_root --> wf_11_Release
  end
  wf_more["+8 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
