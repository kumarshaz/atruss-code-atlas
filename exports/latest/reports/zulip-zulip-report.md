---
title: Architecture — zulip/zulip
description: Arc42 and Pipeline report for zulip/zulip
---

# Repository Architecture Analysis: zulip/zulip

## Metadata
- **SHA**: `c34b9078a0acf58b65bf3f3dd500ac9004468251`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.94
- **avg_cyclomatic_complexity**: 2.73
- **component_count**: 110
- **dead_code_count**: 246
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 90.34
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 2080
- **fitness_passed**: False
- **fitness_violation_count**: 11
- **framework**: Django
- **import_edges**: 100 entry(ies)
- **loc**: 443689
- **max_cognitive_complexity**: 959
- **max_cyclomatic_complexity**: 350
- **sloc**: 352832
- **test_file_count**: 2312

# Architecture: zulip/zulip

## Context
- **Repository**: `zulip/zulip`
- **SHA**: `c34b9078a0acf58b65bf3f3dd500ac9004468251`
- **Ecosystem**: Python
- **Framework**: Django

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — zulip/zulip
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["zulip/zulip (110 components)"]):::atlasRoot
    subgraph sg_dir_0_zerver["zerver (88)"]
      direction TB
      dir_0_zerver["zerver (88)"]:::atlasCategory
      sub_0_0_models["models (59)"]:::atlasWorkflow
      dir_0_zerver --> sub_0_0_models
      sub_0_1_lib["lib (12)"]:::atlasWorkflow
      dir_0_zerver --> sub_0_1_lib
      sub_0_2_views["views (9)"]:::atlasWorkflow
      dir_0_zerver --> sub_0_2_views
      sub_0_more["+5 more submodules (8)"]:::atlasMore
      dir_0_zerver --> sub_0_more
    end
    repo_root --> dir_0_zerver
    dir_1_zilencer["zilencer (10)"]:::atlasCategory
    repo_root --> dir_1_zilencer
    dir_2_corporate["corporate (8)"]:::atlasCategory
    repo_root --> dir_2_corporate
    dir_3_analytics["analytics (2)"]:::atlasCategory
    repo_root --> dir_3_analytics
    dir_4_confirmation["confirmation (1)"]:::atlasCategory
    repo_root --> dir_4_confirmation
    dir_other_modules["+1 more modules (1)"]:::atlasMore
    repo_root --> dir_other_modules
    dir_1_zilencer -.->|"25 deps"| sub_0_1_lib
    sub_0_2_views -.->|"24 deps"| sub_0_0_models
    dir_1_zilencer -.->|"20 deps"| sub_0_0_models
    sub_0_1_lib -.->|"17 deps"| sub_0_0_models
    dir_4_confirmation -.->|"7 deps"| sub_0_0_models
    sub_0_0_models -.->|"6 deps"| dir_4_confirmation
    dir_1_zilencer -.->|"5 deps"| dir_3_analytics
    sub_0_2_views -.->|"5 deps"| dir_4_confirmation
    dir_3_analytics -.->|"4 deps"| sub_0_0_models
    dir_2_corporate -.->|"3 deps"| sub_0_0_models
    sub_0_more -.->|"3 deps"| sub_0_0_models
    dir_2_corporate -.->|"2 deps"| dir_1_zilencer
    linkStyle 14 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details

Showing top 60 representative components out of 110 across 6 module group(s):

- **Module `zerver`** (88 components — DATA_ACCESS_LAYER: 83, SERVICE: 5)
- **Module `zilencer`** (10 components — DATA_ACCESS_LAYER: 10)
- **Module `corporate`** (8 components — DATA_ACCESS_LAYER: 8)
- **Module `analytics`** (2 components — DATA_ACCESS_LAYER: 2)
- **Module `confirmation`** (1 components — DATA_ACCESS_LAYER: 1)
- **Module `starlight_help`** (1 components — MODULE: 1)

- **PushRegistration** (`zilencer/views.py`): DATA_ACCESS_LAYER (deps: AdvertiseRealmData, InstallationCountDataForAnalytics, Realm, RealmAuditLogDataForAnalytics, RealmCountDataForAnalytics, RealmDataForAnalytics (+3 more))
- **RemoteServerNotificationPayload** (`zilencer/views.py`): DATA_ACCESS_LAYER (deps: AdvertiseRealmData, InstallationCountDataForAnalytics, Realm, RealmAuditLogDataForAnalytics, RealmCountDataForAnalytics, RealmDataForAnalytics (+3 more))
- **SendE2EEPushNotificationPayload** (`zilencer/views.py`): DATA_ACCESS_LAYER (deps: AdvertiseRealmData, InstallationCountDataForAnalytics, Realm, RealmAuditLogDataForAnalytics, RealmCountDataForAnalytics, RealmDataForAnalytics (+3 more))
- **TestNotificationBasePayload** (`zilencer/views.py`): DATA_ACCESS_LAYER (deps: AdvertiseRealmData, InstallationCountDataForAnalytics, Realm, RealmAuditLogDataForAnalytics, RealmCountDataForAnalytics, RealmDataForAnalytics (+3 more))
- **TestNotificationPayload** (`zilencer/views.py`): DATA_ACCESS_LAYER (deps: AdvertiseRealmData, InstallationCountDataForAnalytics, Realm, RealmAuditLogDataForAnalytics, RealmCountDataForAnalytics, RealmDataForAnalytics (+3 more))
- **Confirmation** (`confirmation/models.py`): DATA_ACCESS_LAYER (deps: EmailChangeStatus, MultiuseInvite, PreregistrationRealm, PreregistrationUser, Realm, RealmCreationStatus (+1 more))
- **AddSubscriptionData** (`zerver/views/streams.py`): DATA_ACCESS_LAYER (deps: ChannelFolder, Stream, Subscription, UserGroup, UserTopic)
- **NarrowParameter** (`zerver/lib/narrow.py`): DATA_ACCESS_LAYER (deps: DirectMessageGroup, Realm, Recipient, Stream, Subscription)
- **SubscriptionPropertyChangeRequest** (`zerver/views/streams.py`): DATA_ACCESS_LAYER (deps: ChannelFolder, Stream, Subscription, UserGroup, UserTopic)
- **AbstractRemoteRealmBillingUser** (`zilencer/models.py`): DATA_ACCESS_LAYER (deps: AbstractPushDeviceToken, AbstractRealmAuditLog, BaseCount, Realm)
- **AbstractRemoteServerBillingUser** (`zilencer/models.py`): DATA_ACCESS_LAYER (deps: AbstractPushDeviceToken, AbstractRealmAuditLog, BaseCount, Realm)
- **AbstractScheduledJob** (`zerver/models/scheduled_jobs.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient, Stream)
- **ChannelEmailAddress** (`zerver/models/streams.py`): DATA_ACCESS_LAYER (deps: ChannelFolder, Realm, Recipient, UserGroup)
- **DefaultStream** (`zerver/models/streams.py`): DATA_ACCESS_LAYER (deps: ChannelFolder, Realm, Recipient, UserGroup)
- **DefaultStreamGroup** (`zerver/models/streams.py`): DATA_ACCESS_LAYER (deps: ChannelFolder, Realm, Recipient, UserGroup)
- **MissedMessageEmailAddress** (`zerver/models/scheduled_jobs.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient, Stream)
- **ProfileDataElement** (`zerver/views/users.py`): DATA_ACCESS_LAYER (deps: DeactivateUserActions, Realm, Service, Stream)
- **RemotePushDevice** (`zilencer/models.py`): DATA_ACCESS_LAYER (deps: AbstractPushDeviceToken, AbstractRealmAuditLog, BaseCount, Realm)
- **RemoteRealm** (`zilencer/models.py`): DATA_ACCESS_LAYER (deps: AbstractPushDeviceToken, AbstractRealmAuditLog, BaseCount, Realm)
- **RemoteZulipServer** (`zilencer/models.py`): DATA_ACCESS_LAYER (deps: AbstractPushDeviceToken, AbstractRealmAuditLog, BaseCount, Realm)
- **ScheduledMessage** (`zerver/models/scheduled_jobs.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient, Stream)
- **ScheduledMessageNotificationEmail** (`zerver/models/scheduled_jobs.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient, Stream)
- **Stream** (`zerver/models/streams.py`): DATA_ACCESS_LAYER (deps: ChannelFolder, Realm, Recipient, UserGroup)
- **Subscription** (`zerver/models/streams.py`): DATA_ACCESS_LAYER (deps: ChannelFolder, Realm, Recipient, UserGroup)
- **AbstractAttachment** (`zerver/models/messages.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient)
- **AbstractCustomerPlan** (`corporate/models/plans.py`): DATA_ACCESS_LAYER (deps: Customer, LicenseLedger, Realm)
- **AbstractEmoji** (`zerver/models/messages.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient)
- **AbstractMessage** (`zerver/models/messages.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient)
- **AbstractRealmAuditLog** (`zerver/models/realm_audit_logs.py`): DATA_ACCESS_LAYER (deps: ChannelFolder, Realm, Stream)
- **AbstractSubMessage** (`zerver/models/messages.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient)
- **AbstractUserMessage** (`zerver/models/messages.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient)
- **ArchiveTransaction** (`zerver/models/messages.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient)
- **Customer** (`corporate/models/customers.py`): DATA_ACCESS_LAYER (deps: Realm, RemoteRealm, RemoteZulipServer)
- **DeactivateUserActions** (`zerver/actions/message_delete.py`): DATA_ACCESS_LAYER (deps: Realm, Recipient, Stream)
- **ImageAttachment** (`zerver/models/messages.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient)
- **OnboardingUserMessage** (`zerver/models/messages.py`): DATA_ACCESS_LAYER (deps: Client, Realm, Recipient)
- **PresenceSequence** (`zerver/models/presence.py`): DATA_ACCESS_LAYER (deps: AbstractEmoji, Client, Realm)
- **TargetUsersData** (`zerver/views/user_settings.py`): DATA_ACCESS_LAYER (deps: Confirmation, EmailChangeStatus, UserBaseSettings)
- **TusEvent** (`zerver/views/tusd.py`): DATA_ACCESS_LAYER (deps: Confirmation, PreregistrationRealm, Realm)
- **TusHTTPRequest** (`zerver/views/tusd.py`): DATA_ACCESS_LAYER (deps: Confirmation, PreregistrationRealm, Realm)
- **TusHook** (`zerver/views/tusd.py`): DATA_ACCESS_LAYER (deps: Confirmation, PreregistrationRealm, Realm)
- **TusUpload** (`zerver/views/tusd.py`): DATA_ACCESS_LAYER (deps: Confirmation, PreregistrationRealm, Realm)
- **UserPresence** (`zerver/models/presence.py`): DATA_ACCESS_LAYER (deps: AbstractEmoji, Client, Realm)
- **BaseCount** (`analytics/models.py`): DATA_ACCESS_LAYER (deps: Realm, Stream)
- **DirectMessageGroup** (`zerver/models/recipients.py`): DATA_ACCESS_LAYER (deps: Stream, Subscription)
- **EmailChangeStatus** (`zerver/models/prereg_users.py`): DATA_ACCESS_LAYER (deps: Confirmation, Realm)
- **ExternalAuthID** (`zerver/models/users.py`): DATA_ACCESS_LAYER (deps: CustomProfileFieldValue, Realm)
- **FillState** (`analytics/models.py`): DATA_ACCESS_LAYER (deps: Realm, Stream)
- **GenericOutgoingWebhookService** (`zerver/lib/outgoing_webhook.py`): SERVICE (deps: Realm, Service)
- **MultiuseInvite** (`zerver/models/prereg_users.py`): DATA_ACCESS_LAYER (deps: Confirmation, Realm)
- **PreregistrationRealm** (`zerver/models/prereg_users.py`): DATA_ACCESS_LAYER (deps: Confirmation, Realm)
- **PreregistrationUser** (`zerver/models/prereg_users.py`): DATA_ACCESS_LAYER (deps: Confirmation, Realm)
- **RealmCreationStatus** (`zerver/models/prereg_users.py`): DATA_ACCESS_LAYER (deps: Confirmation, Realm)
- **RealmReactivationStatus** (`zerver/models/prereg_users.py`): DATA_ACCESS_LAYER (deps: Confirmation, Realm)
- **Recipient** (`zerver/models/recipients.py`): DATA_ACCESS_LAYER (deps: Stream, Subscription)
- **SlackOutgoingWebhookService** (`zerver/lib/outgoing_webhook.py`): SERVICE (deps: Realm, Service)
- **UserBaseSettings** (`zerver/models/users.py`): DATA_ACCESS_LAYER (deps: CustomProfileFieldValue, Realm)
- **UserTopic** (`zerver/models/user_topics.py`): DATA_ACCESS_LAYER (deps: Recipient, Stream)
- **ZulipSponsorshipRequest** (`corporate/models/sponsorships.py`): DATA_ACCESS_LAYER (deps: Customer, Realm)
- **AdvertiseRealmData** (`zerver/lib/remote_server.py`): DATA_ACCESS_LAYER (deps: Realm)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (37.34/100)
- **Technical Debt Score**: 62.66
- **Estimated Remediation Effort**: 1123.23h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=2.73, max_cc=350, duplication=90.34%, dead_code=246 |
| Dependency Health | `A` | 93.90 | 0.15 | dependencies=664, outdated=0, vulnerable=81, has_lockfile=True |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=2.94, max_cognitive=959, fitness_violations=11, oversized_files=25 |
| Pipeline Health | `F` | 45.00 | 0.15 | workflows=12, operational_antipatterns=19, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=956, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Confirmation -> EmailChangeStatus -> Confirmation)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Confirmation -> MultiuseInvite -> Confirmation)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Confirmation -> PreregistrationRealm -> Confirmation)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Confirmation -> PreregistrationUser -> Confirmation)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Confirmation -> RealmCreationStatus -> Confirmation)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Confirmation -> RealmReactivationStatus -> Confirmation)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Recipient -> Stream -> Recipient)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Recipient -> Subscription -> Recipient)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (90.34) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (959.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (350.0) exceeds policy threshold (20.0).

### Workspace Packages
- **starlight_help** (`starlight_help`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 664 | **Vulnerabilities**: 956 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22wc-j8c9-7gxg`** `filelock` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22wc-j8c9-7gxg`** `filelock` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-238p-pmpm-9mq7`** `katex` `0.17.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23j4-mw76-5v7h`** `scrapy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-248v-346w-9cwc`** `certifi` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-24c4-3p7v-29cm`** `aiohttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-24wv-mv5m-xv4h`** `redis` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2655-q453-22f9`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26w7-cxv4-gfx2`** `astro` `7.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27mf-ghqm-j3j8`** `aiohttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28qf-cpwq-vmc2`** `aiohttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-296w-6qhq-gf92`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `4.17.19` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29pr-6jr8-q5jm`** `sentry-sdk` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2f9m-qhxg-w5v5`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2f9x-5v75-3qv4`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2fqr-mr3j-6wp8`** `aiohttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g87-pp6c-29x5`** `aiohttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g95-wg33-c5x2`** `filelock` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g95-wg33-c5x2`** `filelock` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2gwj-7jmv-h26r`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2gx3-rcp4-g85q`** `pyjwt` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2hrw-hx67-34x6`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m34-jcjv-45xf`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2mcm-79hx-8fxw`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2p49-hgcm-8545`** `svgo` `4.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2q44-jvmf-fqjp`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2q44-jvmf-fqjp`** `django` `5.2.18` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2qfp-q593-8484`** `scrapy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2qm8-x737-gmw5`** `pyasn1` `0.6.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2qrf-pqgx-qh9v`** `twisted` `26.4.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2qvq-rjwj-gvw9`** `handlebars` `4.7.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2vrm-gr82-f7m5`** `aiohttp` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2w6w-674q-4c4q`** `handlebars` `4.7.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2wm5-q62r-hmrv`** `colord` `2.9.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-337x-4q8g-prc5`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-33mw-q7rj-mjwj`** `django` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3476-c5c2-fr73`** `twisted` `26.4.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-35jh-r3h4-6jhm`** `lodash` `4.17.19` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-376h-93r7-7g6f`** `astro` `7.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `PyGithub` `*` (PyPI, `pyproject.toml`)
- `aioapns` `*` (PyPI, `pyproject.toml`)
- `aioapns` `4.0` (PyPI, `uv.lock`)
- `aiohttp` `*` (PyPI, `pyproject.toml`)
- `aiohttp` `3.14.5` (PyPI, `uv.lock`)
- `aiosmtpd` `1.4.6` (PyPI, `pyproject.toml`)
- `aiosmtpd` `1.4.6` (PyPI, `uv.lock`)
- `altcha` `*` (PyPI, `pyproject.toml`)
- `altcha` `2.3.0` (PyPI, `uv.lock`)
- `annotated-types` `*` (PyPI, `pyproject.toml`)
- `annotated-types` `0.8.0` (PyPI, `uv.lock`)
- `anthropic` `*` (PyPI, `pyproject.toml`)
- `anthropic` `2.3.0` (PyPI, `uv.lock`)
- `asgiref` `*` (PyPI, `pyproject.toml`)
- `asgiref` `3.12.1` (PyPI, `uv.lock`)
- `atpublic` `8.0.1` (PyPI, `uv.lock`)
- `atpublic` `9.0.0` (PyPI, `pyproject.toml`)
- `backports-datetime-fromisoformat` `*` (PyPI, `pyproject.toml`)
- `backports-datetime-fromisoformat` `2.0.3` (PyPI, `uv.lock`)
- `beautifulsoup4` `*` (PyPI, `pyproject.toml`)
- `beautifulsoup4` `4.15.0` (PyPI, `uv.lock`)
- `black` `*` (PyPI, `pyproject.toml`)
- `black` `26.10.1` (PyPI, `uv.lock`)
- `boto3` `*` (PyPI, `pyproject.toml`)
- `boto3` `1.43.115` (PyPI, `uv.lock`)
- `boto3-stubs` `*` (PyPI, `pyproject.toml`)
- `boto3-stubs` `1.43.115` (PyPI, `uv.lock`)
- `certifi` `*` (PyPI, `pyproject.toml`)
- `certifi` `2026.10.19` (PyPI, `uv.lock`)
- `chardet` `*` (PyPI, `pyproject.toml`)
- ... (+634 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__oss_scanner[".oss-scanner"]:::atlasCategory
        mod_starlight_help["starlight_help"]:::atlasCategory
        mod_tools_ci["tools/ci"]:::atlasCategory
        mod_tools_setup_dev_vagrant_docker["tools/setup/dev-vagrant-docker"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__oss_scanner_Dockerfile[".oss-scanner/Dockerfile"]:::atlasWorkflow
        art_tools_ci_Dockerfile["tools/ci/Dockerfile"]:::atlasWorkflow
        art_tools_ci_Dockerfile_prod["tools/ci/Dockerfile.prod"]:::atlasWorkflow
        art_tools_setup_dev_vagrant_docker_Dockerfile["tools/setup/dev-vagrant-docker/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_production_suite_yml_production_build["production-suite.yml#production_build"]:::atlasJob
        job_zulip_ci_yml_tests["zulip-ci.yml#tests"]:::atlasJob
    end
    mod__oss_scanner -->|PACKAGED_BY| art__oss_scanner_Dockerfile
    mod_starlight_help -->|BUILT_BY| job_zulip_ci_yml_tests
    mod_tools_ci -->|BUILT_BY| job_production_suite_yml_production_build
    mod_tools_ci -->|BUILT_BY| job_zulip_ci_yml_tests
    mod_tools_ci -->|PACKAGED_BY| art_tools_ci_Dockerfile
    mod_tools_ci -->|PACKAGED_BY| art_tools_ci_Dockerfile_prod
    mod_tools_ci -->|PACKAGED_BY| art_tools_setup_dev_vagrant_docker_Dockerfile
    mod_tools_setup_dev_vagrant_docker -->|PACKAGED_BY| art_tools_setup_dev_vagrant_docker_Dockerfile
    art_tools_ci_Dockerfile -->|BUILT_BY| job_production_suite_yml_production_build
    art_tools_ci_Dockerfile -->|BUILT_BY| job_zulip_ci_yml_tests
    art_tools_ci_Dockerfile_prod -->|BUILT_BY| job_production_suite_yml_production_build
    art_tools_ci_Dockerfile_prod -->|BUILT_BY| job_zulip_ci_yml_tests
```

- `.oss-scanner` (code_module) --[PACKAGED_BY]--> `.oss-scanner/Dockerfile` (container)
- `starlight_help` (code_module) --[BUILT_BY]--> `zulip-ci.yml#tests` (ci_job)
- `tools/ci` (code_module) --[BUILT_BY]--> `production-suite.yml#production_build` (ci_job)
- `tools/ci` (code_module) --[BUILT_BY]--> `zulip-ci.yml#tests` (ci_job)
- `tools/ci` (code_module) --[PACKAGED_BY]--> `tools/ci/Dockerfile` (container)
- `tools/ci` (code_module) --[PACKAGED_BY]--> `tools/ci/Dockerfile.prod` (container)
- `tools/ci` (code_module) --[PACKAGED_BY]--> `tools/setup/dev-vagrant-docker/Dockerfile` (container)
- `tools/setup/dev-vagrant-docker` (code_module) --[PACKAGED_BY]--> `tools/setup/dev-vagrant-docker/Dockerfile` (container)
- `tools/ci/Dockerfile` (container) --[BUILT_BY]--> `production-suite.yml#production_build` (ci_job)
- `tools/ci/Dockerfile` (container) --[BUILT_BY]--> `zulip-ci.yml#tests` (ci_job)
- `tools/ci/Dockerfile.prod` (container) --[BUILT_BY]--> `production-suite.yml#production_build` (ci_job)
- `tools/ci/Dockerfile.prod` (container) --[BUILT_BY]--> `zulip-ci.yml#tests` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — zulip/zulip
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["zulip/zulip (12 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (5 workflows · 10 jobs)"]
    direction TB
    subgraph sg_wf_1_API_Documentation_Update_Check["API Documentation Update Check (2 jobs)"]
      direction TB
      wf_1_API_Documentation_Update_Check(["Trigger: API Documentation Update Check"]):::atlasWorkflow
      job_1_check_feature_level_updated["check-feature-level-updated"]:::atlasJob
      job_1_notify_if_api_docs_changed["notify-if-api-docs-changed"]:::atlasJob
      wf_1_API_Documentation_Update_Check --> job_1_check_feature_level_updated
      job_1_check_feature_level_updated --> job_1_notify_if_api_docs_changed
    end
    pipeline_root --> wf_1_API_Documentation_Update_Check
    subgraph sg_wf_5_Zulip_production_suite["Zulip production suite (4 jobs)"]
      direction TB
      wf_5_Zulip_production_suite(["Trigger: Zulip production suite"]):::atlasWorkflow
      job_5_production_build["production_build"]:::atlasJob
      job_5_production_install["production_install"]:::atlasJob
      job_5_production_upgrade["production_upgrade"]:::atlasJob
      wf_5_Zulip_production_suite --> job_5_production_build
      job_5_production_build --> job_5_production_install
      job_5_production_build --> job_5_production_upgrade
    end
    pipeline_root --> wf_5_Zulip_production_suite
    subgraph sg_wf_10_Zulip_CI["Zulip CI (2 jobs)"]
      direction TB
      wf_10_Zulip_CI(["Trigger: Zulip CI"]):::atlasWorkflow
      job_10_tests["tests"]:::atlasJob
      job_10_required_jobs["required-jobs"]:::atlasJob
      wf_10_Zulip_CI --> job_10_tests
      job_10_tests --> job_10_required_jobs
    end
    pipeline_root --> wf_10_Zulip_CI
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Agent_and_workflow_file_changes["Agent and workflow file changes (1 jobs)"]
      direction TB
      wf_0_Agent_and_workflow_file_changes(["Trigger: Agent and workflow file changes"]):::atlasWorkflow
      job_0_warn_about_agent_and_workflow_changes["warn-about-agent-and-workflow-changes"]:::atlasJob
      wf_0_Agent_and_workflow_file_changes --> job_0_warn_about_agent_and_workflow_changes
    end
    pipeline_root --> wf_0_Agent_and_workflow_file_changes
    subgraph sg_wf_4_Commit_message_lint["Commit message lint (1 jobs)"]
      direction TB
      wf_4_Commit_message_lint(["Trigger: Commit message lint"]):::atlasWorkflow
      job_4_gitlint["gitlint"]:::atlasJob
      wf_4_Commit_message_lint --> job_4_gitlint
    end
    pipeline_root --> wf_4_Commit_message_lint
    subgraph sg_wf_6_Translation_file_changes["Translation file changes (1 jobs)"]
      direction TB
      wf_6_Translation_file_changes(["Trigger: Translation file changes"]):::atlasWorkflow
      job_6_warn_about_direct_edits["warn-about-direct-edits"]:::atlasJob
      wf_6_Translation_file_changes --> job_6_warn_about_direct_edits
    end
    pipeline_root --> wf_6_Translation_file_changes
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_8_Update_one_click_apps["Update one click apps (1 jobs)"]
      direction TB
      wf_8_Update_one_click_apps(["Trigger: Update one click apps"]):::atlasWorkflow
      job_8_update_digitalocean_oneclick_app["update-digitalocean-oneclick-app"]:::atlasJob
      wf_8_Update_one_click_apps --> job_8_update_digitalocean_oneclick_app
    end
    pipeline_root --> wf_8_Update_one_click_apps
    subgraph sg_wf_11_Notify_of_issues_resolved_in_latest_Zulip_Cloud_deploy["Notify of issues resolved in latest Zulip Cloud deploy (2 jobs)"]
      direction TB
      wf_11_Notify_of_issues_resolved_in_latest_Zulip_Cloud_deploy(["Trigger: Notify of issues resolved in latest Zulip Cloud deploy"]):::atlasWorkflow
      job_11_build_messages["build-messages"]:::atlasJob
      job_11_send_messages["send-messages"]:::atlasJob
      wf_11_Notify_of_issues_resolved_in_latest_Zulip_Cloud_deploy --> job_11_build_messages
      job_11_build_messages --> job_11_send_messages
    end
    pipeline_root --> wf_11_Notify_of_issues_resolved_in_latest_Zulip_Cloud_deploy
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_2_Auto_add_general_area_label["Auto add general area label (1 jobs)"]
      direction TB
      wf_2_Auto_add_general_area_label(["Trigger: Auto add general area label"]):::atlasWorkflow
      job_2_add_general_label["add-general-label"]:::atlasJob
      wf_2_Auto_add_general_area_label --> job_2_add_general_label
    end
    pipeline_root --> wf_2_Auto_add_general_area_label
  end
  subgraph sg_grp_4_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_9_GitHub_Actions_Security_Analysis_with_zizmor["GitHub Actions Security Analysis with zizmor (1 jobs)"]
      direction TB
      wf_9_GitHub_Actions_Security_Analysis_with_zizmor(["Trigger: GitHub Actions Security Analysis with zizmor"]):::atlasWorkflow
      job_9_zizmor["zizmor"]:::atlasJob
      wf_9_GitHub_Actions_Security_Analysis_with_zizmor --> job_9_zizmor
    end
    pipeline_root --> wf_9_GitHub_Actions_Security_Analysis_with_zizmor
  end
  wf_more["+2 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
