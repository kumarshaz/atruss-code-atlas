---
title: Architecture — saleor/cli
description: Arc42 and Pipeline report for saleor/cli
---

# Repository Architecture Analysis: saleor/cli

## Metadata
- **SHA**: `a25dd27f5de94b756d532585eca993e189f1b0f6`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.52
- **avg_cyclomatic_complexity**: 2.13
- **component_count**: 2
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 74.94
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 115
- **fitness_passed**: False
- **fitness_violation_count**: 2
- **framework**: TypeScript
- **import_edges**: 100 entry(ies)
- **loc**: 11222
- **max_cognitive_complexity**: 29
- **max_cyclomatic_complexity**: 19
- **sloc**: 9540
- **test_file_count**: 20

# Architecture: saleor/cli

## Context
- **Repository**: `saleor/cli`
- **SHA**: `a25dd27f5de94b756d532585eca993e189f1b0f6`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — saleor/cli
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _saleor_cli["@saleor/cli : MODULE"]:::atlasJob
    ClientErrorCollection["ClientErrorCollection : UI_COMPONENT"]:::atlasJob
```

## Component Details
- **@saleor/cli** (`package.json`): MODULE
- **ClientErrorCollection** (`src/lib/util.ts`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (56.06/100)
- **Technical Debt Score**: 43.94
- **Estimated Remediation Effort**: 290.47h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `D` | 69.00 | 0.20 | avg_cc=2.13, max_cc=19, duplication=74.94%, dead_code=0 |
| Dependency Health | `A` | 97.22 | 0.15 | dependencies=1222, outdated=0, vulnerable=68, has_lockfile=True |
| Maintainability | `D` | 64.50 | 0.15 | avg_cognitive=1.52, max_cognitive=29, fitness_violations=2, oversized_files=2 |
| Pipeline Health | `F` | 50.00 | 0.15 | workflows=5, operational_antipatterns=7, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=243, secrets=0, pipeline_security_findings=6 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (74.94) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (29.0) exceeds policy threshold (25.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1222 | **Vulnerabilities**: 243 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22r3-9w55-cj54`** `pkg` `5.8.1` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-22r3-9w55-cj54`** `pkg` `5.8.1` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `4.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `13.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.2.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27p8-2357-5qqv`** `@xmldom/xmldom` `0.8.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `4.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `4.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2p57-rm9w-gvfp`** `ip` `1.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2p57-rm9w-gvfp`** `ip` `2.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v35-w6hq-6mfw`** `@xmldom/xmldom` `0.8.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `4.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `4.0.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2xp9-vwfh-vxw4`** `next` `13.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `6.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `4.4.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-36qx-fr4f-26g5`** `next` `13.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g8h-86w9-wvmq`** `next` `13.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3h52-269p-cp9r`** `next` `13.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `8.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `8.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `4.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@graphql-codegen/cli` `5.0.0` (npm, `package.json`)
- `@graphql-codegen/cli` `5.0.0` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/typescript-document-nodes` `4.0.1` (npm, `package.json`)
- `@graphql-codegen/typescript-document-nodes` `4.0.1` (npm, `pnpm-lock.yaml`)
- `@mobily/ts-belt` `3.13.1` (npm, `package.json`)
- `@mobily/ts-belt` `3.13.1` (npm, `pnpm-lock.yaml`)
- `@oclif/core` `1.26.2` (npm, `package.json`)
- `@oclif/core` `1.26.2` (npm, `pnpm-lock.yaml`)
- `@sentry/cli` `2.21.2` (npm, `package.json`)
- `@sentry/cli` `2.21.2` (npm, `pnpm-lock.yaml`)
- `@sentry/node` `7.77.0` (npm, `package.json`)
- `@sentry/node` `7.77.0` (npm, `pnpm-lock.yaml`)
- `@types/cli-progress` `3.11.5` (npm, `package.json`)
- `@types/cli-progress` `3.11.5` (npm, `pnpm-lock.yaml`)
- `@types/debug` `4.1.11` (npm, `package.json`)
- `@types/debug` `4.1.11` (npm, `pnpm-lock.yaml`)
- `@types/detect-port` `1.3.5` (npm, `package.json`)
- `@types/detect-port` `1.3.5` (npm, `pnpm-lock.yaml`)
- `@types/fs-extra` `11.0.4` (npm, `package.json`)
- `@types/fs-extra` `11.0.4` (npm, `pnpm-lock.yaml`)
- `@types/git-url-parse` `9.0.3` (npm, `package.json`)
- `@types/git-url-parse` `9.0.3` (npm, `pnpm-lock.yaml`)
- `@types/lodash.isempty` `4.4.9` (npm, `package.json`)
- `@types/lodash.isempty` `4.4.9` (npm, `pnpm-lock.yaml`)
- `@types/lodash.kebabcase` `4.1.9` (npm, `package.json`)
- `@types/lodash.kebabcase` `4.1.9` (npm, `pnpm-lock.yaml`)
- `@types/node` `20.9.0` (npm, `package.json`)
- `@types/node` `20.9.0` (npm, `pnpm-lock.yaml`)
- `@types/prompt` `1.1.8` (npm, `package.json`)
- `@types/prompt` `1.1.8` (npm, `pnpm-lock.yaml`)
- ... (+1192 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_bbd383c7_d7aa_4274_9bc8_6f5d6f0f6523["bbd383c7-d7aa-4274-9bc8-6f5d6f0f6523"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_clear_staging_cloud_yml_run_functional_tests["clear-staging-cloud.yml#run-functional-tests"]:::atlasJob
        job_pr_yml_build["pr.yml#build"]:::atlasJob
        job_pr_yml_lint["pr.yml#lint"]:::atlasJob
        job_pr_yml_test["pr.yml#test"]:::atlasJob
        job_prepare_release_yml_publish["prepare-release.yml#publish"]:::atlasJob
        job_release_yml_publish["release.yml#publish"]:::atlasJob
        job_tests_nightly_yml_run_functional_tests["tests-nightly.yml#run-functional-tests"]:::atlasJob
    end
    mod_bbd383c7_d7aa_4274_9bc8_6f5d6f0f6523 -->|BUILT_BY| job_clear_staging_cloud_yml_run_functional_tests
    mod_bbd383c7_d7aa_4274_9bc8_6f5d6f0f6523 -->|BUILT_BY| job_pr_yml_build
    mod_bbd383c7_d7aa_4274_9bc8_6f5d6f0f6523 -->|BUILT_BY| job_pr_yml_lint
    mod_bbd383c7_d7aa_4274_9bc8_6f5d6f0f6523 -->|BUILT_BY| job_pr_yml_test
    mod_bbd383c7_d7aa_4274_9bc8_6f5d6f0f6523 -->|BUILT_BY| job_tests_nightly_yml_run_functional_tests
    mod_bbd383c7_d7aa_4274_9bc8_6f5d6f0f6523 -->|DEPLOYED_BY| job_prepare_release_yml_publish
    mod_bbd383c7_d7aa_4274_9bc8_6f5d6f0f6523 -->|DEPLOYED_BY| job_release_yml_publish
```

- `bbd383c7-d7aa-4274-9bc8-6f5d6f0f6523` (code_module) --[BUILT_BY]--> `clear-staging-cloud.yml#run-functional-tests` (ci_job)
- `bbd383c7-d7aa-4274-9bc8-6f5d6f0f6523` (code_module) --[BUILT_BY]--> `pr.yml#build` (ci_job)
- `bbd383c7-d7aa-4274-9bc8-6f5d6f0f6523` (code_module) --[BUILT_BY]--> `pr.yml#lint` (ci_job)
- `bbd383c7-d7aa-4274-9bc8-6f5d6f0f6523` (code_module) --[BUILT_BY]--> `pr.yml#test` (ci_job)
- `bbd383c7-d7aa-4274-9bc8-6f5d6f0f6523` (code_module) --[BUILT_BY]--> `tests-nightly.yml#run-functional-tests` (ci_job)
- `bbd383c7-d7aa-4274-9bc8-6f5d6f0f6523` (code_module) --[DEPLOYED_BY]--> `prepare-release.yml#publish` (ci_job)
- `bbd383c7-d7aa-4274-9bc8-6f5d6f0f6523` (code_module) --[DEPLOYED_BY]--> `release.yml#publish` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — saleor/cli
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["saleor/cli (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Clear_staging_cloud_projects["Clear staging cloud projects (1 jobs)"]
      direction TB
      wf_0_Clear_staging_cloud_projects(["Trigger: Clear staging cloud projects"]):::atlasWorkflow
      job_0_run_functional_tests["run-functional-tests"]:::atlasJob
      wf_0_Clear_staging_cloud_projects --> job_0_run_functional_tests
    end
    pipeline_root --> wf_0_Clear_staging_cloud_projects
    subgraph sg_wf_2_Prepare_a_Release_on_GitHub["Prepare a Release on GitHub (1 jobs)"]
      direction TB
      wf_2_Prepare_a_Release_on_GitHub(["Trigger: Prepare a Release on GitHub"]):::atlasWorkflow
      job_2_publish["publish"]:::atlasJob
      wf_2_Prepare_a_Release_on_GitHub --> job_2_publish
    end
    pipeline_root --> wf_2_Prepare_a_Release_on_GitHub
    subgraph sg_wf_3_Release["Release (1 jobs)"]
      direction TB
      wf_3_Release(["Trigger: Release"]):::atlasWorkflow
      job_3_publish["publish"]:::atlasJob
      wf_3_Release --> job_3_publish
    end
    pipeline_root --> wf_3_Release
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (1 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_1_Test_PR["Test PR (3 jobs)"]
      direction TB
      wf_1_Test_PR(["Trigger: Test PR"]):::atlasWorkflow
      job_1_lint["lint"]:::atlasJob
      job_1_test["test"]:::atlasJob
      job_1_build["build"]:::atlasJob
      wf_1_Test_PR --> job_1_lint
      wf_1_Test_PR --> job_1_test
      wf_1_Test_PR --> job_1_build
    end
    pipeline_root --> wf_1_Test_PR
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_Execute_nightly_tests["Execute nightly tests (1 jobs)"]
      direction TB
      wf_4_Execute_nightly_tests(["Trigger: Execute nightly tests"]):::atlasWorkflow
      job_4_run_functional_tests["run-functional-tests"]:::atlasJob
      wf_4_Execute_nightly_tests --> job_4_run_functional_tests
    end
    pipeline_root --> wf_4_Execute_nightly_tests
  end
```
