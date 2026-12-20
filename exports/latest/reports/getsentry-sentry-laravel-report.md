---
title: Architecture — getsentry/sentry-laravel
description: Arc42 and Pipeline report for getsentry/sentry-laravel
---

# Repository Architecture Analysis: getsentry/sentry-laravel

## Metadata
- **SHA**: `de0256e3614bd294c05c68fb9953e1aa90723611`
- **Primary Ecosystem**: PHP

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 143
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 143
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Laravel
- **import_edges**: 0 entry(ies)
- **loc**: 21002
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 14651
- **test_file_count**: 67

# Architecture: getsentry/sentry-laravel

## Context
- **Repository**: `getsentry/sentry-laravel`
- **SHA**: `de0256e3614bd294c05c68fb9953e1aa90723611`
- **Ecosystem**: PHP
- **Framework**: Laravel

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — getsentry/sentry-laravel
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["getsentry/sentry-laravel (143 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (73)"]
      direction TB
      dir_0_src["src (73)"]:::atlasCategory
      sub_0_0_Sentry_Laravel_Features["Sentry/Laravel/Features (36)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_Sentry_Laravel_Features
      sub_0_1_Sentry_Laravel_Tracing["Sentry/Laravel/Tracing (10)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_Sentry_Laravel_Tracing
      sub_0_2_Sentry_Laravel["Sentry/Laravel (8)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_Sentry_Laravel
      sub_0_more["+6 more submodules (19)"]:::atlasMore
      dir_0_src --> sub_0_more
    end
    repo_root --> dir_0_src
    subgraph sg_dir_1_test["test (67)"]
      direction TB
      dir_1_test["test (67)"]:::atlasCategory
      sub_1_0_Sentry["Sentry (60)"]:::atlasWorkflow
      dir_1_test --> sub_1_0_Sentry
      sub_1_1_stubs["stubs (6)"]:::atlasWorkflow
      dir_1_test --> sub_1_1_stubs
      sub_1_2__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_test --> sub_1_2__module_root_
    end
    repo_root --> dir_1_test
    dir_2__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_2__root_
    dir_3_config["config (1)"]:::atlasCategory
    repo_root --> dir_3_config
    dir_4_scripts["scripts (1)"]:::atlasCategory
    repo_root --> dir_4_scripts
```

## Component Details

Showing top 60 representative components out of 143 across 5 module group(s):

- **Module `src`** (73 components — module: 73)
- **Module `test`** (67 components — module: 67)
- **Module `(root)`** (1 components — module: 1)
- **Module `config`** (1 components — module: 1)
- **Module `scripts`** (1 components — module: 1)

- **.php-cs-fixer** (`.php-cs-fixer.php`): module
- **AboutCommandIntegration** (`src/Sentry/Laravel/Console/AboutCommandIntegration.php`): module
- **AboutCommandIntegrationTest** (`test/Sentry/Console/AboutCommandIntegrationTest.php`): module
- **AgentHintIntegration** (`src/Sentry/Laravel/Features/AgentHintIntegration.php`): module
- **AgentHintTest** (`test/Sentry/AgentHintTest.php`): module
- **AiConversationTracker** (`src/Sentry/Laravel/Features/Ai/AiConversationTracker.php`): module
- **AiDataSanitizer** (`src/Sentry/Laravel/Features/Ai/AiDataSanitizer.php`): module
- **AiDataSanitizerTest** (`test/Sentry/Features/Ai/AiDataSanitizerTest.php`): module
- **AiFailedInvocationTest** (`test/Sentry/Features/AiFailedInvocationTest.php`): module
- **AiIntegration** (`src/Sentry/Laravel/Features/AiIntegration.php`): module
- **AiIntegrationTest** (`test/Sentry/Features/AiIntegrationTest.php`): module
- **AiInvocationData** (`src/Sentry/Laravel/Features/Ai/AiInvocationData.php`): module
- **AiInvocationMeta** (`src/Sentry/Laravel/Features/Ai/AiInvocationMeta.php`): module
- **AiMessage** (`src/Sentry/Laravel/Features/Ai/AiMessage.php`): module
- **AiMessagePart** (`src/Sentry/Laravel/Features/Ai/AiMessagePart.php`): module
- **AiProviderUrlResolver** (`src/Sentry/Laravel/Features/Ai/AiProviderUrlResolver.php`): module
- **AiProviderUrlResolverTest** (`test/Sentry/Features/Ai/AiProviderUrlResolverTest.php`): module
- **AiSpanDataBag** (`src/Sentry/Laravel/Features/Ai/AiSpanDataBag.php`): module
- **AiSpanDataBagTest** (`test/Sentry/Features/Ai/AiSpanDataBagTest.php`): module
- **AuthEventsTest** (`test/Sentry/EventHandler/AuthEventsTest.php`): module
- **BacktraceHelper** (`src/Sentry/Laravel/Tracing/BacktraceHelper.php`): module
- **BaseServiceProvider** (`src/Sentry/Laravel/BaseServiceProvider.php`): module
- **BootstrapSpanTest** (`test/Sentry/Tracing/BootstrapSpanTest.php`): module
- **BoundedOrderedMap** (`src/Sentry/Laravel/Util/BoundedOrderedMap.php`): module
- **CacheIntegration** (`src/Sentry/Laravel/Features/CacheIntegration.php`): module
- **CacheIntegrationTest** (`test/Sentry/Features/CacheIntegrationTest.php`): module
- **ClassificationIntegration** (`src/Sentry/Laravel/Features/ClassificationIntegration.php`): module
- **ClassificationIntegrationTest** (`test/Sentry/Features/ClassificationIntegrationTest.php`): module
- **ClassificationInvocationData** (`src/Sentry/Laravel/Features/Classification/ClassificationInvocationData.php`): module
- **ClassificationMessageFormatter** (`src/Sentry/Laravel/Features/Classification/ClassificationMessageFormatter.php`): module
- **ClientBuilderDecoratorTest** (`test/Sentry/ClientBuilderDecoratorTest.php`): module
- **CloudFilesystemDecorator** (`src/Sentry/Laravel/Features/Storage/CloudFilesystemDecorator.php`): module
- **ConsoleExceptionScopePropagationTest** (`test/Sentry/Features/ConsoleExceptionScopePropagationTest.php`): module
- **ConsoleIntegration** (`src/Sentry/Laravel/Features/ConsoleIntegration.php`): module
- **ConsoleIntegrationTest** (`test/Sentry/Features/ConsoleIntegrationTest.php`): module
- **ConsoleSchedulingIntegration** (`src/Sentry/Laravel/Features/ConsoleSchedulingIntegration.php`): module
- **ConsoleSchedulingIntegrationTest** (`test/Sentry/Features/ConsoleSchedulingIntegrationTest.php`): module
- **ConsoleSchedulingMonitorAllTasksTest** (`test/Sentry/Features/ConsoleSchedulingMonitorAllTasksTest.php`): module
- **DatabaseEventsTest** (`test/Sentry/EventHandler/DatabaseEventsTest.php`): module
- **DatabaseIntegrationTest** (`test/Sentry/Features/DatabaseIntegrationTest.php`): module
- **DiscardedAttributeViolationReporter** (`src/Sentry/Laravel/Integration/ModelViolations/DiscardedAttributeViolationReporter.php`): module
- **EventHandler** (`src/Sentry/Laravel/EventHandler.php`): module
- **EventHandler** (`src/Sentry/Laravel/Tracing/EventHandler.php`): module
- **EventHandlerTest** (`test/Sentry/EventHandlerTest.php`): module
- **EventHandlerTest** (`test/Sentry/Tracing/EventHandlerTest.php`): module
- **ExceptionContextIntegration** (`src/Sentry/Laravel/Integration/ExceptionContextIntegration.php`): module
- **ExceptionContextIntegrationTest** (`test/Sentry/Integration/ExceptionContextIntegrationTest.php`): module
- **Facade** (`src/Sentry/Laravel/Facade.php`): module
- **Feature** (`src/Sentry/Laravel/Features/Feature.php`): module
- **Filesize** (`src/Sentry/Laravel/Util/Filesize.php`): module
- **FilesystemAdapterDecorator** (`src/Sentry/Laravel/Features/Storage/FilesystemAdapterDecorator.php`): module
- **FilesystemDecorator** (`src/Sentry/Laravel/Features/Storage/FilesystemDecorator.php`): module
- **FlushEventsMiddleware** (`src/Sentry/Laravel/Http/FlushEventsMiddleware.php`): module
- **FolioPackageIntegration** (`src/Sentry/Laravel/Features/FolioPackageIntegration.php`): module
- **FolioPackageIntegrationTest** (`test/Sentry/Features/FolioPackageIntegrationTest.php`): module
- **HttpClientDataCollectionTest** (`test/Sentry/Features/HttpClientDataCollectionTest.php`): module
- **HttpClientIntegration** (`src/Sentry/Laravel/Features/HttpClientIntegration.php`): module
- **HttpClientIntegrationTest** (`test/Sentry/Features/HttpClientIntegrationTest.php`): module
- **HttpClientOriginFixture** (`test/stubs/app/HttpClientOriginFixture.php`): module
- **HttpRequestIntegration** (`src/Sentry/Laravel/Features/Ai/HttpRequestIntegration.php`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (68.66/100)
- **Technical Debt Score**: 31.34
- **Estimated Remediation Effort**: 64.33h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 84.38 | 0.15 | dependencies=16, outdated=0, vulnerable=5, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `C` | 70.00 | 0.15 | workflows=4, operational_antipatterns=6, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=52, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 16 | **Vulnerabilities**: 52 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-25mq-v84q-4j7r`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mg9-vhxq-vm7j`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-559m-v249-7qw2`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-5vg9-5847-vvmq`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-5xc4-gpwg-p8wq`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-63hm-g96r-2m2q`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-66hf-2p6w-jqfw`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-6pxv-c29g-cc5h`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-6rv8-qj5v-p8ch`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-78fx-h6xr-vch4`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-8h64-cpq2-9h2g`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-94pj-82f3-465w`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9966-43cq-4mpr`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-c25c-x5r7-2v5m`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-cgwv-q695-mj8g`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-ch34-gjmh-c4hp`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-cq3g-fj94-c8p3`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-crmm-hgp2-wgrp`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-cvfq-f547-rv2g`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-cwmx-hcrq-mhc3`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cwxw-98qj-8qjx`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f283-ghqc-fg79`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f2wf-25xc-69c9`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3cx-396f-7jqp`** `livewire/livewire` `2.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-f3ph-5p6j-34xr`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-f7vp-7xgx-4w4r`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f9x3-7vq9-cph6`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-g446-98w2-8p5w`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gv7v-rgg6-548h`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-gvpq-g4gw-8p4x`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-h2hg-mfj4-rg7q`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-h84h-g58v-xg2h`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-h95v-h523-3mw8`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hmj2-jgmw-v4m4`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-hv67-wfqj-w9xv`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-hxc4-wvjf-r59p`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-jh5r-qr3c-85q8`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-pfg4-p438-p874`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-q559-8m2m-g699`** `guzzlehttp/guzzle` `7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qm5c-m76r-2hfr`** `laravel/framework` `6.0` (fixed: `none`, REACHABLE_FROM_CI)

### Inventory Sample
- `illuminate/support` `6.0` (composer, `composer.json`)
- `nyholm/psr7` `1.0` (composer, `composer.json`)
- `sentry/sentry` `4.40.0` (composer, `composer.json`)
- `symfony/psr-http-message-bridge` `1.0` (composer, `composer.json`)
- `friendsofphp/php-cs-fixer` `3.11` (composer, `composer.json`)
- `guzzlehttp/guzzle` `7.2` (composer, `composer.json`)
- `laravel/ai` `0.1.5` (composer, `composer.json`)
- `laravel/folio` `1.1` (composer, `composer.json`)
- `laravel/framework` `6.0` (composer, `composer.json`)
- `laravel/octane` `2.15` (composer, `composer.json`)
- `laravel/pennant` `1.0` (composer, `composer.json`)
- `livewire/livewire` `2.0` (composer, `composer.json`)
- `mockery/mockery` `1.3` (composer, `composer.json`)
- `orchestra/testbench` `4.7` (composer, `composer.json`)
- `phpstan/phpstan` `1.10` (composer, `composer.json`)
- `phpunit/phpunit` `8.5` (composer, `composer.json`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_50321157_a6ff_4aec_8586_82cd62122425["50321157-a6ff-4aec-8586-82cd62122425"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yaml_phpunit["ci.yaml#phpunit"]:::atlasJob
        job_ci_yaml_phpunit_legacy["ci.yaml#phpunit-legacy"]:::atlasJob
        job_cs_yaml_php_cs_fixer["cs.yaml#php-cs-fixer"]:::atlasJob
        job_cs_yaml_phpstan["cs.yaml#phpstan"]:::atlasJob
        job_pr_classifiers_yml_classify["pr-classifiers.yml#classify"]:::atlasJob
        job_publish_release_yaml_release["publish-release.yaml#release"]:::atlasJob
    end
    mod_50321157_a6ff_4aec_8586_82cd62122425 -->|BUILT_BY| job_ci_yaml_phpunit
    mod_50321157_a6ff_4aec_8586_82cd62122425 -->|BUILT_BY| job_ci_yaml_phpunit_legacy
    mod_50321157_a6ff_4aec_8586_82cd62122425 -->|BUILT_BY| job_cs_yaml_php_cs_fixer
    mod_50321157_a6ff_4aec_8586_82cd62122425 -->|BUILT_BY| job_cs_yaml_phpstan
    mod_50321157_a6ff_4aec_8586_82cd62122425 -->|BUILT_BY| job_pr_classifiers_yml_classify
    mod_50321157_a6ff_4aec_8586_82cd62122425 -->|DEPLOYED_BY| job_publish_release_yaml_release
```

- `50321157-a6ff-4aec-8586-82cd62122425` (code_module) --[BUILT_BY]--> `ci.yaml#phpunit` (ci_job)
- `50321157-a6ff-4aec-8586-82cd62122425` (code_module) --[BUILT_BY]--> `ci.yaml#phpunit-legacy` (ci_job)
- `50321157-a6ff-4aec-8586-82cd62122425` (code_module) --[BUILT_BY]--> `cs.yaml#php-cs-fixer` (ci_job)
- `50321157-a6ff-4aec-8586-82cd62122425` (code_module) --[BUILT_BY]--> `cs.yaml#phpstan` (ci_job)
- `50321157-a6ff-4aec-8586-82cd62122425` (code_module) --[BUILT_BY]--> `pr-classifiers.yml#classify` (ci_job)
- `50321157-a6ff-4aec-8586-82cd62122425` (code_module) --[DEPLOYED_BY]--> `publish-release.yaml#release` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — getsentry/sentry-laravel
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["getsentry/sentry-laravel (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_0_CI["CI (2 jobs)"]
      direction TB
      wf_0_CI(["Trigger: CI"]):::atlasWorkflow
      job_0_phpunit["phpunit"]:::atlasJob
      job_0_phpunit_legacy["phpunit-legacy"]:::atlasJob
      wf_0_CI --> job_0_phpunit
      wf_0_CI --> job_0_phpunit_legacy
    end
    pipeline_root --> wf_0_CI
    subgraph sg_wf_1_Code_style_and_static_analysis["Code style and static analysis (2 jobs)"]
      direction TB
      wf_1_Code_style_and_static_analysis(["Trigger: Code style and static analysis"]):::atlasWorkflow
      job_1_php_cs_fixer["php-cs-fixer"]:::atlasJob
      job_1_phpstan["phpstan"]:::atlasJob
      wf_1_Code_style_and_static_analysis --> job_1_php_cs_fixer
      wf_1_Code_style_and_static_analysis --> job_1_phpstan
    end
    pipeline_root --> wf_1_Code_style_and_static_analysis
    subgraph sg_wf_2_PR_classifiers["PR classifiers (1 jobs)"]
      direction TB
      wf_2_PR_classifiers(["Trigger: PR classifiers"]):::atlasWorkflow
      job_2_classify["classify"]:::atlasJob
      wf_2_PR_classifiers --> job_2_classify
    end
    pipeline_root --> wf_2_PR_classifiers
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_3_Prepare_Release["Prepare Release (1 jobs)"]
      direction TB
      wf_3_Prepare_Release(["Trigger: Prepare Release"]):::atlasWorkflow
      job_3_release["release"]:::atlasJob
      wf_3_Prepare_Release --> job_3_release
    end
    pipeline_root --> wf_3_Prepare_Release
  end
```
