---
title: Architecture — plausible/analytics
description: Arc42 and Pipeline report for plausible/analytics
---

# Repository Architecture Analysis: plausible/analytics

## Metadata
- **SHA**: `5b515a28f137fd97d8dc7b3f3501f80e95645082`
- **Primary Ecosystem**: Elixir

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.43
- **avg_cyclomatic_complexity**: 2.75
- **component_count**: 459
- **dead_code_count**: 6
- **dead_code_symbols**: 6 entry(ies)
- **duplication_pct**: 13.03
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 1692
- **fitness_passed**: False
- **fitness_violation_count**: 21
- **framework**: Phoenix
- **import_edges**: 100 entry(ies)
- **loc**: 306343
- **max_cognitive_complexity**: 141
- **max_cyclomatic_complexity**: 59
- **sloc**: 254549
- **test_file_count**: 602

# Architecture: plausible/analytics

## Context
- **Repository**: `plausible/analytics`
- **SHA**: `5b515a28f137fd97d8dc7b3f3501f80e95645082`
- **Ecosystem**: Elixir
- **Framework**: Phoenix

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — plausible/analytics
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["plausible/analytics (459 components)"]):::atlasRoot
    subgraph sg_dir_0_assets["assets (204)"]
      direction TB
      dir_0_assets["assets (204)"]:::atlasCategory
      sub_0_0_js["js (201)"]:::atlasWorkflow
      dir_0_assets --> sub_0_0_js
      sub_0_1_test_utils["test-utils (2)"]:::atlasWorkflow
      dir_0_assets --> sub_0_1_test_utils
      sub_0_2__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_assets --> sub_0_2__module_root_
    end
    repo_root --> dir_0_assets
    subgraph sg_dir_1_lib["lib (126)"]
      direction TB
      dir_1_lib["lib (126)"]:::atlasCategory
      sub_1_0_plausible["plausible (112)"]:::atlasWorkflow
      dir_1_lib --> sub_1_0_plausible
      sub_1_1_mix["mix (7)"]:::atlasWorkflow
      dir_1_lib --> sub_1_1_mix
      sub_1_2__module_root_["(module root) (5)"]:::atlasWorkflow
      dir_1_lib --> sub_1_2__module_root_
      sub_1_more["+1 more submodules (2)"]:::atlasMore
      dir_1_lib --> sub_1_more
    end
    repo_root --> dir_1_lib
    subgraph sg_dir_2_extra["extra (109)"]
      direction TB
      dir_2_extra["extra (109)"]:::atlasCategory
      sub_2_0_lib_plausible["lib/plausible (65)"]:::atlasWorkflow
      dir_2_extra --> sub_2_0_lib_plausible
      sub_2_1_lib_plausible_web["lib/plausible_web (43)"]:::atlasWorkflow
      dir_2_extra --> sub_2_1_lib_plausible_web
      sub_2_2_lib["lib (1)"]:::atlasWorkflow
      dir_2_extra --> sub_2_2_lib
    end
    repo_root --> dir_2_extra
    dir_3_config["config (10)"]:::atlasCategory
    repo_root --> dir_3_config
    dir_4__root_["(root) (5)"]:::atlasCategory
    repo_root --> dir_4__root_
    dir_other_modules["+2 more modules (5)"]:::atlasMore
    repo_root --> dir_other_modules
    sub_0_1_test_utils -.->|"14 deps"| sub_0_0_js
```

## Component Details

Showing top 60 representative components out of 459 across 7 module group(s):

- **Module `assets`** (204 components — UI_COMPONENT: 203, MODULE: 1)
- **Module `lib`** (126 components — module: 126)
- **Module `extra`** (109 components — module: 109)
- **Module `config`** (10 components — module: 10)
- **Module `(root)`** (5 components — module: 5)
- **Module `tracker`** (4 components — MODULE: 2, API_ROUTE: 2)
- **Module `e2e`** (1 components — MODULE: 1)

- **Devices** (`assets/js/dashboard/stats/devices/index.tsx`): UI_COMPONENT (deps: Bar, BrowserIcon, BrowserWindowIcon, CursorIcon, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider (+33 more))
- **FiltersBar** (`assets/js/dashboard/nav-menu/filters-bar.tsx`): UI_COMPONENT (deps: AppNavigationLink, AppliedFilterPillsList, BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, CursorIcon (+31 more))
- **MissingSegmentPillMenu** (`assets/js/dashboard/nav-menu/segments/segment-pill-menu.tsx`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, CursorIcon, DesktopIcon (+29 more))
- **SEGMENT_NOT_FOUND** (`assets/js/dashboard/nav-menu/segments/segment-pill-menu.tsx`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, CursorIcon, DesktopIcon (+29 more))
- **SegmentPillMenu** (`assets/js/dashboard/nav-menu/segments/segment-pill-menu.tsx`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, CursorIcon, DesktopIcon (+29 more))
- **FilterMenu** (`assets/js/dashboard/nav-menu/filter-menu.tsx`): UI_COMPONENT (deps: BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, CursorIcon, DesktopIcon, DiamondIcon (+28 more))
- **CsvExport** (`assets/js/dashboard/stats/csv-export/csv-export.tsx`): UI_COMPONENT (deps: BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, CursorIcon, DashboardStateContextProvider, DesktopIcon (+25 more))
- **FunnelExploration** (`assets/js/dashboard/extra/exploration/index.tsx`): UI_COMPONENT (deps: BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, CursorIcon, DashboardStateContextProvider, DesktopIcon (+25 more))
- **BEHAVIOURS_BAR_COLOR** (`assets/js/dashboard/stats/behaviours/index.tsx`): UI_COMPONENT (deps: Bar, Conversions, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DimensionCellWithBar, DropdownTabButton (+23 more))
- **BEHAVIOURS_METRICS_HIDDEN_ON_MOBILE** (`assets/js/dashboard/stats/behaviours/index.tsx`): UI_COMPONENT (deps: Bar, Conversions, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DimensionCellWithBar, DropdownTabButton (+23 more))
- **BEHAVIOURS_METRIC_COLUMN_WIDTH** (`assets/js/dashboard/stats/behaviours/index.tsx`): UI_COMPONENT (deps: Bar, Conversions, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DimensionCellWithBar, DropdownTabButton (+23 more))
- **BehavioursWrapped** (`assets/js/dashboard/stats/behaviours/index.tsx`): UI_COMPONENT (deps: Bar, Conversions, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DimensionCellWithBar, DropdownTabButton (+23 more))
- **Combobox** (`assets/js/dashboard/components/combobox.tsx`): UI_COMPONENT (deps: BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, Checkbox, CursorIcon, DashboardStateContextProvider (+23 more))
- **Pages** (`assets/js/dashboard/stats/pages/index.tsx`): UI_COMPONENT (deps: Bar, BlurMenuButtonOnEscape, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DetailsExternalLink, DevicesDetails (+22 more))
- **DevicesDetails** (`assets/js/dashboard/stats/devices/details.tsx`): UI_COMPONENT (deps: BrowserIcon, BrowserWindowIcon, CursorIcon, DashboardStateContextProvider, DesktopIcon, DetailsBreakdown (+21 more))
- **ExplorationColumn** (`assets/js/dashboard/extra/exploration/exploration-column.tsx`): UI_COMPONENT (deps: BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, CursorIcon, DEBOUNCE_DELAY, DesktopIcon (+21 more))
- **MaxDepthColumn** (`assets/js/dashboard/extra/exploration/exploration-column.tsx`): UI_COMPONENT (deps: BlurMenuButtonOnEscape, BrowserIcon, BrowserWindowIcon, CursorIcon, DEBOUNCE_DELAY, DesktopIcon (+21 more))
- **InteractiveAnnotationsList** (`assets/js/dashboard/annotations/interactive-annotations-list.tsx`): UI_COMPONENT (deps: AnnotationAuthorshipLine, AnnotationItemRow, AnnotationNote, AnnotationsListContainer, BrowserIcon, BrowserWindowIcon (+20 more))
- **DIRECT_NONE** (`assets/js/dashboard/stats/sources/index.tsx`): UI_COMPONENT (deps: Bar, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DetailsExternalLink, DimensionCellWithBar, DropdownTabButton (+18 more))
- **Sources** (`assets/js/dashboard/stats/sources/index.tsx`): UI_COMPONENT (deps: Bar, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DetailsExternalLink, DimensionCellWithBar, DropdownTabButton (+18 more))
- **DashboardOptionsMenu** (`assets/js/dashboard/nav-menu/dashboard-options-menu.tsx`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, CsvExport, DEFAULT_COMPARISON_MATCH_MODE (+15 more))
- **Pill** (`assets/js/dashboard/components/pill.tsx`): UI_COMPONENT (deps: BrowserIcon, BrowserWindowIcon, CursorIcon, DesktopIcon, DiamondIcon, DocumentIcon (+14 more))
- **SEGMENTS_ROW** (`assets/js/dashboard/nav-menu/filter-menu-rows.tsx`): UI_COMPONENT (deps: BrowserIcon, BrowserWindowIcon, CursorIcon, DesktopIcon, DiamondIcon, DocumentIcon (+14 more))
- **UpgradePill** (`assets/js/dashboard/components/pill.tsx`): UI_COMPONENT (deps: BrowserIcon, BrowserWindowIcon, CursorIcon, DesktopIcon, DiamondIcon, DocumentIcon (+14 more))
- **Funnel** (`assets/js/dashboard/extra/funnel/index.tsx`): UI_COMPONENT (deps: CACHE_TTL_HISTORICAL, CACHE_TTL_LONG_ONGOING, CACHE_TTL_REALTIME, CACHE_TTL_SHORT_ONGOING, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES (+13 more))
- **Locations** (`assets/js/dashboard/stats/locations/index.tsx`): UI_COMPONENT (deps: Bar, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DimensionCellWithBar, DrilldownLink, DropdownTabButton (+12 more))
- **MainGraph** (`assets/js/dashboard/stats/graph/main-graph.tsx`): UI_COMPONENT (deps: AppNavigationLink, Button, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, ChangeArrow, DEFAULT_COMPARISON_MATCH_MODE (+12 more))
- **MainGraphContainer** (`assets/js/dashboard/stats/graph/main-graph.tsx`): UI_COMPONENT (deps: AppNavigationLink, Button, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, ChangeArrow, DEFAULT_COMPARISON_MATCH_MODE (+12 more))
- **DashboardPeriodMenu** (`assets/js/dashboard/nav-menu/query-periods/dashboard-period-menu.tsx`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, CalendarPanel, DEFAULT_COMPARISON_MATCH_MODE (+11 more))
- **MainCalendar** (`assets/js/dashboard/nav-menu/query-periods/dashboard-period-menu.tsx`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, CalendarPanel, DEFAULT_COMPARISON_MATCH_MODE (+11 more))
- **CreateAnnotationModal** (`assets/js/dashboard/annotations/annotations-modals.tsx`): UI_COMPONENT (deps: Button, Checkbox, ErrorPanel, FilterPill, LabeledTextInput, LabeledTextarea (+8 more))
- **CreateSegmentModal** (`assets/js/dashboard/segments/segment-modals.tsx`): UI_COMPONENT (deps: Button, Checkbox, ErrorPanel, FilterPill, LabeledTextInput, LabeledTextarea (+8 more))
- **DeleteAnnotationModal** (`assets/js/dashboard/annotations/annotations-modals.tsx`): UI_COMPONENT (deps: Button, Checkbox, ErrorPanel, FilterPill, LabeledTextInput, LabeledTextarea (+8 more))
- **DeleteSegmentModal** (`assets/js/dashboard/segments/segment-modals.tsx`): UI_COMPONENT (deps: Button, Checkbox, ErrorPanel, FilterPill, LabeledTextInput, LabeledTextarea (+8 more))
- **UpdateAnnotationModal** (`assets/js/dashboard/annotations/annotations-modals.tsx`): UI_COMPONENT (deps: Button, Checkbox, ErrorPanel, FilterPill, LabeledTextInput, LabeledTextarea (+8 more))
- **UpdateSegmentModal** (`assets/js/dashboard/segments/segment-modals.tsx`): UI_COMPONENT (deps: Button, Checkbox, ErrorPanel, FilterPill, LabeledTextInput, LabeledTextarea (+8 more))
- **ComparisonCalendarMenu** (`assets/js/dashboard/nav-menu/query-periods/comparison-period-menu.tsx`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, CalendarPanel, DEFAULT_COMPARISON_MATCH_MODE (+7 more))
- **ComparisonPeriodMenu** (`assets/js/dashboard/nav-menu/query-periods/comparison-period-menu.tsx`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, CalendarPanel, DEFAULT_COMPARISON_MATCH_MODE (+7 more))
- **ComparisonPeriodMenuItems** (`assets/js/dashboard/nav-menu/query-periods/comparison-period-menu.tsx`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, CalendarPanel, DEFAULT_COMPARISON_MATCH_MODE (+7 more))
- **SearchTerms** (`assets/js/dashboard/stats/sources/search-terms.tsx`): UI_COMPONENT (deps: Bar, DEFAULT_METRIC_COLUMN_WIDTH, DimensionCellWithBar, ExternalLinkIcon, FADE_IN_CLASSNAME, GOOGLE_SEARCH_TERMS_DETAILS_PATH (+7 more))
- **Conversions** (`assets/js/dashboard/stats/behaviours/conversions.tsx`): UI_COMPONENT (deps: Bar, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, DEFAULT_COMPARISON_MATCH_MODE, DEFAULT_COMPARISON_MODE, DEFAULT_METRIC_COLUMN_WIDTH (+6 more))
- **SiteSwitcher** (`assets/js/dashboard/site-switcher.tsx`): UI_COMPONENT (deps: BlurMenuButtonOnEscape, ConsolidatedViewIcon, ErrorPanel, Favicon, FilterPillPopover, Keybind (+6 more))
- **DetailsBreakdown** (`assets/js/dashboard/stats/modals/details-breakdown.tsx`): UI_COMPONENT (deps: BreakdownTable, ChangeArrow, DashboardStateContextProvider, DrilldownLink, ExternalLinkIcon, GraphTooltipWrapper (+5 more))
- **DimensionCell** (`assets/js/dashboard/stats/modals/details-breakdown.tsx`): UI_COMPONENT (deps: BreakdownTable, ChangeArrow, DashboardStateContextProvider, DrilldownLink, ExternalLinkIcon, GraphTooltipWrapper (+5 more))
- **Bar** (`assets/js/dashboard/stats/reports/index-breakdown.tsx`): UI_COMPONENT (deps: ChangeArrow, DashboardStateContextProvider, DrilldownLink, ExternalLinkIcon, GraphTooltipWrapper, LazyLoader (+4 more))
- **CurrentVisitors** (`assets/js/dashboard/stats/current-visitors.js`): UI_COMPONENT (deps: AppNavigationLink, BlurMenuButtonOnEscape, CurrentVisitorsProvider, FilterPillPopover, GraphTooltipWrapper, LastLoadContextProvider (+4 more))
- **DEFAULT_METRIC_COLUMN_WIDTH** (`assets/js/dashboard/stats/reports/index-breakdown.tsx`): UI_COMPONENT (deps: ChangeArrow, DashboardStateContextProvider, DrilldownLink, ExternalLinkIcon, GraphTooltipWrapper, LazyLoader (+4 more))
- **DashboardPeriodPicker** (`assets/js/dashboard/nav-menu/query-periods/dashboard-period-picker.tsx`): UI_COMPONENT (deps: COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, ComparisonCalendarMenu, ComparisonPeriodMenu, ComparisonPeriodMenuItems, DEFAULT_COMPARISON_MATCH_MODE (+4 more))
- **DimensionCellWithBar** (`assets/js/dashboard/stats/reports/index-breakdown.tsx`): UI_COMPONENT (deps: ChangeArrow, DashboardStateContextProvider, DrilldownLink, ExternalLinkIcon, GraphTooltipWrapper, LazyLoader (+4 more))
- **FADE_IN_CLASSNAME** (`assets/js/dashboard/stats/reports/index-breakdown.tsx`): UI_COMPONENT (deps: ChangeArrow, DashboardStateContextProvider, DrilldownLink, ExternalLinkIcon, GraphTooltipWrapper, LazyLoader (+4 more))
- **IndexBreakdown** (`assets/js/dashboard/stats/reports/index-breakdown.tsx`): UI_COMPONENT (deps: ChangeArrow, DashboardStateContextProvider, DrilldownLink, ExternalLinkIcon, GraphTooltipWrapper, LazyLoader (+4 more))
- **IndexBreakdownRenderer** (`assets/js/dashboard/stats/reports/index-breakdown.tsx`): UI_COMPONENT (deps: ChangeArrow, DashboardStateContextProvider, DrilldownLink, ExternalLinkIcon, GraphTooltipWrapper, LazyLoader (+4 more))
- **MIN_HEIGHT** (`assets/js/dashboard/stats/reports/index-breakdown.tsx`): UI_COMPONENT (deps: ChangeArrow, DashboardStateContextProvider, DrilldownLink, ExternalLinkIcon, GraphTooltipWrapper, LazyLoader (+4 more))
- **MovePeriodArrows** (`assets/js/dashboard/nav-menu/query-periods/move-period-arrows.tsx`): UI_COMPONENT (deps: AppNavigationLink, COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, DEFAULT_COMPARISON_MATCH_MODE, DEFAULT_COMPARISON_MODE, DashboardStateContextProvider (+4 more))
- **SourcesDetails** (`assets/js/dashboard/stats/sources/details.tsx`): UI_COMPONENT (deps: DashboardStateContextProvider, DetailsBreakdown, DetailsExternalLink, DimensionCell, ExternalLinkIcon, IndexExternalLink (+4 more))
- **SpecialGoalPropBreakdown** (`assets/js/dashboard/stats/behaviours/special-goal-prop-breakdown.tsx`): UI_COMPONENT (deps: Bar, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DetailsExternalLink, DimensionCellWithBar, FADE_IN_CLASSNAME (+4 more))
- **PagesDetails** (`assets/js/dashboard/stats/pages/details.tsx`): UI_COMPONENT (deps: DashboardStateContextProvider, DetailsBreakdown, DetailsExternalLink, DimensionCell, ExternalLinkIcon, IndexExternalLink (+3 more))
- **WorldMapSvg** (`assets/js/dashboard/stats/locations/world-map-svg.tsx`): UI_COMPONENT (deps: Bar, DEFAULT_METRIC_COLUMN_WIDTH, DimensionCellWithBar, FADE_IN_CLASSNAME, IndexBreakdown, IndexBreakdownRenderer (+3 more))
- **DashboardStateContextProvider** (`assets/js/dashboard/dashboard-state-context.tsx`): UI_COMPONENT (deps: COMPARISON_MATCH_MODE_LABELS, COMPARISON_MODES, DEBOUNCE_DELAY, DEFAULT_COMPARISON_MATCH_MODE, DEFAULT_COMPARISON_MODE, FILTER_URL_PARAM_NAME (+2 more))
- **Properties** (`assets/js/dashboard/stats/behaviours/props.tsx`): UI_COMPONENT (deps: Bar, DEFAULT_METRIC_COLUMN_WIDTH, DashboardStateContextProvider, DimensionCellWithBar, FADE_IN_CLASSNAME, IndexBreakdown (+2 more))

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (34.00/100)
- **Technical Debt Score**: 66.00
- **Estimated Remediation Effort**: 192.61h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 43.45 | 0.20 | avg_cc=2.75, max_cc=59, duplication=13.03%, dead_code=6 |
| Dependency Health | `A` | 98.70 | 0.15 | dependencies=1505, outdated=0, vulnerable=39, has_lockfile=True |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=2.43, max_cognitive=141, fitness_violations=21, oversized_files=7 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=15, operational_antipatterns=21, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=70, secrets=12, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Combobox -> DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessAnnotationModals -> CreateAnnotationModal -> FilterPill -> FilterValuePicker -> Combobox)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Combobox -> DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessAnnotationModals -> DeleteAnnotationModal -> FilterPill -> FilterValuePicker -> Combobox)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Combobox -> DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessAnnotationModals -> UpdateAnnotationModal -> FilterPill -> FilterValuePicker -> Combobox)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Combobox -> DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessSegmentModals -> CreateSegmentModal -> FilterPill -> FilterValuePicker -> Combobox)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Combobox -> DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessSegmentModals -> DeleteSegmentModal -> FilterPill -> FilterValuePicker -> Combobox)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Combobox -> DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessSegmentModals -> UpdateSegmentModal -> FilterPill -> FilterValuePicker -> Combobox)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (CreateAnnotationModal -> FilterPill -> FilterEditorContextProvider -> DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessAnnotationModals -> CreateAnnotationModal)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (CreateSegmentModal -> FilterPill -> FilterEditorContextProvider -> DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessSegmentModals -> CreateSegmentModal)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DashboardStateContextProvider -> SegmentMenu -> DashboardStateContextProvider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessAnnotationModals -> DashboardStateContextProvider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessAnnotationModals -> DeleteAnnotationModal -> FilterPill -> FilterEditorContextProvider -> DashboardStateContextProvider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessAnnotationModals -> UpdateAnnotationModal -> FilterPill -> FilterEditorContextProvider -> DashboardStateContextProvider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessSegmentModals -> DashboardStateContextProvider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessSegmentModals -> DeleteSegmentModal -> FilterPill -> FilterEditorContextProvider -> DashboardStateContextProvider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DashboardStateContextProvider -> SegmentMenu -> RoutelessModalsContextProvider -> RoutelessSegmentModals -> UpdateSegmentModal -> FilterPill -> FilterEditorContextProvider -> DashboardStateContextProvider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (MainGraph -> VisitorGraph -> MainGraph)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (MainGraphContainer -> VisitorGraph -> MainGraphContainer)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (RoutelessAnnotationModals -> RoutelessModalsContextProvider -> RoutelessAnnotationModals)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (RoutelessModalsContextProvider -> RoutelessSegmentModals -> RoutelessModalsContextProvider)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (141.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (59.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1505 | **Vulnerabilities**: 70 | **Secrets**: 12

### Known Vulnerabilities (OSV)
- **[MEDIUM] `EEF-CVE-2026-112880`** `hackney` `4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-113440`** `hackney` `4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-115693`** `hackney` `4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-115700`** `hackney` `4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-117645`** `phoenix_html` `4.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-117678`** `idna` `7.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-118391`** `ecto` `3.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-120287`** `plug` `1.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-120720`** `ex_aws` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-121807`** `phoenix` `1.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-126334`** `phoenix_live_view` `1.1.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-128361`** `phoenix` `1.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-129344`** `phoenix` `1.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-131902`** `ex_aws_s3` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-134907`** `phoenix_live_view` `1.1.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-139965`** `postgrex` `0.22.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-143855`** `nimble_csv` `1.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-144442`** `phoenix_live_view` `1.1.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-144882`** `phoenix_live_view` `1.1.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-32688`** `plug_cowboy` `2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-32689`** `phoenix` `1.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-47079`** `xml_builder` `2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-47080`** `xml_builder` `2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-48590`** `xml_builder` `2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-56811`** `phoenix` `1.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-56812`** `phoenix` `1.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-56813`** `plug` `1.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-56814`** `plug` `1.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-58225`** `postgrex` `0.22.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-59697`** `ex_aws` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-59698`** `ex_aws` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-62269`** `ex_aws` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-62273`** `ex_aws_s3` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-63582`** `ex_aws_s3` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-63583`** `ex_aws_s3` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-63584`** `ex_aws_s3` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-63585`** `ex_aws_s3` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-64941`** `phoenix_live_view` `1.1.17` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-65621`** `ex_aws_s3` `2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-66838`** `postgrex` `0.22.2` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.dev:7` (`TOTP_VAULT_KEY=Q3BD***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.dev:24` (`GOOGLE_CLIENT_SECRET=GOCS***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.dev:40` (`HELP_SCOUT_VAULT_KEY=ym9Z***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.e2e_test:8` (`TOTP_VAULT_KEY=Q3BD***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.e2e_test:25` (`GOOGLE_CLIENT_SECRET=GOCS***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.e2e_test:41` (`HELP_SCOUT_VAULT_KEY=ym9Z***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.load:7` (`TOTP_VAULT_KEY=Q3BD***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.load:23` (`GOOGLE_CLIENT_SECRET=GOCS***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.load:39` (`HELP_SCOUT_VAULT_KEY=ym9Z***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.test:4` (`TOTP_VAULT_KEY=1Jah***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `config/.env.test:21` (`HELP_SCOUT_VAULT_KEY=ym9Z***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `fixture/ga_refresh_token.json:6` (`"refresh_token": "1//x***REDACTED***"`)

### Inventory Sample
- `bamboo` `2.3` (hex, `mix.exs`)
- `bamboo_mua` `0.2.0` (hex, `mix.exs`)
- `bcrypt_elixir` `3.3` (hex, `mix.exs`)
- `bypass` `2.1` (hex, `mix.exs`)
- `cloak` `1.1` (hex, `mix.exs`)
- `cloak_ecto` `1.2` (hex, `mix.exs`)
- `combination` `0.0.3` (hex, `mix.exs`)
- `cors_plug` `3.0` (hex, `mix.exs`)
- `credo` `1.7` (hex, `mix.exs`)
- `decimal` `3.0` (hex, `mix.exs`)
- `dialyxir` `1.4` (hex, `mix.exs`)
- `double` `0.8.0` (hex, `mix.exs`)
- `ecto` `3.14` (hex, `mix.exs`)
- `ecto_ch` `0.11` (hex, `mix.exs`)
- `ecto_network` `1.6.0` (hex, `mix.exs`)
- `ecto_sql` `3.14` (hex, `mix.exs`)
- `envy` `1.1.1` (hex, `mix.exs`)
- `eqrcode` `0.2.1` (hex, `mix.exs`)
- `esbuild` `0.7` (hex, `mix.exs`)
- `ex_aws` `2.5` (hex, `mix.exs`)
- `ex_aws_s3` `2.5` (hex, `mix.exs`)
- `ex_doc` `0.28` (hex, `mix.exs`)
- `ex_json_logger` `1.4.0` (hex, `mix.exs`)
- `ex_json_schema` `0.11.1` (hex, `mix.exs`)
- `ex_machina` `2.3` (hex, `mix.exs`)
- `ex_money` `5.24.2` (hex, `mix.exs`)
- `excoveralls` `0.10` (hex, `mix.exs`)
- `finch` `0.25` (hex, `mix.exs`)
- `fun_with_flags` `1.13.0` (hex, `mix.exs`)
- `fun_with_flags_ui` `1.0` (hex, `mix.exs`)
- ... (+1475 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_aebf1088_67ac_4497_bcca_2a158d09c6bf["aebf1088-67ac-4497-bcca-2a158d09c6bf"]:::atlasCategory
        mod_assets["assets"]:::atlasCategory
        mod_e2e["e2e"]:::atlasCategory
        mod_tracker["tracker"]:::atlasCategory
        mod_tracker_npm_package["tracker/npm_package"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_test_e2e_main_tf["test/e2e/main.tf"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_elixir_yml_build["elixir.yml#build"]:::atlasJob
        job_elixir_yml_e2e["elixir.yml#e2e"]:::atlasJob
        job_elixir_yml_merge_sharded_e2e_test_report["elixir.yml#merge-sharded-e2e-test-report"]:::atlasJob
        job_elixir_yml_static["elixir.yml#static"]:::atlasJob
        job_node_yml_build["node.yml#build"]:::atlasJob
        job_tracker_script_npm_release_yml_tracker_release_npm["tracker-script-npm-release.yml#tracker-release-npm"]:::atlasJob
        job_tracker_script_update_yml_tracker_script_update["tracker-script-update.yml#tracker-script-update"]:::atlasJob
        job_tracker_yml_merge_sharded_test_report["tracker.yml#merge-sharded-test-report"]:::atlasJob
        job_tracker_yml_test["tracker.yml#test"]:::atlasJob
    end
    mod_aebf1088_67ac_4497_bcca_2a158d09c6bf -->|PACKAGED_BY| art_Dockerfile
    mod_assets -->|BUILT_BY| job_elixir_yml_e2e
    mod_assets -->|BUILT_BY| job_elixir_yml_static
    mod_assets -->|BUILT_BY| job_node_yml_build
    mod_assets -->|PACKAGED_BY| art_Dockerfile
    mod_e2e -->|BUILT_BY| job_elixir_yml_e2e
    mod_e2e -->|BUILT_BY| job_elixir_yml_merge_sharded_e2e_test_report
    mod_e2e -->|PACKAGED_BY| art_test_e2e_main_tf
    mod_tracker -->|BUILT_BY| job_elixir_yml_build
    mod_tracker -->|BUILT_BY| job_elixir_yml_e2e
    mod_tracker -->|BUILT_BY| job_node_yml_build
    mod_tracker -->|BUILT_BY| job_tracker_script_update_yml_tracker_script_update
    mod_tracker -->|BUILT_BY| job_tracker_yml_merge_sharded_test_report
    mod_tracker -->|BUILT_BY| job_tracker_yml_test
    mod_tracker -->|DEPLOYED_BY| job_tracker_script_npm_release_yml_tracker_release_npm
    mod_tracker -->|PACKAGED_BY| art_Dockerfile
    mod_tracker -->|PACKAGED_BY| art_test_e2e_main_tf
    mod_tracker_npm_package -->|DEPLOYED_BY| job_tracker_script_npm_release_yml_tracker_release_npm
```

- `aebf1088-67ac-4497-bcca-2a158d09c6bf` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `assets` (code_module) --[BUILT_BY]--> `elixir.yml#e2e` (ci_job)
- `assets` (code_module) --[BUILT_BY]--> `elixir.yml#static` (ci_job)
- `assets` (code_module) --[BUILT_BY]--> `node.yml#build` (ci_job)
- `assets` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `e2e` (code_module) --[BUILT_BY]--> `elixir.yml#e2e` (ci_job)
- `e2e` (code_module) --[BUILT_BY]--> `elixir.yml#merge-sharded-e2e-test-report` (ci_job)
- `e2e` (code_module) --[PACKAGED_BY]--> `test/e2e/main.tf` (iac)
- `tracker` (code_module) --[BUILT_BY]--> `elixir.yml#build` (ci_job)
- `tracker` (code_module) --[BUILT_BY]--> `elixir.yml#e2e` (ci_job)
- `tracker` (code_module) --[BUILT_BY]--> `node.yml#build` (ci_job)
- `tracker` (code_module) --[BUILT_BY]--> `tracker-script-update.yml#tracker-script-update` (ci_job)
- `tracker` (code_module) --[BUILT_BY]--> `tracker.yml#merge-sharded-test-report` (ci_job)
- `tracker` (code_module) --[BUILT_BY]--> `tracker.yml#test` (ci_job)
- `tracker` (code_module) --[DEPLOYED_BY]--> `tracker-script-npm-release.yml#tracker-release-npm` (ci_job)
- `tracker` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `tracker` (code_module) --[PACKAGED_BY]--> `test/e2e/main.tf` (iac)
- `tracker/npm_package` (code_module) --[DEPLOYED_BY]--> `tracker-script-npm-release.yml#tracker-release-npm` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — plausible/analytics
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["plausible/analytics (15 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (10 workflows · 14 jobs)"]
    direction TB
    subgraph sg_wf_0_All_checks_pass["All checks pass (1 jobs)"]
      direction TB
      wf_0_All_checks_pass(["Trigger: All checks pass"]):::atlasWorkflow
      job_0_enforce_all_checks["enforce-all-checks"]:::atlasJob
      wf_0_All_checks_pass --> job_0_enforce_all_checks
    end
    pipeline_root --> wf_0_All_checks_pass
    subgraph sg_wf_1_Build_Private_Images_GHCR["Build Private Images GHCR (1 jobs)"]
      direction TB
      wf_1_Build_Private_Images_GHCR(["Trigger: Build Private Images GHCR"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      wf_1_Build_Private_Images_GHCR --> job_1_build
    end
    pipeline_root --> wf_1_Build_Private_Images_GHCR
    subgraph sg_wf_2_Build_Public_Images_GHCR["Build Public Images GHCR (2 jobs)"]
      direction TB
      wf_2_Build_Public_Images_GHCR(["Trigger: Build Public Images GHCR"]):::atlasWorkflow
      job_2_build["build"]:::atlasJob
      job_2_push["push"]:::atlasJob
      wf_2_Build_Public_Images_GHCR --> job_2_build
      job_2_build --> job_2_push
    end
    pipeline_root --> wf_2_Build_Public_Images_GHCR
    subgraph sg_wf_3_Add_preview_environment_URL_to_PR["Add preview environment URL to PR (1 jobs)"]
      direction TB
      wf_3_Add_preview_environment_URL_to_PR(["Trigger: Add preview environment URL to PR"]):::atlasWorkflow
      job_3_comment["comment"]:::atlasJob
      wf_3_Add_preview_environment_URL_to_PR --> job_3_comment
    end
    pipeline_root --> wf_3_Add_preview_environment_URL_to_PR
    subgraph sg_wf_4_Elixir_CI["Elixir CI (4 jobs)"]
      direction TB
      wf_4_Elixir_CI(["Trigger: Elixir CI"]):::atlasWorkflow
      job_4_build["build"]:::atlasJob
      job_4_e2e["e2e"]:::atlasJob
      job_4_merge_sharded_e2e_test_report["merge-sharded-e2e-test-report"]:::atlasJob
      wf_4_Elixir_CI --> job_4_build
      wf_4_Elixir_CI --> job_4_e2e
      job_4_e2e --> job_4_merge_sharded_e2e_test_report
    end
    pipeline_root --> wf_4_Elixir_CI
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_9_Publish_Elixir_documentation["Publish Elixir documentation (1 jobs)"]
      direction TB
      wf_9_Publish_Elixir_documentation(["Trigger: Publish Elixir documentation"]):::atlasWorkflow
      job_9_build["build"]:::atlasJob
      wf_9_Publish_Elixir_documentation --> job_9_build
    end
    pipeline_root --> wf_9_Publish_Elixir_documentation
    subgraph sg_wf_11_Tracker__publish_NPM_release["Tracker: publish NPM release (1 jobs)"]
      direction TB
      wf_11_Tracker__publish_NPM_release(["Trigger: Tracker: publish NPM release"]):::atlasWorkflow
      job_11_tracker_release_npm["tracker-release-npm"]:::atlasJob
      wf_11_Tracker__publish_NPM_release --> job_11_tracker_release_npm
    end
    pipeline_root --> wf_11_Tracker__publish_NPM_release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_6_IANA_registry_check["IANA registry check (1 jobs)"]
      direction TB
      wf_6_IANA_registry_check(["Trigger: IANA registry check"]):::atlasWorkflow
      job_6_check_iana_registries["check-iana-registries"]:::atlasJob
      wf_6_IANA_registry_check --> job_6_check_iana_registries
    end
    pipeline_root --> wf_6_IANA_registry_check
    subgraph sg_wf_13_Tracker_CI["Tracker CI (2 jobs)"]
      direction TB
      wf_13_Tracker_CI(["Trigger: Tracker CI"]):::atlasWorkflow
      job_13_test["test"]:::atlasJob
      job_13_merge_sharded_test_report["merge-sharded-test-report"]:::atlasJob
      wf_13_Tracker_CI --> job_13_test
      job_13_test --> job_13_merge_sharded_test_report
    end
    pipeline_root --> wf_13_Tracker_CI
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_5_Hex_audit["Hex audit (1 jobs)"]
      direction TB
      wf_5_Hex_audit(["Trigger: Hex audit"]):::atlasWorkflow
      job_5_audit["audit"]:::atlasJob
      wf_5_Hex_audit --> job_5_audit
    end
    pipeline_root --> wf_5_Hex_audit
  end
  wf_more["+5 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
