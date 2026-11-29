---
title: Architecture — apache/wicket
description: Arc42 and Pipeline report for apache/wicket
---

# Repository Architecture Analysis: apache/wicket

## Metadata
- **SHA**: `3260b89763fd3f2af93dfc7a842d0239629db69b`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.25
- **avg_cyclomatic_complexity**: 2.19
- **component_count**: 42
- **dead_code_count**: 24
- **dead_code_symbols**: 24 entry(ies)
- **duplication_pct**: 89.11
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 3417
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Spring Boot
- **import_edges**: 100 entry(ies)
- **loc**: 453186
- **max_cognitive_complexity**: 93
- **max_cyclomatic_complexity**: 56
- **sloc**: 236297
- **test_file_count**: 2736

# Architecture: apache/wicket

## Context
- **Repository**: `apache/wicket`
- **SHA**: `3260b89763fd3f2af93dfc7a842d0239629db69b`
- **Ecosystem**: Java
- **Framework**: Spring Boot

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — apache/wicket
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["apache/wicket (42 components)"]):::atlasRoot
    dir_0_testing["testing (5)"]:::atlasCategory
    repo_root --> dir_0_testing
    dir_1_wicket_native_websocket["wicket-native-websocket (4)"]:::atlasCategory
    repo_root --> dir_1_wicket_native_websocket
    dir_2_archetypes["archetypes (2)"]:::atlasCategory
    repo_root --> dir_2_archetypes
    dir_3_wicket_examples["wicket-examples (2)"]:::atlasCategory
    repo_root --> dir_3_wicket_examples
    dir_4_wicket_experimental["wicket-experimental (2)"]:::atlasCategory
    repo_root --> dir_4_wicket_experimental
    dir_other_modules["+27 more modules (27)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details
- **wicket-archetype-quickstart** (`archetypes/quickstart/pom.xml`): MODULE
- **${artifactId}** (`archetypes/quickstart/src/main/resources/archetype-resources/pom.xml`): MODULE
- **wicket-parent** (`pom.xml`): MODULE
- **wicket-arquillian-testing** (`testing/wicket-arquillian/pom.xml`): MODULE
- **wicket-common-tests** (`testing/wicket-common-tests/pom.xml`): MODULE
- **wicket-js-tests** (`testing/wicket-js-tests/pom.xml`): MODULE
- **wicket-threadtest** (`testing/wicket-threadtest/pom.xml`): MODULE
- **wicket** (`wicket/pom.xml`): MODULE
- **wicket-auth-roles** (`wicket-auth-roles/pom.xml`): MODULE
- **wicket-bean-validation** (`wicket-bean-validation/pom.xml`): MODULE
- **wicket-benchmarks** (`wicket-benchmarks/pom.xml`): MODULE
- **wicket-bom** (`wicket-bom/pom.xml`): MODULE
- **wicket-cdi** (`wicket-cdi/pom.xml`): MODULE
- **wicket-cdi-tests** (`wicket-cdi-tests/pom.xml`): MODULE
- **wicket-core** (`wicket-core/pom.xml`): MODULE
- **wicket-core-tests** (`wicket-core-tests/pom.xml`): MODULE
- **wicket-coverage** (`wicket-coverage/pom.xml`): MODULE
- **wicket-devutils** (`wicket-devutils/pom.xml`): MODULE
- **wicket-eclipse-settings** (`wicket-eclipse-settings/pom.xml`): MODULE
- **wicket-examples** (`wicket-examples/pom.xml`): MODULE
- **wicket-experimental** (`wicket-experimental/pom.xml`): MODULE
- **wicket-metrics** (`wicket-experimental/wicket-metrics/pom.xml`): MODULE
- **wicket-extensions** (`wicket-extensions/pom.xml`): MODULE
- **wicket-extensions-tester** (`wicket-extensions-tester/pom.xml`): MODULE
- **wicket-guice** (`wicket-guice/pom.xml`): MODULE
- **wicket-ioc** (`wicket-ioc/pom.xml`): MODULE
- **wicket-jmx** (`wicket-jmx/pom.xml`): MODULE
- **wicket-migration** (`wicket-migration/pom.xml`): MODULE
- **wicket-native-websocket** (`wicket-native-websocket/pom.xml`): MODULE
- **wicket-native-websocket-core** (`wicket-native-websocket/wicket-native-websocket-core/pom.xml`): MODULE
- **wicket-native-websocket-javax** (`wicket-native-websocket/wicket-native-websocket-javax/pom.xml`): MODULE
- **wicket-native-websocket-tester** (`wicket-native-websocket/wicket-native-websocket-tester/pom.xml`): MODULE
- **wicket-objectsizeof-agent** (`wicket-objectsizeof-agent/pom.xml`): MODULE
- **wicket-request** (`wicket-request/pom.xml`): MODULE
- **wicket-spring** (`wicket-spring/pom.xml`): MODULE
- **wicket-tester** (`wicket-tester/pom.xml`): MODULE
- **wicket-user-guide** (`wicket-user-guide/pom.xml`): MODULE
- **wicket-util** (`wicket-util/pom.xml`): MODULE
- **wicket-velocity** (`wicket-velocity/pom.xml`): MODULE
- **Contact** (`testing/wicket-arquillian/src/main/java/org/apache/wicket/arquillian/testing/model/Contact.java`): DATA_ACCESS_LAYER
- **SpringConfig** (`wicket-examples/src/main/java/org/apache/wicket/examples/spring/common/SpringConfig.java`): CONFIG
- **wicket-minify** (`build-tools/minify/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (50.85/100)
- **Technical Debt Score**: 49.15
- **Estimated Remediation Effort**: 541.11h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=2.19, max_cc=56, duplication=89.11%, dead_code=24 |
| Dependency Health | `A` | 94.99 | 0.15 | dependencies=778, outdated=0, vulnerable=78, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=1.25, max_cognitive=93, fitness_violations=3, oversized_files=22 |
| Pipeline Health | `A` | 97.00 | 0.15 | workflows=1, operational_antipatterns=1, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=467, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (89.11) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (93.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (56.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 778 | **Vulnerabilities**: 467 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2rmj-mq67-h97g`** `org.springframework:spring-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2rmj-mq67-h97g`** `org.springframework:spring-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2wrp-6fg6-hmc5`** `org.springframework:spring-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2wrp-6fg6-hmc5`** `org.springframework:spring-web` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3832-9276-x7gf`** `commons-httpclient:commons-httpclient` `3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3gmf-p6r4-q8m6`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3gmf-p6r4-q8m6`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `com.github.axet:kaptcha` `0.0.9` (Maven, `wicket-examples/pom.xml`)
- `com.github.cage:cage` `1.0` (Maven, `wicket-examples/pom.xml`)
- `com.github.openjson:openjson` `*` (Maven, `wicket-core/pom.xml`)
- `com.google.inject:guice` `*` (Maven, `wicket-guice/pom.xml`)
- `commons-httpclient:commons-httpclient` `3.1` (Maven, `testing/wicket-threadtest/pom.xml`)
- `commons-io:commons-io` `*` (Maven, `wicket-util/pom.xml`)
- `io.dropwizard.metrics:metrics-core` `*` (Maven, `wicket-experimental/wicket-metrics/pom.xml`)
- `io.dropwizard.metrics:metrics-jmx` `*` (Maven, `wicket-experimental/wicket-metrics/pom.xml`)
- `io.github.cdi-unit:cdi-unit` `*` (Maven, `wicket-cdi-tests/pom.xml`)
- `jakarta.annotation:jakarta.annotation-api` `*` (Maven, `wicket-cdi-tests/pom.xml`)
- `jakarta.annotation:jakarta.annotation-api` `*` (Maven, `wicket-cdi/pom.xml`)
- `jakarta.cdi:jakarta.cdi-api` `*` (Maven, `wicket-cdi-tests/pom.xml`)
- `jakarta.cdi:jakarta.cdi-api` `*` (Maven, `wicket-cdi/pom.xml`)
- `jakarta.cdi:jakarta.cdi-api` `*` (Maven, `wicket-examples/pom.xml`)
- `jakarta.el:jakarta.el-api` `*` (Maven, `wicket-bean-validation/pom.xml`)
- `jakarta.el:jakarta.el-api` `*` (Maven, `wicket-examples/pom.xml`)
- `jakarta.inject:jakarta.inject-api` `*` (Maven, `wicket-ioc/pom.xml`)
- `jakarta.servlet.jsp:jakarta.servlet.jsp-api` `*` (Maven, `wicket-examples/pom.xml`)
- `jakarta.servlet:jakarta.servlet-api` `*` (Maven, `wicket-cdi-tests/pom.xml`)
- `jakarta.servlet:jakarta.servlet-api` `*` (Maven, `wicket-cdi/pom.xml`)
- `jakarta.servlet:jakarta.servlet-api` `*` (Maven, `wicket-core-tests/pom.xml`)
- `jakarta.servlet:jakarta.servlet-api` `*` (Maven, `wicket-examples/pom.xml`)
- `jakarta.servlet:jakarta.servlet-api` `*` (Maven, `wicket-experimental/wicket-metrics/pom.xml`)
- `jakarta.servlet:jakarta.servlet-api` `6.1.0` (Maven, `pom.xml`)
- `jakarta.validation:jakarta.validation-api` `*` (Maven, `wicket-bean-validation/pom.xml`)
- `jakarta.validation:jakarta.validation-api` `*` (Maven, `wicket-examples/pom.xml`)
- `jakarta.websocket:jakarta.websocket-api` `*` (Maven, `wicket-native-websocket/wicket-native-websocket-javax/pom.xml`)
- `jakarta.websocket:jakarta.websocket-client-api` `*` (Maven, `wicket-native-websocket/wicket-native-websocket-javax/pom.xml`)
- `net.bytebuddy:byte-buddy` `*` (Maven, `wicket-ioc/pom.xml`)
- `org.apache.commons:commons-collections4` `*` (Maven, `wicket-core/pom.xml`)
- ... (+748 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_wicket["wicket"]:::atlasCategory
        mod_wicket_examples["wicket-examples"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_wicket_examples_Dockerfile["wicket-examples/Dockerfile"]:::atlasWorkflow
    end
    mod_wicket -->|PACKAGED_BY| art_wicket_examples_Dockerfile
    mod_wicket_examples -->|PACKAGED_BY| art_wicket_examples_Dockerfile
```

- `wicket` (code_module) --[PACKAGED_BY]--> `wicket-examples/Dockerfile` (container)
- `wicket-examples` (code_module) --[PACKAGED_BY]--> `wicket-examples/Dockerfile` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — apache/wicket
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph Java_CI_0["Java CI"]
    direction TB
    0_build["build"]:::atlasJob
  end
```
