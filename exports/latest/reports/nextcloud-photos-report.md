---
title: Architecture — nextcloud/photos
description: Arc42 and Pipeline report for nextcloud/photos
---

# Repository Architecture Analysis: nextcloud/photos

## Metadata
- **SHA**: `9a71a6609da74bfd6ad9f80951728440279fe4c8`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 8.34
- **avg_cyclomatic_complexity**: 3.87
- **component_count**: 1
- **dead_code_count**: 1011
- **dead_code_symbols**: 28 entry(ies)
- **duplication_pct**: 85.19
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 533
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 35166
- **max_cognitive_complexity**: 52435
- **max_cyclomatic_complexity**: 1051
- **sloc**: 26902
- **test_file_count**: 173

# Architecture: nextcloud/photos

## Context
- **Repository**: `nextcloud/photos`
- **SHA**: `9a71a6609da74bfd6ad9f80951728440279fe4c8`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/photos
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    photos["photos : MODULE"]:::atlasJob
```

## Component Details
- **photos** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (36.90/100)
- **Technical Debt Score**: 63.10
- **Estimated Remediation Effort**: 367.56h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 26.52 | 0.20 | avg_cc=3.87, max_cc=1051, duplication=85.19%, dead_code=1011 |
| Dependency Health | `A` | 98.67 | 0.15 | dependencies=1394, outdated=0, vulnerable=37, has_lockfile=True |
| Maintainability | `F` | 41.98 | 0.15 | avg_cognitive=8.34, max_cognitive=52435, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=26, operational_antipatterns=49, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=39, secrets=0, pipeline_security_findings=5 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (85.19) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (52435.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (1051.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1394 | **Vulnerabilities**: 39 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3924-r96c-gp9w`** `minimatch` `11.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3924-r96c-gp9w`** `minimatch` `11.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `11.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `11.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f23m-r3pf-42rh`** `lodash` `4.17.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-p4f5-76q4-ffq7`** `vite` `7.3.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-p4f5-76q4-ffq7`** `vite` `7.3.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r5fr-rjxr-66jc`** `lodash` `4.17.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.5.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.5.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `6.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vvj3-c3rp-c85p`** `phpunit/phpunit` `11.5` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `hexogen/kdtree` `0.2.5` (composer, `composer.json`)
- `woltlab/webp-exif` `0.1.5` (composer, `composer.json`)
- `@essentials/request-timeout` `1.3.0` (npm, `package-lock.json`)
- `@essentials/request-timeout` `1.3.0` (npm, `package.json`)
- `@mdi/svg` `7.4.47` (npm, `package-lock.json`)
- `@mdi/svg` `7.4.47` (npm, `package.json`)
- `@nextcloud/auth` `2.1.0` (npm, `package.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.1.0` (npm, `package.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/babel-config` `1.3.0` (npm, `package-lock.json`)
- `@nextcloud/babel-config` `1.3.0` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package.json`)
- `@nextcloud/dialogs` `7.5.0` (npm, `package.json`)
- `@nextcloud/dialogs` `7.6.0` (npm, `package-lock.json`)
- `@nextcloud/e2e-test-server` `0.6.0` (npm, `package-lock.json`)
- `@nextcloud/e2e-test-server` `0.6.0` (npm, `package.json`)
- `@nextcloud/eslint-config` `9.0.1` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `9.0.1` (npm, `package.json`)
- `@nextcloud/event-bus` `3.1.0` (npm, `package.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package-lock.json`)
- `@nextcloud/files` `4.1.0-beta.2` (npm, `package.json`)
- `@nextcloud/files` `4.1.1` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package.json`)
- `@nextcloud/l10n` `3.4.1` (npm, `package-lock.json`)
- `@nextcloud/l10n` `3.4.1` (npm, `package.json`)
- `@nextcloud/logger` `3.0.2` (npm, `package.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package-lock.json`)
- ... (+1364 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_tests_playwright["tests/playwright"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_playwright_yml_merge_reports["playwright.yml#merge-reports"]:::atlasJob
    end
    mod_tests_playwright -->|BUILT_BY| job_playwright_yml_merge_reports
```

- `tests/playwright` (code_module) --[BUILT_BY]--> `playwright.yml#merge-reports` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/photos
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/photos (26 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (16 workflows · 35 jobs)"]
    direction TB
    subgraph sg_wf_6_Lint_eslint["Lint eslint (3 jobs)"]
      direction TB
      wf_6_Lint_eslint(["Trigger: Lint eslint"]):::atlasWorkflow
      job_6_changes["changes"]:::atlasJob
      job_6_lint["lint"]:::atlasJob
      job_6_summary["summary"]:::atlasJob
      wf_6_Lint_eslint --> job_6_changes
      job_6_changes --> job_6_lint
      job_6_changes --> job_6_summary
      job_6_lint --> job_6_summary
    end
    pipeline_root --> wf_6_Lint_eslint
    subgraph sg_wf_9_Lint_php["Lint php (3 jobs)"]
      direction TB
      wf_9_Lint_php(["Trigger: Lint php"]):::atlasWorkflow
      job_9_matrix["matrix"]:::atlasJob
      job_9_php_lint["php-lint"]:::atlasJob
      job_9_summary["summary"]:::atlasJob
      wf_9_Lint_php --> job_9_matrix
      job_9_matrix --> job_9_php_lint
      job_9_php_lint --> job_9_summary
    end
    pipeline_root --> wf_9_Lint_php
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
    subgraph sg_wf_19_Playwright_Tests["Playwright Tests (4 jobs)"]
      direction TB
      wf_19_Playwright_Tests(["Trigger: Playwright Tests"]):::atlasWorkflow
      job_19_playwright_setup["playwright-setup"]:::atlasJob
      job_19_playwright_tests["playwright-tests"]:::atlasJob
      job_19_merge_reports["merge-reports"]:::atlasJob
      wf_19_Playwright_Tests --> job_19_playwright_setup
      job_19_playwright_setup --> job_19_playwright_tests
      job_19_playwright_tests --> job_19_merge_reports
    end
    pipeline_root --> wf_19_Playwright_Tests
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
    subgraph sg_wf_21_Apply_rector_changes["Apply rector changes (1 jobs)"]
      direction TB
      wf_21_Apply_rector_changes(["Trigger: Apply rector changes"]):::atlasWorkflow
      job_21_build["build"]:::atlasJob
      wf_21_Apply_rector_changes --> job_21_build
    end
    pipeline_root --> wf_21_Apply_rector_changes
    wf_23_Update_workflows["Update workflows (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_23_Update_workflows
    wf_24_Update_nextcloud_ocp["Update nextcloud/ocp (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_24_Update_nextcloud_ocp
  end
  wf_more["+16 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
