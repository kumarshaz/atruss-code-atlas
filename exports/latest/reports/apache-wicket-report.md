---
title: Architecture — apache/wicket
description: Arc42 and Pipeline report for apache/wicket
---

# Repository Architecture Analysis: apache/wicket

## Metadata
- **SHA**: `1d87ac9c4e017a05c791ea6db84e3a27232b4b42`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.51
- **avg_cyclomatic_complexity**: 2.21
- **component_count**: 70
- **dead_code_count**: 24
- **dead_code_symbols**: 24 entry(ies)
- **duplication_pct**: 88.71
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 3722
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Spring Boot
- **import_edges**: 100 entry(ies)
- **loc**: 506276
- **max_cognitive_complexity**: 93
- **max_cyclomatic_complexity**: 56
- **sloc**: 270105
- **test_file_count**: 2935

# Architecture: apache/wicket

## Context
- **Repository**: `apache/wicket`
- **SHA**: `1d87ac9c4e017a05c791ea6db84e3a27232b4b42`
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
    repo_root(["apache/wicket (70 components)"]):::atlasRoot
    subgraph sg_dir_0_wicket_examples["wicket-examples (16)"]
      direction TB
      dir_0_wicket_examples["wicket-examples (16)"]:::atlasCategory
      sub_0_0_src["src (15)"]:::atlasWorkflow
      dir_0_wicket_examples --> sub_0_0_src
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_wicket_examples --> sub_0_1__module_root_
    end
    repo_root --> dir_0_wicket_examples
    subgraph sg_dir_1_wicket_experimental["wicket-experimental (15)"]
      direction TB
      dir_1_wicket_experimental["wicket-experimental (15)"]:::atlasCategory
      sub_1_0_wicket_islands["wicket-islands (10)"]:::atlasWorkflow
      dir_1_wicket_experimental --> sub_1_0_wicket_islands
      sub_1_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_wicket_experimental --> sub_1_1__module_root_
      sub_1_2_wicket_dbsc["wicket-dbsc (1)"]:::atlasWorkflow
      dir_1_wicket_experimental --> sub_1_2_wicket_dbsc
      sub_1_more["+3 more submodules (3)"]:::atlasMore
      dir_1_wicket_experimental --> sub_1_more
    end
    repo_root --> dir_1_wicket_experimental
    dir_2_testing["testing (6)"]:::atlasCategory
    repo_root --> dir_2_testing
    dir_3_wicket_native_websocket["wicket-native-websocket (4)"]:::atlasCategory
    repo_root --> dir_3_wicket_native_websocket
    dir_4_archetypes["archetypes (2)"]:::atlasCategory
    repo_root --> dir_4_archetypes
    dir_other_modules["+27 more modules (27)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 70 across 32 module group(s):

- **Module `wicket-examples`** (16 components — UI_COMPONENT: 12, MODULE: 3, CONFIG: 1)
- **Module `wicket-experimental`** (15 components — MODULE: 15)
- **Module `testing`** (6 components — MODULE: 5, DATA_ACCESS_LAYER: 1)
- **Module `wicket-native-websocket`** (4 components — MODULE: 4)
- **Module `archetypes`** (2 components — MODULE: 2)
- **Module `(root)`** (1 components — MODULE: 1)
- **Module `build-tools`** (1 components — MODULE: 1)
- **Module `wicket`** (1 components — MODULE: 1)
- **Module `wicket-auth-roles`** (1 components — MODULE: 1)
- **Module `wicket-bean-validation`** (1 components — MODULE: 1)
- **Module `wicket-benchmarks`** (1 components — MODULE: 1)
- **Module `wicket-bom`** (1 components — MODULE: 1)

- **BoardFilterBar** (`wicket-examples/src/main/frontend/src/taskboard/BoardFilterBar.tsx`): UI_COMPONENT (deps: BoardTheme, HIGHLIGHT_STORE, MAX_LABEL_LENGTH)
- **TaskBoard** (`wicket-examples/src/main/frontend/src/taskboard/TaskBoard.tsx`): UI_COMPONENT (deps: BoardTheme, HIGHLIGHT_STORE, MAX_LABEL_LENGTH)
- **Poll** (`wicket-examples/src/main/frontend/src/twins/Poll.tsx`): UI_COMPONENT (deps: HIGHLIGHT_STORE, MAX_LABEL_LENGTH)
- **TreasureBoard** (`wicket-examples/src/main/frontend/src/treasurehunt/TreasureBoard.tsx`): UI_COMPONENT (deps: HIGHLIGHT_STORE, MAX_LABEL_LENGTH)
- **CardsPerWeek** (`wicket-examples/src/main/frontend/src/taskboard/CardsPerWeek.tsx`): UI_COMPONENT (deps: BoardTheme)
- **DueDateField** (`wicket-examples/src/main/frontend/src/taskboard/DueDateField.tsx`): UI_COMPONENT (deps: BoardTheme)
- **RichTextField** (`wicket-examples/src/main/frontend/src/taskboard/RichTextField.tsx`): UI_COMPONENT (deps: BoardTheme)
- **${artifactId}** (`archetypes/quickstart/src/main/resources/archetype-resources/pom.xml`): MODULE
- **@apache-wicket/angular-builder-islands** (`wicket-experimental/wicket-islands/npm/packages/angular-builder/package.json`): MODULE
- **@apache-wicket/islands** (`wicket-experimental/wicket-islands/npm/packages/runtime/package.json`): MODULE
- **@apache-wicket/islands-angular** (`wicket-experimental/wicket-islands/npm/packages/angular/package.json`): MODULE
- **@apache-wicket/islands-react** (`wicket-experimental/wicket-islands/npm/packages/react/package.json`): MODULE
- **@apache-wicket/islands-svelte** (`wicket-experimental/wicket-islands/npm/packages/svelte/package.json`): MODULE
- **@apache-wicket/vite-plugin-islands** (`wicket-experimental/wicket-islands/npm/packages/vite-plugin/package.json`): MODULE
- **BoardTheme** (`wicket-examples/src/main/frontend/src/taskboard/BoardTheme.tsx`): UI_COMPONENT
- **Contact** (`testing/wicket-arquillian/src/main/java/org/apache/wicket/arquillian/testing/model/Contact.java`): DATA_ACCESS_LAYER
- **HIGHLIGHT_STORE** (`wicket-examples/src/main/frontend/src/twins/shared.ts`): UI_COMPONENT
- **HighScoreList** (`wicket-examples/src/main/frontend/src/treasurehunt/HighScoreList.tsx`): UI_COMPONENT
- **MAX_LABEL_LENGTH** (`wicket-examples/src/main/frontend/src/twins/shared.ts`): UI_COMPONENT
- **PlayerEntryForm** (`wicket-examples/src/main/frontend/src/treasurehunt/PlayerEntryForm.tsx`): UI_COMPONENT
- **SpringConfig** (`wicket-examples/src/main/java/org/apache/wicket/examples/spring/common/SpringConfig.java`): CONFIG
- **fixture-delegate** (`wicket-experimental/wicket-islands/npm/packages/angular-builder/test/fixture/tools/delegate/package.json`): MODULE
- **wicket** (`wicket/pom.xml`): MODULE
- **wicket-archetype-quickstart** (`archetypes/quickstart/pom.xml`): MODULE
- **wicket-arquillian-testing** (`testing/wicket-arquillian/pom.xml`): MODULE
- **wicket-auth-roles** (`wicket-auth-roles/pom.xml`): MODULE
- **wicket-bean-validation** (`wicket-bean-validation/pom.xml`): MODULE
- **wicket-benchmarks** (`wicket-benchmarks/pom.xml`): MODULE
- **wicket-bom** (`wicket-bom/pom.xml`): MODULE
- **wicket-browser-tests** (`testing/wicket-browser-tests/pom.xml`): MODULE
- **wicket-cdi** (`wicket-cdi/pom.xml`): MODULE
- **wicket-cdi-tests** (`wicket-cdi-tests/pom.xml`): MODULE
- **wicket-common-tests** (`testing/wicket-common-tests/pom.xml`): MODULE
- **wicket-core** (`wicket-core/pom.xml`): MODULE
- **wicket-core-tests** (`wicket-core-tests/pom.xml`): MODULE
- **wicket-coverage** (`wicket-coverage/pom.xml`): MODULE
- **wicket-dbsc** (`wicket-experimental/wicket-dbsc/pom.xml`): MODULE
- **wicket-devutils** (`wicket-devutils/pom.xml`): MODULE
- **wicket-eclipse-settings** (`wicket-eclipse-settings/pom.xml`): MODULE
- **wicket-examples** (`wicket-examples/pom.xml`): MODULE
- **wicket-examples-angular** (`wicket-examples/src/main/angular/package.json`): MODULE
- **wicket-examples-frontend** (`wicket-examples/src/main/frontend/package.json`): MODULE
- **wicket-experimental** (`wicket-experimental/pom.xml`): MODULE
- **wicket-extensions** (`wicket-extensions/pom.xml`): MODULE
- **wicket-extensions-tester** (`wicket-extensions-tester/pom.xml`): MODULE
- **wicket-guice** (`wicket-guice/pom.xml`): MODULE
- **wicket-ioc** (`wicket-ioc/pom.xml`): MODULE
- **wicket-islands** (`wicket-experimental/wicket-islands/pom.xml`): MODULE
- **wicket-islands-jest-smoke** (`wicket-experimental/wicket-islands/npm/smoke/jest-angular/package.json`): MODULE
- **wicket-islands-workspace** (`wicket-experimental/wicket-islands/npm/package.json`): MODULE
- **wicket-jmx** (`wicket-jmx/pom.xml`): MODULE
- **wicket-js-tests** (`testing/wicket-js-tests/pom.xml`): MODULE
- **wicket-metrics** (`wicket-experimental/wicket-metrics/pom.xml`): MODULE
- **wicket-migration** (`wicket-migration/pom.xml`): MODULE
- **wicket-minify** (`build-tools/minify/package.json`): MODULE
- **wicket-native-websocket** (`wicket-native-websocket/pom.xml`): MODULE
- **wicket-native-websocket-core** (`wicket-native-websocket/wicket-native-websocket-core/pom.xml`): MODULE
- **wicket-native-websocket-javax** (`wicket-native-websocket/wicket-native-websocket-javax/pom.xml`): MODULE
- **wicket-native-websocket-tester** (`wicket-native-websocket/wicket-native-websocket-tester/pom.xml`): MODULE
- **wicket-objectsizeof-agent** (`wicket-objectsizeof-agent/pom.xml`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (51.52/100)
- **Technical Debt Score**: 48.48
- **Estimated Remediation Effort**: 1290.86h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=2.21, max_cc=56, duplication=88.71%, dead_code=24 |
| Dependency Health | `A` | 97.46 | 0.15 | dependencies=2889, outdated=0, vulnerable=147, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=1.51, max_cognitive=93, fitness_violations=3, oversized_files=21 |
| Pipeline Health | `A` | 99.00 | 0.15 | workflows=1, operational_antipatterns=2, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=1218, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (88.71) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (93.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (56.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2889 | **Vulnerabilities**: 1218 | **Secrets**: 0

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
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-244g-8368-6wr9`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26vr-8j45-3r4w`** `org.eclipse.jetty:jetty-server` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-298h-94gv-3jfv`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-298h-94gv-3jfv`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-298h-94gv-3jfv`** `org.apache.wicket:wicket-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `com.github.axet:kaptcha` `0.0.9` (Maven, `wicket-examples/pom.xml`)
- `com.github.cage:cage` `1.0` (Maven, `wicket-examples/pom.xml`)
- `com.github.openjson:openjson` `*` (Maven, `wicket-core/pom.xml`)
- `com.github.openjson:openjson` `*` (Maven, `wicket-experimental/wicket-dbsc/pom.xml`)
- `com.github.openjson:openjson` `*` (Maven, `wicket-experimental/wicket-resumable-upload/pom.xml`)
- `com.google.inject:guice` `*` (Maven, `wicket-guice/pom.xml`)
- `com.googlecode.owasp-java-html-sanitizer:owasp-java-html-sanitizer` `*` (Maven, `wicket-examples/pom.xml`)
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
- `jakarta.servlet:jakarta.servlet-api` `*` (Maven, `wicket-experimental/wicket-resumable-upload/pom.xml`)
- `jakarta.servlet:jakarta.servlet-api` `6.1.0` (Maven, `pom.xml`)
- `jakarta.validation:jakarta.validation-api` `*` (Maven, `wicket-bean-validation/pom.xml`)
- `jakarta.validation:jakarta.validation-api` `*` (Maven, `wicket-examples/pom.xml`)
- ... (+2859 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_testing_wicket_browser_tests["testing/wicket-browser-tests"]:::atlasCategory
        mod_wicket["wicket"]:::atlasCategory
        mod_wicket_examples["wicket-examples"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_wicket_examples_Dockerfile["wicket-examples/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_maven_yml_browser_tests["maven.yml#browser-tests"]:::atlasJob
    end
    mod_testing_wicket_browser_tests -->|BUILT_BY| job_maven_yml_browser_tests
    mod_wicket -->|BUILT_BY| job_maven_yml_browser_tests
    mod_wicket -->|PACKAGED_BY| art_wicket_examples_Dockerfile
    mod_wicket_examples -->|PACKAGED_BY| art_wicket_examples_Dockerfile
```

- `testing/wicket-browser-tests` (code_module) --[BUILT_BY]--> `maven.yml#browser-tests` (ci_job)
- `wicket` (code_module) --[BUILT_BY]--> `maven.yml#browser-tests` (ci_job)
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
    0_browser_tests["browser-tests"]:::atlasJob
  end
```
