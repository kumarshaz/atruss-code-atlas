---
title: Architecture — supabase/supabase-csharp
description: Arc42 and Pipeline report for supabase/supabase-csharp
---

# Repository Architecture Analysis: supabase/supabase-csharp

## Metadata
- **SHA**: `865c603236acbbe2a5bc2b9d82296ad7e47255fc`
- **Primary Ecosystem**: .NET

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.29
- **avg_cyclomatic_complexity**: 1.29
- **component_count**: 108
- **dead_code_count**: 250
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 91.09
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 1514
- **fitness_passed**: False
- **fitness_violation_count**: 7
- **framework**: ASP.NET Core
- **import_edges**: 100 entry(ies)
- **loc**: 128698
- **max_cognitive_complexity**: 37
- **max_cyclomatic_complexity**: 42
- **sloc**: 91777

# Architecture: supabase/supabase-csharp

## Context
- **Repository**: `supabase/supabase-csharp`
- **SHA**: `865c603236acbbe2a5bc2b9d82296ad7e47255fc`
- **Ecosystem**: .NET
- **Framework**: ASP.NET Core

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — supabase/supabase-csharp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["supabase/supabase-csharp (108 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (66)"]
      direction TB
      dir_0_packages["packages (66)"]:::atlasCategory
      sub_0_0_extensions["extensions (17)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_extensions
      sub_0_1_Gotrue["Gotrue (12)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_Gotrue
      sub_0_2_Storage["Storage (10)"]:::atlasWorkflow
      dir_0_packages --> sub_0_2_Storage
      sub_0_more["+8 more submodules (27)"]:::atlasMore
      dir_0_packages --> sub_0_more
    end
    repo_root --> dir_0_packages
    subgraph sg_dir_1_scripts["scripts (42)"]
      direction TB
      dir_1_scripts["scripts (42)"]:::atlasCategory
      sub_1_0_quality_gate["quality-gate (41)"]:::atlasWorkflow
      dir_1_scripts --> sub_1_0_quality_gate
      sub_1_1_package_smoke_test["package-smoke-test (1)"]:::atlasWorkflow
      dir_1_scripts --> sub_1_1_package_smoke_test
    end
    repo_root --> dir_1_scripts
    sub_0_2_Storage -.->|"3 deps"| sub_0_more
    sub_0_0_extensions -.->|"2 deps"| sub_0_more
    sub_0_1_Gotrue -.->|"2 deps"| sub_0_more
    sub_0_more -.->|"2 deps"| sub_0_2_Storage
    sub_0_more -.->|"1 dep"| sub_0_1_Gotrue
    linkStyle 11 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details

Showing top 60 representative components out of 108 across 2 module group(s):

- **Module `packages`** (66 components — SERVICE: 30, MODULE: 23, API_ROUTE: 12)
- **Module `scripts`** (42 components — MODULE: 42)

- **Supabase** (`packages/Supabase/Supabase/Supabase.csproj`): MODULE (deps: Core, Functions, Gotrue, Postgrest, Realtime, Storage)
- **AspNetCore.Authentication.Tests** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication.Tests/AspNetCore.Authentication.Tests.csproj`): MODULE (deps: AspNetCore.Authentication, Supabase.TestSupport)
- **Core.Tests** (`packages/Core/Core.Tests/Core.Tests.csproj`): MODULE (deps: Core, Supabase.TestSupport)
- **Functions.Tests** (`packages/Functions/Functions.Tests/Functions.Tests.csproj`): MODULE (deps: Functions, Supabase.TestSupport)
- **Gotrue.Tests** (`packages/Gotrue/Gotrue.Tests/Gotrue.Tests.csproj`): MODULE (deps: Gotrue, Supabase.TestSupport)
- **Postgrest.Tests** (`packages/Postgrest/Postgrest.Tests/Postgrest.Tests.csproj`): MODULE (deps: Postgrest, Supabase.TestSupport)
- **Realtime** (`packages/Realtime/Realtime/Realtime.csproj`): MODULE (deps: Core, Postgrest)
- **Realtime.Tests** (`packages/Realtime/Realtime.Tests/Realtime.Tests.csproj`): MODULE (deps: Realtime, Supabase.TestSupport)
- **Sample.Tests** (`scripts/quality-gate/fixtures/format-shared-project-violation/base/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample, Shared)
- **Sample.Tests** (`scripts/quality-gate/fixtures/format-shared-project/base/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample, Shared)
- **Storage.Tests** (`packages/Storage/Storage.Tests/Storage.Tests.csproj`): MODULE (deps: Storage, Supabase.TestSupport)
- **Supabase.Tests** (`packages/Supabase/Supabase.Tests/Supabase.Tests.csproj`): MODULE (deps: Supabase, Supabase.TestSupport)
- **Typegen.Tests** (`packages/Typegen/Typegen.Tests/Typegen.Tests.csproj`): MODULE (deps: Supabase.TestSupport, Typegen)
- **App** (`scripts/quality-gate/fixtures/smoke-test-sibling-package/base/packages/App/App/App.csproj`): MODULE (deps: Dep)
- **App.Tests** (`scripts/quality-gate/fixtures/format-outside-scope-ignored/base/packages/App/App.Tests/App.Tests.csproj`): MODULE (deps: App)
- **App.Tests** (`scripts/quality-gate/fixtures/smoke-test-sibling-package/base/packages/App/App.Tests/App.Tests.csproj`): MODULE (deps: App)
- **App.Tests** (`scripts/quality-gate/fixtures/smoke-test-unreferenced-sibling/base/packages/App/App.Tests/App.Tests.csproj`): MODULE (deps: App)
- **AspNetCore.Authentication** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication/AspNetCore.Authentication.csproj`): MODULE (deps: DependencyInjection)
- **CapabilityMatrix.Tests** (`packages/CapabilityMatrix/CapabilityMatrix.Tests/CapabilityMatrix.Tests.csproj`): MODULE (deps: CapabilityMatrix)
- **DependencyInjection** (`packages/extensions/DependencyInjection/DependencyInjection/DependencyInjection.csproj`): MODULE (deps: Supabase)
- **DependencyInjection.Tests** (`packages/extensions/DependencyInjection/DependencyInjection.Tests/DependencyInjection.Tests.csproj`): MODULE (deps: DependencyInjection)
- **FailingChunkHandler** (`packages/Storage/Storage.Tests/FileBuckets/ResumableUpload/ResumableUploadLifecycleContractTests.cs`): SERVICE (deps: InFlightCountingHandler)
- **Functions** (`packages/Functions/Functions/Functions.csproj`): MODULE (deps: Core)
- **GatedHandler** (`packages/Gotrue/Gotrue.Tests/TokenRefresh/SessionRestoreContractTests.cs`): SERVICE (deps: UnreachableHandler)
- **Gotrue** (`packages/Gotrue/Gotrue/Gotrue.csproj`): MODULE (deps: Core)
- **InFlightCountingHandler** (`packages/Storage/Storage.Tests/FileBuckets/ResumableUpload/ResumableUploadLifecycleContractTests.cs`): SERVICE (deps: FailingChunkHandler)
- **Postgrest** (`packages/Postgrest/Postgrest/Postgrest.csproj`): MODULE (deps: Core)
- **Sample.Tests** (`scripts/quality-gate/fixtures/_base/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample)
- **Sample.Tests** (`scripts/quality-gate/fixtures/build-package-downgrade/overlay/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample)
- **Sample.Tests** (`scripts/quality-gate/fixtures/fixtures-tree-ignored/overlay/scripts/quality-gate/fixtures/decoy/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample)
- **Sample.Tests** (`scripts/quality-gate/fixtures/frameworks-green/base/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample)
- **Sample.Tests** (`scripts/quality-gate/fixtures/frameworks-net8-red/base/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample)
- **Sample.Tests** (`scripts/quality-gate/fixtures/frameworks-test-warning/base/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample)
- **Sample.Tests** (`scripts/quality-gate/fixtures/vuln-test-only/overlay/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample)
- **SlowHandler** (`packages/Core/Core.Tests/Http/RetryExecutorLoggingTests.cs`): SERVICE (deps: StubHandler)
- **Storage** (`packages/Storage/Storage/Storage.csproj`): MODULE (deps: Core)
- **StubHandler** (`packages/Core/Core.Tests/Http/RetryExecutorLoggingTests.cs`): SERVICE (deps: SlowHandler)
- **SynchronousLogoutHandler** (`packages/Gotrue/Gotrue.Tests/Authentication/SignOutLocalSessionTests.cs`): SERVICE (deps: UnreachableHandler)
- **UnreachableHandler** (`packages/Gotrue/Gotrue.Tests/Authentication/SignOutLocalSessionTests.cs`): SERVICE (deps: SynchronousLogoutHandler)
- **UnreachableHandler** (`packages/Gotrue/Gotrue.Tests/TokenRefresh/SessionRestoreContractTests.cs`): SERVICE (deps: GatedHandler)
- **AnswerBeforeReadingTheBodyHandler** (`packages/Storage/Storage.Tests/FileBuckets/ProgressReporting/UploadTransferProgressContractTests.cs`): SERVICE
- **App** (`scripts/quality-gate/fixtures/format-outside-scope-ignored/base/packages/App/App/App.csproj`): MODULE
- **App** (`scripts/quality-gate/fixtures/smoke-test-unreferenced-sibling/base/packages/App/App/App.csproj`): MODULE
- **CapabilityMatrix** (`packages/CapabilityMatrix/CapabilityMatrix/CapabilityMatrix.csproj`): MODULE
- **CapturingHandler** (`packages/Core/Core.Tests/Http/TraceContextTests.cs`): SERVICE
- **Core** (`packages/Core/Core/Core.csproj`): MODULE
- **CountingHandler** (`packages/extensions/DependencyInjection/DependencyInjection.Tests/SupabaseServiceCollectionExtensionsTests.cs`): SERVICE
- **DELETE_account** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication/SupabasePolicies.cs`): API_ROUTE
- **DefaultSupabaseSessionHandler** (`packages/Supabase/Supabase/DefaultSupabaseSessionHandler.cs`): SERVICE
- **DeferredHandler** (`packages/Gotrue/Gotrue.Tests/Sessions/PoolFreeHostTests.cs`): SERVICE
- **Dep** (`scripts/quality-gate/fixtures/smoke-test-sibling-package/base/packages/Dep/Dep/Dep.csproj`): MODULE
- **FailingFirstChunkHandler** (`packages/Storage/Storage.Tests/FileBuckets/ResumableUpload/ResumableUploadRetryContractTests.cs`): SERVICE
- **GET_as-user_{call}** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication.Tests/Support/TestApi.cs`): API_ROUTE
- **GET_claims** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication.Tests/Support/TestApi.cs`): API_ROUTE
- **GET_me** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication/SupabaseAuthenticationBuilderExtensions.cs`): API_ROUTE
- **GET_mfa** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication.Tests/Support/TestApi.cs`): API_ROUTE
- **GET_non-anonymous** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication.Tests/Support/TestApi.cs`): API_ROUTE
- **GET_orders** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication/SupabaseClaimsPrincipalExtensions.cs`): API_ROUTE
- **GET_todos** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication/IUserSupabaseClient.cs`): API_ROUTE
- **GET_todos** (`packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication/SupabaseUserClientServiceCollectionExtensions.cs`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (31.84/100)
- **Technical Debt Score**: 68.16
- **Estimated Remediation Effort**: 218.26h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=1.29, max_cc=42, duplication=91.09%, dead_code=250 |
| Dependency Health | `B` | 80.28 | 0.15 | dependencies=212, outdated=0, vulnerable=20, has_lockfile=False |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=0.29, max_cognitive=37, fitness_violations=7, oversized_files=8 |
| Pipeline Health | `F` | 22.00 | 0.15 | workflows=5, operational_antipatterns=20, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=45, secrets=10, pipeline_security_findings=12 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (FailingChunkHandler -> InFlightCountingHandler -> FailingChunkHandler)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (GatedHandler -> UnreachableHandler -> GatedHandler)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (SlowHandler -> StubHandler -> SlowHandler)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (SynchronousLogoutHandler -> UnreachableHandler -> SynchronousLogoutHandler)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (91.09) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (37.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (42.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 212 | **Vulnerabilities**: 45 | **Secrets**: 10

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-59j7-ghrg-fj52`** `System.IdentityModel.Tokens.Jwt` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-59j7-ghrg-fj52`** `System.IdentityModel.Tokens.Jwt` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5crp-9r3c-p9vr`** `Newtonsoft.Json` `12.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5crp-9r3c-p9vr`** `Newtonsoft.Json` `12.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5crp-9r3c-p9vr`** `Newtonsoft.Json` `12.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5crp-9r3c-p9vr`** `Newtonsoft.Json` `12.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5crp-9r3c-p9vr`** `Newtonsoft.Json` `12.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5crp-9r3c-p9vr`** `Newtonsoft.Json` `12.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8g4q-xg66-9fp4`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8g4q-xg66-9fp4`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8g4q-xg66-9fp4`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8g4q-xg66-9fp4`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8g4q-xg66-9fp4`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8g4q-xg66-9fp4`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8xfc-gm6g-vgpv`** `BouncyCastle.Cryptography` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cpw3-h88j-9f6x`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cpw3-h88j-9f6x`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cpw3-h88j-9f6x`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cpw3-h88j-9f6x`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cpw3-h88j-9f6x`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cpw3-h88j-9f6x`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hh2w-p6rv-4g7w`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hh2w-p6rv-4g7w`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hh2w-p6rv-4g7w`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hh2w-p6rv-4g7w`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hh2w-p6rv-4g7w`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hh2w-p6rv-4g7w`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jhxf-6qff-p2jg`** `Microsoft.Bcl.Cryptography` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jhxf-6qff-p2jg`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jhxf-6qff-p2jg`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jhxf-6qff-p2jg`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jhxf-6qff-p2jg`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jhxf-6qff-p2jg`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-jhxf-6qff-p2jg`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-m44j-cfrm-g8qc`** `BouncyCastle.Cryptography` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mr7c-36pq-2g89`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mr7c-36pq-2g89`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mr7c-36pq-2g89`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mr7c-36pq-2g89`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mr7c-36pq-2g89`** `System.Text.Json` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Postgrest/Postgrest.Tests/Support/LocalStack.cs:17` (`internal const string AnonKey = "eyJh***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Realtime/Realtime.Tests/Helpers.cs:10` (`public const string ApiKeyAnon = "sb_p***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Realtime/Realtime.Tests/Helpers.cs:11` (`public const string ApiKey = "sb_s***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/AuthFlowType/PkceAuthClientTests.cs:19` (`private const string PublishableKey = "sb_p***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/CustomHttpClient/SharedHttpClientStackTests.cs:20` (`private const string ServiceKey = "sb_s***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/PrivateChannel/SupabaseAuthPrivateChannelTests.cs:19` (`private const string PublishableKey = "sb_p***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/QueryTableByName/NamedTableChangesTests.cs:20` (`private const string ServiceKey = "sb_s***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/SupabaseClientDatabaseTests.cs:23` (`private const string ServiceKey = "sb_s***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/TableChanges/TableChangesTests.cs:21` (`private const string ServiceKey = "sb_s***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/ThirdPartyAuth/ThirdPartyAuthTests.cs:28` (`private const string PublishableKey = "sb_p***REDACTED***";`)

### Inventory Sample
- `BirdMessenger` `*` (NuGet, `packages/Storage/Storage/Storage.csproj`)
- `BouncyCastle.Cryptography` `*` (NuGet, `packages/Gotrue/Gotrue.Tests/Gotrue.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/CapabilityMatrix/CapabilityMatrix.Tests/CapabilityMatrix.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/Core/Core.Tests/Core.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/Functions/Functions.Tests/Functions.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/Gotrue/Gotrue.Tests/Gotrue.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/Postgrest/Postgrest.Tests/Postgrest.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/Realtime/Realtime.Tests/Realtime.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/Storage/Storage.Tests/Storage.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/Supabase/Supabase.Tests/Supabase.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/Typegen/Typegen.Tests/Typegen.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication.Tests/AspNetCore.Authentication.Tests.csproj`)
- `FluentAssertions` `*` (NuGet, `packages/extensions/DependencyInjection/DependencyInjection.Tests/DependencyInjection.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/CapabilityMatrix/CapabilityMatrix.Tests/CapabilityMatrix.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Core/Core.Tests/Core.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Functions/Functions.Tests/Functions.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Gotrue/Gotrue.Tests/Gotrue.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Postgrest/Postgrest.Tests/Postgrest.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Realtime/Realtime.Tests/Realtime.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Storage/Storage.Tests/Storage.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Supabase/Supabase.Tests/Supabase.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Typegen/Typegen.Tests/Typegen.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/extensions/AspNetCore.Authentication/AspNetCore.Authentication.Tests/AspNetCore.Authentication.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/extensions/DependencyInjection/DependencyInjection.Tests/DependencyInjection.Tests.csproj`)
- `MSTest.TestAdapter` `4.3.3` (NuGet, `scripts/quality-gate/fixtures/_base/Sample.Tests/Sample.Tests.csproj`)
- `MSTest.TestAdapter` `4.3.3` (NuGet, `scripts/quality-gate/fixtures/build-package-downgrade/overlay/Sample.Tests/Sample.Tests.csproj`)
- `MSTest.TestAdapter` `4.3.3` (NuGet, `scripts/quality-gate/fixtures/fixtures-tree-ignored/overlay/scripts/quality-gate/fixtures/decoy/Sample.Tests/Sample.Tests.csproj`)
- `MSTest.TestAdapter` `4.3.3` (NuGet, `scripts/quality-gate/fixtures/format-outside-scope-ignored/base/packages/App/App.Tests/App.Tests.csproj`)
- `MSTest.TestAdapter` `4.3.3` (NuGet, `scripts/quality-gate/fixtures/format-shared-project-violation/base/Sample.Tests/Sample.Tests.csproj`)
- `MSTest.TestAdapter` `4.3.3` (NuGet, `scripts/quality-gate/fixtures/format-shared-project/base/Sample.Tests/Sample.Tests.csproj`)
- ... (+182 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_packages_CapabilityMatrix_CapabilityMatrix["packages/CapabilityMatrix/CapabilityMatrix"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_and_test_yml_capability_matrix["build-and-test.yml#capability-matrix"]:::atlasJob
        job_capability_matrix_sync_yml_sync["capability-matrix-sync.yml#sync"]:::atlasJob
    end
    mod_packages_CapabilityMatrix_CapabilityMatrix -->|BUILT_BY| job_build_and_test_yml_capability_matrix
    mod_packages_CapabilityMatrix_CapabilityMatrix -->|BUILT_BY| job_capability_matrix_sync_yml_sync
```

- `packages/CapabilityMatrix/CapabilityMatrix` (code_module) --[BUILT_BY]--> `build-and-test.yml#capability-matrix` (ci_job)
- `packages/CapabilityMatrix/CapabilityMatrix` (code_module) --[BUILT_BY]--> `capability-matrix-sync.yml#sync` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — supabase/supabase-csharp
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["supabase/supabase-csharp (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (3 workflows · 13 jobs)"]
    direction TB
    subgraph sg_wf_0_Build_and_Test["Build and Test (9 jobs)"]
      direction TB
      wf_0_Build_and_Test(["Trigger: Build and Test"]):::atlasWorkflow
      job_0_changes["changes"]:::atlasJob
      job_0_gate_unit["gate-unit"]:::atlasJob
      job_0_gate_e2e["gate-e2e"]:::atlasJob
      wf_0_Build_and_Test --> job_0_changes
      job_0_changes --> job_0_gate_unit
      job_0_changes --> job_0_gate_e2e
    end
    pipeline_root --> wf_0_Build_and_Test
    subgraph sg_wf_1_Sync_capability_matrix["Sync capability matrix (2 jobs)"]
      direction TB
      wf_1_Sync_capability_matrix(["Trigger: Sync capability matrix"]):::atlasWorkflow
      job_1_changes["changes"]:::atlasJob
      job_1_sync["sync"]:::atlasJob
      wf_1_Sync_capability_matrix --> job_1_changes
      job_1_changes --> job_1_sync
    end
    pipeline_root --> wf_1_Sync_capability_matrix
    subgraph sg_wf_3_Mutation["Mutation (2 jobs)"]
      direction TB
      wf_3_Mutation(["Trigger: Mutation"]):::atlasWorkflow
      job_3_changes["changes"]:::atlasJob
      job_3_mutation["mutation"]:::atlasJob
      wf_3_Mutation --> job_3_changes
      job_3_changes --> job_3_mutation
    end
    pipeline_root --> wf_3_Mutation
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (1 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_2_Auto_format_master["Auto-format master (2 jobs)"]
      direction TB
      wf_2_Auto_format_master(["Trigger: Auto-format master"]):::atlasWorkflow
      job_2_changes["changes"]:::atlasJob
      job_2_format_master["format-master"]:::atlasJob
      wf_2_Auto_format_master --> job_2_changes
      job_2_changes --> job_2_format_master
    end
    pipeline_root --> wf_2_Auto_format_master
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (1 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_4_Publish_NuGet_Package["Publish NuGet Package (3 jobs)"]
      direction TB
      wf_4_Publish_NuGet_Package(["Trigger: Publish NuGet Package"]):::atlasWorkflow
      job_4_release_please["release-please"]:::atlasJob
      job_4_publish["publish"]:::atlasJob
      job_4_mark_api_shipped["mark-api-shipped"]:::atlasJob
      wf_4_Publish_NuGet_Package --> job_4_release_please
      job_4_release_please --> job_4_publish
      job_4_release_please --> job_4_mark_api_shipped
      job_4_publish --> job_4_mark_api_shipped
    end
    pipeline_root --> wf_4_Publish_NuGet_Package
  end
```
