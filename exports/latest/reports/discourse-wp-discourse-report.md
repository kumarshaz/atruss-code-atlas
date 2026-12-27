---
title: Architecture — discourse/wp-discourse
description: Arc42 and Pipeline report for discourse/wp-discourse
---

# Repository Architecture Analysis: discourse/wp-discourse

## Metadata
- **SHA**: `c69a8bea73f6324b45fc5dd343fbc184bc52d188`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.16
- **avg_cyclomatic_complexity**: 1.8
- **component_count**: 95
- **dead_code_count**: 10
- **dead_code_symbols**: 10 entry(ies)
- **duplication_pct**: 4.63
- **file_complexities**: 5 entry(ies)
- **files_analyzed**: 97
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: PHP Composer
- **import_edges**: 13 entry(ies)
- **loc**: 23536
- **max_cognitive_complexity**: 10
- **max_cyclomatic_complexity**: 9
- **sloc**: 14310
- **test_file_count**: 36

# Architecture: discourse/wp-discourse

## Context
- **Repository**: `discourse/wp-discourse`
- **SHA**: `c69a8bea73f6324b45fc5dd343fbc184bc52d188`
- **Ecosystem**: PHP
- **Framework**: PHP Composer

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — discourse/wp-discourse
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["discourse/wp-discourse (95 components)"]):::atlasRoot
    subgraph sg_dir_0_lib["lib (27)"]
      direction TB
      dir_0_lib["lib (27)"]:::atlasCategory
      sub_0_0__module_root_["(module root) (13)"]:::atlasWorkflow
      dir_0_lib --> sub_0_0__module_root_
      sub_0_1_logs["logs (5)"]:::atlasWorkflow
      dir_0_lib --> sub_0_1_logs
      sub_0_2_sso_client["sso-client (4)"]:::atlasWorkflow
      dir_0_lib --> sub_0_2_sso_client
      sub_0_more["+3 more submodules (5)"]:::atlasMore
      dir_0_lib --> sub_0_more
    end
    repo_root --> dir_0_lib
    subgraph sg_dir_1_tests["tests (21)"]
      direction TB
      dir_1_tests["tests (21)"]:::atlasCategory
      sub_1_0_phpunit["phpunit (16)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_phpunit
      sub_1_1_phpunit_helpers["phpunit/helpers (3)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1_phpunit_helpers
      sub_1_2_phpunit_multisite["phpunit/multisite (2)"]:::atlasWorkflow
      dir_1_tests --> sub_1_2_phpunit_multisite
    end
    repo_root --> dir_1_tests
    subgraph sg_dir_2_vendor_namespaced["vendor_namespaced (20)"]
      direction TB
      dir_2_vendor_namespaced["vendor_namespaced (20)"]:::atlasCategory
      sub_2_0_monolog["monolog (11)"]:::atlasWorkflow
      dir_2_vendor_namespaced --> sub_2_0_monolog
      sub_2_1_psr["psr (8)"]:::atlasWorkflow
      dir_2_vendor_namespaced --> sub_2_1_psr
      sub_2_2__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_2_vendor_namespaced --> sub_2_2__module_root_
    end
    repo_root --> dir_2_vendor_namespaced
    subgraph sg_dir_3_admin["admin (18)"]
      direction TB
      dir_3_admin["admin (18)"]:::atlasCategory
      sub_3_0__module_root_["(module root) (16)"]:::atlasWorkflow
      dir_3_admin --> sub_3_0__module_root_
      sub_3_1_discourse_sidebar["discourse-sidebar (2)"]:::atlasWorkflow
      dir_3_admin --> sub_3_1_discourse_sidebar
    end
    repo_root --> dir_3_admin
    dir_4__root_["(root) (3)"]:::atlasCategory
    repo_root --> dir_4__root_
    dir_other_modules["+2 more modules (6)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 95 across 7 module group(s):

- **Module `lib`** (27 components — module: 27)
- **Module `tests`** (21 components — module: 21)
- **Module `vendor_namespaced`** (20 components — module: 20)
- **Module `admin`** (18 components — module: 17, MODULE: 1)
- **Module `(root)`** (3 components — module: 3)
- **Module `blocks`** (3 components — module: 1, MODULE: 1, UI_COMPONENT: 1)
- **Module `templates`** (3 components — module: 3)

- **AbstractHandler** (`vendor_namespaced/monolog/monolog/src/Monolog/Handler/AbstractHandler.php`): module
- **AbstractLogger** (`vendor_namespaced/psr/log/Psr/Log/AbstractLogger.php`): module
- **AbstractProcessingHandler** (`vendor_namespaced/monolog/monolog/src/Monolog/Handler/AbstractProcessingHandler.php`): module
- **FormatterInterface** (`vendor_namespaced/monolog/monolog/src/Monolog/Formatter/FormatterInterface.php`): module
- **HandlerInterface** (`vendor_namespaced/monolog/monolog/src/Monolog/Handler/HandlerInterface.php`): module
- **InvalidArgumentException** (`vendor_namespaced/psr/log/Psr/Log/InvalidArgumentException.php`): module
- **LineFormatter** (`vendor_namespaced/monolog/monolog/src/Monolog/Formatter/LineFormatter.php`): module
- **LogLevel** (`vendor_namespaced/psr/log/Psr/Log/LogLevel.php`): module
- **Logger** (`vendor_namespaced/monolog/monolog/src/Monolog/Logger.php`): module
- **LoggerAwareInterface** (`vendor_namespaced/psr/log/Psr/Log/LoggerAwareInterface.php`): module
- **LoggerAwareTrait** (`vendor_namespaced/psr/log/Psr/Log/LoggerAwareTrait.php`): module
- **LoggerInterface** (`vendor_namespaced/psr/log/Psr/Log/LoggerInterface.php`): module
- **LoggerTrait** (`vendor_namespaced/psr/log/Psr/Log/LoggerTrait.php`): module
- **NormalizerFormatter** (`vendor_namespaced/monolog/monolog/src/Monolog/Formatter/NormalizerFormatter.php`): module
- **NullHandler** (`vendor_namespaced/monolog/monolog/src/Monolog/Handler/NullHandler.php`): module
- **NullLogger** (`vendor_namespaced/psr/log/Psr/Log/NullLogger.php`): module
- **ResettableInterface** (`vendor_namespaced/monolog/monolog/src/Monolog/ResettableInterface.php`): module
- **StreamHandler** (`vendor_namespaced/monolog/monolog/src/Monolog/Handler/StreamHandler.php`): module
- **Utils** (`vendor_namespaced/monolog/monolog/src/Monolog/Utils.php`): module
- **WPDiscourseCommentsPlaceholder** (`blocks/comments/src/edit/placeholder.js`): UI_COMPONENT
- **admin** (`admin/admin.php`): module
- **admin-menu** (`admin/admin-menu.php`): module
- **admin-notice** (`admin/admin-notice.php`): module
- **ajax-comments** (`templates/ajax-comments.php`): module
- **autoload** (`vendor_namespaced/autoload.php`): module
- **blank** (`templates/blank.php`): module
- **bootstrap** (`tests/phpunit/bootstrap.php`): module
- **client** (`lib/sso-client/client.php`): module
- **comment-settings** (`admin/comment-settings.php`): module
- **comments** (`blocks/comments/comments.php`): module
- **configurable-text-settings** (`admin/configurable-text-settings.php`): module
- **connection-settings** (`admin/connection-settings.php`): module
- **discourse** (`lib/discourse.php`): module
- **discourse-base** (`lib/discourse-base.php`): module
- **discourse-comment** (`lib/discourse-comment.php`): module
- **discourse-comment-formatter** (`lib/discourse-comment-formatter.php`): module
- **discourse-publish** (`lib/discourse-publish.php`): module
- **discourse-sidebar** (`admin/discourse-sidebar/discourse-sidebar.php`): module
- **discourse-sidebar** (`admin/discourse-sidebar/package.json`): MODULE
- **discourse-sso** (`lib/sso-provider/discourse-sso.php`): module
- **email-notification** (`lib/email-notification.php`): module
- **file-handler** (`lib/logs/handlers/file-handler.php`): module
- **file-manager** (`lib/logs/managers/file-manager.php`): module
- **form-helper** (`admin/form-helper.php`): module
- **html-templates** (`templates/html-templates.php`): module
- **line-formatter** (`lib/logs/formatters/line-formatter.php`): module
- **log-viewer** (`admin/log-viewer.php`): module
- **logger** (`lib/logs/logger.php`): module
- **logging** (`tests/phpunit/helpers/logging.php`): module
- **meta-box** (`admin/meta-box.php`): module
- **multisite** (`tests/phpunit/helpers/multisite.php`): module
- **network-options** (`admin/network-options.php`): module
- **nonce** (`lib/sso-client/nonce.php`): module
- **null-handler** (`lib/logs/handlers/null-handler.php`): module
- **options-page** (`admin/options-page.php`): module
- **plugin-utilities** (`lib/plugin-utilities.php`): module
- **public-utilities** (`lib/utilities/public-utilities.php`): module
- **publish-settings** (`admin/publish-settings.php`): module
- **query-redirect** (`lib/sso-client/query-redirect.php`): module
- **remote-post** (`tests/phpunit/helpers/remote-post.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (66.48/100)
- **Technical Debt Score**: 33.52
- **Estimated Remediation Effort**: 79.81h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 73.06 | 0.20 | avg_cc=1.80, max_cc=9, duplication=4.63%, dead_code=10 |
| Dependency Health | `A` | 98.82 | 0.15 | dependencies=2660, outdated=0, vulnerable=63, has_lockfile=True |
| Maintainability | `A` | 95.00 | 0.15 | avg_cognitive=1.16, max_cognitive=10, fitness_violations=0, oversized_files=1 |
| Pipeline Health | `B` | 82.00 | 0.15 | workflows=4, operational_antipatterns=5, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=46, secrets=0, pipeline_security_findings=11 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2660 | **Vulnerabilities**: 46 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `7.5.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.22.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `7.5.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.22.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3988-h75v-hwf6`** `squizlabs/php_codesniffer` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jpm-p5cq-9q44`** `terser` `5.51.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6jpm-p5cq-9q44`** `terser` `5.51.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9j36-46c5-8qff`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9j36-46c5-8qff`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `14.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `14.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `11.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `11.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cf2h-pxjq-68xw`** `minimatch` `11.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cf2h-pxjq-68xw`** `minimatch` `11.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hmqg-cxww-wqhq`** `squizlabs/php_codesniffer` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqmv-qgp3-jx75`** `minimatch` `11.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqmv-qgp3-jx75`** `minimatch` `11.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hvp5-3mrg-q5hg`** `http-proxy-middleware` `4.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hvp5-3mrg-q5hg`** `http-proxy-middleware` `4.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6qr-m48x-3xhh`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6qr-m48x-3xhh`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mhfv-8rc9-w38c`** `squizlabs/php_codesniffer` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `composer/installers` `2.4` (composer, `composer.json`)
- `@wordpress/scripts` `37.1.0` (npm, `admin/discourse-sidebar/package-lock.json`)
- `@wordpress/scripts` `37.1.0` (npm, `admin/discourse-sidebar/package.json`)
- `@wordpress/scripts` `37.1.0` (npm, `blocks/comments/package-lock.json`)
- `@wordpress/scripts` `37.1.0` (npm, `blocks/comments/package.json`)
- `date-fns` `4.1.0` (npm, `blocks/comments/package.json`)
- `date-fns` `4.2.1` (npm, `blocks/comments/package-lock.json`)
- `html-react-parser` `5.2.17` (npm, `blocks/comments/package-lock.json`)
- `html-react-parser` `5.2.5` (npm, `blocks/comments/package.json`)
- `nodemon` `3.1.10` (npm, `admin/discourse-sidebar/package-lock.json`)
- `nodemon` `3.1.10` (npm, `admin/discourse-sidebar/package.json`)
- `nodemon` `3.1.10` (npm, `blocks/comments/package-lock.json`)
- `nodemon` `3.1.10` (npm, `blocks/comments/package.json`)
- `react-inlinesvg` `4.2.0` (npm, `blocks/comments/package.json`)
- `react-inlinesvg` `4.4.1` (npm, `blocks/comments/package-lock.json`)
- `semver` `7.5.2` (npm, `package.json`)
- `semver` `7.8.6` (npm, `package-lock.json`)
- `10up/wp_mock` `0.4.2` (composer, `composer.json`)
- `dealerdirect/phpcodesniffer-composer-installer` `1.0.0` (composer, `composer.json`)
- `dms/phpunit-arraysubset-asserts` `0.5.0` (composer, `composer.json`)
- `monolog/monolog` `1.25` (composer, `composer.json`)
- `phpcompatibility/php-compatibility` `*` (composer, `composer.json`)
- `phpunit/php-code-coverage` `9.2.13` (composer, `composer.json`)
- `phpunit/phpunit` `9.6.33` (composer, `composer.json`)
- `squizlabs/php_codesniffer` `*` (composer, `composer.json`)
- `wp-coding-standards/wpcs` `3.4.1` (composer, `composer.json`)
- `yoast/phpunit-polyfills` `1.0.1` (composer, `composer.json`)
- `@babel/code-frame` `7.29.7` (npm, `admin/discourse-sidebar/package-lock.json`)
- `@babel/code-frame` `7.29.7` (npm, `blocks/comments/package-lock.json`)
- `@babel/compat-data` `7.29.7` (npm, `admin/discourse-sidebar/package-lock.json`)
- ... (+2630 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — discourse/wp-discourse
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["discourse/wp-discourse (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_1_WP_Discourse_Formatting["WP-Discourse Formatting (1 jobs)"]
      direction TB
      wf_1_WP_Discourse_Formatting(["Trigger: WP-Discourse Formatting"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      wf_1_WP_Discourse_Formatting --> job_1_build
    end
    pipeline_root --> wf_1_WP_Discourse_Formatting
    subgraph sg_wf_2_WP_Discourse_Metadata["WP Discourse Metadata (1 jobs)"]
      direction TB
      wf_2_WP_Discourse_Metadata(["Trigger: WP Discourse Metadata"]):::atlasWorkflow
      job_2_build["build"]:::atlasJob
      wf_2_WP_Discourse_Metadata --> job_2_build
    end
    pipeline_root --> wf_2_WP_Discourse_Metadata
    subgraph sg_wf_3_WP_Discourse_Tests["WP-Discourse Tests (1 jobs)"]
      direction TB
      wf_3_WP_Discourse_Tests(["Trigger: WP-Discourse Tests"]):::atlasWorkflow
      job_3_build["build"]:::atlasJob
      wf_3_WP_Discourse_Tests --> job_3_build
    end
    pipeline_root --> wf_3_WP_Discourse_Tests
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_0_Deploy_to_WordPress_org["Deploy to WordPress.org (1 jobs)"]
      direction TB
      wf_0_Deploy_to_WordPress_org(["Trigger: Deploy to WordPress.org"]):::atlasWorkflow
      job_0_tag["tag"]:::atlasJob
      wf_0_Deploy_to_WordPress_org --> job_0_tag
    end
    pipeline_root --> wf_0_Deploy_to_WordPress_org
  end
```
