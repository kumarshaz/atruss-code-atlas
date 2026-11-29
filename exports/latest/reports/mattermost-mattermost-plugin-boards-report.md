---
title: Architecture — mattermost/mattermost-plugin-boards
description: Arc42 and Pipeline report for mattermost/mattermost-plugin-boards
---

# Repository Architecture Analysis: mattermost/mattermost-plugin-boards

## Metadata
- **SHA**: `d046f7cd63095e8458155cae86c1526398b71c91`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.91
- **avg_cyclomatic_complexity**: 3.59
- **component_count**: 95
- **dead_code_count**: 60
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 85.82
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 596
- **fitness_passed**: False
- **fitness_violation_count**: 9
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 72977
- **max_cognitive_complexity**: 151
- **max_cyclomatic_complexity**: 92
- **sloc**: 60160
- **test_file_count**: 418

# Architecture: mattermost/mattermost-plugin-boards

## Context
- **Repository**: `mattermost/mattermost-plugin-boards`
- **SHA**: `d046f7cd63095e8458155cae86c1526398b71c91`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-plugin-boards
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["mattermost/mattermost-plugin-boards (95 components)"]):::atlasRoot
    subgraph sg_dir_0_webapp["webapp (93)"]
      direction TB
      dir_0_webapp["webapp (93)"]:::atlasCategory
      sub_0_0_src["src (92)"]:::atlasWorkflow
      dir_0_webapp --> sub_0_0_src
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_webapp --> sub_0_1__module_root_
    end
    repo_root --> dir_0_webapp
    dir_1_e2e["e2e (2)"]:::atlasCategory
    repo_root --> dir_1_e2e
    sub_0_0_src -.->|"2 deps"| dir_1_e2e
```

## Component Details

Showing top 60 representative components out of 95 across 2 module group(s):

- **Module `webapp`** (93 components — UI_COMPONENT: 89, SERVICE: 3, MODULE: 1)
- **Module `e2e`** (2 components — MODULE: 1, UI_COMPONENT: 1)

- **ClassForManageCategoriesTourStep** (`webapp/src/components/sidebar/sidebarCategory.tsx`): UI_COMPONENT (deps: BoardIcon, CalculationOptions, ChevronDown, ChevronRight, CompassIcon, ConfirmationDialogBox (+13 more))
- **ShareBoardDialog** (`webapp/src/components/shareBoard/shareBoard.tsx`): UI_COMPONENT (deps: BoardIcon, CompassIcon, ConfirmationDialogBox, FlashMessages, Globe, KeyCodes (+10 more))
- **OnboardingBoardTitle** (`webapp/src/components/cardDetail/cardDetail.tsx`): UI_COMPONENT (deps: BoardIcon, CardDetailContext, CardDetailProvider, CardIcon, CardSkeleton, CompassIcon (+8 more))
- **OnboardingCardTitle** (`webapp/src/components/cardDetail/cardDetail.tsx`): UI_COMPONENT (deps: BoardIcon, CardDetailContext, CardDetailProvider, CardIcon, CardSkeleton, CompassIcon (+8 more))
- **CardActionsMenu** (`webapp/src/components/cardActionsMenu/cardActionsMenu.tsx`): UI_COMPONENT (deps: DeleteIcon, DuplicateIcon, FlashMessages, KeyCodes, LinkIcon, SYSTEM_ADMIN_ROLE (+5 more))
- **OnboardingCardClassName** (`webapp/src/components/kanban/kanbanCard.tsx`): UI_COMPONENT (deps: BoardIcon, CardActionsMenu, CardIcon, ConfirmationDialogBox, KeyCodes, SYSTEM_ADMIN_ROLE (+5 more))
- **BoardsUnfurl** (`webapp/src/components/boardsUnfurl/boardsUnfurl.tsx`): UI_COMPONENT (deps: BoardIcon, CardIcon, KeyCodes, OctoClient, SYSTEM_ADMIN_ROLE, ShowFullName (+4 more))
- **ContentElement** (`webapp/src/components/content/contentElement.tsx`): UI_COMPONENT (deps: CardDetailContext, CardDetailProvider, KeyCodes, SYSTEM_ADMIN_ROLE, ShowFullName, ShowNicknameFullName (+2 more))
- **KanbanColumnHeader** (`webapp/src/components/kanban/kanbanColumnHeader.tsx`): UI_COMPONENT (deps: AddIcon, BoardIcon, CalculationOptions, CardIcon, DeleteIcon, HideIcon (+2 more))
- **OctoClient** (`webapp/src/octoClient.ts`): SERVICE (deps: BoardIcon, KeyCodes, SYSTEM_ADMIN_ROLE, ShowFullName, ShowNicknameFullName, ShowUsername (+2 more))
- **EmptyResults** (`webapp/src/components/searchDialog/searchDialog.tsx`): UI_COMPONENT (deps: KeyCodes, SYSTEM_ADMIN_ROLE, Search, ShowFullName, ShowNicknameFullName, ShowUsername (+1 more))
- **EmptySearch** (`webapp/src/components/searchDialog/searchDialog.tsx`): UI_COMPONENT (deps: KeyCodes, SYSTEM_ADMIN_ROLE, Search, ShowFullName, ShowNicknameFullName, ShowUsername (+1 more))
- **WSClient** (`webapp/src/wsclient.ts`): SERVICE (deps: BoardIcon, KeyCodes, SYSTEM_ADMIN_ROLE, ShowFullName, ShowNicknameFullName, ShowUsername (+1 more))
- **DeleteBoardDialog** (`webapp/src/components/sidebar/deleteBoardDialog.tsx`): UI_COMPONENT (deps: KeyCodes, SYSTEM_ADMIN_ROLE, ShowFullName, ShowNicknameFullName, ShowUsername, TEAM_ADMIN_ROLE)
- **KanbanCalculationOptions** (`webapp/src/components/kanban/calculation/calculationOptions.tsx`): UI_COMPONENT (deps: BoardIcon, CalculationOptions, Options, OptionsIcon)
- **KanbanHiddenColumnItem** (`webapp/src/components/kanban/kanbanHiddenColumnItem.tsx`): UI_COMPONENT (deps: BoardIcon, CardIcon, ShowIcon)
- **KeyCodes** (`webapp/src/utils.ts`): UI_COMPONENT (deps: BoardIcon, CardIcon, WSClient)
- **SYSTEM_ADMIN_ROLE** (`webapp/src/utils.ts`): UI_COMPONENT (deps: BoardIcon, CardIcon, WSClient)
- **ShowFullName** (`webapp/src/utils.ts`): UI_COMPONENT (deps: BoardIcon, CardIcon, WSClient)
- **ShowNicknameFullName** (`webapp/src/utils.ts`): UI_COMPONENT (deps: BoardIcon, CardIcon, WSClient)
- **ShowUsername** (`webapp/src/utils.ts`): UI_COMPONENT (deps: BoardIcon, CardIcon, WSClient)
- **TEAM_ADMIN_ROLE** (`webapp/src/utils.ts`): UI_COMPONENT (deps: BoardIcon, CardIcon, WSClient)
- **TableCalculationOptions** (`webapp/src/components/table/calculation/tableCalculationOptions.tsx`): UI_COMPONENT (deps: CalculationOptions, Options, OptionsIcon)
- **CalculationOptions** (`webapp/src/components/calculations/options.tsx`): UI_COMPONENT (deps: BoardIcon, ChevronUp)
- **CardDetailContext** (`webapp/src/components/cardDetail/cardDetailContext.tsx`): UI_COMPONENT (deps: CardIcon, OctoClient)
- **CardDetailProvider** (`webapp/src/components/cardDetail/cardDetailContext.tsx`): UI_COMPONENT (deps: CardIcon, OctoClient)
- **Options** (`webapp/src/components/calculations/options.tsx`): UI_COMPONENT (deps: BoardIcon, ChevronUp)
- **AddIcon** (`webapp/src/widgets/icons/add.tsx`): UI_COMPONENT (deps: CompassIcon)
- **AlertIcon** (`webapp/src/widgets/icons/alert.tsx`): UI_COMPONENT (deps: CompassIcon)
- **Apps** (`webapp/src/widgets/icons/apps.tsx`): UI_COMPONENT (deps: CompassIcon)
- **BrokenFile** (`webapp/src/widgets/icons/brokenFile.tsx`): UI_COMPONENT (deps: CompassIcon)
- **Check** (`webapp/src/widgets/icons/checkIcon.tsx`): UI_COMPONENT (deps: CompassIcon)
- **ChevronDown** (`webapp/src/widgets/icons/chevronDown.tsx`): UI_COMPONENT (deps: CompassIcon)
- **ChevronRight** (`webapp/src/widgets/icons/chevronRight.tsx`): UI_COMPONENT (deps: CompassIcon)
- **ChevronUp** (`webapp/src/widgets/icons/chevronUp.tsx`): UI_COMPONENT (deps: CompassIcon)
- **CloseCircle** (`webapp/src/widgets/icons/closeCircle.tsx`): UI_COMPONENT (deps: CompassIcon)
- **CloseIcon** (`webapp/src/widgets/icons/close.tsx`): UI_COMPONENT (deps: CompassIcon)
- **CreateNewFolder** (`webapp/src/widgets/icons/newFolder.tsx`): UI_COMPONENT (deps: CompassIcon)
- **DeleteIcon** (`webapp/src/widgets/icons/delete.tsx`): UI_COMPONENT (deps: CompassIcon)
- **DropdownIcon** (`webapp/src/widgets/icons/dropdown.tsx`): UI_COMPONENT (deps: CompassIcon)
- **DuplicateIcon** (`webapp/src/widgets/icons/duplicate.tsx`): UI_COMPONENT (deps: CompassIcon)
- **EditIcon** (`webapp/src/widgets/icons/edit.tsx`): UI_COMPONENT (deps: CompassIcon)
- **Editor** (`webapp/src/components/blocksEditor/editor.tsx`): UI_COMPONENT (deps: RootInput)
- **Folder** (`webapp/src/widgets/icons/folder.tsx`): UI_COMPONENT (deps: CompassIcon)
- **Globe** (`webapp/src/widgets/icons/globe.tsx`): UI_COMPONENT (deps: CompassIcon)
- **HandRight** (`webapp/src/widgets/icons/HandRight.tsx`): UI_COMPONENT (deps: CompassIcon)
- **HelpIcon** (`webapp/src/widgets/icons/help.tsx`): UI_COMPONENT (deps: CompassIcon)
- **HoveringContext** (`webapp/src/widgets/menu/subMenuOption.tsx`): UI_COMPONENT (deps: CompassIcon)
- **LinkIcon** (`webapp/src/widgets/icons/Link.tsx`): UI_COMPONENT (deps: CompassIcon)
- **LockOutline** (`webapp/src/widgets/icons/lockOutline.tsx`): UI_COMPONENT (deps: CompassIcon)
- **LogoIcon** (`webapp/src/widgets/icons/logo.tsx`): UI_COMPONENT (deps: CompassIcon)
- **MessageIcon** (`webapp/src/widgets/icons/message.tsx`): UI_COMPONENT (deps: CompassIcon)
- **OptionsIcon** (`webapp/src/widgets/icons/options.tsx`): UI_COMPONENT (deps: CompassIcon)
- **RandomIcon** (`webapp/src/widgets/icons/random.tsx`): UI_COMPONENT (deps: CompassIcon)
- **Search** (`webapp/src/widgets/icons/search.tsx`): UI_COMPONENT (deps: CompassIcon)
- **SettingsIcon** (`webapp/src/widgets/icons/settings.tsx`): UI_COMPONENT (deps: CompassIcon)
- **Update** (`webapp/src/widgets/icons/update.tsx`): UI_COMPONENT (deps: CompassIcon)
- **AccessDeniedIllustration** (`webapp/src/svg/access-denied-illustation.tsx`): UI_COMPONENT
- **BoardIcon** (`webapp/src/widgets/icons/board.tsx`): UI_COMPONENT
- **CalendarIcon** (`webapp/src/widgets/icons/calendar.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (42.48/100)
- **Technical Debt Score**: 57.52
- **Estimated Remediation Effort**: 370.04h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 27.64 | 0.20 | avg_cc=3.59, max_cc=92, duplication=85.82%, dead_code=60 |
| Dependency Health | `A` | 98.36 | 0.15 | dependencies=2289, outdated=0, vulnerable=75, has_lockfile=True |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=3.91, max_cognitive=151, fitness_violations=9, oversized_files=8 |
| Pipeline Health | `C` | 78.00 | 0.15 | workflows=6, operational_antipatterns=8, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=273, secrets=3, pipeline_security_findings=6 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (KeyCodes -> WSClient -> KeyCodes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (SYSTEM_ADMIN_ROLE -> WSClient -> SYSTEM_ADMIN_ROLE)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ShowFullName -> WSClient -> ShowFullName)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ShowNicknameFullName -> WSClient -> ShowNicknameFullName)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ShowUsername -> WSClient -> ShowUsername)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (TEAM_ADMIN_ROLE -> WSClient -> TEAM_ADMIN_ROLE)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (85.82) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (151.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (92.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2289 | **Vulnerabilities**: 273 | **Secrets**: 3

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2gqq-gqf2-x968`** `undici` `7.24.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2jfj-6hjv-fm6j`** `undici` `7.24.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `7.24.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2pr8-phx7-x9h3`** `protobufjs` `7.5.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vgq-wchc-25w7`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-32h7-7j94-8fc2`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20261105084351-243e3d013520` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3487-3j7c-7gwj`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20261105084351-243e3d013520` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35p6-xmwp-9g52`** `undici` `7.24.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.70.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g35-v53r-gpxc`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20261105084351-243e3d013520` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g43-6gmg-66jw`** `axios` `0.27.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3p68-rc4w-qgx5`** `axios` `0.27.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `5.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `5.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `5.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xpg-4rpp-hhhm`** `undici` `7.24.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-43fc-jf86-j433`** `axios` `0.27.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4487-j8r4-4g2f`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-44c6-4v22-4mhx`** `semver-regex` `2.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4528-x5fx-h6hg`** `joi` `17.13.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4642-5mcj-2rqw`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-474x-hrwr-fgx4`** `fast-xml-parser` `4.5.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4cwx-7wf7-3272`** `undici` `7.24.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4ghx-8jw8-p76q`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20261105084351-243e3d013520` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.10.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4qv8-2p9j-2685`** `undici` `7.24.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4v9v-hfq4-rm2v`** `webpack-dev-server` `4.15.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4v9v-hfq4-rm2v`** `webpack-dev-server` `4.11.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4vvj-4cpr-p986`** `webpack` `5.70.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4w7w-5xrc-9h26`** `undici` `7.24.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5v-gmq8-25ch`** `semver-regex` `2.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-525v-9gp9-w22h`** `node-forge` `1.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5375-pq7m-f5r2`** `@grpc/grpc-js` `1.14.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-55wc-3pg8-jfw6`** `undici` `7.24.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `launch-editor` `2.14.1` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `server/swagger/README.md:40` (`{"token":"abcd***REDACTED***"}`)
- **[HIGH] `ATRUSS-SEC-005`** at `webapp/i18n/ja.json:223` (`"RegistrationLink.confirmRegenerateToken": "実行する***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `webapp/i18n/ja.json:234` (`"ShareBoard.confirmRegenerateToken": "実行する***REDACTED***",`)

### Inventory Sample
- `github.com/Masterminds/squirrel` `1.5.4` (golang, `go.mod`)
- `github.com/go-sql-driver/mysql` `1.10.0` (golang, `go.mod`)
- `github.com/golang/mock` `1.6.0` (golang, `go.mod`)
- `github.com/gorilla/mux` `1.8.1` (golang, `go.mod`)
- `github.com/gorilla/websocket` `1.5.3` (golang, `go.mod`)
- `github.com/hashicorp/go-multierror` `1.1.1` (golang, `go.mod`)
- `github.com/krolaw/zipstream` `0.0.0-20180621105154-0a2661891f94` (golang, `go.mod`)
- `github.com/lib/pq` `1.12.3` (golang, `go.mod`)
- `github.com/mattermost/logr/v2` `2.0.25` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.5.1-0.20261105084351-243e3d013520` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/v8` `8.0.0-20261105084351-243e3d013520` (golang, `go.mod`)
- `github.com/mattermost/morph` `1.1.0` (golang, `go.mod`)
- `github.com/mattn/go-sqlite3` `2.0.3+incompatible` (golang, `go.mod`)
- `github.com/mgdelacroix/foundation` `0.0.0-20230510073833-0660207768ef` (golang, `go.mod`)
- `github.com/oklog/run` `1.2.0` (golang, `go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/prometheus/client_golang` `1.24.1` (golang, `go.mod`)
- `github.com/rivo/uniseg` `0.4.7` (golang, `go.mod`)
- `github.com/rudderlabs/analytics-go` `3.3.3+incompatible` (golang, `go.mod`)
- `github.com/sergi/go-diff` `1.3.1` (golang, `go.mod`)
- `github.com/spf13/viper` `1.21.0` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.12.1` (golang, `go.mod`)
- `github.com/wiggin77/merror` `1.0.5` (golang, `go.mod`)
- `gopkg.in/yaml.v3` `3.0.1` (golang, `go.mod`)
- `@draft-js-plugins/editor` `4.1.2` (npm, `webapp/package.json`)
- `@draft-js-plugins/editor` `4.1.4` (npm, `webapp/package-lock.json`)
- `@draft-js-plugins/emoji` `4.6.0` (npm, `webapp/package.json`)
- `@draft-js-plugins/emoji` `4.6.7` (npm, `webapp/package-lock.json`)
- `@draft-js-plugins/mention` `5.1.2` (npm, `webapp/package.json`)
- `@draft-js-plugins/mention` `5.3.0` (npm, `webapp/package-lock.json`)
- ... (+2259 more dependencies)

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
        mod_e2e["e2e"]:::atlasCategory
        mod_webapp["webapp"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__cursor_Dockerfile[".cursor/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_dist_fips["ci.yml#dist-fips"]:::atlasJob
        job_ci_yml_e2e["ci.yml#e2e"]:::atlasJob
        job_ci_yml_webapp_test["ci.yml#webapp-test"]:::atlasJob
    end
    mod__cursor -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e -->|BUILT_BY| job_ci_yml_e2e
    mod_webapp -->|BUILT_BY| job_ci_yml_dist_fips
    mod_webapp -->|BUILT_BY| job_ci_yml_e2e
    mod_webapp -->|BUILT_BY| job_ci_yml_webapp_test
```

- `.cursor` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e` (code_module) --[BUILT_BY]--> `ci.yml#e2e` (ci_job)
- `webapp` (code_module) --[BUILT_BY]--> `ci.yml#dist-fips` (ci_job)
- `webapp` (code_module) --[BUILT_BY]--> `ci.yml#e2e` (ci_job)
- `webapp` (code_module) --[BUILT_BY]--> `ci.yml#webapp-test` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-plugin-boards
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost-plugin-boards (6 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (3 workflows · 8 jobs)"]
    direction TB
    subgraph sg_wf_0_Check_in_tests["Check-in tests (5 jobs)"]
      direction TB
      wf_0_Check_in_tests(["Trigger: Check-in tests"]):::atlasWorkflow
      job_0_webapp_test["webapp-test"]:::atlasJob
      job_0_server_test["server-test"]:::atlasJob
      job_0_dist["dist"]:::atlasJob
      wf_0_Check_in_tests --> job_0_webapp_test
      wf_0_Check_in_tests --> job_0_server_test
      wf_0_Check_in_tests --> job_0_dist
    end
    pipeline_root --> wf_0_Check_in_tests
    subgraph sg_wf_2_golangci_lint["golangci-lint (2 jobs)"]
      direction TB
      wf_2_golangci_lint(["Trigger: golangci-lint"]):::atlasWorkflow
      job_2_down_migrations["down-migrations"]:::atlasJob
      job_2_golangci["golangci"]:::atlasJob
      wf_2_golangci_lint --> job_2_down_migrations
      wf_2_golangci_lint --> job_2_golangci
    end
    pipeline_root --> wf_2_golangci_lint
    subgraph sg_wf_4_PR_Test_Analysis["PR Test Analysis (1 jobs)"]
      direction TB
      wf_4_PR_Test_Analysis(["Trigger: PR Test Analysis"]):::atlasWorkflow
      job_4_analyze["analyze"]:::atlasJob
      wf_4_PR_Test_Analysis --> job_4_analyze
    end
    pipeline_root --> wf_4_PR_Test_Analysis
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_CodeQL["CodeQL (1 jobs)"]
      direction TB
      wf_1_CodeQL(["Trigger: CodeQL"]):::atlasWorkflow
      job_1_analyze["analyze"]:::atlasJob
      wf_1_CodeQL --> job_1_analyze
    end
    pipeline_root --> wf_1_CodeQL
    subgraph sg_wf_5_Scorecards_supply_chain_security["Scorecards supply-chain security (1 jobs)"]
      direction TB
      wf_5_Scorecards_supply_chain_security(["Trigger: Scorecards supply-chain security"]):::atlasWorkflow
      job_5_analysis["analysis"]:::atlasJob
      wf_5_Scorecards_supply_chain_security --> job_5_analysis
    end
    pipeline_root --> wf_5_Scorecards_supply_chain_security
  end
  subgraph sg_grp_2_CI___Verification["CI & Verification (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_3_PR_Test_Analysis_Override["PR Test Analysis Override (1 jobs)"]
      direction TB
      wf_3_PR_Test_Analysis_Override(["Trigger: PR Test Analysis Override"]):::atlasWorkflow
      job_3_override["override"]:::atlasJob
      wf_3_PR_Test_Analysis_Override --> job_3_override
    end
    pipeline_root --> wf_3_PR_Test_Analysis_Override
  end
```
