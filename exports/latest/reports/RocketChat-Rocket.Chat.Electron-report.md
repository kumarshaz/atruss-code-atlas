---
title: Architecture — RocketChat/Rocket.Chat.Electron
description: Arc42 and Pipeline report for RocketChat/Rocket.Chat.Electron
---

# Repository Architecture Analysis: RocketChat/Rocket.Chat.Electron

## Metadata
- **SHA**: `1b1d3e5336bdd6c890a6c9a38557a5023a0c218a`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.21
- **avg_cyclomatic_complexity**: 3.37
- **component_count**: 197
- **dead_code_count**: 29
- **dead_code_symbols**: 29 entry(ies)
- **duplication_pct**: 86.04
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 902
- **fitness_passed**: False
- **fitness_violation_count**: 4
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 161379
- **max_cognitive_complexity**: 201
- **max_cyclomatic_complexity**: 126
- **sloc**: 134299
- **test_file_count**: 357

# Architecture: RocketChat/Rocket.Chat.Electron

## Context
- **Repository**: `RocketChat/Rocket.Chat.Electron`
- **SHA**: `1b1d3e5336bdd6c890a6c9a38557a5023a0c218a`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — RocketChat/Rocket.Chat.Electron
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["RocketChat/Rocket.Chat.Electron (197 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (195)"]
      direction TB
      dir_0_src["src (195)"]:::atlasCategory
      sub_0_0_ui["ui (154)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_ui
      sub_0_1_settingsWindow["settingsWindow (14)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_settingsWindow
      sub_0_2_logViewerWindow["logViewerWindow (12)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_logViewerWindow
      sub_0_more["+6 more submodules (15)"]:::atlasMore
      dir_0_src --> sub_0_more
    end
    repo_root --> dir_0_src
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
    dir_2_workspaces["workspaces (1)"]:::atlasCategory
    repo_root --> dir_2_workspaces
    sub_0_1_settingsWindow -.->|"218 deps"| sub_0_0_ui
    sub_0_more -.->|"166 deps"| sub_0_0_ui
    sub_0_2_logViewerWindow -.->|"148 deps"| sub_0_0_ui
    sub_0_0_ui -.->|"120 deps"| sub_0_2_logViewerWindow
    sub_0_0_ui -.->|"46 deps"| sub_0_more
    sub_0_1_settingsWindow -.->|"30 deps"| sub_0_2_logViewerWindow
    sub_0_more -.->|"25 deps"| sub_0_2_logViewerWindow
    sub_0_1_settingsWindow -.->|"10 deps"| sub_0_more
    sub_0_2_logViewerWindow -.->|"9 deps"| sub_0_more
    linkStyle 13 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details

Showing top 60 representative components out of 197 across 3 module group(s):

- **Module `src`** (195 components — UI_COMPONENT: 181, SERVICE: 14)
- **Module `(root)`** (1 components — MODULE: 1)
- **Module `workspaces`** (1 components — MODULE: 1)

- **Shell** (`src/ui/components/Shell/index.tsx`): UI_COMPONENT (deps: Backdrop, BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS (+47 more))
- **DownloadsWindow** (`src/downloadsWindow/DownloadsWindow.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, DayHeader (+42 more))
- **SettingsWindow** (`src/settingsWindow/SettingsWindow.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+41 more))
- **WindowControls** (`src/ui/components/TabBar/WindowControls.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, CloseGlyph, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS (+41 more))
- **WindowControls** (`src/ui/windowChrome/WindowControls.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, CloseGlyph, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS (+41 more))
- **DownloadsSidebar** (`src/downloadsWindow/DownloadsSidebar.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+40 more))
- **ZOOM_POPOVER_FLASH_MS** (`src/ui/components/TopBar/ZoomIndicator.tsx`): UI_COMPONENT (deps: Backdrop, BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS (+40 more))
- **ZoomIndicator** (`src/ui/components/TopBar/ZoomIndicator.tsx`): UI_COMPONENT (deps: Backdrop, BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS (+40 more))
- **CertificatesSection** (`src/settingsWindow/sections/CertificatesSection.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, CertificateRow, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS (+39 more))
- **DownloadRow** (`src/downloadsWindow/DownloadRow.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, CopiedStatus, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS (+39 more))
- **LogViewerSidebar** (`src/logViewerWindow/LogViewerSidebar.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+39 more))
- **LogViewerToolbar** (`src/logViewerWindow/LogViewerToolbar.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, CopiedStatus, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS (+39 more))
- **AddServerView** (`src/ui/components/AddServerView/index.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **Backdrop** (`src/ui/components/TopBar/DownloadsIndicator.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **DocumentViewerWindow** (`src/documentViewerWindow/DocumentViewerWindow.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **DownloadsIndicator** (`src/ui/components/TopBar/DownloadsIndicator.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **LogEntry** (`src/logViewerWindow/LogEntry.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, CopiedStatus, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS (+38 more))
- **LogTimeline** (`src/logViewerWindow/LogTimeline.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **PanelLayer** (`src/ui/components/TopBar/DownloadsIndicator.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **SETTINGS_TABPANEL_ID** (`src/settingsWindow/SettingsSidebar.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **ServerPane** (`src/ui/components/ServersView/ServerPane.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **SettingsSidebar** (`src/settingsWindow/SettingsSidebar.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **SupportedVersionDialog** (`src/ui/components/SupportedVersionDialog/index.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **WindowToolbar** (`src/ui/windowChrome/WindowToolbar.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+38 more))
- **CertificateRow** (`src/settingsWindow/sections/CertificateRow.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+37 more))
- **Dialog** (`src/ui/components/Dialog/index.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+37 more))
- **FilterRow** (`src/ui/windowChrome/FilterRow.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+37 more))
- **MeatballMenuButton** (`src/ui/components/TabBar/MeatballMenuButton.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+37 more))
- **NavRow** (`src/ui/windowChrome/NavRow.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+37 more))
- **ScreenSharingDialog** (`src/ui/components/ScreenSharingDialog/index.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+37 more))
- **TabBar** (`src/ui/components/TabBar/index.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+37 more))
- **TextButton** (`src/ui/windowChrome/TextButton.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+37 more))
- **TopBar** (`src/ui/components/TopBar/index.tsx`): UI_COMPONENT (deps: BadgeWrapper, CLIENT_CHROME_CORNER_RADIUS_PX, CaptureIndicator, DOWNLOAD_NAME_CLASS, DRAG_REGION_CLASS, Divider (+37 more))
- **TestService** (`src/store/__tests__/index.spec.ts`): SERVICE (deps: AddServerView, ClearCacheDialog, Dialog, E2eeSearchSettings, OutlookCredentialsDialog, ScreenSharingDialog (+10 more))
- **GeneralSection** (`src/settingsWindow/sections/GeneralSection.tsx`): UI_COMPONENT (deps: AvailableBrowsers, CheckForUpdates, DownloadsPercentage, E2ePdfPreviewSizeLimit, FlashFrame, MenuBar (+7 more))
- **SETTINGS_SECTIONS** (`src/settingsWindow/sections.ts`): UI_COMPONENT (deps: AdvancedSection, AppearanceSection, CertificatesSection, ExperimentalSection, GeneralSection, LocalSearchSection (+3 more))
- **ChromeThumbnailOption** (`src/ui/components/SettingsView/features/ChromeThumbnailOption.tsx`): UI_COMPONENT (deps: THUMBNAIL_FRAME_BORDER, THUMBNAIL_FRAME_PADDING, THUMBNAIL_GAP, THUMBNAIL_HEIGHT, THUMBNAIL_OPTION_WIDTH, THUMBNAIL_ROW_LENGTH (+2 more))
- **NavigationLayout** (`src/ui/components/SettingsView/features/NavigationLayout.tsx`): UI_COMPONENT (deps: ChromeThumbnailOption, THUMBNAIL_FRAME_BORDER, THUMBNAIL_FRAME_PADDING, THUMBNAIL_GAP, THUMBNAIL_HEIGHT, THUMBNAIL_OPTION_WIDTH (+2 more))
- **ThemeAppearance** (`src/ui/components/SettingsView/features/ThemeAppearance.tsx`): UI_COMPONENT (deps: ChromeThumbnailOption, THUMBNAIL_FRAME_BORDER, THUMBNAIL_FRAME_PADDING, THUMBNAIL_GAP, THUMBNAIL_HEIGHT, THUMBNAIL_OPTION_WIDTH (+2 more))
- **AdvancedSection** (`src/settingsWindow/sections/AdvancedSection.tsx`): UI_COMPONENT (deps: DebugLogging, DetailedEventsLogging, ReportErrors, ResetWindowBounds, SettingGroupDivider, UpdateChannel (+1 more))
- **WindowChromeThumbnail** (`src/ui/components/SettingsView/features/WindowChromeThumbnail.tsx`): UI_COMPONENT (deps: THUMBNAIL_FRAME_BORDER, THUMBNAIL_FRAME_PADDING, THUMBNAIL_GAP, THUMBNAIL_HEIGHT, THUMBNAIL_OPTION_WIDTH, THUMBNAIL_ROW_LENGTH (+1 more))
- **LocalSearchSection** (`src/settingsWindow/sections/LocalSearchSection.tsx`): UI_COMPONENT (deps: ClearE2eeSearchIndex, E2EE_SEARCH_INDEX_STATS_REFRESH_MS, E2EE_SEARCH_WARNING_FOLLOW_MS, E2eeSearchIndexStats, SettingGroupDivider)
- **AppearanceSection** (`src/settingsWindow/sections/AppearanceSection.tsx`): UI_COMPONENT (deps: NavigationLayout, SettingGroupDivider, ThemeAppearance, UiPreview)
- **DownloadsStatusBar** (`src/downloadsWindow/DownloadsStatusBar.tsx`): UI_COMPONENT (deps: LogStatusBar, StatusBar, StatusItem, TextButton)
- **LogStatusBar** (`src/logViewerWindow/LogStatusBar.tsx`): UI_COMPONENT (deps: DownloadsStatusBar, StatusBar, StatusItem, TextButton)
- **ServerSettings** (`src/ui/components/SettingsView/features/E2eeSearchSettings/ServerSettings.tsx`): UI_COMPONENT (deps: PaceField, RoomsField, SettingGroupDivider, ToggleField)
- **VideoCallsSection** (`src/settingsWindow/sections/VideoCallsSection.tsx`): UI_COMPONENT (deps: ClearPermittedScreenCaptureServers, InternalVideoChatWindow, ScreenCaptureFallback, VideoCallWindowPersistence)
- **TelephonySection** (`src/settingsWindow/sections/TelephonySection.tsx`): UI_COMPONENT (deps: Telephony, TelephonyGlobalShortcut, TelephonyServer)
- **FilterSection** (`src/ui/windowChrome/FilterSection.tsx`): UI_COMPONENT (deps: SectionLabel, TextButton)
- **PerformanceSection** (`src/settingsWindow/sections/PerformanceSection.tsx`): UI_COMPONENT (deps: HardwareAcceleration, TransparentWindow)
- **PullRequestUpdates** (`src/ui/components/SettingsView/features/PullRequestUpdates.tsx`): UI_COMPONENT (deps: ToggleField, TrackedPullRequests)
- **ServersView** (`src/ui/components/ServersView/index.tsx`): UI_COMPONENT (deps: ReparentingContainer, ServerPane)
- **Telephony** (`src/ui/components/SettingsView/features/Telephony.tsx`): UI_COMPONENT (deps: TelephonyDiagnostics, ToggleField)
- **UiPreview** (`src/ui/components/SettingsView/features/UiPreview.tsx`): UI_COMPONENT (deps: UiPreviewHistory, UiPreviewRow)
- **AvailableBrowsers** (`src/ui/components/SettingsView/features/AvailableBrowsers.tsx`): UI_COMPONENT (deps: SettingField)
- **CheckForUpdates** (`src/ui/components/SettingsView/features/CheckForUpdates.tsx`): UI_COMPONENT (deps: ToggleField)
- **DayHeader** (`src/ui/windowChrome/DayHeader.tsx`): UI_COMPONENT (deps: SectionLabel)
- **DebugLogging** (`src/ui/components/SettingsView/features/DebugLogging.tsx`): UI_COMPONENT (deps: ToggleField)
- **DetailedEventsLogging** (`src/ui/components/SettingsView/features/DetailedEventsLogging.tsx`): UI_COMPONENT (deps: ToggleField)
- **DownloadsPercentage** (`src/ui/components/SettingsView/features/DownloadsPercentage.tsx`): UI_COMPONENT (deps: ToggleField)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (46.89/100)
- **Technical Debt Score**: 53.11
- **Estimated Remediation Effort**: 158.74h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 28.52 | 0.20 | avg_cc=3.37, max_cc=126, duplication=86.04%, dead_code=29 |
| Dependency Health | `B` | 80.60 | 0.15 | dependencies=125, outdated=0, vulnerable=11, has_lockfile=False |
| Maintainability | `F` | 25.00 | 0.15 | avg_cognitive=3.21, max_cognitive=201, fitness_violations=4, oversized_files=16 |
| Pipeline Health | `A` | 99.00 | 0.15 | workflows=4, operational_antipatterns=2, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=68, secrets=3, pipeline_security_findings=9 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DownloadsStatusBar -> LogStatusBar -> DownloadsStatusBar)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (86.04) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (201.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (126.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@rocket.chat/desktop-release-action** (`workspaces/desktop-release-action`, react_ts_js, yarn)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 125 | **Vulnerabilities**: 68 | **Secrets**: 3

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-26pv-57r2-4g6r`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-35jp-ww65-95wh`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-39q2-94rc-95cp`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `11.1.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g43-6gmg-66jw`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3p68-rc4w-qgx5`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3pq3-5fj3-cg6v`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3w6x-2g7m-8v23`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-42h9-826w-cgv3`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-445q-vr5w-6q77`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `1.10.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4hqw-qxg8-jxx2`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.30.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.23.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-542g-h47m-68v8`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-55q2-fjhq-7xh7`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5c9x-8gcm-mpgx`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-62hf-57xw-28j9`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6688-9rhm-gjv2`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6746-99mh-37fc`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6chq-wfr3-2hj9`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6jcc-5g8w-32mx`** `i18next` `23.7.16` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-76mc-f452-cxcm`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-777c-7fjr-54vf`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7q8q-rj6j-mhjq`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-898c-q2cr-xwhg`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9fr6-4gfg-395g`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c2j3-45gr-mqc4`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6gr-qvv4-5v3f`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cmwh-pvxp-8882`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-crv5-9vww-q3g8`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fvcv-3m26-pcqx`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-gvmj-g25r-r7wr`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-h67p-54hq-rp68`** `js-yaml` `4.1.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-h7mw-gpvr-xq4m`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hfxv-24rg-xrqf`** `axios` `1.13.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hpcv-96wg-7vj8`** `dompurify` `3.3.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `src/i18n/ja.i18n.json:214` (`"keychain-timeout": "システム***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/i18n/zh-CN.i18n.json:263` (`"keychain-timeout": "系统密钥***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/i18n/zh-TW.i18n.json:180` (`"keychain-timeout": "系統金鑰***REDACTED***",`)

### Inventory Sample
- `@actions/core` `1.10.1` (npm, `workspaces/desktop-release-action/package.json`)
- `@actions/exec` `1.1.1` (npm, `workspaces/desktop-release-action/package.json`)
- `@actions/github` `6.0.0` (npm, `workspaces/desktop-release-action/package.json`)
- `@babel/core` `7.23.9` (npm, `package.json`)
- `@babel/eslint-parser` `7.23.3` (npm, `package.json`)
- `@babel/plugin-proposal-class-properties` `7.18.6` (npm, `package.json`)
- `@babel/plugin-proposal-function-bind` `7.23.3` (npm, `package.json`)
- `@babel/preset-env` `7.23.7` (npm, `package.json`)
- `@babel/preset-react` `7.23.3` (npm, `package.json`)
- `@babel/preset-typescript` `7.23.3` (npm, `package.json`)
- `@bugsnag/js` `8.8.1` (npm, `package.json`)
- `@electron/fuses` `1.8.0` (npm, `package.json`)
- `@emotion/css` `11.11.2` (npm, `package.json`)
- `@emotion/react` `11.11.3` (npm, `package.json`)
- `@emotion/styled` `11.11.0` (npm, `package.json`)
- `@ewsjs/xhr` `*` (npm, `package.json`)
- `@fiahfy/icns-convert` `0.0.12` (npm, `package.json`)
- `@fiahfy/ico-convert` `0.0.12` (npm, `package.json`)
- `@kayahr/jest-electron-runner` `29.14.0` (npm, `package.json`)
- `@octokit/webhooks-types` `7.3.1` (npm, `workspaces/desktop-release-action/package.json`)
- `@rocket.chat/css-in-js` `0.34.0` (npm, `package.json`)
- `@rocket.chat/desktop-api` `1.1.0` (npm, `package.json`)
- `@rocket.chat/eslint-config` `0.7.0` (npm, `package.json`)
- `@rocket.chat/eslint-config` `0.7.0` (npm, `workspaces/desktop-release-action/package.json`)
- `@rocket.chat/fuselage` `2.0.0` (npm, `package.json`)
- `@rocket.chat/fuselage-hooks` `0.44.1` (npm, `package.json`)
- `@rocket.chat/fuselage-polyfills` `0.31.25` (npm, `package.json`)
- `@rocket.chat/icons` `0.53.0` (npm, `package.json`)
- `@rocket.chat/prettier-config` `0.31.25` (npm, `package.json`)
- `@rocket.chat/prettier-config` `0.31.25` (npm, `workspaces/desktop-release-action/package.json`)
- ... (+95 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph ci_jobs["CI/CD Jobs"]
        job_pull_request_build_yml_build["pull-request-build.yml#build"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_aws["aws"]:::atlasTarget
    end
    job_pull_request_build_yml_build -->|DEPLOYS_TO| env_aws
```

- `pull-request-build.yml#build` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — RocketChat/Rocket.Chat.Electron
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["RocketChat/Rocket.Chat.Electron (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_1_PowerShell_Lint["PowerShell Lint (1 jobs)"]
      direction TB
      wf_1_PowerShell_Lint(["Trigger: PowerShell Lint"]):::atlasWorkflow
      job_1_lint["lint"]:::atlasJob
      wf_1_PowerShell_Lint --> job_1_lint
    end
    pipeline_root --> wf_1_PowerShell_Lint
    subgraph sg_wf_2_Build_pull_request_artifacts["Build pull request artifacts (1 jobs)"]
      direction TB
      wf_2_Build_pull_request_artifacts(["Trigger: Build pull request artifacts"]):::atlasWorkflow
      job_2_build["build"]:::atlasJob
      wf_2_Build_pull_request_artifacts --> job_2_build
    end
    pipeline_root --> wf_2_Build_pull_request_artifacts
    subgraph sg_wf_3_Validate_pull_request["Validate pull request (2 jobs)"]
      direction TB
      wf_3_Validate_pull_request(["Trigger: Validate pull request"]):::atlasWorkflow
      job_3_test["test"]:::atlasJob
      job_3_build["build"]:::atlasJob
      wf_3_Validate_pull_request --> job_3_test
      wf_3_Validate_pull_request --> job_3_build
    end
    pipeline_root --> wf_3_Validate_pull_request
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (1 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_Build_release["Build release (2 jobs)"]
      direction TB
      wf_0_Build_release(["Trigger: Build release"]):::atlasWorkflow
      job_0_prepare["prepare"]:::atlasJob
      job_0_build["build"]:::atlasJob
      wf_0_Build_release --> job_0_prepare
      job_0_prepare --> job_0_build
    end
    pipeline_root --> wf_0_Build_release
  end
```
