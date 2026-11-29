---
title: Architecture — n8n-io/n8n-nodes-starter
description: Arc42 and Pipeline report for n8n-io/n8n-nodes-starter
---

# Repository Architecture Analysis: n8n-io/n8n-nodes-starter

## Metadata
- **SHA**: `633911090caa873a097c4d4fcf857a3d2b709829`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.39
- **avg_cyclomatic_complexity**: 2.0
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 80.62
- **file_complexities**: 18 entry(ies)
- **files_analyzed**: 18
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: TypeScript
- **import_edges**: 66 entry(ies)
- **loc**: 1096
- **max_cognitive_complexity**: 13
- **max_cyclomatic_complexity**: 6
- **sloc**: 975

# Architecture: n8n-io/n8n-nodes-starter

## Context
- **Repository**: `n8n-io/n8n-nodes-starter`
- **SHA**: `633911090caa873a097c4d4fcf857a3d2b709829`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — n8n-io/n8n-nodes-starter
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    n8n_nodes_starter["n8n-nodes-starter : MODULE"]:::atlasJob
```

## Component Details
- **n8n-nodes-starter** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (65.44/100)
- **Technical Debt Score**: 34.56
- **Estimated Remediation Effort**: 101.76h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.00, max_cc=6, duplication=80.62%, dead_code=0 |
| Dependency Health | `A` | 98.29 | 0.15 | dependencies=702, outdated=0, vulnerable=24, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=1.39, max_cognitive=13, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `C` | 74.00 | 0.15 | workflows=3, operational_antipatterns=3, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=71, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (80.62) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 702 | **Vulnerabilities**: 71 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2gqq-gqf2-x968`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2jfj-6hjv-fm6j`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35p6-xmwp-9g52`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `11.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `5.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xpg-4rpp-hhhm`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4cwx-7wf7-3272`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4qv8-2p9j-2685`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-5xrc-9h26`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-528h-pc64-c93x`** `stream-json` `1.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-55wc-3pg8-jfw6`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pm8-86m8-9m6r`** `basic-ftp` `5.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `5.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6pq8-jhm2-2vcw`** `qs` `6.16.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8436-99hf-9mmv`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8xcm-r25x-g524`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9fm3-97px-rjf6`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c475-qrg2-pj4r`** `basic-ftp` `5.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f72v-6w45-q472`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `5.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g8m3-5g58-fq7m`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hm92-r4w5-c3mj`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqr4-qq8f-hg3x`** `stream-json` `1.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jr45-8vmc-qm54`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jxxr-4gwj-5jf2`** `brace-expansion` `5.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m8rv-5g2x-5cg5`** `undici` `7.24.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh99-v99m-4gvg`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh99-v99m-4gvg`** `brace-expansion` `5.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh99-v99m-4gvg`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@n8n/node-cli` `*` (npm, `package.json`)
- `@n8n/node-cli` `0.58.7` (npm, `package-lock.json`)
- `eslint` `9.39.4` (npm, `package-lock.json`)
- `eslint` `9.39.4` (npm, `package.json`)
- `prettier` `3.8.3` (npm, `package-lock.json`)
- `prettier` `3.8.3` (npm, `package.json`)
- `release-it` `20.2.0` (npm, `package-lock.json`)
- `release-it` `20.2.0` (npm, `package.json`)
- `typescript` `5.9.3` (npm, `package-lock.json`)
- `typescript` `5.9.3` (npm, `package.json`)
- `@anthropic-ai/sdk` `0.27.3` (npm, `package-lock.json`)
- `@asteasolutions/zod-to-openapi` `7.3.4` (npm, `package-lock.json`)
- `@borewit/text-codec` `0.2.3` (npm, `package-lock.json`)
- `@browserbasehq/sdk` `2.29.0` (npm, `package-lock.json`)
- `@browserbasehq/stagehand` `1.14.0` (npm, `package-lock.json`)
- `@cfworker/json-schema` `4.1.6` (npm, `package-lock.json`)
- `@clack/core` `0.5.0` (npm, `package-lock.json`)
- `@clack/prompts` `0.11.0` (npm, `package-lock.json`)
- `@codemirror/autocomplete` `6.20.0` (npm, `package-lock.json`)
- `@codemirror/language` `6.13.1` (npm, `package-lock.json`)
- `@codemirror/state` `6.7.6` (npm, `package-lock.json`)
- `@codemirror/streamparser` `6.0.0` (npm, `package-lock.json`)
- `@codemirror/view` `6.43.15` (npm, `package-lock.json`)
- `@colors/colors` `1.6.0` (npm, `package-lock.json`)
- `@dabh/diagnostics` `2.0.9` (npm, `package-lock.json`)
- `@emnapi/core` `1.9.0` (npm, `package-lock.json`)
- `@emnapi/runtime` `1.9.0` (npm, `package-lock.json`)
- `@emnapi/wasi-threads` `1.2.0` (npm, `package-lock.json`)
- `@eslint-community/eslint-utils` `4.9.1` (npm, `package-lock.json`)
- `@eslint-community/regexpp` `4.12.2` (npm, `package-lock.json`)
- ... (+672 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_f0b38cae_1cd7_457b_a61e_e34e0b7cf36d["f0b38cae-1cd7-457b-a61e-e34e0b7cf36d"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_cla_check_yml_cla_check["ci-cla-check.yml#cla-check"]:::atlasJob
        job_ci_yml_build["ci.yml#build"]:::atlasJob
        job_publish_yml_publish["publish.yml#publish"]:::atlasJob
    end
    mod_f0b38cae_1cd7_457b_a61e_e34e0b7cf36d -->|BUILT_BY| job_ci_cla_check_yml_cla_check
    mod_f0b38cae_1cd7_457b_a61e_e34e0b7cf36d -->|BUILT_BY| job_ci_yml_build
    mod_f0b38cae_1cd7_457b_a61e_e34e0b7cf36d -->|DEPLOYED_BY| job_publish_yml_publish
```

- `f0b38cae-1cd7-457b-a61e-e34e0b7cf36d` (code_module) --[BUILT_BY]--> `ci-cla-check.yml#cla-check` (ci_job)
- `f0b38cae-1cd7-457b-a61e-e34e0b7cf36d` (code_module) --[BUILT_BY]--> `ci.yml#build` (ci_job)
- `f0b38cae-1cd7-457b-a61e-e34e0b7cf36d` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — n8n-io/n8n-nodes-starter
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["n8n-io/n8n-nodes-starter"]):::atlasRoot
  subgraph CI__CLA_Check_0["CI: CLA Check"]
    direction TB
    0_cla_check["cla-check"]:::atlasJob
  end
  pipeline_root --> 0_cla_check
  subgraph CI_1["CI"]
    direction TB
    1_build["build"]:::atlasJob
  end
  pipeline_root --> 1_build
  subgraph Publish_2["Publish"]
    direction TB
    2_publish["publish"]:::atlasJob
  end
  pipeline_root --> 2_publish
```
