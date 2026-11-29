---
title: Architecture — triggerdotdev/schema-infer
description: Arc42 and Pipeline report for triggerdotdev/schema-infer
---

# Repository Architecture Analysis: triggerdotdev/schema-infer

## Metadata
- **SHA**: `c72139c01e139f2e5638134f89d36ed6cf1c55e2`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.88
- **avg_cyclomatic_complexity**: 2.41
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 72.57
- **file_complexities**: 7 entry(ies)
- **files_analyzed**: 7
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: TypeScript
- **import_edges**: 38 entry(ies)
- **loc**: 833
- **max_cognitive_complexity**: 15
- **max_cyclomatic_complexity**: 12
- **sloc**: 707
- **test_file_count**: 6

# Architecture: triggerdotdev/schema-infer

## Context
- **Repository**: `triggerdotdev/schema-infer`
- **SHA**: `c72139c01e139f2e5638134f89d36ed6cf1c55e2`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — triggerdotdev/schema-infer
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _jsonhero_schema_infer["@jsonhero/schema-infer : MODULE"]:::atlasJob
```

## Component Details
- **@jsonhero/schema-infer** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (66.30/100)
- **Technical Debt Score**: 33.70
- **Estimated Remediation Effort**: 104.44h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.41, max_cc=12, duplication=72.57%, dead_code=0 |
| Dependency Health | `A` | 96.00 | 0.15 | dependencies=475, outdated=0, vulnerable=38, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=1.88, max_cognitive=15, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `B` | 82.00 | 0.15 | workflows=2, operational_antipatterns=4, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=74, secrets=0, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (72.57) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 475 | **Vulnerabilities**: 74 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.8.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.8.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `7.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `7.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.16.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67hx-6x53-jw92`** `@babel/traverse` `7.16.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-72xf-g2v4-qvf3`** `tough-cookie` `4.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73rr-hh4g-fpgx`** `diff` `4.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.19.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-952p-6rrq-rcjv`** `micromatch` `4.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/helpers` `7.16.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-96hv-2xvq-fx4p`** `ws` `7.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9c47-m6qq-7p4h`** `json5` `2.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2c7-rcm5-vvqj`** `picomatch` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2qf-rxjj-qqgw`** `semver` `7.3.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2qf-rxjj-qqgw`** `semver` `7.3.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2qf-rxjj-qqgw`** `semver` `7.3.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2qf-rxjj-qqgw`** `semver` `7.3.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2qf-rxjj-qqgw`** `semver` `6.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2qf-rxjj-qqgw`** `semver` `7.3.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c83g-rgw3-j3cx`** `browserslist` `4.19.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f23m-r3pf-42rh`** `lodash.omit` `4.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@jsonhero/json-infer-types` `1.2.3` (npm, `package-lock.json`)
- `@jsonhero/json-infer-types` `1.2.x` (npm, `package.json`)
- `@jsonhero/json-schema-fns` `0.0.1` (npm, `package-lock.json`)
- `@jsonhero/json-schema-fns` `0.0.1` (npm, `package.json`)
- `@tsconfig/node16` `1.0.2` (npm, `package-lock.json`)
- `@tsconfig/node16` `1.0.2` (npm, `package.json`)
- `@types/jest` `27.0.2` (npm, `package.json`)
- `@types/jest` `27.0.3` (npm, `package-lock.json`)
- `@types/lodash.omit` `4.5.6` (npm, `package-lock.json`)
- `@types/lodash.omit` `4.5.6` (npm, `package.json`)
- `@types/node` `16.11.14` (npm, `package-lock.json`)
- `@types/node` `16.11.7` (npm, `package.json`)
- `@typescript-eslint/eslint-plugin` `5.8.1` (npm, `package-lock.json`)
- `@typescript-eslint/eslint-plugin` `5.8.1` (npm, `package.json`)
- `@typescript-eslint/parser` `5.8.1` (npm, `package-lock.json`)
- `@typescript-eslint/parser` `5.8.1` (npm, `package.json`)
- `ajv` `8.8.2` (npm, `package-lock.json`)
- `ajv` `8.8.2` (npm, `package.json`)
- `ajv-formats` `2.1.1` (npm, `package-lock.json`)
- `ajv-formats` `2.1.1` (npm, `package.json`)
- `eslint` `8.5.0` (npm, `package-lock.json`)
- `eslint` `8.5.0` (npm, `package.json`)
- `eslint-config-prettier` `8.3.0` (npm, `package-lock.json`)
- `eslint-config-prettier` `8.3.0` (npm, `package.json`)
- `eslint-plugin-prettier` `4.0.0` (npm, `package-lock.json`)
- `eslint-plugin-prettier` `4.0.0` (npm, `package.json`)
- `jest` `27.3.1` (npm, `package.json`)
- `jest` `27.4.5` (npm, `package-lock.json`)
- `jest-coverage-badges` `1.1.2` (npm, `package-lock.json`)
- `jest-coverage-badges` `1.1.2` (npm, `package.json`)
- ... (+445 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_d6b48422_b89a_44f2_b047_c0004735d2ac["d6b48422-b89a-44f2-b047-c0004735d2ac"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_release_yml_build["release.yml#build"]:::atlasJob
        job_test_yml_build["test.yml#build"]:::atlasJob
    end
    mod_d6b48422_b89a_44f2_b047_c0004735d2ac -->|BUILT_BY| job_release_yml_build
    mod_d6b48422_b89a_44f2_b047_c0004735d2ac -->|BUILT_BY| job_test_yml_build
```

- `d6b48422-b89a-44f2-b047-c0004735d2ac` (code_module) --[BUILT_BY]--> `release.yml#build` (ci_job)
- `d6b48422-b89a-44f2-b047-c0004735d2ac` (code_module) --[BUILT_BY]--> `test.yml#build` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — triggerdotdev/schema-infer
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["triggerdotdev/schema-infer"]):::atlasRoot
  subgraph Publish_Package_to_npmjs_0["Publish Package to npmjs"]
    direction TB
    0_build["build"]:::atlasJob
  end
  pipeline_root --> 0_build
  subgraph Tests_1["Tests"]
    direction TB
    1_build["build"]:::atlasJob
  end
  pipeline_root --> 1_build
```
