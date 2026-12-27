---
title: Architecture — PostHog/hoglake
description: Arc42 and Pipeline report for PostHog/hoglake
---

# Repository Architecture Analysis: PostHog/hoglake

## Metadata
- **SHA**: `8b68d55310c66608ab1714a02f8adea7c6852024`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 6.34
- **avg_cyclomatic_complexity**: 7.79
- **component_count**: 63
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 81.18
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 1093
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 437349
- **max_cognitive_complexity**: 610
- **max_cyclomatic_complexity**: 480
- **sloc**: 333258
- **test_file_count**: 1867

# Architecture: PostHog/hoglake

## Context
- **Repository**: `PostHog/hoglake`
- **SHA**: `8b68d55310c66608ab1714a02f8adea7c6852024`
- **Ecosystem**: Java
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — PostHog/hoglake
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["PostHog/hoglake (63 components)"]):::atlasRoot
    subgraph sg_dir_0_webui["webui (40)"]
      direction TB
      dir_0_webui["webui (40)"]:::atlasCategory
      sub_0_0_src["src (39)"]:::atlasWorkflow
      dir_0_webui --> sub_0_0_src
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_webui --> sub_0_1__module_root_
    end
    repo_root --> dir_0_webui
    subgraph sg_dir_1_pyhoglake_variant_codec["pyhoglake-variant-codec (17)"]
      direction TB
      dir_1_pyhoglake_variant_codec["pyhoglake-variant-codec (17)"]:::atlasCategory
      sub_1_0_src["src (11)"]:::atlasWorkflow
      dir_1_pyhoglake_variant_codec --> sub_1_0_src
      sub_1_1_tests["tests (4)"]:::atlasWorkflow
      dir_1_pyhoglake_variant_codec --> sub_1_1_tests
      sub_1_2_fuzz["fuzz (2)"]:::atlasWorkflow
      dir_1_pyhoglake_variant_codec --> sub_1_2_fuzz
    end
    repo_root --> dir_1_pyhoglake_variant_codec
    dir_2_millrace["millrace (3)"]:::atlasCategory
    repo_root --> dir_2_millrace
    dir_3_hedgerow["hedgerow (2)"]:::atlasCategory
    repo_root --> dir_3_hedgerow
    dir_4_ci["ci (1)"]:::atlasCategory
    repo_root --> dir_4_ci
```

## Component Details

Showing top 60 representative components out of 63 across 5 module group(s):

- **Module `webui`** (40 components — UI_COMPONENT: 39, MODULE: 1)
- **Module `pyhoglake-variant-codec`** (17 components — module: 17)
- **Module `millrace`** (3 components — SERVICE: 3)
- **Module `hedgerow`** (2 components — SERVICE: 2)
- **Module `ci`** (1 components — module: 1)

- **CatalogPage** (`webui/src/pages/CatalogPage.tsx`): UI_COMPONENT (deps: AuthStatus, ChangeBadge, ClampedText, ErrorBox, LedgerUnavailableNotice, OperatorTokenNotice (+13 more))
- **NamespacePage** (`webui/src/pages/NamespacePage.tsx`): UI_COMPONENT (deps: AuthStatus, ChangeBadge, ClampedText, ErrorBox, KindIcon, OperatorTokenNotice (+9 more))
- **TablePage** (`webui/src/pages/TablePage.tsx`): UI_COMPONENT (deps: ChangeBadge, ClampedText, CopyButton, ErrorBox, KindIcon, PartitionLookupPanel (+8 more))
- **CentralMaintenancePage** (`webui/src/pages/CentralMaintenancePage.tsx`): UI_COMPONENT (deps: AuthStatus, ErrorBox, LedgerUnavailableNotice, OperatorTokenNotice, ProxyAuthStatus, RUN_TASK_FILTERS (+7 more))
- **App** (`webui/src/App.tsx`): UI_COMPONENT (deps: CatalogPage, CatalogsPage, CentralMaintenancePage, ConsumersPage, DatabasePage, Layout (+6 more))
- **CatalogsPage** (`webui/src/pages/CatalogsPage.tsx`): UI_COMPONENT (deps: AuthStatus, ErrorBox, OperatorTokenNotice, PathCell, ProxyAuthStatus, SignInPanel (+4 more))
- **MaintenancePage** (`webui/src/pages/MaintenancePage.tsx`): UI_COMPONENT (deps: ErrorBox, LedgerUnavailableNotice, RUN_TASK_FILTERS, RunOutcomeBadge, RunStateBadge, RunSummary (+4 more))
- **PartitionLookupPanel** (`webui/src/components/PartitionLookupPanel.tsx`): UI_COMPONENT (deps: ChangeBadge, CopyButton, ErrorBox, PathCell, RemoteBadge, RemoteLine (+4 more))
- **DatabasePage** (`webui/src/pages/DatabasePage.tsx`): UI_COMPONENT (deps: AuthStatus, ErrorBox, OperatorTokenNotice, ProxyAuthStatus, SignInPanel, SkeletonBlock (+2 more))
- **MetricsPage** (`webui/src/pages/MetricsPage.tsx`): UI_COMPONENT (deps: AuthStatus, ErrorBox, OperatorTokenNotice, ProxyAuthStatus, SignInPanel, SkeletonBlock (+2 more))
- **Layout** (`webui/src/components/Layout.tsx`): UI_COMPONENT (deps: AuthStatus, EXPIRY_WARNING_SECONDS, KindIcon, OperatorTokenNotice, ProxyAuthStatus, SignInPanel)
- **ViewPage** (`webui/src/pages/ViewPage.tsx`): UI_COMPONENT (deps: ClampedText, CopyButton, ErrorBox, KindIcon, SkeletonBlock, SkeletonRows)
- **ConsumersPage** (`webui/src/pages/ConsumersPage.tsx`): UI_COMPONENT (deps: ErrorBox, SkeletonBlock, SkeletonRows, SnapshotId, SortableTh)
- **PartitionsPage** (`webui/src/pages/PartitionsPage.tsx`): UI_COMPONENT (deps: ErrorBox, SkeletonBlock, SkeletonRows, SortableTh)
- **LedgerUnavailableNotice** (`webui/src/components/maintenance.tsx`): UI_COMPONENT (deps: ErrorBox, SkeletonBlock, SkeletonRows)
- **RUN_TASK_FILTERS** (`webui/src/components/maintenance.tsx`): UI_COMPONENT (deps: ErrorBox, SkeletonBlock, SkeletonRows)
- **RunOutcomeBadge** (`webui/src/components/maintenance.tsx`): UI_COMPONENT (deps: ErrorBox, SkeletonBlock, SkeletonRows)
- **RunStateBadge** (`webui/src/components/maintenance.tsx`): UI_COMPONENT (deps: ErrorBox, SkeletonBlock, SkeletonRows)
- **RunSummary** (`webui/src/components/maintenance.tsx`): UI_COMPONENT (deps: ErrorBox, SkeletonBlock, SkeletonRows)
- **RunsTable** (`webui/src/components/maintenance.tsx`): UI_COMPONENT (deps: ErrorBox, SkeletonBlock, SkeletonRows)
- **AuthStatus** (`webui/src/components/Auth.tsx`): UI_COMPONENT (deps: EXPIRY_WARNING_SECONDS)
- **ClampedText** (`webui/src/components/ClampedText.tsx`): UI_COMPONENT (deps: CopyButton)
- **ErrorBox** (`webui/src/components/ErrorBox.tsx`): UI_COMPONENT (deps: EXPIRY_WARNING_SECONDS)
- **JournalingStageManager** (`millrace/tests/test_consumer.py`): SERVICE (deps: StageManager)
- **OperatorTokenNotice** (`webui/src/components/Auth.tsx`): UI_COMPONENT (deps: EXPIRY_WARNING_SECONDS)
- **PathCell** (`webui/src/components/PathCell.tsx`): UI_COMPONENT (deps: CopyButton)
- **ProxyAuthStatus** (`webui/src/components/Auth.tsx`): UI_COMPONENT (deps: EXPIRY_WARNING_SECONDS)
- **Service** (`hedgerow/tests/test_buffered_cli.py`): SERVICE (deps: BufferedService)
- **SignInPanel** (`webui/src/components/Auth.tsx`): UI_COMPONENT (deps: EXPIRY_WARNING_SECONDS)
- **BufferedService** (`hedgerow/src/hedgerow/buffered_service.py`): SERVICE
- **ChangeBadge** (`webui/src/components/badges.tsx`): UI_COMPONENT
- **CopyButton** (`webui/src/components/CopyButton.tsx`): UI_COMPONENT
- **EXPIRY_WARNING_SECONDS** (`webui/src/lib/auth.ts`): UI_COMPONENT
- **KindIcon** (`webui/src/components/KindIcon.tsx`): UI_COMPONENT
- **MaintenanceService** (`millrace/maintenance.py`): SERVICE
- **RemoteBadge** (`webui/src/components/badges.tsx`): UI_COMPONENT
- **RemoteLine** (`webui/src/components/badges.tsx`): UI_COMPONENT
- **SkeletonBlock** (`webui/src/components/Skeleton.tsx`): UI_COMPONENT
- **SkeletonRows** (`webui/src/components/Skeleton.tsx`): UI_COMPONENT
- **SnapshotId** (`webui/src/components/SnapshotId.tsx`): UI_COMPONENT
- **SortableTh** (`webui/src/components/SortableTh.tsx`): UI_COMPONENT
- **StageManager** (`millrace/stage.py`): SERVICE
- **StatsStateBadge** (`webui/src/components/badges.tsx`): UI_COMPONENT
- **TimeSeriesChart** (`webui/src/components/TimeSeriesChart.tsx`): UI_COMPONENT
- **consts** (`pyhoglake-variant-codec/src/consts.rs`): module
- **decode** (`pyhoglake-variant-codec/fuzz/fuzz_targets/decode.rs`): module
- **decode** (`pyhoglake-variant-codec/tests/decode.rs`): module
- **docker-compose.live-millrace** (`ci/docker-compose.live-millrace.yml`): module
- **encode** (`pyhoglake-variant-codec/tests/encode.rs`): module
- **encode_json** (`pyhoglake-variant-codec/fuzz/fuzz_targets/encode_json.rs`): module
- **hoglake-webui** (`webui/package.json`): MODULE
- **lib** (`pyhoglake-variant-codec/src/lib.rs`): module
- **mod** (`pyhoglake-variant-codec/src/decode/mod.rs`): module
- **mod** (`pyhoglake-variant-codec/src/encode/mod.rs`): module
- **mod** (`pyhoglake-variant-codec/tests/oracle/mod.rs`): module
- **parse** (`pyhoglake-variant-codec/src/encode/parse.rs`): module
- **python** (`pyhoglake-variant-codec/src/python.rs`): module
- **shred** (`pyhoglake-variant-codec/src/encode/shred.rs`): module
- **shred** (`pyhoglake-variant-codec/tests/shred.rs`): module
- **storage** (`pyhoglake-variant-codec/src/decode/storage.rs`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (35.99/100)
- **Technical Debt Score**: 64.01
- **Estimated Remediation Effort**: 334.49h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 28.84 | 0.20 | avg_cc=7.79, max_cc=480, duplication=81.18%, dead_code=1 |
| Dependency Health | `A` | 98.50 | 0.15 | dependencies=535, outdated=0, vulnerable=16, has_lockfile=True |
| Maintainability | `F` | 32.98 | 0.15 | avg_cognitive=6.34, max_cognitive=610, fitness_violations=3, oversized_files=25 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=19, operational_antipatterns=18, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=26, secrets=105, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (81.18) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (610.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (480.0) exceeds policy threshold (20.0).

### Workspace Packages
- **hoglake-bench** (`bench`, python, uv) -> internal deps: `pyhoglake`
- **hedgerow** (`hedgerow`, python, uv) -> internal deps: `pyhoglake`
- **millrace** (`millrace`, python, uv) -> internal deps: `pyhoglake`
- **pyhoglake** (`pyhoglake`, python, uv) -> internal deps: `pyhoglake-variant-codec`
- **pyhoglake-variant-codec** (`pyhoglake-variant-codec`, python, uv)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 535 | **Vulnerabilities**: 26 | **Secrets**: 105

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-6h9h-5c4r-fqgf`** `thrift` `0.22.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6pjx-3pjc-mrj8`** `thrift` `0.22.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6w46-j5rx-g56g`** `pytest` `8.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6w46-j5rx-g56g`** `pytest` `8.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6w46-j5rx-g56g`** `pytest` `8.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6w46-j5rx-g56g`** `pytest` `8.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8wv5-x4w7-5gww`** `thrift` `0.22.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hwrj-9rr4-24xh`** `thrift` `0.22.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1845`** `pytest` `8.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1845`** `pytest` `8.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1845`** `pytest` `8.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1845`** `pytest` `8.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-3925`** `thrift` `0.22.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-3926`** `thrift` `0.22.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-3927`** `thrift` `0.22.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `RUSTSEC-2026-0543`** `chrono` `0.4.45` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0543`** `chrono` `0.4.45` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0543`** `chrono` `0.4.45` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0543`** `chrono` `0.4.45` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0555`** `chrono-tz` `0.10.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0649`** `serde_json` `1.0.154` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0649`** `serde_json` `1.0.154` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0650`** `serde_json` `1.0.154` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0650`** `serde_json` `1.0.154` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0659`** `serde_json` `1.0.154` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2026-0659`** `serde_json` `1.0.154` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/kotlin/com/posthog/hoglake/auth/ContractVectors.kt:66` (`private const val KEY_X = "DJAd***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/kotlin/com/posthog/hoglake/auth/ContractVectors.kt:67` (`private const val KEY_Y = "HIhw***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:45` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:78` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:112` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:149` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:182` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:216` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:255` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:295` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:336` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:373` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:415` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:471` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:535` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:598` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:647` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:692` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:736` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:778` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:826` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:891` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:938` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:974` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1010` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1060` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1121` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1179` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1237` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1297` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1351` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1412` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1472` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1532` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1592` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1653` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1714` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1773` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1824` (`"token": "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `server/src/test/resources/oauth/contract-vectors.json:1876` (`"token": "eyJh***REDACTED***",`)

### Inventory Sample
- `ch.qos.logback:logback-classic` `1.6.8` (Maven, `server/build.gradle.kts`)
- `com.code-intelligence:jazzer-junit` `0.30.0` (Maven, `server/build.gradle.kts`)
- `com.fasterxml.jackson.core:jackson-databind` `2.23.0` (Maven, `server/trino/build.gradle.kts`)
- `com.fasterxml.jackson.datatype:jackson-datatype-jsr310` `2.23.0` (Maven, `server/build.gradle.kts`)
- `com.fasterxml.jackson.module:jackson-module-kotlin` `2.23.0` (Maven, `server/build.gradle.kts`)
- `com.networknt:json-schema-validator` `2.0.8` (Maven, `server/build.gradle.kts`)
- `com.zaxxer:HikariCP` `7.1.0` (Maven, `server/build.gradle.kts`)
- `com.zaxxer:HikariCP` `7.1.0` (Maven, `server/trino/build.gradle.kts`)
- `dev.hardwood:hardwood-core` `1.1.0.CR1` (Maven, `server/trino/build.gradle.kts`)
- `io.github.oshai:kotlin-logging-jvm` `8.0.7` (Maven, `server/build.gradle.kts`)
- `io.kotest:kotest-property` `6.2.7` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-client-content-negotiation` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-serialization-jackson` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-server-call-logging` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-server-compression` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-server-content-negotiation` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-server-core` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-server-core` `3.6.2` (Maven, `server/trino/build.gradle.kts`)
- `io.ktor:ktor-server-metrics-micrometer` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-server-netty` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-server-netty` `3.6.2` (Maven, `server/trino/build.gradle.kts`)
- `io.ktor:ktor-server-status-pages` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.ktor:ktor-server-test-host` `3.6.2` (Maven, `server/build.gradle.kts`)
- `io.micrometer:micrometer-registry-prometheus` `1.18.0` (Maven, `server/build.gradle.kts`)
- `io.trino:trino-jdbc` `484` (Maven, `server/trino/build.gradle.kts`)
- `net.logstash.logback:logstash-logback-encoder` `8.1` (Maven, `server/build.gradle.kts`)
- `org.apache.hadoop:hadoop-client-api` `3.5.0` (Maven, `server/build.gradle.kts`)
- `org.apache.hadoop:hadoop-client-runtime` `3.5.0` (Maven, `server/build.gradle.kts`)
- `org.apache.parquet:parquet-hadoop` `1.18.2` (Maven, `server/build.gradle.kts`)
- `org.assertj:assertj-core` `3.27.7` (Maven, `server/build.gradle.kts`)
- ... (+505 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_72565876_c40e_464e_8731_3d703036f574["72565876-c40e-464e-8731-3d703036f574"]:::atlasCategory
        mod_bench["bench"]:::atlasCategory
        mod_ci["ci"]:::atlasCategory
        mod_hedgerow["hedgerow"]:::atlasCategory
        mod_millrace["millrace"]:::atlasCategory
        mod_pyhoglake["pyhoglake"]:::atlasCategory
        mod_pyhoglake_variant_codec["pyhoglake-variant-codec"]:::atlasCategory
        mod_pyhoglake_variant_codec_fuzz["pyhoglake-variant-codec/fuzz"]:::atlasCategory
        mod_server["server"]:::atlasCategory
        mod_server_trino["server/trino"]:::atlasCategory
        mod_webui["webui"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_bench_Dockerfile["bench/Dockerfile"]:::atlasWorkflow
        art_ci_docker_compose_live_millrace_yml["ci/docker-compose.live-millrace.yml"]:::atlasWorkflow
        art_millrace_Dockerfile["millrace/Dockerfile"]:::atlasWorkflow
        art_server_Dockerfile["server/Dockerfile"]:::atlasWorkflow
        art_server_docker_compose_yml["server/docker-compose.yml"]:::atlasWorkflow
        art_webui_Dockerfile["webui/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_bench_image_yml_image["bench-image.yml#image"]:::atlasJob
        job_bench_image_yml_publish["bench-image.yml#publish"]:::atlasJob
        job_changeset_hygiene_yml_check["changeset-hygiene.yml#check"]:::atlasJob
        job_ci_python_yml_codec_version["ci-python.yml#codec-version"]:::atlasJob
        job_ci_python_yml_millrace["ci-python.yml#millrace"]:::atlasJob
        job_ecr_release_yml_publish["ecr-release.yml#publish"]:::atlasJob
        job_fuzz_yml_fuzz["fuzz.yml#fuzz"]:::atlasJob
        job_fuzz_yml_variant_codec["fuzz.yml#variant-codec"]:::atlasJob
        job_migration_chain_yml_migration_chain["migration-chain.yml#migration-chain"]:::atlasJob
        job_millrace_image_yml_image["millrace-image.yml#image"]:::atlasJob
        job_millrace_image_yml_publish["millrace-image.yml#publish"]:::atlasJob
        job_publish_pyhoglake_variant_codec_yml_github_release["publish-pyhoglake-variant-codec.yml#github-release"]:::atlasJob
        job_publish_pyhoglake_variant_codec_yml_publish["publish-pyhoglake-variant-codec.yml#publish"]:::atlasJob
        job_publish_pyhoglake_yml_codec["publish-pyhoglake.yml#codec"]:::atlasJob
        job_publish_pyhoglake_yml_github_release["publish-pyhoglake.yml#github-release"]:::atlasJob
        job_publish_pyhoglake_yml_publish["publish-pyhoglake.yml#publish"]:::atlasJob
        job_pyhoglake_checks_yml_build["pyhoglake-checks.yml#build"]:::atlasJob
        job_pyhoglake_checks_yml_lint["pyhoglake-checks.yml#lint"]:::atlasJob
        job_pyhoglake_checks_yml_pyarrow["pyhoglake-checks.yml#pyarrow"]:::atlasJob
        job_pyhoglake_checks_yml_test["pyhoglake-checks.yml#test"]:::atlasJob
        job_pyhoglake_checks_yml_variant_codec["pyhoglake-checks.yml#variant-codec"]:::atlasJob
        job_python_live_yml_live["python-live.yml#live"]:::atlasJob
        job_python_live_yml_live_millrace["python-live.yml#live-millrace"]:::atlasJob
        job_release_yml_dry_run["release.yml#dry-run"]:::atlasJob
        job_release_yml_tag_and_release["release.yml#tag-and-release"]:::atlasJob
        job_release_yml_tag_pyhoglake["release.yml#tag-pyhoglake"]:::atlasJob
        job_release_yml_version_bump["release.yml#version-bump"]:::atlasJob
        job_semgrep_yml_semgrep_general["semgrep.yml#semgrep-general"]:::atlasJob
        job_semgrep_yml_semgrep_jvm["semgrep.yml#semgrep-jvm"]:::atlasJob
        job_semgrep_yml_semgrep_python["semgrep.yml#semgrep-python"]:::atlasJob
        job_server_yml_deploy["server.yml#deploy"]:::atlasJob
        job_server_yml_hoglite_live["server.yml#hoglite-live"]:::atlasJob
        job_server_yml_image["server.yml#image"]:::atlasJob
        job_server_yml_server_integration["server.yml#server-integration"]:::atlasJob
        job_server_yml_server_unit_lint["server.yml#server-unit-lint"]:::atlasJob
        job_server_yml_trino_test["server.yml#trino-test"]:::atlasJob
        job_variant_codec_wheels_yml_manylinux["variant-codec-wheels.yml#manylinux"]:::atlasJob
        job_variant_codec_wheels_yml_others["variant-codec-wheels.yml#others"]:::atlasJob
        job_webui_yml_deploy["webui.yml#deploy"]:::atlasJob
        job_webui_yml_webui_test["webui.yml#webui-test"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_Release["Release"]:::atlasTarget
        env_pypi["pypi"]:::atlasTarget
        env_release_tags["release-tags"]:::atlasTarget
    end
    job_publish_pyhoglake_variant_codec_yml_publish -->|DEPLOYS_TO| env_pypi
    job_publish_pyhoglake_yml_publish -->|DEPLOYS_TO| env_pypi
    job_release_yml_tag_and_release -->|DEPLOYS_TO| env_release_tags
    job_release_yml_tag_pyhoglake -->|DEPLOYS_TO| env_release_tags
    job_release_yml_version_bump -->|DEPLOYS_TO| env_Release
    mod_72565876_c40e_464e_8731_3d703036f574 -->|BUILT_BY| job_bench_image_yml_image
    mod_72565876_c40e_464e_8731_3d703036f574 -->|BUILT_BY| job_millrace_image_yml_image
    mod_72565876_c40e_464e_8731_3d703036f574 -->|BUILT_BY| job_webui_yml_webui_test
    mod_72565876_c40e_464e_8731_3d703036f574 -->|DEPLOYED_BY| job_bench_image_yml_publish
    mod_72565876_c40e_464e_8731_3d703036f574 -->|DEPLOYED_BY| job_millrace_image_yml_publish
    mod_72565876_c40e_464e_8731_3d703036f574 -->|PACKAGED_BY| art_server_docker_compose_yml
    mod_bench -->|BUILT_BY| job_bench_image_yml_image
    mod_bench -->|BUILT_BY| job_semgrep_yml_semgrep_general
    mod_bench -->|BUILT_BY| job_semgrep_yml_semgrep_python
    mod_bench -->|DEPLOYED_BY| job_bench_image_yml_publish
    mod_bench -->|PACKAGED_BY| art_bench_Dockerfile
    mod_bench -->|PACKAGED_BY| art_millrace_Dockerfile
    mod_ci -->|BUILT_BY| job_bench_image_yml_image
    mod_ci -->|BUILT_BY| job_changeset_hygiene_yml_check
    mod_ci -->|BUILT_BY| job_ci_python_yml_codec_version
    mod_ci -->|BUILT_BY| job_fuzz_yml_fuzz
    mod_ci -->|BUILT_BY| job_millrace_image_yml_image
    mod_ci -->|BUILT_BY| job_publish_pyhoglake_yml_codec
    mod_ci -->|BUILT_BY| job_pyhoglake_checks_yml_lint
    mod_ci -->|BUILT_BY| job_pyhoglake_checks_yml_pyarrow
    mod_ci -->|BUILT_BY| job_python_live_yml_live
    mod_ci -->|BUILT_BY| job_python_live_yml_live_millrace
    mod_ci -->|BUILT_BY| job_release_yml_dry_run
    mod_ci -->|BUILT_BY| job_server_yml_hoglite_live
    mod_ci -->|BUILT_BY| job_server_yml_image
    mod_ci -->|BUILT_BY| job_server_yml_server_integration
    mod_ci -->|BUILT_BY| job_server_yml_server_unit_lint
    mod_ci -->|BUILT_BY| job_server_yml_trino_test
    mod_ci -->|BUILT_BY| job_variant_codec_wheels_yml_manylinux
    mod_ci -->|BUILT_BY| job_variant_codec_wheels_yml_others
    mod_ci -->|BUILT_BY| job_webui_yml_webui_test
    mod_ci -->|DEPLOYED_BY| job_millrace_image_yml_publish
    mod_ci -->|DEPLOYED_BY| job_release_yml_tag_and_release
    mod_ci -->|DEPLOYED_BY| job_release_yml_tag_pyhoglake
    mod_ci -->|DEPLOYED_BY| job_release_yml_version_bump
    mod_ci -->|PACKAGED_BY| art_bench_Dockerfile
    mod_ci -->|PACKAGED_BY| art_ci_docker_compose_live_millrace_yml
    mod_ci -->|PACKAGED_BY| art_millrace_Dockerfile
    mod_ci -->|PACKAGED_BY| art_server_Dockerfile
    mod_ci -->|PACKAGED_BY| art_server_docker_compose_yml
    mod_ci -->|PACKAGED_BY| art_webui_Dockerfile
    mod_hedgerow -->|BUILT_BY| job_semgrep_yml_semgrep_general
    mod_hedgerow -->|BUILT_BY| job_semgrep_yml_semgrep_python
    mod_hedgerow -->|PACKAGED_BY| art_bench_Dockerfile
    mod_hedgerow -->|PACKAGED_BY| art_millrace_Dockerfile
    mod_millrace -->|BUILT_BY| job_ci_python_yml_millrace
    mod_millrace -->|BUILT_BY| job_millrace_image_yml_image
    mod_millrace -->|BUILT_BY| job_python_live_yml_live_millrace
    mod_millrace -->|DEPLOYED_BY| job_millrace_image_yml_publish
    mod_millrace -->|PACKAGED_BY| art_bench_Dockerfile
    mod_millrace -->|PACKAGED_BY| art_ci_docker_compose_live_millrace_yml
    mod_millrace -->|PACKAGED_BY| art_millrace_Dockerfile
    mod_pyhoglake -->|BUILT_BY| job_bench_image_yml_image
    mod_pyhoglake -->|BUILT_BY| job_ci_python_yml_codec_version
    mod_pyhoglake -->|BUILT_BY| job_millrace_image_yml_image
    mod_pyhoglake -->|BUILT_BY| job_publish_pyhoglake_yml_codec
    mod_pyhoglake -->|BUILT_BY| job_pyhoglake_checks_yml_build
    mod_pyhoglake -->|BUILT_BY| job_pyhoglake_checks_yml_lint
    mod_pyhoglake -->|BUILT_BY| job_pyhoglake_checks_yml_pyarrow
    mod_pyhoglake -->|BUILT_BY| job_pyhoglake_checks_yml_test
    mod_pyhoglake -->|BUILT_BY| job_pyhoglake_checks_yml_variant_codec
    mod_pyhoglake -->|BUILT_BY| job_release_yml_dry_run
    mod_pyhoglake -->|BUILT_BY| job_semgrep_yml_semgrep_general
    mod_pyhoglake -->|BUILT_BY| job_semgrep_yml_semgrep_python
    mod_pyhoglake -->|BUILT_BY| job_variant_codec_wheels_yml_manylinux
    mod_pyhoglake -->|BUILT_BY| job_variant_codec_wheels_yml_others
    mod_pyhoglake -->|DEPLOYED_BY| job_publish_pyhoglake_variant_codec_yml_github_release
    mod_pyhoglake -->|DEPLOYED_BY| job_publish_pyhoglake_yml_github_release
    mod_pyhoglake -->|DEPLOYED_BY| job_release_yml_tag_and_release
    mod_pyhoglake -->|DEPLOYED_BY| job_release_yml_tag_pyhoglake
    mod_pyhoglake -->|DEPLOYED_BY| job_release_yml_version_bump
    mod_pyhoglake -->|PACKAGED_BY| art_bench_Dockerfile
    mod_pyhoglake -->|PACKAGED_BY| art_millrace_Dockerfile
    mod_pyhoglake_variant_codec -->|BUILT_BY| job_ci_python_yml_codec_version
    mod_pyhoglake_variant_codec -->|BUILT_BY| job_publish_pyhoglake_yml_codec
    mod_pyhoglake_variant_codec -->|BUILT_BY| job_pyhoglake_checks_yml_variant_codec
    mod_pyhoglake_variant_codec -->|BUILT_BY| job_release_yml_dry_run
    mod_pyhoglake_variant_codec -->|BUILT_BY| job_variant_codec_wheels_yml_manylinux
    mod_pyhoglake_variant_codec -->|BUILT_BY| job_variant_codec_wheels_yml_others
    mod_pyhoglake_variant_codec -->|DEPLOYED_BY| job_publish_pyhoglake_variant_codec_yml_github_release
    mod_pyhoglake_variant_codec -->|DEPLOYED_BY| job_release_yml_tag_and_release
    mod_pyhoglake_variant_codec -->|DEPLOYED_BY| job_release_yml_tag_pyhoglake
    mod_pyhoglake_variant_codec -->|DEPLOYED_BY| job_release_yml_version_bump
    mod_pyhoglake_variant_codec -->|PACKAGED_BY| art_bench_Dockerfile
    mod_pyhoglake_variant_codec -->|PACKAGED_BY| art_millrace_Dockerfile
    mod_pyhoglake_variant_codec_fuzz -->|BUILT_BY| job_fuzz_yml_variant_codec
    mod_server -->|BUILT_BY| job_fuzz_yml_fuzz
    mod_server -->|BUILT_BY| job_migration_chain_yml_migration_chain
    mod_server -->|BUILT_BY| job_python_live_yml_live
    mod_server -->|BUILT_BY| job_python_live_yml_live_millrace
    mod_server -->|BUILT_BY| job_release_yml_dry_run
    mod_server -->|BUILT_BY| job_semgrep_yml_semgrep_general
    mod_server -->|BUILT_BY| job_semgrep_yml_semgrep_jvm
    mod_server -->|BUILT_BY| job_server_yml_hoglite_live
    mod_server -->|BUILT_BY| job_server_yml_image
    mod_server -->|BUILT_BY| job_server_yml_server_integration
    mod_server -->|BUILT_BY| job_server_yml_server_unit_lint
    mod_server -->|BUILT_BY| job_server_yml_trino_test
    mod_server -->|BUILT_BY| job_webui_yml_webui_test
    mod_server -->|DEPLOYED_BY| job_ecr_release_yml_publish
    mod_server -->|DEPLOYED_BY| job_server_yml_deploy
    mod_server -->|PACKAGED_BY| art_bench_Dockerfile
    mod_server -->|PACKAGED_BY| art_ci_docker_compose_live_millrace_yml
    mod_server -->|PACKAGED_BY| art_millrace_Dockerfile
    mod_server -->|PACKAGED_BY| art_server_Dockerfile
    mod_server -->|PACKAGED_BY| art_server_docker_compose_yml
    mod_server -->|PACKAGED_BY| art_webui_Dockerfile
    mod_server_trino -->|PACKAGED_BY| art_server_Dockerfile
    mod_webui -->|BUILT_BY| job_webui_yml_webui_test
    mod_webui -->|DEPLOYED_BY| job_ecr_release_yml_publish
    mod_webui -->|DEPLOYED_BY| job_webui_yml_deploy
    mod_webui -->|PACKAGED_BY| art_bench_Dockerfile
    mod_webui -->|PACKAGED_BY| art_server_Dockerfile
    mod_webui -->|PACKAGED_BY| art_server_docker_compose_yml
    mod_webui -->|PACKAGED_BY| art_webui_Dockerfile
    art_bench_Dockerfile -->|BUILT_BY| job_bench_image_yml_image
    art_bench_Dockerfile -->|BUILT_BY| job_bench_image_yml_publish
    art_bench_Dockerfile -->|BUILT_BY| job_semgrep_yml_semgrep_general
    art_bench_Dockerfile -->|BUILT_BY| job_semgrep_yml_semgrep_python
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_changeset_hygiene_yml_check
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_ci_python_yml_codec_version
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_millrace_image_yml_image
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_publish_pyhoglake_yml_codec
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_python_live_yml_live
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_python_live_yml_live_millrace
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_release_yml_dry_run
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_server_yml_hoglite_live
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_variant_codec_wheels_yml_manylinux
    art_ci_docker_compose_live_millrace_yml -->|BUILT_BY| job_variant_codec_wheels_yml_others
    art_ci_docker_compose_live_millrace_yml -->|DEPLOYED_BY| job_release_yml_tag_and_release
    art_ci_docker_compose_live_millrace_yml -->|DEPLOYED_BY| job_release_yml_tag_pyhoglake
    art_ci_docker_compose_live_millrace_yml -->|DEPLOYED_BY| job_release_yml_version_bump
    art_millrace_Dockerfile -->|BUILT_BY| job_millrace_image_yml_image
    art_millrace_Dockerfile -->|BUILT_BY| job_millrace_image_yml_publish
    art_server_Dockerfile -->|BUILT_BY| job_ecr_release_yml_publish
    art_server_Dockerfile -->|BUILT_BY| job_fuzz_yml_fuzz
    art_server_Dockerfile -->|BUILT_BY| job_migration_chain_yml_migration_chain
    art_server_Dockerfile -->|BUILT_BY| job_release_yml_dry_run
    art_server_Dockerfile -->|BUILT_BY| job_semgrep_yml_semgrep_general
    art_server_Dockerfile -->|BUILT_BY| job_semgrep_yml_semgrep_jvm
    art_server_Dockerfile -->|BUILT_BY| job_server_yml_deploy
    art_server_Dockerfile -->|BUILT_BY| job_server_yml_hoglite_live
    art_server_Dockerfile -->|BUILT_BY| job_server_yml_image
    art_server_Dockerfile -->|BUILT_BY| job_server_yml_server_integration
    art_server_Dockerfile -->|BUILT_BY| job_server_yml_server_unit_lint
    art_server_Dockerfile -->|BUILT_BY| job_server_yml_trino_test
    art_server_docker_compose_yml -->|BUILT_BY| job_fuzz_yml_fuzz
    art_server_docker_compose_yml -->|BUILT_BY| job_migration_chain_yml_migration_chain
    art_server_docker_compose_yml -->|BUILT_BY| job_release_yml_dry_run
    art_server_docker_compose_yml -->|BUILT_BY| job_semgrep_yml_semgrep_general
    art_server_docker_compose_yml -->|BUILT_BY| job_semgrep_yml_semgrep_jvm
    art_server_docker_compose_yml -->|BUILT_BY| job_server_yml_hoglite_live
    art_server_docker_compose_yml -->|BUILT_BY| job_server_yml_server_integration
    art_server_docker_compose_yml -->|BUILT_BY| job_server_yml_server_unit_lint
    art_server_docker_compose_yml -->|BUILT_BY| job_server_yml_trino_test
    art_webui_Dockerfile -->|BUILT_BY| job_ecr_release_yml_publish
    art_webui_Dockerfile -->|BUILT_BY| job_webui_yml_deploy
    art_webui_Dockerfile -->|BUILT_BY| job_webui_yml_webui_test
```

- `publish-pyhoglake-variant-codec.yml#publish` (ci_job) --[DEPLOYS_TO]--> `pypi` (environment)
- `publish-pyhoglake.yml#publish` (ci_job) --[DEPLOYS_TO]--> `pypi` (environment)
- `release.yml#tag-and-release` (ci_job) --[DEPLOYS_TO]--> `release-tags` (environment)
- `release.yml#tag-pyhoglake` (ci_job) --[DEPLOYS_TO]--> `release-tags` (environment)
- `release.yml#version-bump` (ci_job) --[DEPLOYS_TO]--> `Release` (environment)
- `72565876-c40e-464e-8731-3d703036f574` (code_module) --[BUILT_BY]--> `bench-image.yml#image` (ci_job)
- `72565876-c40e-464e-8731-3d703036f574` (code_module) --[BUILT_BY]--> `millrace-image.yml#image` (ci_job)
- `72565876-c40e-464e-8731-3d703036f574` (code_module) --[BUILT_BY]--> `webui.yml#webui-test` (ci_job)
- `72565876-c40e-464e-8731-3d703036f574` (code_module) --[DEPLOYED_BY]--> `bench-image.yml#publish` (ci_job)
- `72565876-c40e-464e-8731-3d703036f574` (code_module) --[DEPLOYED_BY]--> `millrace-image.yml#publish` (ci_job)
- `72565876-c40e-464e-8731-3d703036f574` (code_module) --[PACKAGED_BY]--> `server/docker-compose.yml` (container)
- `bench` (code_module) --[BUILT_BY]--> `bench-image.yml#image` (ci_job)
- `bench` (code_module) --[BUILT_BY]--> `semgrep.yml#semgrep-general` (ci_job)
- `bench` (code_module) --[BUILT_BY]--> `semgrep.yml#semgrep-python` (ci_job)
- `bench` (code_module) --[DEPLOYED_BY]--> `bench-image.yml#publish` (ci_job)
- `bench` (code_module) --[PACKAGED_BY]--> `bench/Dockerfile` (container)
- `bench` (code_module) --[PACKAGED_BY]--> `millrace/Dockerfile` (container)
- `ci` (code_module) --[BUILT_BY]--> `bench-image.yml#image` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `changeset-hygiene.yml#check` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `ci-python.yml#codec-version` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `fuzz.yml#fuzz` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `millrace-image.yml#image` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `publish-pyhoglake.yml#codec` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `pyhoglake-checks.yml#lint` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `pyhoglake-checks.yml#pyarrow` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `python-live.yml#live` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `python-live.yml#live-millrace` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `release.yml#dry-run` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `server.yml#hoglite-live` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `server.yml#image` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `server.yml#server-integration` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `server.yml#server-unit-lint` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `server.yml#trino-test` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `variant-codec-wheels.yml#manylinux` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `variant-codec-wheels.yml#others` (ci_job)
- `ci` (code_module) --[BUILT_BY]--> `webui.yml#webui-test` (ci_job)
- `ci` (code_module) --[DEPLOYED_BY]--> `millrace-image.yml#publish` (ci_job)
- `ci` (code_module) --[DEPLOYED_BY]--> `release.yml#tag-and-release` (ci_job)
- `ci` (code_module) --[DEPLOYED_BY]--> `release.yml#tag-pyhoglake` (ci_job)
- `ci` (code_module) --[DEPLOYED_BY]--> `release.yml#version-bump` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — PostHog/hoglake
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["PostHog/hoglake (19 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (12 workflows · 40 jobs)"]
    direction TB
    subgraph sg_wf_0_Bench_image["Bench image (3 jobs)"]
      direction TB
      wf_0_Bench_image(["Trigger: Bench image"]):::atlasWorkflow
      job_0_python_live["python-live"]:::atlasJob
      job_0_image["image"]:::atlasJob
      job_0_publish["publish"]:::atlasJob
      wf_0_Bench_image --> job_0_python_live
      wf_0_Bench_image --> job_0_image
      job_0_image --> job_0_publish
      job_0_python_live --> job_0_publish
    end
    pipeline_root --> wf_0_Bench_image
    subgraph sg_wf_2_CI_python["CI python (7 jobs)"]
      direction TB
      wf_2_CI_python(["Trigger: CI python"]):::atlasWorkflow
      job_2_changes["changes"]:::atlasJob
      job_2_python_checks["python-checks"]:::atlasJob
      job_2_pyhoglake["pyhoglake"]:::atlasJob
      wf_2_CI_python --> job_2_changes
      job_2_changes --> job_2_python_checks
      job_2_pyhoglake --> job_2_python_checks
      job_2_changes --> job_2_pyhoglake
    end
    pipeline_root --> wf_2_CI_python
    subgraph sg_wf_10_pyhoglake_checks["pyhoglake checks (6 jobs)"]
      direction TB
      wf_10_pyhoglake_checks(["Trigger: pyhoglake checks"]):::atlasWorkflow
      job_10_python_live["python-live"]:::atlasJob
      job_10_lint["lint"]:::atlasJob
      job_10_test["test"]:::atlasJob
      wf_10_pyhoglake_checks --> job_10_python_live
      wf_10_pyhoglake_checks --> job_10_lint
      wf_10_pyhoglake_checks --> job_10_test
    end
    pipeline_root --> wf_10_pyhoglake_checks
    subgraph sg_wf_15_Server["Server (9 jobs)"]
      direction TB
      wf_15_Server(["Trigger: Server"]):::atlasWorkflow
      job_15_changes["changes"]:::atlasJob
      job_15_python_live["python-live"]:::atlasJob
      job_15_server_checks["server-checks"]:::atlasJob
      wf_15_Server --> job_15_changes
      job_15_changes --> job_15_python_live
      job_15_changes --> job_15_server_checks
      job_15_python_live --> job_15_server_checks
    end
    pipeline_root --> wf_15_Server
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (5 workflows · 19 jobs)"]
    direction TB
    subgraph sg_wf_4_ECR_release["ECR release (2 jobs)"]
      direction TB
      wf_4_ECR_release(["Trigger: ECR release"]):::atlasWorkflow
      job_4_gate["gate"]:::atlasJob
      job_4_publish["publish"]:::atlasJob
      wf_4_ECR_release --> job_4_gate
      job_4_gate --> job_4_publish
    end
    pipeline_root --> wf_4_ECR_release
    subgraph sg_wf_8_Publish_pyhoglake_variant_codec["Publish pyhoglake-variant-codec (3 jobs)"]
      direction TB
      wf_8_Publish_pyhoglake_variant_codec(["Trigger: Publish pyhoglake-variant-codec"]):::atlasWorkflow
      job_8_wheels["wheels"]:::atlasJob
      job_8_publish["publish"]:::atlasJob
      wf_8_Publish_pyhoglake_variant_codec --> job_8_wheels
      job_8_wheels --> job_8_publish
    end
    pipeline_root --> wf_8_Publish_pyhoglake_variant_codec
    wf_9_Publish_pyhoglake["Publish pyhoglake (4 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_9_Publish_pyhoglake
    wf_13_Release["Release (9 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_13_Release
  end
  subgraph sg_grp_2_Automation___Other["Automation & Other (1 workflows · 2 jobs)"]
    direction TB
    wf_17_Variant_codec_wheels["Variant codec wheels (2 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_17_Variant_codec_wheels
  end
  subgraph sg_grp_3_Scheduled___Manual["Scheduled & Manual (1 workflows · 3 jobs)"]
    direction TB
    wf_5_Fuzz_nightly["Fuzz nightly (3 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_5_Fuzz_nightly
  end
  wf_more["+9 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
