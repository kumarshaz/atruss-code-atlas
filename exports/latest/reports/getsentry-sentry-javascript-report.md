---
title: Architecture — getsentry/sentry-javascript
description: Arc42 and Pipeline report for getsentry/sentry-javascript
---

# Repository Architecture Analysis: getsentry/sentry-javascript

## Metadata
- **SHA**: `c1af3050631e281728b4aadec5501c6d8579be69`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.84
- **avg_cyclomatic_complexity**: 1.67
- **component_count**: 1406
- **dead_code_count**: 64
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 92.67
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 9997
- **fitness_passed**: False
- **fitness_violation_count**: 12
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 821234
- **max_cognitive_complexity**: 77
- **max_cyclomatic_complexity**: 38
- **sloc**: 623761
- **test_file_count**: 2491

# Architecture: getsentry/sentry-javascript

## Context
- **Repository**: `getsentry/sentry-javascript`
- **SHA**: `c1af3050631e281728b4aadec5501c6d8579be69`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — getsentry/sentry-javascript
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["getsentry/sentry-javascript (1406 components)"]):::atlasRoot
    subgraph sg_dir_0_dev_packages["dev-packages (1218)"]
      direction TB
      dir_0_dev_packages["dev-packages (1218)"]:::atlasCategory
      sub_0_0_e2e_tests["e2e-tests (853)"]:::atlasWorkflow
      dir_0_dev_packages --> sub_0_0_e2e_tests
      sub_0_1_node_integration_tests["node-integration-tests (312)"]:::atlasWorkflow
      dir_0_dev_packages --> sub_0_1_node_integration_tests
      sub_0_2_bundler_plugin_integration_tests["bundler-plugin-integration-tests (28)"]:::atlasWorkflow
      dir_0_dev_packages --> sub_0_2_bundler_plugin_integration_tests
      sub_0_more["+13 more submodules (25)"]:::atlasMore
      dir_0_dev_packages --> sub_0_more
    end
    repo_root --> dir_0_dev_packages
    subgraph sg_dir_1_packages["packages (187)"]
      direction TB
      dir_1_packages["packages (187)"]:::atlasCategory
      sub_1_0_bundler_plugins["bundler-plugins (41)"]:::atlasWorkflow
      dir_1_packages --> sub_1_0_bundler_plugins
      sub_1_1_hono["hono (22)"]:::atlasWorkflow
      dir_1_packages --> sub_1_1_hono
      sub_1_2_server_utils["server-utils (12)"]:::atlasWorkflow
      dir_1_packages --> sub_1_2_server_utils
      sub_1_more["+47 more submodules (112)"]:::atlasMore
      dir_1_packages --> sub_1_more
    end
    repo_root --> dir_1_packages
    dir_2__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_2__root_
    sub_1_0_bundler_plugins -.->|"104 deps"| sub_0_0_e2e_tests
    sub_0_0_e2e_tests -.->|"47 deps"| sub_0_1_node_integration_tests
    sub_1_more -.->|"47 deps"| sub_0_0_e2e_tests
    sub_1_more -.->|"42 deps"| sub_0_1_node_integration_tests
    sub_0_0_e2e_tests -.->|"39 deps"| sub_1_more
    sub_1_2_server_utils -.->|"24 deps"| sub_0_0_e2e_tests
    sub_1_0_bundler_plugins -.->|"19 deps"| sub_0_1_node_integration_tests
    sub_1_2_server_utils -.->|"18 deps"| sub_1_more
    sub_1_more -.->|"10 deps"| sub_1_0_bundler_plugins
    sub_1_2_server_utils -.->|"9 deps"| sub_0_1_node_integration_tests
    sub_0_0_e2e_tests -.->|"8 deps"| sub_0_2_bundler_plugin_integration_tests
    sub_1_0_bundler_plugins -.->|"8 deps"| sub_0_more
```

## Component Details

Showing top 60 representative components out of 1406 across 3 module group(s):

- **Module `dev-packages`** (1218 components — API_ROUTE: 559, UI_COMPONENT: 415, MODULE: 216)
- **Module `packages`** (187 components — UI_COMPONENT: 67, MODULE: 57, SERVICE: 33)
- **Module `(root)`** (1 components — MODULE: 1)

- **GET_api_sessions_:id** (`packages/nuxt/test/server/tracingChannels.test.ts`): API_ROUTE (deps: GET_api_anchor, GET_api_error, GET_assets_*path, GET_bounce, GET_check, GET_done (+19 more))
- **UNKNOWN_COMPONENT** (`packages/react/src/errorboundary.tsx`): UI_COMPONENT (deps: API_api_error, API_api_pages-router-api-error, API_api_request-error, API_api_test-error, ActionError, ClickError (+18 more))
- **AddToCart** (`packages/bundler-plugins/test/babel-plugin/sentry-label.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **App** (`packages/bundler-plugins/test/babel-plugin/experimental.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **App** (`packages/bundler-plugins/test/babel-plugin/test-plugin.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **Card** (`packages/bundler-plugins/test/babel-plugin/sentry-label.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **Client** (`packages/server-utils/test/orchestrion/moduleInjectedTransform.test.ts`): SERVICE (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **Header** (`packages/bundler-plugins/test/babel-plugin/sentry-label.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **IgnoredComp** (`packages/bundler-plugins/test/babel-plugin/sentry-label.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **MyComponent** (`packages/bundler-plugins/test/babel-plugin/sentry-label.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **SaveButton** (`packages/bundler-plugins/test/babel-plugin/sentry-label.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **TestComponent** (`packages/bundler-plugins/test/babel-plugin/experimental.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **TestComponent** (`packages/bundler-plugins/test/babel-plugin/test-plugin.test.ts`): UI_COMPONENT (deps: API_api_index, API_durable-object_index, ErrorBoundary, GET_error_:param, GET_hello_:name, GET_json (+10 more))
- **FakeClient** (`packages/core/test/lib/integrations/fetch.test.ts`): SERVICE (deps: BedrockClient, BrowserClient, BunClient, CDPClient, Client, ClientErrorPage (+8 more))
- **MockClient** (`packages/browser/test/tracing/request.test.ts`): SERVICE (deps: BedrockClient, BrowserClient, BunClient, CDPClient, Client, ClientErrorPage (+8 more))
- **SupabaseClient** (`packages/core/test/lib/integrations/reportSdkConfig.test.ts`): SERVICE (deps: BedrockClient, BrowserClient, BunClient, CDPClient, Client, ClientErrorPage (+7 more))
- **Client** (`packages/core/src/client.ts`): SERVICE (deps: APP_NAME, DEFAULT_IGNORED_ELEMENTS, DEFAULT_SERVER_EXTERNAL_PACKAGES, DbIoredis, Dialog, GET_test-normalized-request (+6 more))
- **NodeClient** (`packages/core/src/client.ts`): SERVICE (deps: APP_NAME, DEFAULT_IGNORED_ELEMENTS, DEFAULT_SERVER_EXTERNAL_PACKAGES, DbIoredis, Dialog, GET_test-normalized-request (+6 more))
- **ServerRuntimeClient** (`packages/core/src/server-runtime-client.ts`): SERVICE (deps: BedrockClient, BrowserClient, BunClient, CDPClient, Client, ClientErrorPage (+6 more))
- **TestClient** (`packages/core/test/mocks/client.ts`): SERVICE (deps: BedrockClient, BrowserClient, BunClient, CDPClient, Client, ClientErrorPage (+6 more))
- **TestClient** (`packages/server-utils/test/tracing-channel.test.ts`): SERVICE (deps: BedrockClient, BrowserClient, BunClient, CDPClient, Client, ClientErrorPage (+6 more))
- **Dialog** (`packages/feedback/src/modal/components/Dialog.tsx`): UI_COMPONENT (deps: APP_NAME, DEFAULT_IGNORED_ELEMENTS, DEFAULT_SERVER_EXTERNAL_PACKAGES, DialogHeader, Form, KNOWN_INCOMPATIBLE_PLUGINS (+5 more))
- **FeedbackPage** (`dev-packages/e2e-tests/test-applications/nextjs-16/app/feedback/page.tsx`): UI_COMPONENT (deps: AttachToFeedbackButton, CrashReportButton, CreateFeedbackFormButton, FeedbackButton, MyFeedbackForm, ThemeSwitcher (+3 more))
- **GET_error_:cause** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_error_:cause** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_error_:cause** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_http-exception_:code** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_http-exception_:code** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_http-exception_:code** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_linked-error** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_linked-error** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_linked-error** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_root** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_root** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_root** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_sdk-error** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-late-get** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-late-get** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-late-get** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-log** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-log** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-main-inline_combined_resource** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-main-inline_combined_resource** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-main-inline_combined_resource** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-main-inline_get** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-main-inline_get** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-main-inline_get** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-outgoing-fetch** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-outgoing-fetch** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-param_:paramId** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-param_:paramId** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-param_:paramId** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-trace-headers** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **GET_test-trace-headers** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **POST_test-main-inline_post** (`dev-packages/e2e-tests/test-applications/hono-4-legacy/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **POST_test-main-inline_post** (`dev-packages/e2e-tests/test-applications/hono-4/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **POST_test-main-inline_post** (`dev-packages/e2e-tests/test-applications/hono-5/src/routes.ts`): API_ROUTE (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, Route (+2 more))
- **ScreenshotEditorFactory** (`packages/feedback/src/screenshot/components/ScreenshotEditor.tsx`): UI_COMPONENT (deps: APP_NAME, DEFAULT_IGNORED_ELEMENTS, DEFAULT_SERVER_EXTERNAL_PACKAGES, IconCloseFactory, KNOWN_INCOMPATIBLE_PLUGINS, RELEASE (+2 more))
- **Route** (`dev-packages/e2e-tests/test-applications/tanstackstart-react-static/app/routes/api.test-middleware.ts`): UI_COMPONENT (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, SENTRY_INTERNAL (+1 more))
- **Route** (`dev-packages/e2e-tests/test-applications/tanstackstart-react-static/app/routes/test-middleware.tsx`): UI_COMPONENT (deps: API_api_endpoint-behind-faulty-middleware, API_api_endpoint-behind-middleware, ErrorMiddlewarePage, GET_replace-error, MultiMiddlewarePage, SENTRY_INTERNAL (+1 more))

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (27.38/100)
- **Technical Debt Score**: 72.62
- **Estimated Remediation Effort**: 2258.19h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=1.67, max_cc=38, duplication=92.67%, dead_code=64 |
| Dependency Health | `C` | 72.56 | 0.15 | dependencies=2975, outdated=0, vulnerable=740, has_lockfile=False |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=0.84, max_cognitive=77, fitness_violations=12, oversized_files=2 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=26, operational_antipatterns=33, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=2040, secrets=0, pipeline_security_findings=73 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (App -> ErrorBoundary -> App)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (App -> ErrorBoundary -> Layout -> App)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (App -> Layout -> App)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (App -> Layout -> ErrorBoundary -> App)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ErrorBoundary -> Layout -> ErrorBoundary)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Project -> ServerActionPage -> Project)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Route -> WithMiddlewarePage -> Route)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ServerLoaderErrorPage -> ServerLoaderPage -> ServerLoaderErrorPage)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ServerRuntimeClient -> TestClient -> ServerRuntimeClient)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (92.67) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (77.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (38.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@sentry-internal/browser-integration-tests** (`dev-packages/browser-integration-tests`, react_ts_js, pnpm) -> internal deps: `@sentry/browser, @sentry/browser-utils, @sentry/core, @sentry/replay, @sentry/replay-canvas, @sentry/wasm`
- **@sentry-internal/browser-min-version-tests** (`dev-packages/browser-min-version-tests`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/test-utils`
- **@sentry-internal/bun-integration-tests** (`dev-packages/bun-integration-tests`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/node-integration-tests, @sentry/bun, @sentry/core, @sentry/hono`
- **@sentry-internal/bundler-plugin-integration-tests** (`dev-packages/bundler-plugin-integration-tests`, react_ts_js, pnpm) -> internal deps: `@sentry/bundler-plugins`
- **@sentry-internal/bundler-tests** (`dev-packages/bundler-tests`, react_ts_js, pnpm) -> internal deps: `@sentry/astro, @sentry/browser, @sentry/bun, @sentry/cloudflare, @sentry/deno, @sentry/nextjs, @sentry/nitro, @sentry/node, @sentry/nuxt, @sentry/react-router, @sentry/remix, @sentry/solid, @sentry/solidstart, @sentry/sveltekit, @sentry/tanstackstart-react, @sentry/vercel-edge`
- **@sentry-internal/clear-cache-gh-action** (`dev-packages/clear-cache-gh-action`, react_ts_js, pnpm)
- **@sentry-internal/cloudflare-integration-tests** (`dev-packages/cloudflare-integration-tests`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/test-utils, @sentry/cloudflare, @sentry/core, @sentry/hono, @sentry/mcp`
- **@sentry-internal/deno-integration-tests** (`dev-packages/deno-integration-tests`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/node-integration-tests, @sentry/core, @sentry/deno`
- **@sentry-internal/e2e-tests** (`dev-packages/e2e-tests`, react_ts_js, pnpm)
- **@sentry-internal/external-contributor-gh-action** (`dev-packages/external-contributor-gh-action`, react_ts_js, pnpm)
- **@sentry-internal/node-integration-tests** (`dev-packages/node-integration-tests`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry-internal/test-utils, @sentry/aws-serverless, @sentry/core, @sentry/hono, @sentry/node, @sentry/node-native, @sentry/server-runtime-injection, @sentry/server-utils`
- **@sentry-internal/optional-e2e-gh-action** (`dev-packages/optional-e2e-gh-action`, react_ts_js, pnpm)
- **@sentry-internal/rollup-utils** (`dev-packages/rollup-utils`, react_ts_js, pnpm)
- **@sentry-internal/size-limit-gh-action** (`dev-packages/size-limit-gh-action`, react_ts_js, pnpm)
- **@sentry-internal/size-limit-rolldown** (`dev-packages/size-limit-rolldown`, react_ts_js, pnpm)
- **@sentry-internal/test-utils** (`dev-packages/test-utils`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/core`
- **@sentry/angular** (`packages/angular`, react_ts_js, pnpm) -> internal deps: `@sentry/browser, @sentry/core`
- **@sentry/astro** (`packages/astro`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/browser, @sentry/bun, @sentry/bundler-plugins, @sentry/cloudflare, @sentry/core, @sentry/deno, @sentry/node, @sentry/server-runtime-injection, @sentry/server-utils`
- **@sentry/aws-serverless** (`packages/aws-serverless`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/core, @sentry/node, @sentry/server-runtime-injection, @sentry/server-utils`
- **@sentry/browser** (`packages/browser`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/integration-shims, @sentry-internal/rollup-utils, @sentry/browser-utils, @sentry/core, @sentry/feedback, @sentry/replay, @sentry/replay-canvas`
- **@sentry/browser-utils** (`packages/browser-utils`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/core`
- **@sentry/bun** (`packages/bun`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/bundler-plugins, @sentry/core, @sentry/node, @sentry/server-runtime-injection, @sentry/server-utils`
- **@sentry/bundler-plugins** (`packages/bundler-plugins`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry-internal/test-utils, @sentry/core`
- **@sentry/cloudflare** (`packages/cloudflare`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/bundler-plugins, @sentry/core, @sentry/opentelemetry, @sentry/server-utils`
- **@sentry/core** (`packages/core`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils`
- **@sentry/deno** (`packages/deno`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/core, @sentry/server-runtime-injection, @sentry/server-utils`
- **@sentry/effect** (`packages/effect`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/browser, @sentry/core, @sentry/node`
- **@sentry/elysia** (`packages/elysia`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/bun, @sentry/core`
- **@sentry/ember** (`packages/ember`, react_ts_js, pnpm) -> internal deps: `@sentry/browser, @sentry/core`
- **@sentry/esbuild-plugin** (`packages/esbuild-plugin`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/bundler-plugins`
- **@sentry/eslint-config-sdk** (`packages/eslint-config-sdk`, react_ts_js, pnpm) -> internal deps: `@sentry/eslint-plugin-sdk, @sentry/typescript`
- **@sentry/eslint-plugin-sdk** (`packages/eslint-plugin-sdk`, react_ts_js, pnpm)
- **@sentry/feedback** (`packages/feedback`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/core`
- **@sentry/gatsby** (`packages/gatsby`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/bundler-plugins, @sentry/core, @sentry/react`
- **@sentry/google-cloud-serverless** (`packages/google-cloud-serverless`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/core, @sentry/node, @sentry/server-runtime-injection`
- **@sentry/hono** (`packages/hono`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/bun, @sentry/cloudflare, @sentry/core, @sentry/deno, @sentry/node, @sentry/server-utils`
- **@sentry-internal/integration-shims** (`packages/integration-shims`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/core`
- **@sentry/mcp** (`packages/mcp`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/core`
- **@sentry/nestjs** (`packages/nestjs`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/core, @sentry/node, @sentry/server-utils`
- **@sentry/nextjs** (`packages/nextjs`, react_ts_js, pnpm) -> internal deps: `@sentry-internal/rollup-utils, @sentry/browser-utils, @sentry/bun, @sentry/bundler-plugins, @sentry/cloudflare, @sentry/core, @sentry/deno, @sentry/node, @sentry/opentelemetry, @sentry/react, @sentry/server-runtime-injection, @sentry/server-utils, @sentry/vercel-edge`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2975 | **Vulnerabilities**: 2040 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.26.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.26.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.26.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.26.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `14.2.35` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `14.2.35` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `15.5.24` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `16` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-247c-9743-5963`** `fastify` `5.7.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-25v4-hrwm-qj9f`** `mongoose` `9.10.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-25v4-hrwm-qj9f`** `mongoose` `9.10.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-25v4-hrwm-qj9f`** `mongoose` `6.13.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-267c-6grr-h53f`** `next` `16` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26hh-7cqf-hhc6`** `next` `16` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26pp-8wgv-hjvm`** `hono` `4.7.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26w7-cxv4-gfx2`** `astro` `4.16.19` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26w7-cxv4-gfx2`** `astro` `5.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26w7-cxv4-gfx2`** `astro` `5.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26w7-cxv4-gfx2`** `astro` `5.0.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26w7-cxv4-gfx2`** `astro` `6.2.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26w7-cxv4-gfx2`** `astro` `4.16.19` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27mw-82g8-phjj`** `@sveltejs/kit` `2.70.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27mw-82g8-phjj`** `@sveltejs/kit` `2.70.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27mw-82g8-phjj`** `@sveltejs/kit` `2.8.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27mw-82g8-phjj`** `@sveltejs/kit` `2.70.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27mw-82g8-phjj`** `@sveltejs/kit` `2.70.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27mw-82g8-phjj`** `@sveltejs/kit` `2.70.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29g2-3rmr-qm68`** `@sveltejs/kit` `2.8.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2crg-3p73-43xp`** `@sveltejs/kit` `2.8.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2gcr-mfcq-wcc3`** `hono` `4.7.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `react-router` `7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `react-router` `7.13.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `react-router` `7.13.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `react-router` `7.13.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2mw9-3rwf-qwcg`** `tedious` `19.2.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pvr-wf23-7pc7`** `astro` `4.16.19` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pvr-wf23-7pc7`** `astro` `5.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pvr-wf23-7pc7`** `astro` `5.17.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pvr-wf23-7pc7`** `astro` `5.0.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pvr-wf23-7pc7`** `astro` `6.2.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@actions/artifact` `6.2.1` (npm, `dev-packages/size-limit-gh-action/package.json`)
- `@actions/core` `3.0.1` (npm, `dev-packages/clear-cache-gh-action/package.json`)
- `@actions/core` `3.0.1` (npm, `dev-packages/external-contributor-gh-action/package.json`)
- `@actions/core` `3.0.1` (npm, `dev-packages/optional-e2e-gh-action/package.json`)
- `@actions/core` `3.0.1` (npm, `dev-packages/size-limit-gh-action/package.json`)
- `@actions/exec` `1.1.1` (npm, `dev-packages/size-limit-gh-action/package.json`)
- `@actions/github` `9.1.1` (npm, `dev-packages/clear-cache-gh-action/package.json`)
- `@actions/github` `9.1.1` (npm, `dev-packages/optional-e2e-gh-action/package.json`)
- `@actions/github` `9.1.1` (npm, `dev-packages/size-limit-gh-action/package.json`)
- `@ai-sdk/openai` `4.0.95` (npm, `dev-packages/e2e-tests/test-applications/node-openai-decisions/package.json`)
- `@angular-devkit/build-angular` `14.2.13` (npm, `packages/angular/package.json`)
- `@angular-devkit/build-angular` `17.1.1` (npm, `dev-packages/e2e-tests/test-applications/angular-17/package.json`)
- `@angular-devkit/build-angular` `18.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-18/package.json`)
- `@angular-devkit/build-angular` `19.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-19/package.json`)
- `@angular-devkit/build-angular` `20.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-20/package.json`)
- `@angular-devkit/build-angular` `21.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-21/package.json`)
- `@angular/animations` `21.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-21/package.json`)
- `@angular/animations` `22.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-22/package.json`)
- `@angular/build` `22.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-22/package.json`)
- `@angular/cli` `14.2.13` (npm, `packages/angular/package.json`)
- `@angular/cli` `17.1.1` (npm, `dev-packages/e2e-tests/test-applications/angular-17/package.json`)
- `@angular/cli` `18.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-18/package.json`)
- `@angular/cli` `19.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-19/package.json`)
- `@angular/cli` `20.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-20/package.json`)
- `@angular/cli` `21.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-21/package.json`)
- `@angular/cli` `22.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-22/package.json`)
- `@angular/common` `14.3.0` (npm, `packages/angular/package.json`)
- `@angular/common` `17.1.0` (npm, `dev-packages/e2e-tests/test-applications/angular-17/package.json`)
- `@angular/common` `18.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-18/package.json`)
- `@angular/common` `19.0.0` (npm, `dev-packages/e2e-tests/test-applications/angular-19/package.json`)
- ... (+2945 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_dev_packages_browser_integration_tests["dev-packages/browser-integration-tests"]:::atlasCategory
        mod_dev_packages_browser_min_version_tests["dev-packages/browser-min-version-tests"]:::atlasCategory
        mod_dev_packages_bun_integration_tests["dev-packages/bun-integration-tests"]:::atlasCategory
        mod_dev_packages_bundler_plugin_integration_tests["dev-packages/bundler-plugin-integration-tests"]:::atlasCategory
        mod_dev_packages_cloudflare_integration_tests["dev-packages/cloudflare-integration-tests"]:::atlasCategory
        mod_dev_packages_deno_integration_tests["dev-packages/deno-integration-tests"]:::atlasCategory
        mod_dev_packages_e2e_tests["dev-packages/e2e-tests"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_astro_6["dev-packages/e2e-tests/test-applications/astro-6"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_astro_7["dev-packages/e2e-tests/test-applications/astro-7"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_bun_mysql["dev-packages/e2e-tests/test-applications/bun-mysql"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests["dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests["dev-packages/e2e-tests/test-applications/cloudflare-mcp/tests"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql["dev-packages/e2e-tests/test-applications/cloudflare-orchestrion-mysql"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests["dev-packages/e2e-tests/test-applications/cloudflare-workers/tests"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests["dev-packages/e2e-tests/test-applications/cloudflare-workersentrypoint/tests"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_create_remix_app_v2["dev-packages/e2e-tests/test-applications/create-remix-app-v2"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_deno["dev-packages/e2e-tests/test-applications/deno"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_express_5["dev-packages/e2e-tests/test-applications/express-5"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_nestjs_bullmq["dev-packages/e2e-tests/test-applications/nestjs-bullmq"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_nextjs_16["dev-packages/e2e-tests/test-applications/nextjs-16"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_node_express["dev-packages/e2e-tests/test-applications/node-express"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_node_express_esm_loader["dev-packages/e2e-tests/test-applications/node-express-esm-loader"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_nuxt_3_min_server["dev-packages/e2e-tests/test-applications/nuxt-3-min/server"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_nuxt_3_server["dev-packages/e2e-tests/test-applications/nuxt-3/server"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_nuxt_4["dev-packages/e2e-tests/test-applications/nuxt-4"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_nuxt_4_server["dev-packages/e2e-tests/test-applications/nuxt-4/server"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_nuxt_5["dev-packages/e2e-tests/test-applications/nuxt-5"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_nuxt_5_server["dev-packages/e2e-tests/test-applications/nuxt-5/server"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_react_router_7_framework["dev-packages/e2e-tests/test-applications/react-router-7-framework"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation["dev-packages/e2e-tests/test-applications/react-router-7-framework-instrumentation"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_react_router_8_framework["dev-packages/e2e-tests/test-applications/react-router-8-framework"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_solid["dev-packages/e2e-tests/test-applications/solid"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_solidstart["dev-packages/e2e-tests/test-applications/solidstart"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_sveltekit_2["dev-packages/e2e-tests/test-applications/sveltekit-2"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages["dev-packages/e2e-tests/test-applications/sveltekit-cloudflare-pages"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_tanstackstart_react["dev-packages/e2e-tests/test-applications/tanstackstart-react"]:::atlasCategory
        mod_dev_packages_e2e_tests_test_applications_tanstackstart_react_static["dev-packages/e2e-tests/test-applications/tanstackstart-react-static"]:::atlasCategory
        mod_dev_packages_node_integration_tests["dev-packages/node-integration-tests"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_amqplib["dev-packages/node-integration-tests/suites/tracing/amqplib"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_bullmq["dev-packages/node-integration-tests/suites/tracing/bullmq"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_clickhouse["dev-packages/node-integration-tests/suites/tracing/clickhouse"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_ioredis_dc["dev-packages/node-integration-tests/suites/tracing/ioredis-dc"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_kafkajs["dev-packages/node-integration-tests/suites/tracing/kafkajs"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_knex_mysql2["dev-packages/node-integration-tests/suites/tracing/knex/mysql2"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_knex_pg["dev-packages/node-integration-tests/suites/tracing/knex/pg"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_mysql2["dev-packages/node-integration-tests/suites/tracing/mysql2"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel["dev-packages/node-integration-tests/suites/tracing/mysql2-tracing-channel"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_neon["dev-packages/node-integration-tests/suites/tracing/neon"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_postgres["dev-packages/node-integration-tests/suites/tracing/postgres"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_postgresjs["dev-packages/node-integration-tests/suites/tracing/postgresjs"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel["dev-packages/node-integration-tests/suites/tracing/postgresjs-tracing-channel"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5["dev-packages/node-integration-tests/suites/tracing/prisma-orm-v5"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6["dev-packages/node-integration-tests/suites/tracing/prisma-orm-v6"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7["dev-packages/node-integration-tests/suites/tracing/prisma-orm-v7"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_prisma["dev-packages/node-integration-tests/suites/tracing/prisma-orm-v7/prisma"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8["dev-packages/node-integration-tests/suites/tracing/prisma-orm-v8"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_redis["dev-packages/node-integration-tests/suites/tracing/redis"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_redis_cache["dev-packages/node-integration-tests/suites/tracing/redis-cache"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_redis_dc["dev-packages/node-integration-tests/suites/tracing/redis-dc"]:::atlasCategory
        mod_dev_packages_node_integration_tests_suites_tracing_tedious["dev-packages/node-integration-tests/suites/tracing/tedious"]:::atlasCategory
        mod_dev_packages_size_limit_gh_action["dev-packages/size-limit-gh-action"]:::atlasCategory
        mod_packages_astro_test["packages/astro/test"]:::atlasCategory
        mod_packages_aws_serverless_test["packages/aws-serverless/test"]:::atlasCategory
        mod_packages_browser["packages/browser"]:::atlasCategory
        mod_packages_browser_utils_test["packages/browser-utils/test"]:::atlasCategory
        mod_packages_browser_test["packages/browser/test"]:::atlasCategory
        mod_packages_bun_test["packages/bun/test"]:::atlasCategory
        mod_packages_bundler_plugins_test["packages/bundler-plugins/test"]:::atlasCategory
        mod_packages_cloudflare_test["packages/cloudflare/test"]:::atlasCategory
        mod_packages_core_test["packages/core/test"]:::atlasCategory
        mod_packages_deno["packages/deno"]:::atlasCategory
        mod_packages_deno_test["packages/deno/test"]:::atlasCategory
        mod_packages_esbuild_plugin_test["packages/esbuild-plugin/test"]:::atlasCategory
        mod_packages_gatsby_test["packages/gatsby/test"]:::atlasCategory
        mod_packages_google_cloud_serverless_test["packages/google-cloud-serverless/test"]:::atlasCategory
        mod_packages_nextjs_test["packages/nextjs/test"]:::atlasCategory
        mod_packages_nitro_test["packages/nitro/test"]:::atlasCategory
        mod_packages_node_test["packages/node/test"]:::atlasCategory
        mod_packages_nuxt_test["packages/nuxt/test"]:::atlasCategory
        mod_packages_opentelemetry_test["packages/opentelemetry/test"]:::atlasCategory
        mod_packages_profiling_node_test["packages/profiling-node/test"]:::atlasCategory
        mod_packages_react_router_test["packages/react-router/test"]:::atlasCategory
        mod_packages_react_test["packages/react/test"]:::atlasCategory
        mod_packages_remix_test["packages/remix/test"]:::atlasCategory
        mod_packages_replay_canvas_test["packages/replay-canvas/test"]:::atlasCategory
        mod_packages_replay_internal_test["packages/replay-internal/test"]:::atlasCategory
        mod_packages_replay_worker_test["packages/replay-worker/test"]:::atlasCategory
        mod_packages_rollup_plugin_test["packages/rollup-plugin/test"]:::atlasCategory
        mod_packages_solid_test["packages/solid/test"]:::atlasCategory
        mod_packages_solidstart_test["packages/solidstart/test"]:::atlasCategory
        mod_packages_svelte_test["packages/svelte/test"]:::atlasCategory
        mod_packages_sveltekit_test["packages/sveltekit/test"]:::atlasCategory
        mod_packages_tanstackstart_react_test["packages/tanstackstart-react/test"]:::atlasCategory
        mod_packages_vercel_edge_test["packages/vercel-edge/test"]:::atlasCategory
        mod_packages_vite_plugin_test["packages/vite-plugin/test"]:::atlasCategory
        mod_packages_vue_test["packages/vue/test"]:::atlasCategory
        mod_packages_wasm_test["packages/wasm/test"]:::atlasCategory
        mod_packages_webpack_plugin_test["packages/webpack-plugin/test"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml["dev-packages/e2e-tests/test-applications/astro-6/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml["dev-packages/e2e-tests/test-applications/astro-7/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml["dev-packages/e2e-tests/test-applications/bun-mysql/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml["dev-packages/e2e-tests/test-applications/cloudflare-orchestrion-mysql/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml["dev-packages/e2e-tests/test-applications/create-remix-app-v2/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml["dev-packages/e2e-tests/test-applications/deno/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml["dev-packages/e2e-tests/test-applications/express-5/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml["dev-packages/e2e-tests/test-applications/nestjs-bullmq/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml["dev-packages/e2e-tests/test-applications/nextjs-16/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml["dev-packages/e2e-tests/test-applications/node-express-esm-loader/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml["dev-packages/e2e-tests/test-applications/nuxt-4/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml["dev-packages/e2e-tests/test-applications/nuxt-5/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml["dev-packages/e2e-tests/test-applications/react-router-7-framework-instrumentation/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml["dev-packages/e2e-tests/test-applications/react-router-7-framework/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml["dev-packages/e2e-tests/test-applications/react-router-8-framework/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml["dev-packages/e2e-tests/test-applications/solidstart/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml["dev-packages/e2e-tests/test-applications/sveltekit-2/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml["dev-packages/e2e-tests/test-applications/sveltekit-cloudflare-pages/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml["dev-packages/e2e-tests/test-applications/tanstackstart-react-static/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml["dev-packages/e2e-tests/test-applications/tanstackstart-react/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/amqplib/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/bullmq/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/clickhouse/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/ioredis-dc/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/kafkajs/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/knex/mysql2/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/knex/pg/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/mysql2-tracing-channel/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/mysql2/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/neon/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/postgres/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/postgresjs-tracing-channel/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/postgresjs/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/prisma-orm-v5/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/prisma-orm-v6/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/prisma-orm-v7/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/prisma-orm-v8/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/redis-cache/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/redis-dc/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/redis/docker-compose.yml"]:::atlasWorkflow
        art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml["dev-packages/node-integration-tests/suites/tracing/tedious/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_yml_job_browser_loader_tests["build.yml#job_browser_loader_tests"]:::atlasJob
        job_build_yml_job_browser_min_version_tests["build.yml#job_browser_min_version_tests"]:::atlasJob
        job_build_yml_job_browser_playwright_tests["build.yml#job_browser_playwright_tests"]:::atlasJob
        job_build_yml_job_bun_integration_tests["build.yml#job_bun_integration_tests"]:::atlasJob
        job_build_yml_job_bundler_plugin_integration_tests["build.yml#job_bundler_plugin_integration_tests"]:::atlasJob
        job_build_yml_job_cloudflare_integration_tests["build.yml#job_cloudflare_integration_tests"]:::atlasJob
        job_build_yml_job_deno_integration_tests["build.yml#job_deno_integration_tests"]:::atlasJob
        job_build_yml_job_deno_unit_tests["build.yml#job_deno_unit_tests"]:::atlasJob
        job_build_yml_job_e2e_aws_layer_tests["build.yml#job_e2e_aws_layer_tests"]:::atlasJob
        job_build_yml_job_e2e_tests_1["build.yml#job_e2e_tests_1"]:::atlasJob
        job_build_yml_job_e2e_tests_2["build.yml#job_e2e_tests_2"]:::atlasJob
        job_build_yml_job_e2e_tests_with_secrets["build.yml#job_e2e_tests_with_secrets"]:::atlasJob
        job_build_yml_job_node_integration_tests["build.yml#job_node_integration_tests"]:::atlasJob
        job_build_yml_job_optional_bundler_plugin_integration_tests["build.yml#job_optional_bundler_plugin_integration_tests"]:::atlasJob
        job_build_yml_job_optional_cloudflare_integration_tests["build.yml#job_optional_cloudflare_integration_tests"]:::atlasJob
        job_build_yml_job_optional_e2e_tests_without_secrets["build.yml#job_optional_e2e_tests_without_secrets"]:::atlasJob
        job_build_yml_job_optional_node_integration_tests["build.yml#job_optional_node_integration_tests"]:::atlasJob
        job_build_yml_job_size_check["build.yml#job_size_check"]:::atlasJob
        job_build_yml_job_sql_server_integration_tests["build.yml#job_sql_server_integration_tests"]:::atlasJob
        job_canary_yml_job_bun_integration_tests["canary.yml#job_bun_integration_tests"]:::atlasJob
        job_canary_yml_job_e2e_prepare["canary.yml#job_e2e_prepare"]:::atlasJob
        job_ci_planning_yml_plan_ci["ci-planning.yml#plan_ci"]:::atlasJob
        job_dependabot_auto_triage_yml_fix_dev["dependabot-auto-triage.yml#fix-dev"]:::atlasJob
        job_dependabot_auto_triage_yml_fix_runtime["dependabot-auto-triage.yml#fix-runtime"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_ci_triage["ci-triage"]:::atlasTarget
    end
    job_dependabot_auto_triage_yml_fix_dev -->|DEPLOYS_TO| env_ci_triage
    job_dependabot_auto_triage_yml_fix_runtime -->|DEPLOYS_TO| env_ci_triage
    mod_dev_packages_browser_integration_tests -->|BUILT_BY| job_build_yml_job_browser_loader_tests
    mod_dev_packages_browser_integration_tests -->|BUILT_BY| job_build_yml_job_browser_playwright_tests
    mod_dev_packages_browser_min_version_tests -->|BUILT_BY| job_build_yml_job_browser_min_version_tests
    mod_dev_packages_bun_integration_tests -->|BUILT_BY| job_build_yml_job_bun_integration_tests
    mod_dev_packages_bun_integration_tests -->|BUILT_BY| job_canary_yml_job_bun_integration_tests
    mod_dev_packages_bundler_plugin_integration_tests -->|BUILT_BY| job_build_yml_job_bundler_plugin_integration_tests
    mod_dev_packages_bundler_plugin_integration_tests -->|BUILT_BY| job_build_yml_job_optional_bundler_plugin_integration_tests
    mod_dev_packages_cloudflare_integration_tests -->|BUILT_BY| job_build_yml_job_cloudflare_integration_tests
    mod_dev_packages_cloudflare_integration_tests -->|BUILT_BY| job_build_yml_job_optional_cloudflare_integration_tests
    mod_dev_packages_deno_integration_tests -->|BUILT_BY| job_build_yml_job_deno_integration_tests
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_build_yml_job_e2e_aws_layer_tests
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_build_yml_job_e2e_tests_1
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_build_yml_job_e2e_tests_2
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_build_yml_job_e2e_tests_with_secrets
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_build_yml_job_optional_e2e_tests_without_secrets
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    mod_dev_packages_e2e_tests -->|BUILT_BY| job_ci_planning_yml_plan_ci
    mod_dev_packages_e2e_tests_test_applications_astro_6 -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_astro_7 -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_bun_mysql -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_local_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_mcp_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workers_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_cloudflare_workersentrypoint_tests -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_create_remix_app_v2 -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_deno -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_express_5 -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nestjs_bullmq -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nextjs_16 -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_node_express -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_node_express_esm_loader -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_min_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_min_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_min_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_min_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_min_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_min_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_3_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_4 -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_4_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_4_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_4_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_4_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_4_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_4_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_5 -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_5_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_5_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_5_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_5_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_5_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_nuxt_5_server -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_react_router_7_framework -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_react_router_8_framework -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_solid -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_solidstart -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_sveltekit_2 -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_tanstackstart_react -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_tanstackstart_react -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_dev_packages_e2e_tests_test_applications_tanstackstart_react_static -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_dev_packages_node_integration_tests -->|BUILT_BY| job_build_yml_job_node_integration_tests
    mod_dev_packages_node_integration_tests -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    mod_dev_packages_node_integration_tests -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    mod_dev_packages_node_integration_tests_suites_tracing_amqplib -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_bullmq -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_bullmq -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_clickhouse -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_ioredis_dc -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_kafkajs -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_mysql2 -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_knex_pg -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_mysql2 -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_mysql2 -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_neon -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgres -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgresjs -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5 -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6 -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7 -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_prisma -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_prisma -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_prisma -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_prisma -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8 -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis_cache -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_redis_dc -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_dev_packages_node_integration_tests_suites_tracing_tedious -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_dev_packages_size_limit_gh_action -->|BUILT_BY| job_build_yml_job_size_check
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_astro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_aws_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_browser -->|BUILT_BY| job_build_yml_job_browser_loader_tests
    mod_packages_browser -->|BUILT_BY| job_build_yml_job_browser_min_version_tests
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_browser_utils_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_browser_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_bun_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_bundler_plugins_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_cloudflare_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_core_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_deno -->|BUILT_BY| job_build_yml_job_deno_unit_tests
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_deno_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_esbuild_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_gatsby_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_google_cloud_serverless_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_nextjs_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_nitro_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_nuxt_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_opentelemetry_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_profiling_node_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_react_router_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_remix_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_replay_canvas_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_replay_internal_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_replay_worker_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_rollup_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_solid_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_solidstart_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_svelte_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_sveltekit_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_tanstackstart_react_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_vercel_edge_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_vite_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_vue_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_wasm_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml
    mod_packages_webpack_plugin_test -->|PACKAGED_BY| art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml
    art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_astro_6_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_astro_7_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_bun_mysql_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_cloudflare_orchestrion_mysql_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_create_remix_app_v2_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_deno_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_express_5_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_nestjs_bullmq_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_nextjs_16_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_node_express_esm_loader_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_nuxt_4_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_nuxt_5_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_react_router_7_framework_instrumentation_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_react_router_7_framework_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_react_router_8_framework_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_solidstart_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_sveltekit_2_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_sveltekit_cloudflare_pages_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_tanstackstart_react_static_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml -->|BUILT_BY| job_canary_yml_job_e2e_prepare
    art_dev_packages_e2e_tests_test_applications_tanstackstart_react_docker_compose_yml -->|BUILT_BY| job_ci_planning_yml_plan_ci
    art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_amqplib_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_bullmq_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_clickhouse_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_ioredis_dc_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_kafkajs_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_knex_mysql2_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_knex_pg_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_mysql2_tracing_channel_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_mysql2_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_neon_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_postgres_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_postgresjs_tracing_channel_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_postgresjs_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v5_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v6_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v7_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_prisma_orm_v8_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_redis_cache_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_redis_dc_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_redis_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml -->|BUILT_BY| job_build_yml_job_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml -->|BUILT_BY| job_build_yml_job_optional_node_integration_tests
    art_dev_packages_node_integration_tests_suites_tracing_tedious_docker_compose_yml -->|BUILT_BY| job_build_yml_job_sql_server_integration_tests
```

- `dependabot-auto-triage.yml#fix-dev` (ci_job) --[DEPLOYS_TO]--> `ci-triage` (environment)
- `dependabot-auto-triage.yml#fix-runtime` (ci_job) --[DEPLOYS_TO]--> `ci-triage` (environment)
- `dev-packages/browser-integration-tests` (code_module) --[BUILT_BY]--> `build.yml#job_browser_loader_tests` (ci_job)
- `dev-packages/browser-integration-tests` (code_module) --[BUILT_BY]--> `build.yml#job_browser_playwright_tests` (ci_job)
- `dev-packages/browser-min-version-tests` (code_module) --[BUILT_BY]--> `build.yml#job_browser_min_version_tests` (ci_job)
- `dev-packages/bun-integration-tests` (code_module) --[BUILT_BY]--> `build.yml#job_bun_integration_tests` (ci_job)
- `dev-packages/bun-integration-tests` (code_module) --[BUILT_BY]--> `canary.yml#job_bun_integration_tests` (ci_job)
- `dev-packages/bundler-plugin-integration-tests` (code_module) --[BUILT_BY]--> `build.yml#job_bundler_plugin_integration_tests` (ci_job)
- `dev-packages/bundler-plugin-integration-tests` (code_module) --[BUILT_BY]--> `build.yml#job_optional_bundler_plugin_integration_tests` (ci_job)
- `dev-packages/cloudflare-integration-tests` (code_module) --[BUILT_BY]--> `build.yml#job_cloudflare_integration_tests` (ci_job)
- `dev-packages/cloudflare-integration-tests` (code_module) --[BUILT_BY]--> `build.yml#job_optional_cloudflare_integration_tests` (ci_job)
- `dev-packages/deno-integration-tests` (code_module) --[BUILT_BY]--> `build.yml#job_deno_integration_tests` (ci_job)
- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `build.yml#job_e2e_aws_layer_tests` (ci_job)
- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `build.yml#job_e2e_tests_1` (ci_job)
- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `build.yml#job_e2e_tests_2` (ci_job)
- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `build.yml#job_e2e_tests_with_secrets` (ci_job)
- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `build.yml#job_optional_e2e_tests_without_secrets` (ci_job)
- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `canary.yml#job_e2e_prepare` (ci_job)
- `dev-packages/e2e-tests` (code_module) --[BUILT_BY]--> `ci-planning.yml#plan_ci` (ci_job)
- `dev-packages/e2e-tests/test-applications/astro-6` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/astro-6/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/astro-7` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/astro-7/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/bun-mysql` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/bun-mysql/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/astro-6/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/astro-7/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/bun-mysql/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/cloudflare-orchestrion-mysql/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/create-remix-app-v2/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/deno/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/express-5/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/nestjs-bullmq/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/nextjs-16/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/node-express-esm-loader/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/nuxt-4/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/nuxt-5/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/react-router-7-framework-instrumentation/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/react-router-7-framework/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/react-router-8-framework/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/solidstart/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/sveltekit-2/docker-compose.yml` (container)
- `dev-packages/e2e-tests/test-applications/cloudflare-local-workers/tests` (code_module) --[PACKAGED_BY]--> `dev-packages/e2e-tests/test-applications/sveltekit-cloudflare-pages/docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — getsentry/sentry-javascript
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["getsentry/sentry-javascript (26 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (12 workflows · 12 jobs)"]
    direction TB
    subgraph sg_wf_6_Automation__Cleanup_E2E_workers["Automation: Cleanup E2E workers (1 jobs)"]
      direction TB
      wf_6_Automation__Cleanup_E2E_workers(["Trigger: Automation: Cleanup E2E workers"]):::atlasWorkflow
      job_6_cleanup["cleanup"]:::atlasJob
      wf_6_Automation__Cleanup_E2E_workers --> job_6_cleanup
    end
    pipeline_root --> wf_6_Automation__Cleanup_E2E_workers
    subgraph sg_wf_7_Automation__Cleanup_PR_caches["Automation: Cleanup PR caches (1 jobs)"]
      direction TB
      wf_7_Automation__Cleanup_PR_caches(["Trigger: Automation: Cleanup PR caches"]):::atlasWorkflow
      job_7_cleanup["cleanup"]:::atlasJob
      wf_7_Automation__Cleanup_PR_caches --> job_7_cleanup
    end
    pipeline_root --> wf_7_Automation__Cleanup_PR_caches
    subgraph sg_wf_17_Automation__Label_external_PRs["Automation: Label external PRs (1 jobs)"]
      direction TB
      wf_17_Automation__Label_external_PRs(["Trigger: Automation: Label external PRs"]):::atlasWorkflow
      job_17_label_external_pr["label_external_pr"]:::atlasJob
      wf_17_Automation__Label_external_PRs --> job_17_label_external_pr
    end
    pipeline_root --> wf_17_Automation__Label_external_PRs
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (6 workflows · 43 jobs)"]
    direction TB
    subgraph sg_wf_3_CI__Build___Test["CI: Build & Test (34 jobs)"]
      direction TB
      wf_3_CI__Build___Test(["Trigger: CI: Build & Test"]):::atlasWorkflow
      job_3_job_plan_ci["job_plan_ci"]:::atlasJob
      job_3_job_build["job_build"]:::atlasJob
      job_3_job_build_layer["job_build_layer"]:::atlasJob
      wf_3_CI__Build___Test --> job_3_job_plan_ci
      job_3_job_plan_ci --> job_3_job_build
      job_3_job_plan_ci --> job_3_job_build_layer
      job_3_job_build --> job_3_job_build_layer
    end
    pipeline_root --> wf_3_CI__Build___Test
    subgraph sg_wf_4_CI__Canary_Tests["CI: Canary Tests (4 jobs)"]
      direction TB
      wf_4_CI__Canary_Tests(["Trigger: CI: Canary Tests"]):::atlasWorkflow
      job_4_job_bun_integration_tests["job_bun_integration_tests"]:::atlasJob
      job_4_job_report_bun_failure["job_report_bun_failure"]:::atlasJob
      job_4_job_e2e_prepare["job_e2e_prepare"]:::atlasJob
      wf_4_CI__Canary_Tests --> job_4_job_bun_integration_tests
      job_4_job_bun_integration_tests --> job_4_job_report_bun_failure
      wf_4_CI__Canary_Tests --> job_4_job_e2e_prepare
    end
    pipeline_root --> wf_4_CI__Canary_Tests
    subgraph sg_wf_18_CI__Optional_E2E_Tests["CI: Optional E2E Tests (2 jobs)"]
      direction TB
      wf_18_CI__Optional_E2E_Tests(["Trigger: CI: Optional E2E Tests"]):::atlasWorkflow
      job_18_job_optional_e2e_tests["job_optional_e2e_tests"]:::atlasJob
      job_18_job_report["job_report"]:::atlasJob
      wf_18_CI__Optional_E2E_Tests --> job_18_job_optional_e2e_tests
      job_18_job_optional_e2e_tests --> job_18_job_report
    end
    pipeline_root --> wf_18_CI__Optional_E2E_Tests
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (5 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_21_Automation__Add_size_info_to_release["Automation: Add size info to release (1 jobs)"]
      direction TB
      wf_21_Automation__Add_size_info_to_release(["Trigger: Automation: Add size info to release"]):::atlasWorkflow
      job_21_release_size_info["release-size-info"]:::atlasJob
      wf_21_Automation__Add_size_info_to_release --> job_21_release_size_info
    end
    pipeline_root --> wf_21_Automation__Add_size_info_to_release
    subgraph sg_wf_22_Action__Prepare_Release["Action: Prepare Release (1 jobs)"]
      direction TB
      wf_22_Action__Prepare_Release(["Trigger: Action: Prepare Release"]):::atlasWorkflow
      job_22_release["release"]:::atlasJob
      wf_22_Action__Prepare_Release --> job_22_release
    end
    pipeline_root --> wf_22_Action__Prepare_Release
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (3 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_10_CI__CodeQL["CI: CodeQL (1 jobs)"]
      direction TB
      wf_10_CI__CodeQL(["Trigger: CI: CodeQL"]):::atlasWorkflow
      job_10_analyze["analyze"]:::atlasJob
      wf_10_CI__CodeQL --> job_10_analyze
    end
    pipeline_root --> wf_10_CI__CodeQL
    subgraph sg_wf_11_Dependabot_auto_triage["Dependabot auto-triage (3 jobs)"]
      direction TB
      wf_11_Dependabot_auto_triage(["Trigger: Dependabot auto-triage"]):::atlasWorkflow
      job_11_classify["classify"]:::atlasJob
      job_11_fix_runtime["fix-runtime"]:::atlasJob
      wf_11_Dependabot_auto_triage --> job_11_classify
      job_11_classify --> job_11_fix_runtime
    end
    pipeline_root --> wf_11_Dependabot_auto_triage
  end
  wf_more["+16 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
