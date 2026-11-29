---
title: Architecture — mattermost/mattermost-plugin-wrangler
description: Arc42 and Pipeline report for mattermost/mattermost-plugin-wrangler
---

# Repository Architecture Analysis: mattermost/mattermost-plugin-wrangler

## Metadata
- **SHA**: `a4417dc0fb5f426317305de12a4b7b0a51f310b2`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.88
- **avg_cyclomatic_complexity**: 1.74
- **component_count**: 3
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 72.0
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 58
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 3694
- **max_cognitive_complexity**: 11
- **max_cyclomatic_complexity**: 9
- **sloc**: 2626
- **test_file_count**: 20

# Architecture: mattermost/mattermost-plugin-wrangler

## Context
- **Repository**: `mattermost/mattermost-plugin-wrangler`
- **SHA**: `a4417dc0fb5f426317305de12a4b7b0a51f310b2`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-plugin-wrangler
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    mattermost_plugin_wrangler_e2e["mattermost-plugin-wrangler-e2e : MODULE"]:::atlasJob
    webapp["webapp : MODULE"]:::atlasJob
    Client["Client : SERVICE"]:::atlasJob
```

## Component Details
- **mattermost-plugin-wrangler-e2e** (`e2e/playwright/package.json`): MODULE
- **webapp** (`webapp/package.json`): MODULE
- **Client** (`webapp/src/client/client.ts`): SERVICE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (69.26/100)
- **Technical Debt Score**: 30.74
- **Estimated Remediation Effort**: 375.08h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=1.74, max_cc=9, duplication=72.00%, dead_code=0 |
| Dependency Health | `A` | 97.72 | 0.15 | dependencies=1076, outdated=0, vulnerable=49, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=0.88, max_cognitive=11, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `A` | 100.00 | 0.15 | workflows=3, operational_antipatterns=1, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=345, secrets=0, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (72.0) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1076 | **Vulnerabilities**: 345 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-259r-337f-4rfw`** `github.com/klauspost/compress` `1.18.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v3w-6g35-5f9v`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v4p-qf9q-27wj`** `google.golang.org/grpc` `1.76.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-32h7-7j94-8fc2`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3487-3j7c-7gwj`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34g8-9fpp-46ch`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3c9r-7f29-qp32`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g35-v53r-gpxc`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3rhr-jr63-hwq5`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3vmp-whvv-5v9v`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3x39-62h4-f8j6`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-44mv-jq72-gj49`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-45gg-vh54-h5m9`** `golang.org/x/crypto` `0.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-479m-364c-43vc`** `github.com/russellhaering/goxmldsig` `1.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4c8g-83qw-93j6`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4g87-9x45-cx2h`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4ghx-8jw8-p76q`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.30.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-57cc-2pf4-mhmx`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-58qx-3vcg-4xpx`** `ws` `8.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5cgq-3rg8-m6cv`** `golang.org/x/crypto` `0.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5cv4-jp36-h3mw`** `golang.org/x/net` `0.46.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5gmf-x7hg-97wf`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20251014075701-833e0125320d` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/mattermost/mattermost/server/public` `0.2.1` (golang, `go.mod`)
- `github.com/mholt/archiver/v3` `3.5.1` (golang, `go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/spf13/pflag` `1.0.10` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.11.1` (golang, `go.mod`)
- `@babel/core` `7.26.0` (npm, `webapp/package-lock.json`)
- `@babel/core` `7.26.0` (npm, `webapp/package.json`)
- `@babel/eslint-parser` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/eslint-parser` `7.25.9` (npm, `webapp/package.json`)
- `@babel/plugin-syntax-dynamic-import` `7.8.3` (npm, `webapp/package-lock.json`)
- `@babel/plugin-syntax-dynamic-import` `7.8.3` (npm, `webapp/package.json`)
- `@babel/plugin-transform-class-properties` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/plugin-transform-class-properties` `7.25.9` (npm, `webapp/package.json`)
- `@babel/plugin-transform-object-rest-spread` `7.25.9` (npm, `webapp/package-lock.json`)
- `@babel/plugin-transform-object-rest-spread` `7.25.9` (npm, `webapp/package.json`)
- `@babel/preset-env` `7.26.0` (npm, `webapp/package-lock.json`)
- `@babel/preset-env` `7.26.0` (npm, `webapp/package.json`)
- `@babel/preset-react` `7.26.3` (npm, `webapp/package-lock.json`)
- `@babel/preset-react` `7.26.3` (npm, `webapp/package.json`)
- `@babel/preset-typescript` `7.26.0` (npm, `webapp/package-lock.json`)
- `@babel/preset-typescript` `7.26.0` (npm, `webapp/package.json`)
- `@babel/runtime` `7.28.4` (npm, `webapp/package-lock.json`)
- `@babel/runtime` `7.28.4` (npm, `webapp/package.json`)
- `@fortawesome/fontawesome-svg-core` `6.6.0` (npm, `webapp/package-lock.json`)
- `@fortawesome/fontawesome-svg-core` `6.6.0` (npm, `webapp/package.json`)
- `@fortawesome/free-regular-svg-icons` `6.6.0` (npm, `webapp/package-lock.json`)
- `@fortawesome/free-regular-svg-icons` `6.6.0` (npm, `webapp/package.json`)
- `@fortawesome/free-solid-svg-icons` `6.6.0` (npm, `webapp/package-lock.json`)
- `@fortawesome/free-solid-svg-icons` `6.6.0` (npm, `webapp/package.json`)
- `@fortawesome/react-fontawesome` `0.2.2` (npm, `webapp/package-lock.json`)
- ... (+1046 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__cursor[".cursor"]:::atlasCategory
        mod_e2e_playwright["e2e/playwright"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__cursor_Dockerfile[".cursor/Dockerfile"]:::atlasWorkflow
        art_e2e_playwright_docker_compose_yml["e2e/playwright/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_e2e_yml_playwright["e2e.yml#playwright"]:::atlasJob
    end
    mod__cursor -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_playwright -->|BUILT_BY| job_e2e_yml_playwright
    mod_e2e_playwright -->|PACKAGED_BY| art_e2e_playwright_docker_compose_yml
    art_e2e_playwright_docker_compose_yml -->|BUILT_BY| job_e2e_yml_playwright
```

- `.cursor` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e/playwright` (code_module) --[BUILT_BY]--> `e2e.yml#playwright` (ci_job)
- `e2e/playwright` (code_module) --[PACKAGED_BY]--> `e2e/playwright/docker-compose.yml` (container)
- `e2e/playwright/docker-compose.yml` (container) --[BUILT_BY]--> `e2e.yml#playwright` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-plugin-wrangler
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost-plugin-wrangler"]):::atlasRoot
  subgraph ci_0["ci"]
    direction TB
    0_plugin_ci["plugin-ci"]:::atlasJob
    0_dist["dist"]:::atlasJob
  end
  pipeline_root --> 0_plugin_ci
  subgraph CodeQL_1["CodeQL"]
    direction TB
    1_analyze["analyze"]:::atlasJob
  end
  pipeline_root --> 1_analyze
  subgraph e2e_2["e2e"]
    direction TB
    2_playwright["playwright"]:::atlasJob
  end
  pipeline_root --> 2_playwright
```
