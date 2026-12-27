---
title: Architecture — supabase/mcp
description: Arc42 and Pipeline report for supabase/mcp
---

# Repository Architecture Analysis: supabase/mcp

## Metadata
- **SHA**: `f3e9cf1d11165998acdf5bc9b54a62ea2008cbd1`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.38
- **avg_cyclomatic_complexity**: 3.28
- **component_count**: 57
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 85.67
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 259
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 93555
- **max_cognitive_complexity**: 136
- **max_cyclomatic_complexity**: 88
- **sloc**: 77097
- **test_file_count**: 102

# Architecture: supabase/mcp

## Context
- **Repository**: `supabase/mcp`
- **SHA**: `f3e9cf1d11165998acdf5bc9b54a62ea2008cbd1`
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
    repo_root(["supabase/mcp (57 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (56)"]
      direction TB
      dir_0_packages["packages (56)"]:::atlasCategory
      sub_0_0_mcp_ui["mcp-ui (52)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_mcp_ui
      sub_0_1_mcp_server_supabase["mcp-server-supabase (2)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_mcp_server_supabase
      sub_0_2_mcp_server_postgrest["mcp-server-postgrest (1)"]:::atlasWorkflow
      dir_0_packages --> sub_0_2_mcp_server_postgrest
      sub_0_more["+1 more submodules (1)"]:::atlasMore
      dir_0_packages --> sub_0_more
    end
    repo_root --> dir_0_packages
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
```

## Component Details
- **d7615b30-e23c-4a8a-b3db-d9a93f5bc0f8** (`package.json`): MODULE
- **@supabase/mcp-server-postgrest** (`packages/mcp-server-postgrest/package.json`): MODULE
- **@supabase/mcp-server-supabase** (`packages/mcp-server-supabase/package.json`): MODULE
- **@supabase/mcp-ui** (`packages/mcp-ui/package.json`): MODULE
- **@supabase/mcp-utils** (`packages/mcp-utils/package.json`): MODULE
- **GraphQLClient** (`packages/mcp-server-supabase/src/content-api/graphql.ts`): SERVICE
- **Announcer** (`packages/mcp-ui/src/shared/Announcer.tsx`): UI_COMPONENT
- **AnnouncerProvider** (`packages/mcp-ui/src/shared/Announcer.tsx`): UI_COMPONENT
- **Badge** (`packages/mcp-ui/src/shared/Badge.tsx`): UI_COMPONENT
- **ConnectionDetails** (`packages/mcp-ui/src/shared/ConnectionDetails.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyField, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, Message, PlayIcon, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **CopyField** (`packages/mcp-ui/src/shared/CopyField.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, PlayIcon, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **Message** (`packages/mcp-ui/src/shared/Message.tsx`): UI_COMPONENT
- **ProjectCard** (`packages/mcp-ui/src/shared/ProjectCard.tsx`): UI_COMPONENT (deps: Badge, BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, PlayIcon, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **SpinnerIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **RefreshIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **ExpandIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **XCircleIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **CheckIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **CopyIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **ChevronIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **ChevronLeftIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **ChevronRightIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **ExternalLinkIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **CodeSquareIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **PlayIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **EyeIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **EyeOffIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **SlidersIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **TableIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **BarChartIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **LineChartIcon** (`packages/mcp-ui/src/shared/icons.tsx`): UI_COMPONENT
- **POLL_INTERVAL_MS** (`packages/mcp-ui/src/shared/use-creation-status.ts`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, Badge, ProjectCard)
- **POLL_TIMEOUT_MS** (`packages/mcp-ui/src/shared/use-creation-status.ts`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, Badge, ProjectCard)
- **POLL_MAX_RETRIES** (`packages/mcp-ui/src/shared/use-creation-status.ts`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, Badge, ProjectCard)
- **DISPLAY_MODES_META_NAME** (`packages/mcp-ui/src/shared/use-display-mode.ts`): UI_COMPONENT
- **VIEWS_CHANNEL_PREFIX** (`packages/mcp-ui/src/shared/use-supersession.ts`): UI_COMPONENT
- **CreateBranch** (`packages/mcp-ui/src/views/create-branch/CreateBranch.tsx`): UI_COMPONENT (deps: ConnectionDetails, POLL_INTERVAL_MS, POLL_MAX_RETRIES, POLL_TIMEOUT_MS, ProjectCard)
- **CreateProject** (`packages/mcp-ui/src/views/create-project/CreateProject.tsx`): UI_COMPONENT (deps: ConnectionDetails, POLL_INTERVAL_MS, POLL_MAX_RETRIES, POLL_TIMEOUT_MS, ProjectCard)
- **ROW_SELECTORS** (`packages/mcp-ui/src/views/show-issues/IssueRow.tsx`): UI_COMPONENT (deps: SeverityIndicator)
- **IssueRow** (`packages/mcp-ui/src/views/show-issues/IssueRow.tsx`): UI_COMPONENT (deps: SeverityIndicator)
- **IssuesList** (`packages/mcp-ui/src/views/show-issues/IssuesList.tsx`): UI_COMPONENT (deps: BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, IssueRow, LineChartIcon, Message, PlayIcon, ROW_SELECTORS, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **LOAD_MORE_SELECTORS** (`packages/mcp-ui/src/views/show-issues/LoadMore.tsx`): UI_COMPONENT (deps: BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, Message, PlayIcon, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **LoadMore** (`packages/mcp-ui/src/views/show-issues/LoadMore.tsx`): UI_COMPONENT (deps: BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, Message, PlayIcon, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **Pager** (`packages/mcp-ui/src/views/show-issues/Pager.tsx`): UI_COMPONENT (deps: BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, PlayIcon, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **SelectionBar** (`packages/mcp-ui/src/views/show-issues/SelectionBar.tsx`): UI_COMPONENT (deps: BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, PlayIcon, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **SeverityIndicator** (`packages/mcp-ui/src/views/show-issues/SeverityIndicator.tsx`): UI_COMPONENT
- **RETIRED_NOTICE** (`packages/mcp-ui/src/views/show-issues/ShowIssues.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, DISPLAY_MODES_META_NAME, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, IssuesList, LOAD_MORE_SELECTORS, LineChartIcon, LoadMore, Pager, PlayIcon, RefreshIcon, SelectionBar, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **ShowIssues** (`packages/mcp-ui/src/views/show-issues/ShowIssues.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, DISPLAY_MODES_META_NAME, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, IssuesList, LOAD_MORE_SELECTORS, LineChartIcon, LoadMore, Pager, PlayIcon, RefreshIcon, SelectionBar, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **PROJECT** (`packages/mcp-ui/src/views/show-issues/test-harness.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, RETIRED_NOTICE, ShowIssues)
- **FILL** (`packages/mcp-ui/src/views/show-issues/test-harness.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, RETIRED_NOTICE, ShowIssues)
- **FILL_NARROW** (`packages/mcp-ui/src/views/show-issues/test-harness.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, RETIRED_NOTICE, ShowIssues)
- **FIT** (`packages/mcp-ui/src/views/show-issues/test-harness.tsx`): UI_COMPONENT (deps: Announcer, AnnouncerProvider, RETIRED_NOTICE, ShowIssues)
- **Chart** (`packages/mcp-ui/src/views/show-query/Chart.tsx`): UI_COMPONENT (deps: DisplayOptionsPanel, DisplayOptionsToggle)
- **DisplayOptionsToggle** (`packages/mcp-ui/src/views/show-query/DisplayOptions.tsx`): UI_COMPONENT (deps: BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, PlayIcon, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **DisplayOptionsPanel** (`packages/mcp-ui/src/views/show-query/DisplayOptions.tsx`): UI_COMPONENT (deps: BarChartIcon, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, PlayIcon, RefreshIcon, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)
- **ResultsTable** (`packages/mcp-ui/src/views/show-query/ResultsTable.tsx`): UI_COMPONENT
- **ShowQuery** (`packages/mcp-ui/src/views/show-query/ShowQuery.tsx`): UI_COMPONENT (deps: BarChartIcon, Chart, CheckIcon, ChevronIcon, ChevronLeftIcon, ChevronRightIcon, CodeSquareIcon, CopyIcon, DisplayOptionsPanel, DisplayOptionsToggle, ExpandIcon, ExternalLinkIcon, EyeIcon, EyeOffIcon, LineChartIcon, Message, PlayIcon, RefreshIcon, ResultsTable, SlidersIcon, SpinnerIcon, TableIcon, XCircleIcon)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (41.12/100)
- **Technical Debt Score**: 58.88
- **Estimated Remediation Effort**: 266.85h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 48.88 | 0.20 | avg_cc=3.28, max_cc=88, duplication=85.67%, dead_code=0 |
| Dependency Health | `A` | 94.99 | 0.15 | dependencies=678, outdated=0, vulnerable=68, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=3.38, max_cognitive=136, fitness_violations=3, oversized_files=9 |
| Pipeline Health | `F` | 7.00 | 0.15 | workflows=10, operational_antipatterns=18, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=190, secrets=5, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (85.67) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (136.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (88.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@supabase/mcp-server-postgrest** (`packages/mcp-server-postgrest`, react_ts_js, pnpm) -> internal deps: `@supabase/mcp-utils`
- **@supabase/mcp-server-supabase** (`packages/mcp-server-supabase`, react_ts_js, pnpm) -> internal deps: `@supabase/mcp-ui, @supabase/mcp-utils`
- **@supabase/mcp-ui** (`packages/mcp-ui`, react_ts_js, pnpm) -> internal deps: `@supabase/mcp-utils`
- **@supabase/mcp-utils** (`packages/mcp-utils`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 678 | **Vulnerabilities**: 190 | **Secrets**: 5

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `7.4.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-26pv-57r2-4g6r`** `axios` `1.21.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `5.1.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `5.1.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `6.25.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `5.1.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `5.1.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-343g-5v7x-x325`** `tar` `7.4.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `7.4.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35p6-xmwp-9g52`** `undici` `6.25.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.22.2` (fixed: `none`, UNREACHABLE_DORMANT)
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
- **[MEDIUM] `GHSA-5qxq-cgm8-6j7r`** `tar` `7.4.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `2.1.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/mcp-server-supabase/dev/mock-api.ts:540` (`api_key: 'eyJh***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/mcp-server-supabase/dev/mock-api.ts:546` (`api_key: 'sb_p***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/mcp-server-supabase/src/management-api/types.ts:3906` (`password_required_characters: "abcd***REDACTED***" | "abcdefghijklmnopqrstuvwxyz:ABCDEFGH...`)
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
- `@modelcontextprotocol/ext-apps` `2.1.0` (npm, `packages/mcp-server-supabase/package.json`)
- `@modelcontextprotocol/ext-apps` `2.1.0` (npm, `packages/mcp-ui/package.json`)
- `@modelcontextprotocol/ext-apps` `2.1.0` (npm, `pnpm-lock.yaml`)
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
        mod_d7615b30_e23c_4a8a_b3db_d9a93f5bc0f8["d7615b30-e23c-4a8a-b3db-d9a93f5bc0f8"]:::atlasCategory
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
        job_release_yml_published["release.yml#published"]:::atlasJob
        job_release_yml_release_please["release.yml#release-please"]:::atlasJob
        job_tests_yml_coveralls["tests.yml#coveralls"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_production["production"]:::atlasTarget
    end
    job_release_yml_published -->|DEPLOYS_TO| env_production
    mod_d7615b30_e23c_4a8a_b3db_d9a93f5bc0f8 -->|BUILT_BY| job_tests_yml_coveralls
    mod_d7615b30_e23c_4a8a_b3db_d9a93f5bc0f8 -->|PACKAGED_BY| art_lcov_info
    mod_packages_mcp_server_supabase -->|BUILT_BY| job_auto_approve_management_api_types_yml_approve_and_merge
    mod_packages_mcp_server_supabase -->|BUILT_BY| job_check_management_api_types_yml_check
    mod_packages_mcp_server_supabase -->|BUILT_BY| job_publish_preview_yml_preview
    mod_packages_mcp_server_supabase -->|DEPLOYED_BY| job_release_yml_release_please
    mod_packages_mcp_utils -->|BUILT_BY| job_publish_preview_yml_preview
    mod_packages_mcp_utils -->|DEPLOYED_BY| job_release_yml_release_please
```

- `release.yml#published` (ci_job) --[DEPLOYS_TO]--> `production` (environment)
- `d7615b30-e23c-4a8a-b3db-d9a93f5bc0f8` (code_module) --[BUILT_BY]--> `tests.yml#coveralls` (ci_job)
- `d7615b30-e23c-4a8a-b3db-d9a93f5bc0f8` (code_module) --[PACKAGED_BY]--> `lcov.info` (container)
- `packages/mcp-server-supabase` (code_module) --[BUILT_BY]--> `auto-approve-management-api-types.yml#approve-and-merge` (ci_job)
- `packages/mcp-server-supabase` (code_module) --[BUILT_BY]--> `check-management-api-types.yml#check` (ci_job)
- `packages/mcp-server-supabase` (code_module) --[BUILT_BY]--> `publish-preview.yml#preview` (ci_job)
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
  pipeline_root(["supabase/mcp (10 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (5 workflows · 8 jobs)"]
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
    subgraph sg_wf_3_Label_Team_PRs_for_AI_Review["Label Team PRs for AI Review (1 jobs)"]
      direction TB
      wf_3_Label_Team_PRs_for_AI_Review(["Trigger: Label Team PRs for AI Review"]):::atlasWorkflow
      job_3_label["label"]:::atlasJob
      wf_3_Label_Team_PRs_for_AI_Review --> job_3_label
    end
    pipeline_root --> wf_3_Label_Team_PRs_for_AI_Review
    subgraph sg_wf_7_Tests["Tests (4 jobs)"]
      direction TB
      wf_7_Tests(["Trigger: Tests"]):::atlasWorkflow
      job_7_test["test"]:::atlasJob
      job_7_e2e["e2e"]:::atlasJob
      job_7_ui_test["ui-test"]:::atlasJob
      wf_7_Tests --> job_7_test
      wf_7_Tests --> job_7_e2e
      wf_7_Tests --> job_7_ui_test
    end
    pipeline_root --> wf_7_Tests
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_4_Publish_preview["Publish preview (1 jobs)"]
      direction TB
      wf_4_Publish_preview(["Trigger: Publish preview"]):::atlasWorkflow
      job_4_preview["preview"]:::atlasJob
      wf_4_Publish_preview --> job_4_preview
    end
    pipeline_root --> wf_4_Publish_preview
    subgraph sg_wf_5_Release["Release (2 jobs)"]
      direction TB
      wf_5_Release(["Trigger: Release"]):::atlasWorkflow
      job_5_release_please["release-please"]:::atlasJob
      job_5_published["published"]:::atlasJob
      wf_5_Release --> job_5_release_please
      job_5_release_please --> job_5_published
    end
    pipeline_root --> wf_5_Release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_6_Sync_Management_API_Types["Sync Management API Types (1 jobs)"]
      direction TB
      wf_6_Sync_Management_API_Types(["Trigger: Sync Management API Types"]):::atlasWorkflow
      job_6_sync["sync"]:::atlasJob
      wf_6_Sync_Management_API_Types --> job_6_sync
    end
    pipeline_root --> wf_6_Sync_Management_API_Types
    subgraph sg_wf_9_Close_community_PRs_without_a_linked_issue["Close community PRs without a linked issue (1 jobs)"]
      direction TB
      wf_9_Close_community_PRs_without_a_linked_issue(["Trigger: Close community PRs without a linked issue"]):::atlasWorkflow
      job_9_check["check"]:::atlasJob
      wf_9_Close_community_PRs_without_a_linked_issue --> job_9_check
    end
    pipeline_root --> wf_9_Close_community_PRs_without_a_linked_issue
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_8_Validate_community_issues["Validate community issues (1 jobs)"]
      direction TB
      wf_8_Validate_community_issues(["Trigger: Validate community issues"]):::atlasWorkflow
      job_8_validate["validate"]:::atlasJob
      wf_8_Validate_community_issues --> job_8_validate
    end
    pipeline_root --> wf_8_Validate_community_issues
  end
```
