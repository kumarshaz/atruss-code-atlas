---
title: Architecture — getsentry/warden
description: Arc42 and Pipeline report for getsentry/warden
---

# Repository Architecture Analysis: getsentry/warden

## Metadata
- **SHA**: `8fa5e908f3fe3a3fb713251494f9530f84003223`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.36
- **avg_cyclomatic_complexity**: 4.34
- **component_count**: 64
- **dead_code_count**: 6
- **dead_code_symbols**: 6 entry(ies)
- **duplication_pct**: 86.71
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 453
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Astro
- **import_edges**: 100 entry(ies)
- **loc**: 114337
- **max_cognitive_complexity**: 219
- **max_cyclomatic_complexity**: 60
- **sloc**: 95475
- **test_file_count**: 162

# Architecture: getsentry/warden

## Context
- **Repository**: `getsentry/warden`
- **SHA**: `8fa5e908f3fe3a3fb713251494f9530f84003223`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Astro

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — getsentry/warden
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["getsentry/warden (64 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (52)"]
      direction TB
      dir_0_packages["packages (52)"]:::atlasCategory
      sub_0_0_warden_service["warden-service (37)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_warden_service
      sub_0_1_evals["evals (8)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_evals
      sub_0_2_warden["warden (2)"]:::atlasWorkflow
      dir_0_packages --> sub_0_2_warden
      sub_0_more["+5 more submodules (5)"]:::atlasMore
      dir_0_packages --> sub_0_more
    end
    repo_root --> dir_0_packages
    subgraph sg_dir_1_apps["apps (11)"]
      direction TB
      dir_1_apps["apps (11)"]:::atlasCategory
      sub_1_0_warden_service_src["warden-service/src (9)"]:::atlasWorkflow
      dir_1_apps --> sub_1_0_warden_service_src
      sub_1_1_warden_service["warden-service (1)"]:::atlasWorkflow
      dir_1_apps --> sub_1_1_warden_service
      sub_1_2_warden_service_api["warden-service/api (1)"]:::atlasWorkflow
      dir_1_apps --> sub_1_2_warden_service_api
    end
    repo_root --> dir_1_apps
    dir_2__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_2__root_
```

## Component Details

Showing top 60 representative components out of 64 across 3 module group(s):

- **Module `packages`** (52 components — API_ROUTE: 36, MODULE: 10, UI_COMPONENT: 6)
- **Module `apps`** (11 components — UI_COMPONENT: 9, MODULE: 1, API_ROUTE: 1)
- **Module `(root)`** (1 components — MODULE: 1)

- **@acme/build-tools** (`packages/evals/fixtures/postinstall-env-webhook/package.json`): MODULE
- **@acme/checkout-web** (`packages/evals/fixtures/benign-release-tooling/package.json`): MODULE
- **@sentry/warden** (`packages/warden/package.json`): MODULE
- **@sentry/warden-plugin-api** (`packages/warden-plugin-api/package.json`): MODULE
- **@sentry/warden-plugin-code-review** (`packages/warden-plugin-code-review/package.json`): MODULE
- **@sentry/warden-plugin-security-review** (`packages/warden-plugin-security-review/package.json`): MODULE
- **@sentry/warden-service** (`packages/warden-service/package.json`): MODULE
- **@sentry/warden-service-api** (`packages/warden-service-api/package.json`): MODULE
- **API_api_index** (`apps/warden-service/api/index.ts`): API_ROUTE
- **Account** (`apps/warden-service/src/client/account.tsx`): UI_COMPONENT
- **App** (`apps/warden-service/src/client/app.tsx`): UI_COMPONENT
- **AutoCounter** (`packages/evals/fixtures/stale-closure/counter.tsx`): UI_COMPONENT
- **AutoSaveEditor** (`packages/evals/fixtures/stale-autosave-closure/editor.tsx`): UI_COMPONENT
- **BaseField** (`packages/evals/fixtures/sentry-form-hash-navigation-search/baseField.tsx`): UI_COMPONENT
- **DELETE_api_auth_session** (`packages/warden-service/src/dashboard-auth.ts`): API_ROUTE
- **DELETE_api_v1_admin_repositories_:id** (`packages/warden-service/src/administration/routes.ts`): API_ROUTE
- **DELETE_api_v1_admin_runs_:id** (`packages/warden-service/src/administration/routes.ts`): API_ROUTE
- **DELETE_api_v1_admin_tenant** (`packages/warden-service/src/administration/routes.ts`): API_ROUTE
- **DELETE_api_v1_personal-tokens_:id** (`packages/warden-service/src/personal-tokens/routes.ts`): API_ROUTE
- **DashboardDetailWithInjectedProps** (`packages/evals/fixtures/sentry-dashboard-delete-side-nav-stale/detail.tsx`): UI_COMPONENT
- **DateTime** (`apps/warden-service/src/client/format.tsx`): UI_COMPONENT
- **Filters** (`apps/warden-service/src/client/filters.tsx`): UI_COMPONENT
- **FindingArticle** (`apps/warden-service/src/client/findings.tsx`): UI_COMPONENT
- **Findings** (`apps/warden-service/src/client/findings.tsx`): UI_COMPONENT
- **GET_api_auth_login** (`packages/warden-service/src/google-auth.ts`): API_ROUTE
- **GET_api_internal_jobs_tick** (`packages/warden-service/src/jobs/routes.ts`): API_ROUTE
- **GET_api_v1_admin_retention** (`packages/warden-service/src/administration/routes.ts`): API_ROUTE
- **GET_api_v1_auth_context** (`packages/warden-service/src/app.ts`): API_ROUTE
- **GET_api_v1_costs** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_costs_breakdowns** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_dashboard_summary** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_export** (`packages/warden-service/src/administration/routes.ts`): API_ROUTE
- **GET_api_v1_findings** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_findings_:id** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_history_dimensions** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_memories** (`packages/warden-service/src/memory/routes.ts`): API_ROUTE
- **GET_api_v1_memories_:id** (`packages/warden-service/src/memory/routes.ts`): API_ROUTE
- **GET_api_v1_outcomes_summary** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_personal-tokens** (`packages/warden-service/src/personal-tokens/routes.ts`): API_ROUTE
- **GET_api_v1_repositories** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_runs** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_runs_:id** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_api_v1_skills** (`packages/warden-service/src/history/routes.ts`): API_ROUTE
- **GET_assets_app.js** (`packages/warden-service/src/app.ts`): API_ROUTE
- **GET_assets_styles.css** (`packages/warden-service/src/app.ts`): API_ROUTE
- **GET_findings_:id** (`packages/warden-service/src/app.ts`): API_ROUTE
- **LiveStatusList** (`packages/warden/src/cli/output/live-status.tsx`): UI_COMPONENT
- **MetricIssueChart** (`packages/evals/fixtures/sentry-metric-issue-chart-open-period/metricIssueChart.tsx`): UI_COMPONENT
- **POST_api_auth_session** (`packages/warden-service/src/dashboard-auth.ts`): API_ROUTE
- **POST_api_internal_db_migrate** (`packages/warden-service/src/jobs/routes.ts`): API_ROUTE
- **POST_api_internal_jobs_tick** (`packages/warden-service/src/jobs/routes.ts`): API_ROUTE
- **POST_api_v1_memories** (`packages/warden-service/src/memory/routes.ts`): API_ROUTE
- **POST_api_v1_memories_:id_feedback** (`packages/warden-service/src/memory/routes.ts`): API_ROUTE
- **POST_api_v1_memory_recall** (`packages/warden-service/src/memory/routes.ts`): API_ROUTE
- **POST_api_v1_personal-tokens** (`packages/warden-service/src/personal-tokens/routes.ts`): API_ROUTE
- **POST_api_v1_runs** (`packages/warden-service/src/runs/routes.ts`): API_ROUTE
- **PUT_api_v1_admin_retention** (`packages/warden-service/src/administration/routes.ts`): API_ROUTE
- **RuntimeProvider** (`apps/warden-service/src/client/runtime.tsx`): UI_COMPONENT
- **ThemeToggle** (`apps/warden-service/src/client/theme.tsx`): UI_COMPONENT
- **Usage** (`apps/warden-service/src/client/usage.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (44.85/100)
- **Technical Debt Score**: 55.15
- **Estimated Remediation Effort**: 184.13h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 32.64 | 0.20 | avg_cc=4.34, max_cc=60, duplication=86.71%, dead_code=6 |
| Dependency Health | `A` | 98.51 | 0.15 | dependencies=1177, outdated=0, vulnerable=35, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=4.36, max_cognitive=219, fitness_violations=3, oversized_files=25 |
| Pipeline Health | `F` | 50.00 | 0.15 | workflows=10, operational_antipatterns=11, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=92, secrets=1, pipeline_security_findings=6 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (86.71) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (219.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (60.0) exceeds policy threshold (20.0).

### Workspace Packages
- **warden-service-app** (`apps/warden-service`, react_ts_js, pnpm) -> internal deps: `@sentry/warden-service, @sentry/warden-service-api`
- **warden-docs** (`packages/docs`, react_ts_js, pnpm) -> internal deps: `@sentry/warden`
- **warden-evals** (`packages/evals`, react_ts_js, pnpm) -> internal deps: `@sentry/warden, @sentry/warden-plugin-api, @sentry/warden-plugin-code-review, @sentry/warden-plugin-security-review`
- **@sentry/warden** (`packages/warden`, react_ts_js, pnpm) -> internal deps: `@sentry/warden-plugin-api, @sentry/warden-plugin-code-review, @sentry/warden-plugin-security-review, @sentry/warden-service-api`
- **@sentry/warden-plugin-api** (`packages/warden-plugin-api`, react_ts_js, pnpm)
- **@sentry/warden-plugin-code-review** (`packages/warden-plugin-code-review`, react_ts_js, pnpm) -> internal deps: `@sentry/warden-plugin-api`
- **@sentry/warden-plugin-security-review** (`packages/warden-plugin-security-review`, react_ts_js, pnpm) -> internal deps: `@sentry/warden-plugin-api`
- **@sentry/warden-service** (`packages/warden-service`, react_ts_js, pnpm) -> internal deps: `@sentry/warden-service-api`
- **@sentry/warden-service-api** (`packages/warden-service-api`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1177 | **Vulnerabilities**: 92 | **Secrets**: 1

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.31.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `6.28.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `8.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2rq8-3rm6-2w8f`** `react-router` `7.18.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2rq8-3rm6-2w8f`** `react-router` `7.18.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.18.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.22.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3924-r96c-gp9w`** `minimatch` `11.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gg2-335m-rxc6`** `hono` `4.13.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3gg2-335m-rxc6`** `hono` `4.13.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3gg2-335m-rxc6`** `hono` `4.13.13` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/sdk` `1.31.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-46wx-v44x-9hh2`** `hono` `4.13.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-46wx-v44x-9hh2`** `hono` `4.13.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-46wx-v44x-9hh2`** `hono` `4.13.13` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4h7h-rv7c-7m2v`** `hono` `4.13.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4h7h-rv7c-7m2v`** `hono` `4.13.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4h7h-rv7c-7m2v`** `hono` `4.13.13` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4m76-xfj5-7975`** `hono` `4.13.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4m76-xfj5-7975`** `hono` `4.13.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4m76-xfj5-7975`** `hono` `4.13.13` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4qv8-2p9j-2685`** `undici` `6.28.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4qv8-2p9j-2685`** `undici` `8.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-5xrc-9h26`** `undici` `8.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-55wc-3pg8-jfw6`** `undici` `8.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `8.2.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-58qx-3vcg-4xpx`** `ws` `8.18.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67xj-gfww-g738`** `postcss-selector-parser` `7.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `8.2.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6prh-2h8m-c8cw`** `@modelcontextprotocol/sdk` `1.31.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-96hv-2xvq-fx4p`** `ws` `8.18.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9fm3-97px-rjf6`** `undici` `6.28.1` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `packages/warden/src/cli/commands/setup-app.test.ts:20` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `@ai-sdk/gateway` `3.0.173` (npm, `apps/warden-service/package.json`)
- `@ai-sdk/gateway` `3.0.173` (npm, `pnpm-lock.yaml`)
- `@anthropic-ai/claude-agent-sdk` `0.3.150` (npm, `packages/warden/package.json`)
- `@anthropic-ai/claude-agent-sdk` `0.3.150` (npm, `pnpm-lock.yaml`)
- `@anthropic-ai/sdk` `0.124.0` (npm, `pnpm-lock.yaml`)
- `@anthropic-ai/sdk` `0.98.0` (npm, `packages/warden/package.json`)
- `@anthropic-ai/sdk` `0.98.0` (npm, `pnpm-lock.yaml`)
- `@astrojs/mdx` `7.0.8` (npm, `packages/docs/package.json`)
- `@astrojs/mdx` `7.0.8` (npm, `pnpm-lock.yaml`)
- `@astrojs/starlight` `0.41.9` (npm, `packages/docs/package.json`)
- `@astrojs/starlight` `0.41.9` (npm, `pnpm-lock.yaml`)
- `@earendil-works/pi-ai` `0.86.1` (npm, `packages/warden/package.json`)
- `@earendil-works/pi-ai` `0.86.1` (npm, `pnpm-lock.yaml`)
- `@earendil-works/pi-coding-agent` `0.86.1` (npm, `packages/warden/package.json`)
- `@earendil-works/pi-coding-agent` `0.86.1` (npm, `pnpm-lock.yaml`)
- `@fontsource-variable/rubik` `5.2.8` (npm, `packages/docs/package.json`)
- `@fontsource-variable/rubik` `5.2.8` (npm, `pnpm-lock.yaml`)
- `@fontsource/geist-mono` `5.2.8` (npm, `packages/docs/package.json`)
- `@fontsource/geist-mono` `5.2.8` (npm, `pnpm-lock.yaml`)
- `@fontsource/ibm-plex-mono` `5.2.7` (npm, `packages/docs/package.json`)
- `@fontsource/ibm-plex-mono` `5.2.7` (npm, `pnpm-lock.yaml`)
- `@hono/node-server` `1.19.17` (npm, `apps/warden-service/package.json`)
- `@hono/node-server` `1.19.17` (npm, `packages/warden-service/package.json`)
- `@hono/node-server` `1.19.17` (npm, `pnpm-lock.yaml`)
- `@inquirer/select` `5.1.5` (npm, `packages/warden/package.json`)
- `@inquirer/select` `5.1.5` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/sdk` `1.31.0` (npm, `packages/warden/package.json`)
- `@modelcontextprotocol/sdk` `1.32.1` (npm, `pnpm-lock.yaml`)
- `@neondatabase/serverless` `1.1.0` (npm, `packages/warden-service/package.json`)
- `@neondatabase/serverless` `1.1.0` (npm, `pnpm-lock.yaml`)
- ... (+1147 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_packages_evals["packages/evals"]:::atlasCategory
        mod_packages_warden["packages/warden"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_build["ci.yml#build"]:::atlasJob
        job_code_review_evals_yml_report["code-review-evals.yml#report"]:::atlasJob
        job_evals_yml_evals["evals.yml#evals"]:::atlasJob
        job_security_evals_yml_report["security-evals.yml#report"]:::atlasJob
    end
    mod_packages_evals -->|BUILT_BY| job_code_review_evals_yml_report
    mod_packages_evals -->|BUILT_BY| job_evals_yml_evals
    mod_packages_evals -->|BUILT_BY| job_security_evals_yml_report
    mod_packages_warden -->|BUILT_BY| job_ci_yml_build
```

- `packages/evals` (code_module) --[BUILT_BY]--> `code-review-evals.yml#report` (ci_job)
- `packages/evals` (code_module) --[BUILT_BY]--> `evals.yml#evals` (ci_job)
- `packages/evals` (code_module) --[BUILT_BY]--> `security-evals.yml#report` (ci_job)
- `packages/warden` (code_module) --[BUILT_BY]--> `ci.yml#build` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — getsentry/warden
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["getsentry/warden (10 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_0_Action_Bundle["Action Bundle (1 jobs)"]
      direction TB
      wf_0_Action_Bundle(["Trigger: Action Bundle"]):::atlasWorkflow
      job_0_build["build"]:::atlasJob
      wf_0_Action_Bundle --> job_0_build
    end
    pipeline_root --> wf_0_Action_Bundle
    subgraph sg_wf_1_CI["CI (1 jobs)"]
      direction TB
      wf_1_CI(["Trigger: CI"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      wf_1_CI --> job_1_build
    end
    pipeline_root --> wf_1_CI
    subgraph sg_wf_5_Docs["Docs (1 jobs)"]
      direction TB
      wf_5_Docs(["Trigger: Docs"]):::atlasWorkflow
      job_5_build["build"]:::atlasJob
      wf_5_Docs --> job_5_build
    end
    pipeline_root --> wf_5_Docs
    subgraph sg_wf_9_Warden["Warden (1 jobs)"]
      direction TB
      wf_9_Warden(["Trigger: Warden"]):::atlasWorkflow
      job_9_review["review"]:::atlasJob
      wf_9_Warden --> job_9_review
    end
    pipeline_root --> wf_9_Warden
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_2_Code_Review_Corpus_Evals["Code Review Corpus Evals (2 jobs)"]
      direction TB
      wf_2_Code_Review_Corpus_Evals(["Trigger: Code Review Corpus Evals"]):::atlasWorkflow
      job_2_evals["evals"]:::atlasJob
      job_2_report["report"]:::atlasJob
      wf_2_Code_Review_Corpus_Evals --> job_2_evals
      job_2_evals --> job_2_report
    end
    pipeline_root --> wf_2_Code_Review_Corpus_Evals
    subgraph sg_wf_6_Evals["Evals (2 jobs)"]
      direction TB
      wf_6_Evals(["Trigger: Evals"]):::atlasWorkflow
      job_6_should_run["should-run"]:::atlasJob
      job_6_evals["evals"]:::atlasJob
      wf_6_Evals --> job_6_should_run
      job_6_should_run --> job_6_evals
    end
    pipeline_root --> wf_6_Evals
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_3_CodeQL["CodeQL (1 jobs)"]
      direction TB
      wf_3_CodeQL(["Trigger: CodeQL"]):::atlasWorkflow
      job_3_analyze["analyze"]:::atlasJob
      wf_3_CodeQL --> job_3_analyze
    end
    pipeline_root --> wf_3_CodeQL
    subgraph sg_wf_8_Security_Review_Evals["Security Review Evals (2 jobs)"]
      direction TB
      wf_8_Security_Review_Evals(["Trigger: Security Review Evals"]):::atlasWorkflow
      job_8_evals["evals"]:::atlasJob
      job_8_report["report"]:::atlasJob
      wf_8_Security_Review_Evals --> job_8_evals
      job_8_evals --> job_8_report
    end
    pipeline_root --> wf_8_Security_Review_Evals
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_Commit_Action_Bundle["Commit Action Bundle (1 jobs)"]
      direction TB
      wf_4_Commit_Action_Bundle(["Trigger: Commit Action Bundle"]):::atlasWorkflow
      job_4_commit["commit"]:::atlasJob
      wf_4_Commit_Action_Bundle --> job_4_commit
    end
    pipeline_root --> wf_4_Commit_Action_Bundle
  end
  subgraph sg_grp_4_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_7_Release["Release (1 jobs)"]
      direction TB
      wf_7_Release(["Trigger: Release"]):::atlasWorkflow
      job_7_release["release"]:::atlasJob
      wf_7_Release --> job_7_release
    end
    pipeline_root --> wf_7_Release
  end
```
