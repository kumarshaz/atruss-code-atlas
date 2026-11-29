---
title: Architecture — jeffrafter/example-github-action-typescript
description: Arc42 and Pipeline report for jeffrafter/example-github-action-typescript
---

# Repository Architecture Analysis: jeffrafter/example-github-action-typescript

## Metadata
- **SHA**: `38ce4b9ac773d08c7a0254864b0b500b32c7c534`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.8
- **avg_cyclomatic_complexity**: 2.8
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 43.74
- **file_complexities**: 5 entry(ies)
- **files_analyzed**: 5
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: TypeScript
- **import_edges**: 17 entry(ies)
- **loc**: 179
- **max_cognitive_complexity**: 6
- **max_cyclomatic_complexity**: 7
- **sloc**: 148
- **test_file_count**: 2

# Architecture: jeffrafter/example-github-action-typescript

## Context
- **Repository**: `jeffrafter/example-github-action-typescript`
- **SHA**: `38ce4b9ac773d08c7a0254864b0b500b32c7c534`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — jeffrafter/example-github-action-typescript
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    faf7da41_f02e_403d_b05a_50ddbe823741["faf7da41-f02e-403d-b05a-50ddbe823741 : MODULE"]:::atlasJob
```

## Component Details
- **faf7da41-f02e-403d-b05a-50ddbe823741** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (66.04/100)
- **Technical Debt Score**: 33.96
- **Estimated Remediation Effort**: 174.74h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.80, max_cc=7, duplication=43.74%, dead_code=0 |
| Dependency Health | `A` | 94.24 | 0.15 | dependencies=651, outdated=0, vulnerable=75, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=1.80, max_cognitive=6, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `B` | 82.00 | 0.15 | workflows=2, operational_antipatterns=4, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=150, secrets=0, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (43.74) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 651 | **Vulnerabilities**: 150 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `4.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.13.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.13.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `4.17.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2cf5-4w76-r9qv`** `handlebars` `4.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2qvq-rjwj-gvw9`** `handlebars` `4.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2w6w-674q-4c4q`** `handlebars` `4.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `4.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35jh-r3h4-6jhm`** `lodash` `4.17.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3cqr-58rm-57f8`** `handlebars` `4.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `5.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jfq-g458-7qm9`** `tar` `4.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3mfm-83xf-c92r`** `handlebars` `4.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `6.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-43f8-2h32-f4cj`** `hosted-git-info` `2.8.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-442j-39wm-28r2`** `handlebars` `4.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.5.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q6p-r6v2-jvc5`** `get-func-name` `2.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.13.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.13.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52f5-9888-hmc6`** `tmp` `0.0.33` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5955-9wpr-37jh`** `tar` `4.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5fw9-fq32-wv5p`** `node-notifier` `5.4.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.13.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.13.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-62gr-4qp9-h98f`** `handlebars` `4.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67hx-6x53-jw92`** `@babel/traverse` `7.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6c8f-qphg-qjgp`** `kind-of` `6.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6chw-6frg-f759`** `acorn` `5.7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6chw-6frg-f759`** `acorn` `6.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6chw-6frg-f759`** `acorn` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@actions/core` `1.1.0` (npm, `package-lock.json`)
- `@actions/core` `1.1.0` (npm, `package.json`)
- `@actions/github` `1.1.0` (npm, `package-lock.json`)
- `@actions/github` `1.1.0` (npm, `package.json`)
- `@types/jest` `24.0.18` (npm, `package-lock.json`)
- `@types/jest` `24.0.18` (npm, `package.json`)
- `@types/js-yaml` `3.12.1` (npm, `package-lock.json`)
- `@types/js-yaml` `3.12.1` (npm, `package.json`)
- `@types/nock` `11.1.0` (npm, `package-lock.json`)
- `@types/nock` `11.1.0` (npm, `package.json`)
- `@types/node` `12.7.5` (npm, `package-lock.json`)
- `@types/node` `12.7.5` (npm, `package.json`)
- `@typescript-eslint/eslint-plugin` `2.2.0` (npm, `package-lock.json`)
- `@typescript-eslint/eslint-plugin` `2.2.0` (npm, `package.json`)
- `@typescript-eslint/parser` `2.2.0` (npm, `package-lock.json`)
- `@typescript-eslint/parser` `2.2.0` (npm, `package.json`)
- `eslint` `6.3.0` (npm, `package-lock.json`)
- `eslint` `6.3.0` (npm, `package.json`)
- `eslint-config-prettier` `6.3.0` (npm, `package-lock.json`)
- `eslint-config-prettier` `6.3.0` (npm, `package.json`)
- `eslint-plugin-prettier` `3.1.0` (npm, `package-lock.json`)
- `eslint-plugin-prettier` `3.1.0` (npm, `package.json`)
- `jest` `24.9.0` (npm, `package-lock.json`)
- `jest` `24.9.0` (npm, `package.json`)
- `js-yaml` `3.13.1` (npm, `package-lock.json`)
- `js-yaml` `3.13.1` (npm, `package.json`)
- `nock` `11.3.4` (npm, `package-lock.json`)
- `nock` `11.3.4` (npm, `package.json`)
- `prettier` `1.18.2` (npm, `package-lock.json`)
- `prettier` `1.18.2` (npm, `package.json`)
- ... (+621 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_faf7da41_f02e_403d_b05a_50ddbe823741["faf7da41-f02e-403d-b05a-50ddbe823741"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_debug_workflow_yml_build["debug-workflow.yml#build"]:::atlasJob
        job_thanks_workflow_yml_build["thanks-workflow.yml#build"]:::atlasJob
    end
    mod_faf7da41_f02e_403d_b05a_50ddbe823741 -->|BUILT_BY| job_debug_workflow_yml_build
    mod_faf7da41_f02e_403d_b05a_50ddbe823741 -->|BUILT_BY| job_thanks_workflow_yml_build
```

- `faf7da41-f02e-403d-b05a-50ddbe823741` (code_module) --[BUILT_BY]--> `debug-workflow.yml#build` (ci_job)
- `faf7da41-f02e-403d-b05a-50ddbe823741` (code_module) --[BUILT_BY]--> `thanks-workflow.yml#build` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — jeffrafter/example-github-action-typescript
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["jeffrafter/example-github-action-typescript"]):::atlasRoot
  subgraph Debug_workflow_0["Debug workflow"]
    direction TB
    0_build["build"]:::atlasJob
  end
  pipeline_root --> 0_build
  subgraph Thanks_workflow_1["Thanks workflow"]
    direction TB
    1_build["build"]:::atlasJob
  end
  pipeline_root --> 1_build
```
