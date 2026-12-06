---
title: Architecture — nextcloud/unsplash
description: Arc42 and Pipeline report for nextcloud/unsplash
---

# Repository Architecture Analysis: nextcloud/unsplash

## Metadata
- **SHA**: `63e6a60f0305e66c2e1f7d0d0ffc025bc55ce8ca`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.67
- **avg_cyclomatic_complexity**: 1.33
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 84.85
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 67
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Unknown
- **import_edges**: 11 entry(ies)
- **loc**: 1903
- **max_cognitive_complexity**: 21
- **max_cyclomatic_complexity**: 8
- **sloc**: 1754
- **test_file_count**: 1

# Architecture: nextcloud/unsplash

## Context
- **Repository**: `nextcloud/unsplash`
- **SHA**: `63e6a60f0305e66c2e1f7d0d0ffc025bc55ce8ca`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/unsplash
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    unsplash["unsplash : MODULE"]:::atlasJob
```

## Component Details
- **unsplash** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (59.58/100)
- **Technical Debt Score**: 40.42
- **Estimated Remediation Effort**: 97.08h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=1.33, max_cc=8, duplication=84.85%, dead_code=0 |
| Dependency Health | `A` | 95.73 | 0.15 | dependencies=117, outdated=0, vulnerable=10, has_lockfile=True |
| Maintainability | `A` | 92.50 | 0.15 | avg_cognitive=0.67, max_cognitive=21, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `F` | 39.00 | 0.15 | workflows=3, operational_antipatterns=7, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=59, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (84.85) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 117 | **Vulnerabilities**: 59 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2pr8-phx7-x9h3`** `protobufjs` `7.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35jp-ww65-95wh`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3pq3-5fj3-cg6v`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h9-826w-cgv3`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-44g4-m2mj-wpvx`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4528-x5fx-h6hg`** `joi` `18.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-45c6-75p6-83cc`** `fast-xml-builder` `1.1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-474x-hrwr-fgx4`** `fast-xml-parser` `5.7.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4hqw-qxg8-jxx2`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5375-pq7m-f5r2`** `@grpc/grpc-js` `1.14.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-542g-h47m-68v8`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5wm8-gmm8-39j9`** `fast-xml-builder` `1.1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-654m-c8p4-x5fp`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-66ff-xgx4-vchm`** `protobufjs` `7.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-685m-2w69-288q`** `protobufjs` `7.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6h2x-m376-mqjq`** `joi` `18.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6w3j-5fw6-r9vr`** `joi` `18.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-75px-5xx7-5xc7`** `protobufjs` `7.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-777c-7fjr-54vf`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7cfw-w2rf-f3jc`** `fast-xml-parser` `5.7.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7q8q-rj6j-mhjq`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-898c-q2cr-xwhg`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8r9p-f939-6h3c`** `follow-redirects` `1.16.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-99f4-grh7-6pcq`** `@grpc/grpc-js` `1.14.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9fr6-4gfg-395g`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f38q-mgvj-vph7`** `protobufjs` `7.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f4gw-2p7v-4548`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f596-whhp-79r4`** `@grpc/grpc-js` `1.14.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fx83-v9x8-x52w`** `protobufjs` `7.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gcfj-64vw-6mp9`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gg4h-3hg2-grpc`** `joi` `18.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hcpx-6fm6-wx23`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hfxv-24rg-xrqf`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hmw2-7cc7-3qxx`** `form-data` `4.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j3f2-48v5-ccww`** `protobufjs` `7.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j5f8-grm9-p9fc`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j8rh-479h-cp32`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jggg-4jg4-v7c6`** `protobufjs` `7.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jqh4-m9w3-8hp9`** `axios` `1.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jvwf-75h9-cwgg`** `protobufjs` `7.5.5` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@nextcloud/e2e-test-server` `0.4.0` (npm, `package-lock.json`)
- `@nextcloud/e2e-test-server` `0.4.0` (npm, `package.json`)
- `@playwright/test` `1.52.0` (npm, `package.json`)
- `@playwright/test` `1.59.1` (npm, `package-lock.json`)
- `@balena/dockerignore` `1.0.2` (npm, `package-lock.json`)
- `@grpc/grpc-js` `1.14.3` (npm, `package-lock.json`)
- `@grpc/proto-loader` `0.7.15` (npm, `package-lock.json`)
- `@grpc/proto-loader` `0.8.0` (npm, `package-lock.json`)
- `@hapi/address` `5.1.1` (npm, `package-lock.json`)
- `@hapi/formula` `3.0.2` (npm, `package-lock.json`)
- `@hapi/hoek` `11.0.7` (npm, `package-lock.json`)
- `@hapi/pinpoint` `2.0.1` (npm, `package-lock.json`)
- `@hapi/tlds` `1.1.6` (npm, `package-lock.json`)
- `@hapi/topo` `6.0.2` (npm, `package-lock.json`)
- `@js-sdsl/ordered-map` `4.4.2` (npm, `package-lock.json`)
- `@nextcloud/paths` `2.4.0` (npm, `package-lock.json`)
- `@nodable/entities` `2.1.0` (npm, `package-lock.json`)
- `@protobufjs/aspromise` `1.1.2` (npm, `package-lock.json`)
- `@protobufjs/base64` `1.1.2` (npm, `package-lock.json`)
- `@protobufjs/codegen` `2.0.4` (npm, `package-lock.json`)
- `@protobufjs/eventemitter` `1.1.0` (npm, `package-lock.json`)
- `@protobufjs/fetch` `1.1.0` (npm, `package-lock.json`)
- `@protobufjs/float` `1.0.2` (npm, `package-lock.json`)
- `@protobufjs/inquire` `1.1.0` (npm, `package-lock.json`)
- `@protobufjs/path` `1.1.2` (npm, `package-lock.json`)
- `@protobufjs/pool` `1.1.0` (npm, `package-lock.json`)
- `@protobufjs/utf8` `1.1.0` (npm, `package-lock.json`)
- `@standard-schema/spec` `1.1.0` (npm, `package-lock.json`)
- `@types/node` `25.6.0` (npm, `package-lock.json`)
- `ansi-regex` `5.0.1` (npm, `package-lock.json`)
- ... (+87 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_4a096b3a_0c68_4c6c_ae14_120f8b2eeca7["4a096b3a-0c68-4c6c-ae14-120f8b2eeca7"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_appstore_build_publish_yml_build_and_publish["appstore-build-publish.yml#build_and_publish"]:::atlasJob
        job_playwright_yml_get_branches["playwright.yml#get-branches"]:::atlasJob
        job_playwright_yml_test["playwright.yml#test"]:::atlasJob
        job_release_relay_yml_notify["release-relay.yml#notify"]:::atlasJob
    end
    mod_4a096b3a_0c68_4c6c_ae14_120f8b2eeca7 -->|BUILT_BY| job_playwright_yml_get_branches
    mod_4a096b3a_0c68_4c6c_ae14_120f8b2eeca7 -->|BUILT_BY| job_playwright_yml_test
    mod_4a096b3a_0c68_4c6c_ae14_120f8b2eeca7 -->|DEPLOYED_BY| job_appstore_build_publish_yml_build_and_publish
    mod_4a096b3a_0c68_4c6c_ae14_120f8b2eeca7 -->|DEPLOYED_BY| job_release_relay_yml_notify
```

- `4a096b3a-0c68-4c6c-ae14-120f8b2eeca7` (code_module) --[BUILT_BY]--> `playwright.yml#get-branches` (ci_job)
- `4a096b3a-0c68-4c6c-ae14-120f8b2eeca7` (code_module) --[BUILT_BY]--> `playwright.yml#test` (ci_job)
- `4a096b3a-0c68-4c6c-ae14-120f8b2eeca7` (code_module) --[DEPLOYED_BY]--> `appstore-build-publish.yml#build_and_publish` (ci_job)
- `4a096b3a-0c68-4c6c-ae14-120f8b2eeca7` (code_module) --[DEPLOYED_BY]--> `release-relay.yml#notify` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/unsplash
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/unsplash"]):::atlasRoot
  subgraph Build_and_publish_app_release_0["Build and publish app release"]
    direction TB
    0_build_and_publish["build_and_publish"]:::atlasJob
  end
  pipeline_root --> 0_build_and_publish
  subgraph Playwright_Tests_1["Playwright Tests"]
    direction TB
    1_get_branches["get-branches"]:::atlasJob
    1_test["test"]:::atlasJob
    1_get_branches --> 1_test
  end
  pipeline_root --> 1_get_branches
  subgraph Notify_release_relay_on_release_2["Notify release-relay on release"]
    direction TB
    2_notify["notify"]:::atlasJob
  end
  pipeline_root --> 2_notify
```
