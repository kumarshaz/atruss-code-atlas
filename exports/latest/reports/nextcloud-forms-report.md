---
title: Architecture — nextcloud/forms
description: Arc42 and Pipeline report for nextcloud/forms
---

# Repository Architecture Analysis: nextcloud/forms

## Metadata
- **SHA**: `11e5a2f7e26e69655819ad6ad3b14b3c8a61e82f`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 156
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 156
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: PHP Composer
- **import_edges**: 0 entry(ies)
- **loc**: 34579
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 25090
- **test_file_count**: 78

# Architecture: nextcloud/forms

## Context
- **Repository**: `nextcloud/forms`
- **SHA**: `11e5a2f7e26e69655819ad6ad3b14b3c8a61e82f`
- **Ecosystem**: PHP
- **Framework**: PHP Composer

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/forms
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["nextcloud/forms (156 components)"]):::atlasRoot
    subgraph sg_dir_0_lib["lib (102)"]
      direction TB
      dir_0_lib["lib (102)"]:::atlasCategory
      sub_0_0_Migration["Migration (41)"]:::atlasWorkflow
      dir_0_lib --> sub_0_0_Migration
      sub_0_1_Db["Db (14)"]:::atlasWorkflow
      dir_0_lib --> sub_0_1_Db
      sub_0_2_Activity["Activity (8)"]:::atlasWorkflow
      dir_0_lib --> sub_0_2_Activity
      sub_0_more["+15 more submodules (39)"]:::atlasMore
      dir_0_lib --> sub_0_more
    end
    repo_root --> dir_0_lib
    subgraph sg_dir_1_tests["tests (49)"]
      direction TB
      dir_1_tests["tests (49)"]:::atlasCategory
      sub_1_0_Unit["Unit (38)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_Unit
      sub_1_1_Integration["Integration (7)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1_Integration
      sub_1_2_stubs["stubs (3)"]:::atlasWorkflow
      dir_1_tests --> sub_1_2_stubs
      sub_1_more["+1 more submodules (1)"]:::atlasMore
      dir_1_tests --> sub_1_more
    end
    repo_root --> dir_1_tests
    dir_2__root_["(root) (3)"]:::atlasCategory
    repo_root --> dir_2__root_
    dir_3_templates["templates (2)"]:::atlasCategory
    repo_root --> dir_3_templates
```

## Component Details

Showing top 60 representative components out of 156 across 4 module group(s):

- **Module `lib`** (102 components — module: 102)
- **Module `tests`** (49 components — module: 49)
- **Module `(root)`** (3 components — module: 3)
- **Module `templates`** (2 components — module: 2)

- **.php-cs-fixer.dist** (`.php-cs-fixer.dist.php`): module
- **AbstractFormEvent** (`lib/Events/AbstractFormEvent.php`): module
- **ActivityConstants** (`lib/Activity/ActivityConstants.php`): module
- **ActivityManager** (`lib/Activity/ActivityManager.php`): module
- **ActivityManagerTest** (`tests/Unit/Activity/ActivityManagerTest.php`): module
- **AnalyticsDatasource** (`lib/Analytics/AnalyticsDatasource.php`): module
- **AnalyticsDatasourceListener** (`lib/Listener/AnalyticsDatasourceListener.php`): module
- **AnalyticsDatasourceTest** (`tests/Unit/Analytics/AnalyticsDatasourceTest.php`): module
- **Answer** (`lib/Db/Answer.php`): module
- **AnswerMapper** (`lib/Db/AnswerMapper.php`): module
- **ApiController** (`lib/Controller/ApiController.php`): module
- **ApiControllerTest** (`tests/Unit/Controller/ApiControllerTest.php`): module
- **ApiV3Test** (`tests/Integration/Api/ApiV3Test.php`): module
- **Application** (`lib/AppInfo/Application.php`): module
- **ApplicationTest** (`tests/Unit/AppInfo/ApplicationTest.php`): module
- **AuditEvents** (`tests/Unit/AuditLog/AuditEvents.php`): module
- **AuditLogger** (`lib/AuditLog/AuditLogger.php`): module
- **AuditLoggerTest** (`tests/Unit/AuditLog/AuditLoggerTest.php`): module
- **Capabilities** (`lib/Capabilities.php`): module
- **CirclesService** (`lib/Service/CirclesService.php`): module
- **CirclesServiceTest** (`tests/Unit/Service/CirclesServiceTest.php`): module
- **CleanupUploadedFilesJob** (`lib/BackgroundJob/CleanupUploadedFilesJob.php`): module
- **CleanupUploadedFilesJobTest** (`tests/Unit/BackgroundJob/CleanupUploadedFilesJobTest.php`): module
- **CommentsEntityListener** (`lib/Listener/CommentsEntityListener.php`): module
- **ConfigController** (`lib/Controller/ConfigController.php`): module
- **ConfigControllerTest** (`tests/Unit/Controller/ConfigControllerTest.php`): module
- **ConfigService** (`lib/Service/ConfigService.php`): module
- **ConfigServiceTest** (`tests/Unit/Service/ConfigServiceTest.php`): module
- **ConfirmationEmailService** (`lib/Service/ConfirmationEmailService.php`): module
- **ConfirmationEmailServiceTest** (`tests/Unit/Service/ConfirmationEmailServiceTest.php`): module
- **Constants** (`lib/Constants.php`): module
- **DeleteQuestionFoldersJob** (`lib/BackgroundJob/DeleteQuestionFoldersJob.php`): module
- **DeleteQuestionFoldersJobTest** (`tests/Integration/BackgroundJob/DeleteQuestionFoldersJobTest.php`): module
- **FilePathHelper** (`lib/Helper/FilePathHelper.php`): module
- **FilePathHelperTest** (`tests/Unit/Helper/FilePathHelperTest.php`): module
- **Filter** (`lib/Activity/Filter.php`): module
- **FilterTest** (`tests/Unit/Activity/FilterTest.php`): module
- **Form** (`lib/Db/Form.php`): module
- **FormMapper** (`lib/Db/FormMapper.php`): module
- **FormMapperTest** (`tests/Unit/Db/FormMapperTest.php`): module
- **FormSubmittedEvent** (`lib/Events/FormSubmittedEvent.php`): module
- **FormsActivitySettings** (`lib/Activity/Settings/FormsActivitySettings.php`): module
- **FormsActivitySettingsTest** (`tests/Unit/Activity/Settings/FormsActivitySettingsTest.php`): module
- **FormsMigrator** (`lib/FormsMigrator.php`): module
- **FormsMigratorTest** (`tests/Unit/FormsMigratorTest.php`): module
- **FormsSearchResultEntry** (`lib/Search/FormsSearchResultEntry.php`): module
- **FormsService** (`lib/Service/FormsService.php`): module
- **FormsServiceTest** (`tests/Unit/Service/FormsServiceTest.php`): module
- **IntegrationBase** (`tests/Integration/IntegrationBase.php`): module
- **JumpHelper** (`lib/Helper/JumpHelper.php`): module
- **JumpHelperTest** (`tests/Unit/Helper/JumpHelperTest.php`): module
- **MediaService** (`lib/Service/MediaService.php`): module
- **MediaServiceTest** (`tests/Unit/Service/MediaServiceTest.php`): module
- **MockedMapperException** (`tests/Unit/MockedMapperException.php`): module
- **NewShare** (`lib/Activity/Settings/NewShare.php`): module
- **NewShareTest** (`tests/Unit/Activity/Settings/NewShareTest.php`): module
- **NewSharedSubmission** (`lib/Activity/Settings/NewSharedSubmission.php`): module
- **NewSharedSubmissionTest** (`tests/Unit/Activity/Settings/NewSharedSubmissionTest.php`): module
- **NewSubmission** (`lib/Activity/Settings/NewSubmission.php`): module
- **NewSubmissionTest** (`tests/Unit/Activity/Settings/NewSubmissionTest.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.41/100)
- **Technical Debt Score**: 39.59
- **Estimated Remediation Effort**: 101.90h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 99.42 | 0.15 | dependencies=1027, outdated=0, vulnerable=12, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=23, operational_antipatterns=51, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=27, secrets=7, pipeline_security_findings=10 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1027 | **Vulnerabilities**: 27 | **Secrets**: 7

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2mrg-gjxq-2gvr`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2phh-27fw-q4gc`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2wm5-q62r-hmrv`** `colord` `2.9.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3x94-m842-937c`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4528-x5fx-h6hg`** `joi` `18.2.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-477h-4r7f-fvrx`** `pbkdf2` `3.1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6hq5-7373-42rg`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6wpp-88cp-7q68`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7c6m-4442-2x6m`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-84wq-86v6-x5j6`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g7r4-m6w7-qqqr`** `esbuild` `0.27.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hrmw-qprp-wgmc`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j2w7-387v-m2rq`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q4q6-r8wh-5cgh`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rx7m-68vc-ppxh`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rxj4-h86g-25gc`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vvj3-c3rp-c85p`** `phpunit/phpunit` `10.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xh5m-36r6-47m3`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `docs/API_v3.md:723` (`"token": "abcd***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_CN.js:282` (`"Set the public share link token to something easy to remember or generate a new token." : "将公开共***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_CN.json:280` (`"Set the public share link token to something easy to remember or generate a new token." : "将公开共***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_HK.js:293` (`"Set the public share link token to something easy to remember or generate a new token." : "將公開分***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_HK.json:291` (`"Set the public share link token to something easy to remember or generate a new token." : "將公開分***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_TW.js:329` (`"Set the public share link token to something easy to remember or generate a new token." : "將公開分***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_TW.json:327` (`"Set the public share link token to something easy to remember or generate a new token." : "將公開分***REDACTED***",`)

### Inventory Sample
- `maennchen/zipstream-php` `2.4` (composer, `composer.json`)
- `nextcloud/coding-standard` `1.3` (composer, `vendor-bin/cs-fixer/composer.json`)
- `phpoffice/phpspreadsheet` `5.0` (composer, `composer.json`)
- `@material-symbols/svg-400` `0.49.0` (npm, `package-lock.json`)
- `@material-symbols/svg-400` `0.49.0` (npm, `package.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package.json`)
- `@nextcloud/dialogs` `8.0.0` (npm, `package-lock.json`)
- `@nextcloud/dialogs` `8.0.0` (npm, `package.json`)
- `@nextcloud/e2e-test-server` `0.6.1` (npm, `package-lock.json`)
- `@nextcloud/e2e-test-server` `0.6.1` (npm, `package.json`)
- `@nextcloud/eslint-config` `9.0.1` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `9.0.1` (npm, `package.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package-lock.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package.json`)
- `@nextcloud/files` `4.1.1` (npm, `package-lock.json`)
- `@nextcloud/files` `4.1.1` (npm, `package.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package.json`)
- `@nextcloud/l10n` `3.4.1` (npm, `package-lock.json`)
- `@nextcloud/l10n` `3.4.1` (npm, `package.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package-lock.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package.json`)
- `@nextcloud/moment` `1.3.5` (npm, `package-lock.json`)
- `@nextcloud/moment` `1.3.5` (npm, `package.json`)
- `@nextcloud/prettier-config` `1.2.0` (npm, `package-lock.json`)
- ... (+997 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/forms
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/forms (23 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (16 workflows · 36 jobs)"]
    direction TB
    subgraph sg_wf_4_Lint_eslint["Lint eslint (3 jobs)"]
      direction TB
      wf_4_Lint_eslint(["Trigger: Lint eslint"]):::atlasWorkflow
      job_4_changes["changes"]:::atlasJob
      job_4_lint["lint"]:::atlasJob
      job_4_summary["summary"]:::atlasJob
      wf_4_Lint_eslint --> job_4_changes
      job_4_changes --> job_4_lint
      job_4_changes --> job_4_summary
      job_4_lint --> job_4_summary
    end
    pipeline_root --> wf_4_Lint_eslint
    subgraph sg_wf_7_Lint_php["Lint php (3 jobs)"]
      direction TB
      wf_7_Lint_php(["Trigger: Lint php"]):::atlasWorkflow
      job_7_matrix["matrix"]:::atlasJob
      job_7_php_lint["php-lint"]:::atlasJob
      job_7_summary["summary"]:::atlasJob
      wf_7_Lint_php --> job_7_matrix
      job_7_matrix --> job_7_php_lint
      job_7_php_lint --> job_7_summary
    end
    pipeline_root --> wf_7_Lint_php
    subgraph sg_wf_9_Node_tests["Node tests (3 jobs)"]
      direction TB
      wf_9_Node_tests(["Trigger: Node tests"]):::atlasWorkflow
      job_9_changes["changes"]:::atlasJob
      job_9_test["test"]:::atlasJob
      job_9_summary["summary"]:::atlasJob
      wf_9_Node_tests --> job_9_changes
      job_9_changes --> job_9_test
      job_9_changes --> job_9_summary
      job_9_test --> job_9_summary
    end
    pipeline_root --> wf_9_Node_tests
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_17_Ask_for_feedback_on_PRs["Ask for feedback on PRs (1 jobs)"]
      direction TB
      wf_17_Ask_for_feedback_on_PRs(["Trigger: Ask for feedback on PRs"]):::atlasWorkflow
      job_17_pr_feedback["pr-feedback"]:::atlasJob
      wf_17_Ask_for_feedback_on_PRs --> job_17_pr_feedback
    end
    pipeline_root --> wf_17_Ask_for_feedback_on_PRs
    subgraph sg_wf_19_Apply_rector_changes["Apply rector changes (1 jobs)"]
      direction TB
      wf_19_Apply_rector_changes(["Trigger: Apply rector changes"]):::atlasWorkflow
      job_19_build["build"]:::atlasJob
      wf_19_Apply_rector_changes --> job_19_build
    end
    pipeline_root --> wf_19_Apply_rector_changes
    subgraph sg_wf_22_Update_workflows["Update workflows (1 jobs)"]
      direction TB
      wf_22_Update_workflows(["Trigger: Update workflows"]):::atlasWorkflow
      job_22_dispatch["dispatch"]:::atlasJob
      wf_22_Update_workflows --> job_22_dispatch
    end
    pipeline_root --> wf_22_Update_workflows
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Build_and_publish_app_release["Build and publish app release (1 jobs)"]
      direction TB
      wf_1_Build_and_publish_app_release(["Trigger: Build and publish app release"]):::atlasWorkflow
      job_1_build_and_publish["build_and_publish"]:::atlasJob
      wf_1_Build_and_publish_app_release --> job_1_build_and_publish
    end
    pipeline_root --> wf_1_Build_and_publish_app_release
    subgraph sg_wf_20_Notify_release_relay_on_release["Notify release-relay on release (1 jobs)"]
      direction TB
      wf_20_Notify_release_relay_on_release(["Trigger: Notify release-relay on release"]):::atlasWorkflow
      job_20_notify["notify"]:::atlasJob
      wf_20_Notify_release_relay_on_release --> job_20_notify
    end
    pipeline_root --> wf_20_Notify_release_relay_on_release
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_2_Auto_approve_Dependabot_PRs["Auto approve Dependabot PRs (1 jobs)"]
      direction TB
      wf_2_Auto_approve_Dependabot_PRs(["Trigger: Auto approve Dependabot PRs"]):::atlasWorkflow
      job_2_auto_approve_merge["auto-approve-merge"]:::atlasJob
      wf_2_Auto_approve_Dependabot_PRs --> job_2_auto_approve_merge
    end
    pipeline_root --> wf_2_Auto_approve_Dependabot_PRs
    subgraph sg_wf_3_Block_fixup_and_squash_commits["Block fixup and squash commits (1 jobs)"]
      direction TB
      wf_3_Block_fixup_and_squash_commits(["Trigger: Block fixup and squash commits"]):::atlasWorkflow
      job_3_commit_message_check["commit-message-check"]:::atlasJob
      wf_3_Block_fixup_and_squash_commits --> job_3_commit_message_check
    end
    pipeline_root --> wf_3_Block_fixup_and_squash_commits
  end
  wf_more["+13 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
