---
title: Architecture — mastodon/mastodon-android
description: Arc42 and Pipeline report for mastodon/mastodon-android
---

# Repository Architecture Analysis: mastodon/mastodon-android

## Metadata
- **SHA**: `4f503d66bb5a67cd34895325ca41b5e5c6eb03dd`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.43
- **avg_cyclomatic_complexity**: 2.33
- **component_count**: 0
- **dead_code_count**: 23
- **dead_code_symbols**: 23 entry(ies)
- **duplication_pct**: 85.46
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 588
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Spring Boot
- **import_edges**: 100 entry(ies)
- **loc**: 72084
- **max_cognitive_complexity**: 136
- **max_cyclomatic_complexity**: 63
- **sloc**: 60540
- **test_file_count**: 3

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (39.52/100)
- **Technical Debt Score**: 60.48
- **Estimated Remediation Effort**: 95.96h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=2.33, max_cc=63, duplication=85.46%, dead_code=23 |
| Dependency Health | `B` | 80.45 | 0.15 | dependencies=22, outdated=0, vulnerable=2, has_lockfile=False |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=2.43, max_cognitive=136, fitness_violations=3, oversized_files=17 |
| Pipeline Health | `F` | 36.00 | 0.15 | workflows=4, operational_antipatterns=8, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=4, secrets=0, pipeline_security_findings=11 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (85.46) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (136.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (63.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 22 | **Vulnerabilities**: 4 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-3cqm-mf7h-prrj`** `com.squareup.okhttp3:okhttp` `3.14.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-65r4-943x-97jj`** `org.jsoup:jsoup` `1.14.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-gp7f-rwcx-9369`** `org.jsoup:jsoup` `1.14.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pmhh-3w7g-xqp8`** `org.jsoup:jsoup` `1.14.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `androidx.annotation:annotation` `1.3.0` (Maven, `mastodon/build.gradle`)
- `com.android.tools.build:gradle` `8.13.2` (Maven, `build.gradle`)
- `com.google.android.libraries.mapsplatform.secrets-gradle-plugin:secrets-gradle-plugin` `2.0.1` (Maven, `build.gradle`)
- `com.google.code.gson:gson` `2.8.9` (Maven, `mastodon/build.gradle`)
- `com.google.zxing:core` `3.5.3` (Maven, `mastodon/build.gradle`)
- `com.squareup.okhttp3:okhttp` `3.14.9` (Maven, `mastodon/build.gradle`)
- `com.squareup:otto` `1.3.8` (Maven, `mastodon/build.gradle`)
- `de.psdev:async-otto` `1.0.3` (Maven, `mastodon/build.gradle`)
- `junit:junit` `4.13.2` (Maven, `mastodon/build.gradle`)
- `me.grishka.appkit:appkit` `1.5.3` (Maven, `mastodon/build.gradle`)
- `me.grishka.litex:browser` `1.4.0` (Maven, `mastodon/build.gradle`)
- `me.grishka.litex:dynamicanimation` `1.1.0-alpha03` (Maven, `mastodon/build.gradle`)
- `me.grishka.litex:palette` `1.0.0` (Maven, `mastodon/build.gradle`)
- `me.grishka.litex:recyclerview` `1.2.1.1` (Maven, `mastodon/build.gradle`)
- `me.grishka.litex:swiperefreshlayout` `1.2.0-beta01` (Maven, `mastodon/build.gradle`)
- `me.grishka.litex:viewpager` `1.0.0` (Maven, `mastodon/build.gradle`)
- `me.grishka.litex:viewpager2` `1.0.0` (Maven, `mastodon/build.gradle`)
- `org.jsoup:jsoup` `1.14.3` (Maven, `mastodon/build.gradle`)
- `org.microg:safe-parcel` `1.5.0` (Maven, `mastodon/build.gradle`)
- `org.parceler:parceler` `1.1.12` (Maven, `mastodon/build.gradle`)
- `org.parceler:parceler-api` `1.1.12` (Maven, `mastodon/build.gradle`)
- `fastlane` `*` (gem, `Gemfile`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_mastodon["mastodon"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_and_deploy_yml_deploy["build_and_deploy.yml#deploy"]:::atlasJob
        job_build_and_deploy_beta_yml_deploy["build_and_deploy_beta.yml#deploy"]:::atlasJob
    end
    mod_mastodon -->|DEPLOYED_BY| job_build_and_deploy_yml_deploy
    mod_mastodon -->|DEPLOYED_BY| job_build_and_deploy_beta_yml_deploy
```

- `mastodon` (code_module) --[DEPLOYED_BY]--> `build_and_deploy.yml#deploy` (ci_job)
- `mastodon` (code_module) --[DEPLOYED_BY]--> `build_and_deploy_beta.yml#deploy` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mastodon/mastodon-android
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mastodon/mastodon-android (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_Build_and_deploy_production["Build and deploy production (1 jobs)"]
      direction TB
      wf_0_Build_and_deploy_production(["Trigger: Build and deploy production"]):::atlasWorkflow
      job_0_deploy["deploy"]:::atlasJob
      wf_0_Build_and_deploy_production --> job_0_deploy
    end
    pipeline_root --> wf_0_Build_and_deploy_production
    subgraph sg_wf_1_Build_and_deploy_beta["Build and deploy beta (1 jobs)"]
      direction TB
      wf_1_Build_and_deploy_beta(["Trigger: Build and deploy beta"]):::atlasWorkflow
      job_1_deploy["deploy"]:::atlasJob
      wf_1_Build_and_deploy_beta --> job_1_deploy
    end
    pipeline_root --> wf_1_Build_and_deploy_beta
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_2_Crowdin___Download_translations["Crowdin / Download translations (1 jobs)"]
      direction TB
      wf_2_Crowdin___Download_translations(["Trigger: Crowdin / Download translations"]):::atlasWorkflow
      job_2_download_translations["download-translations"]:::atlasJob
      wf_2_Crowdin___Download_translations --> job_2_download_translations
    end
    pipeline_root --> wf_2_Crowdin___Download_translations
    subgraph sg_wf_3_Crowdin___Upload_translations["Crowdin / Upload translations (1 jobs)"]
      direction TB
      wf_3_Crowdin___Upload_translations(["Trigger: Crowdin / Upload translations"]):::atlasWorkflow
      job_3_upload_translations["upload-translations"]:::atlasJob
      wf_3_Crowdin___Upload_translations --> job_3_upload_translations
    end
    pipeline_root --> wf_3_Crowdin___Upload_translations
  end
```
