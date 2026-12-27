---
title: Architecture — getsentry/sentry-react-native
description: Arc42 and Pipeline report for getsentry/sentry-react-native
---

# Repository Architecture Analysis: getsentry/sentry-react-native

## Metadata
- **SHA**: `52227163df11019606547dde9db4da84249f2960`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.89
- **avg_cyclomatic_complexity**: 2.8
- **component_count**: 137
- **dead_code_count**: 26
- **dead_code_symbols**: 26 entry(ies)
- **duplication_pct**: 83.26
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 634
- **fitness_passed**: False
- **fitness_violation_count**: 53
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 110724
- **max_cognitive_complexity**: 216
- **max_cyclomatic_complexity**: 97
- **sloc**: 85178
- **test_file_count**: 260

# Architecture: getsentry/sentry-react-native

## Context
- **Repository**: `getsentry/sentry-react-native`
- **SHA**: `52227163df11019606547dde9db4da84249f2960`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — getsentry/sentry-react-native
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["getsentry/sentry-react-native (137 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (102)"]
      direction TB
      dir_0_packages["packages (102)"]:::atlasCategory
      sub_0_0_core["core (101)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_core
      sub_0_1_expo_upload_sourcemaps["expo-upload-sourcemaps (1)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_expo_upload_sourcemaps
    end
    repo_root --> dir_0_packages
    subgraph sg_dir_1_samples["samples (30)"]
      direction TB
      dir_1_samples["samples (30)"]:::atlasCategory
      sub_1_0_expo["expo (12)"]:::atlasWorkflow
      dir_1_samples --> sub_1_0_expo
      sub_1_1_react_native["react-native (10)"]:::atlasWorkflow
      dir_1_samples --> sub_1_1_react_native
      sub_1_2_react_native_macos["react-native-macos (4)"]:::atlasWorkflow
      dir_1_samples --> sub_1_2_react_native_macos
      sub_1_more["+2 more submodules (4)"]:::atlasMore
      dir_1_samples --> sub_1_more
    end
    repo_root --> dir_1_samples
    dir_2_dev_packages["dev-packages (4)"]:::atlasCategory
    repo_root --> dir_2_dev_packages
    dir_3__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_3__root_
    sub_1_1_react_native -.->|"2 deps"| sub_0_0_core
```

## Component Details

Showing top 60 representative components out of 137 across 4 module group(s):

- **Module `packages`** (102 components — UI_COMPONENT: 91, MODULE: 7, SERVICE: 4)
- **Module `samples`** (30 components — UI_COMPONENT: 25, MODULE: 5)
- **Module `dev-packages`** (4 components — MODULE: 4)
- **Module `(root)`** (1 components — MODULE: 1)

- **INTEGRATION_NAME** (`packages/core/src/js/tracing/integrations/appStart.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, ReactNativeClient, SCOPE_SPAN_FIELD, SENTRY_DISCARD_REASON_ATTRIBUTE, SPAN_ORIGIN_AUTO_APP_START (+20 more))
- **INTEGRATION_NAME** (`packages/core/src/js/tracing/reactnavigation.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, RN_GLOBAL_OBJ, ReactNativeClient, SCOPE_SPAN_FIELD, SENTRY_DISCARD_REASON_ATTRIBUTE (+20 more))
- **INTEGRATION_NAME** (`packages/core/src/js/tracing/integrations/timeToDisplayIntegration.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, SCOPE_SPAN_FIELD, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH (+18 more))
- **INTEGRATION_NAME** (`packages/core/src/js/tracing/reactnativenavigation.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, ReactNativeClient, SCOPE_SPAN_FIELD, SENTRY_DISCARD_REASON_ATTRIBUTE, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION (+18 more))
- **DEFAULT_NAVIGATION_SPAN_NAME** (`packages/core/src/js/tracing/span.ts`): UI_COMPONENT (deps: NATIVE, ReactNativeClient, SENTRY_DISCARD_REASON_ATTRIBUTE, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH (+14 more))
- **SCOPE_SPAN_FIELD** (`packages/core/src/js/tracing/span.ts`): UI_COMPONENT (deps: NATIVE, ReactNativeClient, SENTRY_DISCARD_REASON_ATTRIBUTE, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH (+14 more))
- **SPAN_THREAD_ID** (`packages/core/src/js/tracing/span.ts`): UI_COMPONENT (deps: NATIVE, ReactNativeClient, SENTRY_DISCARD_REASON_ATTRIBUTE, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH (+14 more))
- **SPAN_THREAD_NAME** (`packages/core/src/js/tracing/span.ts`): UI_COMPONENT (deps: NATIVE, ReactNativeClient, SENTRY_DISCARD_REASON_ATTRIBUTE, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH (+14 more))
- **SPAN_THREAD_NAME_JAVASCRIPT** (`packages/core/src/js/tracing/span.ts`): UI_COMPONENT (deps: NATIVE, ReactNativeClient, SENTRY_DISCARD_REASON_ATTRIBUTE, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH (+14 more))
- **SPAN_THREAD_NAME_MAIN** (`packages/core/src/js/tracing/span.ts`): UI_COMPONENT (deps: NATIVE, ReactNativeClient, SENTRY_DISCARD_REASON_ATTRIBUTE, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH (+14 more))
- **TimeToInitialDisplay** (`packages/core/src/js/tracing/timetodisplay.tsx`): UI_COMPONENT (deps: NATIVE, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH, SPAN_ORIGIN_AUTO_EXPO_UPDATES, SPAN_ORIGIN_AUTO_INTERACTION (+11 more))
- **TimeToFullDisplay** (`packages/core/src/js/tracing/timetodisplay.tsx`): UI_COMPONENT (deps: NATIVE, SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH, SPAN_ORIGIN_AUTO_EXPO_UPDATES, SPAN_ORIGIN_AUTO_INTERACTION (+10 more))
- **ACTION_GESTURE_FALLBACK** (`packages/core/src/js/tracing/gesturetracing.ts`): UI_COMPONENT (deps: SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH, SPAN_ORIGIN_AUTO_EXPO_UPDATES, SPAN_ORIGIN_AUTO_INTERACTION, SPAN_ORIGIN_AUTO_NAVIGATION_CUSTOM (+9 more))
- **DEFAULT_BREADCRUMB_CATEGORY** (`packages/core/src/js/tracing/gesturetracing.ts`): UI_COMPONENT (deps: SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH, SPAN_ORIGIN_AUTO_EXPO_UPDATES, SPAN_ORIGIN_AUTO_INTERACTION, SPAN_ORIGIN_AUTO_NAVIGATION_CUSTOM (+9 more))
- **DEFAULT_BREADCRUMB_TYPE** (`packages/core/src/js/tracing/gesturetracing.ts`): UI_COMPONENT (deps: SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH, SPAN_ORIGIN_AUTO_EXPO_UPDATES, SPAN_ORIGIN_AUTO_INTERACTION, SPAN_ORIGIN_AUTO_NAVIGATION_CUSTOM (+9 more))
- **GESTURE_POSTFIX_LENGTH** (`packages/core/src/js/tracing/gesturetracing.ts`): UI_COMPONENT (deps: SPAN_ORIGIN_AUTO_APP_START, SPAN_ORIGIN_AUTO_EXPO_ROUTER_NAVIGATION, SPAN_ORIGIN_AUTO_EXPO_ROUTER_PREFETCH, SPAN_ORIGIN_AUTO_EXPO_UPDATES, SPAN_ORIGIN_AUTO_INTERACTION, SPAN_ORIGIN_AUTO_NAVIGATION_CUSTOM (+9 more))
- **SpyClient** (`packages/core/test/client.test.ts`): SERVICE (deps: DEFAULT_NAVIGATION_SPAN_NAME, HERMES_CHUNK_DURATION_MS, NATIVE, ReactNativeClient, SCOPE_SPAN_FIELD, SDK_NAME (+9 more))
- **ReactNativeClient** (`packages/core/src/js/client.ts`): SERVICE (deps: DEFAULT_NAVIGATION_SPAN_NAME, HERMES_CHUNK_DURATION_MS, MOBILE_REPLAY_INTEGRATION_NAME, NATIVE, ReactNativeLibraries, SCOPE_SPAN_FIELD (+6 more))
- **HERMES_CHUNK_DURATION_MS** (`packages/core/src/js/profiling/uiProfilingIntegration.ts`): UI_COMPONENT (deps: DEFAULT_BUNDLE_NAME, DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, ReactNativeClient, SCOPE_SPAN_FIELD, SPAN_THREAD_ID (+4 more))
- **TRACE_STOP_DELAY_MS** (`packages/core/src/js/profiling/uiProfilingIntegration.ts`): UI_COMPONENT (deps: DEFAULT_BUNDLE_NAME, DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, ReactNativeClient, SCOPE_SPAN_FIELD, SPAN_THREAD_ID (+4 more))
- **UI_PROFILING_INTEGRATION_NAME** (`packages/core/src/js/profiling/uiProfilingIntegration.ts`): UI_COMPONENT (deps: DEFAULT_BUNDLE_NAME, DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, ReactNativeClient, SCOPE_SPAN_FIELD, SPAN_THREAD_ID (+4 more))
- **DEFAULT_AGGREGATE_FLUSH_INTERVAL_MS** (`packages/core/src/js/integrations/turboModuleContext.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, SCOPE_SPAN_FIELD, SPAN_THREAD_ID, SPAN_THREAD_NAME, SPAN_THREAD_NAME_JAVASCRIPT (+1 more))
- **DEFAULT_MAX_TOP_MODULES_PER_SPAN** (`packages/core/src/js/integrations/turboModuleContext.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, SCOPE_SPAN_FIELD, SPAN_THREAD_ID, SPAN_THREAD_NAME, SPAN_THREAD_NAME_JAVASCRIPT (+1 more))
- **DEFAULT_SLOW_CALL_THRESHOLD_MS** (`packages/core/src/js/integrations/turboModuleContext.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, SCOPE_SPAN_FIELD, SPAN_THREAD_ID, SPAN_THREAD_NAME, SPAN_THREAD_NAME_JAVASCRIPT (+1 more))
- **INTEGRATION_NAME** (`packages/core/src/js/integrations/turboModuleContext.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, SCOPE_SPAN_FIELD, SPAN_THREAD_ID, SPAN_THREAD_NAME, SPAN_THREAD_NAME_JAVASCRIPT (+1 more))
- **INTEGRATION_NAME** (`packages/core/src/js/tracing/reactnativetracing.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, SCOPE_SPAN_FIELD, SENTRY_DISCARD_REASON_ATTRIBUTE, SPAN_THREAD_ID, SPAN_THREAD_NAME, SPAN_THREAD_NAME_JAVASCRIPT (+1 more))
- **MAX_PENDING_CALL_WINDOWS** (`packages/core/src/js/integrations/turboModuleContext.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, SCOPE_SPAN_FIELD, SPAN_THREAD_ID, SPAN_THREAD_NAME, SPAN_THREAD_NAME_JAVASCRIPT (+1 more))
- **MAX_PENDING_SPAN_ATTRIBUTES** (`packages/core/src/js/integrations/turboModuleContext.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, SCOPE_SPAN_FIELD, SPAN_THREAD_ID, SPAN_THREAD_NAME, SPAN_THREAD_NAME_JAVASCRIPT (+1 more))
- **MOBILE_REPLAY_INTEGRATION_NAME** (`packages/core/src/js/replay/mobilereplay.ts`): UI_COMPONENT (deps: BLOB_DECODE_FAILED, DEFAULT_NETWORK_HEADERS, MAX_UTF8_SEQUENCE_BYTES, NATIVE, NETWORK_BODY_MAX_SIZE, NETWORK_BODY_READ_TIMEOUT_MS (+1 more))
- **TURBO_MODULE_BREADCRUMB_CATEGORY** (`packages/core/src/js/integrations/turboModuleContext.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, NATIVE, SCOPE_SPAN_FIELD, SPAN_THREAD_ID, SPAN_THREAD_NAME, SPAN_THREAD_NAME_JAVASCRIPT (+1 more))
- **NATIVE** (`packages/core/src/js/wrapper.ts`): UI_COMPONENT (deps: DEFAULT_BUNDLE_NAME, MOBILE_REPLAY_INTEGRATION_NAME, ReactNativeLibraries, SDK_NAME, SDK_PACKAGE_NAME, SDK_VERSION)
- **SENTRY_DISCARD_REASON_ATTRIBUTE** (`packages/core/src/js/tracing/onSpanEndUtils.ts`): UI_COMPONENT (deps: DEFAULT_NAVIGATION_SPAN_NAME, SCOPE_SPAN_FIELD, SPAN_THREAD_ID, SPAN_THREAD_NAME, SPAN_THREAD_NAME_JAVASCRIPT, SPAN_THREAD_NAME_MAIN)
- **REPLAY_RESOLVED_RESPONSE_BODY_HINT_KEY** (`packages/core/src/js/replay/xhrUtils.ts`): UI_COMPONENT (deps: BLOB_DECODE_FAILED, DEFAULT_NETWORK_HEADERS, MAX_UTF8_SEQUENCE_BYTES, NETWORK_BODY_MAX_SIZE, NETWORK_BODY_READ_TIMEOUT_MS)
- **EditScreenInfo** (`samples/expo/components/EditScreenInfo.tsx`): UI_COMPONENT (deps: ExternalLink, MonoText, Text, View)
- **OTA_UPDATES_CONTEXT_KEY** (`packages/core/src/js/integrations/expocontext.ts`): UI_COMPONENT (deps: NATIVE, ReactNativeClient, TestClient)
- **CALLBACK_MAX_AGE_MS** (`packages/core/src/js/turbomodule/turboModuleCallbacks.ts`): UI_COMPONENT (deps: HISTOGRAM_BUCKETS_MS, HISTOGRAM_BUCKET_LABELS)
- **DEFAULT_BUNDLE_NAME** (`packages/core/src/js/profiling/hermes.ts`): UI_COMPONENT (deps: ANDROID_DEFAULT_BUNDLE_NAME, IOS_DEFAULT_BUNDLE_NAME)
- **FALLBACK_TIMEOUT_MS** (`packages/core/src/js/utils/sentryeventemitterfallback.ts`): UI_COMPONENT (deps: NATIVE, NewFrameEventName)
- **MAX_PENDING_CALLBACK_CALLS** (`packages/core/src/js/turbomodule/turboModuleCallbacks.ts`): UI_COMPONENT (deps: HISTOGRAM_BUCKETS_MS, HISTOGRAM_BUCKET_LABELS)
- **MonoText** (`samples/expo/components/StyledText.tsx`): UI_COMPONENT (deps: Text, View)
- **TestClient** (`packages/core/test/replay/mobilereplay.sampling.test.ts`): SERVICE (deps: MOBILE_REPLAY_INTEGRATION_NAME, NATIVE)
- **AUTOMATIC_WEBVIEW_HOST** (`samples/react-native/src/Screens/WebviewAutomaticScreen.tsx`): UI_COMPONENT (deps: SENTRY_INTERNAL_DSN)
- **ArticleCard** (`samples/react-native/src/components/ArticleCard.tsx`): UI_COMPONENT (deps: TimeToFullDisplay)
- **BACKGROUND_ANIMATION_DURATION** (`packages/core/src/js/feedback/FeedbackFormManager.tsx`): UI_COMPONENT (deps: OnShakeEventName)
- **DEFAULT_RAGE_TAP_THRESHOLD** (`packages/core/src/js/ragetap.ts`): UI_COMPONENT (deps: INTEGRATION_NAME)
- **DEFAULT_RAGE_TAP_TIME_WINDOW** (`packages/core/src/js/ragetap.ts`): UI_COMPONENT (deps: INTEGRATION_NAME)
- **FeedbackWidgetManager** (`packages/core/src/js/feedback/FeedbackFormManager.tsx`): UI_COMPONENT (deps: OnShakeEventName)
- **INTEGRATION_NAME** (`packages/core/src/js/integrations/appRegistry.ts`): UI_COMPONENT (deps: ReactNativeLibraries)
- **INTEGRATION_NAME** (`packages/core/src/js/integrations/deeplink.ts`): UI_COMPONENT (deps: TimeToFullDisplay)
- **NAVIGATION_CONTAINER_INTEGRATION_NAME** (`packages/core/src/js/NavigationContainer.tsx`): UI_COMPONENT (deps: INTEGRATION_NAME)
- **NavigationContainer** (`packages/core/src/js/NavigationContainer.tsx`): UI_COMPONENT (deps: INTEGRATION_NAME)
- **NewFrameEventName** (`packages/core/src/js/utils/sentryeventemitter.ts`): UI_COMPONENT (deps: NATIVE)
- **NewsScreen** (`samples/react-native/src/Screens/SpaceflightNewsScreen.tsx`): UI_COMPONENT (deps: ArticleCard)
- **OnShakeEventName** (`packages/core/src/js/feedback/ShakeToReportBug.ts`): UI_COMPONENT (deps: NATIVE)
- **PULL_DOWN_CLOSE_THRESHOLD** (`packages/core/src/js/feedback/FeedbackFormManager.tsx`): UI_COMPONENT (deps: OnShakeEventName)
- **SENTRY_BABEL_TRANSFORMER_OPTIONS** (`packages/core/src/js/tools/sentryBabelTransformerUtils.ts`): UI_COMPONENT (deps: ErrorBoundary)
- **SENTRY_DEFAULT_BABEL_TRANSFORMER_PATH** (`packages/core/src/js/tools/sentryBabelTransformerUtils.ts`): UI_COMPONENT (deps: ErrorBoundary)
- **SLIDE_ANIMATION_DURATION** (`packages/core/src/js/feedback/FeedbackFormManager.tsx`): UI_COMPONENT (deps: OnShakeEventName)
- **TURBO_MODULE_SPAN_NAME** (`samples/react-native/src/Screens/TurboModuleScreen.tsx`): UI_COMPONENT (deps: TimeToFullDisplay)
- **@sentry/expo-upload-sourcemaps** (`packages/expo-upload-sourcemaps/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (28.67/100)
- **Technical Debt Score**: 71.33
- **Estimated Remediation Effort**: 290.48h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=2.80, max_cc=97, duplication=83.26%, dead_code=26 |
| Dependency Health | `B` | 81.11 | 0.15 | dependencies=296, outdated=0, vulnerable=23, has_lockfile=False |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=1.89, max_cognitive=216, fitness_violations=53, oversized_files=9 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=26, operational_antipatterns=52, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=29, secrets=0, pipeline_security_findings=35 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> SCOPE_SPAN_FIELD -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> SPAN_THREAD_ID -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> SPAN_THREAD_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> SPAN_THREAD_NAME_JAVASCRIPT -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> SPAN_THREAD_NAME_MAIN -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> SCOPE_SPAN_FIELD -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> SPAN_THREAD_ID -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> SPAN_THREAD_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> SPAN_THREAD_NAME_JAVASCRIPT -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> SPAN_THREAD_NAME_MAIN -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> SCOPE_SPAN_FIELD -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> SPAN_THREAD_ID -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> SPAN_THREAD_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> SPAN_THREAD_NAME_JAVASCRIPT -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> SPAN_THREAD_NAME_MAIN -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> UI_PROFILING_INTEGRATION_NAME -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> UI_PROFILING_INTEGRATION_NAME -> SCOPE_SPAN_FIELD -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> UI_PROFILING_INTEGRATION_NAME -> SPAN_THREAD_ID -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> UI_PROFILING_INTEGRATION_NAME -> SPAN_THREAD_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> UI_PROFILING_INTEGRATION_NAME -> SPAN_THREAD_NAME_JAVASCRIPT -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> ReactNativeClient -> UI_PROFILING_INTEGRATION_NAME -> SPAN_THREAD_NAME_MAIN -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SCOPE_SPAN_FIELD -> ReactNativeClient -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SCOPE_SPAN_FIELD -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SCOPE_SPAN_FIELD -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SCOPE_SPAN_FIELD -> ReactNativeClient -> UI_PROFILING_INTEGRATION_NAME -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_ID -> ReactNativeClient -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_ID -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_ID -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_ID -> ReactNativeClient -> UI_PROFILING_INTEGRATION_NAME -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_NAME -> ReactNativeClient -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_NAME -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_NAME -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_NAME -> ReactNativeClient -> UI_PROFILING_INTEGRATION_NAME -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_NAME_JAVASCRIPT -> ReactNativeClient -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_NAME_JAVASCRIPT -> ReactNativeClient -> HERMES_CHUNK_DURATION_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DEFAULT_NAVIGATION_SPAN_NAME -> SENTRY_DISCARD_REASON_ATTRIBUTE -> SPAN_THREAD_NAME_JAVASCRIPT -> ReactNativeClient -> TRACE_STOP_DELAY_MS -> DEFAULT_NAVIGATION_SPAN_NAME)
- ... (+13 more fitness violations)

### Workspace Packages
- **sentry-react-native-e2e-tests** (`dev-packages/e2e-tests`, react_ts_js, yarn) -> internal deps: `@sentry/react-native`
- **sentry-react-native-type-check** (`dev-packages/type-check`, react_ts_js, yarn)
- **sentry-react-native-samples-utils** (`dev-packages/utils`, react_ts_js, yarn)
- **@sentry/react-native** (`packages/core`, react_ts_js, yarn) -> internal deps: `@sentry/expo-upload-sourcemaps`
- **@sentry/expo-upload-sourcemaps** (`packages/expo-upload-sourcemaps`, react_ts_js, yarn)
- **sentry-react-native-expo-sample** (`samples/expo`, react_ts_js, yarn) -> internal deps: `@sentry/react-native, sentry-react-native-samples-utils`
- **sentry-react-native-sample** (`samples/react-native`, react_ts_js, yarn) -> internal deps: `@sentry/react-native, sentry-react-native-samples-utils`
- **sentry-react-native-macos-sample** (`samples/react-native-macos`, react_ts_js, yarn) -> internal deps: `@sentry/react-native, sentry-react-native-samples-utils`
- **sentry-react-native-tvos-sample** (`samples/react-native-tvos`, react_ts_js, yarn) -> internal deps: `@sentry/react-native, sentry-react-native-samples-utils`
- **sentry-react-native-visionos-sample** (`samples/react-native-visionos`, react_ts_js, yarn) -> internal deps: `@sentry/react-native, sentry-react-native-samples-utils`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 296 | **Vulnerabilities**: 29 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2j26-frm8-cmj9`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2j26-frm8-cmj9`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2j26-frm8-cmj9`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2j26-frm8-cmj9`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.22.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.25.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.25.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-68c2-4mpx-qh95`** `@sentry/react-native` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8474-xrp6-wh69`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8474-xrp6-wh69`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8474-xrp6-wh69`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8474-xrp6-wh69`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-89vf-4333-qx8v`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-89vf-4333-qx8v`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-89vf-4333-qx8v`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-89vf-4333-qx8v`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/runtime` `7.22.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/runtime` `7.25.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/runtime` `7.25.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/runtime` `7.26.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cg4j-q9v8-6v38`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cg4j-q9v8-6v38`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cg4j-q9v8-6v38`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cg4j-q9v8-6v38`** `activesupport` `6.1.7.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r937-wjx7-w2jp`** `org.jetbrains.kotlin:kotlin-gradle-plugin` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r937-wjx7-w2jp`** `org.jetbrains.kotlin:kotlin-gradle-plugin` `` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `androidx.appcompat:appcompat` `1.4.1` (Maven, `packages/core/RNSentryAndroidTester/app/build.gradle`)
- `androidx.appcompat:appcompat` `1.7.0` (Maven, `samples/react-native/android/app/build.gradle`)
- `androidx.core:core-ktx` `1.7.0` (Maven, `packages/core/RNSentryAndroidTester/app/build.gradle`)
- `androidx.test:core-ktx` `1.6.1` (Maven, `packages/core/RNSentryAndroidTester/app/build.gradle`)
- `com.android.tools.build:gradle` `*` (Maven, `samples/react-native-tvos/android/build.gradle`)
- `com.android.tools.build:gradle` `*` (Maven, `samples/react-native/android/build.gradle`)
- `com.facebook.react:hermes-android` `*` (Maven, `samples/react-native-tvos/android/app/build.gradle`)
- `com.facebook.react:hermes-android` `*` (Maven, `samples/react-native/android/app/build.gradle`)
- `com.facebook.react:react-android` `*` (Maven, `samples/react-native-tvos/android/app/build.gradle`)
- `com.facebook.react:react-android` `*` (Maven, `samples/react-native/android/app/build.gradle`)
- `com.facebook.react:react-android` `0.72.0` (Maven, `packages/core/RNSentryAndroidTester/app/build.gradle`)
- `com.facebook.react:react-native` `*` (Maven, `packages/core/android/build.gradle`)
- `com.facebook.react:react-native-gradle-plugin` `*` (Maven, `samples/react-native-tvos/android/build.gradle`)
- `com.facebook.react:react-native-gradle-plugin` `*` (Maven, `samples/react-native/android/build.gradle`)
- `com.google.android.material:material` `1.5.0` (Maven, `packages/core/RNSentryAndroidTester/app/build.gradle`)
- `com.google.android:android` `4.1.1.4` (Maven, `packages/core/android/expo-stubs/build.gradle`)
- `io.sentry:sentry` `8.69.1` (Maven, `packages/core/android/replay-stubs/build.gradle`)
- `io.sentry:sentry-android` `8.69.1` (Maven, `packages/core/android/build.gradle`)
- `io.sentry:sentry-android` `8.69.1` (Maven, `packages/core/android/expo-handler/build.gradle`)
- `io.sentry:sentry-android-gradle-plugin` `6.30.0` (Maven, `samples/react-native/android/build.gradle`)
- `io.sentry:sentry-spotlight` `8.69.1` (Maven, `packages/core/android/build.gradle`)
- `junit:junit` `4.13.2` (Maven, `packages/core/RNSentryAndroidTester/app/build.gradle`)
- `junit:junit` `4.13.2` (Maven, `packages/core/android/build.gradle`)
- `org.jetbrains.kotlin:kotlin-gradle-plugin` `*` (Maven, `samples/react-native-tvos/android/build.gradle`)
- `org.jetbrains.kotlin:kotlin-gradle-plugin` `*` (Maven, `samples/react-native/android/build.gradle`)
- `org.mockito.kotlin:mockito-kotlin` `5.2.1` (Maven, `packages/core/RNSentryAndroidTester/app/build.gradle`)
- `org.mockito:mockito-core` `5.10.0` (Maven, `packages/core/RNSentryAndroidTester/app/build.gradle`)
- `org.mockito:mockito-core` `5.12.0` (Maven, `packages/core/android/build.gradle`)
- `org.robolectric:robolectric` `4.14.1` (Maven, `packages/core/RNSentryAndroidTester/app/build.gradle`)
- `abbrev` `*` (gem, `samples/react-native-tvos/Gemfile`)
- ... (+266 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_dev_packages_e2e_tests["dev-packages/e2e-tests"]:::atlasCategory
        mod_dev_packages_type_check["dev-packages/type-check"]:::atlasCategory
        mod_packages_core["packages/core"]:::atlasCategory
        mod_packages_core_RNSentryAndroidTester["packages/core/RNSentryAndroidTester"]:::atlasCategory
        mod_packages_expo_upload_sourcemaps["packages/expo-upload-sourcemaps"]:::atlasCategory
        mod_samples_expo["samples/expo"]:::atlasCategory
        mod_samples_react_native["samples/react-native"]:::atlasCategory
        mod_samples_react_native_macos["samples/react-native-macos"]:::atlasCategory
        mod_samples_react_native_tvos["samples/react-native-tvos"]:::atlasCategory
        mod_samples_react_native_visionos["samples/react-native-visionos"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_buildandtest_yml_job_api_report["buildandtest.yml#job_api_report"]:::atlasJob
        job_buildandtest_yml_job_bundle["buildandtest.yml#job_bundle"]:::atlasJob
        job_buildandtest_yml_job_type_check["buildandtest.yml#job_type_check"]:::atlasJob
        job_detect_changes_yml_changes["detect-changes.yml#changes"]:::atlasJob
        job_e2e_v2_yml_react_native_build["e2e-v2.yml#react-native-build"]:::atlasJob
        job_e2e_v2_yml_react_native_test["e2e-v2.yml#react-native-test"]:::atlasJob
        job_native_tests_yml_test_android["native-tests.yml#test-android"]:::atlasJob
        job_native_tests_yml_test_ios["native-tests.yml#test-ios"]:::atlasJob
        job_sample_application_expo_yml_build_android["sample-application-expo.yml#build-android"]:::atlasJob
        job_sample_application_expo_yml_build_ios["sample-application-expo.yml#build-ios"]:::atlasJob
        job_sample_application_expo_yml_build_web["sample-application-expo.yml#build-web"]:::atlasJob
        job_sample_application_yml_build_macos["sample-application.yml#build-macos"]:::atlasJob
        job_sample_application_yml_build_tvos["sample-application.yml#build-tvos"]:::atlasJob
        job_sample_application_yml_build_visionos["sample-application.yml#build-visionos"]:::atlasJob
        job_spm_application_yml_build_ios["spm-application.yml#build-ios"]:::atlasJob
        job_testflight_yml_upload_to_testflight["testflight.yml#upload_to_testflight"]:::atlasJob
        job_verify_pr_spike_yml_fetch["verify-pr-spike.yml#fetch"]:::atlasJob
    end
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_e2e_v2_yml_react_native_build
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_e2e_v2_yml_react_native_test
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_verify_pr_spike_yml_fetch
    mod_dev_packages_type_check -->|BUILT_BY| job_buildandtest_yml_job_type_check
    mod_packages_core -->|BUILT_BY| job_buildandtest_yml_job_api_report
    mod_packages_core -->|BUILT_BY| job_detect_changes_yml_changes
    mod_packages_core -->|BUILT_BY| job_native_tests_yml_test_ios
    mod_packages_core -->|BUILT_BY| job_spm_application_yml_build_ios
    mod_packages_core_RNSentryAndroidTester -->|BUILT_BY| job_native_tests_yml_test_android
    mod_packages_expo_upload_sourcemaps -->|BUILT_BY| job_spm_application_yml_build_ios
    mod_samples_expo -->|BUILT_BY| job_sample_application_expo_yml_build_android
    mod_samples_expo -->|BUILT_BY| job_sample_application_expo_yml_build_ios
    mod_samples_expo -->|BUILT_BY| job_sample_application_expo_yml_build_web
    mod_samples_react_native -->|BUILT_BY| job_buildandtest_yml_job_bundle
    mod_samples_react_native -->|BUILT_BY| job_testflight_yml_upload_to_testflight
    mod_samples_react_native_macos -->|BUILT_BY| job_sample_application_yml_build_macos
    mod_samples_react_native_tvos -->|BUILT_BY| job_sample_application_yml_build_tvos
    mod_samples_react_native_visionos -->|BUILT_BY| job_sample_application_yml_build_visionos
```

- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `e2e-v2.yml#react-native-build` (ci_job)
- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `e2e-v2.yml#react-native-test` (ci_job)
- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `verify-pr-spike.yml#fetch` (ci_job)
- `dev-packages/type-check` (code_module) --[BUILT_BY]--> `buildandtest.yml#job_type_check` (ci_job)
- `packages/core` (code_module) --[BUILT_BY]--> `buildandtest.yml#job_api_report` (ci_job)
- `packages/core` (code_module) --[BUILT_BY]--> `detect-changes.yml#changes` (ci_job)
- `packages/core` (code_module) --[BUILT_BY]--> `native-tests.yml#test-ios` (ci_job)
- `packages/core` (code_module) --[BUILT_BY]--> `spm-application.yml#build-ios` (ci_job)
- `packages/core/RNSentryAndroidTester` (code_module) --[BUILT_BY]--> `native-tests.yml#test-android` (ci_job)
- `packages/expo-upload-sourcemaps` (code_module) --[BUILT_BY]--> `spm-application.yml#build-ios` (ci_job)
- `samples/expo` (code_module) --[BUILT_BY]--> `sample-application-expo.yml#build-android` (ci_job)
- `samples/expo` (code_module) --[BUILT_BY]--> `sample-application-expo.yml#build-ios` (ci_job)
- `samples/expo` (code_module) --[BUILT_BY]--> `sample-application-expo.yml#build-web` (ci_job)
- `samples/react-native` (code_module) --[BUILT_BY]--> `buildandtest.yml#job_bundle` (ci_job)
- `samples/react-native` (code_module) --[BUILT_BY]--> `testflight.yml#upload_to_testflight` (ci_job)
- `samples/react-native-macos` (code_module) --[BUILT_BY]--> `sample-application.yml#build-macos` (ci_job)
- `samples/react-native-tvos` (code_module) --[BUILT_BY]--> `sample-application.yml#build-tvos` (ci_job)
- `samples/react-native-visionos` (code_module) --[BUILT_BY]--> `sample-application.yml#build-visionos` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — getsentry/sentry-react-native
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["getsentry/sentry-react-native (26 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (17 workflows · 59 jobs)"]
    direction TB
    subgraph sg_wf_1_Build___Test["Build & Test (11 jobs)"]
      direction TB
      wf_1_Build___Test(["Trigger: Build & Test"]):::atlasWorkflow
      job_1_diff_check["diff_check"]:::atlasJob
      job_1_job_test["job_test"]:::atlasJob
      job_1_job_native_link_check["job_native_link_check"]:::atlasJob
      wf_1_Build___Test --> job_1_diff_check
      job_1_diff_check --> job_1_job_test
      job_1_diff_check --> job_1_job_native_link_check
    end
    pipeline_root --> wf_1_Build___Test
    subgraph sg_wf_9_End_to_End_Tests_V2["End-to-End Tests V2 (6 jobs)"]
      direction TB
      wf_9_End_to_End_Tests_V2(["Trigger: End-to-End Tests V2"]):::atlasWorkflow
      job_9_ready_to_merge_gate["ready-to-merge-gate"]:::atlasJob
      job_9_diff_check["diff_check"]:::atlasJob
      job_9_detect_changes["detect-changes"]:::atlasJob
      wf_9_End_to_End_Tests_V2 --> job_9_ready_to_merge_gate
      job_9_ready_to_merge_gate --> job_9_diff_check
      job_9_ready_to_merge_gate --> job_9_detect_changes
    end
    pipeline_root --> wf_9_End_to_End_Tests_V2
    subgraph sg_wf_17_Sample_Application["Sample Application (11 jobs)"]
      direction TB
      wf_17_Sample_Application(["Trigger: Sample Application"]):::atlasWorkflow
      job_17_ready_to_merge_gate["ready-to-merge-gate"]:::atlasJob
      job_17_diff_check["diff_check"]:::atlasJob
      job_17_detect_changes["detect-changes"]:::atlasJob
      wf_17_Sample_Application --> job_17_ready_to_merge_gate
      job_17_ready_to_merge_gate --> job_17_diff_check
      job_17_ready_to_merge_gate --> job_17_detect_changes
    end
    pipeline_root --> wf_17_Sample_Application
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (4 workflows · 13 jobs)"]
    direction TB
    subgraph sg_wf_10_iOS_Crash_Screenshot_No_Freeze["iOS Crash Screenshot No-Freeze (2 jobs)"]
      direction TB
      wf_10_iOS_Crash_Screenshot_No_Freeze(["Trigger: iOS Crash Screenshot No-Freeze"]):::atlasWorkflow
      job_10_ready_to_merge_gate["ready-to-merge-gate"]:::atlasJob
      job_10_verify["verify"]:::atlasJob
      wf_10_iOS_Crash_Screenshot_No_Freeze --> job_10_ready_to_merge_gate
      job_10_ready_to_merge_gate --> job_10_verify
    end
    pipeline_root --> wf_10_iOS_Crash_Screenshot_No_Freeze
    subgraph sg_wf_23_Update_Dependencies["Update Dependencies (8 jobs)"]
      direction TB
      wf_23_Update_Dependencies(["Trigger: Update Dependencies"]):::atlasWorkflow
      job_23_android["android"]:::atlasJob
      job_23_cocoa["cocoa"]:::atlasJob
      job_23_javascript["javascript"]:::atlasJob
      wf_23_Update_Dependencies --> job_23_android
      wf_23_Update_Dependencies --> job_23_cocoa
      wf_23_Update_Dependencies --> job_23_javascript
    end
    pipeline_root --> wf_23_Update_Dependencies
  end
  subgraph sg_grp_2_Automation___Other["Automation & Other (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_8_Detect_Changes["Detect Changes (1 jobs)"]
      direction TB
      wf_8_Detect_Changes(["Trigger: Detect Changes"]):::atlasWorkflow
      job_8_changes["changes"]:::atlasJob
      wf_8_Detect_Changes --> job_8_changes
    end
    pipeline_root --> wf_8_Detect_Changes
    subgraph sg_wf_13_Ready_to_Merge_Workflow["Ready to Merge Workflow (1 jobs)"]
      direction TB
      wf_13_Ready_to_Merge_Workflow(["Trigger: Ready to Merge Workflow"]):::atlasWorkflow
      job_13_ready_to_merge_gate["ready-to-merge-gate"]:::atlasJob
      wf_13_Ready_to_Merge_Workflow --> job_13_ready_to_merge_gate
    end
    pipeline_root --> wf_13_Ready_to_Merge_Workflow
  end
  subgraph sg_grp_3_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    wf_14_Automation__Notify_issues_for_release["Automation: Notify issues for release (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_14_Automation__Notify_issues_for_release
    wf_15_Release["Release (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_15_Release
  end
  subgraph sg_grp_4_Security___Governance["Security & Governance (1 workflows · 2 jobs)"]
    direction TB
    wf_6_CodeQL["CodeQL (2 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_6_CodeQL
  end
  wf_more["+16 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
