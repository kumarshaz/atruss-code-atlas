---
title: Architecture — PostHog/wizard
description: Arc42 and Pipeline report for PostHog/wizard
---

# Repository Architecture Analysis: PostHog/wizard

## Metadata
- **SHA**: `97b44e288654f998c900b07828ee236475ebf0d6`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.2
- **avg_cyclomatic_complexity**: 3.29
- **component_count**: 366
- **dead_code_count**: 9
- **dead_code_symbols**: 9 entry(ies)
- **duplication_pct**: 84.12
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 1213
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 196255
- **max_cognitive_complexity**: 241
- **max_cyclomatic_complexity**: 157
- **sloc**: 160010
- **test_file_count**: 451

# Architecture: PostHog/wizard

## Context
- **Repository**: `PostHog/wizard`
- **SHA**: `97b44e288654f998c900b07828ee236475ebf0d6`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — PostHog/wizard
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["PostHog/wizard (366 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (297)"]
      direction TB
      dir_0_src["src (297)"]:::atlasCategory
      sub_0_0_tui["tui (177)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_tui
      sub_0_1_shared["shared (78)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_shared
      sub_0_2_services["services (23)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_services
      sub_0_more["+2 more submodules (19)"]:::atlasMore
      dir_0_src --> sub_0_more
    end
    repo_root --> dir_0_src
    subgraph sg_dir_1_e2e_tests["e2e-tests (62)"]
      direction TB
      dir_1_e2e_tests["e2e-tests (62)"]:::atlasCategory
      sub_1_0_test_applications["test-applications (61)"]:::atlasWorkflow
      dir_1_e2e_tests --> sub_1_0_test_applications
      sub_1_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_e2e_tests --> sub_1_1__module_root_
    end
    repo_root --> dir_1_e2e_tests
    dir_2___mocks__["__mocks__ (6)"]:::atlasCategory
    repo_root --> dir_2___mocks__
    dir_3__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_3__root_
    sub_0_2_services -.->|"24 deps"| sub_0_more
    sub_0_0_tui -.->|"1 dep"| sub_0_2_services
```

## Component Details

Showing top 60 representative components out of 366 across 4 module group(s):

- **Module `src`** (297 components — UI_COMPONENT: 280, SERVICE: 16, MODULE: 1)
- **Module `e2e-tests`** (62 components — UI_COMPONENT: 50, MODULE: 11, API_ROUTE: 1)
- **Module `__mocks__`** (6 components — UI_COMPONENT: 6)
- **Module `(root)`** (1 components — MODULE: 1)

- **TRAITS** (`src/services/project-discovery/traits/registry.ts`): UI_COMPONENT (deps: AUTOMATABLE_VARIANTS, FRAMEWORK_REGISTRY, GO_SDK_MODULE, MANUAL_SDK_INSTALL, MANUAL_SDK_VARIANTS, POSTHOG_SDK (+5 more))
- **TRAIT_NAMES** (`src/services/project-discovery/traits/registry.ts`): UI_COMPONENT (deps: AUTOMATABLE_VARIANTS, FRAMEWORK_REGISTRY, GO_SDK_MODULE, MANUAL_SDK_INSTALL, MANUAL_SDK_VARIANTS, POSTHOG_SDK (+5 more))
- **VERSIONED_SDK_SKILLS_ENABLED_KEY** (`src/services/project-discovery/traits/registry.ts`): UI_COMPONENT (deps: AUTOMATABLE_VARIANTS, FRAMEWORK_REGISTRY, GO_SDK_MODULE, MANUAL_SDK_INSTALL, MANUAL_SDK_VARIANTS, POSTHOG_SDK (+5 more))
- **PhaseVisual** (`src/tui/components/PhaseVisuals.tsx`): UI_COMPONENT (deps: CrateStack, DashboardGrid, DiffCascade, LibraryShelf, MATRIX_FADE, MatrixRain (+2 more))
- **VisualizerTab** (`src/tui/components/PhaseVisuals.tsx`): UI_COMPONENT (deps: CrateStack, DashboardGrid, DiffCascade, LibraryShelf, MATRIX_FADE, MatrixRain (+2 more))
- **FRAMEWORK_REGISTRY** (`src/services/frameworks/registry.ts`): UI_COMPONENT (deps: REACT_NATIVE_AGENT_CONFIG, REACT_ROUTER_AGENT_CONFIG, TANSTACK_ROUTER_AGENT_CONFIG, TANSTACK_START_AGENT_CONFIG)
- **NOT_A_TARGET** (`src/services/detection/decisions/questions.ts`): UI_COMPONENT (deps: DECISIONS_ACCEPT_PROBABILITY, DECISIONS_AGREE_PROBABILITY, FRAMEWORK_CHOICES, NO_FRAMEWORK)
- **PRIMARY_APP** (`src/services/detection/decisions/questions.ts`): UI_COMPONENT (deps: DECISIONS_ACCEPT_PROBABILITY, DECISIONS_AGREE_PROBABILITY, FRAMEWORK_CHOICES, NO_FRAMEWORK)
- **QUESTIONS** (`src/services/detection/decisions/questions.ts`): UI_COMPONENT (deps: DECISIONS_ACCEPT_PROBABILITY, DECISIONS_AGREE_PROBABILITY, FRAMEWORK_CHOICES, NO_FRAMEWORK)
- **CrateStack** (`src/tui/components/visualizer/CrateStack.tsx`): UI_COMPONENT (deps: MATRIX_FADE, Panel)
- **DashboardGrid** (`src/tui/components/visualizer/DashboardGrid.tsx`): UI_COMPONENT (deps: MATRIX_FADE, Panel)
- **DiffCascade** (`src/tui/components/visualizer/DiffCascade.tsx`): UI_COMPONENT (deps: MATRIX_FADE, Panel)
- **ExitScreen** (`src/tui/screens/ExitScreen.tsx`): UI_COMPONENT (deps: SessionStore, WizardStore)
- **LibraryShelf** (`src/tui/components/visualizer/LibraryShelf.tsx`): UI_COMPONENT (deps: MATRIX_FADE, Panel)
- **MatrixRain** (`src/tui/components/visualizer/MatrixRain.tsx`): UI_COMPONENT (deps: MATRIX_FADE, Panel)
- **POSTHOG_SDK** (`src/services/project-discovery/traits/sdks.ts`): UI_COMPONENT (deps: POSTHOG_SDKS, STRIPE_SDKS)
- **Route** (`e2e-tests/test-applications/react-tanstack-test-app/src/routes/users.route.tsx`): UI_COMPONENT (deps: APIRoute, DEPLOY_URL)
- **SDK_FEATURE_MINIMUMS** (`src/services/project-discovery/traits/sdks.ts`): UI_COMPONENT (deps: POSTHOG_SDKS, STRIPE_SDKS)
- **Tumblers** (`src/tui/components/visualizer/Tumblers.tsx`): UI_COMPONENT (deps: MATRIX_FADE, Panel)
- **APIRoute** (`e2e-tests/test-applications/react-tanstack-test-app/src/routes/api/users.$id.ts`): UI_COMPONENT (deps: DEPLOY_URL)
- **APIRoute** (`e2e-tests/test-applications/react-tanstack-test-app/src/routes/api/users.ts`): UI_COMPONENT (deps: DEPLOY_URL)
- **REACT_NATIVE_AGENT_CONFIG** (`src/services/frameworks/react-native/react-native-wizard-agent.ts`): UI_COMPONENT (deps: FRAMEWORK_PACKAGES)
- **REACT_ROUTER_AGENT_CONFIG** (`src/services/frameworks/react-router/react-router-wizard-agent.ts`): UI_COMPONENT (deps: FRAMEWORK_PACKAGES)
- **TANSTACK_ROUTER_AGENT_CONFIG** (`src/services/frameworks/tanstack-router/tanstack-router-wizard-agent.ts`): UI_COMPONENT (deps: FRAMEWORK_PACKAGES)
- **TANSTACK_START_AGENT_CONFIG** (`src/services/frameworks/tanstack-start/tanstack-start-wizard-agent.ts`): UI_COMPONENT (deps: FRAMEWORK_PACKAGES)
- **@posthog/wizard** (`package.json`): MODULE
- **AGENTIC_DETECTION_FIRST_ATTEMPT_TIMEOUT_MS** (`src/shared/constants.ts`): UI_COMPONENT
- **AGENTIC_DETECTION_RETRY_BACKOFF_MS** (`src/shared/constants.ts`): UI_COMPONENT
- **AGENTIC_DETECTION_RETRY_TIMEOUT_MS** (`src/shared/constants.ts`): UI_COMPONENT
- **ANALYTICS_HOST_URL** (`src/shared/constants.ts`): UI_COMPONENT
- **ANALYTICS_POSTHOG_PUBLIC_PROJECT_WRITE_KEY** (`src/shared/constants.ts`): UI_COMPONENT
- **ANALYTICS_TEAM_TAG** (`src/shared/constants.ts`): UI_COMPONENT
- **API_api_hello** (`e2e-tests/test-applications/nextjs-pages-router-test-app/src/pages/api/hello.ts`): API_ROUTE
- **AUTOMATABLE_VARIANTS** (`src/programs/error-tracking-upload-source-maps/detect.ts`): UI_COMPONENT
- **AWS_SKILLS_BASE_URL** (`src/shared/constants.ts`): UI_COMPONENT
- **AgentSkillIntroScreen** (`src/tui/programs/shared/screens/AgentSkillIntroScreen.tsx`): UI_COMPONENT
- **AiObservabilityIntroScreen** (`src/tui/programs/ai-observability/screens/AiObservabilityIntroScreen.tsx`): UI_COMPONENT
- **AiOptInDemo** (`src/tui/playground/demos/AiOptInDemo.tsx`): UI_COMPONENT
- **AiOptInRequiredScreen** (`src/tui/screens/AiOptInRequiredScreen.tsx`): UI_COMPONENT
- **App** (`e2e-tests/test-applications/nextjs-pages-router-test-app/src/pages/_app.tsx`): UI_COMPONENT
- **App** (`src/tui/App.tsx`): UI_COMPONENT
- **AreaHeaderRow** (`src/tui/programs/audit/screens/AuditChecksViewer/AreaHeaderRow.tsx`): UI_COMPONENT
- **AskModalDemo** (`src/tui/playground/demos/AskModalDemo.tsx`): UI_COMPONENT
- **AuditAreaPane** (`src/tui/programs/audit/screens/AuditAreaPane.tsx`): UI_COMPONENT
- **AuditChecksDemo** (`src/tui/playground/demos/AuditChecksDemo.tsx`): UI_COMPONENT
- **AuditChecksOutroSection** (`src/tui/programs/audit/screens/AuditChecksOutroSection.tsx`): UI_COMPONENT
- **AuditChecksViewer** (`src/tui/programs/audit/screens/AuditChecksViewer/AuditChecksViewer.tsx`): UI_COMPONENT
- **AuditIntroScreen** (`src/tui/programs/audit/screens/AuditIntroScreen.tsx`): UI_COMPONENT
- **AuditOutroScreen** (`src/tui/programs/audit/screens/AuditOutroScreen.tsx`): UI_COMPONENT
- **AuditRunScreen** (`src/tui/programs/audit/screens/AuditRunScreen.tsx`): UI_COMPONENT
- **AuthErrorScreen** (`src/tui/screens/AuthErrorScreen.tsx`): UI_COMPONENT
- **AuthScreen** (`src/tui/screens/AuthScreen.tsx`): UI_COMPONENT
- **BARE_REACT_NATIVE_REASON** (`src/programs/error-tracking-upload-source-maps/detect-agentic.ts`): UI_COMPONENT
- **BlurTabBarBackground** (`e2e-tests/test-applications/expo-test-app/components/ui/TabBarBackground.ios.tsx`): UI_COMPONENT
- **Box** (`__mocks__/ink.ts`): UI_COMPONENT
- **C** (`src/services/project-discovery/__tests__/tools.test.ts`): UI_COMPONENT
- **CONTEXT_MILL_RELEASES_URL** (`src/shared/constants.ts`): UI_COMPONENT
- **CONTEXT_MILL_URL** (`src/shared/constants.ts`): UI_COMPONENT
- **CardLayout** (`src/tui/primitives/CardLayout.tsx`): UI_COMPONENT
- **ChatGptWebMCPClient** (`src/shared/mcp-clients/clients/chatgpt-web.ts`): SERVICE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (47.77/100)
- **Technical Debt Score**: 52.23
- **Estimated Remediation Effort**: 1726.13h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.84 | 0.20 | avg_cc=3.29, max_cc=157, duplication=84.12%, dead_code=9 |
| Dependency Health | `A` | 97.37 | 0.15 | dependencies=6797, outdated=0, vulnerable=358, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=2.20, max_cognitive=241, fitness_violations=3, oversized_files=15 |
| Pipeline Health | `C` | 73.00 | 0.15 | workflows=8, operational_antipatterns=3, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=1628, secrets=15, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (84.12) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (241.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (157.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 6797 | **Vulnerabilities**: 1628 | **Secrets**: 15

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.29.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.29.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22jq-vg5j-6vgg`** `ip-address` `10.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2328-f5f3-gj25`** `node-forge` `1.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2328-f5f3-gj25`** `node-forge` `1.3.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2328-f5f3-gj25`** `node-forge` `1.3.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `8.0.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `7.5.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `14.2.21` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `15.5.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `14.2.21` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `15.5.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `15.5.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-267c-6grr-h53f`** `next` `15.5.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-267c-6grr-h53f`** `next` `15.5.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-267c-6grr-h53f`** `next` `15.5.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26f5-8h2x-34xh`** `h3` `2.0.0-beta.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-26hh-7cqf-hhc6`** `next` `15.5.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26hh-7cqf-hhc6`** `next` `15.5.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26hh-7cqf-hhc6`** `next` `15.5.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `README.md:223` (`WIZARD_CI_GATEWAY_TOKEN_FILE="$HOM***REDACTED***" \`)
- **[HIGH] `ATRUSS-SEC-005`** at `README.md:804` (`WIZARD_CI_GATEWAY_TOKEN_FILE="$HOM***REDACTED***" \`)
- **[HIGH] `ATRUSS-SEC-005`** at `docs/benchmarking.md:69` (`export WIZARD_CI_GATEWAY_TOKEN_FILE="$HOM***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `docs/local-dev.md:35` (`export WIZARD_CI_GATEWAY_TOKEN_FILE="$HOM***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `docs/local-dev.md:307` (`WIZARD_CI_GATEWAY_TOKEN_FILE="$HOM***REDACTED***" \`)
- **[HIGH] `ATRUSS-SEC-005`** at `scripts/smoke-test-ci.sh:19` (`#   export WIZARD_CI_GATEWAY_TOKEN_FILE="$HOM***REDACTED***"`)
- **[CRITICAL] `ATRUSS-SEC-003`** at `src/agent/runner/harness/pi/__tests__/stream-stall.test.ts:528` (`'upstream closed the stream for phx_secret1234567890abcdef and sk-p***REDACTED***',`)
- **[CRITICAL] `ATRUSS-SEC-003`** at `src/agent/runner/harness/pi/__tests__/stream-stall.test.ts:539` (`/phx_secret1234567890abcdef|sk-p***REDACTED***/,`)
- **[CRITICAL] `ATRUSS-SEC-002`** at `src/shared/mcp-clients/__tests__/results.test.ts:95` (`"fatal: could not read from 'https://vincent:ghp_***REDACTED***@github.com/PostHog/ai-plugin.git'",`)
- **[CRITICAL] `ATRUSS-SEC-002`** at `src/shared/mcp-clients/__tests__/results.test.ts:97` (`expect(out).not.toContain('ghp_***REDACTED***');`)
- **[CRITICAL] `ATRUSS-SEC-002`** at `src/shared/mcp-clients/__tests__/results.test.ts:120` (`expect(redactSecrets('remote: token ghp_***REDACTED*** denied')).toBe(`)
- **[CRITICAL] `ATRUSS-SEC-002`** at `src/shared/mcp-clients/__tests__/results.test.ts:124` (`redactSecrets('using gith***REDACTED*** now'),`)
- **[CRITICAL] `ATRUSS-SEC-003`** at `src/shared/mcp-clients/__tests__/results.test.ts:130` (`redactSecrets('OPENAI_API_KEY sk-p***REDACTED*** is invalid'),`)
- **[CRITICAL] `ATRUSS-SEC-003`** at `src/shared/mcp-clients/__tests__/results.test.ts:155` (`redactSecrets('Missing OPENAI_API_KEY=sk-p***REDACTED***'),`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `src/shared/utils/__tests__/env-scan.test.ts:73` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `com.android.tools.build:gradle` `*` (Maven, `e2e-tests/test-applications/react-native-test-app/android/build.gradle`)
- `com.facebook.react:hermes-android` `*` (Maven, `e2e-tests/test-applications/react-native-test-app/android/app/build.gradle`)
- `com.facebook.react:react-android` `*` (Maven, `e2e-tests/test-applications/react-native-test-app/android/app/build.gradle`)
- `com.facebook.react:react-native-gradle-plugin` `*` (Maven, `e2e-tests/test-applications/react-native-test-app/android/build.gradle`)
- `org.jetbrains.kotlin:kotlin-gradle-plugin` `*` (Maven, `e2e-tests/test-applications/react-native-test-app/android/build.gradle`)
- `activesupport` `6.1.7.5` (gem, `e2e-tests/test-applications/react-native-test-app/Gemfile`)
- `benchmark` `*` (gem, `e2e-tests/test-applications/react-native-test-app/Gemfile`)
- `bigdecimal` `*` (gem, `e2e-tests/test-applications/react-native-test-app/Gemfile`)
- `cocoapods` `1.13` (gem, `e2e-tests/test-applications/react-native-test-app/Gemfile`)
- `concurrent-ruby` `1.3.4` (gem, `e2e-tests/test-applications/react-native-test-app/Gemfile`)
- `logger` `*` (gem, `e2e-tests/test-applications/react-native-test-app/Gemfile`)
- `mutex_m` `*` (gem, `e2e-tests/test-applications/react-native-test-app/Gemfile`)
- `xcodeproj` `1.26.0` (gem, `e2e-tests/test-applications/react-native-test-app/Gemfile`)
- `@anthropic-ai/claude-agent-sdk` `0.3.169` (npm, `package.json`)
- `@anthropic-ai/claude-agent-sdk` `0.3.169` (npm, `pnpm-lock.yaml`)
- `@babel/core` `7.25.2` (npm, `e2e-tests/test-applications/expo-test-app/package.json`)
- `@babel/core` `7.25.2` (npm, `e2e-tests/test-applications/react-native-test-app/package.json`)
- `@babel/core` `7.28.5` (npm, `e2e-tests/pnpm-lock.yaml`)
- `@babel/core` `7.28.5` (npm, `e2e-tests/test-applications/expo-test-app/package-lock.json`)
- `@babel/core` `7.28.5` (npm, `e2e-tests/test-applications/expo-test-app/pnpm-lock.yaml`)
- `@babel/core` `7.29.0` (npm, `package.json`)
- `@babel/core` `7.29.0` (npm, `pnpm-lock.yaml`)
- `@babel/plugin-transform-modules-commonjs` `7.28.6` (npm, `package.json`)
- `@babel/plugin-transform-modules-commonjs` `7.28.6` (npm, `pnpm-lock.yaml`)
- `@babel/preset-env` `7.25.3` (npm, `e2e-tests/test-applications/react-native-test-app/package.json`)
- `@babel/preset-env` `7.28.5` (npm, `e2e-tests/pnpm-lock.yaml`)
- `@babel/preset-env` `7.29.0` (npm, `package.json`)
- `@babel/preset-env` `7.29.0` (npm, `pnpm-lock.yaml`)
- `@babel/runtime` `7.25.0` (npm, `e2e-tests/test-applications/react-native-test-app/package.json`)
- `@babel/runtime` `7.28.4` (npm, `e2e-tests/pnpm-lock.yaml`)
- ... (+6767 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_src["src"]:::atlasCategory
        mod_src_programs["src/programs"]:::atlasCategory
        mod_src_programs_posthog_integration["src/programs/posthog-integration"]:::atlasCategory
        mod_src_services["src/services"]:::atlasCategory
        mod_src_shared["src/shared"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_yml_job_native_command_security["build.yml#job_native_command_security"]:::atlasJob
    end
    mod_src -->|BUILT_BY| job_build_yml_job_native_command_security
    mod_src_programs -->|BUILT_BY| job_build_yml_job_native_command_security
    mod_src_programs_posthog_integration -->|BUILT_BY| job_build_yml_job_native_command_security
    mod_src_services -->|BUILT_BY| job_build_yml_job_native_command_security
    mod_src_shared -->|BUILT_BY| job_build_yml_job_native_command_security
```

- `src` (code_module) --[BUILT_BY]--> `build.yml#job_native_command_security` (ci_job)
- `src/programs` (code_module) --[BUILT_BY]--> `build.yml#job_native_command_security` (ci_job)
- `src/programs/posthog-integration` (code_module) --[BUILT_BY]--> `build.yml#job_native_command_security` (ci_job)
- `src/services` (code_module) --[BUILT_BY]--> `build.yml#job_native_command_security` (ci_job)
- `src/shared` (code_module) --[BUILT_BY]--> `build.yml#job_native_command_security` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — PostHog/wizard
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["PostHog/wizard (8 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (3 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_2_MCP_Install["MCP Install (1 jobs)"]
      direction TB
      wf_2_MCP_Install(["Trigger: MCP Install"]):::atlasWorkflow
      job_2_mcp_install["mcp-install"]:::atlasJob
      wf_2_MCP_Install --> job_2_mcp_install
    end
    pipeline_root --> wf_2_MCP_Install
    subgraph sg_wf_6_Smoke_Test["Smoke Test (1 jobs)"]
      direction TB
      wf_6_Smoke_Test(["Trigger: Smoke Test"]):::atlasWorkflow
      job_6_smoke_test["smoke-test"]:::atlasJob
      wf_6_Smoke_Test --> job_6_smoke_test
    end
    pipeline_root --> wf_6_Smoke_Test
    subgraph sg_wf_7_Wizard_CI_Trigger["Wizard CI Trigger (3 jobs)"]
      direction TB
      wf_7_Wizard_CI_Trigger(["Trigger: Wizard CI Trigger"]):::atlasWorkflow
      job_7_post_welcome["post-welcome"]:::atlasJob
      job_7_handle_command["handle-command"]:::atlasJob
      job_7_handle_snapshots_command["handle-snapshots-command"]:::atlasJob
      wf_7_Wizard_CI_Trigger --> job_7_post_welcome
      wf_7_Wizard_CI_Trigger --> job_7_handle_command
      wf_7_Wizard_CI_Trigger --> job_7_handle_snapshots_command
    end
    pipeline_root --> wf_7_Wizard_CI_Trigger
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (2 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_0_Build___Test["Build & Test (4 jobs)"]
      direction TB
      wf_0_Build___Test(["Trigger: Build & Test"]):::atlasWorkflow
      job_0_job_build["job_build"]:::atlasJob
      job_0_job_lint["job_lint"]:::atlasJob
      job_0_job_native_command_security["job_native_command_security"]:::atlasJob
      wf_0_Build___Test --> job_0_job_build
      job_0_job_build --> job_0_job_lint
      wf_0_Build___Test --> job_0_job_native_command_security
    end
    pipeline_root --> wf_0_Build___Test
    subgraph sg_wf_3_PR_Conventional_Commit_Validation["PR Conventional Commit Validation (1 jobs)"]
      direction TB
      wf_3_PR_Conventional_Commit_Validation(["Trigger: PR Conventional Commit Validation"]):::atlasWorkflow
      job_3_validate_pr_title["validate-pr-title"]:::atlasJob
      wf_3_PR_Conventional_Commit_Validation --> job_3_validate_pr_title
    end
    pipeline_root --> wf_3_PR_Conventional_Commit_Validation
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_4_Publish["Publish (2 jobs)"]
      direction TB
      wf_4_Publish(["Trigger: Publish"]):::atlasWorkflow
      job_4_check_package_version["check-package-version"]:::atlasJob
      job_4_release["release"]:::atlasJob
      wf_4_Publish --> job_4_check_package_version
      job_4_check_package_version --> job_4_release
    end
    pipeline_root --> wf_4_Publish
    subgraph sg_wf_5_release_please["release-please (1 jobs)"]
      direction TB
      wf_5_release_please(["Trigger: release-please"]):::atlasWorkflow
      job_5_release_please["release-please"]:::atlasJob
      wf_5_release_please --> job_5_release_please
    end
    pipeline_root --> wf_5_release_please
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_1_Notify_Slack_for_wizard_issues["Notify Slack for wizard issues (1 jobs)"]
      direction TB
      wf_1_Notify_Slack_for_wizard_issues(["Trigger: Notify Slack for wizard issues"]):::atlasWorkflow
      job_1_notify["notify"]:::atlasJob
      wf_1_Notify_Slack_for_wizard_issues --> job_1_notify
    end
    pipeline_root --> wf_1_Notify_Slack_for_wizard_issues
  end
```
