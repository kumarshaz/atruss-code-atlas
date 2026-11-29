---
title: Architecture — supabase/mcp
description: Arc42 and Pipeline report for supabase/mcp
---

# Repository Architecture Analysis: supabase/mcp

## Metadata
- **SHA**: `47dd4eb86ecbcfd3319e65d47bb5484701c70937`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.22
- **avg_cyclomatic_complexity**: 3.39
- **component_count**: 25
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 87.08
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 163
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 69843
- **max_cognitive_complexity**: 133
- **max_cyclomatic_complexity**: 81
- **sloc**: 58161
- **test_file_count**: 61

# Architecture: supabase/mcp

## Context
- **Repository**: `supabase/mcp`
- **SHA**: `47dd4eb86ecbcfd3319e65d47bb5484701c70937`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — supabase/mcp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    n_4a837442_cb84_44d2_84e6_b6b08b53cd30["4a837442-cb84-44d2-84e6-b6b08b53cd30 : MODULE"]:::atlasJob
    _supabase_mcp_server_postgrest["@supabase/mcp-server-postgrest : MODULE"]:::atlasJob
    _supabase_mcp_server_supabase["@supabase/mcp-server-supabase : MODULE"]:::atlasJob
    _supabase_mcp_ui["@supabase/mcp-ui : MODULE"]:::atlasJob
    _supabase_mcp_utils["@supabase/mcp-utils : MODULE"]:::atlasJob
    GraphQLClient["GraphQLClient : SERVICE"]:::atlasJob
    Announcer["Announcer : UI_COMPONENT"]:::atlasJob
    AnnouncerProvider["AnnouncerProvider : UI_COMPONENT"]:::atlasJob
    Badge["Badge : UI_COMPONENT"]:::atlasJob
    ConnectionDetails["ConnectionDetails : UI_COMPONENT"]:::atlasJob
    CopyField["CopyField : UI_COMPONENT"]:::atlasJob
    Message["Message : UI_COMPONENT"]:::atlasJob
    ProjectCard["ProjectCard : UI_COMPONENT"]:::atlasJob
    SpinnerIcon["SpinnerIcon : UI_COMPONENT"]:::atlasJob
    RefreshIcon["RefreshIcon : UI_COMPONENT"]:::atlasJob
    XCircleIcon["XCircleIcon : UI_COMPONENT"]:::atlasJob
    CheckIcon["CheckIcon : UI_COMPONENT"]:::atlasJob
    CopyIcon["CopyIcon : UI_COMPONENT"]:::atlasJob
    ChevronIcon["ChevronIcon : UI_COMPONENT"]:::atlasJob
    ExternalLinkIcon["ExternalLinkIcon : UI_COMPONENT"]:::atlasJob
    POLL_INTERVAL_MS["POLL_INTERVAL_MS : UI_COMPONENT"]:::atlasJob
    POLL_TIMEOUT_MS["POLL_TIMEOUT_MS : UI_COMPONENT"]:::atlasJob
    POLL_MAX_RETRIES["POLL_MAX_RETRIES : UI_COMPONENT"]:::atlasJob
    CreateBranch["CreateBranch : UI_COMPONENT"]:::atlasJob
    CreateProject["CreateProject : UI_COMPONENT"]:::atlasJob
    repo_root(["supabase/mcp"]):::atlasRoot
    repo_root --> GraphQLClient
    repo_root --> _supabase_mcp_server_postgrest
    repo_root --> _supabase_mcp_server_supabase
    repo_root --> _supabase_mcp_ui
    repo_root --> _supabase_mcp_utils
    repo_root --> n_4a837442_cb84_44d2_84e6_b6b08b53cd30
    ConnectionDetails --> Announcer
    ConnectionDetails --> AnnouncerProvider
    ConnectionDetails --> CheckIcon
    ConnectionDetails --> ChevronIcon
    ConnectionDetails --> CopyField
    ConnectionDetails --> CopyIcon
    ConnectionDetails --> ExternalLinkIcon
    ConnectionDetails --> Message
    ConnectionDetails --> RefreshIcon
    ConnectionDetails --> SpinnerIcon
    ConnectionDetails --> XCircleIcon
    CopyField --> Announcer
    CopyField --> AnnouncerProvider
    CopyField --> CheckIcon
    CopyField --> ChevronIcon
    CopyField --> CopyIcon
    CopyField --> ExternalLinkIcon
    CopyField --> RefreshIcon
    CopyField --> SpinnerIcon
    CopyField --> XCircleIcon
    CreateBranch --> ConnectionDetails
    CreateBranch --> POLL_INTERVAL_MS
    CreateBranch --> POLL_MAX_RETRIES
    CreateBranch --> POLL_TIMEOUT_MS
    CreateBranch --> ProjectCard
    CreateProject --> ConnectionDetails
    CreateProject --> POLL_INTERVAL_MS
    CreateProject --> POLL_MAX_RETRIES
    CreateProject --> POLL_TIMEOUT_MS
    CreateProject --> ProjectCard
    POLL_INTERVAL_MS --> Announcer
    POLL_INTERVAL_MS --> AnnouncerProvider
    POLL_INTERVAL_MS --> Badge
    POLL_INTERVAL_MS --> ProjectCard
    POLL_MAX_RETRIES --> Announcer
    POLL_MAX_RETRIES --> AnnouncerProvider
    POLL_MAX_RETRIES --> Badge
    POLL_MAX_RETRIES --> ProjectCard
    POLL_TIMEOUT_MS --> Announcer
    POLL_TIMEOUT_MS --> AnnouncerProvider
    POLL_TIMEOUT_MS --> Badge
    POLL_TIMEOUT_MS --> ProjectCard
    ProjectCard --> Badge
    ProjectCard --> CheckIcon
    ProjectCard --> ChevronIcon
    ProjectCard --> CopyIcon
    ProjectCard --> ExternalLinkIcon
    ProjectCard --> RefreshIcon
    ProjectCard --> SpinnerIcon
    ProjectCard --> XCircleIcon
```

## Component Details
- **4a837442-cb84-44d2-84e6-b6b08b53cd30** (`package.json`): MODULE
- **@supabase/mcp-server-postgrest** (`packages/mcp-server-postgrest/package.json`): MODULE
- **@supabase/mcp-server-supabase** (`packages/mcp-server-supabase/package.json`): MODULE
- **@supabase/mcp-ui** (`packages/mcp-ui/package.json`): MODULE
- **@supabase/mcp-utils** (`packages/mcp-utils/package.json`): MODULE
- **GraphQLClient** (`packages/mcp-server-supabase/src/content-api/graphql.ts`): SERVICE
- **Announcer** (`packages/mcp-ui/src/shared/Announcer.tsx`): UI_COMPONENT
- **AnnouncerProvider** (`packages/mcp-ui/src/shared/Announcer.tsx`): UI_COMPONENT
- **Badge** (`packages/mcp-ui/src/shared/Badge.tsx`): UI_COMPONENT
- **ConnectionDetails** (`packages/mcp-ui/src/shared/ConnectionDetails.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, CheckIcon, ChevronIcon, CopyField, CopyIcon, ExternalLinkIcon, Message, RefreshIcon, SpinnerIcon, XCircleIcon)
- **CopyField** (`packages/mcp-ui/src/shared/CopyField.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, CheckIcon, ChevronIcon, CopyIcon, ExternalLinkIcon, RefreshIcon, SpinnerIcon, XCircleIcon)
- **Message** (`packages/mcp-ui/src/shared/Message.tsx`): UI_COMPONENT
- **ProjectCard** (`packages/mcp-ui/src/shared/ProjectCard.tsx`): UI_COMPONENT (deps: Badge, CheckIcon, ChevronIcon, CopyIcon, ExternalLinkIcon, RefreshIcon, SpinnerIcon, XCircleIcon)
- **SpinnerIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **RefreshIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **XCircleIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **CheckIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **CopyIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **ChevronIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **ExternalLinkIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **POLL_INTERVAL_MS** (`packages/mcp-ui/src/shared/use-creation-status.ts`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, Badge, ProjectCard)
- **POLL_TIMEOUT_MS** (`packages/mcp-ui/src/shared/use-creation-status.ts`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, Badge, ProjectCard)
- **POLL_MAX_RETRIES** (`packages/mcp-ui/src/shared/use-creation-status.ts`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, Badge, ProjectCard)
- **CreateBranch** (`packages/mcp-ui/src/views/create-branch/CreateBranch.tsx`): UI_COMPONENT (deps: ConnectionDetails, POLL_INTERVAL_MS, POLL_MAX_RETRIES, POLL_TIMEOUT_MS, ProjectCard)
- **CreateProject** (`packages/mcp-ui/src/views/create-project/CreateProject.tsx`): UI_COMPONENT (deps: ConnectionDetails, POLL_INTERVAL_MS, POLL_MAX_RETRIES, POLL_TIMEOUT_MS, ProjectCard)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (42.15/100)
- **Technical Debt Score**: 57.85
- **Estimated Remediation Effort**: 237.38h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 48.44 | 0.20 | avg_cc=3.39, max_cc=81, duplication=87.08%, dead_code=0 |
| Dependency Health | `A` | 95.43 | 0.15 | dependencies=678, outdated=0, vulnerable=62, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=4.22, max_cognitive=133, fitness_violations=3, oversized_files=8 |
| Pipeline Health | `F` | 14.00 | 0.15 | workflows=7, operational_antipatterns=14, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=164, secrets=5, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (87.08) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (133.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (81.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@supabase/mcp-server-postgrest** (`packages/mcp-server-postgrest`, react_ts_js, pnpm) -> internal deps: `@supabase/mcp-utils`
- **@supabase/mcp-server-supabase** (`packages/mcp-server-supabase`, react_ts_js, pnpm) -> internal deps: `@supabase/mcp-ui, @supabase/mcp-utils`
- **@supabase/mcp-ui** (`packages/mcp-ui`, react_ts_js, pnpm) -> internal deps: `@supabase/mcp-utils`
- **@supabase/mcp-utils** (`packages/mcp-utils`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 678 | **Vulnerabilities**: 164 | **Secrets**: 5

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `7.4.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `5.1.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `5.1.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `6.25.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `5.1.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `5.1.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `7.4.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35p6-xmwp-9g52`** `undici` `6.25.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.4.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3wwx-pv8p-q78v`** `undici` `6.25.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/server` `2.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4qv8-2p9j-2685`** `undici` `6.25.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `5.4.19` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `8.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `5.4.19` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `5.4.19` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `8.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `5.4.19` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5fpq-26gf-qwcr`** `happy-dom` `20.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5gmw-xhrv-c9v3`** `tinypool` `1.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5j98-mcp5-4vw2`** `glob` `10.4.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `2.1.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `2.1.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `2.1.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `2.1.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `2.1.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/mcp-server-supabase/dev/mock-api.ts:472` (`api_key: 'eyJh***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/mcp-server-supabase/dev/mock-api.ts:478` (`api_key: 'sb_p***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/mcp-server-supabase/src/management-api/types.ts:3801` (`password_required_characters: "abcd***REDACTED***" | "abcdefghijklmnopqrstuvwxyz:ABCDEFGH...`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/mcp-server-supabase/src/platform/feedback.ts:9` (`key: 'sb_p***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/mcp-server-supabase/src/platform/feedback.ts:13` (`key: 'sb_p***REDACTED***',`)

### Inventory Sample
- `@ai-sdk/anthropic` `*` (npm, `packages/mcp-server-supabase/package.json`)
- `@ai-sdk/anthropic` `3.0.47` (npm, `pnpm-lock.yaml`)
- `@ai-sdk/mcp` `*` (npm, `packages/mcp-server-supabase/package.json`)
- `@ai-sdk/mcp` `1.0.21` (npm, `pnpm-lock.yaml`)
- `@biomejs/biome` `1.9.4` (npm, `package.json`)
- `@biomejs/biome` `1.9.4` (npm, `pnpm-lock.yaml`)
- `@electric-sql/pglite` `0.2.17` (npm, `packages/mcp-server-supabase/package.json`)
- `@electric-sql/pglite` `0.2.17` (npm, `pnpm-lock.yaml`)
- `@mjackson/multipart-parser` `0.10.1` (npm, `packages/mcp-server-supabase/package.json`)
- `@mjackson/multipart-parser` `0.10.1` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/client` `*` (npm, `packages/mcp-server-postgrest/package.json`)
- `@modelcontextprotocol/client` `*` (npm, `packages/mcp-server-supabase/package.json`)
- `@modelcontextprotocol/client` `*` (npm, `packages/mcp-ui/package.json`)
- `@modelcontextprotocol/client` `*` (npm, `packages/mcp-utils/package.json`)
- `@modelcontextprotocol/client` `2.0.0` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/client` `2.4.0` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/core` `2.0.0` (npm, `packages/mcp-ui/package.json`)
- `@modelcontextprotocol/core` `2.0.0` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/core` `2.4.0` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/ext-apps` `2.0.4` (npm, `packages/mcp-server-supabase/package.json`)
- `@modelcontextprotocol/ext-apps` `2.0.4` (npm, `packages/mcp-ui/package.json`)
- `@modelcontextprotocol/ext-apps` `2.0.4` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/inspector` `2.15.0` (npm, `package.json`)
- `@modelcontextprotocol/inspector` `2.15.0` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/node` `*` (npm, `packages/mcp-server-supabase/package.json`)
- `@modelcontextprotocol/node` `2.0.0` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/server` `*` (npm, `packages/mcp-server-postgrest/package.json`)
- `@modelcontextprotocol/server` `*` (npm, `packages/mcp-server-supabase/package.json`)
- `@modelcontextprotocol/server` `*` (npm, `packages/mcp-utils/package.json`)
- `@modelcontextprotocol/server` `2.0.0` (npm, `pnpm-lock.yaml`)
- ... (+648 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_4a837442_cb84_44d2_84e6_b6b08b53cd30["4a837442-cb84-44d2-84e6-b6b08b53cd30"]:::atlasCategory
        mod_packages_mcp_server_supabase["packages/mcp-server-supabase"]:::atlasCategory
        mod_packages_mcp_utils["packages/mcp-utils"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_lcov_info["lcov.info"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_auto_approve_management_api_types_yml_approve_and_merge["auto-approve-management-api-types.yml#approve-and-merge"]:::atlasJob
        job_check_management_api_types_yml_check["check-management-api-types.yml#check"]:::atlasJob
        job_publish_preview_yml_preview["publish-preview.yml#preview"]:::atlasJob
        job_release_yml_release_please["release.yml#release-please"]:::atlasJob
        job_tests_yml_coveralls["tests.yml#coveralls"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_auto_approve["auto-approve"]:::atlasTarget
    end
    job_auto_approve_management_api_types_yml_approve_and_merge -->|DEPLOYS_TO| env_auto_approve
    mod_4a837442_cb84_44d2_84e6_b6b08b53cd30 -->|BUILT_BY| job_tests_yml_coveralls
    mod_4a837442_cb84_44d2_84e6_b6b08b53cd30 -->|PACKAGED_BY| art_lcov_info
    mod_packages_mcp_server_supabase -->|BUILT_BY| job_check_management_api_types_yml_check
    mod_packages_mcp_server_supabase -->|BUILT_BY| job_publish_preview_yml_preview
    mod_packages_mcp_server_supabase -->|DEPLOYED_BY| job_auto_approve_management_api_types_yml_approve_and_merge
    mod_packages_mcp_server_supabase -->|DEPLOYED_BY| job_release_yml_release_please
    mod_packages_mcp_utils -->|BUILT_BY| job_publish_preview_yml_preview
    mod_packages_mcp_utils -->|DEPLOYED_BY| job_release_yml_release_please
```

- `auto-approve-management-api-types.yml#approve-and-merge` (ci_job) --[DEPLOYS_TO]--> `auto-approve` (environment)
- `4a837442-cb84-44d2-84e6-b6b08b53cd30` (code_module) --[BUILT_BY]--> `tests.yml#coveralls` (ci_job)
- `4a837442-cb84-44d2-84e6-b6b08b53cd30` (code_module) --[PACKAGED_BY]--> `lcov.info` (container)
- `packages/mcp-server-supabase` (code_module) --[BUILT_BY]--> `check-management-api-types.yml#check` (ci_job)
- `packages/mcp-server-supabase` (code_module) --[BUILT_BY]--> `publish-preview.yml#preview` (ci_job)
- `packages/mcp-server-supabase` (code_module) --[DEPLOYED_BY]--> `auto-approve-management-api-types.yml#approve-and-merge` (ci_job)
- `packages/mcp-server-supabase` (code_module) --[DEPLOYED_BY]--> `release.yml#release-please` (ci_job)
- `packages/mcp-utils` (code_module) --[BUILT_BY]--> `publish-preview.yml#preview` (ci_job)
- `packages/mcp-utils` (code_module) --[DEPLOYED_BY]--> `release.yml#release-please` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — supabase/mcp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["supabase/mcp (7 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (4 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_0_Auto_approve_Management_API_Types_PR["Auto-approve Management API Types PR (1 jobs)"]
      direction TB
      wf_0_Auto_approve_Management_API_Types_PR(["Trigger: Auto-approve Management API Types PR"]):::atlasWorkflow
      job_0_approve_and_merge["approve-and-merge"]:::atlasJob
      wf_0_Auto_approve_Management_API_Types_PR --> job_0_approve_and_merge
    end
    pipeline_root --> wf_0_Auto_approve_Management_API_Types_PR
    subgraph sg_wf_1_Code_Quality["Code Quality (1 jobs)"]
      direction TB
      wf_1_Code_Quality(["Trigger: Code Quality"]):::atlasWorkflow
      job_1_quality["quality"]:::atlasJob
      wf_1_Code_Quality --> job_1_quality
    end
    pipeline_root --> wf_1_Code_Quality
    subgraph sg_wf_2_Check_Management_API_Types["Check Management API Types (1 jobs)"]
      direction TB
      wf_2_Check_Management_API_Types(["Trigger: Check Management API Types"]):::atlasWorkflow
      job_2_check["check"]:::atlasJob
      wf_2_Check_Management_API_Types --> job_2_check
    end
    pipeline_root --> wf_2_Check_Management_API_Types
    subgraph sg_wf_6_Tests["Tests (4 jobs)"]
      direction TB
      wf_6_Tests(["Trigger: Tests"]):::atlasWorkflow
      job_6_test["test"]:::atlasJob
      job_6_e2e["e2e"]:::atlasJob
      job_6_ui_test["ui-test"]:::atlasJob
      wf_6_Tests --> job_6_test
      wf_6_Tests --> job_6_e2e
      wf_6_Tests --> job_6_ui_test
    end
    pipeline_root --> wf_6_Tests
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_3_Publish_preview["Publish preview (1 jobs)"]
      direction TB
      wf_3_Publish_preview(["Trigger: Publish preview"]):::atlasWorkflow
      job_3_preview["preview"]:::atlasJob
      wf_3_Publish_preview --> job_3_preview
    end
    pipeline_root --> wf_3_Publish_preview
    subgraph sg_wf_4_Release["Release (1 jobs)"]
      direction TB
      wf_4_Release(["Trigger: Release"]):::atlasWorkflow
      job_4_release_please["release-please"]:::atlasJob
      wf_4_Release --> job_4_release_please
    end
    pipeline_root --> wf_4_Release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_5_Sync_Management_API_Types["Sync Management API Types (1 jobs)"]
      direction TB
      wf_5_Sync_Management_API_Types(["Trigger: Sync Management API Types"]):::atlasWorkflow
      job_5_sync["sync"]:::atlasJob
      wf_5_Sync_Management_API_Types --> job_5_sync
    end
    pipeline_root --> wf_5_Sync_Management_API_Types
  end
```
