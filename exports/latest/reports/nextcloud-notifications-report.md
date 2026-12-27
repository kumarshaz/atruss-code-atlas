---
title: Architecture — nextcloud/notifications
description: Arc42 and Pipeline report for nextcloud/notifications
---

# Repository Architecture Analysis: nextcloud/notifications

## Metadata
- **SHA**: `4f62f5a1eefaf7a5f501a941b74199c9c0cd5fb9`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 88
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 88
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Symfony
- **import_edges**: 0 entry(ies)
- **loc**: 13092
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 9619
- **test_file_count**: 51

# Architecture: nextcloud/notifications

## Context
- **Repository**: `nextcloud/notifications`
- **SHA**: `4f62f5a1eefaf7a5f501a941b74199c9c0cd5fb9`
- **Ecosystem**: PHP
- **Framework**: Symfony

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/notifications
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["nextcloud/notifications (88 components)"]):::atlasRoot
    subgraph sg_dir_0_lib["lib (52)"]
      direction TB
      dir_0_lib["lib (52)"]:::atlasCategory
      sub_0_0__module_root_["(module root) (8)"]:::atlasWorkflow
      dir_0_lib --> sub_0_0__module_root_
      sub_0_1_Migration["Migration (7)"]:::atlasWorkflow
      dir_0_lib --> sub_0_1_Migration
      sub_0_2_Controller["Controller (6)"]:::atlasWorkflow
      dir_0_lib --> sub_0_2_Controller
      sub_0_more["+11 more submodules (31)"]:::atlasMore
      dir_0_lib --> sub_0_more
    end
    repo_root --> dir_0_lib
    subgraph sg_dir_1_tests["tests (31)"]
      direction TB
      dir_1_tests["tests (31)"]:::atlasCategory
      sub_1_0_Unit["Unit (22)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_Unit
      sub_1_1_Integration["Integration (6)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1_Integration
      sub_1_2_stubs["stubs (3)"]:::atlasWorkflow
      dir_1_tests --> sub_1_2_stubs
    end
    repo_root --> dir_1_tests
    dir_2__root_["(root) (2)"]:::atlasCategory
    repo_root --> dir_2__root_
    dir_3_templates["templates (2)"]:::atlasCategory
    repo_root --> dir_3_templates
    dir_4_composer["composer (1)"]:::atlasCategory
    repo_root --> dir_4_composer
```

## Component Details

Showing top 60 representative components out of 88 across 5 module group(s):

- **Module `lib`** (52 components — module: 52)
- **Module `tests`** (31 components — module: 31)
- **Module `(root)`** (2 components — module: 2)
- **Module `templates`** (2 components — module: 2)
- **Module `composer`** (1 components — module: 1)

- **.php-cs-fixer.dist** (`.php-cs-fixer.dist.php`): module
- **APIController** (`lib/Controller/APIController.php`): module
- **APIControllerTest** (`tests/Unit/Controller/APIControllerTest.php`): module
- **ActivationSubStatus** (`lib/WebPush/ActivationSubStatus.php`): module
- **AddMissingIndicesListener** (`lib/Listener/AddMissingIndicesListener.php`): module
- **Admin** (`lib/Settings/Admin.php`): module
- **AdminNotifications** (`lib/Notifier/AdminNotifications.php`): module
- **AdminSection** (`lib/Settings/AdminSection.php`): module
- **App** (`lib/App.php`): module
- **AppTest** (`tests/Unit/AppTest.php`): module
- **Application** (`lib/AppInfo/Application.php`): module
- **Application** (`tests/Integration/app/lib/AppInfo/Application.php`): module
- **ApplicationTest** (`tests/Unit/AppInfo/ApplicationTest.php`): module
- **AuthTokenListener** (`lib/Listener/AuthTokenListener.php`): module
- **AuthTokenListenerTest** (`tests/Unit/Listener/AuthTokenListenerTest.php`): module
- **BeforeTemplateRenderedListener** (`lib/Listener/BeforeTemplateRenderedListener.php`): module
- **CSPListener** (`lib/Listener/CSPListener.php`): module
- **Capabilities** (`lib/Capabilities.php`): module
- **CapabilitiesTest** (`tests/Unit/CapabilitiesTest.php`): module
- **ClientAdapter** (`lib/WebPush/ClientAdapter.php`): module
- **ClientAdapterTest** (`tests/Unit/WebPush/ClientAdapterTest.php`): module
- **ClientException** (`lib/WebPush/ClientException.php`): module
- **ClientService** (`lib/Service/ClientService.php`): module
- **CommandLineTrait** (`tests/Integration/features/bootstrap/CommandLineTrait.php`): module
- **Delete** (`lib/Command/Delete.php`): module
- **EndpointController** (`lib/Controller/EndpointController.php`): module
- **EndpointController** (`tests/Integration/app/lib/Controller/EndpointController.php`): module
- **EndpointControllerTest** (`tests/Unit/Controller/EndpointControllerTest.php`): module
- **ExpireActivityNotifications** (`lib/BackgroundJob/ExpireActivityNotifications.php`): module
- **ExpireActivityNotificationsTest** (`tests/Unit/BackgroundJob/ExpireActivityNotificationsTest.php`): module
- **FeatureContext** (`tests/Integration/features/bootstrap/FeatureContext.php`): module
- **Generate** (`lib/Command/Generate.php`): module
- **GenerateTest** (`tests/Unit/Command/GenerateTest.php`): module
- **GenerateUserSettings** (`lib/BackgroundJob/GenerateUserSettings.php`): module
- **Handler** (`lib/Handler.php`): module
- **HandlerTest** (`tests/Unit/HandlerTest.php`): module
- **InvalidDeviceTokenException** (`lib/Exceptions/InvalidDeviceTokenException.php`): module
- **MailNotifications** (`lib/MailNotifications.php`): module
- **MailNotificationsTest** (`tests/Unit/MailNotificationsTest.php`): module
- **NewSubStatus** (`lib/WebPush/NewSubStatus.php`): module
- **NotificationNotFoundException** (`lib/Exceptions/NotificationNotFoundException.php`): module
- **Notifier** (`tests/Integration/app/lib/Notifier.php`): module
- **NotifierTest** (`tests/Unit/Notifier/NotifierTest.php`): module
- **Operation** (`lib/AuditLog/Operation.php`): module
- **OperationTest** (`tests/Unit/AuditLog/OperationTest.php`): module
- **Personal** (`lib/Settings/Personal.php`): module
- **PersonalSection** (`lib/Settings/PersonalSection.php`): module
- **PromiseAdapter** (`lib/WebPush/PromiseAdapter.php`): module
- **PromiseAdapterTest** (`tests/Unit/WebPush/PromiseAdapterTest.php`): module
- **Push** (`lib/Push.php`): module
- **PushController** (`lib/Controller/PushController.php`): module
- **PushControllerTest** (`tests/Unit/Controller/PushControllerTest.php`): module
- **PushTest** (`tests/Unit/PushTest.php`): module
- **ResponseDefinitions** (`lib/ResponseDefinitions.php`): module
- **SendNotificationMails** (`lib/BackgroundJob/SendNotificationMails.php`): module
- **Settings** (`lib/Model/Settings.php`): module
- **SettingsController** (`lib/Controller/SettingsController.php`): module
- **SettingsControllerTest** (`tests/Unit/Controller/SettingsControllerTest.php`): module
- **SettingsMapper** (`lib/Model/SettingsMapper.php`): module
- **SetupWarningOnRateLimitReached** (`lib/Settings/SetupWarningOnRateLimitReached.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.41/100)
- **Technical Debt Score**: 39.59
- **Estimated Remediation Effort**: 68.40h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 99.41 | 0.15 | dependencies=927, outdated=0, vulnerable=11, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=27, operational_antipatterns=50, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=11, secrets=4, pipeline_security_findings=6 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 927 | **Vulnerabilities**: 11 | **Secrets**: 4

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/Unit/Controller/PushControllerTest.php:51` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `tests/Unit/Controller/WebPushControllerTest.php:50` (`protected static string $uaPublicKey = 'BCVx***REDACTED***';`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/Unit/PushTest.php:840` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `tests/Unit/WebPushClientTest.php:25` (`protected static string $uaPublicKey = 'BCVx***REDACTED***';`)

### Inventory Sample
- `bamarni/composer-bin-plugin` `1.9.1` (composer, `composer.json`)
- `coenjacobs/mozart` `1.2.3` (composer, `vendor-bin/mozart/composer.json`)
- `guzzlehttp/psr7` `3.6` (composer, `composer.json`)
- `minishlink/web-push` `11.0` (composer, `composer.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package.json`)
- `@nextcloud/browser-storage` `0.5.0` (npm, `package-lock.json`)
- `@nextcloud/browser-storage` `0.5.0` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package.json`)
- `@nextcloud/capabilities` `1.2.1` (npm, `package-lock.json`)
- `@nextcloud/capabilities` `1.2.1` (npm, `package.json`)
- `@nextcloud/dialogs` `8.0.0` (npm, `package-lock.json`)
- `@nextcloud/dialogs` `8.0.0` (npm, `package.json`)
- `@nextcloud/eslint-config` `9.1.0` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `9.1.0` (npm, `package.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package-lock.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package.json`)
- `@nextcloud/l10n` `3.5.0` (npm, `package-lock.json`)
- `@nextcloud/l10n` `3.5.0` (npm, `package.json`)
- `@nextcloud/notify_push` `1.4.0` (npm, `package-lock.json`)
- `@nextcloud/notify_push` `1.4.0` (npm, `package.json`)
- `@nextcloud/router` `3.1.0` (npm, `package.json`)
- `@nextcloud/router` `3.2.0` (npm, `package-lock.json`)
- `@nextcloud/stylelint-config` `3.2.2` (npm, `package-lock.json`)
- `@nextcloud/stylelint-config` `3.2.2` (npm, `package.json`)
- ... (+897 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/notifications
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/notifications (27 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (17 workflows · 33 jobs)"]
    direction TB
    subgraph sg_wf_7_Lint_eslint["Lint eslint (3 jobs)"]
      direction TB
      wf_7_Lint_eslint(["Trigger: Lint eslint"]):::atlasWorkflow
      job_7_changes["changes"]:::atlasJob
      job_7_lint["lint"]:::atlasJob
      job_7_summary["summary"]:::atlasJob
      wf_7_Lint_eslint --> job_7_changes
      job_7_changes --> job_7_lint
      job_7_changes --> job_7_summary
      job_7_lint --> job_7_summary
    end
    pipeline_root --> wf_7_Lint_eslint
    subgraph sg_wf_10_Lint_php["Lint php (3 jobs)"]
      direction TB
      wf_10_Lint_php(["Trigger: Lint php"]):::atlasWorkflow
      job_10_matrix["matrix"]:::atlasJob
      job_10_php_lint["php-lint"]:::atlasJob
      job_10_summary["summary"]:::atlasJob
      wf_10_Lint_php --> job_10_matrix
      job_10_matrix --> job_10_php_lint
      job_10_php_lint --> job_10_summary
    end
    pipeline_root --> wf_10_Lint_php
    subgraph sg_wf_14_Build_Javascript["Build Javascript (3 jobs)"]
      direction TB
      wf_14_Build_Javascript(["Trigger: Build Javascript"]):::atlasWorkflow
      job_14_changes["changes"]:::atlasJob
      job_14_build["build"]:::atlasJob
      job_14_summary["summary"]:::atlasJob
      wf_14_Build_Javascript --> job_14_changes
      job_14_changes --> job_14_build
      job_14_changes --> job_14_summary
      job_14_build --> job_14_summary
    end
    pipeline_root --> wf_14_Build_Javascript
    subgraph sg_wf_17_PHPUnit_MySQL["PHPUnit MySQL (3 jobs)"]
      direction TB
      wf_17_PHPUnit_MySQL(["Trigger: PHPUnit MySQL"]):::atlasWorkflow
      job_17_changes_and_matrix["changes-and-matrix"]:::atlasJob
      job_17_phpunit_mysql["phpunit-mysql"]:::atlasJob
      job_17_summary["summary"]:::atlasJob
      wf_17_PHPUnit_MySQL --> job_17_changes_and_matrix
      job_17_changes_and_matrix --> job_17_phpunit_mysql
      job_17_changes_and_matrix --> job_17_summary
      job_17_phpunit_mysql --> job_17_summary
    end
    pipeline_root --> wf_17_PHPUnit_MySQL
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (7 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_1_Block_merges_during_freezes["Block merges during freezes (1 jobs)"]
      direction TB
      wf_1_Block_merges_during_freezes(["Trigger: Block merges during freezes"]):::atlasWorkflow
      job_1_block_merges_during_freeze["block-merges-during-freeze"]:::atlasJob
      wf_1_Block_merges_during_freezes --> job_1_block_merges_during_freeze
    end
    pipeline_root --> wf_1_Block_merges_during_freezes
    subgraph sg_wf_5_Auto_approve_Dependabot_PRs["Auto approve Dependabot PRs (1 jobs)"]
      direction TB
      wf_5_Auto_approve_Dependabot_PRs(["Trigger: Auto approve Dependabot PRs"]):::atlasWorkflow
      job_5_auto_approve_merge["auto-approve-merge"]:::atlasJob
      wf_5_Auto_approve_Dependabot_PRs --> job_5_auto_approve_merge
    end
    pipeline_root --> wf_5_Auto_approve_Dependabot_PRs
    subgraph sg_wf_6_Block_fixup_and_squash_commits["Block fixup and squash commits (1 jobs)"]
      direction TB
      wf_6_Block_fixup_and_squash_commits(["Trigger: Block fixup and squash commits"]):::atlasWorkflow
      job_6_commit_message_check["commit-message-check"]:::atlasJob
      wf_6_Block_fixup_and_squash_commits --> job_6_commit_message_check
    end
    pipeline_root --> wf_6_Block_fixup_and_squash_commits
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_24_Update_workflows["Update workflows (1 jobs)"]
      direction TB
      wf_24_Update_workflows(["Trigger: Update workflows"]):::atlasWorkflow
      job_24_dispatch["dispatch"]:::atlasJob
      wf_24_Update_workflows --> job_24_dispatch
    end
    pipeline_root --> wf_24_Update_workflows
    wf_25_Update_nextcloud_ocp["Update nextcloud/ocp (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_25_Update_nextcloud_ocp
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 2 jobs)"]
    direction TB
    wf_4_OpenAPI_Command["OpenAPI Command (2 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_4_OpenAPI_Command
  end
  wf_more["+17 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
