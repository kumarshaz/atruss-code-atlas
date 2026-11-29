---
title: Architecture — bitwarden/passwordless-client-js
description: Arc42 and Pipeline report for bitwarden/passwordless-client-js
---

# Repository Architecture Analysis: bitwarden/passwordless-client-js

## Metadata
- **SHA**: `0c113a61c6b4d03fcc70ea694213425e2185fd71`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.14
- **avg_cyclomatic_complexity**: 2.04
- **component_count**: 6
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 52.57
- **file_complexities**: 14 entry(ies)
- **files_analyzed**: 14
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Express / Node API
- **import_edges**: 38 entry(ies)
- **loc**: 1016
- **max_cognitive_complexity**: 7
- **max_cyclomatic_complexity**: 6
- **sloc**: 762
- **test_file_count**: 1

# Architecture: bitwarden/passwordless-client-js

## Context
- **Repository**: `bitwarden/passwordless-client-js`
- **SHA**: `0c113a61c6b4d03fcc70ea694213425e2185fd71`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Express / Node API

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — bitwarden/passwordless-client-js
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    passwordless_client_js_simple_example["passwordless-client-js-simple-example : MODULE"]:::atlasJob
    _passwordlessdev_passwordless_client["@passwordlessdev/passwordless-client : MODULE"]:::atlasJob
    POST_users_register["POST_users_register : API_ROUTE"]:::atlasJob
    POST_users_login["POST_users_login : API_ROUTE"]:::atlasJob
    UserRepository["UserRepository : DATA_ACCESS_LAYER"]:::atlasJob
    Client["Client : SERVICE"]:::atlasJob
    repo_root(["bitwarden/passwordless-client-js"]):::atlasRoot
    repo_root --> Client
    repo_root --> _passwordlessdev_passwordless_client
    repo_root --> passwordless_client_js_simple_example
    POST_users_login --> UserRepository
    POST_users_register --> UserRepository
    linkStyle 3 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
    linkStyle 4 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details
- **passwordless-client-js-simple-example** (`examples/simple-example/package.json`): MODULE
- **@passwordlessdev/passwordless-client** (`package.json`): MODULE
- **POST_users_register** (`examples/simple-example/src/index.ts`): API_ROUTE (deps: UserRepository)
- **POST_users_login** (`examples/simple-example/src/index.ts`): API_ROUTE (deps: UserRepository)
- **UserRepository** (`examples/simple-example/src/repositories/UserRepository.ts`): DATA_ACCESS_LAYER
- **Client** (`src/passwordless.ts`): SERVICE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (61.26/100)
- **Technical Debt Score**: 38.74
- **Estimated Remediation Effort**: 103.20h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.04, max_cc=6, duplication=52.57%, dead_code=0 |
| Dependency Health | `A` | 97.42 | 0.15 | dependencies=504, outdated=0, vulnerable=26, has_lockfile=True |
| Maintainability | `D` | 65.00 | 0.15 | avg_cognitive=1.14, max_cognitive=7, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `C` | 76.00 | 0.15 | workflows=1, operational_antipatterns=4, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=67, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (POST_users_login -> UserRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (POST_users_register -> UserRepository)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (52.57) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 504 | **Vulnerabilities**: 67 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2qvq-rjwj-gvw9`** `handlebars` `4.7.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2w6w-674q-4c4q`** `handlebars` `4.7.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3mfm-83xf-c92r`** `handlebars` `4.7.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `10.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-442j-39wm-28r2`** `handlebars` `4.7.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.28.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-58qx-3vcg-4xpx`** `ws` `8.18.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5c6j-r48x-rmvq`** `serialize-javascript` `6.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5j98-mcp5-4vw2`** `glob` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.27.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7h2j-956f-4vf2`** `@isaacs/brace-expansion` `5.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `10.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7rx3-28cr-v5wh`** `handlebars` `4.7.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8r5x-fm3f-whwj`** `handlebars` `4.7.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-96hv-2xvq-fx4p`** `ws` `8.18.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9cx6-37pm-9jff`** `handlebars` `4.7.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2c7-rcm5-vvqj`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2c7-rcm5-vvqj`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2c7-rcm5-vvqj`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2c7-rcm5-vvqj`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@eslint/js` `9.35.0` (npm, `package-lock.json`)
- `@eslint/js` `9.35.0` (npm, `package.json`)
- `@passwordlessdev/passwordless-nodejs` `1.0.1` (npm, `examples/simple-example/package.json`)
- `@rollup/plugin-terser` `0.4.4` (npm, `package-lock.json`)
- `@rollup/plugin-terser` `0.4.4` (npm, `package.json`)
- `@rollup/plugin-typescript` `12.1.4` (npm, `package-lock.json`)
- `@rollup/plugin-typescript` `12.1.4` (npm, `package.json`)
- `@types/body-parser` `1.19.2` (npm, `examples/simple-example/package.json`)
- `@types/dotenv` `8.2.0` (npm, `examples/simple-example/package.json`)
- `@types/express` `4.17.17` (npm, `examples/simple-example/package.json`)
- `@types/jest` `29.5.14` (npm, `package-lock.json`)
- `@types/jest` `29.5.14` (npm, `package.json`)
- `@types/node` `16.18.38` (npm, `examples/simple-example/package.json`)
- `@types/uuid` `9.0.2` (npm, `examples/simple-example/package.json`)
- `body-parser` `1.20.2` (npm, `examples/simple-example/package.json`)
- `concurrently` `8.2.0` (npm, `examples/simple-example/package.json`)
- `dotenv` `16.3.1` (npm, `examples/simple-example/package.json`)
- `eslint` `9.35.0` (npm, `package-lock.json`)
- `eslint` `9.35.0` (npm, `package.json`)
- `eslint-config-prettier` `10.1.8` (npm, `package-lock.json`)
- `eslint-config-prettier` `10.1.8` (npm, `package.json`)
- `express` `4.18.2` (npm, `examples/simple-example/package.json`)
- `jest` `29.7.0` (npm, `package-lock.json`)
- `jest` `29.7.0` (npm, `package.json`)
- `jest-environment-jsdom` `29.7.0` (npm, `package-lock.json`)
- `jest-environment-jsdom` `29.7.0` (npm, `package.json`)
- `nodemon` `3.0.1` (npm, `examples/simple-example/package.json`)
- `prettier` `3.6.2` (npm, `package-lock.json`)
- `prettier` `3.6.2` (npm, `package.json`)
- `prettier-plugin-organize-imports` `4.2.0` (npm, `package-lock.json`)
- ... (+474 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — bitwarden/passwordless-client-js
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph Main_0["Main"]
    direction TB
    0_format["format"]:::atlasJob
    0_deploy["deploy"]:::atlasJob
    0_format --> 0_deploy
  end
```
