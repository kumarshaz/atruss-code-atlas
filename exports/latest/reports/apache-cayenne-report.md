---
title: Architecture — apache/cayenne
description: Arc42 and Pipeline report for apache/cayenne
---

# Repository Architecture Analysis: apache/cayenne

## Metadata
- **SHA**: `9678e4d506eb9aa095a1d1c3bea7143c63a8b553`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.41
- **avg_cyclomatic_complexity**: 1.91
- **component_count**: 25
- **dead_code_count**: 161
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 93.55
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 3477
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Spring Boot
- **import_edges**: 100 entry(ies)
- **loc**: 422178
- **max_cognitive_complexity**: 1691
- **max_cyclomatic_complexity**: 516
- **sloc**: 261214
- **test_file_count**: 2054

# Architecture: apache/cayenne

## Context
- **Repository**: `apache/cayenne`
- **SHA**: `9678e4d506eb9aa095a1d1c3bea7143c63a8b553`
- **Ecosystem**: Java
- **Framework**: Spring Boot

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — apache/cayenne
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    cayenne_legal["cayenne-legal : MODULE"]:::atlasJob
    cayenne_test_utilities["cayenne-test-utilities : MODULE"]:::atlasJob
    build_tools_parent["build-tools-parent : MODULE"]:::atlasJob
    cayenne["cayenne : MODULE"]:::atlasJob
    cayenne_ant["cayenne-ant : MODULE"]:::atlasJob
    cayenne_assembly["cayenne-assembly : MODULE"]:::atlasJob
    cayenne_cache_invalidation["cayenne-cache-invalidation : MODULE"]:::atlasJob
    cayenne_cgen["cayenne-cgen : MODULE"]:::atlasJob
    cayenne_crypto["cayenne-crypto : MODULE"]:::atlasJob
    cayenne_dbsync["cayenne-dbsync : MODULE"]:::atlasJob
    cayenne_di["cayenne-di : MODULE"]:::atlasJob
    cayenne_gradle_plugin["cayenne-gradle-plugin : MODULE"]:::atlasJob
    cayenne_jcache["cayenne-jcache : MODULE"]:::atlasJob
    cayenne_maven_plugin["cayenne-maven-plugin : MODULE"]:::atlasJob
    project_to_test["project-to-test : MODULE"]:::atlasJob
    cayenne_mcp_server["cayenne-mcp-server : MODULE"]:::atlasJob
    cayenne_modeler["cayenne-modeler : MODULE"]:::atlasJob
    cayenne_modeler_prefs["cayenne-modeler-prefs : MODULE"]:::atlasJob
    cayenne_project_tools["cayenne-project-tools : MODULE"]:::atlasJob
    cayenne_velocity["cayenne-velocity : MODULE"]:::atlasJob
    cayenne_wocompat["cayenne-wocompat : MODULE"]:::atlasJob
    cayenne_guide["cayenne-guide : MODULE"]:::atlasJob
    getting_started_guide["getting-started-guide : MODULE"]:::atlasJob
    cayenne_docs_parent["cayenne-docs-parent : MODULE"]:::atlasJob
    cayenne_parent["cayenne-parent : MODULE"]:::atlasJob
    repo_root(["apache/cayenne"]):::atlasRoot
    repo_root --> build_tools_parent
    repo_root --> cayenne
    repo_root --> cayenne_ant
    repo_root --> cayenne_assembly
    repo_root --> cayenne_cache_invalidation
    repo_root --> cayenne_cgen
    repo_root --> cayenne_crypto
    repo_root --> cayenne_dbsync
    repo_root --> cayenne_di
    repo_root --> cayenne_docs_parent
    repo_root --> cayenne_gradle_plugin
    repo_root --> cayenne_guide
    repo_root --> cayenne_jcache
    repo_root --> cayenne_legal
    repo_root --> cayenne_maven_plugin
    repo_root --> cayenne_mcp_server
    repo_root --> cayenne_modeler
    repo_root --> cayenne_modeler_prefs
    repo_root --> cayenne_parent
    repo_root --> cayenne_project_tools
    repo_root --> cayenne_test_utilities
    repo_root --> cayenne_velocity
    repo_root --> cayenne_wocompat
    repo_root --> getting_started_guide
    repo_root --> project_to_test
```

## Component Details
- **cayenne-legal** (`build-tools/cayenne-legal/pom.xml`): MODULE
- **cayenne-test-utilities** (`build-tools/cayenne-test-utilities/pom.xml`): MODULE
- **build-tools-parent** (`build-tools/pom.xml`): MODULE
- **cayenne** (`cayenne/pom.xml`): MODULE
- **cayenne-ant** (`cayenne-ant/pom.xml`): MODULE
- **cayenne-assembly** (`cayenne-assembly/pom.xml`): MODULE
- **cayenne-cache-invalidation** (`cayenne-cache-invalidation/pom.xml`): MODULE
- **cayenne-cgen** (`cayenne-cgen/pom.xml`): MODULE
- **cayenne-crypto** (`cayenne-crypto/pom.xml`): MODULE
- **cayenne-dbsync** (`cayenne-dbsync/pom.xml`): MODULE
- **cayenne-di** (`cayenne-di/pom.xml`): MODULE
- **cayenne-gradle-plugin** (`cayenne-gradle-plugin/pom.xml`): MODULE
- **cayenne-jcache** (`cayenne-jcache/pom.xml`): MODULE
- **cayenne-maven-plugin** (`cayenne-maven-plugin/pom.xml`): MODULE
- **project-to-test** (`cayenne-maven-plugin/src/test/resources/cgen/project-to-test/pom.xml`): MODULE
- **cayenne-mcp-server** (`cayenne-mcp-server/pom.xml`): MODULE
- **cayenne-modeler** (`cayenne-modeler/pom.xml`): MODULE
- **cayenne-modeler-prefs** (`cayenne-modeler-prefs/pom.xml`): MODULE
- **cayenne-project-tools** (`cayenne-project-tools/pom.xml`): MODULE
- **cayenne-velocity** (`cayenne-velocity/pom.xml`): MODULE
- **cayenne-wocompat** (`cayenne-wocompat/pom.xml`): MODULE
- **cayenne-guide** (`docs/cayenne-guide/pom.xml`): MODULE
- **getting-started-guide** (`docs/getting-started-guide/pom.xml`): MODULE
- **cayenne-docs-parent** (`docs/pom.xml`): MODULE
- **cayenne-parent** (`pom.xml`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (40.40/100)
- **Technical Debt Score**: 59.60
- **Estimated Remediation Effort**: 135.36h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=1.91, max_cc=516, duplication=93.55%, dead_code=161 |
| Dependency Health | `B` | 82.32 | 0.15 | dependencies=149, outdated=0, vulnerable=8, has_lockfile=False |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=1.41, max_cognitive=1691, fitness_violations=3, oversized_files=22 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=5, operational_antipatterns=8, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=11, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (93.55) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (1691.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (516.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 149 | **Vulnerabilities**: 11 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2f88-5hg8-9x2x`** `org.apache.maven:maven-compat` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2f88-5hg8-9x2x`** `org.apache.maven:maven-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4p6w-m9wc-c9c9`** `org.apache.ant:ant` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5v34-g2px-j4fw`** `org.apache.ant:ant` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-77xx-rxvh-q682`** `org.hsqldb:hsqldb` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f62v-xpxf-3v68`** `org.apache.ant:ant` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-j288-q9x7-2f5v`** `org.apache.commons:commons-lang3` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j288-q9x7-2f5v`** `org.apache.commons:commons-lang3` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q5r4-cfpx-h6fh`** `org.apache.ant:ant` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-vmfg-rjjm-rjrj`** `ch.qos.logback:logback-classic` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-vmq6-5m68-f53m`** `ch.qos.logback:logback-classic` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `ch.qos.logback:logback-classic` `*` (Maven, `cayenne-mcp-server/pom.xml`)
- `com.fifesoft:rsyntaxtextarea` `*` (Maven, `cayenne-modeler/pom.xml`)
- `com.formdev:flatlaf` `*` (Maven, `cayenne-modeler/pom.xml`)
- `com.formdev:flatlaf-fonts-inter` `*` (Maven, `cayenne-modeler/pom.xml`)
- `com.formdev:flatlaf-fonts-jetbrains-mono` `*` (Maven, `cayenne-modeler/pom.xml`)
- `com.h2database:h2` `2.2.220` (Maven, `pom.xml`)
- `com.ibm.db2:jcc` `11.5.7.0` (Maven, `pom.xml`)
- `com.jgoodies:forms` `*` (Maven, `cayenne-modeler/pom.xml`)
- `com.microsoft.sqlserver:mssql-jdbc` `12.10.2.jre11` (Maven, `pom.xml`)
- `com.mysql:mysql-connector-j` `9.5.0` (Maven, `pom.xml`)
- `com.oracle.database.jdbc:ojdbc11` `21.8.0.0` (Maven, `pom.xml`)
- `com.sun.xml.bind:jaxb-impl` `*` (Maven, `cayenne-jcache/pom.xml`)
- `com.sun.xml.bind:jaxb-impl` `*` (Maven, `docs/cayenne-guide/pom.xml`)
- `io.modelcontextprotocol.sdk:mcp` `*` (Maven, `cayenne-mcp-server/pom.xml`)
- `javax.cache:cache-api` `*` (Maven, `cayenne-jcache/pom.xml`)
- `javax.xml.bind:jaxb-api` `*` (Maven, `cayenne-jcache/pom.xml`)
- `javax.xml.bind:jaxb-api` `*` (Maven, `docs/cayenne-guide/pom.xml`)
- `org.apache.ant:ant` `*` (Maven, `cayenne-ant/pom.xml`)
- `org.apache.cayenne.build-tools:cayenne-test-utilities` `*` (Maven, `cayenne-ant/pom.xml`)
- `org.apache.cayenne.build-tools:cayenne-test-utilities` `*` (Maven, `cayenne-cache-invalidation/pom.xml`)
- `org.apache.cayenne.build-tools:cayenne-test-utilities` `*` (Maven, `cayenne-crypto/pom.xml`)
- `org.apache.cayenne.build-tools:cayenne-test-utilities` `*` (Maven, `cayenne-dbsync/pom.xml`)
- `org.apache.cayenne.build-tools:cayenne-test-utilities` `*` (Maven, `cayenne-jcache/pom.xml`)
- `org.apache.cayenne.build-tools:cayenne-test-utilities` `*` (Maven, `cayenne-maven-plugin/pom.xml`)
- `org.apache.cayenne.build-tools:cayenne-test-utilities` `*` (Maven, `cayenne-project-tools/pom.xml`)
- `org.apache.cayenne.build-tools:cayenne-test-utilities` `*` (Maven, `cayenne-velocity/pom.xml`)
- `org.apache.cayenne.build-tools:cayenne-test-utilities` `*` (Maven, `cayenne/pom.xml`)
- `org.apache.cayenne:cayenne` `*` (Maven, `cayenne-ant/pom.xml`)
- `org.apache.cayenne:cayenne` `*` (Maven, `cayenne-assembly/pom.xml`)
- `org.apache.cayenne:cayenne` `*` (Maven, `cayenne-cache-invalidation/pom.xml`)
- ... (+119 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_cayenne["cayenne"]:::atlasCategory
        mod_cayenne_assembly["cayenne-assembly"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_mac_yml_dmg["build-mac.yml#dmg"]:::atlasJob
        job_release_dist_yml_source["release-dist.yml#source"]:::atlasJob
        job_verify_deploy_on_push_master_yml_verify["verify-deploy-on-push-master.yml#verify"]:::atlasJob
        job_verify_on_pr_master_yml_test["verify-on-pr-master.yml#test"]:::atlasJob
        job_verify_other_dbs_yml_verify["verify-other-dbs.yml#verify"]:::atlasJob
    end
    mod_cayenne -->|BUILT_BY| job_build_mac_yml_dmg
    mod_cayenne -->|BUILT_BY| job_verify_deploy_on_push_master_yml_verify
    mod_cayenne -->|BUILT_BY| job_verify_on_pr_master_yml_test
    mod_cayenne -->|BUILT_BY| job_verify_other_dbs_yml_verify
    mod_cayenne -->|DEPLOYED_BY| job_release_dist_yml_source
    mod_cayenne_assembly -->|DEPLOYED_BY| job_release_dist_yml_source
```

- `cayenne` (code_module) --[BUILT_BY]--> `build-mac.yml#dmg` (ci_job)
- `cayenne` (code_module) --[BUILT_BY]--> `verify-deploy-on-push-master.yml#verify` (ci_job)
- `cayenne` (code_module) --[BUILT_BY]--> `verify-on-pr-master.yml#test` (ci_job)
- `cayenne` (code_module) --[BUILT_BY]--> `verify-other-dbs.yml#verify` (ci_job)
- `cayenne` (code_module) --[DEPLOYED_BY]--> `release-dist.yml#source` (ci_job)
- `cayenne-assembly` (code_module) --[DEPLOYED_BY]--> `release-dist.yml#source` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — apache/cayenne
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["apache/cayenne (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_build_mac["build mac (1 jobs)"]
      direction TB
      wf_0_build_mac(["Trigger: build mac"]):::atlasWorkflow
      job_0_dmg["dmg"]:::atlasJob
      wf_0_build_mac --> job_0_dmg
    end
    pipeline_root --> wf_0_build_mac
    subgraph sg_wf_3_verify_PR_master["verify PR master (1 jobs)"]
      direction TB
      wf_3_verify_PR_master(["Trigger: verify PR master"]):::atlasWorkflow
      job_3_test["test"]:::atlasJob
      wf_3_verify_PR_master --> job_3_test
    end
    pipeline_root --> wf_3_verify_PR_master
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 7 jobs)"]
    direction TB
    subgraph sg_wf_1_release_dist["release dist (5 jobs)"]
      direction TB
      wf_1_release_dist(["Trigger: release dist"]):::atlasWorkflow
      job_1_source["source"]:::atlasJob
      job_1_generic["generic"]:::atlasJob
      job_1_windows["windows"]:::atlasJob
      wf_1_release_dist --> job_1_source
      job_1_source --> job_1_generic
      job_1_source --> job_1_windows
    end
    pipeline_root --> wf_1_release_dist
    subgraph sg_wf_2_verify_and_deploy_master["verify and deploy master (2 jobs)"]
      direction TB
      wf_2_verify_and_deploy_master(["Trigger: verify and deploy master"]):::atlasWorkflow
      job_2_verify["verify"]:::atlasJob
      job_2_deploy["deploy"]:::atlasJob
      wf_2_verify_and_deploy_master --> job_2_verify
      job_2_verify --> job_2_deploy
    end
    pipeline_root --> wf_2_verify_and_deploy_master
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_verify_other_databases["verify other databases (1 jobs)"]
      direction TB
      wf_4_verify_other_databases(["Trigger: verify other databases"]):::atlasWorkflow
      job_4_verify["verify"]:::atlasJob
      wf_4_verify_other_databases --> job_4_verify
    end
    pipeline_root --> wf_4_verify_other_databases
  end
```
