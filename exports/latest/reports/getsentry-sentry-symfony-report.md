---
title: Architecture — getsentry/sentry-symfony
description: Arc42 and Pipeline report for getsentry/sentry-symfony
---

# Repository Architecture Analysis: getsentry/sentry-symfony

## Metadata
- **SHA**: `ff3377d6938837c5623fc19c247bef3b920ad1e7`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 234
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 234
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Symfony
- **import_edges**: 0 entry(ies)
- **loc**: 28105
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 19306
- **test_file_count**: 247

# Architecture: getsentry/sentry-symfony

## Context
- **Repository**: `getsentry/sentry-symfony`
- **SHA**: `ff3377d6938837c5623fc19c247bef3b920ad1e7`
- **Ecosystem**: PHP
- **Framework**: Symfony

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — getsentry/sentry-symfony
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["getsentry/sentry-symfony (234 components)"]):::atlasRoot
    subgraph sg_dir_0_tests["tests (161)"]
      direction TB
      dir_0_tests["tests (161)"]:::atlasCategory
      sub_0_0_End2End["End2End (75)"]:::atlasWorkflow
      dir_0_tests --> sub_0_0_End2End
      sub_0_1_DependencyInjection["DependencyInjection (39)"]:::atlasWorkflow
      dir_0_tests --> sub_0_1_DependencyInjection
      sub_0_2_Tracing["Tracing (21)"]:::atlasWorkflow
      dir_0_tests --> sub_0_2_Tracing
      sub_0_more["+7 more submodules (26)"]:::atlasMore
      dir_0_tests --> sub_0_more
    end
    repo_root --> dir_0_tests
    subgraph sg_dir_1_src["src (72)"]
      direction TB
      dir_1_src["src (72)"]:::atlasCategory
      sub_1_0_Tracing["Tracing (33)"]:::atlasWorkflow
      dir_1_src --> sub_1_0_Tracing
      sub_1_1_EventListener["EventListener (16)"]:::atlasWorkflow
      dir_1_src --> sub_1_1_EventListener
      sub_1_2_DependencyInjection["DependencyInjection (11)"]:::atlasWorkflow
      dir_1_src --> sub_1_2_DependencyInjection
      sub_1_more["+6 more submodules (12)"]:::atlasMore
      dir_1_src --> sub_1_more
    end
    repo_root --> dir_1_src
    dir_2__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_2__root_
```

## Component Details

Showing top 60 representative components out of 234 across 3 module group(s):

- **Module `tests`** (161 components — module: 161)
- **Module `src`** (72 components — module: 72)
- **Module `(root)`** (1 components — module: 1)

- **.php-cs-fixer.dist** (`.php-cs-fixer.dist.php`): module
- **AbstractConsoleListenerTest** (`tests/EventListener/AbstractConsoleListenerTest.php`): module
- **AbstractTraceableCacheAdapterTest** (`tests/Tracing/Cache/AbstractTraceableCacheAdapterTest.php`): module
- **AbstractTraceableHttpClient** (`src/Tracing/HttpClient/AbstractTraceableHttpClient.php`): module
- **AbstractTraceableResponse** (`src/Tracing/HttpClient/AbstractTraceableResponse.php`): module
- **AbstractTracingRequestListener** (`src/EventListener/AbstractTracingRequestListener.php`): module
- **AbstractTracingStatement** (`src/Tracing/Doctrine/DBAL/AbstractTracingStatement.php`): module
- **AddLoginListenerTagPass** (`src/DependencyInjection/Compiler/AddLoginListenerTagPass.php`): module
- **AddLoginListenerTagPassTest** (`tests/DependencyInjection/Compiler/AddLoginListenerTagPassTest.php`): module
- **BeforeSendLogCallback** (`tests/End2End/App/Callback/BeforeSendLogCallback.php`): module
- **BreadcrumbTestCommand** (`tests/End2End/App/Command/BreadcrumbTestCommand.php`): module
- **BreadcrumbTestCommandTest** (`tests/End2End/BreadcrumbTestCommandTest.php`): module
- **BufferFlushController** (`tests/End2End/App/Controller/BufferFlushController.php`): module
- **BufferFlushEnd2EndTest** (`tests/End2End/BufferFlushEnd2EndTest.php`): module
- **BufferFlushPass** (`src/DependencyInjection/Compiler/BufferFlushPass.php`): module
- **BufferFlushPassTest** (`tests/DependencyInjection/Compiler/BufferFlushPassTest.php`): module
- **BufferFlusher** (`src/EventListener/BufferFlusher.php`): module
- **CacheTracingPass** (`src/DependencyInjection/Compiler/CacheTracingPass.php`): module
- **CacheTracingPassTest** (`tests/DependencyInjection/Compiler/CacheTracingPassTest.php`): module
- **CapturedExceptionTracker** (`src/Monolog/CapturedExceptionTracker.php`): module
- **ClientIpEnd2EndTest** (`tests/End2End/ClientIpEnd2EndTest.php`): module
- **Configuration** (`src/DependencyInjection/Configuration.php`): module
- **ConfigurationTest** (`tests/DependencyInjection/ConfigurationTest.php`): module
- **ConnectionConfigurator** (`src/Tracing/Doctrine/DBAL/ConnectionConfigurator.php`): module
- **ConsoleInputSerializer** (`src/Serializer/ConsoleInputSerializer.php`): module
- **ConsoleInputSerializerTest** (`tests/Serializer/ConsoleInputSerializerTest.php`): module
- **ConsoleListener** (`src/EventListener/ConsoleListener.php`): module
- **ConsoleListenerTest** (`tests/EventListener/ConsoleListenerTest.php`): module
- **CrashCommand** (`tests/End2End/App/Command/CrashCommand.php`): module
- **CrashingSubcommandTestCommand** (`tests/End2End/App/Command/CrashingSubcommandTestCommand.php`): module
- **DataCollectionConsoleEnd2EndTest** (`tests/End2End/DataCollectionConsoleEnd2EndTest.php`): module
- **DataCollectionDatabaseQueryDataEnd2EndTest** (`tests/End2End/DataCollectionDatabaseQueryDataEnd2EndTest.php`): module
- **DataCollectionIncomingRequestEnd2EndTest** (`tests/End2End/DataCollectionIncomingRequestEnd2EndTest.php`): module
- **DataCollectionServerResponseEnd2EndTest** (`tests/End2End/DataCollectionServerResponseEnd2EndTest.php`): module
- **DataCollectionUserInfoEnd2EndTest** (`tests/End2End/DataCollectionUserInfoEnd2EndTest.php`): module
- **DbalPrepareSpanEnd2EndTest** (`tests/End2End/DbalPrepareSpanEnd2EndTest.php`): module
- **DbalTracingPass** (`src/DependencyInjection/Compiler/DbalTracingPass.php`): module
- **DbalTracingPassTest** (`tests/DependencyInjection/Compiler/DbalTracingPassTest.php`): module
- **DoctrineTestCase** (`tests/DoctrineTestCase.php`): module
- **DummyTestCommand** (`tests/End2End/App/Command/DummyTestCommand.php`): module
- **End2EndTest** (`tests/End2End/End2EndTest.php`): module
- **ErrorListener** (`src/EventListener/ErrorListener.php`): module
- **ErrorListenerTest** (`tests/EventListener/ErrorListenerTest.php`): module
- **ErrorReportingHandlersTest** (`tests/Monolog/ErrorReportingHandlersTest.php`): module
- **ErrorTypesParser** (`src/ErrorTypesParser.php`): module
- **ErrorTypesParserTest** (`tests/ErrorTypesParserTest.php`): module
- **FactoryCallback** (`tests/End2End/Fixtures/FactoryCallback.php`): module
- **FailingScheduledMessage** (`tests/End2End/App/Scheduler/FailingScheduledMessage.php`): module
- **FailingScheduledMessageHandler** (`tests/End2End/App/Scheduler/FailingScheduledMessageHandler.php`): module
- **FooMessage** (`tests/End2End/App/Messenger/FooMessage.php`): module
- **FooMessageHandler** (`tests/End2End/App/Messenger/FooMessageHandler.php`): module
- **HttpClientTracingPass** (`src/DependencyInjection/Compiler/HttpClientTracingPass.php`): module
- **HttpClientTracingPassTest** (`tests/DependencyInjection/Compiler/HttpClientTracingPassTest.php`): module
- **IgnoreSilencedDeprecationBeforeSendCallback** (`tests/End2End/App/Callback/IgnoreSilencedDeprecationBeforeSendCallback.php`): module
- **IntegrationConfigurator** (`src/Integration/IntegrationConfigurator.php`): module
- **IntegrationConfiguratorTest** (`tests/Integration/IntegrationConfiguratorTest.php`): module
- **IntegrationsCallbacksEnd2EndTest** (`tests/End2End/IntegrationsCallbacksEnd2EndTest.php`): module
- **InvokableCallback** (`tests/End2End/Fixtures/InvokableCallback.php`): module
- **Kernel** (`tests/End2End/App/Kernel.php`): module
- **KernelEventForwardCompatibilityTrait** (`src/EventListener/KernelEventForwardCompatibilityTrait.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (67.12/100)
- **Technical Debt Score**: 32.88
- **Estimated Remediation Effort**: 46.72h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 86.11 | 0.15 | dependencies=36, outdated=0, vulnerable=10, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 58.00 | 0.15 | workflows=4, operational_antipatterns=10, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=25, secrets=0, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 36 | **Vulnerabilities**: 25 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2v3c-qxhr-7vpv`** `symfony/yaml` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34xg-wgjx-8xph`** `guzzlehttp/psr7` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4qpc-3hr4-r2p4`** `symfony/yaml` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5jff-8h8q-r5qx`** `symfony/config` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pv8-ppvj-4h68`** `symfony/security-core` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5w3m-mfwg-9f8r`** `symfony/security-http` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6h46-9jf5-q59x`** `symfony/security-http` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6qh9-h6wf-jgqc`** `symfony/cache` `4.4.20` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-8f57-m8wj-x65w`** `symfony/security-http` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9c3x-r3wp-mgxm`** `symfony/http-client` `4.4.20` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-9frc-8383-795m`** `symfony/yaml` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2p3-7m5p-cv8x`** `symfony/yaml` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2w2-prh8-qm98`** `guzzlehttp/psr7` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c7hm-wqwp-f9v8`** `symfony/http-client` `4.4.20` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-gq53-v8w2-gjhj`** `symfony/http-client` `4.4.20` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-h7vf-5wrv-9fhv`** `symfony/http-kernel` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hq7v-mx3g-29hw`** `guzzlehttp/psr7` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ph86-p8f6-f9r2`** `symfony/security-http` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7rv-6hp3-vh96`** `guzzlehttp/psr7` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qq5c-677p-737q`** `symfony/process` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r39x-jcww-82v6`** `symfony/process` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vm85-hxw5-5432`** `guzzlehttp/psr7` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wg5q-m2ww-f3c9`** `symfony/http-kernel` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wxmh-65f7-jcvw`** `guzzlehttp/psr7` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-x6g4-fwcc-jj8w`** `symfony/dom-crawler` `4.4.20` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `guzzlehttp/psr7` `*` (composer, `composer.json`)
- `jean85/pretty-package-versions` `1.5` (composer, `composer.json`)
- `sentry/sentry` `4.38.0` (composer, `composer.json`)
- `symfony/cache-contracts` `1.1` (composer, `composer.json`)
- `symfony/config` `4.4.20` (composer, `composer.json`)
- `symfony/console` `4.4.20` (composer, `composer.json`)
- `symfony/dependency-injection` `4.4.20` (composer, `composer.json`)
- `symfony/event-dispatcher` `4.4.20` (composer, `composer.json`)
- `symfony/http-kernel` `4.4.20` (composer, `composer.json`)
- `symfony/polyfill-php80` `1.22` (composer, `composer.json`)
- `symfony/psr-http-message-bridge` `1.2` (composer, `composer.json`)
- `symfony/yaml` `4.4.20` (composer, `composer.json`)
- `doctrine/dbal` `2.13` (composer, `composer.json`)
- `doctrine/doctrine-bundle` `2.6` (composer, `composer.json`)
- `dragonmantank/cron-expression` `3.1` (composer, `composer.json`)
- `friendsofphp/php-cs-fixer` `2.19` (composer, `composer.json`)
- `masterminds/html5` `2.8` (composer, `composer.json`)
- `phpstan/extension-installer` `1.0` (composer, `composer.json`)
- `phpstan/phpstan` `1.12.5` (composer, `composer.json`)
- `phpstan/phpstan-phpunit` `1.4.0` (composer, `composer.json`)
- `phpstan/phpstan-symfony` `1.4.10` (composer, `composer.json`)
- `phpunit/phpunit` `8.5.52` (composer, `composer.json`)
- `symfony/browser-kit` `4.4.20` (composer, `composer.json`)
- `symfony/cache` `4.4.20` (composer, `composer.json`)
- `symfony/dom-crawler` `4.4.20` (composer, `composer.json`)
- `symfony/framework-bundle` `4.4.20` (composer, `composer.json`)
- `symfony/http-client` `4.4.20` (composer, `composer.json`)
- `symfony/messenger` `4.4.20` (composer, `composer.json`)
- `symfony/monolog-bundle` `3.4` (composer, `composer.json`)
- `symfony/phpunit-bridge` `5.2.6` (composer, `composer.json`)
- ... (+6 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_a1d5411a_31ad_4300_8de8_be23eeb64a96["a1d5411a-31ad-4300-8de8-be23eeb64a96"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_pr_classifiers_yml_classify["pr-classifiers.yml#classify"]:::atlasJob
        job_publish_release_yaml_release["publish-release.yaml#release"]:::atlasJob
        job_static_analysis_yaml_php_cs_fixer["static-analysis.yaml#php-cs-fixer"]:::atlasJob
        job_static_analysis_yaml_phpstan["static-analysis.yaml#phpstan"]:::atlasJob
        job_static_analysis_yaml_psalm["static-analysis.yaml#psalm"]:::atlasJob
        job_tests_yaml_missing_optional_packages_tests["tests.yaml#missing-optional-packages-tests"]:::atlasJob
        job_tests_yaml_runtime_tests_frankenphp["tests.yaml#runtime-tests-frankenphp"]:::atlasJob
        job_tests_yaml_runtime_tests_roadrunner["tests.yaml#runtime-tests-roadrunner"]:::atlasJob
        job_tests_yaml_scheduler_symfony_82_tests["tests.yaml#scheduler-symfony-82-tests"]:::atlasJob
        job_tests_yaml_tests["tests.yaml#tests"]:::atlasJob
    end
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|BUILT_BY| job_pr_classifiers_yml_classify
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|BUILT_BY| job_static_analysis_yaml_php_cs_fixer
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|BUILT_BY| job_static_analysis_yaml_phpstan
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|BUILT_BY| job_static_analysis_yaml_psalm
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|BUILT_BY| job_tests_yaml_missing_optional_packages_tests
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|BUILT_BY| job_tests_yaml_runtime_tests_frankenphp
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|BUILT_BY| job_tests_yaml_runtime_tests_roadrunner
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|BUILT_BY| job_tests_yaml_scheduler_symfony_82_tests
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|BUILT_BY| job_tests_yaml_tests
    mod_a1d5411a_31ad_4300_8de8_be23eeb64a96 -->|DEPLOYED_BY| job_publish_release_yaml_release
```

- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[BUILT_BY]--> `pr-classifiers.yml#classify` (ci_job)
- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[BUILT_BY]--> `static-analysis.yaml#php-cs-fixer` (ci_job)
- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[BUILT_BY]--> `static-analysis.yaml#phpstan` (ci_job)
- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[BUILT_BY]--> `static-analysis.yaml#psalm` (ci_job)
- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[BUILT_BY]--> `tests.yaml#missing-optional-packages-tests` (ci_job)
- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[BUILT_BY]--> `tests.yaml#runtime-tests-frankenphp` (ci_job)
- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[BUILT_BY]--> `tests.yaml#runtime-tests-roadrunner` (ci_job)
- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[BUILT_BY]--> `tests.yaml#scheduler-symfony-82-tests` (ci_job)
- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[BUILT_BY]--> `tests.yaml#tests` (ci_job)
- `a1d5411a-31ad-4300-8de8-be23eeb64a96` (code_module) --[DEPLOYED_BY]--> `publish-release.yaml#release` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — getsentry/sentry-symfony
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["getsentry/sentry-symfony (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 9 jobs)"]
    direction TB
    subgraph sg_wf_0_PR_classifiers["PR classifiers (1 jobs)"]
      direction TB
      wf_0_PR_classifiers(["Trigger: PR classifiers"]):::atlasWorkflow
      job_0_classify["classify"]:::atlasJob
      wf_0_PR_classifiers --> job_0_classify
    end
    pipeline_root --> wf_0_PR_classifiers
    subgraph sg_wf_2_Code_style_and_static_analysis["Code style and static analysis (3 jobs)"]
      direction TB
      wf_2_Code_style_and_static_analysis(["Trigger: Code style and static analysis"]):::atlasWorkflow
      job_2_php_cs_fixer["php-cs-fixer"]:::atlasJob
      job_2_phpstan["phpstan"]:::atlasJob
      job_2_psalm["psalm"]:::atlasJob
      wf_2_Code_style_and_static_analysis --> job_2_php_cs_fixer
      wf_2_Code_style_and_static_analysis --> job_2_phpstan
      wf_2_Code_style_and_static_analysis --> job_2_psalm
    end
    pipeline_root --> wf_2_Code_style_and_static_analysis
    subgraph sg_wf_3_CI["CI (5 jobs)"]
      direction TB
      wf_3_CI(["Trigger: CI"]):::atlasWorkflow
      job_3_tests["tests"]:::atlasJob
      job_3_scheduler_symfony_82_tests["scheduler-symfony-82-tests"]:::atlasJob
      job_3_missing_optional_packages_tests["missing-optional-packages-tests"]:::atlasJob
      wf_3_CI --> job_3_tests
      wf_3_CI --> job_3_scheduler_symfony_82_tests
      wf_3_CI --> job_3_missing_optional_packages_tests
    end
    pipeline_root --> wf_3_CI
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_1_Prepare_Release["Prepare Release (1 jobs)"]
      direction TB
      wf_1_Prepare_Release(["Trigger: Prepare Release"]):::atlasWorkflow
      job_1_release["release"]:::atlasJob
      wf_1_Prepare_Release --> job_1_release
    end
    pipeline_root --> wf_1_Prepare_Release
  end
```
