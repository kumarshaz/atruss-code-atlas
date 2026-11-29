---
title: Architecture — supabase/supabase-py
description: Arc42 and Pipeline report for supabase/supabase-py
---

# Repository Architecture Analysis: supabase/supabase-py

## Metadata
- **SHA**: `54af20697b2bb18f5cabc095b1074d76c8b92ed9`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.56
- **avg_cyclomatic_complexity**: 1.46
- **component_count**: 182
- **dead_code_count**: 18
- **dead_code_symbols**: 18 entry(ies)
- **duplication_pct**: 87.71
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 291
- **fitness_passed**: False
- **fitness_violation_count**: 2
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 71145
- **max_cognitive_complexity**: 46
- **max_cyclomatic_complexity**: 20
- **sloc**: 57588
- **test_file_count**: 201

# Architecture: supabase/supabase-py

## Context
- **Repository**: `supabase/supabase-py`
- **SHA**: `54af20697b2bb18f5cabc095b1074d76c8b92ed9`
- **Ecosystem**: Python
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — supabase/supabase-py
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["supabase/supabase-py (182 components)"]):::atlasRoot
    subgraph sg_dir_0_src_postgrest["src/postgrest (52)"]
      direction TB
      dir_0_src_postgrest["src/postgrest (52)"]:::atlasCategory
      sub_0_0_tests["tests (51)"]:::atlasWorkflow
      dir_0_src_postgrest --> sub_0_0_tests
      sub_0_1_src["src (1)"]:::atlasWorkflow
      dir_0_src_postgrest --> sub_0_1_src
    end
    repo_root --> dir_0_src_postgrest
    dir_1_src_auth["src/auth (45)"]:::atlasCategory
    repo_root --> dir_1_src_auth
    subgraph sg_dir_2_src_realtime["src/realtime (43)"]
      direction TB
      dir_2_src_realtime["src/realtime (43)"]:::atlasCategory
      sub_2_0_src["src (38)"]:::atlasWorkflow
      dir_2_src_realtime --> sub_2_0_src
      sub_2_1_tests["tests (5)"]:::atlasWorkflow
      dir_2_src_realtime --> sub_2_1_tests
    end
    repo_root --> dir_2_src_realtime
    dir_3_src_storage["src/storage (40)"]:::atlasCategory
    repo_root --> dir_3_src_storage
    dir_4_src_supabase["src/supabase (1)"]:::atlasCategory
    repo_root --> dir_4_src_supabase
    dir_other_modules["+1 more modules (1)"]:::atlasMore
    repo_root --> dir_other_modules
    sub_2_1_tests -.->|"20 deps"| sub_2_0_src
    sub_0_1_src -.->|"1 dep"| sub_2_0_src
```

## Component Details

Showing top 60 representative components out of 182 across 6 module group(s):

- **Module `src/postgrest`** (52 components — DATA_ACCESS_LAYER: 52)
- **Module `src/auth`** (45 components — DATA_ACCESS_LAYER: 43, SERVICE: 2)
- **Module `src/realtime`** (43 components — DATA_ACCESS_LAYER: 43)
- **Module `src/storage`** (40 components — DATA_ACCESS_LAYER: 40)
- **Module `src/supabase`** (1 components — DATA_ACCESS_LAYER: 1)
- **Module `src/utils`** (1 components — DATA_ACCESS_LAYER: 1)

- **_PendingSecureEmailChange** (`src/auth/src/supabase_auth/helpers.py`): DATA_ACCESS_LAYER (deps: AuthOtpResponse, AuthResponse, GenerateLinkProperties, GenerateLinkResponse, JWK, JWKSet (+9 more))
- **_UploadJsonResponse** (`src/storage/src/storage3/file_api.py`): DATA_ACCESS_LAYER (deps: CreateSignedUrlBody, CreateSignedUrlsBody, FileObject, ListBody, ListResult, MessageResponse (+3 more))
- **CreateMsgResponse** (`src/realtime/tests/test_connection.py`): DATA_ACCESS_LAYER (deps: BroadcastMessage, ChannelCloseMessage, Message, PostgresChangesMessage, SystemMessage)
- **CreateTodoResponse** (`src/realtime/tests/test_connection.py`): DATA_ACCESS_LAYER (deps: BroadcastMessage, ChannelCloseMessage, Message, PostgresChangesMessage, SystemMessage)
- **MessagesRow** (`src/realtime/tests/test_connection.py`): DATA_ACCESS_LAYER (deps: BroadcastMessage, ChannelCloseMessage, Message, PostgresChangesMessage, SystemMessage)
- **SignupMessageResponse** (`src/realtime/tests/test_connection.py`): DATA_ACCESS_LAYER (deps: BroadcastMessage, ChannelCloseMessage, Message, PostgresChangesMessage, SystemMessage)
- **AccessTokenMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **AccessTokenPayload** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **BroadcastMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **ChannelCloseMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **ChannelErrorMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **ChannelLeaveMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **ErrorReplyMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **ErrorSystemPayload** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **HeartbeatMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **HeartbeatPayload** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **JoinMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **Message** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **PostgresChangesMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **PostgresRowChange** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **PresenceDiffMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **PresenceMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **PresenceStateMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **ReplyMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **ReplyPostgresChanges** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **SuccessReplyMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **SuccessSystemPayload** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **SystemMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **_AsyncSessionManager** (`src/auth/src/supabase_auth/session.py`): SERVICE (deps: Session, Subscription, UserResponse)
- **_SyncSessionManager** (`src/auth/src/supabase_auth/session.py`): SERVICE (deps: Session, Subscription, UserResponse)
- **APIErrorFromJSON** (`src/postgrest/src/postgrest/exceptions.py`): DATA_ACCESS_LAYER (deps: Message)
- **AliasedRow** (`src/postgrest/tests/test_partial_row.py`): DATA_ACCESS_LAYER (deps: BooksRow)
- **AuthorCard** (`src/postgrest/tests/_async/test_relation_integration.py`): DATA_ACCESS_LAYER (deps: AuthorsRow)
- **AuthorCard** (`src/postgrest/tests/_sync/test_relation_integration.py`): DATA_ACCESS_LAYER (deps: AuthorsRow)
- **AuthorWithNovels** (`src/postgrest/tests/_async/test_relation_integration.py`): DATA_ACCESS_LAYER (deps: AuthorsRow)
- **AuthorWithNovels** (`src/postgrest/tests/_sync/test_relation_integration.py`): DATA_ACCESS_LAYER (deps: AuthorsRow)
- **ConstrainedRow** (`src/postgrest/tests/test_partial_row.py`): DATA_ACCESS_LAYER (deps: BooksRow)
- **Cover** (`src/postgrest/tests/test_typed_builder.py`): DATA_ACCESS_LAYER (deps: BooksRow)
- **Insert** (`src/postgrest/tests/test_typed_builder.py`): DATA_ACCESS_LAYER (deps: BooksRow)
- **NovelCard** (`src/postgrest/tests/_async/test_relation_integration.py`): DATA_ACCESS_LAYER (deps: AuthorsRow)
- **NovelCard** (`src/postgrest/tests/_sync/test_relation_integration.py`): DATA_ACCESS_LAYER (deps: AuthorsRow)
- **PricedRow** (`src/postgrest/tests/test_partial_row.py`): DATA_ACCESS_LAYER (deps: BooksRow)
- **TicketsRow** (`src/postgrest/tests/test_typed_builder.py`): DATA_ACCESS_LAYER (deps: BooksRow)
- **AMREntry** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **Ambiguous** (`src/postgrest/tests/test_projection.py`): DATA_ACCESS_LAYER
- **AnalyticsBucket** (`src/storage/src/storage3/types.py`): DATA_ACCESS_LAYER
- **AnalyticsBucketDeleteResponse** (`src/storage/src/storage3/types.py`): DATA_ACCESS_LAYER
- **AuthMFAAdminDeleteFactorResponse** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthMFAChallengeResponse** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthMFAEnrollResponse** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthMFAEnrollResponseTotp** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthMFAGetAuthenticatorAssuranceLevelResponse** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthMFAListFactorsResponse** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthMFAUnenrollResponse** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthMFAVerifyResponse** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthOtpResponse** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthResponse** (`src/auth/src/supabase_auth/types.py`): DATA_ACCESS_LAYER
- **AuthorBirth** (`src/postgrest/tests/test_projection.py`): DATA_ACCESS_LAYER
- **AuthorCard** (`src/postgrest/tests/test_projection.py`): DATA_ACCESS_LAYER
- **AuthorName** (`src/postgrest/tests/test_projection.py`): DATA_ACCESS_LAYER

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (53.89/100)
- **Technical Debt Score**: 46.11
- **Estimated Remediation Effort**: 72.57h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 47.50 | 0.20 | avg_cc=1.46, max_cc=20, duplication=87.71%, dead_code=18 |
| Dependency Health | `A` | 98.27 | 0.15 | dependencies=202, outdated=0, vulnerable=7, has_lockfile=True |
| Maintainability | `F` | 43.00 | 0.15 | avg_cognitive=0.56, max_cognitive=46, fitness_violations=2, oversized_files=13 |
| Pipeline Health | `D` | 66.00 | 0.15 | workflows=7, operational_antipatterns=12, parallel_branches=True |
| Security | `F` | 14.00 | 0.20 | vulnerabilities=2, secrets=4, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (87.71) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (46.0) exceeds policy threshold (25.0).

### Workspace Packages
- **supabase_auth** (`src/auth`, python, uv) -> internal deps: `supabase_utils`
- **supabase_functions** (`src/functions`, python, uv) -> internal deps: `supabase_utils`
- **postgrest** (`src/postgrest`, python, uv) -> internal deps: `supabase_utils`
- **realtime** (`src/realtime`, python, uv) -> internal deps: `postgrest, supabase_utils`
- **storage3** (`src/storage`, python, uv) -> internal deps: `supabase_utils`
- **supabase** (`src/supabase`, python, uv) -> internal deps: `postgrest, realtime, storage3, supabase_auth, supabase_functions, supabase_utils`
- **supabase_utils** (`src/utils`, python, uv)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 202 | **Vulnerabilities**: 2 | **Secrets**: 4

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-mr82-8j83-vxmv`** `pydantic` `2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1812`** `pydantic` `2` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `src/functions/tests/_async/test_function_client.py:104` (`valid_token = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/functions/tests/_sync/test_function_client.py:100` (`valid_token = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/storage/tests/tests.env:2` (`SUPABASE_TEST_KEY="eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/supabase/tests/tests.env:1` (`SUPABASE_TEST_KEY="eyJh***REDACTED***"`)

### Inventory Sample
- `Faker` `37.4.0` (PyPI, `src/auth/pyproject.toml`)
- `aiohttp` `3.14.4` (PyPI, `src/realtime/pyproject.toml`)
- `aiohttp` `3.14.4` (PyPI, `src/utils/pyproject.toml`)
- `httpx` `0.28` (PyPI, `src/utils/pyproject.toml`)
- `mypy` `2.4.1` (PyPI, `src/postgrest/pyproject.toml`)
- `postgrest` `3.0.0-a1` (PyPI, `src/realtime/pyproject.toml`)
- `postgrest` `3.0.0-a1` (PyPI, `src/supabase/pyproject.toml`)
- `pudb` `2025.1.5` (PyPI, `src/realtime/pyproject.toml`)
- `pydantic` `2` (PyPI, `src/auth/pyproject.toml`)
- `pydantic` `2.11.7` (PyPI, `src/realtime/pyproject.toml`)
- `pydantic` `2.11.7` (PyPI, `src/storage/pyproject.toml`)
- `pydantic` `2.12` (PyPI, `src/postgrest/pyproject.toml`)
- `pydantic` `2.12.2` (PyPI, `src/functions/pyproject.toml`)
- `pydantic` `2.12.2` (PyPI, `src/utils/pyproject.toml`)
- `pydoclint` `0.12.0` (PyPI, `src/auth/pyproject.toml`)
- `pydoclint` `0.12.0` (PyPI, `src/functions/pyproject.toml`)
- `pydoclint` `0.12.0` (PyPI, `src/postgrest/pyproject.toml`)
- `pydoclint` `0.12.0` (PyPI, `src/realtime/pyproject.toml`)
- `pydoclint` `0.12.0` (PyPI, `src/storage/pyproject.toml`)
- `pydoclint` `0.12.0` (PyPI, `src/supabase/pyproject.toml`)
- `pyiceberg` `0.11.0` (PyPI, `src/storage/pyproject.toml`)
- `pyjwt` `2.15.1` (PyPI, `src/auth/pyproject.toml`)
- `pyjwt` `2.15.1` (PyPI, `src/functions/pyproject.toml`)
- `pyotp` `2.9.0` (PyPI, `src/auth/pyproject.toml`)
- `pyrefly` `1.4.0` (PyPI, `src/auth/pyproject.toml`)
- `pyrefly` `1.4.0` (PyPI, `src/functions/pyproject.toml`)
- `pyrefly` `1.4.0` (PyPI, `src/postgrest/pyproject.toml`)
- `pyrefly` `1.4.0` (PyPI, `src/realtime/pyproject.toml`)
- `pyrefly` `1.4.0` (PyPI, `src/storage/pyproject.toml`)
- `pyrefly` `1.4.0` (PyPI, `src/supabase/pyproject.toml`)
- ... (+172 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_publish["ci.yml#publish"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_pypi["pypi"]:::atlasTarget
    end
    job_ci_yml_publish -->|DEPLOYS_TO| env_pypi
```

- `ci.yml#publish` (ci_job) --[DEPLOYS_TO]--> `pypi` (environment)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — supabase/supabase-py
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["supabase/supabase-py (7 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_2_PR_Title_is_Conventional["PR Title is Conventional (1 jobs)"]
      direction TB
      wf_2_PR_Title_is_Conventional(["Trigger: PR Title is Conventional"]):::atlasWorkflow
      job_2_main["main"]:::atlasJob
      wf_2_PR_Title_is_Conventional --> job_2_main
    end
    pipeline_root --> wf_2_PR_Title_is_Conventional
    subgraph sg_wf_3_Reject_External_PRs_to_main["Reject External PRs to main (1 jobs)"]
      direction TB
      wf_3_Reject_External_PRs_to_main(["Trigger: Reject External PRs to main"]):::atlasWorkflow
      job_3_reject["reject"]:::atlasJob
      wf_3_Reject_External_PRs_to_main --> job_3_reject
    end
    pipeline_root --> wf_3_Reject_External_PRs_to_main
    subgraph sg_wf_6_Validate_SDK_Compliance["Validate SDK Compliance (1 jobs)"]
      direction TB
      wf_6_Validate_SDK_Compliance(["Trigger: Validate SDK Compliance"]):::atlasWorkflow
      job_6_validate["validate"]:::atlasJob
      wf_6_Validate_SDK_Compliance --> job_6_validate
    end
    pipeline_root --> wf_6_Validate_SDK_Compliance
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (3 workflows · 11 jobs)"]
    direction TB
    subgraph sg_wf_0_CI_CD["CI/CD (9 jobs)"]
      direction TB
      wf_0_CI_CD(["Trigger: CI/CD"]):::atlasWorkflow
      job_0_changes["changes"]:::atlasJob
      job_0_lint["lint"]:::atlasJob
      job_0_import_without_httpx["import-without-httpx"]:::atlasJob
      wf_0_CI_CD --> job_0_changes
      wf_0_CI_CD --> job_0_lint
      wf_0_CI_CD --> job_0_import_without_httpx
    end
    pipeline_root --> wf_0_CI_CD
    subgraph sg_wf_1_Generated_code["Generated code (1 jobs)"]
      direction TB
      wf_1_Generated_code(["Trigger: Generated code"]):::atlasWorkflow
      job_1_check_sync["check-sync"]:::atlasJob
      wf_1_Generated_code --> job_1_check_sync
    end
    pipeline_root --> wf_1_Generated_code
    subgraph sg_wf_5_Sync_SDK_Compliance_Matrix["Sync SDK Compliance Matrix (1 jobs)"]
      direction TB
      wf_5_Sync_SDK_Compliance_Matrix(["Trigger: Sync SDK Compliance Matrix"]):::atlasWorkflow
      job_5_sync["sync"]:::atlasJob
      wf_5_Sync_SDK_Compliance_Matrix --> job_5_sync
    end
    pipeline_root --> wf_5_Sync_SDK_Compliance_Matrix
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_Stale_Issues___PRs["Stale Issues & PRs (1 jobs)"]
      direction TB
      wf_4_Stale_Issues___PRs(["Trigger: Stale Issues & PRs"]):::atlasWorkflow
      job_4_mark_stale["mark_stale"]:::atlasJob
      wf_4_Stale_Issues___PRs --> job_4_mark_stale
    end
    pipeline_root --> wf_4_Stale_Issues___PRs
  end
```
