---
title: Architecture — nextcloud/serverinfo
description: Arc42 and Pipeline report for nextcloud/serverinfo
---

# Repository Architecture Analysis: nextcloud/serverinfo

## Metadata
- **SHA**: `f2f57d63c192eb5c1bf7afca39fd0fa3e3f21c16`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 167
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 167
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: PHP Composer
- **import_edges**: 0 entry(ies)
- **loc**: 24736
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 16650
- **test_file_count**: 126

# Architecture: nextcloud/serverinfo

## Context
- **Repository**: `nextcloud/serverinfo`
- **SHA**: `f2f57d63c192eb5c1bf7afca39fd0fa3e3f21c16`
- **Ecosystem**: PHP
- **Framework**: PHP Composer

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/serverinfo
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["nextcloud/serverinfo (167 components)"]):::atlasRoot
    subgraph sg_dir_0_lib["lib (115)"]
      direction TB
      dir_0_lib["lib (115)"]:::atlasCategory
      sub_0_0_OsStatus["OsStatus (52)"]:::atlasWorkflow
      dir_0_lib --> sub_0_0_OsStatus
      sub_0_1__module_root_["(module root) (14)"]:::atlasWorkflow
      dir_0_lib --> sub_0_1__module_root_
      sub_0_2_Database["Database (14)"]:::atlasWorkflow
      dir_0_lib --> sub_0_2_Database
      sub_0_more["+11 more submodules (35)"]:::atlasMore
      dir_0_lib --> sub_0_more
    end
    repo_root --> dir_0_lib
    subgraph sg_dir_1_tests["tests (49)"]
      direction TB
      dir_1_tests["tests (49)"]:::atlasCategory
      sub_1_0_lib["lib (48)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_lib
      sub_1_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1__module_root_
    end
    repo_root --> dir_1_tests
    dir_2__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_2__root_
    dir_3_appinfo["appinfo (1)"]:::atlasCategory
    repo_root --> dir_3_appinfo
    dir_4_templates["templates (1)"]:::atlasCategory
    repo_root --> dir_4_templates
```

## Component Details

Showing top 60 representative components out of 167 across 5 module group(s):

- **Module `lib`** (115 components — module: 115)
- **Module `tests`** (49 components — module: 49)
- **Module `(root)`** (1 components — module: 1)
- **Module `appinfo`** (1 components — module: 1)
- **Module `templates`** (1 components — module: 1)

- **.php-cs-fixer.dist** (`.php-cs-fixer.dist.php`): module
- **AbstractOsCheck** (`lib/SetupChecks/AbstractOsCheck.php`): module
- **AdminSection** (`lib/Settings/AdminSection.php`): module
- **AdminSettings** (`lib/Settings/AdminSettings.php`): module
- **Advisor** (`lib/Database/Advisor.php`): module
- **AdvisorTest** (`tests/lib/Database/AdvisorTest.php`): module
- **ApiController** (`lib/Controller/ApiController.php`): module
- **ApiControllerTest** (`tests/lib/ApiControllerTest.php`): module
- **Apk** (`lib/OsStatus/Packages/Apk.php`): module
- **Application** (`lib/AppInfo/Application.php`): module
- **ApplyDescriptor** (`lib/Database/ApplyDescriptor.php`): module
- **Apt** (`lib/OsStatus/Packages/Apt.php`): module
- **AptTest** (`tests/lib/OsStatus/AptTest.php`): module
- **AutomaticUpdates** (`lib/OsStatus/Packages/AutomaticUpdates.php`): module
- **BackgroundJobs** (`lib/Collector/BackgroundJobs.php`): module
- **BackgroundJobsTest** (`tests/lib/Collector/BackgroundJobsTest.php`): module
- **CPU** (`lib/Resources/CPU.php`): module
- **CheckSummary** (`lib/Database/CheckSummary.php`): module
- **CommandOutput** (`lib/OperatingSystems/CommandOutput.php`): module
- **CommandResult** (`lib/OsStatus/Host/CommandResult.php`): module
- **CommandRunner** (`lib/OsStatus/Host/CommandRunner.php`): module
- **CommandRunnerTest** (`tests/lib/OsStatus/CommandRunnerTest.php`): module
- **Concern** (`lib/OsStatus/Verdict/Concern.php`): module
- **ConcernTexts** (`lib/OsStatus/Verdict/ConcernTexts.php`): module
- **ConcernTextsTest** (`tests/lib/OsStatus/ConcernTextsTest.php`): module
- **ConfigLexicon** (`lib/Config/ConfigLexicon.php`): module
- **CoreLibraryProbe** (`lib/OsStatus/Reboot/CoreLibraryProbe.php`): module
- **Cron** (`lib/Collector/Cron.php`): module
- **CronTest** (`tests/lib/Collector/CronTest.php`): module
- **DatabaseChecks** (`lib/SetupChecks/DatabaseChecks.php`): module
- **DatabaseChecksTest** (`tests/lib/SetupChecks/DatabaseChecksTest.php`): module
- **DatabaseController** (`lib/Controller/DatabaseController.php`): module
- **DatabaseControllerLiveTest** (`tests/lib/Database/DatabaseControllerLiveTest.php`): module
- **DatabaseProbe** (`lib/Database/DatabaseProbe.php`): module
- **DatabaseStatistics** (`lib/DatabaseStatistics.php`): module
- **Disk** (`lib/Resources/Disk.php`): module
- **Dnf** (`lib/OsStatus/Packages/Dnf.php`): module
- **DnfTest** (`tests/lib/OsStatus/DnfTest.php`): module
- **Dummy** (`lib/OperatingSystems/Dummy.php`): module
- **DummyTest** (`tests/lib/DummyTest.php`): module
- **EntryPointsTest** (`tests/lib/OsStatus/EntryPointsTest.php`): module
- **Environment** (`lib/OsStatus/Environment.php`): module
- **EnvironmentDetector** (`lib/OsStatus/EnvironmentDetector.php`): module
- **EnvironmentDetectorTest** (`tests/lib/OsStatus/EnvironmentDetectorTest.php`): module
- **ExpressionEvaluator** (`lib/Database/ExpressionEvaluator.php`): module
- **ExpressionException** (`lib/Database/ExpressionException.php`): module
- **FakeHost** (`tests/lib/OsStatus/FakeHost.php`): module
- **FakeL10N** (`tests/lib/OsStatus/FakeL10N.php`): module
- **FpmStatistics** (`lib/FpmStatistics.php`): module
- **FreeBSD** (`lib/OperatingSystems/FreeBSD.php`): module
- **FreeBSDTest** (`tests/lib/FreeBSDTest.php`): module
- **HeldPackage** (`lib/OsStatus/Packages/HeldPackage.php`): module
- **HelperReport** (`lib/OsStatus/Helper/HelperReport.php`): module
- **HelperReportReader** (`lib/OsStatus/Helper/HelperReportReader.php`): module
- **HelperReportReaderTest** (`tests/lib/OsStatus/HelperReportReaderTest.php`): module
- **HelperScriptTest** (`tests/lib/OsStatus/HelperScriptTest.php`): module
- **HelperState** (`lib/OsStatus/Helper/HelperState.php`): module
- **IHost** (`lib/OsStatus/Host/IHost.php`): module
- **IOperatingSystem** (`lib/OperatingSystems/IOperatingSystem.php`): module
- **IPackageManager** (`lib/OsStatus/Packages/IPackageManager.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.36/100)
- **Technical Debt Score**: 39.64
- **Estimated Remediation Effort**: 65.91h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 99.07 | 0.15 | dependencies=804, outdated=0, vulnerable=15, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=22, operational_antipatterns=43, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=17, secrets=0, pipeline_security_findings=8 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 804 | **Vulnerabilities**: 17 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `13.0.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cf2h-pxjq-68xw`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f23m-r3pf-42rh`** `lodash` `4.17.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqmv-qgp3-jx75`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `13.0.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r5fr-rjxr-66jc`** `lodash` `4.17.23` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@nextcloud/axios` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package.json`)
- `@nextcloud/eslint-config` `9.0.1` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `9.0.1` (npm, `package.json`)
- `@nextcloud/l10n` `3.4.1` (npm, `package-lock.json`)
- `@nextcloud/l10n` `3.4.1` (npm, `package.json`)
- `@nextcloud/password-confirmation` `6.2.1` (npm, `package-lock.json`)
- `@nextcloud/password-confirmation` `6.2.1` (npm, `package.json`)
- `@nextcloud/router` `3.2.0` (npm, `package-lock.json`)
- `@nextcloud/router` `3.2.0` (npm, `package.json`)
- `@nextcloud/vite-config` `2.5.1` (npm, `package.json`)
- `@nextcloud/vite-config` `2.5.4` (npm, `package-lock.json`)
- `@nextcloud/vue` `9.13.1` (npm, `package.json`)
- `@nextcloud/vue` `9.14.1` (npm, `package-lock.json`)
- `@vitejs/plugin-vue` `6.0.10` (npm, `package-lock.json`)
- `@vitejs/plugin-vue` `6.0.10` (npm, `package.json`)
- `@vue/test-utils` `2.5.1` (npm, `package.json`)
- `@vue/test-utils` `2.6.0` (npm, `package-lock.json`)
- `chart.js` `4.6.1` (npm, `package-lock.json`)
- `chart.js` `4.6.1` (npm, `package.json`)
- `happy-dom` `21.0.4` (npm, `package-lock.json`)
- `happy-dom` `21.0.4` (npm, `package.json`)
- `vitest` `5.1.0` (npm, `package-lock.json`)
- `vitest` `5.1.0` (npm, `package.json`)
- `vue` `3.5.44` (npm, `package-lock.json`)
- `vue` `3.5.44` (npm, `package.json`)
- `vue-chartjs` `5.3.4` (npm, `package-lock.json`)
- `vue-chartjs` `5.3.4` (npm, `package.json`)
- ... (+774 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/serverinfo
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/serverinfo (22 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (13 workflows · 29 jobs)"]
    direction TB
    subgraph sg_wf_8_Lint_php["Lint php (3 jobs)"]
      direction TB
      wf_8_Lint_php(["Trigger: Lint php"]):::atlasWorkflow
      job_8_matrix["matrix"]:::atlasJob
      job_8_php_lint["php-lint"]:::atlasJob
      job_8_summary["summary"]:::atlasJob
      wf_8_Lint_php --> job_8_matrix
      job_8_matrix --> job_8_php_lint
      job_8_php_lint --> job_8_summary
    end
    pipeline_root --> wf_8_Lint_php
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
    subgraph sg_wf_11_Build_Javascript["Build Javascript (3 jobs)"]
      direction TB
      wf_11_Build_Javascript(["Trigger: Build Javascript"]):::atlasWorkflow
      job_11_changes["changes"]:::atlasJob
      job_11_build["build"]:::atlasJob
      job_11_summary["summary"]:::atlasJob
      wf_11_Build_Javascript --> job_11_changes
      job_11_changes --> job_11_build
      job_11_changes --> job_11_summary
      job_11_build --> job_11_summary
    end
    pipeline_root --> wf_11_Build_Javascript
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (5 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_1_Block_merges_during_freezes["Block merges during freezes (1 jobs)"]
      direction TB
      wf_1_Block_merges_during_freezes(["Trigger: Block merges during freezes"]):::atlasWorkflow
      job_1_block_merges_during_freeze["block-merges-during-freeze"]:::atlasJob
      wf_1_Block_merges_during_freezes --> job_1_block_merges_during_freeze
    end
    pipeline_root --> wf_1_Block_merges_during_freezes
    subgraph sg_wf_4_Auto_approve_Dependabot_PRs["Auto approve Dependabot PRs (1 jobs)"]
      direction TB
      wf_4_Auto_approve_Dependabot_PRs(["Trigger: Auto approve Dependabot PRs"]):::atlasWorkflow
      job_4_auto_approve_merge["auto-approve-merge"]:::atlasJob
      wf_4_Auto_approve_Dependabot_PRs --> job_4_auto_approve_merge
    end
    pipeline_root --> wf_4_Auto_approve_Dependabot_PRs
    subgraph sg_wf_5_Block_fixup_and_squash_commits["Block fixup and squash commits (1 jobs)"]
      direction TB
      wf_5_Block_fixup_and_squash_commits(["Trigger: Block fixup and squash commits"]):::atlasWorkflow
      job_5_commit_message_check["commit-message-check"]:::atlasJob
      wf_5_Block_fixup_and_squash_commits --> job_5_commit_message_check
    end
    pipeline_root --> wf_5_Block_fixup_and_squash_commits
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_17_Ask_for_feedback_on_PRs["Ask for feedback on PRs (1 jobs)"]
      direction TB
      wf_17_Ask_for_feedback_on_PRs(["Trigger: Ask for feedback on PRs"]):::atlasWorkflow
      job_17_pr_feedback["pr-feedback"]:::atlasJob
      wf_17_Ask_for_feedback_on_PRs --> job_17_pr_feedback
    end
    pipeline_root --> wf_17_Ask_for_feedback_on_PRs
    subgraph sg_wf_20_Update_workflows["Update workflows (1 jobs)"]
      direction TB
      wf_20_Update_workflows(["Trigger: Update workflows"]):::atlasWorkflow
      job_20_dispatch["dispatch"]:::atlasJob
      wf_20_Update_workflows --> job_20_dispatch
    end
    pipeline_root --> wf_20_Update_workflows
    subgraph sg_wf_21_Update_nextcloud_ocp["Update nextcloud/ocp (1 jobs)"]
      direction TB
      wf_21_Update_nextcloud_ocp(["Trigger: Update nextcloud/ocp"]):::atlasWorkflow
      job_21_update_nextcloud_ocp["update-nextcloud-ocp"]:::atlasJob
      wf_21_Update_nextcloud_ocp --> job_21_update_nextcloud_ocp
    end
    pipeline_root --> wf_21_Update_nextcloud_ocp
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_3_Compile_Command["Compile Command (2 jobs)"]
      direction TB
      wf_3_Compile_Command(["Trigger: Compile Command"]):::atlasWorkflow
      job_3_init["init"]:::atlasJob
      wf_3_Compile_Command --> job_3_init
    end
    pipeline_root --> wf_3_Compile_Command
  end
  wf_more["+12 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
