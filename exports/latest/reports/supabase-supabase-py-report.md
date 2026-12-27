---
title: Architecture — supabase/supabase-py
description: Arc42 and Pipeline report for supabase/supabase-py
---

# Repository Architecture Analysis: supabase/supabase-py

## Metadata
- **SHA**: `9a40c2feab544c59a9b260846e08195f6160acdc`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.6
- **avg_cyclomatic_complexity**: 1.5
- **component_count**: 276
- **dead_code_count**: 19
- **dead_code_symbols**: 19 entry(ies)
- **duplication_pct**: 88.02
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 411
- **fitness_passed**: False
- **fitness_violation_count**: 63
- **framework**: FastAPI
- **import_edges**: 100 entry(ies)
- **loc**: 108753
- **max_cognitive_complexity**: 53
- **max_cyclomatic_complexity**: 26
- **sloc**: 88818
- **test_file_count**: 291

# Architecture: supabase/supabase-py

## Context
- **Repository**: `supabase/supabase-py`
- **SHA**: `9a40c2feab544c59a9b260846e08195f6160acdc`
- **Ecosystem**: Python
- **Framework**: FastAPI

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
    repo_root(["supabase/supabase-py (276 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (245)"]
      direction TB
      dir_0_src["src (245)"]:::atlasCategory
      sub_0_0_auth["auth (63)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_auth
      sub_0_1_postgrest["postgrest (46)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_postgrest
      sub_0_2_realtime["realtime (46)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_realtime
      sub_0_more["+5 more submodules (90)"]:::atlasMore
      dir_0_src --> sub_0_more
    end
    repo_root --> dir_0_src
    dir_1_examples["examples (31)"]:::atlasCategory
    repo_root --> dir_1_examples
    dir_1_examples -.->|"14 deps"| sub_0_2_realtime
    dir_1_examples -.->|"12 deps"| sub_0_more
    dir_1_examples -.->|"5 deps"| sub_0_1_postgrest
    sub_0_1_postgrest -.->|"5 deps"| sub_0_2_realtime
    linkStyle 6 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
    linkStyle 7 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details

Showing top 60 representative components out of 276 across 2 module group(s):

- **Module `src`** (245 components — DATA_ACCESS_LAYER: 243, SERVICE: 2)
- **Module `examples`** (31 components — DATA_ACCESS_LAYER: 20, API_ROUTE: 10, SERVICE: 1)

- **_PendingSecureEmailChange** (`src/auth/src/supabase_auth/helpers.py`): DATA_ACCESS_LAYER (deps: AuthOtpResponse, AuthResponse, GenerateLinkProperties, GenerateLinkResponse, JWK, JWKSet (+9 more))
- **_UploadJsonResponse** (`src/storage/src/storage3/file_api.py`): DATA_ACCESS_LAYER (deps: CreateSignedUrlBody, CreateSignedUrlsBody, FileObject, ListBody, ListResult, MessageResponse (+3 more))
- **Invite** (`examples/taskboard/src/taskboard/api.py`): DATA_ACCESS_LAYER (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **NewComment** (`examples/taskboard/src/taskboard/api.py`): DATA_ACCESS_LAYER (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **add_task** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **comment** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **create_project** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **get_board** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **get_task** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **invite** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **list_projects** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **me** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **search** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **update_task** (`examples/taskboard/src/taskboard/api.py`): API_ROUTE (deps: ProfilesRow, ProjectMembersRow, ProjectOverviewRow, ProjectsRow, TaskCommentsRow, TasksRow)
- **CreateMsgResponse** (`src/realtime/tests/test_connection.py`): DATA_ACCESS_LAYER (deps: BroadcastMessage, ChannelCloseMessage, Message, PostgresChangesMessage, SystemMessage)
- **CreateTodoResponse** (`src/realtime/tests/test_connection.py`): DATA_ACCESS_LAYER (deps: BroadcastMessage, ChannelCloseMessage, Message, PostgresChangesMessage, SystemMessage)
- **MessagesRow** (`src/realtime/tests/test_connection.py`): DATA_ACCESS_LAYER (deps: BroadcastMessage, ChannelCloseMessage, Message, PostgresChangesMessage, SystemMessage)
- **SignupMessageResponse** (`src/realtime/tests/test_connection.py`): DATA_ACCESS_LAYER (deps: BroadcastMessage, ChannelCloseMessage, Message, PostgresChangesMessage, SystemMessage)
- **AccessTokenMessage** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **AccessTokenPayload** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
- **BroadcastEvent** (`src/realtime/src/realtime/message.py`): DATA_ACCESS_LAYER (deps: BroadcastPayload, PostgresChangesPayload, RawPresenceDiff, RealtimeChannelOptionsPayload)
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
- **NotesRow** (`src/realtime/tests/test_channel_streams.py`): DATA_ACCESS_LAYER (deps: BroadcastEvent, BroadcastMessage, Message)
- **TaskTitlesRow** (`src/realtime/tests/test_channel_streams.py`): DATA_ACCESS_LAYER (deps: BroadcastEvent, BroadcastMessage, Message)
- **TasksRow** (`src/realtime/tests/test_channel_streams.py`): DATA_ACCESS_LAYER (deps: BroadcastEvent, BroadcastMessage, Message)
- **_AsyncSessionManager** (`src/auth/src/supabase_auth/session.py`): SERVICE (deps: Session, Subscription, UserResponse)
- **_SyncSessionManager** (`src/auth/src/supabase_auth/session.py`): SERVICE (deps: Session, Subscription, UserResponse)
- **AuthorCard** (`src/postgrest/tests/_async/test_relation_integration.py`): DATA_ACCESS_LAYER (deps: AuthorsRow, Projection)
- **AuthorCard** (`src/postgrest/tests/_sync/test_relation_integration.py`): DATA_ACCESS_LAYER (deps: AuthorsRow, Projection)
- **AuthorsRow** (`src/realtime/tests/test_typed_postgres_changes.py`): DATA_ACCESS_LAYER (deps: Message, PostgresChangesMessage)
- **BooksRow** (`src/realtime/tests/test_typed_postgres_changes.py`): DATA_ACCESS_LAYER (deps: Message, PostgresChangesMessage)
- **Cover** (`src/postgrest/tests/test_typed_builder.py`): DATA_ACCESS_LAYER (deps: BooksRow, Projection)
- **Insert** (`src/postgrest/tests/test_typed_builder.py`): DATA_ACCESS_LAYER (deps: BooksRow, Projection)
- **OneLineExporter** (`examples/taskboard/src/taskboard/__main__.py`): SERVICE (deps: TasksRow, Viewer)
- **TicketsRow** (`src/postgrest/tests/test_typed_builder.py`): DATA_ACCESS_LAYER (deps: BooksRow, Projection)
- **APIErrorFromJSON** (`src/postgrest/src/postgrest/exceptions.py`): DATA_ACCESS_LAYER (deps: Message)
- **AliasedRow** (`src/postgrest/tests/test_partial_row.py`): DATA_ACCESS_LAYER (deps: BooksRow)
- **Attachment** (`examples/taskboard/src/taskboard/models.py`): DATA_ACCESS_LAYER (deps: Projection)
- **AuthorBirth** (`src/postgrest/tests/test_projection.py`): DATA_ACCESS_LAYER (deps: Projection)
- **AuthorName** (`src/postgrest/tests/test_projection.py`): DATA_ACCESS_LAYER (deps: Projection)
- **AuthorName** (`src/postgrest/tests/typecheck/projections.py`): DATA_ACCESS_LAYER (deps: Projection)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (41.82/100)
- **Technical Debt Score**: 58.18
- **Estimated Remediation Effort**: 242.90h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 38.50 | 0.20 | avg_cc=1.50, max_cc=26, duplication=88.02%, dead_code=19 |
| Dependency Health | `A` | 97.49 | 0.15 | dependencies=239, outdated=0, vulnerable=12, has_lockfile=True |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=0.60, max_cognitive=53, fitness_violations=63, oversized_files=14 |
| Pipeline Health | `D` | 60.00 | 0.15 | workflows=8, operational_antipatterns=14, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=7, secrets=8, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (add_task -> ProfilesRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (add_task -> ProjectMembersRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (add_task -> ProjectOverviewRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (add_task -> ProjectsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (add_task -> TaskCommentsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (add_task -> TasksRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (comment -> ProfilesRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (comment -> ProjectMembersRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (comment -> ProjectOverviewRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (comment -> ProjectsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (comment -> TaskCommentsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (comment -> TasksRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (create_project -> ProfilesRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (create_project -> ProjectMembersRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (create_project -> ProjectOverviewRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (create_project -> ProjectsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (create_project -> TaskCommentsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (create_project -> TasksRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_board -> ProfilesRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_board -> ProjectMembersRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_board -> ProjectOverviewRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_board -> ProjectsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_board -> TaskCommentsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_board -> TasksRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_task -> ProfilesRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_task -> ProjectMembersRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_task -> ProjectOverviewRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_task -> ProjectsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_task -> TaskCommentsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (get_task -> TasksRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (invite -> ProfilesRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (invite -> ProjectMembersRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (invite -> ProjectOverviewRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (invite -> ProjectsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (invite -> TaskCommentsRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (invite -> TasksRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (list_projects -> ProfilesRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (list_projects -> ProjectMembersRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (list_projects -> ProjectOverviewRow)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (list_projects -> ProjectsRow)
- ... (+23 more fitness violations)

### Workspace Packages
- **taskboard** (`examples/taskboard`, python, uv) -> internal deps: `supabase`
- **supabase_auth** (`src/auth`, python, uv) -> internal deps: `supabase_utils`
- **supabase_functions** (`src/functions`, python, uv) -> internal deps: `supabase_utils`
- **postgrest** (`src/postgrest`, python, uv) -> internal deps: `supabase_utils`
- **realtime** (`src/realtime`, python, uv) -> internal deps: `postgrest, supabase_utils`
- **storage3** (`src/storage`, python, uv) -> internal deps: `supabase_utils`
- **supabase** (`src/supabase`, python, uv) -> internal deps: `postgrest, realtime, storage3, supabase_auth, supabase_functions, supabase_utils`
- **supabase_typegen** (`src/typegen`, python, uv) -> internal deps: `postgrest, supabase, supabase_utils`
- **supabase_utils** (`src/utils`, python, uv)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 239 | **Vulnerabilities**: 7 | **Secrets**: 8

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-8g3h-c45c-7pg3`** `ujson` `5.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mf5v-w3w3-f6cg`** `opentelemetry-api` `1.30.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mf5v-w3w3-f6cg`** `opentelemetry-api` `1.30.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mr82-8j83-vxmv`** `pydantic` `2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-xcq7-p3pf-p88h`** `opentelemetry-api` `1.30.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xcq7-p3pf-p88h`** `opentelemetry-api` `1.30.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-1812`** `pydantic` `2` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `src/functions/tests/_async/test_function_client.py:105` (`valid_token = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/functions/tests/_sync/test_function_client.py:101` (`valid_token = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/functions/tests/integration.py:7` (`SERVICE_ROLE_KEY = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/functions/tests/integration.py:8` (`ANON_KEY = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/storage/tests/tests.env:2` (`SUPABASE_TEST_KEY="eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/supabase/tests/live_stack.py:16` (`PUBLISHABLE_KEY = "sb_p***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/supabase/tests/live_stack.py:17` (`SERVICE_ROLE_KEY = "eyJh***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `src/supabase/tests/tests.env:1` (`SUPABASE_TEST_KEY="eyJh***REDACTED***"`)

### Inventory Sample
- `Faker` `37.4.0` (PyPI, `src/auth/pyproject.toml`)
- `aiohttp` `3.14.4` (PyPI, `src/realtime/pyproject.toml`)
- `aiohttp` `3.14.4` (PyPI, `src/utils/pyproject.toml`)
- `fastapi` `0.120` (PyPI, `examples/taskboard/pyproject.toml`)
- `httpx` `0.28` (PyPI, `src/utils/pyproject.toml`)
- `mypy` `2.4.1` (PyPI, `src/postgrest/pyproject.toml`)
- `mypy` `2.4.1` (PyPI, `src/typegen/pyproject.toml`)
- `opentelemetry-api` `1.30.0` (PyPI, `src/postgrest/pyproject.toml`)
- `opentelemetry-api` `1.30.0` (PyPI, `src/supabase/pyproject.toml`)
- `opentelemetry-sdk` `1.27.0` (PyPI, `examples/taskboard/pyproject.toml`)
- `opentelemetry-sdk` `1.30.0` (PyPI, `src/postgrest/pyproject.toml`)
- `postgrest` `3.0.0-a7` (PyPI, `src/realtime/pyproject.toml`)
- `postgrest` `3.0.0-a7` (PyPI, `src/supabase/pyproject.toml`)
- `postgrest` `3.0.0-a7` (PyPI, `src/typegen/pyproject.toml`)
- `pudb` `2025.1.5` (PyPI, `src/realtime/pyproject.toml`)
- `pydantic` `2` (PyPI, `src/auth/pyproject.toml`)
- `pydantic` `2.11.7` (PyPI, `src/realtime/pyproject.toml`)
- `pydantic` `2.11.7` (PyPI, `src/storage/pyproject.toml`)
- `pydantic` `2.12` (PyPI, `src/postgrest/pyproject.toml`)
- `pydantic` `2.12` (PyPI, `src/typegen/pyproject.toml`)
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
- ... (+209 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_examples_taskboard["examples/taskboard"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_examples["ci.yml#examples"]:::atlasJob
        job_ci_yml_publish["ci.yml#publish"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_pypi["pypi"]:::atlasTarget
    end
    job_ci_yml_publish -->|DEPLOYS_TO| env_pypi
    mod_examples_taskboard -->|BUILT_BY| job_ci_yml_examples
```

- `ci.yml#publish` (ci_job) --[DEPLOYS_TO]--> `pypi` (environment)
- `examples/taskboard` (code_module) --[BUILT_BY]--> `ci.yml#examples` (ci_job)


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
  pipeline_root(["supabase/supabase-py (8 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_2_PR_Title_is_Conventional["PR Title is Conventional (1 jobs)"]
      direction TB
      wf_2_PR_Title_is_Conventional(["Trigger: PR Title is Conventional"]):::atlasWorkflow
      job_2_main["main"]:::atlasJob
      wf_2_PR_Title_is_Conventional --> job_2_main
    end
    pipeline_root --> wf_2_PR_Title_is_Conventional
    subgraph sg_wf_3_No_AI_Attribution["No AI Attribution (1 jobs)"]
      direction TB
      wf_3_No_AI_Attribution(["Trigger: No AI Attribution"]):::atlasWorkflow
      job_3_main["main"]:::atlasJob
      wf_3_No_AI_Attribution --> job_3_main
    end
    pipeline_root --> wf_3_No_AI_Attribution
    subgraph sg_wf_4_Reject_External_PRs_to_main["Reject External PRs to main (1 jobs)"]
      direction TB
      wf_4_Reject_External_PRs_to_main(["Trigger: Reject External PRs to main"]):::atlasWorkflow
      job_4_reject["reject"]:::atlasJob
      wf_4_Reject_External_PRs_to_main --> job_4_reject
    end
    pipeline_root --> wf_4_Reject_External_PRs_to_main
    subgraph sg_wf_7_Validate_SDK_Compliance["Validate SDK Compliance (1 jobs)"]
      direction TB
      wf_7_Validate_SDK_Compliance(["Trigger: Validate SDK Compliance"]):::atlasWorkflow
      job_7_validate["validate"]:::atlasJob
      wf_7_Validate_SDK_Compliance --> job_7_validate
    end
    pipeline_root --> wf_7_Validate_SDK_Compliance
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (3 workflows · 13 jobs)"]
    direction TB
    subgraph sg_wf_0_CI_CD["CI/CD (11 jobs)"]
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
    subgraph sg_wf_6_Sync_SDK_Compliance_Matrix["Sync SDK Compliance Matrix (1 jobs)"]
      direction TB
      wf_6_Sync_SDK_Compliance_Matrix(["Trigger: Sync SDK Compliance Matrix"]):::atlasWorkflow
      job_6_sync["sync"]:::atlasJob
      wf_6_Sync_SDK_Compliance_Matrix --> job_6_sync
    end
    pipeline_root --> wf_6_Sync_SDK_Compliance_Matrix
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_5_Stale_Issues___PRs["Stale Issues & PRs (1 jobs)"]
      direction TB
      wf_5_Stale_Issues___PRs(["Trigger: Stale Issues & PRs"]):::atlasWorkflow
      job_5_mark_stale["mark_stale"]:::atlasJob
      wf_5_Stale_Issues___PRs --> job_5_mark_stale
    end
    pipeline_root --> wf_5_Stale_Issues___PRs
  end
```
