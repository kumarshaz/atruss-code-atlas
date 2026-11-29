---
title: Architecture — zulip/zulip-js
description: Arc42 and Pipeline report for zulip/zulip-js
---

# Repository Architecture Analysis: zulip/zulip-js

## Metadata
- **SHA**: `3c6890e953edb6a36c672017741c4438a4a248ef`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.78
- **avg_cyclomatic_complexity**: 1.36
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 85.64
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 48
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Express / Node API
- **import_edges**: 100 entry(ies)
- **loc**: 2118
- **max_cognitive_complexity**: 20
- **max_cyclomatic_complexity**: 7
- **sloc**: 1834
- **test_file_count**: 14

# Architecture: zulip/zulip-js

## Context
- **Repository**: `zulip/zulip-js`
- **SHA**: `3c6890e953edb6a36c672017741c4438a4a248ef`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Express / Node API

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — zulip/zulip-js
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    zulip_js["zulip-js : MODULE"]:::atlasJob
```

## Component Details
- **zulip-js** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (67.93/100)
- **Technical Debt Score**: 32.07
- **Estimated Remediation Effort**: 78.15h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=1.36, max_cc=7, duplication=85.64%, dead_code=0 |
| Dependency Health | `A` | 97.84 | 0.15 | dependencies=487, outdated=0, vulnerable=21, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=0.78, max_cognitive=20, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `A` | 91.00 | 0.15 | workflows=1, operational_antipatterns=2, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=50, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (85.64) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 487 | **Vulnerabilities**: 50 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27v5-c462-wpq7`** `path-to-regexp` `8.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `7.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.25.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.25.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5c6j-r48x-rmvq`** `serialize-javascript` `6.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73rr-hh4g-fpgx`** `diff` `5.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73rr-hh4g-fpgx`** `diff` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.24.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/helpers` `7.25.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/runtime` `7.25.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/runtime` `7.25.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2c7-rcm5-vvqj`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c83g-rgw3-j3cx`** `browserslist` `4.24.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fjxv-7rqg-78g4`** `form-data` `2.5.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fv7c-fp4j-7gwp`** `@babel/plugin-transform-modules-systemjs` `7.25.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h67p-54hq-rp68`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hmw2-7cc7-3qxx`** `form-data` `2.5.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j3q9-mxjg-w52f`** `path-to-regexp` `8.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m5mm-p8h7-m29v`** `serialize-javascript` `6.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh29-5h37-fv8m`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh99-v99m-4gvg`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh99-v99m-4gvg`** `brace-expansion` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@babel/cli` `7.25.7` (npm, `package-lock.json`)
- `@babel/cli` `7.25.7` (npm, `package.json`)
- `@babel/core` `7.25.8` (npm, `package-lock.json`)
- `@babel/core` `7.25.8` (npm, `package.json`)
- `@babel/plugin-transform-runtime` `7.25.7` (npm, `package-lock.json`)
- `@babel/plugin-transform-runtime` `7.25.7` (npm, `package.json`)
- `@babel/preset-env` `7.25.8` (npm, `package-lock.json`)
- `@babel/preset-env` `7.25.8` (npm, `package.json`)
- `@babel/runtime` `7.25.7` (npm, `package-lock.json`)
- `@babel/runtime` `7.25.7` (npm, `package.json`)
- `chai` `4.5.0` (npm, `package-lock.json`)
- `chai` `4.5.0` (npm, `package.json`)
- `eslint` `8.57.1` (npm, `package-lock.json`)
- `eslint` `8.57.1` (npm, `package.json`)
- `eslint-config-airbnb` `19.0.4` (npm, `package-lock.json`)
- `eslint-config-airbnb` `19.0.4` (npm, `package.json`)
- `eslint-config-prettier` `9.1.0` (npm, `package-lock.json`)
- `eslint-config-prettier` `9.1.0` (npm, `package.json`)
- `eslint-plugin-import` `2.31.0` (npm, `package-lock.json`)
- `eslint-plugin-import` `2.31.0` (npm, `package.json`)
- `eslint-plugin-jsx-a11y` `6.10.0` (npm, `package-lock.json`)
- `eslint-plugin-jsx-a11y` `6.10.0` (npm, `package.json`)
- `ini` `5.0.0` (npm, `package-lock.json`)
- `ini` `5.0.0` (npm, `package.json`)
- `isomorphic-fetch` `3.0.0` (npm, `package-lock.json`)
- `isomorphic-fetch` `3.0.0` (npm, `package.json`)
- `isomorphic-form-data` `2.0.0` (npm, `package-lock.json`)
- `isomorphic-form-data` `2.0.0` (npm, `package.json`)
- `mocha` `10.7.3` (npm, `package-lock.json`)
- `mocha` `10.7.3` (npm, `package.json`)
- ... (+457 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_16112232_f5cc_41be_9cdd_bea18de9491f["16112232-f5cc-41be-9cdd-bea18de9491f"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_node_js_yml_build["node.js.yml#build"]:::atlasJob
    end
    mod_16112232_f5cc_41be_9cdd_bea18de9491f -->|BUILT_BY| job_node_js_yml_build
```

- `16112232-f5cc-41be-9cdd-bea18de9491f` (code_module) --[BUILT_BY]--> `node.js.yml#build` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — zulip/zulip-js
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph Node_js_CI_0["Node.js CI"]
    direction TB
    0_build["build"]:::atlasJob
  end
```
