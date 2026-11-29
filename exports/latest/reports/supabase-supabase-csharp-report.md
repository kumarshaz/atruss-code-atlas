---
title: Architecture — supabase/supabase-csharp
description: Arc42 and Pipeline report for supabase/supabase-csharp
---

# Repository Architecture Analysis: supabase/supabase-csharp

## Metadata
- **SHA**: `092e78b9fe7f38a1e9658adb40ad09885ce8f167`
- **Primary Ecosystem**: .NET

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.33
- **avg_cyclomatic_complexity**: 1.33
- **component_count**: 44
- **dead_code_count**: 172
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 90.46
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 1060
- **fitness_passed**: False
- **fitness_violation_count**: 6
- **framework**: ASP.NET Core
- **import_edges**: 100 entry(ies)
- **loc**: 87944
- **max_cognitive_complexity**: 49
- **max_cyclomatic_complexity**: 36
- **sloc**: 62402

# Architecture: supabase/supabase-csharp

## Context
- **Repository**: `supabase/supabase-csharp`
- **SHA**: `092e78b9fe7f38a1e9658adb40ad09885ce8f167`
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
    repo_root(["supabase/supabase-csharp (44 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (40)"]
      direction TB
      dir_0_packages["packages (40)"]:::atlasCategory
      sub_0_0_Gotrue["Gotrue (10)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_Gotrue
      sub_0_1_Supabase["Supabase (7)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_Supabase
      sub_0_2_Core["Core (6)"]:::atlasWorkflow
      dir_0_packages --> sub_0_2_Core
      sub_0_more["+6 more submodules (17)"]:::atlasMore
      dir_0_packages --> sub_0_more
    end
    repo_root --> dir_0_packages
    dir_1_scripts["scripts (4)"]:::atlasCategory
    repo_root --> dir_1_scripts
    sub_0_1_Supabase -.->|"4 deps"| sub_0_more
    sub_0_more -.->|"4 deps"| sub_0_2_Core
    sub_0_0_Gotrue -.->|"1 dep"| sub_0_2_Core
    sub_0_1_Supabase -.->|"1 dep"| sub_0_0_Gotrue
    sub_0_1_Supabase -.->|"1 dep"| sub_0_2_Core
    sub_0_more -.->|"1 dep"| sub_0_1_Supabase
```

## Component Details
- **CapabilityMatrix** (`packages/CapabilityMatrix/CapabilityMatrix/CapabilityMatrix.csproj`): MODULE
- **CapabilityMatrix.Tests** (`packages/CapabilityMatrix/CapabilityMatrix.Tests/CapabilityMatrix.Tests.csproj`): MODULE (deps: CapabilityMatrix)
- **Core** (`packages/Core/Core/Core.csproj`): MODULE
- **Core.Tests** (`packages/Core/Core.Tests/Core.Tests.csproj`): MODULE (deps: Core)
- **Functions** (`packages/Functions/Functions/Functions.csproj`): MODULE (deps: Core)
- **Functions.Tests** (`packages/Functions/Functions.Tests/Functions.Tests.csproj`): MODULE (deps: Functions)
- **Gotrue** (`packages/Gotrue/Gotrue/Gotrue.csproj`): MODULE (deps: Core)
- **Gotrue.Tests** (`packages/Gotrue/Gotrue.Tests/Gotrue.Tests.csproj`): MODULE (deps: Gotrue)
- **Postgrest** (`packages/Postgrest/Postgrest/Postgrest.csproj`): MODULE (deps: Core)
- **Postgrest.Tests** (`packages/Postgrest/Postgrest.Tests/Postgrest.Tests.csproj`): MODULE (deps: Postgrest)
- **Realtime** (`packages/Realtime/Realtime/Realtime.csproj`): MODULE (deps: Core, Postgrest)
- **Realtime.Tests** (`packages/Realtime/Realtime.Tests/Realtime.Tests.csproj`): MODULE (deps: Realtime)
- **Storage** (`packages/Storage/Storage/Storage.csproj`): MODULE (deps: Core)
- **Storage.Tests** (`packages/Storage/Storage.Tests/Storage.Tests.csproj`): MODULE (deps: Storage)
- **Supabase** (`packages/Supabase/Supabase/Supabase.csproj`): MODULE (deps: Core, Functions, Gotrue, Postgrest, Realtime, Storage)
- **Supabase.Tests** (`packages/Supabase/Supabase.Tests/Supabase.Tests.csproj`): MODULE (deps: Supabase)
- **DependencyInjection** (`packages/extensions/DependencyInjection/DependencyInjection/DependencyInjection.csproj`): MODULE (deps: Supabase)
- **DependencyInjection.Tests** (`packages/extensions/DependencyInjection/DependencyInjection.Tests/DependencyInjection.Tests.csproj`): MODULE (deps: DependencyInjection)
- **Sample** (`scripts/quality-gate/fixtures/_base/Sample/Sample.csproj`): MODULE
- **Sample.Tests** (`scripts/quality-gate/fixtures/_base/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample)
- **Sample** (`scripts/quality-gate/fixtures/fixtures-tree-ignored/overlay/scripts/quality-gate/fixtures/decoy/Sample/Sample.csproj`): MODULE
- **Sample.Tests** (`scripts/quality-gate/fixtures/fixtures-tree-ignored/overlay/scripts/quality-gate/fixtures/decoy/Sample.Tests/Sample.Tests.csproj`): MODULE (deps: Sample)
- **SampleRepository** (`packages/CapabilityMatrix/CapabilityMatrix.Tests/SampleRepository.cs`): DATA_ACCESS_LAYER
- **SlowHandler** (`packages/Core/Core.Tests/Http/RetryExecutorLoggingTests.cs`): SERVICE (deps: StubHandler)
- **StubHandler** (`packages/Core/Core.Tests/Http/RetryExecutorLoggingTests.cs`): SERVICE (deps: SlowHandler)
- **StubHandler** (`packages/Core/Core.Tests/Http/RetryExecutorTests.cs`): SERVICE
- **CapturingHandler** (`packages/Core/Core.Tests/Http/TraceContextTests.cs`): SERVICE
- **SynchronousLogoutHandler** (`packages/Gotrue/Gotrue.Tests/Authentication/SignOutLocalSessionTests.cs`): SERVICE (deps: UnreachableHandler)
- **UnreachableHandler** (`packages/Gotrue/Gotrue.Tests/Authentication/SignOutLocalSessionTests.cs`): SERVICE (deps: SynchronousLogoutHandler)
- **SynchronousSignInHandler** (`packages/Gotrue/Gotrue.Tests/SignInWithPasskey/SignInWithPasskeyContractTests.cs`): SERVICE
- **SynchronousSignInHandler** (`packages/Gotrue/Gotrue.Tests/SignInWithWeb3/SignInWithWeb3ContractTests.cs`): SERVICE
- **SynchronousSignUpHandler** (`packages/Gotrue/Gotrue.Tests/SignUp/SignUpContractTests.cs`): SERVICE
- **UnreachableHandler** (`packages/Gotrue/Gotrue.Tests/TokenRefresh/SessionRestoreContractTests.cs`): SERVICE (deps: GatedHandler)
- **GatedHandler** (`packages/Gotrue/Gotrue.Tests/TokenRefresh/SessionRestoreContractTests.cs`): SERVICE (deps: UnreachableHandler)
- **SynchronousVerificationHandler** (`packages/Gotrue/Gotrue.Tests/VerifyRecoveryCode/VerifyRecoveryCodeContractTests.cs`): SERVICE
- **VectorService** (`packages/Storage/Storage/VectorBuckets/Common/VectorService.cs`): SERVICE
- **StubHandler** (`packages/Storage/Storage.Tests/Files/PurgeCacheCancellationTests.cs`): SERVICE
- **StubHandler** (`packages/Storage/Storage.Tests/Files/StorageFileDownloadCancellationTests.cs`): SERVICE
- **DefaultSupabaseSessionHandler** (`packages/Supabase/Supabase/DefaultSupabaseSessionHandler.cs`): SERVICE
- **UnreachableHandler** (`packages/Supabase/Supabase.Tests/SupabaseClientCompositionTests.cs`): SERVICE
- **RecordingHandler** (`packages/Supabase/Supabase.Tests/CustomHttpClient/SharedHttpClientRequestsTests.cs`): SERVICE
- **PathRecordingHandler** (`packages/Supabase/Supabase.Tests/CustomHttpClient/SharedHttpClientStackTests.cs`): SERVICE
- **RecordingHandler** (`packages/Supabase/Supabase.Tests/Observability/ClientInfoWiringTests.cs`): SERVICE
- **CountingHandler** (`packages/extensions/DependencyInjection/DependencyInjection.Tests/SupabaseServiceCollectionExtensionsTests.cs`): SERVICE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (32.39/100)
- **Technical Debt Score**: 67.61
- **Estimated Remediation Effort**: 168.99h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=1.33, max_cc=36, duplication=90.46%, dead_code=172 |
| Dependency Health | `C` | 79.92 | 0.15 | dependencies=118, outdated=0, vulnerable=12, has_lockfile=False |
| Maintainability | `F` | 1.00 | 0.15 | avg_cognitive=0.33, max_cognitive=49, fitness_violations=6, oversized_files=8 |
| Pipeline Health | `F` | 25.00 | 0.15 | workflows=5, operational_antipatterns=16, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=26, secrets=8, pipeline_security_findings=9 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (GatedHandler -> UnreachableHandler -> GatedHandler)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (SlowHandler -> StubHandler -> SlowHandler)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (SynchronousLogoutHandler -> UnreachableHandler -> SynchronousLogoutHandler)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (90.46) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (49.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (36.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 118 | **Vulnerabilities**: 26 | **Secrets**: 8

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-59j7-ghrg-fj52`** `System.IdentityModel.Tokens.Jwt` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-59j7-ghrg-fj52`** `System.IdentityModel.Tokens.Jwt` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-59j7-ghrg-fj52`** `System.IdentityModel.Tokens.Jwt` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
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
- **[MEDIUM] `GHSA-m44j-cfrm-g8qc`** `BouncyCastle.Cryptography` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rpch-cqj9-h65r`** `YamlDotNet` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-v435-xc8x-wvr9`** `BouncyCastle.Cryptography` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-x9vc-6hfv-hg8c`** `Npgsql` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Postgrest/Postgrest.Tests/Support/LocalStack.cs:17` (`internal const string AnonKey = "eyJh***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Realtime/Realtime.Tests/Helpers.cs:10` (`public const string ApiKeyAnon = "sb_p***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Realtime/Realtime.Tests/Helpers.cs:11` (`public const string ApiKey = "sb_s***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/AuthFlowType/PkceAuthClientTests.cs:19` (`private const string PublishableKey = "sb_p***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/CustomHttpClient/SharedHttpClientStackTests.cs:20` (`private const string ServiceKey = "sb_s***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/PrivateChannel/SupabaseAuthPrivateChannelTests.cs:19` (`private const string PublishableKey = "sb_p***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `packages/Supabase/Supabase.Tests/SupabaseClientDatabaseTests.cs:23` (`private const string ServiceKey = "sb_s***REDACTED***";`)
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
- `FluentAssertions` `*` (NuGet, `packages/extensions/DependencyInjection/DependencyInjection.Tests/DependencyInjection.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/CapabilityMatrix/CapabilityMatrix.Tests/CapabilityMatrix.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Core/Core.Tests/Core.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Functions/Functions.Tests/Functions.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Gotrue/Gotrue.Tests/Gotrue.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Postgrest/Postgrest.Tests/Postgrest.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Realtime/Realtime.Tests/Realtime.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Storage/Storage.Tests/Storage.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/Supabase/Supabase.Tests/Supabase.Tests.csproj`)
- `MSTest.TestAdapter` `*` (NuGet, `packages/extensions/DependencyInjection/DependencyInjection.Tests/DependencyInjection.Tests.csproj`)
- `MSTest.TestAdapter` `4.3.3` (NuGet, `scripts/quality-gate/fixtures/_base/Sample.Tests/Sample.Tests.csproj`)
- `MSTest.TestAdapter` `4.3.3` (NuGet, `scripts/quality-gate/fixtures/fixtures-tree-ignored/overlay/scripts/quality-gate/fixtures/decoy/Sample.Tests/Sample.Tests.csproj`)
- `MSTest.TestFramework` `*` (NuGet, `packages/CapabilityMatrix/CapabilityMatrix.Tests/CapabilityMatrix.Tests.csproj`)
- `MSTest.TestFramework` `*` (NuGet, `packages/Core/Core.Tests/Core.Tests.csproj`)
- `MSTest.TestFramework` `*` (NuGet, `packages/Functions/Functions.Tests/Functions.Tests.csproj`)
- `MSTest.TestFramework` `*` (NuGet, `packages/Gotrue/Gotrue.Tests/Gotrue.Tests.csproj`)
- `MSTest.TestFramework` `*` (NuGet, `packages/Postgrest/Postgrest.Tests/Postgrest.Tests.csproj`)
- `MSTest.TestFramework` `*` (NuGet, `packages/Realtime/Realtime.Tests/Realtime.Tests.csproj`)
- `MSTest.TestFramework` `*` (NuGet, `packages/Storage/Storage.Tests/Storage.Tests.csproj`)
- `MSTest.TestFramework` `*` (NuGet, `packages/Supabase/Supabase.Tests/Supabase.Tests.csproj`)
- ... (+88 more dependencies)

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
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 6 jobs)"]
    direction TB
    subgraph sg_wf_0_Build_and_Test["Build and Test (4 jobs)"]
      direction TB
      wf_0_Build_and_Test(["Trigger: Build and Test"]):::atlasWorkflow
      job_0_changes["changes"]:::atlasJob
      job_0_build_and_test["build-and-test"]:::atlasJob
      job_0_baseline_tightened["baseline-tightened"]:::atlasJob
      wf_0_Build_and_Test --> job_0_changes
      job_0_changes --> job_0_build_and_test
      wf_0_Build_and_Test --> job_0_baseline_tightened
    end
    pipeline_root --> wf_0_Build_and_Test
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
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 4 jobs)"]
    direction TB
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
