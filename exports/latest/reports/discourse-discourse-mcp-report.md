---
title: Architecture — discourse/discourse-mcp
description: Arc42 and Pipeline report for discourse/discourse-mcp
---

# Repository Architecture Analysis: discourse/discourse-mcp

## Metadata
- **SHA**: `a97c1736aac6f57df0418fcc723c6a200e69ea21`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.88
- **avg_cyclomatic_complexity**: 5.56
- **component_count**: 2
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 82.28
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 195
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: TypeScript
- **import_edges**: 100 entry(ies)
- **loc**: 19787
- **max_cognitive_complexity**: 126
- **max_cyclomatic_complexity**: 53
- **sloc**: 17624
- **test_file_count**: 27

# Architecture: discourse/discourse-mcp

## Context
- **Repository**: `discourse/discourse-mcp`
- **SHA**: `a97c1736aac6f57df0418fcc723c6a200e69ea21`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — discourse/discourse-mcp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _discourse_mcp["@discourse/mcp : MODULE"]:::atlasJob
    HttpClient["HttpClient : SERVICE"]:::atlasJob
```

## Component Details
- **@discourse/mcp** (`package.json`): MODULE
- **HttpClient** (`src/http/client.ts`): SERVICE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (53.61/100)
- **Technical Debt Score**: 46.39
- **Estimated Remediation Effort**: 80.05h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 39.76 | 0.20 | avg_cc=5.56, max_cc=53, duplication=82.28%, dead_code=0 |
| Dependency Health | `A` | 97.36 | 0.15 | dependencies=397, outdated=0, vulnerable=21, has_lockfile=True |
| Maintainability | `F` | 47.00 | 0.15 | avg_cognitive=4.88, max_cognitive=126, fitness_violations=3, oversized_files=2 |
| Pipeline Health | `A` | 90.00 | 0.15 | workflows=1, operational_antipatterns=4, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=34, secrets=1, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (82.28) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (126.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (53.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 397 | **Vulnerabilities**: 34 | **Secrets**: 1

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vr4-cq9g-pvrc`** `ip-address` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gg2-335m-rxc6`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-46wx-v44x-9hh2`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4h7h-rv7c-7m2v`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4m76-xfj5-7975`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.15.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5r4p-p66f-jhc7`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `5.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6pq8-jhm2-2vcw`** `qs` `6.15.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-crvj-82cr-hjcx`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fchq-xxfc-3c5m`** `hono` `4.13.16` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fchq-xxfc-3c5m`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g6gw-c38x-mqfc`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gqvv-2mrq-wpjv`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h3mg-xc3c-68pw`** `ip-address` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h7mg-cq63-vhpq`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hxh3-vqpv-xpqv`** `hono` `4.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j6r3-76f7-8jcv`** `ip-address` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jpvv-r467-5p4w`** `@hono/node-server` `1.19.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q2hr-2g5m-vwhr`** `brace-expansion` `1.1.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q2hr-2g5m-vwhr`** `brace-expansion` `5.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qhr7-859c-m2p7`** `brace-expansion` `1.1.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qhr7-859c-m2p7`** `brace-expansion` `5.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rmxm-3fg6-px4f`** `@hono/node-server` `1.19.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rpw4-54j3-4h4q`** `ip-address` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rxp7-6hxx-x8q5`** `ip-address` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-x5fp-wj9c-mxmx`** `qs` `6.15.3` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `src/test/webhooks.test.ts:45` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `@eslint/js` `9.39.5` (npm, `package-lock.json`)
- `@eslint/js` `9.39.5` (npm, `package.json`)
- `@eslint/js` `9.39.5` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/sdk` `1.32.2` (npm, `package-lock.json`)
- `@modelcontextprotocol/sdk` `1.32.2` (npm, `package.json`)
- `@modelcontextprotocol/sdk` `1.32.2` (npm, `pnpm-lock.yaml`)
- `@types/node` `20.19.43` (npm, `package-lock.json`)
- `@types/node` `20.19.43` (npm, `package.json`)
- `@types/node` `20.19.43` (npm, `pnpm-lock.yaml`)
- `eslint` `9.39.5` (npm, `package-lock.json`)
- `eslint` `9.39.5` (npm, `package.json`)
- `eslint` `9.39.5` (npm, `pnpm-lock.yaml`)
- `typescript` `5.9.3` (npm, `package-lock.json`)
- `typescript` `5.9.3` (npm, `package.json`)
- `typescript` `5.9.3` (npm, `pnpm-lock.yaml`)
- `typescript-eslint` `8.67.0` (npm, `package.json`)
- `typescript-eslint` `8.67.0` (npm, `pnpm-lock.yaml`)
- `typescript-eslint` `8.72.1` (npm, `package-lock.json`)
- `zod` `4.6.7` (npm, `package-lock.json`)
- `zod` `4.6.7` (npm, `package.json`)
- `zod` `4.6.7` (npm, `pnpm-lock.yaml`)
- `@eslint-community/eslint-utils` `4.10.1` (npm, `package-lock.json`)
- `@eslint-community/eslint-utils` `4.10.1` (npm, `pnpm-lock.yaml`)
- `@eslint-community/regexpp` `4.12.2` (npm, `package-lock.json`)
- `@eslint-community/regexpp` `4.12.2` (npm, `pnpm-lock.yaml`)
- `@eslint/config-array` `0.21.2` (npm, `package-lock.json`)
- `@eslint/config-array` `0.21.2` (npm, `pnpm-lock.yaml`)
- `@eslint/config-helpers` `0.4.2` (npm, `package-lock.json`)
- `@eslint/config-helpers` `0.4.2` (npm, `pnpm-lock.yaml`)
- `@eslint/core` `0.17.0` (npm, `package-lock.json`)
- ... (+367 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_58de27db_f8ca_458a_b7e0_1d5f3bcf51dd["58de27db-f8ca-458a-b7e0-1d5f3bcf51dd"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_npm_compatibility["ci.yml#npm-compatibility"]:::atlasJob
        job_ci_yml_pnpm["ci.yml#pnpm"]:::atlasJob
        job_ci_yml_publish["ci.yml#publish"]:::atlasJob
    end
    mod_58de27db_f8ca_458a_b7e0_1d5f3bcf51dd -->|BUILT_BY| job_ci_yml_npm_compatibility
    mod_58de27db_f8ca_458a_b7e0_1d5f3bcf51dd -->|BUILT_BY| job_ci_yml_pnpm
    mod_58de27db_f8ca_458a_b7e0_1d5f3bcf51dd -->|DEPLOYED_BY| job_ci_yml_publish
```

- `58de27db-f8ca-458a-b7e0-1d5f3bcf51dd` (code_module) --[BUILT_BY]--> `ci.yml#npm-compatibility` (ci_job)
- `58de27db-f8ca-458a-b7e0-1d5f3bcf51dd` (code_module) --[BUILT_BY]--> `ci.yml#pnpm` (ci_job)
- `58de27db-f8ca-458a-b7e0-1d5f3bcf51dd` (code_module) --[DEPLOYED_BY]--> `ci.yml#publish` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — discourse/discourse-mcp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph CI_0["CI"]
    direction TB
    0_pnpm["pnpm"]:::atlasJob
    0_npm_compatibility["npm-compatibility"]:::atlasJob
    0_publish["publish"]:::atlasJob
    0_pnpm --> 0_publish
    0_npm_compatibility --> 0_publish
  end
```
