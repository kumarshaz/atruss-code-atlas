---
title: Architecture — nextcloud/twofactor_totp
description: Arc42 and Pipeline report for nextcloud/twofactor_totp
---

# Repository Architecture Analysis: nextcloud/twofactor_totp

## Metadata
- **SHA**: `fe07dfa853c2ecbabbcd80f9b618aab14ec197ea`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 8.92
- **avg_cyclomatic_complexity**: 6.13
- **component_count**: 1
- **dead_code_count**: 142
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 85.7
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 112
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 2724
- **max_cognitive_complexity**: 812
- **max_cyclomatic_complexity**: 421
- **sloc**: 2304
- **test_file_count**: 23

# Architecture: nextcloud/twofactor_totp

## Context
- **Repository**: `nextcloud/twofactor_totp`
- **SHA**: `fe07dfa853c2ecbabbcd80f9b618aab14ec197ea`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/twofactor_totp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    twofactor_totp["twofactor_totp : MODULE"]:::atlasJob
```

## Component Details
- **twofactor_totp** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (35.73/100)
- **Technical Debt Score**: 64.27
- **Estimated Remediation Effort**: 113.21h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 17.48 | 0.20 | avg_cc=6.13, max_cc=421, duplication=85.70%, dead_code=142 |
| Dependency Health | `A` | 99.63 | 0.15 | dependencies=1339, outdated=0, vulnerable=10, has_lockfile=True |
| Maintainability | `F` | 45.24 | 0.15 | avg_cognitive=8.92, max_cognitive=812, fitness_violations=3, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=18, operational_antipatterns=38, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=15, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (85.7) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (812.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (421.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1339 | **Vulnerabilities**: 15 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-474x-hrwr-fgx4`** `fast-xml-parser` `4.5.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7cfw-w2rf-f3jc`** `fast-xml-parser` `4.5.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `7.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `13.0.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cf2h-pxjq-68xw`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqmv-qgp3-jx75`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `13.0.7` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `christian-riesen/base32` `1.6.1` (composer, `composer.json`)
- `rullzer/easytotp` `0.1.4` (composer, `composer.json`)
- `@chenfengyuan/vue-qrcode` `2.0.0` (npm, `package-lock.json`)
- `@chenfengyuan/vue-qrcode` `2.0.0` (npm, `package.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package.json`)
- `@nextcloud/babel-config` `1.3.0` (npm, `package-lock.json`)
- `@nextcloud/babel-config` `1.3.0` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package.json`)
- `@nextcloud/eslint-config` `8.4.2` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `8.4.2` (npm, `package.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package-lock.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package.json`)
- `@nextcloud/password-confirmation` `6.2.1` (npm, `package-lock.json`)
- `@nextcloud/password-confirmation` `6.2.1` (npm, `package.json`)
- `@nextcloud/router` `3.2.0` (npm, `package-lock.json`)
- `@nextcloud/router` `3.2.0` (npm, `package.json`)
- `@nextcloud/stylelint-config` `3.2.2` (npm, `package-lock.json`)
- `@nextcloud/stylelint-config` `3.2.2` (npm, `package.json`)
- `@nextcloud/webpack-vue-config` `7.1.0` (npm, `package-lock.json`)
- `@nextcloud/webpack-vue-config` `7.1.0` (npm, `package.json`)
- `@playwright/test` `1.65.1` (npm, `package-lock.json`)
- `@playwright/test` `1.65.1` (npm, `package.json`)
- `@vitejs/plugin-vue` `6.0.11` (npm, `package-lock.json`)
- `@vitejs/plugin-vue` `6.0.11` (npm, `package.json`)
- ... (+1309 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/twofactor_totp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/twofactor_totp (18 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (11 workflows · 23 jobs)"]
    direction TB
    subgraph sg_wf_3_Lint_eslint["Lint eslint (3 jobs)"]
      direction TB
      wf_3_Lint_eslint(["Trigger: Lint eslint"]):::atlasWorkflow
      job_3_changes["changes"]:::atlasJob
      job_3_lint["lint"]:::atlasJob
      job_3_summary["summary"]:::atlasJob
      wf_3_Lint_eslint --> job_3_changes
      job_3_changes --> job_3_lint
      job_3_changes --> job_3_summary
      job_3_lint --> job_3_summary
    end
    pipeline_root --> wf_3_Lint_eslint
    subgraph sg_wf_10_Build_Javascript["Build Javascript (3 jobs)"]
      direction TB
      wf_10_Build_Javascript(["Trigger: Build Javascript"]):::atlasWorkflow
      job_10_changes["changes"]:::atlasJob
      job_10_build["build"]:::atlasJob
      job_10_summary["summary"]:::atlasJob
      wf_10_Build_Javascript --> job_10_changes
      job_10_changes --> job_10_build
      job_10_changes --> job_10_summary
      job_10_build --> job_10_summary
    end
    pipeline_root --> wf_10_Build_Javascript
    subgraph sg_wf_11_Playwright_E2E_Tests["Playwright E2E Tests (5 jobs)"]
      direction TB
      wf_11_Playwright_E2E_Tests(["Trigger: Playwright E2E Tests"]):::atlasWorkflow
      job_11_changes["changes"]:::atlasJob
      job_11_node_version["node-version"]:::atlasJob
      job_11_matrix["matrix"]:::atlasJob
      wf_11_Playwright_E2E_Tests --> job_11_changes
      wf_11_Playwright_E2E_Tests --> job_11_node_version
      wf_11_Playwright_E2E_Tests --> job_11_matrix
    end
    pipeline_root --> wf_11_Playwright_E2E_Tests
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Block_merges_during_freezes["Block merges during freezes (1 jobs)"]
      direction TB
      wf_0_Block_merges_during_freezes(["Trigger: Block merges during freezes"]):::atlasWorkflow
      job_0_block_merges_during_freeze["block-merges-during-freeze"]:::atlasJob
      wf_0_Block_merges_during_freezes --> job_0_block_merges_during_freeze
    end
    pipeline_root --> wf_0_Block_merges_during_freezes
    subgraph sg_wf_2_Block_fixup_and_squash_commits["Block fixup and squash commits (1 jobs)"]
      direction TB
      wf_2_Block_fixup_and_squash_commits(["Trigger: Block fixup and squash commits"]):::atlasWorkflow
      job_2_commit_message_check["commit-message-check"]:::atlasJob
      wf_2_Block_fixup_and_squash_commits --> job_2_commit_message_check
    end
    pipeline_root --> wf_2_Block_fixup_and_squash_commits
    subgraph sg_wf_9_Npm_audit_fix_and_compile["Npm audit fix and compile (1 jobs)"]
      direction TB
      wf_9_Npm_audit_fix_and_compile(["Trigger: Npm audit fix and compile"]):::atlasWorkflow
      job_9_build["build"]:::atlasJob
      wf_9_Npm_audit_fix_and_compile --> job_9_build
    end
    pipeline_root --> wf_9_Npm_audit_fix_and_compile
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_12_Ask_for_feedback_on_PRs["Ask for feedback on PRs (1 jobs)"]
      direction TB
      wf_12_Ask_for_feedback_on_PRs(["Trigger: Ask for feedback on PRs"]):::atlasWorkflow
      job_12_pr_feedback["pr-feedback"]:::atlasJob
      wf_12_Ask_for_feedback_on_PRs --> job_12_pr_feedback
    end
    pipeline_root --> wf_12_Ask_for_feedback_on_PRs
    subgraph sg_wf_16_Update_workflows["Update workflows (1 jobs)"]
      direction TB
      wf_16_Update_workflows(["Trigger: Update workflows"]):::atlasWorkflow
      job_16_dispatch["dispatch"]:::atlasJob
      wf_16_Update_workflows --> job_16_dispatch
    end
    pipeline_root --> wf_16_Update_workflows
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Compile_Command["Compile Command (2 jobs)"]
      direction TB
      wf_1_Compile_Command(["Trigger: Compile Command"]):::atlasWorkflow
      job_1_init["init"]:::atlasJob
      job_1_process["process"]:::atlasJob
      wf_1_Compile_Command --> job_1_init
      job_1_init --> job_1_process
    end
    pipeline_root --> wf_1_Compile_Command
  end
  subgraph sg_grp_4_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    wf_14_Notify_release_relay_on_release["Notify release-relay on release (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_14_Notify_release_relay_on_release
  end
  wf_more["+8 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
