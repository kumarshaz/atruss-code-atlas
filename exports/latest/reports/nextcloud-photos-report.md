---
title: Architecture — nextcloud/photos
description: Arc42 and Pipeline report for nextcloud/photos
---

# Repository Architecture Analysis: nextcloud/photos

## Metadata
- **SHA**: `4cc2c37f65d375de346877e972ab3ad2caf7b262`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 12.63
- **avg_cyclomatic_complexity**: 4.1
- **component_count**: 1
- **dead_code_count**: 721
- **dead_code_symbols**: 28 entry(ies)
- **duplication_pct**: 83.88
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 511
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 31658
- **max_cognitive_complexity**: 49778
- **max_cyclomatic_complexity**: 1363
- **sloc**: 24175
- **test_file_count**: 154

# Architecture: nextcloud/photos

## Context
- **Repository**: `nextcloud/photos`
- **SHA**: `4cc2c37f65d375de346877e972ab3ad2caf7b262`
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

- **Overall Grade**: `F` (35.59/100)
- **Technical Debt Score**: 64.41
- **Estimated Remediation Effort**: 308.63h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 25.60 | 0.20 | avg_cc=4.10, max_cc=1363, duplication=83.88%, dead_code=721 |
| Dependency Health | `A` | 99.04 | 0.15 | dependencies=1409, outdated=0, vulnerable=27, has_lockfile=True |
| Maintainability | `F` | 34.11 | 0.15 | avg_cognitive=12.63, max_cognitive=49778, fitness_violations=3, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=26, operational_antipatterns=49, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=54, secrets=0, pipeline_security_findings=5 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (83.88) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (49778.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (1363.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1409 | **Vulnerabilities**: 54 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25mm-r35j-6hgm`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3924-r96c-gp9w`** `minimatch` `11.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3924-r96c-gp9w`** `minimatch` `11.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3924-r96c-gp9w`** `minimatch` `11.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `11.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3wwj-8j6r-q339`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4pf9-5fpx-xmr6`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jpm-p5cq-9q44`** `terser` `5.51.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6wwr-g865-f46r`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-72fp-85cc-g945`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7c32-79xj-j3jp`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7cfw-w2rf-f3jc`** `fast-xml-parser` `5.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9239-v992-p74f`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-98v3-7xjr-fg83`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9hmx-4f52-v64x`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `11.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f23m-r3pf-42rh`** `lodash` `4.17.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ffhw-4r4q-5cwv`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gvrf-jx37-rjv5`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqgx-p3r3-2cfg`** `tar` `7.5.22` (fixed: `none`, UNREACHABLE_DORMANT)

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
- ... (+1379 more dependencies)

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
    subgraph sg_wf_5_Lint_eslint["Lint eslint (3 jobs)"]
      direction TB
      wf_5_Lint_eslint(["Trigger: Lint eslint"]):::atlasWorkflow
      job_5_changes["changes"]:::atlasJob
      job_5_lint["lint"]:::atlasJob
      job_5_summary["summary"]:::atlasJob
      wf_5_Lint_eslint --> job_5_changes
      job_5_changes --> job_5_lint
      job_5_changes --> job_5_summary
      job_5_lint --> job_5_summary
    end
    pipeline_root --> wf_5_Lint_eslint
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
    subgraph sg_wf_18_Playwright_Tests["Playwright Tests (4 jobs)"]
      direction TB
      wf_18_Playwright_Tests(["Trigger: Playwright Tests"]):::atlasWorkflow
      job_18_playwright_setup["playwright-setup"]:::atlasJob
      job_18_playwright_tests["playwright-tests"]:::atlasJob
      job_18_merge_reports["merge-reports"]:::atlasJob
      wf_18_Playwright_Tests --> job_18_playwright_setup
      job_18_playwright_setup --> job_18_playwright_tests
      job_18_playwright_tests --> job_18_merge_reports
    end
    pipeline_root --> wf_18_Playwright_Tests
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (6 workflows · 6 jobs)"]
    direction TB
    subgraph sg_wf_1_Block_merges_during_freezes["Block merges during freezes (1 jobs)"]
      direction TB
      wf_1_Block_merges_during_freezes(["Trigger: Block merges during freezes"]):::atlasWorkflow
      job_1_block_merges_during_freeze["block-merges-during-freeze"]:::atlasJob
      wf_1_Block_merges_during_freezes --> job_1_block_merges_during_freeze
    end
    pipeline_root --> wf_1_Block_merges_during_freezes
    subgraph sg_wf_3_Auto_approve_Dependabot_PRs["Auto approve Dependabot PRs (1 jobs)"]
      direction TB
      wf_3_Auto_approve_Dependabot_PRs(["Trigger: Auto approve Dependabot PRs"]):::atlasWorkflow
      job_3_auto_approve_merge["auto-approve-merge"]:::atlasJob
      wf_3_Auto_approve_Dependabot_PRs --> job_3_auto_approve_merge
    end
    pipeline_root --> wf_3_Auto_approve_Dependabot_PRs
    subgraph sg_wf_4_Block_fixup_and_squash_commits["Block fixup and squash commits (1 jobs)"]
      direction TB
      wf_4_Block_fixup_and_squash_commits(["Trigger: Block fixup and squash commits"]):::atlasWorkflow
      job_4_commit_message_check["commit-message-check"]:::atlasJob
      wf_4_Block_fixup_and_squash_commits --> job_4_commit_message_check
    end
    pipeline_root --> wf_4_Block_fixup_and_squash_commits
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_19_Ask_for_feedback_on_PRs["Ask for feedback on PRs (1 jobs)"]
      direction TB
      wf_19_Ask_for_feedback_on_PRs(["Trigger: Ask for feedback on PRs"]):::atlasWorkflow
      job_19_pr_feedback["pr-feedback"]:::atlasJob
      wf_19_Ask_for_feedback_on_PRs --> job_19_pr_feedback
    end
    pipeline_root --> wf_19_Ask_for_feedback_on_PRs
    wf_21_Apply_rector_changes["Apply rector changes (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_21_Apply_rector_changes
    wf_24_Update_nextcloud_ocp["Update nextcloud/ocp (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_24_Update_nextcloud_ocp
  end
  wf_more["+16 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
