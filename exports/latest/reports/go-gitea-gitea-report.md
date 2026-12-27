---
title: Architecture — go-gitea/gitea
description: Arc42 and Pipeline report for go-gitea/gitea
---

# Repository Architecture Analysis: go-gitea/gitea

## Metadata
- **SHA**: `ae0081bfc1c23cfb7e16c1bbfafd3c6bddedfa76`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 250
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 3329
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Go Service
- **import_edges**: 0 entry(ies)
- **loc**: 531242
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 413634
- **test_file_count**: 2041

# Architecture: go-gitea/gitea

## Context
- **Repository**: `go-gitea/gitea`
- **SHA**: `ae0081bfc1c23cfb7e16c1bbfafd3c6bddedfa76`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — go-gitea/gitea
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["go-gitea/gitea (250 components)"]):::atlasRoot
    subgraph sg_dir_0_modelmigration["modelmigration (190)"]
      direction TB
      dir_0_modelmigration["modelmigration (190)"]:::atlasCategory
      sub_0_0_v1_16["v1_16 (27)"]:::atlasWorkflow
      dir_0_modelmigration --> sub_0_0_v1_16
      sub_0_1_v1_14["v1_14 (26)"]:::atlasWorkflow
      dir_0_modelmigration --> sub_0_1_v1_14
      sub_0_2_v1_12["v1_12 (23)"]:::atlasWorkflow
      dir_0_modelmigration --> sub_0_2_v1_12
      sub_0_more["+11 more submodules (114)"]:::atlasMore
      dir_0_modelmigration --> sub_0_more
    end
    repo_root --> dir_0_modelmigration
    subgraph sg_dir_1_cmd["cmd (58)"]
      direction TB
      dir_1_cmd["cmd (58)"]:::atlasCategory
      sub_1_0__module_root_["(module root) (57)"]:::atlasWorkflow
      dir_1_cmd --> sub_1_0__module_root_
      sub_1_1_cmdtest["cmdtest (1)"]:::atlasWorkflow
      dir_1_cmd --> sub_1_1_cmdtest
    end
    repo_root --> dir_1_cmd
    dir_2__root_["(root) (2)"]:::atlasCategory
    repo_root --> dir_2__root_
```

## Component Details

Showing top 60 representative components out of 250 across 3 module group(s):

- **Module `modelmigration`** (190 components — module: 190)
- **Module `cmd`** (58 components — module: 58)
- **Module `(root)`** (2 components — module: 2)

- **actions** (`cmd/actions.go`): module
- **admin** (`cmd/admin.go`): module
- **admin_auth** (`cmd/admin_auth.go`): module
- **admin_auth_ldap** (`cmd/admin_auth_ldap.go`): module
- **admin_auth_ldap_test** (`cmd/admin_auth_ldap_test.go`): module
- **admin_auth_oauth** (`cmd/admin_auth_oauth.go`): module
- **admin_auth_oauth_test** (`cmd/admin_auth_oauth_test.go`): module
- **admin_auth_smtp** (`cmd/admin_auth_smtp.go`): module
- **admin_auth_smtp_test** (`cmd/admin_auth_smtp_test.go`): module
- **admin_regenerate** (`cmd/admin_regenerate.go`): module
- **admin_user** (`cmd/admin_user.go`): module
- **admin_user_change_password** (`cmd/admin_user_change_password.go`): module
- **admin_user_change_password_test** (`cmd/admin_user_change_password_test.go`): module
- **admin_user_change_type** (`cmd/admin_user_change_type.go`): module
- **admin_user_create** (`cmd/admin_user_create.go`): module
- **admin_user_create_test** (`cmd/admin_user_create_test.go`): module
- **admin_user_delete** (`cmd/admin_user_delete.go`): module
- **admin_user_delete_test** (`cmd/admin_user_delete_test.go`): module
- **admin_user_disable_2fa** (`cmd/admin_user_disable_2fa.go`): module
- **admin_user_disable_2fa_test** (`cmd/admin_user_disable_2fa_test.go`): module
- **admin_user_generate_access_token** (`cmd/admin_user_generate_access_token.go`): module
- **admin_user_list** (`cmd/admin_user_list.go`): module
- **admin_user_must_change_password** (`cmd/admin_user_must_change_password.go`): module
- **admin_user_must_change_password_test** (`cmd/admin_user_must_change_password_test.go`): module
- **cert** (`cmd/cert.go`): module
- **cert_test** (`cmd/cert_test.go`): module
- **cmd_test** (`cmd/cmdtest/cmd_test.go`): module
- **config** (`cmd/config.go`): module
- **config_test** (`cmd/config_test.go`): module
- **db** (`modelmigration/base/db.go`): module
- **db_test** (`modelmigration/base/db_test.go`): module
- **docs** (`cmd/docs.go`): module
- **doctor** (`cmd/doctor.go`): module
- **doctor_convert** (`cmd/doctor_convert.go`): module
- **doctor_test** (`cmd/doctor_test.go`): module
- **dump** (`cmd/dump.go`): module
- **dump_repo** (`cmd/dump_repo.go`): module
- **embedded** (`cmd/embedded.go`): module
- **generate** (`cmd/generate.go`): module
- **hash** (`modelmigration/base/hash.go`): module
- **helper** (`cmd/helper.go`): module
- **hook** (`cmd/hook.go`): module
- **hook_test** (`cmd/hook_test.go`): module
- **keys** (`cmd/keys.go`): module
- **mailer** (`cmd/mailer.go`): module
- **main** (`cmd/main.go`): module
- **main** (`main.go`): module
- **main_test** (`cmd/main_test.go`): module
- **main_test** (`modelmigration/v1_14/main_test.go`): module
- **main_test** (`modelmigration/v1_15/main_test.go`): module
- **main_test** (`modelmigration/v1_16/main_test.go`): module
- **main_test** (`modelmigration/v1_17/main_test.go`): module
- **main_test** (`modelmigration/v1_18/main_test.go`): module
- **main_test** (`modelmigration/v1_19/main_test.go`): module
- **main_test** (`modelmigration/v1_20/main_test.go`): module
- **main_timezones** (`main_timezones.go`): module
- **manager** (`cmd/manager.go`): module
- **manager_logging** (`cmd/manager_logging.go`): module
- **migrate** (`cmd/migrate.go`): module
- **migrate_storage** (`cmd/migrate_storage.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.50/100)
- **Technical Debt Score**: 39.50
- **Estimated Remediation Effort**: 51.38h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 100.00 | 0.15 | dependencies=335, outdated=0, vulnerable=0, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=18, operational_antipatterns=33, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=0, secrets=10, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 335 | **Vulnerabilities**: 0 | **Secrets**: 10

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `models/asymkey/ssh_key_test.go:129` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `models/asymkey/ssh_key_test.go:171` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `models/asymkey/ssh_key_test.go:214` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `models/fixtures/action_runner_token.yml:3` (`token: xeiW***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `models/fixtures/action_runner_token.yml:13` (`token: vohJ***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `models/fixtures/action_runner_token.yml:23` (`token: gjIt***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `models/fixtures/action_runner_token.yml:33` (`token: NOjL***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `models/fixtures/oauth2_application.yml:6` (`client_secret: "$2a$***REDACTED***" # bcrypt of "4MK8Na6R55smdCY0WuCCumZ6hjRPnGY5saWVRHHjJiA=`)
- **[HIGH] `ATRUSS-SEC-005`** at `models/fixtures/oauth2_application.yml:16` (`client_secret: "$2a$***REDACTED***" # bcrypt of "4MK8Na6R55smdCY0WuCCumZ6hjRPnGY5saWVRHHjJiA=`)
- **[HIGH] `ATRUSS-SEC-005`** at `models/fixtures/two_factor.yml:4` (`secret: KlDp***REDACTED***`)

### Inventory Sample
- `djlint` `1.54.9` (PyPI, `pyproject.toml`)
- `djlint` `1.54.9` (PyPI, `uv.lock`)
- `yamllint` `1.38.0` (PyPI, `pyproject.toml`)
- `yamllint` `1.38.0` (PyPI, `uv.lock`)
- `zizmor` `1.33.1` (PyPI, `pyproject.toml`)
- `zizmor` `1.33.1` (PyPI, `uv.lock`)
- `connectrpc.com/connect/v2` `2.2.0` (golang, `go.mod`)
- `gitea.com/gitea/go-org/v2` `2.0.0` (golang, `go.mod`)
- `gitea.com/lunny/dingtalk_webhook` `0.0.0-20171025031554-e3534c89ef96` (golang, `go.mod`)
- `gitea.com/lunny/levelqueue` `0.5.1` (golang, `go.mod`)
- `gitea.dev/actionslib` `1.8.0` (golang, `go.mod`)
- `gitea.dev/sdk` `1.5.2` (golang, `go.mod`)
- `github.com/42wim/httpsig` `1.3.0` (golang, `go.mod`)
- `github.com/42wim/sshsig` `0.0.0-20260317195500-b9f38cf0d432` (golang, `go.mod`)
- `github.com/Azure/go-ntlmssp` `0.1.1` (golang, `go.mod`)
- `github.com/Necoro/html2text` `0.0.0-20250804200300-7bf1ce1c7347` (golang, `go.mod`)
- `github.com/ProtonMail/go-crypto` `1.5.2` (golang, `go.mod`)
- `github.com/PuerkitoBio/goquery` `1.14.0` (golang, `go.mod`)
- `github.com/SaveTheRbtz/zstd-seekable-format-go/pkg` `0.10.0` (golang, `go.mod`)
- `github.com/alecthomas/chroma/v3` `3.1.1` (golang, `go.mod`)
- `github.com/blevesearch/bleve/v2` `2.6.4` (golang, `go.mod`)
- `github.com/bohde/codel` `0.2.0` (golang, `go.mod`)
- `github.com/bradfitz/gomemcache` `0.0.0-20260422231931-4d751bb6e37c` (golang, `go.mod`)
- `github.com/buildkite/terminal-to-html/v3` `3.18.0` (golang, `go.mod`)
- `github.com/caddyserver/certmagic` `0.25.6` (golang, `go.mod`)
- `github.com/charmbracelet/git-lfs-transfer` `0.1.1-0.20260812203852-971c0284dc33` (golang, `go.mod`)
- `github.com/coder/websocket` `1.8.16` (golang, `go.mod`)
- `github.com/dlclark/regexp2/v2` `2.14.0` (golang, `go.mod`)
- `github.com/dsnet/compress` `0.0.2-0.20230904184137-39efe44ab707` (golang, `go.mod`)
- `github.com/dustin/go-humanize` `1.1.0` (golang, `go.mod`)
- ... (+305 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a["44f1b96c-fdf7-45e8-b301-b8e6266f1b1a"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_Dockerfile_rootless["Dockerfile.rootless"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_cache_prune_yml_prune["cache-prune.yml#prune"]:::atlasJob
        job_cache_seeder_yml_frontend["cache-seeder.yml#frontend"]:::atlasJob
        job_cache_seeder_yml_gobuild["cache-seeder.yml#gobuild"]:::atlasJob
        job_cache_seeder_yml_gobuild_windows["cache-seeder.yml#gobuild-windows"]:::atlasJob
        job_cache_seeder_yml_lint["cache-seeder.yml#lint"]:::atlasJob
        job_cache_seeder_yml_prune["cache-seeder.yml#prune"]:::atlasJob
        job_cache_seeder_yml_python["cache-seeder.yml#python"]:::atlasJob
        job_cron_licenses_yml_cron_licenses["cron-licenses.yml#cron-licenses"]:::atlasJob
        job_cron_renovate_yml_cron_renovate["cron-renovate.yml#cron-renovate"]:::atlasJob
        job_cron_translations_yml_crowdin_pull["cron-translations.yml#crowdin-pull"]:::atlasJob
        job_files_changed_yml_detect["files-changed.yml#detect"]:::atlasJob
        job_giteabot_backport_yml_giteabot["giteabot-backport.yml#giteabot"]:::atlasJob
        job_giteabot_review_yml_relay["giteabot-review.yml#relay"]:::atlasJob
        job_giteabot_yml_giteabot["giteabot.yml#giteabot"]:::atlasJob
        job_merge_group_yml_lgtm["merge-group.yml#lgtm"]:::atlasJob
        job_pull_compliance_yml_backend["pull-compliance.yml#backend"]:::atlasJob
        job_pull_compliance_yml_checks_backend["pull-compliance.yml#checks-backend"]:::atlasJob
        job_pull_compliance_yml_files_changed["pull-compliance.yml#files-changed"]:::atlasJob
        job_pull_compliance_yml_frontend["pull-compliance.yml#frontend"]:::atlasJob
        job_pull_compliance_yml_lint_backend["pull-compliance.yml#lint-backend"]:::atlasJob
        job_pull_compliance_yml_lint_on_demand["pull-compliance.yml#lint-on-demand"]:::atlasJob
        job_pull_db_tests_yml_files_changed["pull-db-tests.yml#files-changed"]:::atlasJob
        job_pull_db_tests_yml_test_mssql["pull-db-tests.yml#test-mssql"]:::atlasJob
        job_pull_db_tests_yml_test_mysql["pull-db-tests.yml#test-mysql"]:::atlasJob
        job_pull_db_tests_yml_test_pgsql_shard_1["pull-db-tests.yml#test-pgsql-shard-1"]:::atlasJob
        job_pull_db_tests_yml_test_pgsql_shard_2["pull-db-tests.yml#test-pgsql-shard-2"]:::atlasJob
        job_pull_db_tests_yml_test_sqlite["pull-db-tests.yml#test-sqlite"]:::atlasJob
        job_pull_db_tests_yml_test_unit["pull-db-tests.yml#test-unit"]:::atlasJob
        job_pull_db_tests_yml_test_windows_sqlite_shard_1["pull-db-tests.yml#test-windows-sqlite-shard-1"]:::atlasJob
        job_pull_db_tests_yml_test_windows_sqlite_shard_2["pull-db-tests.yml#test-windows-sqlite-shard-2"]:::atlasJob
        job_pull_db_tests_yml_test_windows_sqlite_shard_3["pull-db-tests.yml#test-windows-sqlite-shard-3"]:::atlasJob
        job_pull_db_tests_yml_test_windows_unit["pull-db-tests.yml#test-windows-unit"]:::atlasJob
        job_pull_docker_dryrun_yml_container["pull-docker-dryrun.yml#container"]:::atlasJob
        job_pull_docker_dryrun_yml_files_changed["pull-docker-dryrun.yml#files-changed"]:::atlasJob
        job_pull_e2e_tests_yml_files_changed["pull-e2e-tests.yml#files-changed"]:::atlasJob
        job_pull_e2e_tests_yml_test_e2e["pull-e2e-tests.yml#test-e2e"]:::atlasJob
        job_pull_labeler_yml_labeler["pull-labeler.yml#labeler"]:::atlasJob
        job_pull_labeler_yml_pr_title["pull-labeler.yml#pr-title"]:::atlasJob
        job_release_create_tag_yml_tag["release-create-tag.yml#tag"]:::atlasJob
        job_release_nightly_yml_branches["release-nightly.yml#branches"]:::atlasJob
        job_release_nightly_yml_nightly_binary["release-nightly.yml#nightly-binary"]:::atlasJob
        job_release_nightly_yml_nightly_container["release-nightly.yml#nightly-container"]:::atlasJob
        job_release_nightly_yml_nightly_snap["release-nightly.yml#nightly-snap"]:::atlasJob
        job_release_tag_version_yml_binary["release-tag-version.yml#binary"]:::atlasJob
        job_release_tag_version_yml_container["release-tag-version.yml#container"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_aws["aws"]:::atlasTarget
        env_release_signing["release-signing"]:::atlasTarget
    end
    job_release_create_tag_yml_tag -->|DEPLOYS_TO| env_release_signing
    job_release_nightly_yml_nightly_binary -->|DEPLOYS_TO| env_aws
    job_release_tag_version_yml_binary -->|DEPLOYS_TO| env_aws
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cache_prune_yml_prune
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cache_seeder_yml_frontend
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cache_seeder_yml_gobuild
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cache_seeder_yml_gobuild_windows
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cache_seeder_yml_lint
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cache_seeder_yml_prune
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cache_seeder_yml_python
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cron_licenses_yml_cron_licenses
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cron_renovate_yml_cron_renovate
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_cron_translations_yml_crowdin_pull
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_files_changed_yml_detect
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_giteabot_backport_yml_giteabot
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_giteabot_review_yml_relay
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_giteabot_yml_giteabot
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_merge_group_yml_lgtm
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_compliance_yml_backend
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_compliance_yml_checks_backend
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_compliance_yml_files_changed
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_compliance_yml_frontend
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_compliance_yml_lint_backend
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_compliance_yml_lint_on_demand
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_files_changed
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_mssql
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_mysql
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_pgsql_shard_1
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_pgsql_shard_2
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_sqlite
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_unit
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_windows_sqlite_shard_1
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_windows_sqlite_shard_2
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_windows_sqlite_shard_3
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_db_tests_yml_test_windows_unit
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_docker_dryrun_yml_container
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_docker_dryrun_yml_files_changed
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_e2e_tests_yml_files_changed
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_e2e_tests_yml_test_e2e
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_labeler_yml_labeler
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_pull_labeler_yml_pr_title
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_release_nightly_yml_branches
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_release_nightly_yml_nightly_container
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_release_nightly_yml_nightly_snap
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|BUILT_BY| job_release_tag_version_yml_container
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|DEPLOYED_BY| job_release_create_tag_yml_tag
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|DEPLOYED_BY| job_release_nightly_yml_nightly_binary
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|DEPLOYED_BY| job_release_tag_version_yml_binary
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|PACKAGED_BY| art_Dockerfile
    mod_44f1b96c_fdf7_45e8_b301_b8e6266f1b1a -->|PACKAGED_BY| art_Dockerfile_rootless
    art_Dockerfile -->|BUILT_BY| job_pull_docker_dryrun_yml_container
    art_Dockerfile -->|BUILT_BY| job_release_nightly_yml_nightly_container
    art_Dockerfile -->|BUILT_BY| job_release_tag_version_yml_container
    art_Dockerfile -->|DEPLOYED_BY| job_release_create_tag_yml_tag
    art_Dockerfile -->|DEPLOYED_BY| job_release_nightly_yml_nightly_binary
    art_Dockerfile -->|DEPLOYED_BY| job_release_tag_version_yml_binary
    art_Dockerfile_rootless -->|BUILT_BY| job_pull_docker_dryrun_yml_container
    art_Dockerfile_rootless -->|BUILT_BY| job_release_nightly_yml_nightly_container
    art_Dockerfile_rootless -->|BUILT_BY| job_release_tag_version_yml_container
    art_Dockerfile_rootless -->|DEPLOYED_BY| job_release_create_tag_yml_tag
    art_Dockerfile_rootless -->|DEPLOYED_BY| job_release_nightly_yml_nightly_binary
    art_Dockerfile_rootless -->|DEPLOYED_BY| job_release_tag_version_yml_binary
```

- `release-create-tag.yml#tag` (ci_job) --[DEPLOYS_TO]--> `release-signing` (environment)
- `release-nightly.yml#nightly-binary` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `release-tag-version.yml#binary` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cache-prune.yml#prune` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cache-seeder.yml#frontend` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cache-seeder.yml#gobuild` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cache-seeder.yml#gobuild-windows` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cache-seeder.yml#lint` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cache-seeder.yml#prune` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cache-seeder.yml#python` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cron-licenses.yml#cron-licenses` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cron-renovate.yml#cron-renovate` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `cron-translations.yml#crowdin-pull` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `files-changed.yml#detect` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `giteabot-backport.yml#giteabot` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `giteabot-review.yml#relay` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `giteabot.yml#giteabot` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `merge-group.yml#lgtm` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-compliance.yml#backend` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-compliance.yml#checks-backend` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-compliance.yml#files-changed` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-compliance.yml#frontend` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-compliance.yml#lint-backend` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-compliance.yml#lint-on-demand` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#files-changed` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-mssql` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-mysql` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-pgsql-shard-1` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-pgsql-shard-2` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-sqlite` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-unit` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-windows-sqlite-shard-1` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-windows-sqlite-shard-2` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-windows-sqlite-shard-3` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-db-tests.yml#test-windows-unit` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-docker-dryrun.yml#container` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-docker-dryrun.yml#files-changed` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-e2e-tests.yml#files-changed` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-e2e-tests.yml#test-e2e` (ci_job)
- `44f1b96c-fdf7-45e8-b301-b8e6266f1b1a` (code_module) --[BUILT_BY]--> `pull-labeler.yml#labeler` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — go-gitea/gitea
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["go-gitea/gitea (18 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (7 workflows · 12 jobs)"]
    direction TB
    subgraph sg_wf_0_cache_prune["cache-prune (1 jobs)"]
      direction TB
      wf_0_cache_prune(["Trigger: cache-prune"]):::atlasWorkflow
      job_0_prune["prune"]:::atlasJob
      wf_0_cache_prune --> job_0_prune
    end
    pipeline_root --> wf_0_cache_prune
    subgraph sg_wf_1_cache_seeder["cache-seeder (6 jobs)"]
      direction TB
      wf_1_cache_seeder(["Trigger: cache-seeder"]):::atlasWorkflow
      job_1_gobuild["gobuild"]:::atlasJob
      job_1_gobuild_windows["gobuild-windows"]:::atlasJob
      job_1_lint["lint"]:::atlasJob
      wf_1_cache_seeder --> job_1_gobuild
      wf_1_cache_seeder --> job_1_gobuild_windows
      wf_1_cache_seeder --> job_1_lint
    end
    pipeline_root --> wf_1_cache_seeder
    subgraph sg_wf_2_cron_licenses["cron-licenses (1 jobs)"]
      direction TB
      wf_2_cron_licenses(["Trigger: cron-licenses"]):::atlasWorkflow
      job_2_cron_licenses["cron-licenses"]:::atlasJob
      wf_2_cron_licenses --> job_2_cron_licenses
    end
    pipeline_root --> wf_2_cron_licenses
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (6 workflows · 24 jobs)"]
    direction TB
    subgraph sg_wf_10_compliance["compliance (6 jobs)"]
      direction TB
      wf_10_compliance(["Trigger: compliance"]):::atlasWorkflow
      job_10_files_changed["files-changed"]:::atlasJob
      job_10_lint_backend["lint-backend"]:::atlasJob
      job_10_lint_on_demand["lint-on-demand"]:::atlasJob
      wf_10_compliance --> job_10_files_changed
      job_10_files_changed --> job_10_lint_backend
      job_10_files_changed --> job_10_lint_on_demand
    end
    pipeline_root --> wf_10_compliance
    subgraph sg_wf_11_db_tests["db-tests (11 jobs)"]
      direction TB
      wf_11_db_tests(["Trigger: db-tests"]):::atlasWorkflow
      job_11_files_changed["files-changed"]:::atlasJob
      job_11_test_pgsql_shard_1["test-pgsql-shard-1"]:::atlasJob
      job_11_test_pgsql_shard_2["test-pgsql-shard-2"]:::atlasJob
      wf_11_db_tests --> job_11_files_changed
      job_11_files_changed --> job_11_test_pgsql_shard_1
      job_11_files_changed --> job_11_test_pgsql_shard_2
    end
    pipeline_root --> wf_11_db_tests
    subgraph sg_wf_12_docker_dryrun["docker-dryrun (2 jobs)"]
      direction TB
      wf_12_docker_dryrun(["Trigger: docker-dryrun"]):::atlasWorkflow
      job_12_files_changed["files-changed"]:::atlasJob
      job_12_container["container"]:::atlasJob
      wf_12_docker_dryrun --> job_12_files_changed
      job_12_files_changed --> job_12_container
    end
    pipeline_root --> wf_12_docker_dryrun
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (3 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_16_release_nightly["release-nightly (4 jobs)"]
      direction TB
      wf_16_release_nightly(["Trigger: release-nightly"]):::atlasWorkflow
      job_16_branches["branches"]:::atlasJob
      job_16_nightly_binary["nightly-binary"]:::atlasJob
      job_16_nightly_container["nightly-container"]:::atlasJob
      wf_16_release_nightly --> job_16_branches
      job_16_branches --> job_16_nightly_binary
      job_16_branches --> job_16_nightly_container
    end
    pipeline_root --> wf_16_release_nightly
    wf_17_release_tag_version["release-tag-version (2 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_17_release_tag_version
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (2 workflows · 2 jobs)"]
    direction TB
    wf_5_files_changed["files-changed (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_5_files_changed
    wf_9_merge_group["merge-group (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_9_merge_group
  end
  wf_more["+8 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
