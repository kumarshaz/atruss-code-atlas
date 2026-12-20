---
title: Architecture — PostHog/context-mill
description: Arc42 and Pipeline report for PostHog/context-mill
---

# Repository Architecture Analysis: PostHog/context-mill

## Metadata
- **SHA**: `ea0dc067dda350e93420cdecca6ca4965f5ce42e`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.09
- **avg_cyclomatic_complexity**: 3.0
- **component_count**: 232
- **dead_code_count**: 17
- **dead_code_symbols**: 17 entry(ies)
- **duplication_pct**: 68.71
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 429
- **fitness_passed**: False
- **fitness_violation_count**: 20
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 32264
- **max_cognitive_complexity**: 139
- **max_cyclomatic_complexity**: 75
- **sloc**: 25739
- **test_file_count**: 53

# Architecture: PostHog/context-mill

## Context
- **Repository**: `PostHog/context-mill`
- **SHA**: `ea0dc067dda350e93420cdecca6ca4965f5ce42e`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — PostHog/context-mill
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["PostHog/context-mill (232 components)"]):::atlasRoot
    subgraph sg_dir_0_example_apps["example-apps (231)"]
      direction TB
      dir_0_example_apps["example-apps (231)"]:::atlasCategory
      sub_0_0_laravel["laravel (33)"]:::atlasWorkflow
      dir_0_example_apps --> sub_0_0_laravel
      sub_0_1_fastapi["fastapi (14)"]:::atlasWorkflow
      dir_0_example_apps --> sub_0_1_fastapi
      sub_0_2_elixir["elixir (12)"]:::atlasWorkflow
      dir_0_example_apps --> sub_0_2_elixir
      sub_0_more["+37 more submodules (172)"]:::atlasMore
      dir_0_example_apps --> sub_0_more
    end
    repo_root --> dir_0_example_apps
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
    sub_0_1_fastapi -.->|"15 deps"| sub_0_0_laravel
    sub_0_0_laravel -.->|"2 deps"| sub_0_more
    sub_0_more -.->|"2 deps"| sub_0_0_laravel
    linkStyle 6 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details

Showing top 60 representative components out of 232 across 2 module group(s):

- **Module `example-apps`** (231 components — UI_COMPONENT: 86, API_ROUTE: 55, module: 49)
- **Module `(root)`** (1 components — MODULE: 1)

- **App** (`example-apps/react-react-router-7-framework/app/root.tsx`): UI_COMPONENT (deps: AuthProvider, ErrorBoundary, Header, Layout, Root, RootErrorBoundary (+1 more))
- **App** (`example-apps/react-vite/src/App.jsx`): UI_COMPONENT (deps: AuthProvider, Burrito, BurritoPage, Header, Home, Profile (+1 more))
- **ErrorBoundary** (`example-apps/react-react-router-7-framework/app/root.tsx`): UI_COMPONENT (deps: App, AuthProvider, Header, Layout, Root, RootErrorBoundary (+1 more))
- **Layout** (`example-apps/react-react-router-7-framework/app/root.tsx`): UI_COMPONENT (deps: App, AuthProvider, ErrorBoundary, Header, Root, RootErrorBoundary (+1 more))
- **BurritoPage** (`example-apps/react-react-router-7-framework/app/routes/burrito.tsx`): UI_COMPONENT (deps: API_events_burrito, AuthProvider, Burrito, BurritoScreen, Route)
- **RootNavigator** (`example-apps/react-native/src/navigation/RootNavigator.tsx`): UI_COMPONENT (deps: AuthProvider, BurritoScreen, HomeScreen, ProfileScreen)
- **ProfilePage** (`example-apps/react-react-router-7-framework/app/routes/profile.tsx`): UI_COMPONENT (deps: AuthProvider, ProfileScreen, Route)
- **App** (`example-apps/react-native/App.tsx`): UI_COMPONENT (deps: AuthProvider, RootNavigator)
- **App** (`example-apps/remix/app/root.tsx`): UI_COMPONENT (deps: AuthProvider, PHProvider)
- **Application** (`example-apps/java-spring-boot/src/main/java/com/posthog/example/Application.java`): CONFIG (deps: BurritoController, PostHogConfiguration)
- **BurritoScreen** (`example-apps/react-native/src/screens/BurritoScreen.tsx`): UI_COMPONENT (deps: AuthProvider, RootNavigator)
- **ErrorBoundary** (`example-apps/remix/app/root.tsx`): UI_COMPONENT (deps: AuthProvider, PHProvider)
- **HomeScreen** (`example-apps/react-native/src/screens/HomeScreen.tsx`): UI_COMPONENT (deps: AuthProvider, RootNavigator)
- **Layout** (`example-apps/remix/app/root.tsx`): UI_COMPONENT (deps: AuthProvider, PHProvider)
- **ProfileScreen** (`example-apps/react-native/src/screens/ProfileScreen.tsx`): UI_COMPONENT (deps: AuthProvider, RootNavigator)
- **Root** (`example-apps/react-react-router-6/src/routes/Root.jsx`): UI_COMPONENT (deps: AuthProvider, Header)
- **Root** (`example-apps/react-react-router-7-data/app/root.tsx`): UI_COMPONENT (deps: AuthProvider, Header)
- **Root** (`example-apps/react-react-router-7-declarative/src/routes/Root.tsx`): UI_COMPONENT (deps: AuthProvider, Header)
- **RootErrorBoundary** (`example-apps/react-react-router-7-data/app/root.tsx`): UI_COMPONENT (deps: AuthProvider, Header)
- **Route** (`example-apps/react-tanstack-router-file-based/src/routes/__root.tsx`): UI_COMPONENT (deps: AuthProvider, Header)
- **Route** (`example-apps/tanstack-start/src/routes/__root.tsx`): UI_COMPONENT (deps: AuthProvider, Header)
- **AuthService** (`example-apps/angular/src/app/services/auth.service.ts`): SERVICE (deps: PostHogService)
- **Burrito** (`example-apps/react-vite/src/pages/Burrito.jsx`): UI_COMPONENT (deps: AuthProvider)
- **Burrito** (`example-apps/remix/app/routes/burrito.tsx`): UI_COMPONENT (deps: AuthProvider)
- **BurritoController** (`example-apps/java-spring-boot/src/main/java/com/posthog/example/controller/BurritoController.java`): API_ROUTE (deps: GlobalExceptionHandler)
- **BurritoPage** (`example-apps/react-react-router-6/src/routes/Burrito.jsx`): UI_COMPONENT (deps: AuthProvider)
- **BurritoPage** (`example-apps/react-react-router-7-data/app/routes/burrito.tsx`): UI_COMPONENT (deps: AuthProvider)
- **BurritoPage** (`example-apps/react-react-router-7-declarative/src/routes/Burrito.tsx`): UI_COMPONENT (deps: AuthProvider)
- **BurritoScreen** (`example-apps/expo/app/burrito.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Header** (`example-apps/react-react-router-6/src/components/Header.jsx`): UI_COMPONENT (deps: AuthProvider)
- **Header** (`example-apps/react-react-router-7-data/app/components/Header.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Header** (`example-apps/react-react-router-7-declarative/src/components/Header.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Header** (`example-apps/react-react-router-7-framework/app/components/Header.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Header** (`example-apps/react-tanstack-router-file-based/src/components/Header.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Header** (`example-apps/react-vite/src/components/Header.jsx`): UI_COMPONENT (deps: AuthProvider)
- **Header** (`example-apps/tanstack-start/src/components/Header.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Home** (`example-apps/react-react-router-6/src/routes/Home.jsx`): UI_COMPONENT (deps: AuthProvider)
- **Home** (`example-apps/react-react-router-7-data/app/routes/home.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Home** (`example-apps/react-react-router-7-declarative/src/routes/Home.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Home** (`example-apps/react-react-router-7-framework/app/routes/home.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Home** (`example-apps/react-vite/src/pages/Home.jsx`): UI_COMPONENT (deps: AuthProvider)
- **HomeScreen** (`example-apps/expo/app/index.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Index** (`example-apps/remix/app/routes/_index.tsx`): UI_COMPONENT (deps: AuthProvider)
- **PostHogConfiguration** (`example-apps/java-spring-boot/src/main/java/com/posthog/example/config/PostHogConfiguration.java`): CONFIG (deps: GlobalExceptionHandler)
- **Profile** (`example-apps/react-vite/src/pages/Profile.jsx`): UI_COMPONENT (deps: AuthProvider)
- **ProfilePage** (`example-apps/react-react-router-6/src/routes/Profile.jsx`): UI_COMPONENT (deps: AuthProvider)
- **ProfilePage** (`example-apps/react-react-router-7-data/app/routes/profile.tsx`): UI_COMPONENT (deps: AuthProvider)
- **ProfilePage** (`example-apps/react-react-router-7-declarative/src/routes/Profile.tsx`): UI_COMPONENT (deps: AuthProvider)
- **ProfileScreen** (`example-apps/expo/app/profile.tsx`): UI_COMPONENT (deps: AuthProvider)
- **RootLayout** (`example-apps/expo/app/_layout.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Route** (`example-apps/react-tanstack-router-file-based/src/routes/burrito.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Route** (`example-apps/react-tanstack-router-file-based/src/routes/index.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Route** (`example-apps/react-tanstack-router-file-based/src/routes/profile.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Route** (`example-apps/tanstack-start/src/routes/burrito.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Route** (`example-apps/tanstack-start/src/routes/index.tsx`): UI_COMPONENT (deps: AuthProvider)
- **Route** (`example-apps/tanstack-start/src/routes/profile.tsx`): UI_COMPONENT (deps: AuthProvider)
- **burrito** (`example-apps/fastapi/app/routers/main.py`): API_ROUTE (deps: User)
- **burrito** (`example-apps/flask/app/main/routes.py`): API_ROUTE (deps: User)
- **dashboard** (`example-apps/fastapi/app/routers/main.py`): API_ROUTE (deps: User)
- **dashboard** (`example-apps/flask/app/main/routes.py`): API_ROUTE (deps: User)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (32.16/100)
- **Technical Debt Score**: 67.84
- **Estimated Remediation Effort**: 3453.95h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=3.00, max_cc=75, duplication=68.71%, dead_code=17 |
| Dependency Health | `A` | 96.39 | 0.15 | dependencies=13947, outdated=0, vulnerable=1006, has_lockfile=True |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=3.09, max_cognitive=139, fitness_violations=20, oversized_files=2 |
| Pipeline Health | `F` | 8.00 | 0.15 | workflows=8, operational_antipatterns=15, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=3351, secrets=0, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (burrito -> User)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (dashboard -> User)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (home -> User)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (login -> User)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (logout -> User)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (profile -> User)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (signup -> User)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (signup_page -> User)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (update_profile -> User)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (App -> ErrorBoundary -> App)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (App -> ErrorBoundary -> Layout -> App)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (App -> Layout -> App)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (App -> Layout -> ErrorBoundary -> App)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BurritoScreen -> RootNavigator -> BurritoScreen)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ErrorBoundary -> Layout -> ErrorBoundary)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (HomeScreen -> RootNavigator -> HomeScreen)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ProfileScreen -> RootNavigator -> ProfileScreen)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (68.71) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (139.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (75.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 13947 | **Vulnerabilities**: 3351 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `EEF-CVE-2026-105659`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-105660`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-108525`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-108529`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-109584`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-110314`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-110499`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-111101`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-113436`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-115269`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-116078`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-117645`** `phoenix_html` `4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-121807`** `phoenix` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-126334`** `phoenix_live_view` `1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-128361`** `phoenix` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-129344`** `phoenix` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-134907`** `phoenix_live_view` `1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-144442`** `phoenix_live_view` `1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-32689`** `phoenix` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-39803`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-39804`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-39805`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-39807`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-42786`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-42788`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-56811`** `phoenix` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-56812`** `phoenix` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-64941`** `phoenix_live_view` `1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-74836`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `EEF-CVE-2026-75484`** `bandit` `1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22cc-p3c6-wpvm`** `h3` `1.15.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.26.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2328-f5f3-gj25`** `node-forge` `1.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2328-f5f3-gj25`** `node-forge` `1.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2328-f5f3-gj25`** `node-forge` `1.3.3` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `com.android.tools.build:gradle` `*` (Maven, `example-apps/react-native/android/build.gradle`)
- `com.facebook.react:hermes-android` `*` (Maven, `example-apps/react-native/android/app/build.gradle`)
- `com.facebook.react:react-android` `*` (Maven, `example-apps/react-native/android/app/build.gradle`)
- `com.facebook.react:react-native-gradle-plugin` `*` (Maven, `example-apps/react-native/android/build.gradle`)
- `com.posthog:posthog-server` `2.+` (Maven, `example-apps/java-spring-boot/build.gradle`)
- `org.jetbrains.kotlin:kotlin-gradle-plugin` `*` (Maven, `example-apps/react-native/android/build.gradle`)
- `org.springframework.boot:spring-boot-starter-thymeleaf` `*` (Maven, `example-apps/java-spring-boot/build.gradle`)
- `org.springframework.boot:spring-boot-starter-web` `*` (Maven, `example-apps/java-spring-boot/build.gradle`)
- `PostHog.AspNetCore` `2.9.12` (NuGet, `example-apps/dotnet/PostHogExample.csproj`)
- `Django` `4.2` (PyPI, `example-apps/django/requirements.txt`)
- `Flask` `3.1.0` (PyPI, `example-apps/flask/requirements.txt`)
- `Flask-Login` `0.6.3` (PyPI, `example-apps/flask/requirements.txt`)
- `Flask-SQLAlchemy` `3.1.0` (PyPI, `example-apps/flask/requirements.txt`)
- `Werkzeug` `3.0.0` (PyPI, `example-apps/flask/requirements.txt`)
- `fastapi` `0.109.0` (PyPI, `example-apps/fastapi/requirements.txt`)
- `itsdangerous` `2.0.0` (PyPI, `example-apps/fastapi/requirements.txt`)
- `jinja2` `3.0.0` (PyPI, `example-apps/fastapi/requirements.txt`)
- `posthog` `8` (PyPI, `example-apps/django/requirements.txt`)
- `posthog` `8` (PyPI, `example-apps/fastapi/requirements.txt`)
- `posthog` `8` (PyPI, `example-apps/flask/requirements.txt`)
- `posthog` `8` (PyPI, `example-apps/python/requirements.txt`)
- `pydantic` `2.0.0` (PyPI, `example-apps/fastapi/requirements.txt`)
- `pydantic-settings` `2.0.0` (PyPI, `example-apps/fastapi/requirements.txt`)
- `python-dotenv` `1.0.0` (PyPI, `example-apps/django/requirements.txt`)
- `python-dotenv` `1.0.0` (PyPI, `example-apps/fastapi/requirements.txt`)
- `python-dotenv` `1.0.0` (PyPI, `example-apps/flask/requirements.txt`)
- `python-dotenv` `1.0.0` (PyPI, `example-apps/python/requirements.txt`)
- `python-multipart` `0.0.9` (PyPI, `example-apps/fastapi/requirements.txt`)
- `sqlalchemy` `2.0.0` (PyPI, `example-apps/fastapi/requirements.txt`)
- `uvicorn` `0.27.0` (PyPI, `example-apps/fastapi/requirements.txt`)
- ... (+13917 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph ci_jobs["CI/CD Jobs"]
        job_mirror_dryrun_yml_dry_run["mirror-dryrun.yml#dry-run"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_aws["aws"]:::atlasTarget
    end
    job_mirror_dryrun_yml_dry_run -->|DEPLOYS_TO| env_aws
```

- `mirror-dryrun.yml#dry-run` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — PostHog/context-mill
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["PostHog/context-mill (8 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (4 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_2_PostHog_Context_Mill___E2E_tests["PostHog Context Mill - E2E tests (2 jobs)"]
      direction TB
      wf_2_PostHog_Context_Mill___E2E_tests(["Trigger: PostHog Context Mill - E2E tests"]):::atlasWorkflow
      job_2_discover["discover"]:::atlasJob
      job_2_test["test"]:::atlasJob
      wf_2_PostHog_Context_Mill___E2E_tests --> job_2_discover
      job_2_discover --> job_2_test
    end
    pipeline_root --> wf_2_PostHog_Context_Mill___E2E_tests
    subgraph sg_wf_3_PostHog_Context_Mill___Integration_tests["PostHog Context Mill - Integration tests (2 jobs)"]
      direction TB
      wf_3_PostHog_Context_Mill___Integration_tests(["Trigger: PostHog Context Mill - Integration tests"]):::atlasWorkflow
      job_3_discover["discover"]:::atlasJob
      job_3_test["test"]:::atlasJob
      wf_3_PostHog_Context_Mill___Integration_tests --> job_3_discover
      job_3_discover --> job_3_test
    end
    pipeline_root --> wf_3_PostHog_Context_Mill___Integration_tests
    subgraph sg_wf_4_Mirror_dry_run["Mirror dry run (1 jobs)"]
      direction TB
      wf_4_Mirror_dry_run(["Trigger: Mirror dry run"]):::atlasWorkflow
      job_4_dry_run["dry-run"]:::atlasJob
      wf_4_Mirror_dry_run --> job_4_dry_run
    end
    pipeline_root --> wf_4_Mirror_dry_run
    subgraph sg_wf_7_Wizard_CI_Trigger["Wizard CI Trigger (2 jobs)"]
      direction TB
      wf_7_Wizard_CI_Trigger(["Trigger: Wizard CI Trigger"]):::atlasWorkflow
      job_7_post_welcome["post-welcome"]:::atlasJob
      job_7_handle_command["handle-command"]:::atlasJob
      wf_7_Wizard_CI_Trigger --> job_7_post_welcome
      wf_7_Wizard_CI_Trigger --> job_7_handle_command
    end
    pipeline_root --> wf_7_Wizard_CI_Trigger
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Build_and_release["Build and release (2 jobs)"]
      direction TB
      wf_0_Build_and_release(["Trigger: Build and release"]):::atlasWorkflow
      job_0_check_version["check-version"]:::atlasJob
      job_0_build_and_release["build-and-release"]:::atlasJob
      wf_0_Build_and_release --> job_0_check_version
      job_0_check_version --> job_0_build_and_release
    end
    pipeline_root --> wf_0_Build_and_release
    subgraph sg_wf_5_release_please["release-please (1 jobs)"]
      direction TB
      wf_5_release_please(["Trigger: release-please"]):::atlasWorkflow
      job_5_release_please["release-please"]:::atlasJob
      wf_5_release_please --> job_5_release_please
    end
    pipeline_root --> wf_5_release_please
  end
  subgraph sg_grp_2_CI___Verification["CI & Verification (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_1_PostHog_Context_Mill___Build["PostHog Context Mill - Build (1 jobs)"]
      direction TB
      wf_1_PostHog_Context_Mill___Build(["Trigger: PostHog Context Mill - Build"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      wf_1_PostHog_Context_Mill___Build --> job_1_build
    end
    pipeline_root --> wf_1_PostHog_Context_Mill___Build
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_6_Security["Security (1 jobs)"]
      direction TB
      wf_6_Security(["Trigger: Security"]):::atlasWorkflow
      job_6_semgrep_general["semgrep-general"]:::atlasJob
      wf_6_Security --> job_6_semgrep_general
    end
    pipeline_root --> wf_6_Security
  end
```
