---
title: Architecture — nextcloud/user_oidc
description: Arc42 and Pipeline report for nextcloud/user_oidc
---

# Repository Architecture Analysis: nextcloud/user_oidc

## Metadata
- **SHA**: `aa39e47038f9ebe9800613c958878e60447169a6`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 112
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 112
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Symfony
- **import_edges**: 0 entry(ies)
- **loc**: 13012
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 9167
- **test_file_count**: 33

# Architecture: nextcloud/user_oidc

## Context
- **Repository**: `nextcloud/user_oidc`
- **SHA**: `aa39e47038f9ebe9800613c958878e60447169a6`
- **Ecosystem**: PHP
- **Framework**: Symfony

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/user_oidc
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["nextcloud/user_oidc (112 components)"]):::atlasRoot
    subgraph sg_dir_0_lib["lib (78)"]
      direction TB
      dir_0_lib["lib (78)"]:::atlasCategory
      sub_0_0_Migration["Migration (16)"]:::atlasWorkflow
      dir_0_lib --> sub_0_0_Migration
      sub_0_1_Service["Service (12)"]:::atlasWorkflow
      dir_0_lib --> sub_0_1_Service
      sub_0_2_Db["Db (8)"]:::atlasWorkflow
      dir_0_lib --> sub_0_2_Db
      sub_0_more["+14 more submodules (42)"]:::atlasMore
      dir_0_lib --> sub_0_more
    end
    repo_root --> dir_0_lib
    subgraph sg_dir_1_tests["tests (28)"]
      direction TB
      dir_1_tests["tests (28)"]:::atlasCategory
      sub_1_0_unit["unit (14)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_unit
      sub_1_1_stubs["stubs (12)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1_stubs
      sub_1_2__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_tests --> sub_1_2__module_root_
      sub_1_more["+1 more submodules (1)"]:::atlasMore
      dir_1_tests --> sub_1_more
    end
    repo_root --> dir_1_tests
    dir_2_templates["templates (3)"]:::atlasCategory
    repo_root --> dir_2_templates
    dir_3__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_3__root_
    dir_4_appinfo["appinfo (1)"]:::atlasCategory
    repo_root --> dir_4_appinfo
    dir_other_modules["+1 more modules (1)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 112 across 6 module group(s):

- **Module `lib`** (78 components — module: 78)
- **Module `tests`** (28 components — module: 28)
- **Module `templates`** (3 components — module: 3)
- **Module `(root)`** (1 components — module: 1)
- **Module `appinfo`** (1 components — module: 1)
- **Module `scripts`** (1 components — module: 1)

- **.php-cs-fixer.dist** (`.php-cs-fixer.dist.php`): module
- **AdminSettings** (`lib/Settings/AdminSettings.php`): module
- **AlternativeLogin** (`lib/AlternativeLogin/AlternativeLogin.php`): module
- **AlternativeLoginProvider** (`lib/AlternativeLogin/AlternativeLoginProvider.php`): module
- **ApiController** (`lib/Controller/ApiController.php`): module
- **Application** (`lib/AppInfo/Application.php`): module
- **AttributeMappedEvent** (`lib/Event/AttributeMappedEvent.php`): module
- **AuditLogger** (`lib/AuditLog/AuditLogger.php`): module
- **Backend** (`lib/User/Backend.php`): module
- **BackendTest** (`tests/unit/User/BackendTest.php`): module
- **BaseOidcController** (`lib/Controller/BaseOidcController.php`): module
- **CleanupSessions** (`lib/Cron/CleanupSessions.php`): module
- **DeleteProvider** (`lib/Command/DeleteProvider.php`): module
- **DiscoveryService** (`lib/Service/DiscoveryService.php`): module
- **DiscoveryServiceTest** (`tests/unit/Service/DiscoveryServiceTest.php`): module
- **ExchangedTokenRequestedEvent** (`lib/Event/ExchangedTokenRequestedEvent.php`): module
- **ExchangedTokenRequestedListener** (`lib/Listener/ExchangedTokenRequestedListener.php`): module
- **ExternalTokenRequestedEvent** (`lib/Event/ExternalTokenRequestedEvent.php`): module
- **ExternalTokenRequestedListener** (`lib/Listener/ExternalTokenRequestedListener.php`): module
- **GetExternalTokenFailedException** (`lib/Exception/GetExternalTokenFailedException.php`): module
- **HttpClientHelper** (`lib/Helper/HttpClientHelper.php`): module
- **HttpClientHelperTest** (`tests/unit/Helper/HttpClientHelperTest.php`): module
- **IBearerTokenValidator** (`lib/User/Validator/IBearerTokenValidator.php`): module
- **ID4MeService** (`lib/Service/ID4MeService.php`): module
- **IProvisioningStrategy** (`lib/User/Provisioning/IProvisioningStrategy.php`): module
- **Id4Me** (`lib/Db/Id4Me.php`): module
- **Id4MeMapper** (`lib/Db/Id4MeMapper.php`): module
- **Id4meController** (`lib/Controller/Id4meController.php`): module
- **IdServiceTest** (`tests/unit/Service/IdServiceTest.php`): module
- **InternalTokenRequestedEvent** (`lib/Event/InternalTokenRequestedEvent.php`): module
- **InternalTokenRequestedListener** (`lib/Listener/InternalTokenRequestedListener.php`): module
- **JweService** (`lib/Service/JweService.php`): module
- **JweServiceTest** (`tests/unit/Service/JweServiceTest.php`): module
- **JwkService** (`lib/Service/JwkService.php`): module
- **JwkServiceTest** (`tests/unit/Service/JwkServiceTest.php`): module
- **LdapService** (`lib/Service/LdapService.php`): module
- **ListProviders** (`lib/Command/ListProviders.php`): module
- **LocalIdService** (`lib/Service/LocalIdService.php`): module
- **LoginController** (`lib/Controller/LoginController.php`): module
- **OIDCService** (`lib/Service/OIDCService.php`): module
- **OIDCServiceTest** (`tests/unit/Service/OIDCServiceTest.php`): module
- **OcsApiController** (`lib/Controller/OcsApiController.php`): module
- **Operation** (`lib/AuditLog/Operation.php`): module
- **Provider** (`lib/Db/Provider.php`): module
- **ProviderMapper** (`lib/Db/ProviderMapper.php`): module
- **ProviderService** (`lib/Service/ProviderService.php`): module
- **ProviderServiceTest** (`tests/unit/Service/ProviderServiceTest.php`): module
- **ProvisioningService** (`lib/Service/ProvisioningService.php`): module
- **ProvisioningServiceTest** (`tests/unit/Service/ProvisioningServiceTest.php`): module
- **RequestClassificationService** (`lib/Service/RequestClassificationService.php`): module
- **RequestClassificationServiceTest** (`tests/unit/Service/RequestClassificationServiceTest.php`): module
- **ResponseDefinitions** (`lib/ResponseDefinitions.php`): module
- **Section** (`lib/Settings/Section.php`): module
- **SelfEncodedTokenProvisioning** (`lib/User/Provisioning/SelfEncodedTokenProvisioning.php`): module
- **SelfEncodedValidator** (`lib/User/Validator/SelfEncodedValidator.php`): module
- **Session** (`lib/Db/Session.php`): module
- **SessionMapper** (`lib/Db/SessionMapper.php`): module
- **SettingsController** (`lib/Controller/SettingsController.php`): module
- **SettingsService** (`lib/Service/SettingsService.php`): module
- **SettingsServiceTest** (`tests/unit/Service/SettingsServiceTest.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.37/100)
- **Technical Debt Score**: 39.63
- **Estimated Remediation Effort**: 68.41h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 99.12 | 0.15 | dependencies=1245, outdated=0, vulnerable=22, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=15, operational_antipatterns=29, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=22, secrets=3, pipeline_security_findings=6 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1245 | **Vulnerabilities**: 22 | **Secrets**: 3

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `2.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2wm5-q62r-hmrv`** `colord` `2.9.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2x45-7fc3-mxwq`** `firebase/php-jwt` `7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.21.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-474x-hrwr-fgx4`** `fast-xml-parser` `4.5.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-477h-4r7f-fvrx`** `pbkdf2` `3.1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7cfw-w2rf-f3jc`** `fast-xml-parser` `4.5.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3ch-rx76-35fx`** `vue-template-compiler` `2.7.16` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3ch-rx76-35fx`** `vue-template-compiler` `2.7.16` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/ja.js:13` (`"Failed to decrypt the ID4ME provider client secret" : "ID4M***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `l10n/ja.json:11` (`"Failed to decrypt the ID4ME provider client secret" : "ID4M***REDACTED***",`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/unit/Service/JwkServiceTest.php:62` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `bamarni/composer-bin-plugin` `1.4` (composer, `composer.json`)
- `coenjacobs/mozart` `1.2` (composer, `vendor-bin/mozart/composer.json`)
- `firebase/php-jwt` `7` (composer, `composer.json`)
- `id4me/id4me-rp` `1.2` (composer, `composer.json`)
- `spomky-labs/aes-key-wrap` `7.0` (composer, `composer.json`)
- `web-token/jwt-library` `4.1` (composer, `composer.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package.json`)
- `@nextcloud/babel-config` `1.3.0` (npm, `package-lock.json`)
- `@nextcloud/babel-config` `1.3.0` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.1` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/dialogs` `7.5.0` (npm, `package-lock.json`)
- `@nextcloud/dialogs` `7.5.0` (npm, `package.json`)
- `@nextcloud/eslint-config` `8.4.2` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `8.4.2` (npm, `package.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package.json`)
- `@nextcloud/logger` `3.0.2` (npm, `package.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package-lock.json`)
- `@nextcloud/password-confirmation` `6.2.1` (npm, `package-lock.json`)
- `@nextcloud/password-confirmation` `6.2.1` (npm, `package.json`)
- `@nextcloud/router` `3.0.1` (npm, `package.json`)
- `@nextcloud/router` `3.2.0` (npm, `package-lock.json`)
- `@nextcloud/stylelint-config` `3.2.2` (npm, `package-lock.json`)
- `@nextcloud/stylelint-config` `3.2.2` (npm, `package.json`)
- `@nextcloud/vue` `9.15.0` (npm, `package-lock.json`)
- `@nextcloud/vue` `9.15.0` (npm, `package.json`)
- `@nextcloud/webpack-vue-config` `7.1.0` (npm, `package-lock.json`)
- `@nextcloud/webpack-vue-config` `7.1.0` (npm, `package.json`)
- ... (+1215 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_tests["tests"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_tests_docker_compose_integration_yml["tests/docker-compose.integration.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_integration_yml_integration["integration.yml#integration"]:::atlasJob
    end
    mod_tests -->|BUILT_BY| job_integration_yml_integration
    mod_tests -->|PACKAGED_BY| art_tests_docker_compose_integration_yml
    art_tests_docker_compose_integration_yml -->|BUILT_BY| job_integration_yml_integration
```

- `tests` (code_module) --[BUILT_BY]--> `integration.yml#integration` (ci_job)
- `tests` (code_module) --[PACKAGED_BY]--> `tests/docker-compose.integration.yml` (container)
- `tests/docker-compose.integration.yml` (container) --[BUILT_BY]--> `integration.yml#integration` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/user_oidc
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/user_oidc (15 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (9 workflows · 16 jobs)"]
    direction TB
    subgraph sg_wf_3_Integration_tests["Integration tests (1 jobs)"]
      direction TB
      wf_3_Integration_tests(["Trigger: Integration tests"]):::atlasWorkflow
      job_3_integration["integration"]:::atlasJob
      wf_3_Integration_tests --> job_3_integration
    end
    pipeline_root --> wf_3_Integration_tests
    subgraph sg_wf_4_Lint_eslint["Lint eslint (3 jobs)"]
      direction TB
      wf_4_Lint_eslint(["Trigger: Lint eslint"]):::atlasWorkflow
      job_4_changes["changes"]:::atlasJob
      job_4_lint["lint"]:::atlasJob
      job_4_summary["summary"]:::atlasJob
      wf_4_Lint_eslint --> job_4_changes
      job_4_changes --> job_4_lint
      job_4_changes --> job_4_summary
      job_4_lint --> job_4_summary
    end
    pipeline_root --> wf_4_Lint_eslint
    subgraph sg_wf_5_Lint["Lint (4 jobs)"]
      direction TB
      wf_5_Lint(["Trigger: Lint"]):::atlasWorkflow
      job_5_php["php"]:::atlasJob
      job_5_php_cs_fixer["php-cs-fixer"]:::atlasJob
      job_5_node["node"]:::atlasJob
      wf_5_Lint --> job_5_php
      wf_5_Lint --> job_5_php_cs_fixer
      wf_5_Lint --> job_5_node
    end
    pipeline_root --> wf_5_Lint
    subgraph sg_wf_6_Build_Javascript["Build Javascript (3 jobs)"]
      direction TB
      wf_6_Build_Javascript(["Trigger: Build Javascript"]):::atlasWorkflow
      job_6_changes["changes"]:::atlasJob
      job_6_build["build"]:::atlasJob
      job_6_summary["summary"]:::atlasJob
      wf_6_Build_Javascript --> job_6_changes
      job_6_changes --> job_6_build
      job_6_changes --> job_6_summary
      job_6_build --> job_6_summary
    end
    pipeline_root --> wf_6_Build_Javascript
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_Build_and_publish_app_release["Build and publish app release (1 jobs)"]
      direction TB
      wf_0_Build_and_publish_app_release(["Trigger: Build and publish app release"]):::atlasWorkflow
      job_0_build_and_publish["build_and_publish"]:::atlasJob
      wf_0_Build_and_publish_app_release --> job_0_build_and_publish
    end
    pipeline_root --> wf_0_Build_and_publish_app_release
    subgraph sg_wf_11_Notify_release_relay_on_release["Notify release-relay on release (1 jobs)"]
      direction TB
      wf_11_Notify_release_relay_on_release(["Trigger: Notify release-relay on release"]):::atlasWorkflow
      job_11_notify["notify"]:::atlasJob
      wf_11_Notify_release_relay_on_release --> job_11_notify
    end
    pipeline_root --> wf_11_Notify_release_relay_on_release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_13_Update_workflows["Update workflows (1 jobs)"]
      direction TB
      wf_13_Update_workflows(["Trigger: Update workflows"]):::atlasWorkflow
      job_13_dispatch["dispatch"]:::atlasJob
      wf_13_Update_workflows --> job_13_dispatch
    end
    pipeline_root --> wf_13_Update_workflows
    subgraph sg_wf_14_Update_nextcloud_ocp["Update nextcloud/ocp (1 jobs)"]
      direction TB
      wf_14_Update_nextcloud_ocp(["Trigger: Update nextcloud/ocp"]):::atlasWorkflow
      job_14_update_nextcloud_ocp["update-nextcloud-ocp"]:::atlasJob
      wf_14_Update_nextcloud_ocp --> job_14_update_nextcloud_ocp
    end
    pipeline_root --> wf_14_Update_nextcloud_ocp
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Auto_approve_Dependabot_PRs["Auto approve Dependabot PRs (1 jobs)"]
      direction TB
      wf_1_Auto_approve_Dependabot_PRs(["Trigger: Auto approve Dependabot PRs"]):::atlasWorkflow
      job_1_auto_approve_merge["auto-approve-merge"]:::atlasJob
      wf_1_Auto_approve_Dependabot_PRs --> job_1_auto_approve_merge
    end
    pipeline_root --> wf_1_Auto_approve_Dependabot_PRs
    subgraph sg_wf_2_Block_fixup_and_squash_commits["Block fixup and squash commits (1 jobs)"]
      direction TB
      wf_2_Block_fixup_and_squash_commits(["Trigger: Block fixup and squash commits"]):::atlasWorkflow
      job_2_commit_message_check["commit-message-check"]:::atlasJob
      wf_2_Block_fixup_and_squash_commits --> job_2_commit_message_check
    end
    pipeline_root --> wf_2_Block_fixup_and_squash_commits
  end
  wf_more["+5 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
