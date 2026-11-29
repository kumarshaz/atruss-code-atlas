---
title: Architecture — directus/vue-split-panel
description: Arc42 and Pipeline report for directus/vue-split-panel
---

# Repository Architecture Analysis: directus/vue-split-panel

## Metadata
- **SHA**: `8e8a7b1090f35ff529ae9f1a1ec0e34879634fb5`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.21
- **avg_cyclomatic_complexity**: 3.49
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 84.27
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 29
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 2410
- **max_cognitive_complexity**: 40
- **max_cyclomatic_complexity**: 24
- **sloc**: 1826
- **test_file_count**: 11

# Architecture: directus/vue-split-panel

## Context
- **Repository**: `directus/vue-split-panel`
- **SHA**: `8e8a7b1090f35ff529ae9f1a1ec0e34879634fb5`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — directus/vue-split-panel
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _directus_vue_split_panel["@directus/vue-split-panel : MODULE"]:::atlasJob
```

## Component Details
- **@directus/vue-split-panel** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (53.57/100)
- **Technical Debt Score**: 46.43
- **Estimated Remediation Effort**: 308.96h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 59.54 | 0.20 | avg_cc=3.49, max_cc=24, duplication=84.27%, dead_code=0 |
| Dependency Health | `A` | 97.77 | 0.15 | dependencies=1634, outdated=0, vulnerable=73, has_lockfile=True |
| Maintainability | `F` | 57.00 | 0.15 | avg_cognitive=4.21, max_cognitive=40, fitness_violations=3, oversized_files=0 |
| Pipeline Health | `F` | 53.00 | 0.15 | workflows=4, operational_antipatterns=7, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=259, secrets=0, pipeline_security_findings=7 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (84.27) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (40.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (24.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1634 | **Vulnerabilities**: 259 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jq-vg5j-6vgg`** `ip-address` `10.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `7.5.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-279x-mwfv-vcqv`** `@nuxt/devtools` `3.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `2.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m8v-j782-fhvr`** `socket.io-parser` `4.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2p49-hgcm-8545`** `svgo` `4.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vgq-wchc-25w7`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vr4-cq9g-pvrc`** `ip-address` `10.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `13.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gg2-335m-rxc6`** `hono` `4.12.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `5.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4487-j8r4-4g2f`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4642-5mcj-2rqw`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/sdk` `1.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-46wx-v44x-9hh2`** `hono` `4.12.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48hr-524c-v5w3`** `nuxt` `4.3.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-48hr-524c-v5w3`** `nuxt` `4.3.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4c8g-83qw-93j6`** `fast-uri` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4h7h-rv7c-7m2v`** `hono` `4.12.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4m76-xfj5-7975`** `hono` `4.12.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q55-j62x-fr9h`** `devalue` `5.8.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4vpr-x523-8j87`** `svgo` `4.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4xrf-jv44-h6hh`** `ip-address` `10.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-525v-9gp9-w22h`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-534h-c3cw-v3h9`** `nuxt` `4.3.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-534h-c3cw-v3h9`** `nuxt` `4.3.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-54fx-42gc-7vw4`** `hono` `4.12.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `launch-editor` `2.13.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `8.0.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite-plus` `0.1.23` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@iconify-json/lucide` `1.2.110` (npm, `package.json`)
- `@iconify-json/lucide` `1.2.110` (npm, `pnpm-lock.yaml`)
- `@iconify-json/simple-icons` `1.2.84` (npm, `package.json`)
- `@iconify-json/simple-icons` `1.2.84` (npm, `pnpm-lock.yaml`)
- `@iconify-json/vscode-icons` `1.2.52` (npm, `package.json`)
- `@iconify-json/vscode-icons` `1.2.52` (npm, `pnpm-lock.yaml`)
- `@nuxt/kit` `3.21.6` (npm, `pnpm-lock.yaml`)
- `@nuxt/kit` `4.3.0` (npm, `package.json`)
- `@nuxt/kit` `4.3.0` (npm, `pnpm-lock.yaml`)
- `@nuxt/kit` `4.4.6` (npm, `pnpm-lock.yaml`)
- `@nuxtjs/mdc` `0.20.0` (npm, `package.json`)
- `@nuxtjs/mdc` `0.20.0` (npm, `pnpm-lock.yaml`)
- `@nuxtjs/mdc` `0.22.0` (npm, `pnpm-lock.yaml`)
- `@tsdown/css` `0.22.0` (npm, `package.json`)
- `@tsdown/css` `0.22.0` (npm, `pnpm-lock.yaml`)
- `@types/node` `25.9.1` (npm, `package.json`)
- `@types/node` `25.9.1` (npm, `pnpm-lock.yaml`)
- `@vitejs/plugin-vue` `6.0.7` (npm, `package.json`)
- `@vitejs/plugin-vue` `6.0.7` (npm, `pnpm-lock.yaml`)
- `@vitest/coverage-v8` `4.1.7` (npm, `package.json`)
- `@vitest/coverage-v8` `4.1.7` (npm, `pnpm-lock.yaml`)
- `@vue/test-utils` `2.4.10` (npm, `package.json`)
- `@vue/test-utils` `2.4.10` (npm, `pnpm-lock.yaml`)
- `@vueuse/core` `10.11.1` (npm, `pnpm-lock.yaml`)
- `@vueuse/core` `14.3.0` (npm, `package.json`)
- `@vueuse/core` `14.3.0` (npm, `pnpm-lock.yaml`)
- `better-sqlite3` `12.6.2` (npm, `package.json`)
- `better-sqlite3` `12.6.2` (npm, `pnpm-lock.yaml`)
- `bumpp` `11.1.0` (npm, `package.json`)
- `bumpp` `11.1.0` (npm, `pnpm-lock.yaml`)
- ... (+1604 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_docs["docs"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_deploy_docs_yml_build["deploy-docs.yml#build"]:::atlasJob
        job_deploy_docs_yml_deploy["deploy-docs.yml#deploy"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_github_pages["github-pages"]:::atlasTarget
    end
    job_deploy_docs_yml_build -->|DEPLOYS_TO| env_github_pages
    job_deploy_docs_yml_deploy -->|DEPLOYS_TO| env_github_pages
    mod_docs -->|BUILT_BY| job_deploy_docs_yml_build
```

- `deploy-docs.yml#build` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `deploy-docs.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `docs` (code_module) --[BUILT_BY]--> `deploy-docs.yml#build` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — directus/vue-split-panel
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["directus/vue-split-panel (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_PR_Conventional_Commit_Validation["PR Conventional Commit Validation (1 jobs)"]
      direction TB
      wf_0_PR_Conventional_Commit_Validation(["Trigger: PR Conventional Commit Validation"]):::atlasWorkflow
      job_0_validate_pr_title["validate-pr-title"]:::atlasJob
      wf_0_PR_Conventional_Commit_Validation --> job_0_validate_pr_title
    end
    pipeline_root --> wf_0_PR_Conventional_Commit_Validation
    subgraph sg_wf_3_Unit_Test["Unit Test (1 jobs)"]
      direction TB
      wf_3_Unit_Test(["Trigger: Unit Test"]):::atlasWorkflow
      job_3_test["test"]:::atlasJob
      wf_3_Unit_Test --> job_3_test
    end
    pipeline_root --> wf_3_Unit_Test
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_1_Deploy_to_GitHub_Pages["Deploy to GitHub Pages (2 jobs)"]
      direction TB
      wf_1_Deploy_to_GitHub_Pages(["Trigger: Deploy to GitHub Pages"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      job_1_deploy["deploy"]:::atlasJob
      wf_1_Deploy_to_GitHub_Pages --> job_1_build
      job_1_build --> job_1_deploy
    end
    pipeline_root --> wf_1_Deploy_to_GitHub_Pages
    subgraph sg_wf_2_Release["Release (1 jobs)"]
      direction TB
      wf_2_Release(["Trigger: Release"]):::atlasWorkflow
      job_2_release["release"]:::atlasJob
      wf_2_Release --> job_2_release
    end
    pipeline_root --> wf_2_Release
  end
```
