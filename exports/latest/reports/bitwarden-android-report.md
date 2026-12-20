---
title: Architecture — bitwarden/android
description: Arc42 and Pipeline report for bitwarden/android
---

# Repository Architecture Analysis: bitwarden/android

## Metadata
- **SHA**: `ee004e17e650d504d6fc01f341dcc3319dcea632`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.5
- **avg_cyclomatic_complexity**: 6.62
- **component_count**: 1
- **dead_code_count**: 6
- **dead_code_symbols**: 6 entry(ies)
- **duplication_pct**: 95.29
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 2708
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 483729
- **max_cognitive_complexity**: 106
- **max_cyclomatic_complexity**: 340
- **sloc**: 395039
- **test_file_count**: 684

# Architecture: bitwarden/android

## Context
- **Repository**: `bitwarden/android`
- **SHA**: `ee004e17e650d504d6fc01f341dcc3319dcea632`
- **Ecosystem**: Java
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — bitwarden/android
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _bitwarden_android_device_mcp["@bitwarden/android-device-mcp : MODULE"]:::atlasJob
```

## Component Details
- **@bitwarden/android-device-mcp** (`.claude/mcp/android-device-server/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (31.36/100)
- **Technical Debt Score**: 68.64
- **Estimated Remediation Effort**: 189.22h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 23.52 | 0.20 | avg_cc=6.62, max_cc=340, duplication=95.29%, dead_code=6 |
| Dependency Health | `C` | 70.71 | 0.15 | dependencies=14, outdated=0, vulnerable=4, has_lockfile=False |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=2.50, max_cognitive=106, fitness_violations=3, oversized_files=19 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=22, operational_antipatterns=31, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=17, secrets=8, pipeline_security_findings=41 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (95.29) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (106.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (340.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 14 | **Vulnerabilities**: 17 | **Secrets**: 8

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.27.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/sdk` `1.27.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-474x-hrwr-fgx4`** `fast-xml-parser` `4.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `3.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6prh-2h8m-c8cw`** `@modelcontextprotocol/sdk` `1.27.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6qxp-vccf-f47h`** `@modelcontextprotocol/sdk` `1.27.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7cfw-w2rf-f3jc`** `fast-xml-parser` `4.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `vitest` `3.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8gc5-j5rx-235r`** `fast-xml-parser` `4.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f897-62hf-6gxq`** `@modelcontextprotocol/sdk` `1.27.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fj3w-jwp8-x2g3`** `fast-xml-parser` `4.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-gh4j-gqv2-49f6`** `fast-xml-parser` `4.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jmr7-xgp7-cmfj`** `fast-xml-parser` `4.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jp2q-39xq-3w4g`** `fast-xml-parser` `4.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-m7jm-9gc2-mpf2`** `fast-xml-parser` `4.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mrhx-c7xc-m3w5`** `zod` `3.24.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rvq5-wwqv-78pq`** `@modelcontextprotocol/sdk` `1.27.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `app/src/main/kotlin/com/x8bit/bitwarden/data/credentials/manager/CredentialManagerPendingIntentManagerImpl.kt:125` (`private const val CREATE_PASSKEY_ACTION = "com.***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `app/src/main/kotlin/com/x8bit/bitwarden/data/credentials/manager/CredentialManagerPendingIntentManagerImpl.kt:127` (`private const val GET_PASSKEY_ACTION = "com.***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `app/src/main/kotlin/com/x8bit/bitwarden/data/credentials/manager/CredentialManagerPendingIntentManagerImpl.kt:128` (`private const val CREATE_PASSWORD_ACTION = "com.***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `app/src/main/kotlin/com/x8bit/bitwarden/data/credentials/manager/CredentialManagerPendingIntentManagerImpl.kt:129` (`private const val GET_PASSWORD_ACTION = "com.***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `app/src/standardDebug/google-services.json:24` (`"current_key": "AIza***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `app/src/test/kotlin/com/x8bit/bitwarden/data/platform/datasource/network/ssl/CertificateManagerTest.kt:798` (`keyUri = "cert***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `app/src/test/kotlin/com/x8bit/bitwarden/data/platform/repository/EnvironmentRepositoryTest.kt:396` (`private const val KEY_URI = "cert***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `authenticator/src/debug/google-services.json:18` (`"current_key": "AIza***REDACTED***"`)

### Inventory Sample
- `abbrev` `0.1.2` (gem, `Gemfile`)
- `csv` `3.3.7` (gem, `Gemfile`)
- `fastlane` `2.241.2` (gem, `Gemfile`)
- `logger` `1.7.0` (gem, `Gemfile`)
- `mutex_m` `0.3.0` (gem, `Gemfile`)
- `nkf` `0.3.0` (gem, `Gemfile`)
- `ostruct` `0.6.3` (gem, `Gemfile`)
- `time` `0.5.0` (gem, `Gemfile`)
- `@modelcontextprotocol/sdk` `1.27.1` (npm, `.claude/mcp/android-device-server/package.json`)
- `@types/node` `20.19.35` (npm, `.claude/mcp/android-device-server/package.json`)
- `fast-xml-parser` `4.5.0` (npm, `.claude/mcp/android-device-server/package.json`)
- `typescript` `5.8.3` (npm, `.claude/mcp/android-device-server/package.json`)
- `vitest` `3.1.1` (npm, `.claude/mcp/android-device-server/package.json`)
- `zod` `3.24.2` (npm, `.claude/mcp/android-device-server/package.json`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_app["app"]:::atlasCategory
        mod_authenticator["authenticator"]:::atlasCategory
        mod_data["data"]:::atlasCategory
        mod_testharness["testharness"]:::atlasCategory
        mod_ui["ui"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job__version_yml_calculate_version["_version.yml#calculate-version"]:::atlasJob
        job_build_authenticator_yml_publish_playstore["build-authenticator.yml#publish_playstore"]:::atlasJob
        job_build_testharness_yml_build["build-testharness.yml#build"]:::atlasJob
        job_build_yml_publish_fdroid["build.yml#publish_fdroid"]:::atlasJob
        job_build_yml_publish_playstore["build.yml#publish_playstore"]:::atlasJob
        job_cron_stale_issue_cleanup_yml_stale_issue_cleanup["cron-stale-issue-cleanup.yml#stale-issue-cleanup"]:::atlasJob
        job_cron_sync_google_priviledged_browsers_yml_sync_privileged_browsers["cron-sync-google-priviledged-browsers.yml#sync-privileged-browsers"]:::atlasJob
        job_cron_update_public_suffix_list_yml_update_psl["cron-update-public-suffix-list.yml#update-psl"]:::atlasJob
        job_github_release_yml_create_release["github-release.yml#create-release"]:::atlasJob
        job_release_branch_yml_create_release_branch["release-branch.yml#create-release-branch"]:::atlasJob
        job_sdlc_label_pr_yml_label_pr["sdlc-label-pr.yml#label-pr"]:::atlasJob
        job_sdlc_sdk_update_evaluate_yml_evaluate["sdlc-sdk-update-evaluate.yml#evaluate"]:::atlasJob
        job_test_device_yml_test["test-device.yml#test"]:::atlasJob
        job_test_yml_test_sharded["test.yml#test-sharded"]:::atlasJob
    end
    mod_app -->|BUILT_BY| job__version_yml_calculate_version
    mod_app -->|BUILT_BY| job_build_testharness_yml_build
    mod_app -->|BUILT_BY| job_cron_stale_issue_cleanup_yml_stale_issue_cleanup
    mod_app -->|BUILT_BY| job_cron_sync_google_priviledged_browsers_yml_sync_privileged_browsers
    mod_app -->|BUILT_BY| job_sdlc_label_pr_yml_label_pr
    mod_app -->|BUILT_BY| job_sdlc_sdk_update_evaluate_yml_evaluate
    mod_app -->|BUILT_BY| job_test_device_yml_test
    mod_app -->|BUILT_BY| job_test_yml_test_sharded
    mod_app -->|DEPLOYED_BY| job_build_authenticator_yml_publish_playstore
    mod_app -->|DEPLOYED_BY| job_build_yml_publish_fdroid
    mod_app -->|DEPLOYED_BY| job_build_yml_publish_playstore
    mod_app -->|DEPLOYED_BY| job_github_release_yml_create_release
    mod_app -->|DEPLOYED_BY| job_release_branch_yml_create_release_branch
    mod_authenticator -->|BUILT_BY| job_sdlc_sdk_update_evaluate_yml_evaluate
    mod_authenticator -->|DEPLOYED_BY| job_build_authenticator_yml_publish_playstore
    mod_authenticator -->|DEPLOYED_BY| job_github_release_yml_create_release
    mod_authenticator -->|DEPLOYED_BY| job_release_branch_yml_create_release_branch
    mod_data -->|BUILT_BY| job_cron_sync_google_priviledged_browsers_yml_sync_privileged_browsers
    mod_data -->|BUILT_BY| job_cron_update_public_suffix_list_yml_update_psl
    mod_data -->|BUILT_BY| job_sdlc_label_pr_yml_label_pr
    mod_data -->|DEPLOYED_BY| job_github_release_yml_create_release
    mod_testharness -->|BUILT_BY| job_build_testharness_yml_build
    mod_testharness -->|BUILT_BY| job_test_device_yml_test
    mod_ui -->|BUILT_BY| job_build_testharness_yml_build
    mod_ui -->|BUILT_BY| job_cron_sync_google_priviledged_browsers_yml_sync_privileged_browsers
    mod_ui -->|BUILT_BY| job_cron_update_public_suffix_list_yml_update_psl
    mod_ui -->|BUILT_BY| job_sdlc_sdk_update_evaluate_yml_evaluate
    mod_ui -->|BUILT_BY| job_test_yml_test_sharded
    mod_ui -->|DEPLOYED_BY| job_build_authenticator_yml_publish_playstore
    mod_ui -->|DEPLOYED_BY| job_build_yml_publish_fdroid
    mod_ui -->|DEPLOYED_BY| job_build_yml_publish_playstore
    mod_ui -->|DEPLOYED_BY| job_github_release_yml_create_release
    mod_ui -->|DEPLOYED_BY| job_release_branch_yml_create_release_branch
```

- `app` (code_module) --[BUILT_BY]--> `_version.yml#calculate-version` (ci_job)
- `app` (code_module) --[BUILT_BY]--> `build-testharness.yml#build` (ci_job)
- `app` (code_module) --[BUILT_BY]--> `cron-stale-issue-cleanup.yml#stale-issue-cleanup` (ci_job)
- `app` (code_module) --[BUILT_BY]--> `cron-sync-google-priviledged-browsers.yml#sync-privileged-browsers` (ci_job)
- `app` (code_module) --[BUILT_BY]--> `sdlc-label-pr.yml#label-pr` (ci_job)
- `app` (code_module) --[BUILT_BY]--> `sdlc-sdk-update-evaluate.yml#evaluate` (ci_job)
- `app` (code_module) --[BUILT_BY]--> `test-device.yml#test` (ci_job)
- `app` (code_module) --[BUILT_BY]--> `test.yml#test-sharded` (ci_job)
- `app` (code_module) --[DEPLOYED_BY]--> `build-authenticator.yml#publish_playstore` (ci_job)
- `app` (code_module) --[DEPLOYED_BY]--> `build.yml#publish_fdroid` (ci_job)
- `app` (code_module) --[DEPLOYED_BY]--> `build.yml#publish_playstore` (ci_job)
- `app` (code_module) --[DEPLOYED_BY]--> `github-release.yml#create-release` (ci_job)
- `app` (code_module) --[DEPLOYED_BY]--> `release-branch.yml#create-release-branch` (ci_job)
- `authenticator` (code_module) --[BUILT_BY]--> `sdlc-sdk-update-evaluate.yml#evaluate` (ci_job)
- `authenticator` (code_module) --[DEPLOYED_BY]--> `build-authenticator.yml#publish_playstore` (ci_job)
- `authenticator` (code_module) --[DEPLOYED_BY]--> `github-release.yml#create-release` (ci_job)
- `authenticator` (code_module) --[DEPLOYED_BY]--> `release-branch.yml#create-release-branch` (ci_job)
- `data` (code_module) --[BUILT_BY]--> `cron-sync-google-priviledged-browsers.yml#sync-privileged-browsers` (ci_job)
- `data` (code_module) --[BUILT_BY]--> `cron-update-public-suffix-list.yml#update-psl` (ci_job)
- `data` (code_module) --[BUILT_BY]--> `sdlc-label-pr.yml#label-pr` (ci_job)
- `data` (code_module) --[DEPLOYED_BY]--> `github-release.yml#create-release` (ci_job)
- `testharness` (code_module) --[BUILT_BY]--> `build-testharness.yml#build` (ci_job)
- `testharness` (code_module) --[BUILT_BY]--> `test-device.yml#test` (ci_job)
- `ui` (code_module) --[BUILT_BY]--> `build-testharness.yml#build` (ci_job)
- `ui` (code_module) --[BUILT_BY]--> `cron-sync-google-priviledged-browsers.yml#sync-privileged-browsers` (ci_job)
- `ui` (code_module) --[BUILT_BY]--> `cron-update-public-suffix-list.yml#update-psl` (ci_job)
- `ui` (code_module) --[BUILT_BY]--> `sdlc-sdk-update-evaluate.yml#evaluate` (ci_job)
- `ui` (code_module) --[BUILT_BY]--> `test.yml#test-sharded` (ci_job)
- `ui` (code_module) --[DEPLOYED_BY]--> `build-authenticator.yml#publish_playstore` (ci_job)
- `ui` (code_module) --[DEPLOYED_BY]--> `build.yml#publish_fdroid` (ci_job)
- `ui` (code_module) --[DEPLOYED_BY]--> `build.yml#publish_playstore` (ci_job)
- `ui` (code_module) --[DEPLOYED_BY]--> `github-release.yml#create-release` (ci_job)
- `ui` (code_module) --[DEPLOYED_BY]--> `release-branch.yml#create-release-branch` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — bitwarden/android
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["bitwarden/android (22 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (14 workflows · 22 jobs)"]
    direction TB
    subgraph sg_wf_1_Build_Authenticator["Build Authenticator (2 jobs)"]
      direction TB
      wf_1_Build_Authenticator(["Trigger: Build Authenticator"]):::atlasWorkflow
      job_1_version["version"]:::atlasJob
      job_1_publish_playstore["publish_playstore"]:::atlasJob
      wf_1_Build_Authenticator --> job_1_version
      job_1_version --> job_1_publish_playstore
    end
    pipeline_root --> wf_1_Build_Authenticator
    subgraph sg_wf_3_Build["Build (3 jobs)"]
      direction TB
      wf_3_Build(["Trigger: Build"]):::atlasWorkflow
      job_3_version["version"]:::atlasJob
      job_3_publish_playstore["publish_playstore"]:::atlasJob
      job_3_publish_fdroid["publish_fdroid"]:::atlasJob
      wf_3_Build --> job_3_version
      job_3_version --> job_3_publish_playstore
      job_3_version --> job_3_publish_fdroid
    end
    pipeline_root --> wf_3_Build
    subgraph sg_wf_20_Test["Test (3 jobs)"]
      direction TB
      wf_20_Test(["Trigger: Test"]):::atlasWorkflow
      job_20_test_sharded["test-sharded"]:::atlasJob
      job_20_coverage_notify["coverage-notify"]:::atlasJob
      job_20_test["test"]:::atlasJob
      wf_20_Test --> job_20_test_sharded
      job_20_test_sharded --> job_20_coverage_notify
      job_20_test_sharded --> job_20_test
    end
    pipeline_root --> wf_20_Test
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_11_Respond["Respond (1 jobs)"]
      direction TB
      wf_11_Respond(["Trigger: Respond"]):::atlasWorkflow
      job_11_respond["respond"]:::atlasJob
      wf_11_Respond --> job_11_respond
    end
    pipeline_root --> wf_11_Respond
    subgraph sg_wf_12_Code_Review["Code Review (1 jobs)"]
      direction TB
      wf_12_Code_Review(["Trigger: Code Review"]):::atlasWorkflow
      job_12_review["review"]:::atlasJob
      wf_12_Code_Review --> job_12_review
    end
    pipeline_root --> wf_12_Code_Review
    subgraph sg_wf_13_SDLC___Enforce_PR_labels["SDLC / Enforce PR labels (1 jobs)"]
      direction TB
      wf_13_SDLC___Enforce_PR_labels(["Trigger: SDLC / Enforce PR labels"]):::atlasWorkflow
      job_13_enforce_label["enforce-label"]:::atlasJob
      wf_13_SDLC___Enforce_PR_labels --> job_13_enforce_label
    end
    pipeline_root --> wf_13_SDLC___Enforce_PR_labels
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_9_Create_GitHub_Release["Create GitHub Release (1 jobs)"]
      direction TB
      wf_9_Create_GitHub_Release(["Trigger: Create GitHub Release"]):::atlasWorkflow
      job_9_create_release["create-release"]:::atlasJob
      wf_9_Create_GitHub_Release --> job_9_create_release
    end
    pipeline_root --> wf_9_Create_GitHub_Release
    subgraph sg_wf_10_Cut_Release_Branch["Cut Release Branch (1 jobs)"]
      direction TB
      wf_10_Cut_Release_Branch(["Trigger: Cut Release Branch"]):::atlasWorkflow
      job_10_create_release_branch["create-release-branch"]:::atlasJob
      wf_10_Cut_Release_Branch --> job_10_create_release_branch
    end
    pipeline_root --> wf_10_Cut_Release_Branch
    subgraph sg_wf_14_SDLC___Update_Linked_Issues_on_Release["SDLC / Update Linked Issues on Release (1 jobs)"]
      direction TB
      wf_14_SDLC___Update_Linked_Issues_on_Release(["Trigger: SDLC / Update Linked Issues on Release"]):::atlasWorkflow
      job_14_update_linked_issues["update-linked-issues"]:::atlasJob
      wf_14_SDLC___Update_Linked_Issues_on_Release --> job_14_update_linked_issues
    end
    pipeline_root --> wf_14_SDLC___Update_Linked_Issues_on_Release
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_Cron___Stale_Issue_Cleanup["Cron / Stale Issue Cleanup (1 jobs)"]
      direction TB
      wf_4_Cron___Stale_Issue_Cleanup(["Trigger: Cron / Stale Issue Cleanup"]):::atlasWorkflow
      job_4_stale_issue_cleanup["stale-issue-cleanup"]:::atlasJob
      wf_4_Cron___Stale_Issue_Cleanup --> job_4_stale_issue_cleanup
    end
    pipeline_root --> wf_4_Cron___Stale_Issue_Cleanup
  end
  wf_more["+12 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
