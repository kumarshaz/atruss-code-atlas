---
title: Architecture — PostHog/posthog-android
description: Arc42 and Pipeline report for PostHog/posthog-android
---

# Repository Architecture Analysis: PostHog/posthog-android

## Metadata
- **SHA**: `8a772db9c4e9a09ef3dc117ee8ceedadbb133f3f`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 14.88
- **avg_cyclomatic_complexity**: 22.18
- **component_count**: 3
- **dead_code_count**: 6
- **dead_code_symbols**: 6 entry(ies)
- **duplication_pct**: 83.74
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 570
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Spring Boot
- **import_edges**: 100 entry(ies)
- **loc**: 183307
- **max_cognitive_complexity**: 1275
- **max_cyclomatic_complexity**: 1299
- **sloc**: 146743
- **test_file_count**: 293

# Architecture: PostHog/posthog-android

## Context
- **Repository**: `PostHog/posthog-android`
- **SHA**: `8a772db9c4e9a09ef3dc117ee8ceedadbb133f3f`
- **Ecosystem**: Java
- **Framework**: Spring Boot

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — PostHog/posthog-android
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    ActionController["ActionController : API_ROUTE"]:::atlasJob
    PostHogConfiguration["PostHogConfiguration : CONFIG"]:::atlasJob
    PostHogSpringSampleApplication["PostHogSpringSampleApplication : CONFIG"]:::atlasJob
```

## Component Details
- **ActionController** (`posthog-samples/posthog-spring-sample/src/main/java/com/posthog/spring/sample/ActionController.java`): API_ROUTE
- **PostHogConfiguration** (`posthog-samples/posthog-spring-sample/src/main/java/com/posthog/spring/sample/PostHogConfiguration.java`): CONFIG
- **PostHogSpringSampleApplication** (`posthog-samples/posthog-spring-sample/src/main/java/com/posthog/spring/sample/PostHogSpringSampleApplication.java`): CONFIG

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (34.55/100)
- **Technical Debt Score**: 65.45
- **Estimated Remediation Effort**: 146.11h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 8.00 | 0.20 | avg_cc=22.18, max_cc=1299, duplication=83.74%, dead_code=6 |
| Dependency Health | `A` | 94.68 | 0.15 | dependencies=141, outdated=0, vulnerable=15, has_lockfile=True |
| Maintainability | `F` | 12.00 | 0.15 | avg_cognitive=14.88, max_cognitive=1275, fitness_violations=3, oversized_files=24 |
| Pipeline Health | `F` | 43.00 | 0.15 | workflows=11, operational_antipatterns=13, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=19, secrets=20, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (83.74) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (1275.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (1299.0) exceeds policy threshold (20.0).

### Workspace Packages
- **posthog** (`posthog`, react_ts_js, pnpm)
- **posthog-android** (`posthog-android`, react_ts_js, pnpm)
- **posthog-android-gradle-plugin** (`posthog-android-gradle-plugin`, react_ts_js, pnpm)
- **posthog-android-surveys-compose** (`posthog-android-surveys-compose`, react_ts_js, pnpm)
- **posthog-maven-plugin** (`posthog-maven-plugin`, react_ts_js, pnpm)
- **posthog-server** (`posthog-server`, react_ts_js, pnpm)
- **posthog-server-openfeature** (`posthog-server-openfeature`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 141 | **Vulnerabilities**: 19 | **Secrets**: 20

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-269g-pwp5-87pp`** `junit:junit` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-36p3-wjmg-h94x`** `org.springframework.boot:spring-boot-starter-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3cqm-mf7h-prrj`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3cqm-mf7h-prrj`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3cqm-mf7h-prrj`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3cqm-mf7h-prrj`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3cqm-mf7h-prrj`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4hc2-jh7r-wrc3`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4hc2-jh7r-wrc3`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4hc2-jh7r-wrc3`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4hc2-jh7r-wrc3`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4hc2-jh7r-wrc3`** `com.squareup.okhttp3:okhttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4jrv-ppp4-jm57`** `com.google.code.gson:gson` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4jrv-ppp4-jm57`** `com.google.code.gson:gson` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4jrv-ppp4-jm57`** `com.google.code.gson:gson` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4jrv-ppp4-jm57`** `com.google.code.gson:gson` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4jrv-ppp4-jm57`** `com.google.code.gson:gson` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r937-wjx7-w2jp`** `org.jetbrains.kotlin:kotlin-gradle-plugin` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-w33c-445m-f8w7`** `com.squareup.okio:okio` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog-android/src/main/java/com/posthog/android/internal/errortracking/NativeCrashOptOutIntervalStore.kt:19` (`private val closedKey = "$CLO***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog-android/src/test/resources/json/snapshots/flags-request.json:14` (`"api_key": "_6SG***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog-android/src/test/resources/json/snapshots/session-replay-request.json:41` (`"api_key": "_6SG***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog-samples/posthog-android-sample/src/main/java/com/posthog/android/sample/MyApp.kt:15` (`//        val projectToken = "_6SG***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog-samples/posthog-android-sample/src/main/java/com/posthog/android/sample/MyApp.kt:20` (`//        val projectToken = "phc_***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/java/com/posthog/PostHogOkHttpInterceptorTest.kt:4784` (`val singleFieldTokenPayload = "\n+d***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/java/com/posthog/internal/PostHogSerializerTest.kt:100` (`"api_key": "_6SG***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/java/com/posthog/internal/PostHogSerializerTest.kt:235` (`"api_key": "_6SG***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/basic-remote-config-features-disabled.json:2` (`"token": "phc_***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/basic-remote-config-features-enabled.json:2` (`"token": "phc_***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/basic-remote-config-no-flags.json:2` (`"token": "phc_***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/basic-remote-config-with-event-triggers.json:2` (`"token": "phc_***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/basic-remote-config-with-masking.json:2` (`"token": "phc_***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/basic-remote-config-with-sample-rate.json:2` (`"token": "phc_***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/basic-remote-config-with-surveys.json:2` (`"token": "phc_***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/basic-remote-config.json:2` (`"token": "phc_***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/batch-request.json:2` (`"api_key": "_6SG***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/flags-request.json:2` (`"api_key": "_6SG***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/remote-config-v2-trigger-groups-flag-leg.json:2` (`"token": "phc_***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/src/test/resources/json/remote-config-v2-trigger-groups.json:2` (`"token": "phc_***REDACTED***",`)

### Inventory Sample
- `androidx.activity:activity` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.activity:activity-compose` `1.13.0` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.activity:activity-compose` `1.13.0` (Maven, `posthog-samples/posthog-android-sample/build.gradle.kts`)
- `androidx.appfunctions:appfunctions` `1.0.0` (Maven, `posthog-samples/posthog-android-sample/build.gradle.kts`)
- `androidx.compose.foundation:foundation` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.compose.material3:material3` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.compose.material3:material3` `*` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.compose.material3:material3` `*` (Maven, `posthog-samples/posthog-android-sample/build.gradle.kts`)
- `androidx.compose.material:material-icons-core` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.compose.ui:ui` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.compose.ui:ui` `*` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.compose.ui:ui` `*` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.compose.ui:ui` `*` (Maven, `posthog-samples/posthog-android-sample/build.gradle.kts`)
- `androidx.compose.ui:ui-graphics` `*` (Maven, `posthog-samples/posthog-android-sample/build.gradle.kts`)
- `androidx.compose.ui:ui-test-junit4` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.compose.ui:ui-test-junit4` `*` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.compose.ui:ui-test-manifest` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.compose.ui:ui-test-manifest` `*` (Maven, `posthog-samples/posthog-android-sample/build.gradle.kts`)
- `androidx.compose.ui:ui-tooling` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.compose.ui:ui-tooling` `*` (Maven, `posthog-samples/posthog-android-sample/build.gradle.kts`)
- `androidx.compose.ui:ui-tooling-preview` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.compose.ui:ui-tooling-preview` `*` (Maven, `posthog-samples/posthog-android-sample/build.gradle.kts`)
- `androidx.core:core` `*` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.lifecycle:lifecycle-common-java8` `*` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.lifecycle:lifecycle-process` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.lifecycle:lifecycle-process` `*` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.test.ext:junit` `*` (Maven, `posthog-android-surveys-compose/build.gradle.kts`)
- `androidx.test.ext:junit` `*` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.test:core` `*` (Maven, `posthog-android/build.gradle.kts`)
- `androidx.test:core-ktx` `*` (Maven, `posthog-android/build.gradle.kts`)
- ... (+111 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_posthog["posthog"]:::atlasCategory
        mod_posthog_android["posthog-android"]:::atlasCategory
        mod_posthog_android_gradle_plugin["posthog-android-gradle-plugin"]:::atlasCategory
        mod_posthog_android_surveys_compose["posthog-android-surveys-compose"]:::atlasCategory
        mod_posthog_maven_plugin["posthog-maven-plugin"]:::atlasCategory
        mod_posthog_server["posthog-server"]:::atlasCategory
        mod_posthog_server_openfeature["posthog-server-openfeature"]:::atlasCategory
        mod_sdk_compliance_adapter["sdk_compliance_adapter"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_sdk_compliance_adapter_Dockerfile["sdk_compliance_adapter/Dockerfile"]:::atlasWorkflow
        art_sdk_compliance_adapter_docker_compose_yml["sdk_compliance_adapter/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_app_functions_e2e_yml_app_functions["app-functions-e2e.yml#app-functions"]:::atlasJob
        job_generate_references_yml_generate_references["generate-references.yml#generate-references"]:::atlasJob
        job_release_yml_prepare_release["release.yml#prepare-release"]:::atlasJob
        job_release_yml_release["release.yml#release"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_Release["Release"]:::atlasTarget
    end
    job_generate_references_yml_generate_references -->|DEPLOYS_TO| env_Release
    job_release_yml_release -->|DEPLOYS_TO| env_Release
    mod_posthog -->|BUILT_BY| job_app_functions_e2e_yml_app_functions
    mod_posthog -->|DEPLOYED_BY| job_release_yml_prepare_release
    mod_posthog -->|PACKAGED_BY| art_sdk_compliance_adapter_docker_compose_yml
    mod_posthog_android -->|BUILT_BY| job_app_functions_e2e_yml_app_functions
    mod_posthog_android -->|DEPLOYED_BY| job_release_yml_prepare_release
    mod_posthog_android -->|PACKAGED_BY| art_sdk_compliance_adapter_docker_compose_yml
    mod_posthog_android_gradle_plugin -->|DEPLOYED_BY| job_release_yml_prepare_release
    mod_posthog_android_surveys_compose -->|DEPLOYED_BY| job_release_yml_prepare_release
    mod_posthog_maven_plugin -->|DEPLOYED_BY| job_release_yml_prepare_release
    mod_posthog_server -->|DEPLOYED_BY| job_release_yml_prepare_release
    mod_posthog_server_openfeature -->|DEPLOYED_BY| job_release_yml_prepare_release
    mod_sdk_compliance_adapter -->|PACKAGED_BY| art_sdk_compliance_adapter_Dockerfile
    mod_sdk_compliance_adapter -->|PACKAGED_BY| art_sdk_compliance_adapter_docker_compose_yml
```

- `generate-references.yml#generate-references` (ci_job) --[DEPLOYS_TO]--> `Release` (environment)
- `release.yml#release` (ci_job) --[DEPLOYS_TO]--> `Release` (environment)
- `posthog` (code_module) --[BUILT_BY]--> `app-functions-e2e.yml#app-functions` (ci_job)
- `posthog` (code_module) --[DEPLOYED_BY]--> `release.yml#prepare-release` (ci_job)
- `posthog` (code_module) --[PACKAGED_BY]--> `sdk_compliance_adapter/docker-compose.yml` (container)
- `posthog-android` (code_module) --[BUILT_BY]--> `app-functions-e2e.yml#app-functions` (ci_job)
- `posthog-android` (code_module) --[DEPLOYED_BY]--> `release.yml#prepare-release` (ci_job)
- `posthog-android` (code_module) --[PACKAGED_BY]--> `sdk_compliance_adapter/docker-compose.yml` (container)
- `posthog-android-gradle-plugin` (code_module) --[DEPLOYED_BY]--> `release.yml#prepare-release` (ci_job)
- `posthog-android-surveys-compose` (code_module) --[DEPLOYED_BY]--> `release.yml#prepare-release` (ci_job)
- `posthog-maven-plugin` (code_module) --[DEPLOYED_BY]--> `release.yml#prepare-release` (ci_job)
- `posthog-server` (code_module) --[DEPLOYED_BY]--> `release.yml#prepare-release` (ci_job)
- `posthog-server-openfeature` (code_module) --[DEPLOYED_BY]--> `release.yml#prepare-release` (ci_job)
- `sdk_compliance_adapter` (code_module) --[PACKAGED_BY]--> `sdk_compliance_adapter/Dockerfile` (container)
- `sdk_compliance_adapter` (code_module) --[PACKAGED_BY]--> `sdk_compliance_adapter/docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — PostHog/posthog-android
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["PostHog/posthog-android (11 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (4 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_1_Build___Test["Build & Test (2 jobs)"]
      direction TB
      wf_1_Build___Test(["Trigger: Build & Test"]):::atlasWorkflow
      job_1_detect_markdown_only["detect-markdown-only"]:::atlasJob
      job_1_build["build"]:::atlasJob
      wf_1_Build___Test --> job_1_detect_markdown_only
      job_1_detect_markdown_only --> job_1_build
    end
    pipeline_root --> wf_1_Build___Test
    subgraph sg_wf_2_Changeset_hygiene["Changeset hygiene (1 jobs)"]
      direction TB
      wf_2_Changeset_hygiene(["Trigger: Changeset hygiene"]):::atlasWorkflow
      job_2_check["check"]:::atlasJob
      wf_2_Changeset_hygiene --> job_2_check
    end
    pipeline_root --> wf_2_Changeset_hygiene
    subgraph sg_wf_6_Lint_PR["Lint PR (1 jobs)"]
      direction TB
      wf_6_Lint_PR(["Trigger: Lint PR"]):::atlasWorkflow
      job_6_lint_pr["lint-pr"]:::atlasJob
      wf_6_Lint_PR --> job_6_lint_pr
    end
    pipeline_root --> wf_6_Lint_PR
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_App_Functions_E2E["App Functions E2E (1 jobs)"]
      direction TB
      wf_0_App_Functions_E2E(["Trigger: App Functions E2E"]):::atlasWorkflow
      job_0_app_functions["app-functions"]:::atlasJob
      wf_0_App_Functions_E2E --> job_0_app_functions
    end
    pipeline_root --> wf_0_App_Functions_E2E
    subgraph sg_wf_4_Generate_references["Generate references (1 jobs)"]
      direction TB
      wf_4_Generate_references(["Trigger: Generate references"]):::atlasWorkflow
      job_4_generate_references["generate-references"]:::atlasJob
      wf_4_Generate_references --> job_4_generate_references
    end
    pipeline_root --> wf_4_Generate_references
    subgraph sg_wf_9_SDK_Compliance_Tests["SDK Compliance Tests (1 jobs)"]
      direction TB
      wf_9_SDK_Compliance_Tests(["Trigger: SDK Compliance Tests"]):::atlasWorkflow
      job_9_test_android_sdk["test-android-sdk"]:::atlasJob
      wf_9_SDK_Compliance_Tests --> job_9_test_android_sdk
    end
    pipeline_root --> wf_9_SDK_Compliance_Tests
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (2 workflows · 9 jobs)"]
    direction TB
    subgraph sg_wf_7_Release_failure_notification["Release failure notification (1 jobs)"]
      direction TB
      wf_7_Release_failure_notification(["Trigger: Release failure notification"]):::atlasWorkflow
      job_7_notify_failed["notify-failed"]:::atlasJob
      wf_7_Release_failure_notification --> job_7_notify_failed
    end
    pipeline_root --> wf_7_Release_failure_notification
    subgraph sg_wf_8_Release["Release (8 jobs)"]
      direction TB
      wf_8_Release(["Trigger: Release"]):::atlasWorkflow
      job_8_check_changesets["check-changesets"]:::atlasJob
      job_8_prepare_release["prepare-release"]:::atlasJob
      job_8_dry_release["dry-release"]:::atlasJob
      wf_8_Release --> job_8_check_changesets
      job_8_check_changesets --> job_8_prepare_release
      job_8_prepare_release --> job_8_dry_release
    end
    pipeline_root --> wf_8_Release
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_3_CodeQL_Advanced["CodeQL Advanced (1 jobs)"]
      direction TB
      wf_3_CodeQL_Advanced(["Trigger: CodeQL Advanced"]):::atlasWorkflow
      job_3_analyze["analyze"]:::atlasJob
      wf_3_CodeQL_Advanced --> job_3_analyze
    end
    pipeline_root --> wf_3_CodeQL_Advanced
    subgraph sg_wf_10_Handle_stale_issues_and_PRs["Handle stale issues and PRs (1 jobs)"]
      direction TB
      wf_10_Handle_stale_issues_and_PRs(["Trigger: Handle stale issues and PRs"]):::atlasWorkflow
      job_10_stale["stale"]:::atlasJob
      wf_10_Handle_stale_issues_and_PRs --> job_10_stale
    end
    pipeline_root --> wf_10_Handle_stale_issues_and_PRs
  end
  wf_more["+1 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
