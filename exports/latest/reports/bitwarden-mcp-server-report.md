---
title: Architecture — bitwarden/mcp-server
description: Arc42 and Pipeline report for bitwarden/mcp-server
---

# Repository Architecture Analysis: bitwarden/mcp-server

## Metadata
- **SHA**: `8ff3b8336fc9227c166e45d231daca3cc52bba90`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.99
- **avg_cyclomatic_complexity**: 5.66
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 90.89
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 35
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: TypeScript
- **import_edges**: 100 entry(ies)
- **loc**: 15120
- **max_cognitive_complexity**: 148
- **max_cyclomatic_complexity**: 148
- **sloc**: 12365
- **test_file_count**: 15

# Architecture: bitwarden/mcp-server

## Context
- **Repository**: `bitwarden/mcp-server`
- **SHA**: `8ff3b8336fc9227c166e45d231daca3cc52bba90`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — bitwarden/mcp-server
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _bitwarden_mcp_server["@bitwarden/mcp-server : MODULE"]:::atlasJob
```

## Component Details
- **@bitwarden/mcp-server** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (38.56/100)
- **Technical Debt Score**: 61.44
- **Estimated Remediation Effort**: 181.04h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 39.36 | 0.20 | avg_cc=5.66, max_cc=148, duplication=90.89%, dead_code=0 |
| Dependency Health | `A` | 97.58 | 0.15 | dependencies=724, outdated=0, vulnerable=35, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=4.99, max_cognitive=148, fitness_violations=3, oversized_files=6 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=7, operational_antipatterns=12, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=114, secrets=0, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (90.89) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (148.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (148.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 724 | **Vulnerabilities**: 114 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22jq-vg5j-6vgg`** `ip-address` `10.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.15.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `8.11.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vr4-cq9g-pvrc`** `ip-address` `10.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gg2-335m-rxc6`** `hono` `4.13.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/server` `2.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-46wx-v44x-9hh2`** `hono` `4.13.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4h7h-rv7c-7m2v`** `hono` `4.13.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4m76-xfj5-7975`** `hono` `4.13.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.15.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4qv8-2p9j-2685`** `undici` `8.11.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-5xrc-9h26`** `undici` `8.11.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4xrf-jv44-h6hh`** `ip-address` `10.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-55wc-3pg8-jfw6`** `undici` `8.11.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `8.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5jgf-p345-68v8`** `fast-uri` `3.1.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.15.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5r4p-p66f-jhc7`** `hono` `4.13.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `8.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `5.0.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `5.0.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `5.0.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `2.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6pq8-jhm2-2vcw`** `qs` `6.15.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6prh-2h8m-c8cw`** `@modelcontextprotocol/client` `2.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6qxp-vccf-f47h`** `@modelcontextprotocol/client` `2.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.28.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7p8r-x3mc-p8w7`** `fast-uri` `3.1.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8r5x-fm3f-whwj`** `handlebars` `4.7.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9fm3-97px-rjf6`** `undici` `8.11.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9jrq-w75r-8gcw`** `vite` `8.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@eslint/js` `10.0.1` (npm, `package-lock.json`)
- `@eslint/js` `10.0.1` (npm, `package.json`)
- `@jest/globals` `30.4.1` (npm, `package-lock.json`)
- `@jest/globals` `30.4.1` (npm, `package.json`)
- `@modelcontextprotocol/inspector` `2.8.0` (npm, `package-lock.json`)
- `@modelcontextprotocol/inspector` `2.8.0` (npm, `package.json`)
- `@modelcontextprotocol/sdk` `1.32.0` (npm, `package-lock.json`)
- `@modelcontextprotocol/sdk` `1.32.0` (npm, `package.json`)
- `@types/jest` `30.0.0` (npm, `package-lock.json`)
- `@types/jest` `30.0.0` (npm, `package.json`)
- `@types/node` `24.13.2` (npm, `package-lock.json`)
- `@types/node` `24.13.2` (npm, `package.json`)
- `eslint` `10.6.0` (npm, `package-lock.json`)
- `eslint` `10.6.0` (npm, `package.json`)
- `globals` `17.7.0` (npm, `package-lock.json`)
- `globals` `17.7.0` (npm, `package.json`)
- `husky` `9.1.7` (npm, `package-lock.json`)
- `husky` `9.1.7` (npm, `package.json`)
- `jest` `30.4.2` (npm, `package-lock.json`)
- `jest` `30.4.2` (npm, `package.json`)
- `jest-junit` `17.0.0` (npm, `package-lock.json`)
- `jest-junit` `17.0.0` (npm, `package.json`)
- `lint-staged` `17.0.8` (npm, `package-lock.json`)
- `lint-staged` `17.0.8` (npm, `package.json`)
- `prettier` `3.9.4` (npm, `package-lock.json`)
- `prettier` `3.9.4` (npm, `package.json`)
- `shx` `0.4.0` (npm, `package-lock.json`)
- `shx` `0.4.0` (npm, `package.json`)
- `ts-jest` `29.4.11` (npm, `package-lock.json`)
- `ts-jest` `29.4.11` (npm, `package.json`)
- ... (+694 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028["8238b9af-ad48-4be2-9bb7-3b05ec3fb028"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_yml_build["build.yml#build"]:::atlasJob
        job_build_yml_publish["build.yml#publish"]:::atlasJob
        job_publish_npm_yml_publish["publish-npm.yml#publish"]:::atlasJob
        job_publish_yml_trigger["publish.yml#trigger"]:::atlasJob
        job_release_yml_trigger["release.yml#trigger"]:::atlasJob
        job_respond_yml_respond["respond.yml#respond"]:::atlasJob
        job_review_code_yml_review["review-code.yml#review"]:::atlasJob
        job_test_yml_testing["test.yml#testing"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_ghcr_publish["ghcr-publish"]:::atlasTarget
        env_mcp_server_publish["mcp-server-publish"]:::atlasTarget
        env_mcp_server_release["mcp-server-release"]:::atlasTarget
    end
    job_build_yml_publish -->|DEPLOYS_TO| env_ghcr_publish
    job_publish_yml_trigger -->|DEPLOYS_TO| env_mcp_server_publish
    job_release_yml_trigger -->|DEPLOYS_TO| env_mcp_server_release
    mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028 -->|BUILT_BY| job_build_yml_build
    mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028 -->|BUILT_BY| job_respond_yml_respond
    mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028 -->|BUILT_BY| job_review_code_yml_review
    mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028 -->|BUILT_BY| job_test_yml_testing
    mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028 -->|DEPLOYED_BY| job_build_yml_publish
    mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028 -->|DEPLOYED_BY| job_publish_npm_yml_publish
    mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028 -->|DEPLOYED_BY| job_publish_yml_trigger
    mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028 -->|DEPLOYED_BY| job_release_yml_trigger
    mod_8238b9af_ad48_4be2_9bb7_3b05ec3fb028 -->|PACKAGED_BY| art_Dockerfile
    art_Dockerfile -->|BUILT_BY| job_build_yml_build
    art_Dockerfile -->|BUILT_BY| job_build_yml_publish
    art_Dockerfile -->|DEPLOYED_BY| job_publish_npm_yml_publish
    art_Dockerfile -->|DEPLOYED_BY| job_publish_yml_trigger
    art_Dockerfile -->|DEPLOYED_BY| job_release_yml_trigger
```

- `build.yml#publish` (ci_job) --[DEPLOYS_TO]--> `ghcr-publish` (environment)
- `publish.yml#trigger` (ci_job) --[DEPLOYS_TO]--> `mcp-server-publish` (environment)
- `release.yml#trigger` (ci_job) --[DEPLOYS_TO]--> `mcp-server-release` (environment)
- `8238b9af-ad48-4be2-9bb7-3b05ec3fb028` (code_module) --[BUILT_BY]--> `build.yml#build` (ci_job)
- `8238b9af-ad48-4be2-9bb7-3b05ec3fb028` (code_module) --[BUILT_BY]--> `respond.yml#respond` (ci_job)
- `8238b9af-ad48-4be2-9bb7-3b05ec3fb028` (code_module) --[BUILT_BY]--> `review-code.yml#review` (ci_job)
- `8238b9af-ad48-4be2-9bb7-3b05ec3fb028` (code_module) --[BUILT_BY]--> `test.yml#testing` (ci_job)
- `8238b9af-ad48-4be2-9bb7-3b05ec3fb028` (code_module) --[DEPLOYED_BY]--> `build.yml#publish` (ci_job)
- `8238b9af-ad48-4be2-9bb7-3b05ec3fb028` (code_module) --[DEPLOYED_BY]--> `publish-npm.yml#publish` (ci_job)
- `8238b9af-ad48-4be2-9bb7-3b05ec3fb028` (code_module) --[DEPLOYED_BY]--> `publish.yml#trigger` (ci_job)
- `8238b9af-ad48-4be2-9bb7-3b05ec3fb028` (code_module) --[DEPLOYED_BY]--> `release.yml#trigger` (ci_job)
- `8238b9af-ad48-4be2-9bb7-3b05ec3fb028` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `Dockerfile` (container) --[BUILT_BY]--> `build.yml#build` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `build.yml#publish` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `publish-npm.yml#publish` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `publish.yml#trigger` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `release.yml#trigger` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — bitwarden/mcp-server
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["bitwarden/mcp-server (7 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_1_Publish_NPM["Publish NPM (1 jobs)"]
      direction TB
      wf_1_Publish_NPM(["Trigger: Publish NPM"]):::atlasWorkflow
      job_1_publish["publish"]:::atlasJob
      wf_1_Publish_NPM --> job_1_publish
    end
    pipeline_root --> wf_1_Publish_NPM
    subgraph sg_wf_2_Publish["Publish (1 jobs)"]
      direction TB
      wf_2_Publish(["Trigger: Publish"]):::atlasWorkflow
      job_2_trigger["trigger"]:::atlasJob
      wf_2_Publish --> job_2_trigger
    end
    pipeline_root --> wf_2_Publish
    subgraph sg_wf_3_Release["Release (1 jobs)"]
      direction TB
      wf_3_Release(["Trigger: Release"]):::atlasWorkflow
      job_3_trigger["trigger"]:::atlasJob
      wf_3_Release --> job_3_trigger
    end
    pipeline_root --> wf_3_Release
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_4_Respond["Respond (1 jobs)"]
      direction TB
      wf_4_Respond(["Trigger: Respond"]):::atlasWorkflow
      job_4_respond["respond"]:::atlasJob
      wf_4_Respond --> job_4_respond
    end
    pipeline_root --> wf_4_Respond
    subgraph sg_wf_5_Code_Review["Code Review (1 jobs)"]
      direction TB
      wf_5_Code_Review(["Trigger: Code Review"]):::atlasWorkflow
      job_5_review["review"]:::atlasJob
      wf_5_Code_Review --> job_5_review
    end
    pipeline_root --> wf_5_Code_Review
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Build["Build (2 jobs)"]
      direction TB
      wf_0_Build(["Trigger: Build"]):::atlasWorkflow
      job_0_build["build"]:::atlasJob
      job_0_publish["publish"]:::atlasJob
      wf_0_Build --> job_0_build
      job_0_build --> job_0_publish
    end
    pipeline_root --> wf_0_Build
    subgraph sg_wf_6_Testing["Testing (1 jobs)"]
      direction TB
      wf_6_Testing(["Trigger: Testing"]):::atlasWorkflow
      job_6_testing["testing"]:::atlasJob
      wf_6_Testing --> job_6_testing
    end
    pipeline_root --> wf_6_Testing
  end
```
