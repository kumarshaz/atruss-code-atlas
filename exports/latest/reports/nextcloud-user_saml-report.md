---
title: Architecture — nextcloud/user_saml
description: Arc42 and Pipeline report for nextcloud/user_saml
---

# Repository Architecture Analysis: nextcloud/user_saml

## Metadata
- **SHA**: `d61bb3c9c3e91169b8546159618cac652ad6c676`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 101
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 101
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: PHP Composer
- **import_edges**: 0 entry(ies)
- **loc**: 12916
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 9055
- **test_file_count**: 42

# Architecture: nextcloud/user_saml

## Context
- **Repository**: `nextcloud/user_saml`
- **SHA**: `d61bb3c9c3e91169b8546159618cac652ad6c676`
- **Ecosystem**: PHP
- **Framework**: PHP Composer

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/user_saml
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["nextcloud/user_saml (101 components)"]):::atlasRoot
    subgraph sg_dir_0_lib["lib (56)"]
      direction TB
      dir_0_lib["lib (56)"]:::atlasCategory
      sub_0_0_Command["Command (9)"]:::atlasWorkflow
      dir_0_lib --> sub_0_0_Command
      sub_0_1_Migration["Migration (8)"]:::atlasWorkflow
      dir_0_lib --> sub_0_1_Migration
      sub_0_2__module_root_["(module root) (7)"]:::atlasWorkflow
      dir_0_lib --> sub_0_2__module_root_
      sub_0_more["+15 more submodules (32)"]:::atlasMore
      dir_0_lib --> sub_0_more
    end
    repo_root --> dir_0_lib
    subgraph sg_dir_1_tests["tests (34)"]
      direction TB
      dir_1_tests["tests (34)"]:::atlasCategory
      sub_1_0_unit["unit (22)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_unit
      sub_1_1_stubs["stubs (11)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1_stubs
      sub_1_2_integration["integration (1)"]:::atlasWorkflow
      dir_1_tests --> sub_1_2_integration
    end
    repo_root --> dir_1_tests
    dir_2_templates["templates (6)"]:::atlasCategory
    repo_root --> dir_2_templates
    dir_3__root_["(root) (4)"]:::atlasCategory
    repo_root --> dir_3__root_
    dir_4_appinfo["appinfo (1)"]:::atlasCategory
    repo_root --> dir_4_appinfo
```

## Component Details

Showing top 60 representative components out of 101 across 5 module group(s):

- **Module `lib`** (56 components — module: 56)
- **Module `tests`** (34 components — module: 34)
- **Module `templates`** (6 components — module: 6)
- **Module `(root)`** (4 components — module: 4)
- **Module `appinfo`** (1 components — module: 1)

- **.php-cs-fixer.dist** (`.php-cs-fixer.dist.php`): module
- **Admin** (`lib/Settings/Admin.php`): module
- **AdminTest** (`tests/unit/Settings/AdminTest.php`): module
- **AlternativeLogin** (`lib/AlternativeLogin/AlternativeLogin.php`): module
- **AlternativeLoginProvider** (`lib/AlternativeLogin/AlternativeLoginProvider.php`): module
- **Application** (`lib/AppInfo/Application.php`): module
- **ApplicationTest** (`tests/unit/AppInfo/ApplicationTest.php`): module
- **AuditLogger** (`lib/AuditLog/AuditLogger.php`): module
- **AuditLoggerTest** (`tests/unit/AuditLog/AuditLoggerTest.php`): module
- **CleanSessionData** (`lib/Jobs/CleanSessionData.php`): module
- **CleanupRemovedConfig** (`lib/Migration/CleanupRemovedConfig.php`): module
- **ConfigCreate** (`lib/Command/ConfigCreate.php`): module
- **ConfigDelete** (`lib/Command/ConfigDelete.php`): module
- **ConfigGet** (`lib/Command/ConfigGet.php`): module
- **ConfigSet** (`lib/Command/ConfigSet.php`): module
- **ConfigValidate** (`lib/Command/ConfigValidate.php`): module
- **ConfigValidateTest** (`tests/unit/Command/ConfigValidateTest.php`): module
- **ConfigurationsEntity** (`lib/Db/ConfigurationsEntity.php`): module
- **ConfigurationsMapper** (`lib/Db/ConfigurationsMapper.php`): module
- **CookieLoginEventListener** (`lib/Listener/CookieLoginEventListener.php`): module
- **DavPlugin** (`lib/DavPlugin.php`): module
- **DavPluginTest** (`tests/unit/DavPluginTest.php`): module
- **FeatureContext** (`tests/integration/features/bootstrap/FeatureContext.php`): module
- **GetMetadata** (`lib/Command/GetMetadata.php`): module
- **GetMetadataTest** (`tests/unit/Command/GetMetadataTest.php`): module
- **GroupBackend** (`lib/GroupBackend.php`): module
- **GroupBackendTest** (`tests/unit/GroupBackendTest.php`): module
- **GroupManager** (`lib/GroupManager.php`): module
- **GroupManagerTest** (`tests/unit/GroupManagerTest.php`): module
- **GroupMigration** (`lib/Service/GroupMigration.php`): module
- **GroupMigrationCopyIncomplete** (`lib/Command/GroupMigrationCopyIncomplete.php`): module
- **GroupMigrationManual** (`lib/Command/GroupMigrationManual.php`): module
- **GroupMigrationTest** (`tests/unit/Service/GroupMigrationTest.php`): module
- **GroupNotFoundException** (`lib/Exceptions/GroupNotFoundException.php`): module
- **LoadAdditionalScriptsListener** (`lib/Listener/LoadAdditionalScriptsListener.php`): module
- **LoginEventListener** (`lib/Listener/LoginEventListener.php`): module
- **LoginPostTemplateTest** (`tests/unit/Template/LoginPostTemplateTest.php`): module
- **MigrateGroups** (`lib/Jobs/MigrateGroups.php`): module
- **NoUserFoundException** (`lib/Exceptions/NoUserFoundException.php`): module
- **NonMigratableGroupException** (`lib/Exceptions/NonMigratableGroupException.php`): module
- **OnlyLoggedInMiddleware** (`lib/Middleware/OnlyLoggedInMiddleware.php`): module
- **OnlyLoggedInMiddlewareTest** (`tests/unit/Middleware/OnlyLoggedInMiddlewareTest.php`): module
- **OnlyUnauthenticatedUsers** (`lib/Attributes/OnlyUnauthenticatedUsers.php`): module
- **Operation** (`lib/AuditLog/Operation.php`): module
- **ProviderListingService** (`lib/Service/ProviderListingService.php`): module
- **ProviderListingServiceTest** (`tests/unit/Service/ProviderListingServiceTest.php`): module
- **RememberLocalGroupsForPotentialMigrations** (`lib/Migration/RememberLocalGroupsForPotentialMigrations.php`): module
- **SAMLController** (`lib/Controller/SAMLController.php`): module
- **SAMLControllerTest** (`tests/unit/Controller/SAMLControllerTest.php`): module
- **SAMLSettings** (`lib/SAMLSettings.php`): module
- **SAMLSettingsTest** (`tests/unit/SAMLSettingsTest.php`): module
- **SabrePluginEventListener** (`lib/Listener/SabrePluginEventListener.php`): module
- **Section** (`lib/Settings/Section.php`): module
- **SectionTest** (`tests/unit/Settings/SectionTest.php`): module
- **SessionData** (`lib/Db/SessionData.php`): module
- **SessionData** (`lib/Model/SessionData.php`): module
- **SessionDataMapper** (`lib/Db/SessionDataMapper.php`): module
- **SessionService** (`lib/Service/SessionService.php`): module
- **SettingsController** (`lib/Controller/SettingsController.php`): module
- **SystemReportSection** (`lib/Support/SystemReportSection.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.33/100)
- **Technical Debt Score**: 39.67
- **Estimated Remediation Effort**: 98.92h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 98.84 | 0.15 | dependencies=909, outdated=0, vulnerable=21, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=16, operational_antipatterns=44, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=31, secrets=9, pipeline_security_findings=7 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 909 | **Vulnerabilities**: 31 | **Secrets**: 9

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-26pv-57r2-4g6r`** `axios` `1.20.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2x45-7fc3-mxwq`** `firebase/php-jwt` `7.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-477h-4r7f-fvrx`** `pbkdf2` `3.1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5j8p-438x-rgg5`** `onelogin/php-saml` `4.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6746-99mh-37fc`** `axios` `1.20.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67xj-gfww-g738`** `postcss-selector-parser` `7.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `9.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.5.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.5.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/integration/features/Shibboleth.feature:13` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/integration/features/Shibboleth.feature:53` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/integration/features/Shibboleth.feature:91` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/integration/features/Shibboleth.feature:145` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/integration/features/Shibboleth.feature:213` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/integration/features/Shibboleth.feature:346` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/integration/features/Shibboleth.feature:426` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/integration/features/Shibboleth.feature:511` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `tests/integration/features/Shibboleth.feature:598` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `bamarni/composer-bin-plugin` `1.8` (composer, `composer.json`)
- `firebase/php-jwt` `7.0` (composer, `composer.json`)
- `humbug/php-scoper` `0.18.7` (composer, `vendor-bin/php-scoper/composer.json`)
- `onelogin/php-saml` `4.2` (composer, `composer.json`)
- `@nextcloud/axios` `2.5.2` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.5.2` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package.json`)
- `@nextcloud/dialogs` `7.3.0` (npm, `package-lock.json`)
- `@nextcloud/dialogs` `7.3.0` (npm, `package.json`)
- `@nextcloud/eslint-config` `9.0.0-rc.5` (npm, `package.json`)
- `@nextcloud/eslint-config` `9.0.0-rc.8` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package.json`)
- `@nextcloud/l10n` `3.4.1` (npm, `package-lock.json`)
- `@nextcloud/l10n` `3.4.1` (npm, `package.json`)
- `@nextcloud/password-confirmation` `6.0.3` (npm, `package-lock.json`)
- `@nextcloud/password-confirmation` `6.0.3` (npm, `package.json`)
- `@nextcloud/router` `3.1.0` (npm, `package-lock.json`)
- `@nextcloud/router` `3.1.0` (npm, `package.json`)
- `@nextcloud/stylelint-config` `3.2.1` (npm, `package-lock.json`)
- `@nextcloud/stylelint-config` `3.2.1` (npm, `package.json`)
- `@nextcloud/vite-config` `2.5.2` (npm, `package.json`)
- `@nextcloud/vite-config` `2.5.4` (npm, `package-lock.json`)
- `@nextcloud/vue` `9.4.0` (npm, `package.json`)
- `@nextcloud/vue` `9.5.0` (npm, `package-lock.json`)
- `@vue/compiler-sfc` `3.5.25` (npm, `package.json`)
- `@vue/compiler-sfc` `3.5.44` (npm, `package-lock.json`)
- `@vue/tsconfig` `0.8.1` (npm, `package-lock.json`)
- `@vue/tsconfig` `0.8.1` (npm, `package.json`)
- ... (+879 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/user_saml
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/user_saml (16 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (11 workflows · 31 jobs)"]
    direction TB
    subgraph sg_wf_3_Integration_tests["Integration tests (3 jobs)"]
      direction TB
      wf_3_Integration_tests(["Trigger: Integration tests"]):::atlasWorkflow
      job_3_changes["changes"]:::atlasJob
      job_3_integration["integration"]:::atlasJob
      job_3_summary["summary"]:::atlasJob
      wf_3_Integration_tests --> job_3_changes
      wf_3_Integration_tests --> job_3_integration
      job_3_changes --> job_3_summary
      job_3_integration --> job_3_summary
    end
    pipeline_root --> wf_3_Integration_tests
    subgraph sg_wf_8_PHPUnit_MySQL["PHPUnit MySQL (4 jobs)"]
      direction TB
      wf_8_PHPUnit_MySQL(["Trigger: PHPUnit MySQL"]):::atlasWorkflow
      job_8_matrix["matrix"]:::atlasJob
      job_8_changes["changes"]:::atlasJob
      job_8_phpunit_mysql["phpunit-mysql"]:::atlasJob
      wf_8_PHPUnit_MySQL --> job_8_matrix
      wf_8_PHPUnit_MySQL --> job_8_changes
      job_8_changes --> job_8_phpunit_mysql
      job_8_matrix --> job_8_phpunit_mysql
    end
    pipeline_root --> wf_8_PHPUnit_MySQL
    subgraph sg_wf_9_PHPUnit_OCI["PHPUnit OCI (4 jobs)"]
      direction TB
      wf_9_PHPUnit_OCI(["Trigger: PHPUnit OCI"]):::atlasWorkflow
      job_9_matrix["matrix"]:::atlasJob
      job_9_changes["changes"]:::atlasJob
      job_9_phpunit_oci["phpunit-oci"]:::atlasJob
      wf_9_PHPUnit_OCI --> job_9_matrix
      wf_9_PHPUnit_OCI --> job_9_changes
      job_9_changes --> job_9_phpunit_oci
      job_9_matrix --> job_9_phpunit_oci
    end
    pipeline_root --> wf_9_PHPUnit_OCI
    subgraph sg_wf_10_PHPUnit_PostgreSQL["PHPUnit PostgreSQL (4 jobs)"]
      direction TB
      wf_10_PHPUnit_PostgreSQL(["Trigger: PHPUnit PostgreSQL"]):::atlasWorkflow
      job_10_matrix["matrix"]:::atlasJob
      job_10_changes["changes"]:::atlasJob
      job_10_phpunit_pgsql["phpunit-pgsql"]:::atlasJob
      wf_10_PHPUnit_PostgreSQL --> job_10_matrix
      wf_10_PHPUnit_PostgreSQL --> job_10_changes
      job_10_changes --> job_10_phpunit_pgsql
      job_10_matrix --> job_10_phpunit_pgsql
    end
    pipeline_root --> wf_10_PHPUnit_PostgreSQL
    subgraph sg_wf_11_PHPUnit_SQLite["PHPUnit SQLite (4 jobs)"]
      direction TB
      wf_11_PHPUnit_SQLite(["Trigger: PHPUnit SQLite"]):::atlasWorkflow
      job_11_matrix["matrix"]:::atlasJob
      job_11_changes["changes"]:::atlasJob
      job_11_phpunit_sqlite["phpunit-sqlite"]:::atlasJob
      wf_11_PHPUnit_SQLite --> job_11_matrix
      wf_11_PHPUnit_SQLite --> job_11_changes
      job_11_changes --> job_11_phpunit_sqlite
      job_11_matrix --> job_11_phpunit_sqlite
    end
    pipeline_root --> wf_11_PHPUnit_SQLite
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
    wf_14_Notify_release_relay_on_release["Notify release-relay on release (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_14_Notify_release_relay_on_release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 4 jobs)"]
    direction TB
    wf_2_Samba_Kerberos_SSO["Samba Kerberos SSO (3 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_2_Samba_Kerberos_SSO
    wf_12_Ask_for_feedback_on_PRs["Ask for feedback on PRs (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_12_Ask_for_feedback_on_PRs
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    wf_1_Block_migrations_on_stable_branches["Block migrations on stable branches (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_1_Block_migrations_on_stable_branches
  end
  wf_more["+6 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
