---
title: Architecture — owncloud/core
description: Arc42 and Pipeline report for owncloud/core
---

# Repository Architecture Analysis: owncloud/core

## Metadata
- **SHA**: `b6eee2c70b1e79a88fd01b0d3e507a7a2bf33ea7`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 250
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 2481
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Symfony
- **import_edges**: 0 entry(ies)
- **loc**: 493742
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 285954
- **test_file_count**: 2176

# Architecture: owncloud/core

## Context
- **Repository**: `owncloud/core`
- **SHA**: `b6eee2c70b1e79a88fd01b0d3e507a7a2bf33ea7`
- **Ecosystem**: PHP
- **Framework**: Symfony

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — owncloud/core
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["owncloud/core (250 components)"]):::atlasRoot
    subgraph sg_dir_0_apps["apps (240)"]
      direction TB
      dir_0_apps["apps (240)"]:::atlasCategory
      sub_0_0_dav["dav (226)"]:::atlasWorkflow
      dir_0_apps --> sub_0_0_dav
      sub_0_1_comments["comments (14)"]:::atlasWorkflow
      dir_0_apps --> sub_0_1_comments
    end
    repo_root --> dir_0_apps
    dir_1__root_["(root) (8)"]:::atlasCategory
    repo_root --> dir_1__root_
    dir_2__phan[".phan (2)"]:::atlasCategory
    repo_root --> dir_2__phan
```

## Component Details

Showing top 60 representative components out of 250 across 3 module group(s):

- **Module `apps`** (240 components — module: 240)
- **Module `(root)`** (8 components — module: 8)
- **Module `.phan`** (2 components — module: 2)

- **.php-cs-fixer.dist** (`.php-cs-fixer.dist.php`): module
- **AbstractCalDavBackendTest** (`apps/dav/tests/unit/CalDAV/AbstractCalDavBackendTest.php`): module
- **AbstractCustomPropertiesBackend** (`apps/dav/lib/DAV/AbstractCustomPropertiesBackend.php`): module
- **AbstractTrashBinNode** (`apps/dav/lib/TrashBin/AbstractTrashBinNode.php`): module
- **ActivityListenerTest** (`apps/comments/tests/unit/ActivityListenerTest.php`): module
- **AddressBook** (`apps/dav/lib/CardDAV/AddressBook.php`): module
- **AddressBookImpl** (`apps/dav/lib/CardDAV/AddressBookImpl.php`): module
- **AddressBookImplTest** (`apps/dav/tests/unit/CardDAV/AddressBookImplTest.php`): module
- **AddressBookRoot** (`apps/dav/lib/CardDAV/AddressBookRoot.php`): module
- **AddressBookTest** (`apps/dav/tests/unit/CardDAV/AddressBookTest.php`): module
- **AppEnabledPlugin** (`apps/dav/lib/Connector/Sabre/AppEnabledPlugin.php`): module
- **Application** (`apps/dav/lib/AppInfo/Application.php`): module
- **ApplicationTest** (`apps/dav/tests/unit/AppInfo/ApplicationTest.php`): module
- **AssemblyStream** (`apps/dav/lib/Upload/AssemblyStream.php`): module
- **Auth** (`apps/dav/lib/Connector/Sabre/Auth.php`): module
- **Auth** (`apps/dav/tests/unit/Connector/Sabre/RequestTest/Auth.php`): module
- **AuthTest** (`apps/dav/tests/unit/Connector/Sabre/AuthTest.php`): module
- **AutorenamePlugin** (`apps/dav/lib/Connector/Sabre/AutorenamePlugin.php`): module
- **AvatarHome** (`apps/dav/lib/Avatars/AvatarHome.php`): module
- **AvatarHomeTest** (`apps/dav/tests/unit/Avatars/AvatarHomeTest.php`): module
- **AvatarNode** (`apps/dav/lib/Avatars/AvatarNode.php`): module
- **AvatarNodeTest** (`apps/dav/tests/unit/Avatars/AvatarNodeTest.php`): module
- **Backend** (`apps/dav/lib/DAV/Sharing/Backend.php`): module
- **BirthdayService** (`apps/dav/lib/CalDAV/BirthdayService.php`): module
- **BirthdayServiceTest** (`apps/dav/tests/unit/CardDAV/BirthdayServiceTest.php`): module
- **BlockLegacyClientPlugin** (`apps/dav/lib/Connector/Sabre/BlockLegacyClientPlugin.php`): module
- **BlockLegacyClientPluginTest** (`apps/dav/tests/unit/Connector/Sabre/BlockLegacyClientPluginTest.php`): module
- **BrowserErrorPagePlugin** (`apps/dav/lib/Files/BrowserErrorPagePlugin.php`): module
- **CalDavBackend** (`apps/dav/lib/CalDAV/CalDavBackend.php`): module
- **CalDavBackendTest** (`apps/dav/tests/unit/CalDAV/CalDavBackendTest.php`): module
- **Calendar** (`apps/dav/lib/CalDAV/Calendar.php`): module
- **CalendarHome** (`apps/dav/lib/CalDAV/CalendarHome.php`): module
- **CalendarObject** (`apps/dav/lib/CalDAV/CalendarObject.php`): module
- **CalendarRoot** (`apps/dav/lib/CalDAV/CalendarRoot.php`): module
- **CalendarTest** (`apps/dav/tests/unit/CalDAV/CalendarTest.php`): module
- **Capabilities** (`apps/dav/lib/Capabilities.php`): module
- **CapabilitiesTest** (`apps/dav/tests/unit/CapabilitiesTest.php`): module
- **CardDavBackend** (`apps/dav/lib/CardDAV/CardDavBackend.php`): module
- **CardDavBackendTest** (`apps/dav/tests/unit/CardDAV/CardDavBackendTest.php`): module
- **ChecksumList** (`apps/dav/lib/Connector/Sabre/ChecksumList.php`): module
- **ChunkLocationProvider** (`apps/dav/lib/Upload/ChunkLocationProvider.php`): module
- **ChunkingPlugin** (`apps/dav/lib/Upload/ChunkingPlugin.php`): module
- **CleanProperties** (`apps/dav/lib/BackgroundJob/CleanProperties.php`): module
- **CleanPropertiesTest** (`apps/dav/tests/unit/BackgroundJob/CleanPropertiesTest.php`): module
- **CleanupChunks** (`apps/dav/lib/Command/CleanupChunks.php`): module
- **CleanupChunksTest** (`apps/dav/tests/unit/Command/CleanupChunksTest.php`): module
- **CommentNode** (`apps/comments/lib/Dav/CommentNode.php`): module
- **CommentPropertiesPlugin** (`apps/dav/lib/Connector/Sabre/CommentPropertiesPlugin.php`): module
- **CommentsNodeTest** (`apps/comments/tests/unit/Dav/CommentsNodeTest.php`): module
- **CommentsPlugin** (`apps/comments/lib/Dav/CommentsPlugin.php`): module
- **CommentsPluginTest** (`apps/comments/tests/unit/Dav/CommentsPluginTest.php`): module
- **CommentsPropertiesPluginTest** (`apps/dav/tests/unit/Connector/Sabre/CommentsPropertiesPluginTest.php`): module
- **ContactsManager** (`apps/dav/lib/CardDAV/ContactsManager.php`): module
- **ContactsManagerTest** (`apps/dav/tests/unit/CardDAV/ContactsManagerTest.php`): module
- **Converter** (`apps/dav/lib/CardDAV/Converter.php`): module
- **ConverterTest** (`apps/dav/tests/unit/CardDAV/ConverterTest.php`): module
- **CopyEtagHeaderPlugin** (`apps/dav/lib/Connector/Sabre/CopyEtagHeaderPlugin.php`): module
- **CopyEtagHeaderPluginTest** (`apps/dav/tests/unit/Connector/Sabre/CopyEtagHeaderPluginTest.php`): module
- **CopyPlugin** (`apps/dav/lib/DAV/CopyPlugin.php`): module
- **CorsPlugin** (`apps/dav/lib/Connector/Sabre/CorsPlugin.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (70.70/100)
- **Technical Debt Score**: 29.30
- **Estimated Remediation Effort**: 46.83h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 90.00 | 0.15 | dependencies=55, outdated=0, vulnerable=11, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `C` | 78.00 | 0.15 | workflows=12, operational_antipatterns=9, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=23, secrets=2, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 55 | **Vulnerabilities**: 23 | **Secrets**: 2

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2x45-7fc3-mxwq`** `firebase/php-jwt` `7.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-72xp-p242-47p9`** `symfony/routing` `7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-94pj-82f3-465w`** `guzzlehttp/guzzle` `7.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9f46-5r25-5wfm`** `league/flysystem` `1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cxf4-7mrp-vvpr`** `league/flysystem` `1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f283-ghqc-fg79`** `guzzlehttp/guzzle` `7.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f283-ghqc-fg79`** `guzzlehttp/guzzle` `7.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f7vp-7xgx-4w4r`** `guzzlehttp/guzzle` `7.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f7vp-7xgx-4w4r`** `guzzlehttp/guzzle` `7.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h5x3-xfc9-m39h`** `symfony/routing` `7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h95v-h523-3mw8`** `guzzlehttp/guzzle` `7.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h95v-h523-3mw8`** `guzzlehttp/guzzle` `7.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hmqg-cxww-wqhq`** `squizlabs/php_codesniffer` `3.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q97c-8qh3-fpc6`** `phpseclib/phpseclib` `3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r39x-jcww-82v6`** `symfony/process` `7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v5mv-p594-2x33`** `guzzlehttp/guzzle` `7.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v5mv-p594-2x33`** `guzzlehttp/guzzle` `7.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vvj3-c3rp-c85p`** `phpunit/phpunit` `9.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vvj3-c3rp-c85p`** `phpunit/phpunit` `9.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wm3w-8rrp-j577`** `guzzlehttp/guzzle` `7.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wm3w-8rrp-j577`** `guzzlehttp/guzzle` `7.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xqw3-x93m-887x`** `symfony/routing` `7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xx3c-qf5g-hc39`** `symfony/mailer` `7.4` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/files_external/l10n/ja.js:13` (`"Please provide a valid app key and secret." : "有効なア***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/files_external/l10n/ja.json:11` (`"Please provide a valid app key and secret." : "有効なア***REDACTED***",`)

### Inventory Sample
- `bantu/ini-get-wrapper` `1.0.1` (composer, `composer.json`)
- `behat/behat` `3.31` (composer, `vendor-bin/behat/composer.json`)
- `behat/gherkin` `4.17` (composer, `vendor-bin/behat/composer.json`)
- `behat/mink` `1.7.1` (composer, `vendor-bin/behat/composer.json`)
- `behat/mink-extension` `2.3` (composer, `vendor-bin/behat/composer.json`)
- `behat/mink-selenium2-driver` `1.5` (composer, `vendor-bin/behat/composer.json`)
- `christophwurst/id3parser` `0.1.4` (composer, `composer.json`)
- `ciaranmcnulty/behat-stepthroughextension` `dev-master` (composer, `vendor-bin/behat/composer.json`)
- `composer/semver` `3.4` (composer, `composer.json`)
- `deepdiver/zipstreamer` `3.0` (composer, `composer.json`)
- `dg/composer-cleaner` `2.2` (composer, `composer.json`)
- `doctrine/dbal` `3.10` (composer, `composer.json`)
- `firebase/php-jwt` `7.0` (composer, `composer.json`)
- `google/apiclient` `2.19` (composer, `composer.json`)
- `guzzlehttp/guzzle` `7.14` (composer, `composer.json`)
- `guzzlehttp/guzzle` `7.15` (composer, `vendor-bin/behat/composer.json`)
- `helmich/phpunit-json-assert` `3.5` (composer, `vendor-bin/behat/composer.json`)
- `icewind/smb` `3.8` (composer, `composer.json`)
- `icewind/streams` `0.7.8` (composer, `composer.json`)
- `interfasys/lognormalizer` `1.0` (composer, `composer.json`)
- `laminas/laminas-inputfilter` `2.35` (composer, `composer.json`)
- `laminas/laminas-ldap` `2.20` (composer, `vendor-bin/behat/composer.json`)
- `laminas/laminas-servicemanager` `3.24` (composer, `composer.json`)
- `laminas/laminas-validator` `2.65` (composer, `composer.json`)
- `laravel/serializable-closure` `2.0` (composer, `composer.json`)
- `league/flysystem` `1.1` (composer, `composer.json`)
- `nikic/php-parser` `5.7` (composer, `composer.json`)
- `owncloud/coding-standard` `5.3` (composer, `vendor-bin/owncloud-codestyle/composer.json`)
- `owncloud/tarstreamer` `2.1.1` (composer, `composer.json`)
- `pear/archive_tar` `1.6.1` (composer, `composer.json`)
- ... (+25 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — owncloud/core
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["owncloud/core (12 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (4 workflows · 19 jobs)"]
    direction TB
    subgraph sg_wf_1_Changelog["Changelog (1 jobs)"]
      direction TB
      wf_1_Changelog(["Trigger: Changelog"]):::atlasWorkflow
      job_1_changelog["changelog"]:::atlasJob
      wf_1_Changelog --> job_1_changelog
    end
    pipeline_root --> wf_1_Changelog
    subgraph sg_wf_2_CI["CI (16 jobs)"]
      direction TB
      wf_2_CI(["Trigger: CI"]):::atlasWorkflow
      job_2_semantic_git_messages["semantic-git-messages"]:::atlasJob
      job_2_js_unit["js-unit"]:::atlasJob
      job_2_php_unit["php-unit"]:::atlasJob
      wf_2_CI --> job_2_semantic_git_messages
      wf_2_CI --> job_2_js_unit
      wf_2_CI --> job_2_php_unit
    end
    pipeline_root --> wf_2_CI
    subgraph sg_wf_5_Lint_PR_title["Lint PR title (1 jobs)"]
      direction TB
      wf_5_Lint_PR_title(["Trigger: Lint PR title"]):::atlasWorkflow
      job_5_lint["lint"]:::atlasJob
      wf_5_Lint_PR_title --> job_5_lint
    end
    pipeline_root --> wf_5_Lint_PR_title
  end
  subgraph sg_grp_1_Automation___Other["Automation & Other (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_acceptance_yml["acceptance.yml (1 jobs)"]
      direction TB
      wf_0_acceptance_yml(["Trigger: acceptance.yml"]):::atlasWorkflow
      job_0_acceptance["acceptance"]:::atlasJob
      wf_0_acceptance_yml --> job_0_acceptance
    end
    pipeline_root --> wf_0_acceptance_yml
    subgraph sg_wf_3_js_unit_yml["js-unit.yml (1 jobs)"]
      direction TB
      wf_3_js_unit_yml(["Trigger: js-unit.yml"]):::atlasWorkflow
      job_3_js_unit["js-unit"]:::atlasJob
      wf_3_js_unit_yml --> job_3_js_unit
    end
    pipeline_root --> wf_3_js_unit_yml
    subgraph sg_wf_7_php_unit_yml["php-unit.yml (1 jobs)"]
      direction TB
      wf_7_php_unit_yml(["Trigger: php-unit.yml"]):::atlasWorkflow
      job_7_php_unit["php-unit"]:::atlasJob
      wf_7_php_unit_yml --> job_7_php_unit
    end
    pipeline_root --> wf_7_php_unit_yml
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_6_Nightly["Nightly (1 jobs)"]
      direction TB
      wf_6_Nightly(["Trigger: Nightly"]):::atlasWorkflow
      job_6_php_unit_oracle["php-unit-oracle"]:::atlasJob
      wf_6_Nightly --> job_6_php_unit_oracle
    end
    pipeline_root --> wf_6_Nightly
    subgraph sg_wf_10_Translation_Sync["Translation Sync (1 jobs)"]
      direction TB
      wf_10_Translation_Sync(["Trigger: Translation Sync"]):::atlasWorkflow
      job_10_sync["sync"]:::atlasJob
      wf_10_Translation_Sync --> job_10_sync
    end
    pipeline_root --> wf_10_Translation_Sync
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_8_Security_Scan["Security Scan (1 jobs)"]
      direction TB
      wf_8_Security_Scan(["Trigger: Security Scan"]):::atlasWorkflow
      job_8_trivy["trivy"]:::atlasJob
      wf_8_Security_Scan --> job_8_trivy
    end
    pipeline_root --> wf_8_Security_Scan
    subgraph sg_wf_9_Close_stale_issues["Close stale issues (1 jobs)"]
      direction TB
      wf_9_Close_stale_issues(["Trigger: Close stale issues"]):::atlasWorkflow
      job_9_stale["stale"]:::atlasJob
      wf_9_Close_stale_issues --> job_9_stale
    end
    pipeline_root --> wf_9_Close_stale_issues
  end
  wf_more["+2 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
