---
title: Architecture — getsentry/spotlight
description: Arc42 and Pipeline report for getsentry/spotlight
---

# Repository Architecture Analysis: getsentry/spotlight

## Metadata
- **SHA**: `1f2d32a3b5933d22f722ef3ff2262e8ea62fd442`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 5.35
- **avg_cyclomatic_complexity**: 4.52
- **component_count**: 108
- **dead_code_count**: 2
- **dead_code_symbols**: 2 entry(ies)
- **duplication_pct**: 73.61
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 293
- **fitness_passed**: False
- **fitness_violation_count**: 6
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 29401
- **max_cognitive_complexity**: 82
- **max_cyclomatic_complexity**: 40
- **sloc**: 23430
- **test_file_count**: 37

# Architecture: getsentry/spotlight

## Context
- **Repository**: `getsentry/spotlight`
- **SHA**: `1f2d32a3b5933d22f722ef3ff2262e8ea62fd442`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — getsentry/spotlight
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["getsentry/spotlight (108 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (107)"]
      direction TB
      dir_0_packages["packages (107)"]:::atlasCategory
      sub_0_0_spotlight["spotlight (105)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_spotlight
      sub_0_1_website["website (2)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_website
    end
    repo_root --> dir_0_packages
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
```

## Component Details

Showing top 60 representative components out of 108 across 2 module group(s):

- **Module `packages`** (107 components — UI_COMPONENT: 100, API_ROUTE: 5, MODULE: 2)
- **Module `(root)`** (1 components — MODULE: 1)

- **AITraceToggle** (`packages/spotlight/src/ui/telemetry/tabs/TracesTab.tsx`): UI_COMPONENT (deps: AIBadge, AITraceDetail, AITraceDetailsEmbedded, AITraceItem, AITraceList, AITranscription (+15 more))
- **TraceSplitViewLayout** (`packages/spotlight/src/ui/telemetry/tabs/TracesTab.tsx`): UI_COMPONENT (deps: AIBadge, AITraceDetail, AITraceDetailsEmbedded, AITraceItem, AITraceList, AITranscription (+15 more))
- **TracesTab** (`packages/spotlight/src/ui/telemetry/tabs/TracesTab.tsx`): UI_COMPONENT (deps: AIBadge, AITraceDetail, AITraceDetailsEmbedded, AITraceItem, AITraceList, AITranscription (+15 more))
- **EventList** (`packages/spotlight/src/ui/telemetry/components/events/EventList.tsx`): UI_COMPONENT (deps: EmptyState, Event, EventSummary, EventTitle, ListFilter, PlatformIcon (+5 more))
- **TraceList** (`packages/spotlight/src/ui/telemetry/components/traces/TraceList.tsx`): UI_COMPONENT (deps: AIBadge, AITraceItem, AITraceToggle, EmptyState, SpanHeader, TraceHeaderDetails (+4 more))
- **EventDetails** (`packages/spotlight/src/ui/telemetry/components/events/EventDetails.tsx`): UI_COMPONENT (deps: AICopyButton, EmptyState, Event, EventBreadcrumbs, EventContexts, EventSummary (+3 more))
- **TelemetryView** (`packages/spotlight/src/ui/telemetry/components/TelemetryView.tsx`): UI_COMPONENT (deps: AITraceToggle, ErrorsTab, FeedbackTab, InsightsTab, LogsTab, TelemetrySidebar (+2 more))
- **Telemetry** (`packages/spotlight/src/ui/telemetry/index.tsx`): UI_COMPONENT (deps: LOG_LEVELS, LOG_LEVEL_COLORS, SOURCE_COLORS, SOURCE_TYPES, SOURCE_WIDTH, TYPE_WIDTH (+1 more))
- **TraceContext** (`packages/spotlight/src/ui/telemetry/components/traces/TraceDetails/index.tsx`): UI_COMPONENT (deps: AITraceSplitView, DateTime, EmptyState, EventContexts, EventList, TelemetryTabs (+1 more))
- **TraceDetails** (`packages/spotlight/src/ui/telemetry/components/traces/TraceDetails/index.tsx`): UI_COMPONENT (deps: AITraceSplitView, DateTime, EmptyState, EventContexts, EventList, TelemetryTabs (+1 more))
- **AIBadge** (`packages/spotlight/src/ui/telemetry/components/traces/TraceItem.tsx`): UI_COMPONENT (deps: SearchProvider, SentryEventsContext, SentryEventsContextProvider, SpotlightContextProvider, TraceIcon, TraceRootTxnName)
- **EnvelopeList** (`packages/spotlight/src/ui/telemetry/components/insights/envelopes/EnvelopeList.tsx`): UI_COMPONENT (deps: EnvelopeDetails, PlatformIcon, SearchProvider, SentryEventsContext, SentryEventsContextProvider, SpotlightContextProvider)
- **FeedbackList** (`packages/spotlight/src/ui/telemetry/components/feedback/FeedbackList.tsx`): UI_COMPONENT (deps: EmptyState, PlatformIcon, SearchProvider, SentryEventsContext, SentryEventsContextProvider, SpotlightContextProvider)
- **SpanHeader** (`packages/spotlight/src/ui/telemetry/components/traces/TraceItem.tsx`): UI_COMPONENT (deps: SearchProvider, SentryEventsContext, SentryEventsContextProvider, SpotlightContextProvider, TraceIcon, TraceRootTxnName)
- **TraceHeaderDetails** (`packages/spotlight/src/ui/telemetry/components/traces/TraceItem.tsx`): UI_COMPONENT (deps: SearchProvider, SentryEventsContext, SentryEventsContextProvider, SpotlightContextProvider, TraceIcon, TraceRootTxnName)
- **TraceItem** (`packages/spotlight/src/ui/telemetry/components/traces/TraceItem.tsx`): UI_COMPONENT (deps: SearchProvider, SentryEventsContext, SentryEventsContextProvider, SpotlightContextProvider, TraceIcon, TraceRootTxnName)
- **TraceStatusBadge** (`packages/spotlight/src/ui/telemetry/components/traces/TraceItem.tsx`): UI_COMPONENT (deps: SearchProvider, SentryEventsContext, SentryEventsContextProvider, SpotlightContextProvider, TraceIcon, TraceRootTxnName)
- **AITraceList** (`packages/spotlight/src/ui/telemetry/components/insights/aiTraces/AITraceList.tsx`): UI_COMPONENT (deps: AITraceDetail, AITraceDetailsEmbedded, AITraceItem, EmptyState, SearchProvider)
- **SpanContext** (`packages/spotlight/src/ui/telemetry/components/traces/spans/SpanDetails.tsx`): UI_COMPONENT (deps: ContextView, DateTime, EmptyState, EventList, TelemetryTabs)
- **SpanDetails** (`packages/spotlight/src/ui/telemetry/components/traces/spans/SpanDetails.tsx`): UI_COMPONENT (deps: ContextView, DateTime, EmptyState, EventList, TelemetryTabs)
- **ErrorsTab** (`packages/spotlight/src/ui/telemetry/tabs/ErrorsTab.tsx`): UI_COMPONENT (deps: EventDetails, EventList, SentryEventsContext, SentryEventsContextProvider)
- **FeedbackTab** (`packages/spotlight/src/ui/telemetry/tabs/FeedbackTab.tsx`): UI_COMPONENT (deps: FeedbackDetails, FeedbackList, SentryEventsContext, SentryEventsContextProvider)
- **AITraceDetail** (`packages/spotlight/src/ui/telemetry/components/insights/aiTraces/AITraceDetails.tsx`): UI_COMPONENT (deps: DateTime, SearchProvider, SpanTree)
- **AITraceDetailsEmbedded** (`packages/spotlight/src/ui/telemetry/components/insights/aiTraces/AITraceDetails.tsx`): UI_COMPONENT (deps: DateTime, SearchProvider, SpanTree)
- **Event** (`packages/spotlight/src/ui/telemetry/components/events/Event.tsx`): UI_COMPONENT (deps: ErrorItem, ErrorSummary, ErrorTitle)
- **EventContexts** (`packages/spotlight/src/ui/telemetry/components/events/EventContexts.tsx`): UI_COMPONENT (deps: Attachment, CodeViewer, ContextView)
- **EventSummary** (`packages/spotlight/src/ui/telemetry/components/events/Event.tsx`): UI_COMPONENT (deps: ErrorItem, ErrorSummary, ErrorTitle)
- **EventTitle** (`packages/spotlight/src/ui/telemetry/components/events/Event.tsx`): UI_COMPONENT (deps: ErrorItem, ErrorSummary, ErrorTitle)
- **SdksTab** (`packages/spotlight/src/ui/telemetry/components/insights/sdks/index.tsx`): UI_COMPONENT (deps: SdkList, SentryEventsContext, SentryEventsContextProvider)
- **AITraceSplitView** (`packages/spotlight/src/ui/telemetry/components/insights/aiTraces/AITraceSplitView.tsx`): UI_COMPONENT (deps: AITraceDetail, AITraceDetailsEmbedded)
- **Attachment** (`packages/spotlight/src/ui/telemetry/components/insights/envelopes/Attachment.tsx`): UI_COMPONENT (deps: CodeViewer, JsonViewer)
- **DEFAULT_SPAN_NODE_WIDTH** (`packages/spotlight/src/ui/telemetry/components/traces/TraceDetails/components/TraceTreeview.tsx`): UI_COMPONENT (deps: DateTime, SpanTree)
- **FeedbackDetails** (`packages/spotlight/src/ui/telemetry/components/feedback/FeedbackDetails.tsx`): UI_COMPONENT (deps: EmptyState, PlatformIcon)
- **InsightsTab** (`packages/spotlight/src/ui/telemetry/tabs/InsightsTab.tsx`): UI_COMPONENT (deps: SentryEventsContext, SentryEventsContextProvider)
- **LogsTab** (`packages/spotlight/src/ui/telemetry/tabs/LogsTab.tsx`): UI_COMPONENT (deps: SentryEventsContext, SentryEventsContextProvider)
- **SdkList** (`packages/spotlight/src/ui/telemetry/components/insights/sdks/SdkList.tsx`): UI_COMPONENT (deps: EmptyState, PlatformIcon)
- **TraceTreeview** (`packages/spotlight/src/ui/telemetry/components/traces/TraceDetails/components/TraceTreeview.tsx`): UI_COMPONENT (deps: DateTime, SpanTree)
- **AITraceItem** (`packages/spotlight/src/ui/telemetry/components/insights/aiTraces/AITraceItem.tsx`): UI_COMPONENT (deps: DateTime)
- **AITranscription** (`packages/spotlight/src/ui/telemetry/components/insights/aiTraces/AITranscription.tsx`): UI_COMPONENT (deps: DateTime)
- **AItracesTab** (`packages/spotlight/src/ui/telemetry/components/insights/aiTraces/index.tsx`): UI_COMPONENT (deps: AITraceList)
- **App** (`packages/spotlight/src/ui/App.tsx`): UI_COMPONENT (deps: ShikiProvider)
- **ContextView** (`packages/spotlight/src/ui/telemetry/components/shared/ContextView.tsx`): UI_COMPONENT (deps: Tags)
- **EnvelopeDetails** (`packages/spotlight/src/ui/telemetry/components/insights/envelopes/EnvelopeDetails.tsx`): UI_COMPONENT (deps: Attachment)
- **EnvelopesTab** (`packages/spotlight/src/ui/telemetry/components/insights/envelopes/index.tsx`): UI_COMPONENT (deps: EnvelopeList)
- **ErrorItem** (`packages/spotlight/src/ui/telemetry/components/events/error/Error.tsx`): UI_COMPONENT (deps: Frame)
- **ErrorSummary** (`packages/spotlight/src/ui/telemetry/components/events/error/Error.tsx`): UI_COMPONENT (deps: Frame)
- **ErrorTitle** (`packages/spotlight/src/ui/telemetry/components/events/error/Error.tsx`): UI_COMPONENT (deps: Frame)
- **EventBreadcrumbs** (`packages/spotlight/src/ui/telemetry/components/events/EventBreadcrumbs.tsx`): UI_COMPONENT (deps: CodeViewer)
- **Frame** (`packages/spotlight/src/ui/telemetry/components/events/error/Frame.tsx`): UI_COMPONENT (deps: CodeViewer)
- **InsightsTabDetails** (`packages/spotlight/src/ui/telemetry/components/insights/index.tsx`): UI_COMPONENT (deps: Home)
- **ListFilter** (`packages/spotlight/src/ui/telemetry/components/shared/ListFilter.tsx`): UI_COMPONENT (deps: FilterDropdown)
- **LogDetails** (`packages/spotlight/src/ui/telemetry/components/log/LogDetail.tsx`): UI_COMPONENT (deps: DateTime)
- **SpanResizer** (`packages/spotlight/src/ui/telemetry/components/shared/SpanResizer.tsx`): UI_COMPONENT (deps: Resizer)
- **TraceIcon** (`packages/spotlight/src/ui/telemetry/components/traces/TraceIcon.tsx`): UI_COMPONENT (deps: PlatformIcon)
- **TraceListFilter** (`packages/spotlight/src/ui/telemetry/components/traces/TraceListFilter.tsx`): UI_COMPONENT (deps: FilterDropdown)
- **TraceProfileTree** (`packages/spotlight/src/ui/telemetry/components/traces/TraceDetails/components/TraceProfileTree.tsx`): UI_COMPONENT (deps: EmptyState)
- **@spotlightjs/spotlight** (`packages/spotlight/package.json`): MODULE
- **@spotlightjs/website** (`packages/website/package.json`): MODULE
- **AICopyButton** (`packages/spotlight/src/ui/telemetry/components/events/AICopyButton.tsx`): UI_COMPONENT
- **AnsiText** (`packages/spotlight/src/ui/telemetry/components/shared/AnsiText.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (34.90/100)
- **Technical Debt Score**: 65.10
- **Estimated Remediation Effort**: 140.00h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 39.92 | 0.20 | avg_cc=4.52, max_cc=40, duplication=73.61%, dead_code=2 |
| Dependency Health | `A` | 99.50 | 0.15 | dependencies=1715, outdated=0, vulnerable=17, has_lockfile=True |
| Maintainability | `F` | 9.95 | 0.15 | avg_cognitive=5.35, max_cognitive=82, fitness_violations=6, oversized_files=2 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=3, operational_antipatterns=13, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=44, secrets=2, pipeline_security_findings=21 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AITraceToggle -> TraceList -> AITraceToggle)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (TraceList -> TraceSplitViewLayout -> TraceList)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (TraceList -> TracesTab -> TraceList)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (73.61) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (82.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (40.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@spotlightjs/spotlight** (`packages/spotlight`, react_ts_js, pnpm)
- **@spotlightjs/website** (`packages/website`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1715 | **Vulnerabilities**: 44 | **Secrets**: 2

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4r4m-qw57-chr8`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5xrq-8626-4rwp`** `vitest` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6465-jgvq-jhgp`** `@sentry/astro` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6465-jgvq-jhgp`** `@sentry/node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-64vr-g452-qvp3`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6jcc-5g8w-32mx`** `i18next` `26.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `vitest` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-859w-5945-r5v3`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8g5g-mxqh-grgj`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8jhw-289h-jh2g`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-92r3-m2mg-pj97`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-93m4-6634-74q7`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9crc-q9x8-hgqq`** `vitest` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9cwx-2883-4wfx`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9jrq-w75r-8gcw`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c24v-8rfc-w8vw`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c27g-q93r-2cwf`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fx2h-pf6j-xcff`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g4jq-h2w9-997c`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g53w-52xc-2j85`** `react` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g53w-52xc-2j85`** `react` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hg79-j56m-fxgv`** `react` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hg79-j56m-fxgv`** `react` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jqfw-vq24-v9c3`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mv48-hcvh-8jj8`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mvjj-gqq2-p4hw`** `react-dom` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mvjj-gqq2-p4hw`** `react-dom` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-p9ff-h696-f583`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r5w7-f542-q2j4`** `@sentry/astro` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r5w7-f542-q2j4`** `@sentry/node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r825-w8mm-5pxw`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rq7h-c2jc-7f22`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-v2wj-q39q-566r`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-v6wh-96g9-6wx3`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-vfpm-58rq-9qcg`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `.github/workflows/build.yml:90` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `.github/workflows/build.yml:404` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `@astrojs/react` `6.0.1` (npm, `packages/website/package.json`)
- `@astrojs/react` `6.0.1` (npm, `pnpm-lock.yaml`)
- `@astrojs/starlight` `0.41.5` (npm, `packages/website/package.json`)
- `@astrojs/starlight` `0.41.5` (npm, `pnpm-lock.yaml`)
- `@astrojs/starlight-tailwind` `5.0.0` (npm, `packages/website/package.json`)
- `@astrojs/starlight-tailwind` `5.0.0` (npm, `pnpm-lock.yaml`)
- `@astrojs/vercel` `11.0.3` (npm, `packages/website/package.json`)
- `@astrojs/vercel` `11.0.3` (npm, `pnpm-lock.yaml`)
- `@biomejs/biome` `1.9.4` (npm, `package.json`)
- `@biomejs/biome` `1.9.4` (npm, `pnpm-lock.yaml`)
- `@fontsource/raleway` `*` (npm, `packages/spotlight/package.json`)
- `@fontsource/raleway` `*` (npm, `packages/website/package.json`)
- `@fontsource/raleway` `5.2.5` (npm, `pnpm-lock.yaml`)
- `@hono/mcp` `0.2.2` (npm, `packages/spotlight/package.json`)
- `@hono/mcp` `0.2.2` (npm, `pnpm-lock.yaml`)
- `@hono/node-server` `2.1.6` (npm, `packages/spotlight/package.json`)
- `@hono/node-server` `2.1.6` (npm, `pnpm-lock.yaml`)
- `@jridgewell/trace-mapping` `0.3.25` (npm, `packages/spotlight/package.json`)
- `@jridgewell/trace-mapping` `0.3.31` (npm, `pnpm-lock.yaml`)
- `@microlink/react-json-view` `1.31.34` (npm, `pnpm-lock.yaml`)
- `@microlink/react-json-view` `1.31.9` (npm, `packages/spotlight/package.json`)
- `@modelcontextprotocol/sdk` `1.32.0` (npm, `packages/spotlight/package.json`)
- `@modelcontextprotocol/sdk` `1.32.0` (npm, `pnpm-lock.yaml`)
- `@playwright/test` `1.56.1` (npm, `packages/spotlight/package.json`)
- `@playwright/test` `1.56.1` (npm, `pnpm-lock.yaml`)
- `@radix-ui/react-dropdown-menu` `2.1.15` (npm, `packages/spotlight/package.json`)
- `@radix-ui/react-dropdown-menu` `2.1.15` (npm, `pnpm-lock.yaml`)
- `@radix-ui/react-slot` `1.2.3` (npm, `packages/spotlight/package.json`)
- `@radix-ui/react-slot` `1.2.3` (npm, `pnpm-lock.yaml`)
- `@radix-ui/react-tooltip` `1.2.7` (npm, `packages/spotlight/package.json`)
- ... (+1685 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_b208233b_9c96_4933_a473_c045486082dd["b208233b-9c96-4933-a473-c045486082dd"]:::atlasCategory
        mod_packages_spotlight["packages/spotlight"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_yml_build["build.yml#build"]:::atlasJob
        job_build_yml_docker["build.yml#docker"]:::atlasJob
        job_build_yml_electron_mac["build.yml#electron-mac"]:::atlasJob
        job_build_yml_test_e2e_cli["build.yml#test-e2e-cli"]:::atlasJob
        job_build_yml_test_e2e_ui["build.yml#test-e2e-ui"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_____github_event_name_____push______github_ref_name_____main_____startsWith_github_ref_name___release_________Production______Preview____["${{ github.event_name == 'push' && (github.ref_name == 'main' || startsWith(github.ref_name, 'release/')) && 'Production' || 'Preview' }}"]:::atlasTarget
        env_Production["Production"]:::atlasTarget
    end
    job_build_yml_build -->|DEPLOYS_TO| env_____github_event_name_____push______github_ref_name_____main_____startsWith_github_ref_name___release_________Production______Preview____
    job_build_yml_electron_mac -->|DEPLOYS_TO| env_Production
    mod_b208233b_9c96_4933_a473_c045486082dd -->|BUILT_BY| job_build_yml_docker
    mod_b208233b_9c96_4933_a473_c045486082dd -->|PACKAGED_BY| art_Dockerfile
    mod_packages_spotlight -->|BUILT_BY| job_build_yml_docker
    mod_packages_spotlight -->|BUILT_BY| job_build_yml_test_e2e_cli
    mod_packages_spotlight -->|BUILT_BY| job_build_yml_test_e2e_ui
    mod_packages_spotlight -->|DEPLOYED_BY| job_build_yml_build
    mod_packages_spotlight -->|DEPLOYED_BY| job_build_yml_electron_mac
    mod_packages_spotlight -->|PACKAGED_BY| art_Dockerfile
    art_Dockerfile -->|BUILT_BY| job_build_yml_docker
```

- `build.yml#build` (ci_job) --[DEPLOYS_TO]--> `${{ github.event_name == 'push' && (github.ref_name == 'main' || startsWith(github.ref_name, 'release/')) && 'Production' || 'Preview' }}` (environment)
- `build.yml#electron-mac` (ci_job) --[DEPLOYS_TO]--> `Production` (environment)
- `b208233b-9c96-4933-a473-c045486082dd` (code_module) --[BUILT_BY]--> `build.yml#docker` (ci_job)
- `b208233b-9c96-4933-a473-c045486082dd` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `packages/spotlight` (code_module) --[BUILT_BY]--> `build.yml#docker` (ci_job)
- `packages/spotlight` (code_module) --[BUILT_BY]--> `build.yml#test-e2e-cli` (ci_job)
- `packages/spotlight` (code_module) --[BUILT_BY]--> `build.yml#test-e2e-ui` (ci_job)
- `packages/spotlight` (code_module) --[DEPLOYED_BY]--> `build.yml#build` (ci_job)
- `packages/spotlight` (code_module) --[DEPLOYED_BY]--> `build.yml#electron-mac` (ci_job)
- `packages/spotlight` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `Dockerfile` (container) --[BUILT_BY]--> `build.yml#docker` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — getsentry/spotlight
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["getsentry/spotlight"]):::atlasRoot
  subgraph Build___Test_0["Build & Test"]
    direction TB
    0_build["build"]:::atlasJob
    0_test_unit["test-unit"]:::atlasJob
    0_test_e2e_cli["test-e2e-cli"]:::atlasJob
    0_build --> 0_test_e2e_cli
    0_test_e2e_ui["test-e2e-ui"]:::atlasJob
    0_build --> 0_test_e2e_ui
    0_docker["docker"]:::atlasJob
    0_build --> 0_docker
    0_electron_mac["electron-mac"]:::atlasJob
    0_build --> 0_electron_mac
  end
  pipeline_root --> 0_build
  subgraph Automation__Notify_issues_for_release_1["Automation: Notify issues for release"]
    direction TB
    1_release_comment_issues["release-comment-issues"]:::atlasJob
  end
  pipeline_root --> 1_release_comment_issues
  subgraph Release_2["Release"]
    direction TB
    2_release["release"]:::atlasJob
  end
  pipeline_root --> 2_release
```
