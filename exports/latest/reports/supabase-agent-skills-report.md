---
title: Architecture — supabase/agent-skills
description: Arc42 and Pipeline report for supabase/agent-skills
---

# Repository Architecture Analysis: supabase/agent-skills

## Metadata
- **SHA**: `c9be0e931b7930f7d02126d04774d904c381e7d7`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.43
- **avg_cyclomatic_complexity**: 2.43
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 22.21
- **file_complexities**: 3 entry(ies)
- **files_analyzed**: 3
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Unknown
- **import_edges**: 22 entry(ies)
- **loc**: 262
- **max_cognitive_complexity**: 6
- **max_cyclomatic_complexity**: 7
- **sloc**: 221
- **test_file_count**: 1

# Architecture: supabase/agent-skills

## Context
- **Repository**: `supabase/agent-skills`
- **SHA**: `c9be0e931b7930f7d02126d04774d904c381e7d7`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — supabase/agent-skills
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    supabase_agent_skills["supabase-agent-skills : MODULE"]:::atlasJob
```

## Component Details
- **supabase-agent-skills** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (63.21/100)
- **Technical Debt Score**: 36.79
- **Estimated Remediation Effort**: 97.64h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.43, max_cc=7, duplication=22.21%, dead_code=0 |
| Dependency Health | `A` | 95.38 | 0.15 | dependencies=119, outdated=0, vulnerable=11, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=1.43, max_cognitive=6, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `D` | 62.00 | 0.15 | workflows=2, operational_antipatterns=5, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=73, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (22.21) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 119 | **Vulnerabilities**: 73 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3wwj-8j6r-q339`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3wwj-8j6r-q339`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4pf9-5fpx-xmr6`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4pf9-5fpx-xmr6`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.5.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7c32-79xj-j3jp`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7c32-79xj-j3jp`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `@vitest/mocker` `4.1.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `vitest` `4.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `vitest` `4.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8x88-c5mf-7j5w`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8x88-c5mf-7j5w`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9239-v992-p74f`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9239-v992-p74f`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9hmx-4f52-v64x`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9hmx-4f52-v64x`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9jrq-w75r-8gcw`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ffhw-4r4q-5cwv`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-ffhw-4r4q-5cwv`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fx2h-pf6j-xcff`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `8.5.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g7r4-m6w7-qqqr`** `esbuild` `0.27.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gvrf-jx37-rjv5`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-gvrf-jx37-rjv5`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-gvwx-54wh-qm9j`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-gvwx-54wh-qm9j`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-h67p-54hq-rp68`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqgx-p3r3-2cfg`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hqgx-p3r3-2cfg`** `tar` `7.5.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@types/node` `22.0.0` (npm, `package.json`)
- `@types/node` `22.19.17` (npm, `pnpm-lock.yaml`)
- `gray-matter` `4.0.3` (npm, `package.json`)
- `gray-matter` `4.0.3` (npm, `pnpm-lock.yaml`)
- `tar` `7.5.15` (npm, `package.json`)
- `tar` `7.5.15` (npm, `pnpm-lock.yaml`)
- `tsx` `4.21.0` (npm, `package.json`)
- `tsx` `4.21.0` (npm, `pnpm-lock.yaml`)
- `typescript` `6.0.0` (npm, `package.json`)
- `typescript` `6.0.3` (npm, `pnpm-lock.yaml`)
- `vitest` `4.1.4` (npm, `package.json`)
- `vitest` `4.1.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/aix-ppc64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/android-arm` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/android-arm64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/android-x64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/darwin-arm64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/darwin-x64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/freebsd-arm64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/freebsd-x64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/linux-arm` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/linux-arm64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/linux-ia32` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/linux-loong64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/linux-mips64el` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/linux-ppc64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/linux-riscv64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/linux-s390x` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/linux-x64` `0.27.4` (npm, `pnpm-lock.yaml`)
- `@esbuild/netbsd-arm64` `0.27.4` (npm, `pnpm-lock.yaml`)
- ... (+89 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_15cf0388_c155_49e4_93ce_0dbdb04381f4["15cf0388-c155-49e4-93ce-0dbdb04381f4"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_test["ci.yml#test"]:::atlasJob
        job_release_yml_release["release.yml#release"]:::atlasJob
    end
    mod_15cf0388_c155_49e4_93ce_0dbdb04381f4 -->|BUILT_BY| job_ci_yml_test
    mod_15cf0388_c155_49e4_93ce_0dbdb04381f4 -->|DEPLOYED_BY| job_release_yml_release
```

- `15cf0388-c155-49e4-93ce-0dbdb04381f4` (code_module) --[BUILT_BY]--> `ci.yml#test` (ci_job)
- `15cf0388-c155-49e4-93ce-0dbdb04381f4` (code_module) --[DEPLOYED_BY]--> `release.yml#release` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — supabase/agent-skills
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["supabase/agent-skills"]):::atlasRoot
  subgraph Skills_CI_0["Skills CI"]
    direction TB
    0_test["test"]:::atlasJob
  end
  pipeline_root --> 0_test
  subgraph Release_Please_1["Release Please"]
    direction TB
    1_release["release"]:::atlasJob
  end
  pipeline_root --> 1_release
```
