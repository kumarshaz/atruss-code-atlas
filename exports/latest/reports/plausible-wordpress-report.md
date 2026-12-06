---
title: Architecture — plausible/wordpress
description: Arc42 and Pipeline report for plausible/wordpress
---

# Repository Architecture Analysis: plausible/wordpress

## Metadata
- **SHA**: `1cffe40b780e9e0304b8c96d902bf01fa94b0476`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 231
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 231
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: PHP Composer
- **import_edges**: 0 entry(ies)
- **loc**: 61419
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 29580
- **test_file_count**: 27

# Architecture: plausible/wordpress

## Context
- **Repository**: `plausible/wordpress`
- **SHA**: `1cffe40b780e9e0304b8c96d902bf01fa94b0476`
- **Ecosystem**: PHP
- **Framework**: PHP Composer

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — plausible/wordpress
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["plausible/wordpress (231 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (201)"]
      direction TB
      dir_0_src["src (201)"]:::atlasCategory
      sub_0_0_Client["Client (166)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_Client
      sub_0_1__module_root_["(module root) (17)"]:::atlasWorkflow
      dir_0_src --> sub_0_1__module_root_
      sub_0_2_Admin["Admin (14)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_Admin
      sub_0_more["+1 more submodules (4)"]:::atlasMore
      dir_0_src --> sub_0_more
    end
    repo_root --> dir_0_src
    subgraph sg_dir_1_tests["tests (27)"]
      direction TB
      dir_1_tests["tests (27)"]:::atlasCategory
      sub_1_0_integration["integration (24)"]:::atlasWorkflow
      dir_1_tests --> sub_1_0_integration
      sub_1_1__module_root_["(module root) (3)"]:::atlasWorkflow
      dir_1_tests --> sub_1_1__module_root_
    end
    repo_root --> dir_1_tests
    dir_2__root_["(root) (2)"]:::atlasCategory
    repo_root --> dir_2__root_
    dir_3_mu_plugin["mu-plugin (1)"]:::atlasCategory
    repo_root --> dir_3_mu_plugin
```

## Component Details

Showing top 60 representative components out of 231 across 4 module group(s):

- **Module `src`** (201 components — module: 201)
- **Module `tests`** (27 components — module: 27)
- **Module `(root)`** (2 components — module: 2)
- **Module `mu-plugin`** (1 components — module: 1)

- **.php-cs-fixer.dist** (`src/Client/.php-cs-fixer.dist.php`): module
- **API** (`src/Admin/Settings/API.php`): module
- **Actions** (`src/Admin/Actions.php`): module
- **ActionsTest** (`tests/integration/Admin/ActionsTest.php`): module
- **AdminBar** (`src/AdminBar.php`): module
- **AdminBarTest** (`tests/integration/AdminBarTest.php`): module
- **AggregateException** (`src/Client/lib/Lib/GuzzleHttp/Promise/AggregateException.php`): module
- **Ajax** (`src/Ajax.php`): module
- **AjaxTest** (`tests/integration/AjaxTest.php`): module
- **ApiException** (`src/Client/lib/ApiException.php`): module
- **AppendStream** (`src/Client/lib/Lib/GuzzleHttp/Psr7/AppendStream.php`): module
- **Assets** (`src/Assets.php`): module
- **AssetsTest** (`tests/integration/AssetsTest.php`): module
- **BadResponseException** (`src/Client/lib/Lib/GuzzleHttp/Exception/BadResponseException.php`): module
- **BodySummarizer** (`src/Client/lib/Lib/GuzzleHttp/BodySummarizer.php`): module
- **BodySummarizerInterface** (`src/Client/lib/Lib/GuzzleHttp/BodySummarizerInterface.php`): module
- **BufferStream** (`src/Client/lib/Lib/GuzzleHttp/Psr7/BufferStream.php`): module
- **CachingStream** (`src/Client/lib/Lib/GuzzleHttp/Psr7/CachingStream.php`): module
- **CancellationException** (`src/Client/lib/Lib/GuzzleHttp/Promise/CancellationException.php`): module
- **Capabilities** (`src/Capabilities.php`): module
- **Capabilities** (`src/Client/lib/Model/Capabilities.php`): module
- **CapabilitiesFeatures** (`src/Client/lib/Model/CapabilitiesFeatures.php`): module
- **Client** (`src/Client.php`): module
- **Client** (`src/Client/lib/Lib/GuzzleHttp/Client.php`): module
- **ClientException** (`src/Client/lib/Lib/GuzzleHttp/Exception/ClientException.php`): module
- **ClientExceptionInterface** (`src/Client/lib/Lib/Psr/Http/Client/ClientExceptionInterface.php`): module
- **ClientFactory** (`src/ClientFactory.php`): module
- **ClientFactoryTest** (`tests/integration/ClientFactoryTest.php`): module
- **ClientInterface** (`src/Client/lib/Lib/GuzzleHttp/ClientInterface.php`): module
- **ClientInterface** (`src/Client/lib/Lib/Psr/Http/Client/ClientInterface.php`): module
- **ClientTest** (`tests/integration/ClientTest.php`): module
- **ClientTrait** (`src/Client/lib/Lib/GuzzleHttp/ClientTrait.php`): module
- **Compatibility** (`src/Compatibility.php`): module
- **CompatibilityTest** (`tests/integration/CompatibilityTest.php`): module
- **Configuration** (`src/Client/lib/Configuration.php`): module
- **ConnectException** (`src/Client/lib/Lib/GuzzleHttp/Exception/ConnectException.php`): module
- **CookieJar** (`src/Client/lib/Lib/GuzzleHttp/Cookie/CookieJar.php`): module
- **CookieJarInterface** (`src/Client/lib/Lib/GuzzleHttp/Cookie/CookieJarInterface.php`): module
- **Coroutine** (`src/Client/lib/Lib/GuzzleHttp/Promise/Coroutine.php`): module
- **Create** (`src/Client/lib/Lib/GuzzleHttp/Promise/Create.php`): module
- **Cron** (`src/Cron.php`): module
- **CurlFactory** (`src/Client/lib/Lib/GuzzleHttp/Handler/CurlFactory.php`): module
- **CurlFactoryInterface** (`src/Client/lib/Lib/GuzzleHttp/Handler/CurlFactoryInterface.php`): module
- **CurlHandler** (`src/Client/lib/Lib/GuzzleHttp/Handler/CurlHandler.php`): module
- **CurlMultiHandler** (`src/Client/lib/Lib/GuzzleHttp/Handler/CurlMultiHandler.php`): module
- **CustomProp** (`src/Client/lib/Model/CustomProp.php`): module
- **CustomPropCustomProp** (`src/Client/lib/Model/CustomPropCustomProp.php`): module
- **CustomPropDisableRequest** (`src/Client/lib/Model/CustomPropDisableRequest.php`): module
- **CustomPropDisableRequestBulkDisable** (`src/Client/lib/Model/CustomPropDisableRequestBulkDisable.php`): module
- **CustomPropEnableRequest** (`src/Client/lib/Model/CustomPropEnableRequest.php`): module
- **CustomPropEnableRequestBulkEnable** (`src/Client/lib/Model/CustomPropEnableRequestBulkEnable.php`): module
- **CustomPropListResponse** (`src/Client/lib/Model/CustomPropListResponse.php`): module
- **DefaultApi** (`src/Client/lib/Api/DefaultApi.php`): module
- **DroppingStream** (`src/Client/lib/Lib/GuzzleHttp/Psr7/DroppingStream.php`): module
- **EDD** (`src/Admin/Provisioning/Integrations/EDD.php`): module
- **EDD** (`src/Integrations/EDD.php`): module
- **EDDTest** (`tests/integration/Integrations/EDDTest.php`): module
- **Each** (`src/Client/lib/Lib/GuzzleHttp/Promise/Each.php`): module
- **EachPromise** (`src/Client/lib/Lib/GuzzleHttp/Promise/EachPromise.php`): module
- **EasyHandle** (`src/Client/lib/Lib/GuzzleHttp/Handler/EasyHandle.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (65.09/100)
- **Technical Debt Score**: 34.91
- **Estimated Remediation Effort**: 58.23h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `C` | 77.59 | 0.15 | dependencies=54, outdated=0, vulnerable=8, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 53.00 | 0.15 | workflows=3, operational_antipatterns=7, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=31, secrets=0, pipeline_security_findings=8 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 54 | **Vulnerabilities**: 31 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-25mq-v84q-4j7r`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34xg-wgjx-8xph`** `guzzlehttp/psr7` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.88.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3pwp-g2mj-5p3v`** `wp-coding-standards/wpcs` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4vvj-4cpr-p986`** `webpack` `5.88.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.18.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.4.31` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8fgc-7cc6-rx7x`** `webpack` `5.88.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-94pj-82f3-465w`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/runtime` `7.18.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2w2-prh8-qm98`** `guzzlehttp/psr7` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cwmx-hcrq-mhc3`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cwxw-98qj-8qjx`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f283-ghqc-fg79`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f2wf-25xc-69c9`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f7vp-7xgx-4w4r`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `8.4.31` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g446-98w2-8p5w`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h95v-h523-3mw8`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hq7v-mx3g-29hw`** `guzzlehttp/psr7` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q559-8m2m-g699`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7rv-6hp3-vh96`** `guzzlehttp/psr7` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx2v-qp2m-jg93`** `postcss` `8.4.31` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r28c-9q8g-f849`** `postcss` `8.4.31` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v5mv-p594-2x33`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vm85-hxw5-5432`** `guzzlehttp/psr7` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vvj3-c3rp-c85p`** `phpunit/phpunit` `8.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w248-ffj2-4v5q`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wm3w-8rrp-j577`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wpwq-4j6v-78m3`** `guzzlehttp/guzzle` `7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wxmh-65f7-jcvw`** `guzzlehttp/psr7` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `composer/installers` `*` (composer, `composer.json`)
- `guzzlehttp/guzzle` `7.3` (composer, `src/Client/composer.json`)
- `guzzlehttp/psr7` `1.7` (composer, `src/Client/composer.json`)
- `@babel/core` `7.18.13` (npm, `package.json`)
- `@babel/plugin-syntax-jsx` `7.18.6` (npm, `package.json`)
- `@babel/plugin-transform-react-jsx` `7.18.10` (npm, `package.json`)
- `@babel/plugin-transform-runtime` `7.18.10` (npm, `package.json`)
- `@babel/preset-env` `7.22.20` (npm, `package.json`)
- `@babel/runtime` `7.18.9` (npm, `package.json`)
- `@openapitools/openapi-generator-cli` `*` (npm, `package.json`)
- `@prettier/plugin-php` `0.18.9` (npm, `package.json`)
- `@tailwindcss/forms` `0.5.7` (npm, `package.json`)
- `@wordpress/stylelint-config` `20.0.2` (npm, `package.json`)
- `autoprefixer` `10.4.16` (npm, `package.json`)
- `babel-loader` `8.2.5` (npm, `package.json`)
- `clean-webpack-plugin` `4.0.0` (npm, `package.json`)
- `copy-webpack-plugin` `11.0.0` (npm, `package.json`)
- `cross-env` `7.0.3` (npm, `package.json`)
- `css-loader` `6.7.1` (npm, `package.json`)
- `css-minimizer-webpack-plugin` `4.2.2` (npm, `package.json`)
- `cssnano` `5.1.13` (npm, `package.json`)
- `cssnano-preset-advanced` `5.3.8` (npm, `package.json`)
- `expose-loader` `4.0.0` (npm, `package.json`)
- `file-loader` `6.2.0` (npm, `package.json`)
- `husky` `4.3.5` (npm, `package.json`)
- `imagemin-webpack-plugin` `*` (npm, `package.json`)
- `lint-staged` `9.5.0` (npm, `package.json`)
- `mini-css-extract-plugin` `1.6.2` (npm, `package.json`)
- `postcss` `8.4.31` (npm, `package.json`)
- `postcss-loader` `7.3.3` (npm, `package.json`)
- ... (+24 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_e552134d_3efe_4407_a362_c5e3bd1859cd["e552134d-3efe-4407-a362-c5e3bd1859cd"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_push_yml_integration["push.yml#integration"]:::atlasJob
    end
    mod_e552134d_3efe_4407_a362_c5e3bd1859cd -->|BUILT_BY| job_push_yml_integration
```

- `e552134d-3efe-4407-a362-c5e3bd1859cd` (code_module) --[BUILT_BY]--> `push.yml#integration` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — plausible/wordpress
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["plausible/wordpress"]):::atlasRoot
  subgraph Build_Plugin_Pre_Release_0["Build Plugin Pre-Release"]
    direction TB
    0_build["build"]:::atlasJob
  end
  pipeline_root --> 0_build
  subgraph CI_1["CI"]
    direction TB
    1_integration["integration"]:::atlasJob
  end
  pipeline_root --> 1_integration
  subgraph Deploy_to_WordPress_org_2["Deploy to WordPress.org"]
    direction TB
    2_tag["tag"]:::atlasJob
  end
  pipeline_root --> 2_tag
```
