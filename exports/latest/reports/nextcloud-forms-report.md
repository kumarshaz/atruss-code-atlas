---
title: Architecture — nextcloud/forms
description: Arc42 and Pipeline report for nextcloud/forms
---

# Repository Architecture Analysis: nextcloud/forms

## Metadata
- **SHA**: `6bab8561e7e29166462808bbc8c6175b257d0df4`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 236
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 236
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Symfony
- **import_edges**: 0 entry(ies)
- **loc**: 53830
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 39604
- **test_file_count**: 134

# Architecture: nextcloud/forms

## Context
- **Repository**: `nextcloud/forms`
- **SHA**: `6bab8561e7e29166462808bbc8c6175b257d0df4`
- **Ecosystem**: PHP
- **Framework**: Symfony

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
    repo_root(["nextcloud/forms (236 components)"]):::atlasRoot
    subgraph sg_dir_0_lib["lib (138)"]
      direction TB
      dir_0_lib["lib (138)"]:::atlasCategory
      sub_0_0_Migration["Migration (56)"]:::atlasWorkflow
      dir_0_lib --> sub_0_0_Migration
      sub_0_1_Db["Db (20)"]:::atlasWorkflow
      dir_0_lib --> sub_0_1_Db
      sub_0_2_Service["Service (9)"]:::atlasWorkflow
      dir_0_lib --> sub_0_2_Service
      sub_0_more["+16 more submodules (53)"]:::atlasMore
      dir_0_lib --> sub_0_more
    end
    repo_root --> dir_0_lib
    subgraph sg_dir_1_tests["tests (91)"]
      direction TB
      dir_1_tests["tests (91)"]:::atlasCategory
      sub_1_0_Unit["Unit (74)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_Unit
      sub_1_1_Integration["Integration (13)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1_Integration
      sub_1_2_stubs["stubs (3)"]:::atlasWorkflow
      dir_1_tests --> sub_1_2_stubs
      sub_1_more["+1 more submodules (1)"]:::atlasMore
      dir_1_tests --> sub_1_more
    end
    repo_root --> dir_1_tests
    dir_2__root_["(root) (5)"]:::atlasCategory
    repo_root --> dir_2__root_
    dir_3_templates["templates (2)"]:::atlasCategory
    repo_root --> dir_3_templates
```

## Component Details

Showing top 60 representative components out of 236 across 4 module group(s):

- **Module `lib`** (138 components — module: 138)
- **Module `tests`** (91 components — module: 91)
- **Module `(root)`** (5 components — module: 5)
- **Module `templates`** (2 components — module: 2)

- **.lib-vendor-organizer** (`.lib-vendor-organizer.php`): module
- **.php-cs-fixer.dist** (`.php-cs-fixer.dist.php`): module
- **AbstractFormEvent** (`lib/Events/AbstractFormEvent.php`): module
- **ActivityConstants** (`lib/Activity/ActivityConstants.php`): module
- **ActivityManager** (`lib/Activity/ActivityManager.php`): module
- **ActivityManagerTest** (`tests/Unit/Activity/ActivityManagerTest.php`): module
- **AnalyticsDatasource** (`lib/Analytics/AnalyticsDatasource.php`): module
- **AnalyticsDatasourceListener** (`lib/Listener/AnalyticsDatasourceListener.php`): module
- **AnalyticsDatasourceTest** (`tests/Unit/Analytics/AnalyticsDatasourceTest.php`): module
- **Answer** (`lib/Db/Answer.php`): module
- **AnswerKeys** (`lib/Helper/AnswerKeys.php`): module
- **AnswerKeysTest** (`tests/Unit/Helper/AnswerKeysTest.php`): module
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
- **CapabilitiesTest** (`tests/Unit/CapabilitiesTest.php`): module
- **CirclesService** (`lib/Service/CirclesService.php`): module
- **CirclesServiceTest** (`tests/Unit/Service/CirclesServiceTest.php`): module
- **CleanUpFormAccessJob** (`lib/BackgroundJob/CleanUpFormAccessJob.php`): module
- **CleanUpFormAccessJobTest** (`tests/Unit/BackgroundJob/CleanUpFormAccessJobTest.php`): module
- **CleanupUploadedFilesJob** (`lib/BackgroundJob/CleanupUploadedFilesJob.php`): module
- **CleanupUploadedFilesJobTest** (`tests/Unit/BackgroundJob/CleanupUploadedFilesJobTest.php`): module
- **CommentsEntityListener** (`lib/Listener/CommentsEntityListener.php`): module
- **CommentsEntityListenerTest** (`tests/Unit/Listener/CommentsEntityListenerTest.php`): module
- **ConfigController** (`lib/Controller/ConfigController.php`): module
- **ConfigControllerTest** (`tests/Unit/Controller/ConfigControllerTest.php`): module
- **ConfigService** (`lib/Service/ConfigService.php`): module
- **ConfigServiceTest** (`tests/Unit/Service/ConfigServiceTest.php`): module
- **ConfirmationEmailService** (`lib/Service/ConfirmationEmailService.php`): module
- **ConfirmationEmailServiceTest** (`tests/Unit/Service/ConfirmationEmailServiceTest.php`): module
- **Constants** (`lib/Constants.php`): module
- **CorrelationIdTrait** (`lib/Db/CorrelationIdTrait.php`): module
- **CorrelationIdsTrait** (`tests/Unit/CorrelationIdsTrait.php`): module
- **DeleteForm** (`lib/Command/DeleteForm.php`): module
- **DeleteFormTest** (`tests/Unit/Command/DeleteFormTest.php`): module
- **DeleteQuestionFoldersJob** (`lib/BackgroundJob/DeleteQuestionFoldersJob.php`): module
- **DeleteQuestionFoldersJobTest** (`tests/Integration/BackgroundJob/DeleteQuestionFoldersJobTest.php`): module
- **EmptyTrash** (`lib/Command/EmptyTrash.php`): module
- **EmptyTrashTest** (`tests/Unit/Command/EmptyTrashTest.php`): module
- **FavoriteMapper** (`lib/Db/FavoriteMapper.php`): module
- **FavoriteMapperTest** (`tests/Integration/DB/FavoriteMapperTest.php`): module
- **FilePathHelper** (`lib/Helper/FilePathHelper.php`): module
- **FilePathHelperTest** (`tests/Unit/Helper/FilePathHelperTest.php`): module
- **Filter** (`lib/Activity/Filter.php`): module
- **FilterTest** (`tests/Unit/Activity/FilterTest.php`): module
- **Form** (`lib/Db/Form.php`): module
- **FormColorService** (`lib/Service/FormColorService.php`): module
- **FormColorServiceTest** (`tests/Unit/Service/FormColorServiceTest.php`): module
- **FormLabelMapper** (`lib/Db/FormLabelMapper.php`): module
- **FormMapper** (`lib/Db/FormMapper.php`): module
- **FormMapperTest** (`tests/Unit/Db/FormMapperTest.php`): module
- **FormMapperTrashTest** (`tests/Integration/DB/FormMapperTrashTest.php`): module
- **FormSubmittedEvent** (`lib/Events/FormSubmittedEvent.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.43/100)
- **Technical Debt Score**: 39.57
- **Estimated Remediation Effort**: 112.39h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 99.51 | 0.15 | dependencies=1014, outdated=0, vulnerable=10, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=24, operational_antipatterns=53, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=28, secrets=11, pipeline_security_findings=10 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1014 | **Vulnerabilities**: 28 | **Secrets**: 11

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2mrg-gjxq-2gvr`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2phh-27fw-q4gc`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3x94-m842-937c`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6hq5-7373-42rg`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6wpp-88cp-7q68`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7c6m-4442-2x6m`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-84wq-86v6-x5j6`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cf2h-pxjq-68xw`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqmv-qgp3-jx75`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hrmw-qprp-wgmc`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j2w7-387v-m2rq`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q4q6-r8wh-5cgh`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rx7m-68vc-ppxh`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rxj4-h86g-25gc`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vvj3-c3rp-c85p`** `phpunit/phpunit` `10.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xh5m-36r6-47m3`** `phpoffice/phpspreadsheet` `5.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `docs/API_v3.md:1048` (`"token": "abcd***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/ja.js:512` (`"Set the public share link token to something easy to remember or generate a new token." : "公開共有***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/ja.json:510` (`"Set the public share link token to something easy to remember or generate a new token." : "公開共有***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/th.js:159` (`"Allow custom public share tokens" : "อนุญ***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/th.json:157` (`"Allow custom public share tokens" : "อนุญ***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_CN.js:512` (`"Set the public share link token to something easy to remember or generate a new token." : "将公开共***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_CN.json:510` (`"Set the public share link token to something easy to remember or generate a new token." : "将公开共***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_HK.js:513` (`"Set the public share link token to something easy to remember or generate a new token." : "將公開分***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_HK.json:511` (`"Set the public share link token to something easy to remember or generate a new token." : "將公開分***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_TW.js:512` (`"Set the public share link token to something easy to remember or generate a new token." : "將公開分***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/zh_TW.json:510` (`"Set the public share link token to something easy to remember or generate a new token." : "將公開分***REDACTED***",`)

### Inventory Sample
- `bamarni/composer-bin-plugin` `1.8` (composer, `composer.json`)
- `humbug/php-scoper` `0.19.0` (composer, `vendor-bin/php-scoper/composer.json`)
- `maennchen/zipstream-php` `2.4` (composer, `composer.json`)
- `nextcloud/coding-standard` `1.3` (composer, `vendor-bin/cs-fixer/composer.json`)
- `phpoffice/phpspreadsheet` `5.0` (composer, `composer.json`)
- `symfony/uid` `6.4.48` (composer, `composer.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package.json`)
- `@nextcloud/dialogs` `8.0.0` (npm, `package-lock.json`)
- `@nextcloud/dialogs` `8.0.0` (npm, `package.json`)
- `@nextcloud/e2e-test-server` `0.7.0` (npm, `package-lock.json`)
- `@nextcloud/e2e-test-server` `0.7.0` (npm, `package.json`)
- `@nextcloud/eslint-config` `9.1.0` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `9.1.0` (npm, `package.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package-lock.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package.json`)
- `@nextcloud/files` `4.2.1` (npm, `package-lock.json`)
- `@nextcloud/files` `4.2.1` (npm, `package.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package.json`)
- `@nextcloud/l10n` `4.0.0` (npm, `package-lock.json`)
- `@nextcloud/l10n` `4.0.0` (npm, `package.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package-lock.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package.json`)
- `@nextcloud/moment` `1.3.5` (npm, `package-lock.json`)
- `@nextcloud/moment` `1.3.5` (npm, `package.json`)
- ... (+984 more dependencies)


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
  pipeline_root(["nextcloud/forms (24 workflows)"]):::atlasRoot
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
    subgraph sg_wf_18_Ask_for_feedback_on_PRs["Ask for feedback on PRs (1 jobs)"]
      direction TB
      wf_18_Ask_for_feedback_on_PRs(["Trigger: Ask for feedback on PRs"]):::atlasWorkflow
      job_18_pr_feedback["pr-feedback"]:::atlasJob
      wf_18_Ask_for_feedback_on_PRs --> job_18_pr_feedback
    end
    pipeline_root --> wf_18_Ask_for_feedback_on_PRs
    subgraph sg_wf_20_Apply_rector_changes["Apply rector changes (1 jobs)"]
      direction TB
      wf_20_Apply_rector_changes(["Trigger: Apply rector changes"]):::atlasWorkflow
      job_20_build["build"]:::atlasJob
      wf_20_Apply_rector_changes --> job_20_build
    end
    pipeline_root --> wf_20_Apply_rector_changes
    subgraph sg_wf_23_Update_workflows["Update workflows (1 jobs)"]
      direction TB
      wf_23_Update_workflows(["Trigger: Update workflows"]):::atlasWorkflow
      job_23_dispatch["dispatch"]:::atlasJob
      wf_23_Update_workflows --> job_23_dispatch
    end
    pipeline_root --> wf_23_Update_workflows
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (3 workflows · 3 jobs)"]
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
  subgraph sg_grp_3_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Build_and_publish_app_release["Build and publish app release (1 jobs)"]
      direction TB
      wf_1_Build_and_publish_app_release(["Trigger: Build and publish app release"]):::atlasWorkflow
      job_1_build_and_publish["build_and_publish"]:::atlasJob
      wf_1_Build_and_publish_app_release --> job_1_build_and_publish
    end
    pipeline_root --> wf_1_Build_and_publish_app_release
    subgraph sg_wf_21_Notify_release_relay_on_release["Notify release-relay on release (1 jobs)"]
      direction TB
      wf_21_Notify_release_relay_on_release(["Trigger: Notify release-relay on release"]):::atlasWorkflow
      job_21_notify["notify"]:::atlasJob
      wf_21_Notify_release_relay_on_release --> job_21_notify
    end
    pipeline_root --> wf_21_Notify_release_relay_on_release
  end
  wf_more["+14 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
