---
title: Architecture — getsentry/sentry-java
description: Arc42 and Pipeline report for getsentry/sentry-java
---

# Repository Architecture Analysis: getsentry/sentry-java

## Metadata
- **SHA**: `a8ff28280a67d31e4586c14a5325329b31217b18`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.76
- **avg_cyclomatic_complexity**: 2.95
- **component_count**: 344
- **dead_code_count**: 80
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 91.12
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 2383
- **fitness_passed**: False
- **fitness_violation_count**: 53
- **framework**: Spring Boot
- **import_edges**: 100 entry(ies)
- **loc**: 380220
- **max_cognitive_complexity**: 167
- **max_cyclomatic_complexity**: 256
- **sloc**: 301327
- **test_file_count**: 844

# Architecture: getsentry/sentry-java

## Context
- **Repository**: `getsentry/sentry-java`
- **SHA**: `a8ff28280a67d31e4586c14a5325329b31217b18`
- **Ecosystem**: Java
- **Framework**: Spring Boot

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — getsentry/sentry-java
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["getsentry/sentry-java (344 components)"]):::atlasRoot
    subgraph sg_dir_0_sentry_samples["sentry-samples (205)"]
      direction TB
      dir_0_sentry_samples["sentry-samples (205)"]:::atlasCategory
      sub_0_0_sentry_samples_spring_boot_jakarta["sentry-samples-spring-boot-jakarta (16)"]:::atlasWorkflow
      dir_0_sentry_samples --> sub_0_0_sentry_samples_spring_boot_jakarta
      sub_0_1_sentry_samples_spring_boot_jakarta_log4j2["sentry-samples-spring-boot-jakarta-log4j2 (16)"]:::atlasWorkflow
      dir_0_sentry_samples --> sub_0_1_sentry_samples_spring_boot_jakarta_log4j2
      sub_0_2_sentry_samples_spring_boot_4["sentry-samples-spring-boot-4 (14)"]:::atlasWorkflow
      dir_0_sentry_samples --> sub_0_2_sentry_samples_spring_boot_4
      sub_0_more["+16 more submodules (159)"]:::atlasMore
      dir_0_sentry_samples --> sub_0_more
    end
    repo_root --> dir_0_sentry_samples
    subgraph sg_dir_1_sentry_spring_boot_4["sentry-spring-boot-4 (64)"]
      direction TB
      dir_1_sentry_spring_boot_4["sentry-spring-boot-4 (64)"]:::atlasCategory
      sub_1_0_src_agentFixture["src/agentFixture (12)"]:::atlasWorkflow
      dir_1_sentry_spring_boot_4 --> sub_1_0_src_agentFixture
      sub_1_1_src_integrationTest["src/integrationTest (12)"]:::atlasWorkflow
      dir_1_sentry_spring_boot_4 --> sub_1_1_src_integrationTest
      sub_1_2_src_integrationTestOtlp["src/integrationTestOtlp (11)"]:::atlasWorkflow
      dir_1_sentry_spring_boot_4 --> sub_1_2_src_integrationTestOtlp
      sub_1_more["+5 more submodules (29)"]:::atlasMore
      dir_1_sentry_spring_boot_4 --> sub_1_more
    end
    repo_root --> dir_1_sentry_spring_boot_4
    subgraph sg_dir_2_sentry_spring_7["sentry-spring-7 (20)"]
      direction TB
      dir_2_sentry_spring_7["sentry-spring-7 (20)"]:::atlasCategory
      sub_2_0_src_main["src/main (16)"]:::atlasWorkflow
      dir_2_sentry_spring_7 --> sub_2_0_src_main
      sub_2_1_src_test["src/test (4)"]:::atlasWorkflow
      dir_2_sentry_spring_7 --> sub_2_1_src_test
    end
    repo_root --> dir_2_sentry_spring_7
    subgraph sg_dir_3_sentry_spring_jakarta["sentry-spring-jakarta (20)"]
      direction TB
      dir_3_sentry_spring_jakarta["sentry-spring-jakarta (20)"]:::atlasCategory
      sub_3_0_src_main["src/main (16)"]:::atlasWorkflow
      dir_3_sentry_spring_jakarta --> sub_3_0_src_main
      sub_3_1_src_test["src/test (4)"]:::atlasWorkflow
      dir_3_sentry_spring_jakarta --> sub_3_1_src_test
    end
    repo_root --> dir_3_sentry_spring_jakarta
    subgraph sg_dir_4_sentry_spring["sentry-spring (19)"]
      direction TB
      dir_4_sentry_spring["sentry-spring (19)"]:::atlasCategory
      sub_4_0_src_main["src/main (15)"]:::atlasWorkflow
      dir_4_sentry_spring --> sub_4_0_src_main
      sub_4_1_src_test["src/test (4)"]:::atlasWorkflow
      dir_4_sentry_spring --> sub_4_1_src_test
    end
    repo_root --> dir_4_sentry_spring
    dir_other_modules["+2 more modules (16)"]:::atlasMore
    repo_root --> dir_other_modules
    sub_1_more -.->|"45 deps"| sub_2_0_src_main
    sub_1_more -.->|"16 deps"| sub_0_0_sentry_samples_spring_boot_jakarta
    sub_0_0_sentry_samples_spring_boot_jakarta -.->|"14 deps"| sub_1_0_src_agentFixture
    sub_1_0_src_agentFixture -.->|"14 deps"| sub_0_0_sentry_samples_spring_boot_jakarta
    sub_0_0_sentry_samples_spring_boot_jakarta -.->|"7 deps"| sub_1_1_src_integrationTest
    sub_1_1_src_integrationTest -.->|"7 deps"| sub_0_0_sentry_samples_spring_boot_jakarta
    sub_0_0_sentry_samples_spring_boot_jakarta -.->|"4 deps"| sub_1_more
    linkStyle 22 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
    linkStyle 23 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details

Showing top 60 representative components out of 344 across 7 module group(s):

- **Module `sentry-samples`** (205 components — API_ROUTE: 141, CONFIG: 35, SERVICE: 29)
- **Module `sentry-spring-boot-4`** (64 components — API_ROUTE: 43, CONFIG: 13, SERVICE: 8)
- **Module `sentry-spring-7`** (20 components — CONFIG: 16, API_ROUTE: 4)
- **Module `sentry-spring-jakarta`** (20 components — CONFIG: 16, API_ROUTE: 4)
- **Module `sentry-spring`** (19 components — CONFIG: 15, API_ROUTE: 4)
- **Module `sentry-spring-boot-jakarta`** (9 components — CONFIG: 7, API_ROUTE: 2)
- **Module `sentry-spring-boot`** (7 components — CONFIG: 5, API_ROUTE: 2)

- **SentryAutoConfiguration** (`sentry-spring-boot-4/src/main/java/io/sentry/spring/boot4/SentryAutoConfiguration.java`): CONFIG (deps: SentryAdviceConfiguration, SentryCaptureExceptionParameterPointcutConfiguration, SentryCheckInAdviceConfiguration, SentryCheckInPointcutConfiguration, SentryExceptionParameterAdviceConfiguration, SentryGraphql22AutoConfiguration (+7 more))
- **SentryAutoConfiguration** (`sentry-spring-boot-jakarta/src/main/java/io/sentry/spring/boot/jakarta/SentryAutoConfiguration.java`): CONFIG (deps: SentryAdviceConfiguration, SentryCaptureExceptionParameterPointcutConfiguration, SentryCheckInAdviceConfiguration, SentryCheckInPointcutConfiguration, SentryExceptionParameterAdviceConfiguration, SentryGraphql22AutoConfiguration (+7 more))
- **SentryAutoConfiguration** (`sentry-spring-boot/src/main/java/io/sentry/spring/boot/SentryAutoConfiguration.java`): CONFIG (deps: SentryAdviceConfiguration, SentryCaptureExceptionParameterPointcutConfiguration, SentryCheckInAdviceConfiguration, SentryCheckInPointcutConfiguration, SentryExceptionParameterAdviceConfiguration, SentryGraphqlAutoConfiguration (+6 more))
- **DistributedTracingController** (`sentry-spring-boot-4/src/integrationTestWebflux/kotlin/io/sentry/spring/boot4/webfluxintegrationtest/WebfluxIntegrationTestApplication.kt`): API_ROUTE (deps: GreetingController, PersonController, TodoController, WebfluxIntegrationTestApplication)
- **ExceptionHandlers** (`sentry-spring-7/src/test/kotlin/io/sentry/spring7/mvc/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: HelloController, SecurityConfiguration, SentryCaptureExceptionParameterConfiguration, SentryTracingConfiguration)
- **ExceptionHandlers** (`sentry-spring-jakarta/src/test/kotlin/io/sentry/spring/jakarta/mvc/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: HelloController, SecurityConfiguration, SentryCaptureExceptionParameterConfiguration, SentryTracingConfiguration)
- **ExceptionHandlers** (`sentry-spring/src/test/kotlin/io/sentry/spring/mvc/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: HelloController, SecurityConfiguration, SentryCaptureExceptionParameterConfiguration, SentryTracingConfiguration)
- **GreetingController** (`sentry-spring-boot-4/src/integrationTestWebflux/kotlin/io/sentry/spring/boot4/webfluxintegrationtest/WebfluxIntegrationTestApplication.kt`): API_ROUTE (deps: DistributedTracingController, PersonController, TodoController, WebfluxIntegrationTestApplication)
- **HelloController** (`sentry-spring-7/src/test/kotlin/io/sentry/spring7/mvc/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: ExceptionHandlers, SecurityConfiguration, SentryCaptureExceptionParameterConfiguration, SentryTracingConfiguration)
- **HelloController** (`sentry-spring-jakarta/src/test/kotlin/io/sentry/spring/jakarta/mvc/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: ExceptionHandlers, SecurityConfiguration, SentryCaptureExceptionParameterConfiguration, SentryTracingConfiguration)
- **HelloController** (`sentry-spring/src/test/kotlin/io/sentry/spring/mvc/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: ExceptionHandlers, SecurityConfiguration, SentryCaptureExceptionParameterConfiguration, SentryTracingConfiguration)
- **PersonController** (`sentry-spring-boot-4/src/integrationTestWebflux/kotlin/io/sentry/spring/boot4/webfluxintegrationtest/WebfluxIntegrationTestApplication.kt`): API_ROUTE (deps: DistributedTracingController, GreetingController, TodoController, WebfluxIntegrationTestApplication)
- **TodoController** (`sentry-spring-boot-4/src/integrationTestWebflux/kotlin/io/sentry/spring/boot4/webfluxintegrationtest/WebfluxIntegrationTestApplication.kt`): API_ROUTE (deps: DistributedTracingController, GreetingController, PersonController, WebfluxIntegrationTestApplication)
- **WebfluxIntegrationTestApplication** (`sentry-spring-boot-4/src/integrationTestWebflux/kotlin/io/sentry/spring/boot4/webfluxintegrationtest/WebfluxIntegrationTestApplication.kt`): CONFIG (deps: DistributedTracingController, GreetingController, PersonController, TodoController)
- **SentryTracingConfiguration** (`sentry-spring-7/src/main/java/io/sentry/spring7/tracing/SentryTracingConfiguration.java`): CONFIG (deps: SentryAdviceConfiguration, SentrySpanPointcutConfiguration, SentryTransactionPointcutConfiguration)
- **SentryTracingConfiguration** (`sentry-spring-jakarta/src/main/java/io/sentry/spring/jakarta/tracing/SentryTracingConfiguration.java`): CONFIG (deps: SentryAdviceConfiguration, SentrySpanPointcutConfiguration, SentryTransactionPointcutConfiguration)
- **SentryTracingConfiguration** (`sentry-spring/src/main/java/io/sentry/spring/tracing/SentryTracingConfiguration.java`): CONFIG (deps: SentryAdviceConfiguration, SentrySpanPointcutConfiguration, SentryTransactionPointcutConfiguration)
- **AgentFixtureApplication** (`sentry-spring-boot-4/src/agentFixture/kotlin/io/sentry/spring/boot4/agentfixture/AgentFixtureApplication.kt`): CONFIG (deps: PersonController, PersonService)
- **ExceptionHandlers** (`sentry-spring-boot-4/src/test/kotlin/io/sentry/spring/boot4/it/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: HelloController, SecurityConfiguration)
- **ExceptionHandlers** (`sentry-spring-boot-jakarta/src/test/kotlin/io/sentry/spring/boot/jakarta/it/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: HelloController, SecurityConfiguration)
- **ExceptionHandlers** (`sentry-spring-boot/src/test/kotlin/io/sentry/spring/boot/it/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: HelloController, SecurityConfiguration)
- **HelloController** (`sentry-spring-boot-4/src/test/kotlin/io/sentry/spring/boot4/it/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: ExceptionHandlers, SecurityConfiguration)
- **HelloController** (`sentry-spring-boot-jakarta/src/test/kotlin/io/sentry/spring/boot/jakarta/it/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: ExceptionHandlers, SecurityConfiguration)
- **HelloController** (`sentry-spring-boot/src/test/kotlin/io/sentry/spring/boot/it/SentrySpringIntegrationTest.kt`): API_ROUTE (deps: ExceptionHandlers, SecurityConfiguration)
- **IntegrationTestApplication** (`sentry-spring-boot-4/src/integrationTest/kotlin/io/sentry/spring/boot4/integrationtest/IntegrationTestApplication.kt`): CONFIG (deps: PersonController, PersonService)
- **IntegrationTestApplication** (`sentry-spring-boot-4/src/integrationTestOtelNoAgent/kotlin/io/sentry/spring/boot4/otelnoagentintegrationtest/IntegrationTestApplication.kt`): CONFIG (deps: PersonController, PersonService)
- **IntegrationTestApplication** (`sentry-spring-boot-4/src/integrationTestOtlp/kotlin/io/sentry/spring/boot4/otlpintegrationtest/IntegrationTestApplication.kt`): CONFIG (deps: PersonController, PersonService)
- **PersonController** (`sentry-spring-boot-4/src/agentFixture/kotlin/io/sentry/spring/boot4/agentfixture/AgentFixtureApplication.kt`): API_ROUTE (deps: AgentFixtureApplication, PersonService)
- **PersonController** (`sentry-spring-boot-4/src/integrationTest/kotlin/io/sentry/spring/boot4/integrationtest/IntegrationTestApplication.kt`): API_ROUTE (deps: IntegrationTestApplication, PersonService)
- **PersonController** (`sentry-spring-boot-4/src/integrationTestOtelNoAgent/kotlin/io/sentry/spring/boot4/otelnoagentintegrationtest/IntegrationTestApplication.kt`): API_ROUTE (deps: IntegrationTestApplication, PersonService)
- **PersonController** (`sentry-spring-boot-4/src/integrationTestOtlp/kotlin/io/sentry/spring/boot4/otlpintegrationtest/IntegrationTestApplication.kt`): API_ROUTE (deps: IntegrationTestApplication, PersonService)
- **PersonService** (`sentry-spring-boot-4/src/agentFixture/kotlin/io/sentry/spring/boot4/agentfixture/AgentFixtureApplication.kt`): SERVICE (deps: AgentFixtureApplication, PersonController)
- **PersonService** (`sentry-spring-boot-4/src/integrationTest/kotlin/io/sentry/spring/boot4/integrationtest/IntegrationTestApplication.kt`): SERVICE (deps: IntegrationTestApplication, PersonController)
- **PersonService** (`sentry-spring-boot-4/src/integrationTestOtelNoAgent/kotlin/io/sentry/spring/boot4/otelnoagentintegrationtest/IntegrationTestApplication.kt`): SERVICE (deps: IntegrationTestApplication, PersonController)
- **PersonService** (`sentry-spring-boot-4/src/integrationTestOtlp/kotlin/io/sentry/spring/boot4/otlpintegrationtest/IntegrationTestApplication.kt`): SERVICE (deps: IntegrationTestApplication, PersonController)
- **SentryCaptureExceptionParameterConfiguration** (`sentry-spring-7/src/main/java/io/sentry/spring7/exception/SentryCaptureExceptionParameterConfiguration.java`): CONFIG (deps: SentryCaptureExceptionParameterPointcutConfiguration, SentryExceptionParameterAdviceConfiguration)
- **SentryCaptureExceptionParameterConfiguration** (`sentry-spring-jakarta/src/main/java/io/sentry/spring/jakarta/exception/SentryCaptureExceptionParameterConfiguration.java`): CONFIG (deps: SentryCaptureExceptionParameterPointcutConfiguration, SentryExceptionParameterAdviceConfiguration)
- **SentryCaptureExceptionParameterConfiguration** (`sentry-spring/src/main/java/io/sentry/spring/exception/SentryCaptureExceptionParameterConfiguration.java`): CONFIG (deps: SentryCaptureExceptionParameterPointcutConfiguration, SentryExceptionParameterAdviceConfiguration)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-4-log4j2/src/main/java/io/sentry/samples/spring/boot4/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-4-opentelemetry-noagent/src/main/java/io/sentry/samples/spring/boot4/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-4-opentelemetry/src/main/java/io/sentry/samples/spring/boot4/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-4-otlp/src/main/java/io/sentry/samples/spring/boot4/otlp/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-4/src/main/java/io/sentry/samples/spring/boot4/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-jakarta-log4j2/src/main/java/io/sentry/samples/spring/boot/jakarta/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-jakarta-opentelemetry-noagent/src/main/java/io/sentry/samples/spring/boot/jakarta/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-jakarta-opentelemetry/src/main/java/io/sentry/samples/spring/boot/jakarta/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-jakarta/src/main/java/io/sentry/samples/spring/boot/jakarta/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-opentelemetry-noagent/src/main/java/io/sentry/samples/spring/boot/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot-opentelemetry/src/main/java/io/sentry/samples/spring/boot/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **AssigneeController** (`sentry-samples/sentry-samples-spring-boot/src/main/java/io/sentry/samples/spring/boot/graphql/AssigneeController.java`): API_ROUTE (deps: ProjectController)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-4-log4j2/src/main/java/io/sentry/samples/spring/boot4/CacheController.java`): API_ROUTE (deps: TodoService)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-4-opentelemetry/src/main/java/io/sentry/samples/spring/boot4/CacheController.java`): API_ROUTE (deps: TodoService)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-4-otlp/src/main/java/io/sentry/samples/spring/boot4/otlp/CacheController.java`): API_ROUTE (deps: TodoService)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-4-webflux/src/main/java/io/sentry/samples/spring/boot4/CacheController.java`): API_ROUTE (deps: TodoService)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-4/src/main/java/io/sentry/samples/spring/boot4/CacheController.java`): API_ROUTE (deps: TodoService)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-jakarta-log4j2/src/main/java/io/sentry/samples/spring/boot/jakarta/CacheController.java`): API_ROUTE (deps: TodoService)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-jakarta-opentelemetry-noagent/src/main/java/io/sentry/samples/spring/boot/jakarta/CacheController.java`): API_ROUTE (deps: TodoService)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-jakarta-opentelemetry/src/main/java/io/sentry/samples/spring/boot/jakarta/CacheController.java`): API_ROUTE (deps: TodoService)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-jakarta/src/main/java/io/sentry/samples/spring/boot/jakarta/CacheController.java`): API_ROUTE (deps: TodoService)
- **CacheController** (`sentry-samples/sentry-samples-spring-boot-webflux-jakarta/src/main/java/io/sentry/samples/spring/boot/jakarta/CacheController.java`): API_ROUTE (deps: TodoService)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (28.74/100)
- **Technical Debt Score**: 71.26
- **Estimated Remediation Effort**: 405.54h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=2.95, max_cc=256, duplication=91.12%, dead_code=80 |
| Dependency Health | `B` | 81.57 | 0.15 | dependencies=175, outdated=0, vulnerable=12, has_lockfile=False |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=1.76, max_cognitive=167, fitness_violations=53, oversized_files=21 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=23, operational_antipatterns=36, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=120, secrets=0, pipeline_security_findings=29 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AgentFixtureApplication -> PersonController -> AgentFixtureApplication)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AgentFixtureApplication -> PersonController -> IntegrationTestApplication -> PersonService -> AgentFixtureApplication)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AgentFixtureApplication -> PersonController -> PersonService -> AgentFixtureApplication)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AgentFixtureApplication -> PersonService -> AgentFixtureApplication)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AgentFixtureApplication -> PersonService -> IntegrationTestApplication -> PersonController -> AgentFixtureApplication)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AgentFixtureApplication -> PersonService -> PersonController -> AgentFixtureApplication)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (CacheController -> TodoCache -> CacheController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> PersonController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> PersonController -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> PersonController -> TodoController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> PersonController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> PersonController -> WebfluxIntegrationTestApplication -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> TodoController -> PersonController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> TodoController -> PersonController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> TodoController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> TodoController -> WebfluxIntegrationTestApplication -> PersonController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> WebfluxIntegrationTestApplication -> PersonController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> WebfluxIntegrationTestApplication -> PersonController -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> WebfluxIntegrationTestApplication -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> GreetingController -> WebfluxIntegrationTestApplication -> TodoController -> PersonController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> GreetingController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> GreetingController -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> GreetingController -> TodoController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> GreetingController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> GreetingController -> WebfluxIntegrationTestApplication -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> TodoController -> GreetingController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> TodoController -> GreetingController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> TodoController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> TodoController -> WebfluxIntegrationTestApplication -> GreetingController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> WebfluxIntegrationTestApplication -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> WebfluxIntegrationTestApplication -> GreetingController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> WebfluxIntegrationTestApplication -> GreetingController -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> WebfluxIntegrationTestApplication -> TodoController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> PersonController -> WebfluxIntegrationTestApplication -> TodoController -> GreetingController -> DistributedTracingController)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DistributedTracingController -> TodoController -> DistributedTracingController)
- ... (+13 more fitness violations)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 175 | **Vulnerabilities**: 120 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-293q-567p-wmwq`** `org.springframework.security:spring-security-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-293q-567p-wmwq`** `org.springframework.security:spring-security-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-293q-567p-wmwq`** `org.springframework.security:spring-security-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2jrg-rf5x-568g`** `org.springframework.security:spring-security-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2jrg-rf5x-568g`** `org.springframework.security:spring-security-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2jrg-rf5x-568g`** `org.springframework.security:spring-security-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m8h-fgr8-2q9w`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m8h-fgr8-2q9w`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m8h-fgr8-2q9w`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-36p3-wjmg-h94x`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-36p3-wjmg-h94x`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-36p3-wjmg-h94x`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3chg-m5w7-qfv5`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3chg-m5w7-qfv5`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3chg-m5w7-qfv5`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3h6f-g5f3-gc4w`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3h6f-g5f3-gc4w`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3h6f-g5f3-gc4w`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4773-3jfm-qmx3`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4773-3jfm-qmx3`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4773-3jfm-qmx3`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4vpr-xfrp-cj64`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4vpr-xfrp-cj64`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4vpr-xfrp-cj64`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4vrc-j85c-598c`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4vrc-j85c-598c`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4vrc-j85c-598c`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4wrg-8wpc-h923`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4wrg-8wpc-h923`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4wrg-8wpc-h923`** `org.springframework.security:spring-security-config` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6hcq-hmm3-jj3c`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6hcq-hmm3-jj3c`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6hcq-hmm3-jj3c`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6p4f-wcwh-5vvm`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6p4f-wcwh-5vvm`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6p4f-wcwh-5vvm`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-72pg-x5f8-j25j`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-72pg-x5f8-j25j`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-72pg-x5f8-j25j`** `org.springframework:spring-webmvc` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7cjh-xx4r-qh3f`** `io.sentry:sentry-android` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `com.netflix.graphql.dgs:graphql-dgs-spring-boot-starter` `*` (Maven, `sentry-samples/sentry-samples-netflix-dgs/build.gradle.kts`)
- `com.netflix.graphql.dgs:graphql-error-types` `4.9.2` (Maven, `sentry-graphql-22/build.gradle.kts`)
- `com.netflix.graphql.dgs:graphql-error-types` `4.9.2` (Maven, `sentry-graphql-core/build.gradle.kts`)
- `com.netflix.graphql.dgs:graphql-error-types` `4.9.2` (Maven, `sentry-graphql/build.gradle.kts`)
- `io.sentry:sentry` `*` (Maven, `sentry-samples/sentry-samples-console/build.gradle.kts`)
- `io.sentry:sentry` `*` (Maven, `sentry-samples/sentry-samples-ktor-client/build.gradle.kts`)
- `io.sentry:sentry` `*` (Maven, `sentry-samples/sentry-samples-openfeign/build.gradle.kts`)
- `io.sentry:sentry-android` `*` (Maven, `sentry-android-integration-tests/sentry-samples-android/build.gradle.kts`)
- `io.sentry:sentry-android` `*` (Maven, `sentry-android-integration-tests/sentry-uitest-android/build.gradle.kts`)
- `io.sentry:sentry-android` `*` (Maven, `sentry-android-integration-tests/test-app-size/build.gradle.kts`)
- `io.sentry:sentry-android-core` `*` (Maven, `sentry-android-integration-tests/sentry-uitest-android-critical/build.gradle.kts`)
- `io.sentry:sentry-android-core` `*` (Maven, `sentry-android-integration-tests/sentry-uitest-android/build.gradle.kts`)
- `io.sentry:sentry-android-distribution` `*` (Maven, `sentry-android-integration-tests/sentry-samples-android/build.gradle.kts`)
- `io.sentry:sentry-android-fragment` `*` (Maven, `sentry-android-integration-tests/sentry-samples-android/build.gradle.kts`)
- `io.sentry:sentry-android-fragment` `*` (Maven, `sentry-android-integration-tests/test-app-size/build.gradle.kts`)
- `io.sentry:sentry-android-navigation` `*` (Maven, `sentry-android-integration-tests/sentry-samples-android/build.gradle.kts`)
- `io.sentry:sentry-android-navigation3` `*` (Maven, `sentry-android-integration-tests/sentry-samples-android/build.gradle.kts`)
- `io.sentry:sentry-android-sqlite` `*` (Maven, `sentry-android-integration-tests/sentry-samples-android/build.gradle.kts`)
- `io.sentry:sentry-android-sqlite` `*` (Maven, `sentry-android-integration-tests/test-app-size/build.gradle.kts`)
- `io.sentry:sentry-android-timber` `*` (Maven, `sentry-android-integration-tests/sentry-samples-android/build.gradle.kts`)
- `io.sentry:sentry-android-timber` `*` (Maven, `sentry-android-integration-tests/test-app-size/build.gradle.kts`)
- `io.sentry:sentry-async-profiler` `*` (Maven, `sentry-samples/sentry-samples-console-opentelemetry-noagent/build.gradle.kts`)
- `io.sentry:sentry-async-profiler` `*` (Maven, `sentry-samples/sentry-samples-console-otlp/build.gradle.kts`)
- `io.sentry:sentry-async-profiler` `*` (Maven, `sentry-samples/sentry-samples-console/build.gradle.kts`)
- `io.sentry:sentry-async-profiler` `*` (Maven, `sentry-samples/sentry-samples-spring-7/build.gradle.kts`)
- `io.sentry:sentry-async-profiler` `*` (Maven, `sentry-samples/sentry-samples-spring-boot-4-log4j2/build.gradle.kts`)
- `io.sentry:sentry-async-profiler` `*` (Maven, `sentry-samples/sentry-samples-spring-boot-4-opentelemetry-noagent/build.gradle.kts`)
- `io.sentry:sentry-async-profiler` `*` (Maven, `sentry-samples/sentry-samples-spring-boot-4-opentelemetry/build.gradle.kts`)
- `io.sentry:sentry-async-profiler` `*` (Maven, `sentry-samples/sentry-samples-spring-boot-4-otlp/build.gradle.kts`)
- `io.sentry:sentry-async-profiler` `*` (Maven, `sentry-samples/sentry-samples-spring-boot-4-webflux/build.gradle.kts`)
- ... (+145 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_sentry["sentry"]:::atlasCategory
        mod_sentry_android["sentry-android"]:::atlasCategory
        mod_sentry_android_core["sentry-android-core"]:::atlasCategory
        mod_sentry_android_integration_tests["sentry-android-integration-tests"]:::atlasCategory
        mod_sentry_android_replay["sentry-android-replay"]:::atlasCategory
        mod_sentry_servlet["sentry-servlet"]:::atlasCategory
        mod_sentry_spring["sentry-spring"]:::atlasCategory
        mod_sentry_spring_7["sentry-spring-7"]:::atlasCategory
        mod_sentry_spring_boot["sentry-spring-boot"]:::atlasCategory
        mod_sentry_spring_boot_4["sentry-spring-boot-4"]:::atlasCategory
        mod_sentry_spring_boot_jakarta["sentry-spring-boot-jakarta"]:::atlasCategory
        mod_sentry_spring_jakarta["sentry-spring-jakarta"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_agp_matrix_yml_agp_matrix_compatibility["agp-matrix.yml#agp-matrix-compatibility"]:::atlasJob
        job_build_yml_build["build.yml#build"]:::atlasJob
        job_integration_tests_size_yml_build["integration-tests-size.yml#build"]:::atlasJob
        job_integration_tests_yml_integration_tests["integration-tests.yml#integration-tests"]:::atlasJob
        job_replay_dependency_matrix_yml_replay_dependency_matrix["replay-dependency-matrix.yml#replay-dependency-matrix"]:::atlasJob
        job_spring_boot_2_matrix_yml_spring_boot_2_matrix["spring-boot-2-matrix.yml#spring-boot-2-matrix"]:::atlasJob
        job_spring_boot_3_matrix_yml_spring_boot_3_matrix["spring-boot-3-matrix.yml#spring-boot-3-matrix"]:::atlasJob
        job_spring_boot_4_matrix_yml_spring_boot_4_matrix["spring-boot-4-matrix.yml#spring-boot-4-matrix"]:::atlasJob
    end
    mod_sentry -->|BUILT_BY| job_build_yml_build
    mod_sentry -->|BUILT_BY| job_integration_tests_size_yml_build
    mod_sentry -->|BUILT_BY| job_integration_tests_yml_integration_tests
    mod_sentry -->|BUILT_BY| job_replay_dependency_matrix_yml_replay_dependency_matrix
    mod_sentry -->|BUILT_BY| job_spring_boot_2_matrix_yml_spring_boot_2_matrix
    mod_sentry -->|BUILT_BY| job_spring_boot_3_matrix_yml_spring_boot_3_matrix
    mod_sentry -->|BUILT_BY| job_spring_boot_4_matrix_yml_spring_boot_4_matrix
    mod_sentry -->|DEPLOYED_BY| job_agp_matrix_yml_agp_matrix_compatibility
    mod_sentry_android -->|BUILT_BY| job_build_yml_build
    mod_sentry_android -->|BUILT_BY| job_integration_tests_size_yml_build
    mod_sentry_android -->|BUILT_BY| job_replay_dependency_matrix_yml_replay_dependency_matrix
    mod_sentry_android -->|DEPLOYED_BY| job_agp_matrix_yml_agp_matrix_compatibility
    mod_sentry_android_core -->|BUILT_BY| job_build_yml_build
    mod_sentry_android_integration_tests -->|BUILT_BY| job_integration_tests_size_yml_build
    mod_sentry_android_replay -->|BUILT_BY| job_replay_dependency_matrix_yml_replay_dependency_matrix
    mod_sentry_android_replay -->|DEPLOYED_BY| job_agp_matrix_yml_agp_matrix_compatibility
    mod_sentry_servlet -->|BUILT_BY| job_integration_tests_yml_integration_tests
    mod_sentry_spring -->|BUILT_BY| job_spring_boot_2_matrix_yml_spring_boot_2_matrix
    mod_sentry_spring -->|BUILT_BY| job_spring_boot_3_matrix_yml_spring_boot_3_matrix
    mod_sentry_spring -->|BUILT_BY| job_spring_boot_4_matrix_yml_spring_boot_4_matrix
    mod_sentry_spring_7 -->|BUILT_BY| job_spring_boot_4_matrix_yml_spring_boot_4_matrix
    mod_sentry_spring_boot -->|BUILT_BY| job_spring_boot_2_matrix_yml_spring_boot_2_matrix
    mod_sentry_spring_boot -->|BUILT_BY| job_spring_boot_3_matrix_yml_spring_boot_3_matrix
    mod_sentry_spring_boot -->|BUILT_BY| job_spring_boot_4_matrix_yml_spring_boot_4_matrix
    mod_sentry_spring_boot_4 -->|BUILT_BY| job_spring_boot_4_matrix_yml_spring_boot_4_matrix
    mod_sentry_spring_boot_jakarta -->|BUILT_BY| job_spring_boot_3_matrix_yml_spring_boot_3_matrix
    mod_sentry_spring_jakarta -->|BUILT_BY| job_spring_boot_3_matrix_yml_spring_boot_3_matrix
```

- `sentry` (code_module) --[BUILT_BY]--> `build.yml#build` (ci_job)
- `sentry` (code_module) --[BUILT_BY]--> `integration-tests-size.yml#build` (ci_job)
- `sentry` (code_module) --[BUILT_BY]--> `integration-tests.yml#integration-tests` (ci_job)
- `sentry` (code_module) --[BUILT_BY]--> `replay-dependency-matrix.yml#replay-dependency-matrix` (ci_job)
- `sentry` (code_module) --[BUILT_BY]--> `spring-boot-2-matrix.yml#spring-boot-2-matrix` (ci_job)
- `sentry` (code_module) --[BUILT_BY]--> `spring-boot-3-matrix.yml#spring-boot-3-matrix` (ci_job)
- `sentry` (code_module) --[BUILT_BY]--> `spring-boot-4-matrix.yml#spring-boot-4-matrix` (ci_job)
- `sentry` (code_module) --[DEPLOYED_BY]--> `agp-matrix.yml#agp-matrix-compatibility` (ci_job)
- `sentry-android` (code_module) --[BUILT_BY]--> `build.yml#build` (ci_job)
- `sentry-android` (code_module) --[BUILT_BY]--> `integration-tests-size.yml#build` (ci_job)
- `sentry-android` (code_module) --[BUILT_BY]--> `replay-dependency-matrix.yml#replay-dependency-matrix` (ci_job)
- `sentry-android` (code_module) --[DEPLOYED_BY]--> `agp-matrix.yml#agp-matrix-compatibility` (ci_job)
- `sentry-android-core` (code_module) --[BUILT_BY]--> `build.yml#build` (ci_job)
- `sentry-android-integration-tests` (code_module) --[BUILT_BY]--> `integration-tests-size.yml#build` (ci_job)
- `sentry-android-replay` (code_module) --[BUILT_BY]--> `replay-dependency-matrix.yml#replay-dependency-matrix` (ci_job)
- `sentry-android-replay` (code_module) --[DEPLOYED_BY]--> `agp-matrix.yml#agp-matrix-compatibility` (ci_job)
- `sentry-servlet` (code_module) --[BUILT_BY]--> `integration-tests.yml#integration-tests` (ci_job)
- `sentry-spring` (code_module) --[BUILT_BY]--> `spring-boot-2-matrix.yml#spring-boot-2-matrix` (ci_job)
- `sentry-spring` (code_module) --[BUILT_BY]--> `spring-boot-3-matrix.yml#spring-boot-3-matrix` (ci_job)
- `sentry-spring` (code_module) --[BUILT_BY]--> `spring-boot-4-matrix.yml#spring-boot-4-matrix` (ci_job)
- `sentry-spring-7` (code_module) --[BUILT_BY]--> `spring-boot-4-matrix.yml#spring-boot-4-matrix` (ci_job)
- `sentry-spring-boot` (code_module) --[BUILT_BY]--> `spring-boot-2-matrix.yml#spring-boot-2-matrix` (ci_job)
- `sentry-spring-boot` (code_module) --[BUILT_BY]--> `spring-boot-3-matrix.yml#spring-boot-3-matrix` (ci_job)
- `sentry-spring-boot` (code_module) --[BUILT_BY]--> `spring-boot-4-matrix.yml#spring-boot-4-matrix` (ci_job)
- `sentry-spring-boot-4` (code_module) --[BUILT_BY]--> `spring-boot-4-matrix.yml#spring-boot-4-matrix` (ci_job)
- `sentry-spring-boot-jakarta` (code_module) --[BUILT_BY]--> `spring-boot-3-matrix.yml#spring-boot-3-matrix` (ci_job)
- `sentry-spring-jakarta` (code_module) --[BUILT_BY]--> `spring-boot-3-matrix.yml#spring-boot-3-matrix` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — getsentry/sentry-java
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["getsentry/sentry-java (23 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (16 workflows · 21 jobs)"]
    direction TB
    subgraph sg_wf_3_Changes_In_High_Risk_Code["Changes In High Risk Code (2 jobs)"]
      direction TB
      wf_3_Changes_In_High_Risk_Code(["Trigger: Changes In High Risk Code"]):::atlasWorkflow
      job_3_files_changed["files-changed"]:::atlasJob
      job_3_validate_high_risk_code["validate-high-risk-code"]:::atlasJob
      wf_3_Changes_In_High_Risk_Code --> job_3_files_changed
      job_3_files_changed --> job_3_validate_high_risk_code
    end
    pipeline_root --> wf_3_Changes_In_High_Risk_Code
    subgraph sg_wf_19_Spring_Boot_2_x_Matrix["Spring Boot 2.x Matrix (2 jobs)"]
      direction TB
      wf_19_Spring_Boot_2_x_Matrix(["Trigger: Spring Boot 2.x Matrix"]):::atlasWorkflow
      job_19_versions["versions"]:::atlasJob
      job_19_spring_boot_2_matrix["spring-boot-2-matrix"]:::atlasJob
      wf_19_Spring_Boot_2_x_Matrix --> job_19_versions
      job_19_versions --> job_19_spring_boot_2_matrix
    end
    pipeline_root --> wf_19_Spring_Boot_2_x_Matrix
    subgraph sg_wf_20_Spring_Boot_3_x_Matrix["Spring Boot 3.x Matrix (2 jobs)"]
      direction TB
      wf_20_Spring_Boot_3_x_Matrix(["Trigger: Spring Boot 3.x Matrix"]):::atlasWorkflow
      job_20_versions["versions"]:::atlasJob
      job_20_spring_boot_3_matrix["spring-boot-3-matrix"]:::atlasJob
      wf_20_Spring_Boot_3_x_Matrix --> job_20_versions
      job_20_versions --> job_20_spring_boot_3_matrix
    end
    pipeline_root --> wf_20_Spring_Boot_3_x_Matrix
    subgraph sg_wf_21_Spring_Boot_4_x_Matrix["Spring Boot 4.x Matrix (2 jobs)"]
      direction TB
      wf_21_Spring_Boot_4_x_Matrix(["Trigger: Spring Boot 4.x Matrix"]):::atlasWorkflow
      job_21_versions["versions"]:::atlasJob
      job_21_spring_boot_4_matrix["spring-boot-4-matrix"]:::atlasJob
      wf_21_Spring_Boot_4_x_Matrix --> job_21_versions
      job_21_versions --> job_21_spring_boot_4_matrix
    end
    pipeline_root --> wf_21_Spring_Boot_4_x_Matrix
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_9_Generate_Javadocs["Generate Javadocs (1 jobs)"]
      direction TB
      wf_9_Generate_Javadocs(["Trigger: Generate Javadocs"]):::atlasWorkflow
      job_9_build_and_deploy_javadocs["build-and-deploy-javadocs"]:::atlasJob
      wf_9_Generate_Javadocs --> job_9_build_and_deploy_javadocs
    end
    pipeline_root --> wf_9_Generate_Javadocs
    subgraph sg_wf_14_Build_Release_Artifacts["Build Release Artifacts (1 jobs)"]
      direction TB
      wf_14_Build_Release_Artifacts(["Trigger: Build Release Artifacts"]):::atlasWorkflow
      job_14_release["release"]:::atlasJob
      wf_14_Build_Release_Artifacts --> job_14_release
    end
    pipeline_root --> wf_14_Build_Release_Artifacts
    subgraph sg_wf_15_Automation__Notify_issues_for_release["Automation: Notify issues for release (1 jobs)"]
      direction TB
      wf_15_Automation__Notify_issues_for_release(["Trigger: Automation: Notify issues for release"]):::atlasWorkflow
      job_15_release_comment_issues["release-comment-issues"]:::atlasJob
      wf_15_Automation__Notify_issues_for_release --> job_15_release_comment_issues
    end
    pipeline_root --> wf_15_Automation__Notify_issues_for_release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_4_Check_Tombstone_Proto_Schema["Check Tombstone Proto Schema (1 jobs)"]
      direction TB
      wf_4_Check_Tombstone_Proto_Schema(["Trigger: Check Tombstone Proto Schema"]):::atlasWorkflow
      job_4_check["check"]:::atlasJob
      wf_4_Check_Tombstone_Proto_Schema --> job_4_check
    end
    pipeline_root --> wf_4_Check_Tombstone_Proto_Schema
    subgraph sg_wf_22_Update_Dependencies["Update Dependencies (1 jobs)"]
      direction TB
      wf_22_Update_Dependencies(["Trigger: Update Dependencies"]):::atlasWorkflow
      job_22_native["native"]:::atlasJob
      wf_22_Update_Dependencies --> job_22_native
    end
    pipeline_root --> wf_22_Update_Dependencies
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_5_CodeQL["CodeQL (1 jobs)"]
      direction TB
      wf_5_CodeQL(["Trigger: CodeQL"]):::atlasWorkflow
      job_5_analyze["analyze"]:::atlasJob
      wf_5_CodeQL --> job_5_analyze
    end
    pipeline_root --> wf_5_CodeQL
  end
  wf_more["+13 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
