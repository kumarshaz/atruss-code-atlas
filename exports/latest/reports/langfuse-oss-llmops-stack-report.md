---
title: Architecture — langfuse/oss-llmops-stack
description: Arc42 and Pipeline report for langfuse/oss-llmops-stack
---

# Repository Architecture Analysis: langfuse/oss-llmops-stack

## Metadata
- **SHA**: `5af05d234cb27565e3fd7a603fd945d2e4c7ec5a`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.0
- **avg_cyclomatic_complexity**: 2.78
- **component_count**: 4
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 22.66
- **file_complexities**: 8 entry(ies)
- **files_analyzed**: 10
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Next.js
- **import_edges**: 15 entry(ies)
- **loc**: 504
- **max_cognitive_complexity**: 9
- **max_cyclomatic_complexity**: 9
- **sloc**: 447

# Architecture: langfuse/oss-llmops-stack

## Context
- **Repository**: `langfuse/oss-llmops-stack`
- **SHA**: `5af05d234cb27565e3fd7a603fd945d2e4c7ec5a`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — langfuse/oss-llmops-stack
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    docker_compose["docker-compose : module"]:::atlasJob
    litellm_config["litellm-config : module"]:::atlasJob
    docs["docs : MODULE"]:::atlasJob
    App["App : UI_COMPONENT"]:::atlasJob
```

## Component Details
- **docker-compose** (`docker-compose/docker-compose.yml`): module
- **litellm-config** (`docker-compose/litellm-config.yaml`): module
- **docs** (`docs/package.json`): MODULE
- **App** (`docs/pages/_app.jsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (55.78/100)
- **Technical Debt Score**: 44.22
- **Estimated Remediation Effort**: 191.09h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.78, max_cc=9, duplication=22.66%, dead_code=0 |
| Dependency Health | `A` | 97.89 | 0.15 | dependencies=639, outdated=0, vulnerable=27, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=3.00, max_cognitive=9, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=174, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (22.66) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 639 | **Vulnerabilities**: 174 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-238p-pmpm-9mq7`** `katex` `0.16.21` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v8p-3f2j-5mp7`** `mermaid` `11.4.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2xp9-vwfh-vxw4`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2xp9-vwfh-vxw4`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-36qx-fr4f-26g5`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-36qx-fr4f-26g5`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-39q2-94rc-95cp`** `dompurify` `3.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.4.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g8h-86w9-wvmq`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g8h-86w9-wvmq`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3h52-269p-cp9r`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3h52-269p-cp9r`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3x4c-7xq6-9pq8`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3x4c-7xq6-9pq8`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4342-x723-ch2f`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4342-x723-ch2f`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4633-3j49-mh5q`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4633-3j49-mh5q`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `2.7.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4c39-4ccg-62r3`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4c39-4ccg-62r3`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4fh9-h7wg-q85m`** `mdast-util-to-hast` `13.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4jqv-mc3x-m676`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4jqv-mc3x-m676`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-55q2-fjhq-7xh7`** `dompurify` `3.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5j98-mcp5-4vw2`** `glob` `10.4.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6688-9rhm-gjv2`** `dompurify` `3.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67rr-84xm-4c7r`** `next` `15.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-67rr-84xm-4c7r`** `next` `15.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@tailwindcss/postcss` `4.0.6` (npm, `docs/package.json`)
- `@tailwindcss/postcss` `4.0.6` (npm, `docs/pnpm-lock.yaml`)
- `autoprefixer` `10.4.14` (npm, `docs/package.json`)
- `autoprefixer` `10.4.20` (npm, `docs/pnpm-lock.yaml`)
- `next` `15.1.2` (npm, `docs/package.json`)
- `next` `15.1.6` (npm, `docs/pnpm-lock.yaml`)
- `next-sitemap` `4.2.3` (npm, `docs/package.json`)
- `next-sitemap` `4.2.3` (npm, `docs/pnpm-lock.yaml`)
- `nextra` `3.0.15` (npm, `docs/package.json`)
- `nextra` `3.3.1` (npm, `docs/pnpm-lock.yaml`)
- `nextra-theme-docs` `3.0.15` (npm, `docs/package.json`)
- `nextra-theme-docs` `3.3.1` (npm, `docs/pnpm-lock.yaml`)
- `postcss` `8.4.24` (npm, `docs/package.json`)
- `postcss` `8.4.31` (npm, `docs/pnpm-lock.yaml`)
- `postcss` `8.5.2` (npm, `docs/pnpm-lock.yaml`)
- `posthog-js` `1.217.4` (npm, `docs/package.json`)
- `posthog-js` `1.217.4` (npm, `docs/pnpm-lock.yaml`)
- `react` `19.0.0` (npm, `docs/package.json`)
- `react` `19.0.0` (npm, `docs/pnpm-lock.yaml`)
- `react-dom` `19.0.0` (npm, `docs/package.json`)
- `react-dom` `19.0.0` (npm, `docs/pnpm-lock.yaml`)
- `tailwindcss` `3.3.2` (npm, `docs/package.json`)
- `tailwindcss` `3.4.17` (npm, `docs/pnpm-lock.yaml`)
- `tailwindcss` `4.0.6` (npm, `docs/pnpm-lock.yaml`)
- `xml2js` `0.6.2` (npm, `docs/package.json`)
- `xml2js` `0.6.2` (npm, `docs/pnpm-lock.yaml`)
- `@alloc/quick-lru` `5.2.0` (npm, `docs/pnpm-lock.yaml`)
- `@antfu/install-pkg` `1.0.0` (npm, `docs/pnpm-lock.yaml`)
- `@antfu/utils` `8.1.0` (npm, `docs/pnpm-lock.yaml`)
- `@braintree/sanitize-url` `7.1.1` (npm, `docs/pnpm-lock.yaml`)
- ... (+609 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_docker_compose["docker-compose"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_docker_compose_docker_compose_yml["docker-compose/docker-compose.yml"]:::atlasWorkflow
    end
    mod_docker_compose -->|PACKAGED_BY| art_docker_compose_docker_compose_yml
```

- `docker-compose` (code_module) --[PACKAGED_BY]--> `docker-compose/docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — langfuse/oss-llmops-stack
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
