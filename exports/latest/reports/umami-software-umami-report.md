---
title: Architecture — umami-software/umami
description: Arc42 and Pipeline report for umami-software/umami
---

# Repository Architecture Analysis: umami-software/umami

## Metadata
- **SHA**: `71b7be542490e6b7b342e4cf6873af592fbc1833`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.75
- **avg_cyclomatic_complexity**: 3.22
- **component_count**: 613
- **dead_code_count**: 4
- **dead_code_symbols**: 4 entry(ies)
- **duplication_pct**: 89.54
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 1559
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 190526
- **max_cognitive_complexity**: 105
- **max_cyclomatic_complexity**: 110
- **sloc**: 162746
- **test_file_count**: 267

# Architecture: umami-software/umami

## Context
- **Repository**: `umami-software/umami`
- **SHA**: `71b7be542490e6b7b342e4cf6873af592fbc1833`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — umami-software/umami
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["umami-software/umami (613 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (606)"]
      direction TB
      dir_0_src["src (606)"]:::atlasCategory
      sub_0_0_app["app (488)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_app
      sub_0_1_components["components (116)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_components
      sub_0_2_lib["lib (2)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_lib
    end
    repo_root --> dir_0_src
    dir_1_packages["packages (4)"]:::atlasCategory
    repo_root --> dir_1_packages
    dir_2__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_2__root_
    dir_3_scripts["scripts (1)"]:::atlasCategory
    repo_root --> dir_3_scripts
    dir_4_tests["tests (1)"]:::atlasCategory
    repo_root --> dir_4_tests
    sub_0_0_app -.->|"5 deps"| sub_0_1_components
```

## Component Details

Showing top 60 representative components out of 613 across 5 module group(s):

- **Module `src`** (606 components — UI_COMPONENT: 444, API_ROUTE: 160, SERVICE: 2)
- **Module `packages`** (4 components — MODULE: 2, SERVICE: 2)
- **Module `(root)`** (1 components — MODULE: 1)
- **Module `scripts`** (1 components — SERVICE: 1)
- **Module `tests`** (1 components — SERVICE: 1)

- **Revenue** (`src/app/(main)/websites/[websiteId]/(reports)/revenue/Revenue.tsx`): UI_COMPONENT (deps: BoardRevenueChart, BoardRevenueMetricsBar, BoardRevenueMetricsTable, RevenueChart, RevenueMetricsBar, RevenueMetricsTable (+2 more))
- **PreferenceSettings** (`src/app/(main)/settings/preferences/PreferenceSettings.tsx`): UI_COMPONENT (deps: DateRangeSetting, LanguageSetting, ThemeSetting, TimeFormatSetting, TimezoneSetting, VersionSetting)
- **SessionProfile** (`src/app/(main)/websites/[websiteId]/sessions/SessionProfile.tsx`): UI_COMPONENT (deps: SessionActivity, SessionData, SessionDeleteButton, SessionInfo, SessionReplaysDataTable, SessionStats)
- **WebsitePage** (`src/app/(main)/websites/[websiteId]/WebsitePage.tsx`): UI_COMPONENT (deps: AnnotationsButton, AnnotationsModal, WebsiteChart, WebsiteControls, WebsiteMetricsBar, WebsitePanels)
- **WebsiteShareForm** (`src/app/(main)/websites/[websiteId]/settings/WebsiteShareForm.tsx`): UI_COMPONENT (deps: BoardSharesTable, ShareEditForm, SharedSharesTable, SharesTable, SimpleShareEditForm, SimpleSharesTable)
- **RealtimePage** (`src/app/(main)/websites/[websiteId]/realtime/RealtimePage.tsx`): UI_COMPONENT (deps: RealtimeCountries, RealtimeHeader, RealtimeLog, RealtimePaths, RealtimeReferrers)
- **TeamSettings** (`src/app/(main)/teams/[teamId]/TeamSettings.tsx`): UI_COMPONENT (deps: TeamEditForm, TeamManage, TeamMembersDataTable, TeamTwoFactorSettings, TeamsMemberAddButton)
- **WebsiteSettings** (`src/app/(main)/websites/[websiteId]/settings/WebsiteSettings.tsx`): UI_COMPONENT (deps: WebsiteData, WebsiteEditForm, WebsiteReplaySettings, WebsiteShareForm, WebsiteTrackingCode)
- **ErrorIssuePage** (`src/app/(main)/websites/[websiteId]/errors/[issueId]/ErrorIssuePage.tsx`): UI_COMPONENT (deps: ErrorFilters, ErrorStats, SessionModal, WebsiteControls)
- **EventsPage** (`src/app/(main)/websites/[websiteId]/events/EventsPage.tsx`): UI_COMPONENT (deps: BoardEventProperties, EventProperties, EventsDataTable, EventsMetricsBar)
- **FunnelMaximizeButton** (`src/app/(main)/websites/[websiteId]/(reports)/funnels/FunnelExpandedView.tsx`): UI_COMPONENT (deps: ConversionChart, FunnelBreakdown, FunnelChart, FunnelStepLabel)
- **GoogleAdsPage** (`src/app/(main)/websites/[websiteId]/google-ads/GoogleAdsPage.tsx`): UI_COMPONENT (deps: AdsConnectionSelect, GoogleAdsChart, GoogleAdsConversionsTable, GoogleAdsTable)
- **ReplaysDataTable** (`src/app/(main)/websites/[websiteId]/replays/ReplaysDataTable.tsx`): UI_COMPONENT (deps: ReplayFilterButton, ReplaysTable, SavedReplaysTable, SessionReplaysTable)
- **ReplaysPage** (`src/app/(main)/websites/[websiteId]/replays/ReplaysPage.tsx`): UI_COMPONENT (deps: ReplayModal, ReplaysDataTable, SavedReplaysDataTable, SessionReplaysDataTable)
- **SessionsPage** (`src/app/(main)/websites/[websiteId]/sessions/SessionsPage.tsx`): UI_COMPONENT (deps: RevenueSessionsDataTable, SessionModal, SessionProperties, SessionsDataTable)
- **WebsitesPage** (`src/app/(main)/websites/WebsitesPage.tsx`): UI_COMPONENT (deps: AdminWebsitesDataTable, TeamWebsitesDataTable, WebsiteAddButton, WebsitesDataTable)
- **BoardComponentSelect** (`src/app/(main)/boards/[boardId]/BoardComponentSelect.tsx`): UI_COMPONENT (deps: BoardComponentRenderer, BoardEventPropertyField, CATEGORIES)
- **BoardDesignPage** (`src/app/(main)/boards/[boardId]/BoardEditPage.tsx`): UI_COMPONENT (deps: BoardControls, BoardDesignHeader, BoardEditBody)
- **BoardEditColumn** (`src/app/(main)/boards/[boardId]/BoardEditColumn.tsx`): UI_COMPONENT (deps: BoardComponentRenderer, BoardComponentSelect, CATEGORIES)
- **BoardViewColumn** (`src/app/(main)/boards/[boardId]/BoardViewColumn.tsx`): UI_COMPONENT (deps: BoardComponentRenderer, BoardEntityBadge, CATEGORIES)
- **BoardViewPage** (`src/app/(main)/boards/[boardId]/BoardViewPage.tsx`): UI_COMPONENT (deps: BoardControls, BoardViewBody, BoardViewHeader)
- **BoardsTable** (`src/app/(main)/boards/BoardsTable.tsx`): UI_COMPONENT (deps: BoardDeleteButton, BoardDesignButton, BoardEditButton)
- **BreakdownPage** (`src/app/(main)/websites/[websiteId]/(reports)/breakdown/BreakdownPage.tsx`): UI_COMPONENT (deps: Breakdown, FunnelBreakdown, GoalBreakdown)
- **ErrorsPage** (`src/app/(main)/websites/[websiteId]/errors/ErrorsPage.tsx`): UI_COMPONENT (deps: ErrorFilters, ErrorStats, WebsiteControls)
- **FunnelsPage** (`src/app/(main)/websites/[websiteId]/(reports)/funnels/FunnelsPage.tsx`): UI_COMPONENT (deps: BoardFunnel, Funnel, FunnelAddButton)
- **GoalMaximizeButton** (`src/app/(main)/websites/[websiteId]/(reports)/goals/GoalExpandedView.tsx`): UI_COMPONENT (deps: ConversionChart, FunnelChart, GoalBreakdown)
- **GoalsPage** (`src/app/(main)/websites/[websiteId]/(reports)/goals/GoalsPage.tsx`): UI_COMPONENT (deps: BoardGoal, Goal, GoalAddButton)
- **UserPage** (`src/app/(main)/admin/users/[userId]/UserPage.tsx`): UI_COMPONENT (deps: UserContext, UserProvider, UserSettings)
- **UserSettings** (`src/app/(main)/admin/users/[userId]/UserSettings.tsx`): UI_COMPONENT (deps: UserEditForm, UserTwoFactorSettings, UserWebsites)
- **WebsiteData** (`src/app/(main)/websites/[websiteId]/settings/WebsiteData.tsx`): UI_COMPONENT (deps: WebsiteDeleteForm, WebsiteResetForm, WebsiteTransferForm)
- **WebsitesDataTable** (`src/app/(main)/websites/WebsitesDataTable.tsx`): UI_COMPONENT (deps: AdminWebsitesTable, TeamWebsitesTable, WebsitesTable)
- **AdminTeamsPage** (`src/app/(main)/admin/teams/AdminTeamsPage.tsx`): UI_COMPONENT (deps: AdminTeamsDataTable, TeamsAddButton)
- **AnnotationsModal** (`src/app/(main)/websites/[websiteId]/annotations/AnnotationsModal.tsx`): UI_COMPONENT (deps: AnnotationDeleteButton, AnnotationEditForm)
- **ApiKeysPage** (`src/app/(main)/settings/api-keys/ApiKeysPage.tsx`): UI_COMPONENT (deps: ApiKeyAddButton, ApiKeysTable)
- **BoardShareDialog** (`src/app/(main)/boards/[boardId]/BoardShareDialog.tsx`): UI_COMPONENT (deps: BoardShareCreateForm, BoardSharesTable)
- **BoardViewHeader** (`src/app/(main)/boards/[boardId]/BoardViewHeader.tsx`): UI_COMPONENT (deps: BoardCloneButton, BoardEntityBadge)
- **BoardsPage** (`src/app/(main)/boards/BoardsPage.tsx`): UI_COMPONENT (deps: BoardAddButton, BoardsDataTable)
- **CohortsDataTable** (`src/app/(main)/websites/[websiteId]/cohorts/CohortsDataTable.tsx`): UI_COMPONENT (deps: CohortAddButton, CohortsTable)
- **DashboardEditPage** (`src/app/(main)/dashboard/DashboardEditPage.tsx`): UI_COMPONENT (deps: DashboardEditHeader, DashboardProvider)
- **DashboardViewPage** (`src/app/(main)/dashboard/DashboardViewPage.tsx`): UI_COMPONENT (deps: DashboardProvider, DashboardViewHeader)
- **Funnel** (`src/app/(main)/websites/[websiteId]/(reports)/funnels/Funnel.tsx`): UI_COMPONENT (deps: FunnelEditForm, FunnelMaximizeButton)
- **Goal** (`src/app/(main)/websites/[websiteId]/(reports)/goals/Goal.tsx`): UI_COMPONENT (deps: GoalEditForm, GoalMaximizeButton)
- **LinkAddButton** (`src/app/(main)/links/LinkAddButton.tsx`): UI_COMPONENT (deps: LinkEditForm, LinksUpgradePlaceholder)
- **LinksPage** (`src/app/(main)/links/LinksPage.tsx`): UI_COMPONENT (deps: LinkAddButton, LinksUpgradePlaceholder)
- **LinksTable** (`src/app/(main)/links/LinksTable.tsx`): UI_COMPONENT (deps: LinkDeleteButton, LinkEditButton)
- **MobileNav** (`src/app/(main)/MobileNav.tsx`): UI_COMPONENT (deps: AdminNav, SettingsNav)
- **PixelsPage** (`src/app/(main)/pixels/PixelsPage.tsx`): UI_COMPONENT (deps: PixelAddButton, PixelsDataTable)
- **PixelsTable** (`src/app/(main)/pixels/PixelsTable.tsx`): UI_COMPONENT (deps: PixelDeleteButton, PixelEditButton)
- **ReplayPlayback** (`src/app/(main)/websites/[websiteId]/replays/[replayId]/ReplayPlayback.tsx`): UI_COMPONENT (deps: ReplayPlayer, ReplaySaveForm)
- **SearchConsolePage** (`src/app/(main)/websites/[websiteId]/search-console/SearchConsolePage.tsx`): UI_COMPONENT (deps: SearchConsoleChart, SearchConsoleTable)
- **SegmentsDataTable** (`src/app/(main)/websites/[websiteId]/segments/SegmentsDataTable.tsx`): UI_COMPONENT (deps: SegmentAddButton, SegmentsTable)
- **SessionProperties** (`src/app/(main)/websites/[websiteId]/sessions/SessionProperties.tsx`): UI_COMPONENT (deps: SessionDataPivotTable, SessionPropertyChart)
- **SessionReplaysDataTable** (`src/app/(main)/websites/[websiteId]/sessions/SessionReplaysDataTable.tsx`): UI_COMPONENT (deps: ReplayPlayback, SessionReplaysTable)
- **ShareEditButton** (`src/app/(main)/websites/[websiteId]/settings/ShareEditButton.tsx`): UI_COMPONENT (deps: ShareEditForm, SimpleShareEditForm)
- **SharePage** (`src/app/share/[slug]/[[...path]]/SharePage.tsx`): UI_COMPONENT (deps: ShareFooter, ShareNav)
- **SharesTable** (`src/app/(main)/websites/[websiteId]/settings/SharesTable.tsx`): UI_COMPONENT (deps: ShareEditForm, SimpleShareEditForm)
- **SimpleSharesTable** (`src/components/share/SimpleSharesTable.tsx`): UI_COMPONENT (deps: SharedSharesTable, SimpleShareEditButton)
- **TeamMembersTable** (`src/app/(main)/teams/[teamId]/TeamMembersTable.tsx`): UI_COMPONENT (deps: TeamMemberEditButton, TeamMemberRemoveButton)
- **TeamsDataTable** (`src/app/(main)/teams/TeamsDataTable.tsx`): UI_COMPONENT (deps: AdminTeamsTable, TeamsTable)
- **TeamsHeader** (`src/app/(main)/teams/TeamsHeader.tsx`): UI_COMPONENT (deps: TeamsAddButton, TeamsJoinButton)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (45.97/100)
- **Technical Debt Score**: 54.03
- **Estimated Remediation Effort**: 106.92h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 41.12 | 0.20 | avg_cc=3.22, max_cc=110, duplication=89.54%, dead_code=4 |
| Dependency Health | `A` | 99.64 | 0.15 | dependencies=1253, outdated=0, vulnerable=9, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=2.75, max_cognitive=105, fitness_violations=3, oversized_files=10 |
| Pipeline Health | `F` | 45.00 | 0.15 | workflows=5, operational_antipatterns=7, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=15, secrets=8, pipeline_security_findings=11 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (89.54) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (105.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (110.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@umami/api-client** (`packages/api-client`, react_ts_js, pnpm)
- **@umami/mcp** (`packages/mcp`, react_ts_js, pnpm) -> internal deps: `@umami/api-client`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1253 | **Vulnerabilities**: 15 | **Secrets**: 8

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67xj-gfww-g738`** `postcss-selector-parser` `7.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9j36-46c5-8qff`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f763-mv98-7rv9`** `mysql2` `3.24.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vp56-6g26-6827`** `node-fetch` `3.2.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-w3gc-668g-rf8f`** `cross-spawn` `6.0.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3gc-668g-rf8f`** `cross-spawn` `7.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wp8c-jm64-5g84`** `parse5` `8.0.1` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `public/intl/messages/ja-JP.json:491` (`"password-change-required": "アカウン***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `public/intl/messages/ja-JP.json:543` (`"api-key-created": "今すぐA***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/lib/auth.test.ts:122` (`const API_KEY = 'umam***REDACTED***';`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/lib/auth.test.ts:315` (`const systemUserPasswordHash = '$2b$***REDACTED***';`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/lib/password.test.ts:42` (`password: '$2b$***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/lib/password.test.ts:56` (`password: '$2b$***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/lib/password.test.ts:69` (`password: '$2b$***REDACTED***',`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/lib/password.ts:5` (`const SYSTEM_USER_PASSWORD_HASH = '$2b$***REDACTED***';`)

### Inventory Sample
- `@biomejs/biome` `2.6.8` (npm, `package.json`)
- `@biomejs/biome` `2.6.8` (npm, `pnpm-lock.yaml`)
- `@clickhouse/client` `1.25.0` (npm, `package.json`)
- `@clickhouse/client` `1.25.0` (npm, `pnpm-lock.yaml`)
- `@dicebear/core` `10.7.0` (npm, `package.json`)
- `@dicebear/core` `10.7.0` (npm, `pnpm-lock.yaml`)
- `@dicebear/styles` `10.6.0` (npm, `package.json`)
- `@dicebear/styles` `10.6.0` (npm, `pnpm-lock.yaml`)
- `@eloqnt/cli` `0.6.33` (npm, `package.json`)
- `@eloqnt/cli` `0.6.33` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/client` `2.3.1` (npm, `packages/mcp/package.json`)
- `@modelcontextprotocol/client` `2.3.1` (npm, `pnpm-lock.yaml`)
- `@modelcontextprotocol/server` `2.3.1` (npm, `packages/mcp/package.json`)
- `@modelcontextprotocol/server` `2.3.1` (npm, `pnpm-lock.yaml`)
- `@netlify/plugin-nextjs` `5.16.8` (npm, `package.json`)
- `@netlify/plugin-nextjs` `5.16.8` (npm, `pnpm-lock.yaml`)
- `@playwright/test` `1.65.1` (npm, `package.json`)
- `@playwright/test` `1.65.1` (npm, `pnpm-lock.yaml`)
- `@prisma/adapter-pg` `7.10.1` (npm, `package.json`)
- `@prisma/adapter-pg` `7.10.1` (npm, `pnpm-lock.yaml`)
- `@prisma/client` `7.10.1` (npm, `package.json`)
- `@prisma/client` `7.10.1` (npm, `pnpm-lock.yaml`)
- `@prisma/extension-read-replicas` `0.5.0` (npm, `package.json`)
- `@prisma/extension-read-replicas` `0.5.0` (npm, `pnpm-lock.yaml`)
- `@rollup/plugin-commonjs` `29.0.3` (npm, `package.json`)
- `@rollup/plugin-commonjs` `29.0.3` (npm, `pnpm-lock.yaml`)
- `@rollup/plugin-node-resolve` `16.0.3` (npm, `package.json`)
- `@rollup/plugin-node-resolve` `16.0.3` (npm, `pnpm-lock.yaml`)
- `@rollup/plugin-replace` `6.0.3` (npm, `package.json`)
- `@rollup/plugin-replace` `6.0.3` (npm, `pnpm-lock.yaml`)
- ... (+1223 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_6caf9371_84ec_4af6_8680_488925e7e57c["6caf9371-84ec-4af6-8680-488925e7e57c"]:::atlasCategory
        mod_packages_api_client["packages/api-client"]:::atlasCategory
        mod_packages_mcp["packages/mcp"]:::atlasCategory
        mod_tests_api["tests/api"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_docker_compose_test_yml["docker-compose.test.yml"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_cd_yml_build["cd.yml#build"]:::atlasJob
    end
    mod_6caf9371_84ec_4af6_8680_488925e7e57c -->|DEPLOYED_BY| job_cd_yml_build
    mod_6caf9371_84ec_4af6_8680_488925e7e57c -->|PACKAGED_BY| art_Dockerfile
    mod_6caf9371_84ec_4af6_8680_488925e7e57c -->|PACKAGED_BY| art_docker_compose_test_yml
    mod_6caf9371_84ec_4af6_8680_488925e7e57c -->|PACKAGED_BY| art_docker_compose_yml
    mod_packages_api_client -->|PACKAGED_BY| art_Dockerfile
    mod_packages_mcp -->|PACKAGED_BY| art_Dockerfile
    mod_tests_api -->|PACKAGED_BY| art_Dockerfile
    mod_tests_api -->|PACKAGED_BY| art_docker_compose_test_yml
    mod_tests_api -->|PACKAGED_BY| art_docker_compose_yml
    art_Dockerfile -->|BUILT_BY| job_cd_yml_build
```

- `6caf9371-84ec-4af6-8680-488925e7e57c` (code_module) --[DEPLOYED_BY]--> `cd.yml#build` (ci_job)
- `6caf9371-84ec-4af6-8680-488925e7e57c` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `6caf9371-84ec-4af6-8680-488925e7e57c` (code_module) --[PACKAGED_BY]--> `docker-compose.test.yml` (container)
- `6caf9371-84ec-4af6-8680-488925e7e57c` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `packages/api-client` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `packages/mcp` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `tests/api` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `tests/api` (code_module) --[PACKAGED_BY]--> `docker-compose.test.yml` (container)
- `tests/api` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `Dockerfile` (container) --[BUILT_BY]--> `cd.yml#build` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — umami-software/umami
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["umami-software/umami (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_Create_docker_images__cloud_["Create docker images (cloud) (1 jobs)"]
      direction TB
      wf_0_Create_docker_images__cloud_(["Trigger: Create docker images (cloud)"]):::atlasWorkflow
      job_0_build["build"]:::atlasJob
      wf_0_Create_docker_images__cloud_ --> job_0_build
    end
    pipeline_root --> wf_0_Create_docker_images__cloud_
    subgraph sg_wf_2_Node_js_CI["Node.js CI (1 jobs)"]
      direction TB
      wf_2_Node_js_CI(["Trigger: Node.js CI"]):::atlasWorkflow
      job_2_build["build"]:::atlasJob
      wf_2_Node_js_CI --> job_2_build
    end
    pipeline_root --> wf_2_Node_js_CI
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Create_docker_images["Create docker images (1 jobs)"]
      direction TB
      wf_1_Create_docker_images(["Trigger: Create docker images"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      wf_1_Create_docker_images --> job_1_build
    end
    pipeline_root --> wf_1_Create_docker_images
    subgraph sg_wf_3_Gitleaks["Gitleaks (1 jobs)"]
      direction TB
      wf_3_Gitleaks(["Trigger: Gitleaks"]):::atlasWorkflow
      job_3_scan["scan"]:::atlasJob
      wf_3_Gitleaks --> job_3_scan
    end
    pipeline_root --> wf_3_Gitleaks
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_Close_stale_issues["Close stale issues (1 jobs)"]
      direction TB
      wf_4_Close_stale_issues(["Trigger: Close stale issues"]):::atlasWorkflow
      job_4_stale["stale"]:::atlasJob
      wf_4_Close_stale_issues --> job_4_stale
    end
    pipeline_root --> wf_4_Close_stale_issues
  end
```
