---
title: Architecture — supabase/postgres
description: Arc42 and Pipeline report for supabase/postgres
---

# Repository Architecture Analysis: supabase/postgres

## Metadata
- **SHA**: `133d1efa1a85dca4d7e7f13621b369bb3150c76b`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 54
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 54
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 6363
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 4741
- **test_file_count**: 369

# Architecture: supabase/postgres

## Context
- **Repository**: `supabase/postgres`
- **SHA**: `133d1efa1a85dca4d7e7f13621b369bb3150c76b`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — supabase/postgres
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["supabase/postgres (54 components)"]):::atlasRoot
    subgraph sg_dir_0_nix_packages_supascan["nix/packages/supascan (38)"]
      direction TB
      dir_0_nix_packages_supascan["nix/packages/supascan (38)"]:::atlasCategory
      sub_0_0_internal["internal (32)"]:::atlasWorkflow
      dir_0_nix_packages_supascan --> sub_0_0_internal
      sub_0_1_cmd["cmd (6)"]:::atlasWorkflow
      dir_0_nix_packages_supascan --> sub_0_1_cmd
    end
    repo_root --> dir_0_nix_packages_supascan
    subgraph sg_dir_1_nix_packages_pg_startup_profiler["nix/packages/pg-startup-profiler (16)"]
      direction TB
      dir_1_nix_packages_pg_startup_profiler["nix/packages/pg-startup-profiler (16)"]:::atlasCategory
      sub_1_0_internal["internal (14)"]:::atlasWorkflow
      dir_1_nix_packages_pg_startup_profiler --> sub_1_0_internal
      sub_1_1_cmd["cmd (2)"]:::atlasWorkflow
      dir_1_nix_packages_pg_startup_profiler --> sub_1_1_cmd
    end
    repo_root --> dir_1_nix_packages_pg_startup_profiler
```

## Component Details
- **main** (`nix/packages/pg-startup-profiler/cmd/pg-startup-profiler/main.go`): module
- **profile** (`nix/packages/pg-startup-profiler/cmd/pg-startup-profiler/profile.go`): module
- **client** (`nix/packages/pg-startup-profiler/internal/docker/client.go`): module
- **client_test** (`nix/packages/pg-startup-profiler/internal/docker/client_test.go`): module
- **tracer** (`nix/packages/pg-startup-profiler/internal/ebpf/tracer.go`): module
- **tracer_stub** (`nix/packages/pg-startup-profiler/internal/ebpf/tracer_stub.go`): module
- **logger** (`nix/packages/pg-startup-profiler/internal/logger/logger.go`): module
- **parser** (`nix/packages/pg-startup-profiler/internal/logs/parser.go`): module
- **parser_test** (`nix/packages/pg-startup-profiler/internal/logs/parser_test.go`): module
- **json** (`nix/packages/pg-startup-profiler/internal/report/json.go`): module
- **table** (`nix/packages/pg-startup-profiler/internal/report/table.go`): module
- **timeline** (`nix/packages/pg-startup-profiler/internal/report/timeline.go`): module
- **timeline_test** (`nix/packages/pg-startup-profiler/internal/report/timeline_test.go`): module
- **default** (`nix/packages/pg-startup-profiler/internal/rules/default.go`): module
- **rules** (`nix/packages/pg-startup-profiler/internal/rules/rules.go`): module
- **rules_test** (`nix/packages/pg-startup-profiler/internal/rules/rules_test.go`): module
- **genspec** (`nix/packages/supascan/cmd/supascan/genspec.go`): module
- **main** (`nix/packages/supascan/cmd/supascan/main.go`): module
- **split** (`nix/packages/supascan/cmd/supascan/split.go`): module
- **split_test** (`nix/packages/supascan/cmd/supascan/split_test.go`): module
- **validate** (`nix/packages/supascan/cmd/supascan/validate.go`): module
- **validate_test** (`nix/packages/supascan/cmd/supascan/validate_test.go`): module
- **defaults** (`nix/packages/supascan/internal/config/defaults.go`): module
- **loader** (`nix/packages/supascan/internal/config/loader.go`): module
- **loader_test** (`nix/packages/supascan/internal/config/loader_test.go`): module
- **logger** (`nix/packages/supascan/internal/logger/logger.go`): module
- **commands** (`nix/packages/supascan/internal/scanners/commands.go`): module
- **commands_test** (`nix/packages/supascan/internal/scanners/commands_test.go`): module
- **files** (`nix/packages/supascan/internal/scanners/files.go`): module
- **files_test** (`nix/packages/supascan/internal/scanners/files_test.go`): module
- **groups** (`nix/packages/supascan/internal/scanners/groups.go`): module
- **groups_test** (`nix/packages/supascan/internal/scanners/groups_test.go`): module
- **kernel_params** (`nix/packages/supascan/internal/scanners/kernel_params.go`): module
- **kernel_params_test** (`nix/packages/supascan/internal/scanners/kernel_params_test.go`): module
- **mounts** (`nix/packages/supascan/internal/scanners/mounts.go`): module
- **mounts_test** (`nix/packages/supascan/internal/scanners/mounts_test.go`): module
- **packages** (`nix/packages/supascan/internal/scanners/packages.go`): module
- **packages_test** (`nix/packages/supascan/internal/scanners/packages_test.go`): module
- **ports** (`nix/packages/supascan/internal/scanners/ports.go`): module
- **ports_test** (`nix/packages/supascan/internal/scanners/ports_test.go`): module
- **processes** (`nix/packages/supascan/internal/scanners/processes.go`): module
- **processes_test** (`nix/packages/supascan/internal/scanners/processes_test.go`): module
- **scanner** (`nix/packages/supascan/internal/scanners/scanner.go`): module
- **scanner_test** (`nix/packages/supascan/internal/scanners/scanner_test.go`): module
- **services** (`nix/packages/supascan/internal/scanners/services.go`): module
- **services_test** (`nix/packages/supascan/internal/scanners/services_test.go`): module
- **users** (`nix/packages/supascan/internal/scanners/users.go`): module
- **users_test** (`nix/packages/supascan/internal/scanners/users_test.go`): module
- **test_helpers** (`nix/packages/supascan/internal/spec/test_helpers.go`): module
- **types** (`nix/packages/supascan/internal/spec/types.go`): module
- **writer** (`nix/packages/supascan/internal/spec/writer.go`): module
- **writer_test** (`nix/packages/supascan/internal/spec/writer_test.go`): module
- **validator** (`nix/packages/supascan/internal/validator/validator.go`): module
- **validator_test** (`nix/packages/supascan/internal/validator/validator_test.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (57.71/100)
- **Technical Debt Score**: 42.29
- **Estimated Remediation Effort**: 263.07h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 81.43 | 0.15 | dependencies=70, outdated=0, vulnerable=5, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=23, operational_antipatterns=61, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=10, secrets=10, pipeline_security_findings=114 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 70 | **Vulnerabilities**: 10 | **Secrets**: 10

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-8wmf-6v46-5gfg`** `go.opentelemetry.io/otel/sdk` `1.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7gw-24fr-5p69`** `go.opentelemetry.io/otel/sdk` `1.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7gw-24fr-5p69`** `go.opentelemetry.io/otel/trace` `1.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5024`** `golang.org/x/sys` `0.42.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5024`** `golang.org/x/sys` `0.30.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-5158`** `go.opentelemetry.io/otel` `1.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6505`** `go.opentelemetry.io/otel/sdk` `1.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6974`** `go.opentelemetry.io/otel/sdk` `1.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6974`** `go.opentelemetry.io/otel/trace` `1.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GO-2026-6975`** `go.opentelemetry.io/otel` `1.43.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `.github/actions/install-nix/setup-nix.sh:34` (`extra-trusted-public-keys = nix-***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `ansible/files/admin_api_scripts/pg_upgrade_scripts/initiate.sh:489` (`extra-trusted-public-keys = nix-***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `nix/packages/build-qemu-image/user-data-cloudimg:6` (`hashed_passwd: "$6$c***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `nix/packages/build-qemu-image/user-data-cloudimg:9` (`hashed_passwd: "$6$c***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `nix/tests/expected/z_15_pgjwt.out:18` (`token := 'eyJh***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `nix/tests/sql/z_15_pgjwt.sql:16` (`token := 'eyJh***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `packer/scripts/provision-common.sh:30` (`extra-trusted-public-keys = nix-***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `testinfra/test_ami_nix.py:148` (`anon_key = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `testinfra/test_ami_nix.py:149` (`service_role_key = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `testinfra/test_ami_nix.py:150` (`supabase_admin_key = "eyJh***REDACTED***"`)

### Inventory Sample
- `github.com/charmbracelet/log` `0.4.2` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/charmbracelet/log` `0.4.2` (golang, `nix/packages/supascan/go.mod`)
- `github.com/containerd/errdefs` `1.0.0` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/moby/moby/api` `1.54.2` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/moby/moby/client` `0.4.1` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/shirou/gopsutil/v3` `3.24.5` (golang, `nix/packages/supascan/go.mod`)
- `github.com/spf13/cobra` `1.8.1` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/spf13/cobra` `1.8.1` (golang, `nix/packages/supascan/go.mod`)
- `gopkg.in/yaml.v3` `3.0.1` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `gopkg.in/yaml.v3` `3.0.1` (golang, `nix/packages/supascan/go.mod`)
- `github.com/Microsoft/go-winio` `0.6.2` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/aymanbagabas/go-osc52/v2` `2.0.1` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/aymanbagabas/go-osc52/v2` `2.0.1` (golang, `nix/packages/supascan/go.mod`)
- `github.com/cespare/xxhash/v2` `2.3.0` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/charmbracelet/colorprofile` `0.2.3-0.20250311203215-f60798e515dc` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/charmbracelet/colorprofile` `0.2.3-0.20250311203215-f60798e515dc` (golang, `nix/packages/supascan/go.mod`)
- `github.com/charmbracelet/lipgloss` `1.1.0` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/charmbracelet/lipgloss` `1.1.0` (golang, `nix/packages/supascan/go.mod`)
- `github.com/charmbracelet/x/ansi` `0.8.0` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/charmbracelet/x/ansi` `0.8.0` (golang, `nix/packages/supascan/go.mod`)
- `github.com/charmbracelet/x/cellbuf` `0.0.13-0.20250311204145-2c3ea96c31dd` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/charmbracelet/x/cellbuf` `0.0.13-0.20250311204145-2c3ea96c31dd` (golang, `nix/packages/supascan/go.mod`)
- `github.com/charmbracelet/x/term` `0.2.1` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/charmbracelet/x/term` `0.2.1` (golang, `nix/packages/supascan/go.mod`)
- `github.com/containerd/errdefs/pkg` `0.3.0` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/distribution/reference` `0.6.0` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/docker/go-connections` `0.7.0` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/docker/go-units` `0.5.0` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/felixge/httpsnoop` `1.0.4` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- `github.com/go-logfmt/logfmt` `0.6.0` (golang, `nix/packages/pg-startup-profiler/go.mod`)
- ... (+40 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_nix_packages_pg_startup_profiler["nix/packages/pg-startup-profiler"]:::atlasCategory
        mod_nix_packages_supascan["nix/packages/supascan"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ami_release_nix_yml_build["ami-release-nix.yml#build"]:::atlasJob
        job_publish_migrations_prod_yml_build["publish-migrations-prod.yml#build"]:::atlasJob
        job_publish_migrations_staging_yml_release_migrations_staging["publish-migrations-staging.yml#release-migrations-staging"]:::atlasJob
        job_publish_nix_pgupgrade_bin_flake_version_yml_publish_prod["publish-nix-pgupgrade-bin-flake-version.yml#publish-prod"]:::atlasJob
        job_publish_nix_pgupgrade_bin_flake_version_yml_publish_staging["publish-nix-pgupgrade-bin-flake-version.yml#publish-staging"]:::atlasJob
        job_publish_nix_pgupgrade_scripts_yml_publish_prod["publish-nix-pgupgrade-scripts.yml#publish-prod"]:::atlasJob
        job_publish_nix_pgupgrade_scripts_yml_publish_staging["publish-nix-pgupgrade-scripts.yml#publish-staging"]:::atlasJob
        job_qemu_image_release_yml_publish["qemu-image-release.yml#publish"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_aws["aws"]:::atlasTarget
    end
    job_ami_release_nix_yml_build -->|DEPLOYS_TO| env_aws
    job_publish_migrations_prod_yml_build -->|DEPLOYS_TO| env_aws
    job_publish_migrations_staging_yml_release_migrations_staging -->|DEPLOYS_TO| env_aws
    job_publish_nix_pgupgrade_bin_flake_version_yml_publish_prod -->|DEPLOYS_TO| env_aws
    job_publish_nix_pgupgrade_bin_flake_version_yml_publish_staging -->|DEPLOYS_TO| env_aws
    job_publish_nix_pgupgrade_scripts_yml_publish_prod -->|DEPLOYS_TO| env_aws
    job_publish_nix_pgupgrade_scripts_yml_publish_staging -->|DEPLOYS_TO| env_aws
    mod_nix_packages_pg_startup_profiler -->|BUILT_BY| job_qemu_image_release_yml_publish
    mod_nix_packages_supascan -->|BUILT_BY| job_qemu_image_release_yml_publish
```

- `ami-release-nix.yml#build` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `publish-migrations-prod.yml#build` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `publish-migrations-staging.yml#release-migrations-staging` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `publish-nix-pgupgrade-bin-flake-version.yml#publish-prod` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `publish-nix-pgupgrade-bin-flake-version.yml#publish-staging` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `publish-nix-pgupgrade-scripts.yml#publish-prod` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `publish-nix-pgupgrade-scripts.yml#publish-staging` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `nix/packages/pg-startup-profiler` (code_module) --[BUILT_BY]--> `qemu-image-release.yml#publish` (ci_job)
- `nix/packages/supascan` (code_module) --[BUILT_BY]--> `qemu-image-release.yml#publish` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — supabase/postgres
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["supabase/postgres (23 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (9 workflows · 27 jobs)"]
    direction TB
    subgraph sg_wf_4_Release_all_major_versions_on_Dockerhub["Release all major versions on Dockerhub (6 jobs)"]
      direction TB
      wf_4_Release_all_major_versions_on_Dockerhub(["Trigger: Release all major versions on Dockerhub"]):::atlasWorkflow
      job_4_prepare["prepare"]:::atlasJob
      job_4_build["build"]:::atlasJob
      job_4_build_release_image["build_release_image"]:::atlasJob
      wf_4_Release_all_major_versions_on_Dockerhub --> job_4_prepare
      job_4_prepare --> job_4_build
      job_4_prepare --> job_4_build_release_image
      job_4_build --> job_4_build_release_image
    end
    pipeline_root --> wf_4_Release_all_major_versions_on_Dockerhub
    subgraph sg_wf_6_Manual_Docker_Artifacts_Release["Manual Docker Artifacts Release (6 jobs)"]
      direction TB
      wf_6_Manual_Docker_Artifacts_Release(["Trigger: Manual Docker Artifacts Release"]):::atlasWorkflow
      job_6_prepare["prepare"]:::atlasJob
      job_6_build["build"]:::atlasJob
      job_6_build_release_image["build_release_image"]:::atlasJob
      wf_6_Manual_Docker_Artifacts_Release --> job_6_prepare
      job_6_prepare --> job_6_build
      job_6_prepare --> job_6_build_release_image
      job_6_build --> job_6_build_release_image
    end
    pipeline_root --> wf_6_Manual_Docker_Artifacts_Release
    subgraph sg_wf_15_Publish_pg_upgrade_bin_flake_version["Publish pg_upgrade_bin flake version (3 jobs)"]
      direction TB
      wf_15_Publish_pg_upgrade_bin_flake_version(["Trigger: Publish pg_upgrade_bin flake version"]):::atlasWorkflow
      job_15_prepare["prepare"]:::atlasJob
      job_15_publish_staging["publish-staging"]:::atlasJob
      job_15_publish_prod["publish-prod"]:::atlasJob
      wf_15_Publish_pg_upgrade_bin_flake_version --> job_15_prepare
      job_15_prepare --> job_15_publish_staging
      job_15_prepare --> job_15_publish_prod
    end
    pipeline_root --> wf_15_Publish_pg_upgrade_bin_flake_version
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (5 workflows · 15 jobs)"]
    direction TB
    subgraph sg_wf_10_Nix_CI_for_one_system["Nix CI for one system (8 jobs)"]
      direction TB
      wf_10_Nix_CI_for_one_system(["Trigger: Nix CI for one system"]):::atlasWorkflow
      job_10_eval["eval"]:::atlasJob
      job_10_leaf_builds["leaf-builds"]:::atlasJob
      job_10_builds["builds"]:::atlasJob
      wf_10_Nix_CI_for_one_system --> job_10_eval
      job_10_eval --> job_10_leaf_builds
      job_10_eval --> job_10_builds
      job_10_leaf_builds --> job_10_builds
    end
    pipeline_root --> wf_10_Nix_CI_for_one_system
    subgraph sg_wf_20_Testinfra_Integration_Tests["Testinfra Integration Tests (3 jobs)"]
      direction TB
      wf_20_Testinfra_Integration_Tests(["Trigger: Testinfra Integration Tests"]):::atlasWorkflow
      job_20_gen_matrix["gen-matrix"]:::atlasJob
      job_20_ami["ami"]:::atlasJob
      job_20_report_disk_usage["report-disk-usage"]:::atlasJob
      wf_20_Testinfra_Integration_Tests --> job_20_gen_matrix
      job_20_gen_matrix --> job_20_ami
      job_20_ami --> job_20_report_disk_usage
    end
    pipeline_root --> wf_20_Testinfra_Integration_Tests
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (5 workflows · 12 jobs)"]
    direction TB
    subgraph sg_wf_2_CLI_Smoke_Test["CLI Smoke Test (3 jobs)"]
      direction TB
      wf_2_CLI_Smoke_Test(["Trigger: CLI Smoke Test"]):::atlasWorkflow
      job_2_check_changes["check-changes"]:::atlasJob
      wf_2_CLI_Smoke_Test --> job_2_check_changes
    end
    pipeline_root --> wf_2_CLI_Smoke_Test
    wf_9_CI["CI (5 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_9_CI
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (3 workflows · 4 jobs)"]
    direction TB
    wf_1_Cleanup_Stale_Build_Resources["Cleanup Stale Build Resources (2 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_1_Cleanup_Stale_Build_Resources
    wf_22_Update_Flake_Lock["Update Flake Lock (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_22_Update_Flake_Lock
  end
  subgraph sg_grp_4_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    wf_12_public_integration_doorbell["public-integration-doorbell (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_12_public_integration_doorbell
  end
  wf_more["+13 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
