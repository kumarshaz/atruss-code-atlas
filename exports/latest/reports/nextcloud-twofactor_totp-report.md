---
title: Architecture — nextcloud/twofactor_totp
description: Arc42 and Pipeline report for nextcloud/twofactor_totp
---

# Repository Architecture Analysis: nextcloud/twofactor_totp

## Metadata
- **SHA**: `ed7618e88ed3a5d24841bf591e1efe622d552848`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 9.05
- **avg_cyclomatic_complexity**: 6.2
- **component_count**: 1
- **dead_code_count**: 146
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 87.64
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 117
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 3157
- **max_cognitive_complexity**: 812
- **max_cyclomatic_complexity**: 421
- **sloc**: 2697
- **test_file_count**: 23

# Architecture: nextcloud/twofactor_totp

## Context
- **Repository**: `nextcloud/twofactor_totp`
- **SHA**: `ed7618e88ed3a5d24841bf591e1efe622d552848`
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

- **Overall Grade**: `F` (35.61/100)
- **Technical Debt Score**: 64.39
- **Estimated Remediation Effort**: 120.13h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 17.20 | 0.20 | avg_cc=6.20, max_cc=421, duplication=87.64%, dead_code=146 |
| Dependency Health | `A` | 99.59 | 0.15 | dependencies=1340, outdated=0, vulnerable=11, has_lockfile=True |
| Maintainability | `F` | 44.85 | 0.15 | avg_cognitive=9.05, max_cognitive=812, fitness_violations=3, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=19, operational_antipatterns=42, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=18, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (87.64) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (812.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (421.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1340 | **Vulnerabilities**: 18 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-474x-hrwr-fgx4`** `fast-xml-parser` `4.5.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7cfw-w2rf-f3jc`** `fast-xml-parser` `4.5.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `13.0.7` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `christian-riesen/base32` `2.0.1` (composer, `composer.json`)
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
- `@nextcloud/dialogs` `8.0.0` (npm, `package-lock.json`)
- `@nextcloud/dialogs` `8.0.0` (npm, `package.json`)
- `@nextcloud/eslint-config` `8.4.2` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `8.4.2` (npm, `package.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package.json`)
- `@nextcloud/l10n` `3.5.0` (npm, `package-lock.json`)
- `@nextcloud/l10n` `3.5.0` (npm, `package.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package-lock.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package.json`)
- `@nextcloud/password-confirmation` `6.2.1` (npm, `package-lock.json`)
- `@nextcloud/password-confirmation` `6.2.1` (npm, `package.json`)
- `@nextcloud/router` `3.2.0` (npm, `package-lock.json`)
- `@nextcloud/router` `3.2.0` (npm, `package.json`)
- `@nextcloud/stylelint-config` `3.2.2` (npm, `package-lock.json`)
- `@nextcloud/stylelint-config` `3.2.2` (npm, `package.json`)
- `@nextcloud/vue` `9.15.0` (npm, `package-lock.json`)
- `@nextcloud/vue` `9.15.0` (npm, `package.json`)
- ... (+1310 more dependencies)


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
  pipeline_root(["nextcloud/twofactor_totp (19 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (12 workflows · 24 jobs)"]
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
    subgraph sg_wf_12_Playwright_E2E_Tests["Playwright E2E Tests (5 jobs)"]
      direction TB
      wf_12_Playwright_E2E_Tests(["Trigger: Playwright E2E Tests"]):::atlasWorkflow
      job_12_changes["changes"]:::atlasJob
      job_12_node_version["node-version"]:::atlasJob
      job_12_matrix["matrix"]:::atlasJob
      wf_12_Playwright_E2E_Tests --> job_12_changes
      wf_12_Playwright_E2E_Tests --> job_12_node_version
      wf_12_Playwright_E2E_Tests --> job_12_matrix
    end
    pipeline_root --> wf_12_Playwright_E2E_Tests
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_0_Block_merges_during_freezes["Block merges during freezes (1 jobs)"]
      direction TB
      wf_0_Block_merges_during_freezes(["Trigger: Block merges during freezes"]):::atlasWorkflow
      job_0_block_merges_during_freeze["block-merges-during-freeze"]:::atlasJob
      wf_0_Block_merges_during_freezes --> job_0_block_merges_during_freeze
    end
    pipeline_root --> wf_0_Block_merges_during_freezes
    subgraph sg_wf_1_Block_migrations_on_stable_branches["Block migrations on stable branches (1 jobs)"]
      direction TB
      wf_1_Block_migrations_on_stable_branches(["Trigger: Block migrations on stable branches"]):::atlasWorkflow
      job_1_block_stable_migrations["block-stable-migrations"]:::atlasJob
      wf_1_Block_migrations_on_stable_branches --> job_1_block_stable_migrations
    end
    pipeline_root --> wf_1_Block_migrations_on_stable_branches
    subgraph sg_wf_3_Block_fixup_and_squash_commits["Block fixup and squash commits (1 jobs)"]
      direction TB
      wf_3_Block_fixup_and_squash_commits(["Trigger: Block fixup and squash commits"]):::atlasWorkflow
      job_3_commit_message_check["commit-message-check"]:::atlasJob
      wf_3_Block_fixup_and_squash_commits --> job_3_commit_message_check
    end
    pipeline_root --> wf_3_Block_fixup_and_squash_commits
  end
  subgraph sg_grp_2_Automation___Other["Automation & Other (1 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_2_Compile_Command["Compile Command (4 jobs)"]
      direction TB
      wf_2_Compile_Command(["Trigger: Compile Command"]):::atlasWorkflow
      job_2_init["init"]:::atlasJob
      wf_2_Compile_Command --> job_2_init
    end
    pipeline_root --> wf_2_Compile_Command
  end
  subgraph sg_grp_3_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    wf_15_Notify_release_relay_on_release["Notify release-relay on release (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_15_Notify_release_relay_on_release
  end
  subgraph sg_grp_4_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    wf_17_Update_workflows["Update workflows (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_17_Update_workflows
  end
  wf_more["+9 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
