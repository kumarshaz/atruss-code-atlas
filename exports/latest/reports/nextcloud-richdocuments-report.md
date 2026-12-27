---
title: Architecture — nextcloud/richdocuments
description: Arc42 and Pipeline report for nextcloud/richdocuments
---

# Repository Architecture Analysis: nextcloud/richdocuments

## Metadata
- **SHA**: `9262e1a4f43026f1d40b114f393bc903578f0520`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 197
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 197
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: PHP Composer
- **import_edges**: 0 entry(ies)
- **loc**: 23593
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 16701
- **test_file_count**: 88

# Architecture: nextcloud/richdocuments

## Context
- **Repository**: `nextcloud/richdocuments`
- **SHA**: `9262e1a4f43026f1d40b114f393bc903578f0520`
- **Ecosystem**: PHP
- **Framework**: PHP Composer

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/richdocuments
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["nextcloud/richdocuments (197 components)"]):::atlasRoot
    subgraph sg_dir_0_lib["lib (133)"]
      direction TB
      dir_0_lib["lib (133)"]:::atlasCategory
      sub_0_0_Service["Service (23)"]:::atlasWorkflow
      dir_0_lib --> sub_0_0_Service
      sub_0_1_Listener["Listener (17)"]:::atlasWorkflow
      dir_0_lib --> sub_0_1_Listener
      sub_0_2_Controller["Controller (14)"]:::atlasWorkflow
      dir_0_lib --> sub_0_2_Controller
      sub_0_more["+21 more submodules (79)"]:::atlasMore
      dir_0_lib --> sub_0_more
    end
    repo_root --> dir_0_lib
    subgraph sg_dir_1_tests["tests (57)"]
      direction TB
      dir_1_tests["tests (57)"]:::atlasCategory
      sub_1_0_lib["lib (48)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_lib
      sub_1_1_features["features (6)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1_features
      sub_1_2__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_tests --> sub_1_2__module_root_
      sub_1_more["+2 more submodules (2)"]:::atlasMore
      dir_1_tests --> sub_1_more
    end
    repo_root --> dir_1_tests
    dir_2_templates["templates (3)"]:::atlasCategory
    repo_root --> dir_2_templates
    dir_3__root_["(root) (2)"]:::atlasCategory
    repo_root --> dir_3__root_
    dir_4_appinfo["appinfo (1)"]:::atlasCategory
    repo_root --> dir_4_appinfo
    dir_other_modules["+1 more modules (1)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 197 across 6 module group(s):

- **Module `lib`** (133 components — module: 133)
- **Module `tests`** (57 components — module: 57)
- **Module `templates`** (3 components — module: 3)
- **Module `(root)`** (2 components — module: 2)
- **Module `appinfo`** (1 components — module: 1)
- **Module `composer`** (1 components — module: 1)

- **.php-cs-fixer.dist** (`.php-cs-fixer.dist.php`): module
- **AbstractOfficeCreator** (`lib/DirectEditing/AbstractOfficeCreator.php`): module
- **ActivateConfig** (`lib/Command/ActivateConfig.php`): module
- **ActivateConfigTest** (`tests/lib/Command/ActivateConfigTest.php`): module
- **AddContentSecurityPolicyListener** (`lib/Listener/AddContentSecurityPolicyListener.php`): module
- **AddContentSecurityPolicyListenerTest** (`tests/lib/Listener/AddContentSecurityPolicyListenerTest.php`): module
- **AddFeaturePolicyListener** (`lib/Listener/AddFeaturePolicyListener.php`): module
- **AddFeaturePolicyListenerTest** (`tests/OCA/Richdocuments/Listener/AddFeaturePolicyListenerTest.php`): module
- **AddMissingIndicesListener** (`lib/Listener/AddMissingIndicesListener.php`): module
- **AddSabrePluginListener** (`lib/Listener/AddSabrePluginListener.php`): module
- **Admin** (`lib/Settings/Admin.php`): module
- **AdminTest** (`tests/lib/Settings/AdminTest.php`): module
- **ApiContext** (`tests/features/bootstrap/ApiContext.php`): module
- **AppConfig** (`lib/AppConfig.php`): module
- **AppConfigTest** (`tests/lib/AppConfigTest.php`): module
- **Application** (`lib/AppInfo/Application.php`): module
- **Asset** (`lib/Db/Asset.php`): module
- **AssetMapper** (`lib/Db/AssetMapper.php`): module
- **AssetsController** (`lib/Controller/AssetsController.php`): module
- **AssetsControllerTest** (`tests/lib/Controller/AssetsControllerTest.php`): module
- **AuditService** (`lib/Service/AuditService.php`): module
- **BeforeDirectFileDownloadListener** (`lib/Listener/BeforeDirectFileDownloadListener.php`): module
- **BeforeDirectFileDownloadListenerTest** (`tests/lib/Listener/BeforeDirectFileDownloadListenerTest.php`): module
- **BeforeFederationRedirectEvent** (`lib/Events/BeforeFederationRedirectEvent.php`): module
- **BeforeFetchPreviewListener** (`lib/Listener/BeforeFetchPreviewListener.php`): module
- **BeforeGetTemplatesListener** (`lib/Listener/BeforeGetTemplatesListener.php`): module
- **BeforeTemplateRenderedListener** (`lib/Listener/BeforeTemplateRenderedListener.php`): module
- **CachedRequestService** (`lib/Service/CachedRequestService.php`): module
- **CachedRequestServiceTest** (`tests/lib/Service/CachedRequestServiceTest.php`): module
- **Capabilities** (`lib/Capabilities.php`): module
- **CapabilitiesService** (`lib/Service/CapabilitiesService.php`): module
- **CapabilitiesServiceTest** (`tests/lib/Service/CapabilitiesServiceTest.php`): module
- **Cleanup** (`lib/Backgroundjobs/Cleanup.php`): module
- **CollaboraTemplateProvider** (`lib/Template/CollaboraTemplateProvider.php`): module
- **CollaboraTemplateProviderTest** (`tests/lib/Template/CollaboraTemplateProviderTest.php`): module
- **CollaboraUpdate** (`lib/SetupCheck/CollaboraUpdate.php`): module
- **CollaboraUpdateTest** (`tests/lib/SetupCheck/CollaboraUpdateTest.php`): module
- **ConnectivityCheck** (`lib/SetupCheck/ConnectivityCheck.php`): module
- **ConnectivityCheckTest** (`tests/lib/SetupCheck/ConnectivityCheckTest.php`): module
- **ConnectivityService** (`lib/Service/ConnectivityService.php`): module
- **ConnectivityServiceTest** (`tests/lib/Service/ConnectivityServiceTest.php`): module
- **ConversionProvider** (`lib/Conversion/ConversionProvider.php`): module
- **ConversionProviderTest** (`tests/lib/Conversion/ConversionProviderTest.php`): module
- **ConvertToBigInt** (`lib/Command/ConvertToBigInt.php`): module
- **CreateDocument** (`lib/DirectEditing/CreateDocument.php`): module
- **CreateDrawing** (`lib/DirectEditing/CreateDrawing.php`): module
- **CreatePresentation** (`lib/DirectEditing/CreatePresentation.php`): module
- **CreateSpreadsheet** (`lib/DirectEditing/CreateSpreadsheet.php`): module
- **DemoService** (`lib/Service/DemoService.php`): module
- **Direct** (`lib/Db/Direct.php`): module
- **DirectContext** (`tests/features/bootstrap/DirectContext.php`): module
- **DirectEditingViewService** (`lib/Service/DirectEditingViewService.php`): module
- **DirectEditingViewServiceTest** (`tests/lib/Service/DirectEditingViewServiceTest.php`): module
- **DirectMapper** (`lib/Db/DirectMapper.php`): module
- **DirectViewController** (`lib/Controller/DirectViewController.php`): module
- **DiscoveryService** (`lib/Service/DiscoveryService.php`): module
- **DiscoveryServiceTest** (`tests/lib/Service/DiscoveryServiceTest.php`): module
- **DocumentAPIController** (`lib/Controller/DocumentAPIController.php`): module
- **DocumentController** (`lib/Controller/DocumentController.php`): module
- **DocumentControllerTest** (`tests/lib/Controller/DocumentControllerTest.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.45/100)
- **Technical Debt Score**: 39.55
- **Estimated Remediation Effort**: 87.39h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 99.69 | 0.15 | dependencies=1458, outdated=0, vulnerable=9, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=23, operational_antipatterns=48, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=30, secrets=0, pipeline_security_findings=9 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1458 | **Vulnerabilities**: 30 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-25mq-v84q-4j7r`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3q6v-r5mr-hxv8`** `league/commonmark` `2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67xj-gfww-g738`** `postcss-selector-parser` `7.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-848j-6mx2-7j84`** `elliptic` `6.6.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8rr7-cvq3-gmfh`** `league/commonmark` `2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-94pj-82f3-465w`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-97jj-33gv-5xf9`** `league/commonmark` `2.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cf2h-pxjq-68xw`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cwmx-hcrq-mhc3`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cwxw-98qj-8qjx`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f283-ghqc-fg79`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f2wf-25xc-69c9`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f7vp-7xgx-4w4r`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g446-98w2-8p5w`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h95v-h523-3mw8`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqmv-qgp3-jx75`** `minimatch` `11.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q559-8m2m-g699`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v5mv-p594-2x33`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vvj3-c3rp-c85p`** `phpunit/phpunit` `11.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vvj3-c3rp-c85p`** `phpunit/phpunit` `9.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w248-ffj2-4v5q`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wm3w-8rrp-j577`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wpwq-4j6v-78m3`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `league/commonmark` `2.10` (composer, `composer.json`)
- `mikehaertl/php-pdftk` `0.14.4` (composer, `composer.json`)
- `phpseclib/phpseclib` `4.0` (composer, `composer.json`)
- `@cypress/webpack-batteries-included-preprocessor` `5.0.1` (npm, `package-lock.json`)
- `@cypress/webpack-batteries-included-preprocessor` `5.0.1` (npm, `package.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package.json`)
- `@nextcloud/babel-config` `1.3.0` (npm, `package-lock.json`)
- `@nextcloud/babel-config` `1.3.0` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package.json`)
- `@nextcloud/capabilities` `1.2.1` (npm, `package-lock.json`)
- `@nextcloud/capabilities` `1.2.1` (npm, `package.json`)
- `@nextcloud/dialogs` `7.5.0` (npm, `package.json`)
- `@nextcloud/dialogs` `7.6.0` (npm, `package-lock.json`)
- `@nextcloud/e2e-test-server` `0.7.0` (npm, `package-lock.json`)
- `@nextcloud/e2e-test-server` `0.7.0` (npm, `package.json`)
- `@nextcloud/eslint-config` `9.0.1` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `9.0.1` (npm, `package.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package-lock.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package.json`)
- `@nextcloud/files` `4.2.0` (npm, `package-lock.json`)
- `@nextcloud/files` `4.2.0` (npm, `package.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package-lock.json`)
- `@nextcloud/initial-state` `3.0.0` (npm, `package.json`)
- `@nextcloud/l10n` `3.5.0` (npm, `package-lock.json`)
- `@nextcloud/l10n` `3.5.0` (npm, `package.json`)
- `@nextcloud/paths` `3.1.0` (npm, `package-lock.json`)
- ... (+1428 more dependencies)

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
    subgraph ci_jobs["CI/CD Jobs"]
        job_integration_yml_mysql["integration.yml#mysql"]:::atlasJob
        job_integration_yml_oci["integration.yml#oci"]:::atlasJob
        job_integration_yml_pgsql["integration.yml#pgsql"]:::atlasJob
        job_integration_yml_sqlite["integration.yml#sqlite"]:::atlasJob
        job_phpunit_mysql_yml_phpunit_mysql["phpunit-mysql.yml#phpunit-mysql"]:::atlasJob
        job_phpunit_oci_yml_phpunit_oci["phpunit-oci.yml#phpunit-oci"]:::atlasJob
        job_phpunit_pgsql_yml_phpunit_pgsql["phpunit-pgsql.yml#phpunit-pgsql"]:::atlasJob
        job_phpunit_sqlite_yml_phpunit_sqlite["phpunit-sqlite.yml#phpunit-sqlite"]:::atlasJob
        job_playwright_yml_merge_reports["playwright.yml#merge-reports"]:::atlasJob
        job_playwright_yml_summary["playwright.yml#summary"]:::atlasJob
    end
    mod_tests -->|BUILT_BY| job_integration_yml_mysql
    mod_tests -->|BUILT_BY| job_integration_yml_oci
    mod_tests -->|BUILT_BY| job_integration_yml_pgsql
    mod_tests -->|BUILT_BY| job_integration_yml_sqlite
    mod_tests -->|BUILT_BY| job_phpunit_mysql_yml_phpunit_mysql
    mod_tests -->|BUILT_BY| job_phpunit_oci_yml_phpunit_oci
    mod_tests -->|BUILT_BY| job_phpunit_pgsql_yml_phpunit_pgsql
    mod_tests -->|BUILT_BY| job_phpunit_sqlite_yml_phpunit_sqlite
    mod_tests -->|BUILT_BY| job_playwright_yml_merge_reports
    mod_tests -->|BUILT_BY| job_playwright_yml_summary
```

- `tests` (code_module) --[BUILT_BY]--> `integration.yml#mysql` (ci_job)
- `tests` (code_module) --[BUILT_BY]--> `integration.yml#oci` (ci_job)
- `tests` (code_module) --[BUILT_BY]--> `integration.yml#pgsql` (ci_job)
- `tests` (code_module) --[BUILT_BY]--> `integration.yml#sqlite` (ci_job)
- `tests` (code_module) --[BUILT_BY]--> `phpunit-mysql.yml#phpunit-mysql` (ci_job)
- `tests` (code_module) --[BUILT_BY]--> `phpunit-oci.yml#phpunit-oci` (ci_job)
- `tests` (code_module) --[BUILT_BY]--> `phpunit-pgsql.yml#phpunit-pgsql` (ci_job)
- `tests` (code_module) --[BUILT_BY]--> `phpunit-sqlite.yml#phpunit-sqlite` (ci_job)
- `tests` (code_module) --[BUILT_BY]--> `playwright.yml#merge-reports` (ci_job)
- `tests` (code_module) --[BUILT_BY]--> `playwright.yml#summary` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/richdocuments
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/richdocuments (23 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (16 workflows · 37 jobs)"]
    direction TB
    subgraph sg_wf_4_WOPI_Integration_tests["WOPI Integration tests (6 jobs)"]
      direction TB
      wf_4_WOPI_Integration_tests(["Trigger: WOPI Integration tests"]):::atlasWorkflow
      job_4_changes["changes"]:::atlasJob
      job_4_sqlite["sqlite"]:::atlasJob
      job_4_mysql["mysql"]:::atlasJob
      wf_4_WOPI_Integration_tests --> job_4_changes
      job_4_changes --> job_4_sqlite
      job_4_changes --> job_4_mysql
    end
    pipeline_root --> wf_4_WOPI_Integration_tests
    subgraph sg_wf_5_Lint_eslint["Lint eslint (3 jobs)"]
      direction TB
      wf_5_Lint_eslint(["Trigger: Lint eslint"]):::atlasWorkflow
      job_5_changes["changes"]:::atlasJob
      job_5_lint["lint"]:::atlasJob
      job_5_summary["summary"]:::atlasJob
      wf_5_Lint_eslint --> job_5_changes
      job_5_changes --> job_5_lint
      job_5_changes --> job_5_summary
      job_5_lint --> job_5_summary
    end
    pipeline_root --> wf_5_Lint_eslint
    subgraph sg_wf_16_Playwright_Tests["Playwright Tests (4 jobs)"]
      direction TB
      wf_16_Playwright_Tests(["Trigger: Playwright Tests"]):::atlasWorkflow
      job_16_playwright_setup["playwright-setup"]:::atlasJob
      job_16_playwright_tests["playwright-tests"]:::atlasJob
      job_16_merge_reports["merge-reports"]:::atlasJob
      wf_16_Playwright_Tests --> job_16_playwright_setup
      job_16_playwright_setup --> job_16_playwright_tests
      job_16_playwright_tests --> job_16_merge_reports
    end
    pipeline_root --> wf_16_Playwright_Tests
  end
  subgraph sg_grp_1_Security___Governance["Security & Governance (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_2_Auto_approve_Dependabot_PRs["Auto approve Dependabot PRs (1 jobs)"]
      direction TB
      wf_2_Auto_approve_Dependabot_PRs(["Trigger: Auto approve Dependabot PRs"]):::atlasWorkflow
      job_2_auto_approve_merge["auto-approve-merge"]:::atlasJob
      wf_2_Auto_approve_Dependabot_PRs --> job_2_auto_approve_merge
    end
    pipeline_root --> wf_2_Auto_approve_Dependabot_PRs
    subgraph sg_wf_3_Block_fixup_and_squash_commits["Block fixup and squash commits (1 jobs)"]
      direction TB
      wf_3_Block_fixup_and_squash_commits(["Trigger: Block fixup and squash commits"]):::atlasWorkflow
      job_3_commit_message_check["commit-message-check"]:::atlasJob
      wf_3_Block_fixup_and_squash_commits --> job_3_commit_message_check
    end
    pipeline_root --> wf_3_Block_fixup_and_squash_commits
    subgraph sg_wf_11_Npm_audit_fix_and_compile["Npm audit fix and compile (1 jobs)"]
      direction TB
      wf_11_Npm_audit_fix_and_compile(["Trigger: Npm audit fix and compile"]):::atlasWorkflow
      job_11_build["build"]:::atlasJob
      wf_11_Npm_audit_fix_and_compile --> job_11_build
    end
    pipeline_root --> wf_11_Npm_audit_fix_and_compile
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_Build_and_publish_app_release["Build and publish app release (1 jobs)"]
      direction TB
      wf_0_Build_and_publish_app_release(["Trigger: Build and publish app release"]):::atlasWorkflow
      job_0_build_and_publish["build_and_publish"]:::atlasJob
      wf_0_Build_and_publish_app_release --> job_0_build_and_publish
    end
    pipeline_root --> wf_0_Build_and_publish_app_release
    subgraph sg_wf_19_Notify_release_relay_on_release["Notify release-relay on release (1 jobs)"]
      direction TB
      wf_19_Notify_release_relay_on_release(["Trigger: Notify release-relay on release"]):::atlasWorkflow
      job_19_notify["notify"]:::atlasJob
      wf_19_Notify_release_relay_on_release --> job_19_notify
    end
    pipeline_root --> wf_19_Notify_release_relay_on_release
  end
  subgraph sg_grp_3_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_21_Update_workflows["Update workflows (1 jobs)"]
      direction TB
      wf_21_Update_workflows(["Trigger: Update workflows"]):::atlasWorkflow
      job_21_dispatch["dispatch"]:::atlasJob
      wf_21_Update_workflows --> job_21_dispatch
    end
    pipeline_root --> wf_21_Update_workflows
    subgraph sg_wf_22_Update_nextcloud_ocp["Update nextcloud/ocp (1 jobs)"]
      direction TB
      wf_22_Update_nextcloud_ocp(["Trigger: Update nextcloud/ocp"]):::atlasWorkflow
      job_22_update_nextcloud_ocp["update-nextcloud-ocp"]:::atlasJob
      wf_22_Update_nextcloud_ocp --> job_22_update_nextcloud_ocp
    end
    pipeline_root --> wf_22_Update_nextcloud_ocp
  end
  wf_more["+13 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
