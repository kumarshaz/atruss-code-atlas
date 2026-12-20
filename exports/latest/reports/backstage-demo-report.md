---
title: Architecture — backstage/demo
description: Arc42 and Pipeline report for backstage/demo
---

# Repository Architecture Analysis: backstage/demo

## Metadata
- **SHA**: `9c59b8cc3be4e86baff7a4918a18fd3bc4ef19bd`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.62
- **avg_cyclomatic_complexity**: 1.56
- **component_count**: 16
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 55.18
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 48
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 1590
- **max_cognitive_complexity**: 5
- **max_cyclomatic_complexity**: 6
- **sloc**: 1341
- **test_file_count**: 2

# Architecture: backstage/demo

## Context
- **Repository**: `backstage/demo`
- **SHA**: `9c59b8cc3be4e86baff7a4918a18fd3bc4ef19bd`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — backstage/demo
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    root["root : MODULE"]:::atlasJob
    app["app : MODULE"]:::atlasJob
    backend["backend : MODULE"]:::atlasJob
    _internal_plugin_catalog_backend_module_example_processor["@internal/plugin-catalog-backend-module-example-processor : MODULE"]:::atlasJob
    _internal_plugin_notifications_tester["@internal/plugin-notifications-tester : MODULE"]:::atlasJob
    _internal_plugin_notifications_tester_backend["@internal/plugin-notifications-tester-backend : MODULE"]:::atlasJob
    ApertureLogoFull["ApertureLogoFull : UI_COMPONENT"]:::atlasJob
    ApertureLogoIcon["ApertureLogoIcon : UI_COMPONENT"]:::atlasJob
    SidebarContent["SidebarContent : UI_COMPONENT"]:::atlasJob
    SidebarLogo["SidebarLogo : UI_COMPONENT"]:::atlasJob
    NotificationSettings["NotificationSettings : UI_COMPONENT"]:::atlasJob
    POST_test["POST_test : API_ROUTE"]:::atlasJob
    docker_compose["docker-compose : module"]:::atlasJob
    prometheus["prometheus : module"]:::atlasJob
    dashboards["dashboards : module"]:::atlasJob
    prometheus_datasource["prometheus-datasource : module"]:::atlasJob
    repo_root(["backstage/demo"]):::atlasRoot
    repo_root --> NotificationSettings
    repo_root --> POST_test
    repo_root --> _internal_plugin_catalog_backend_module_example_processor
    repo_root --> _internal_plugin_notifications_tester
    repo_root --> _internal_plugin_notifications_tester_backend
    repo_root --> app
    repo_root --> backend
    repo_root --> dashboards
    repo_root --> docker_compose
    repo_root --> prometheus
    repo_root --> prometheus_datasource
    repo_root --> root
    SidebarContent --> SidebarLogo
    SidebarLogo --> ApertureLogoFull
    SidebarLogo --> ApertureLogoIcon
```

## Component Details
- **root** (`package.json`): MODULE
- **app** (`packages/app/package.json`): MODULE
- **backend** (`packages/backend/package.json`): MODULE
- **@internal/plugin-catalog-backend-module-example-processor** (`plugins/catalog-backend-module-example-processor/package.json`): MODULE
- **@internal/plugin-notifications-tester** (`plugins/notifications-tester/package.json`): MODULE
- **@internal/plugin-notifications-tester-backend** (`plugins/notifications-tester-backend/package.json`): MODULE
- **ApertureLogoFull** (`packages/app/src/components/Root/ApertureLogoFull.tsx`): UI_COMPONENT
- **ApertureLogoIcon** (`packages/app/src/components/Root/ApertureLogoIcon.tsx`): UI_COMPONENT
- **SidebarContent** (`packages/app/src/components/Root/Sidebar.tsx`): UI_COMPONENT (deps: SidebarLogo)
- **SidebarLogo** (`packages/app/src/components/Root/SidebarLogo.tsx`): UI_COMPONENT (deps: ApertureLogoFull, ApertureLogoIcon)
- **NotificationSettings** (`plugins/notifications-tester/src/components/NotificationSettings.tsx`): UI_COMPONENT
- **POST_test** (`plugins/notifications-tester-backend/src/router.ts`): API_ROUTE
- **docker-compose** (`open-telemetry/docker-compose.yaml`): module
- **prometheus** (`open-telemetry/prometheus.yml`): module
- **dashboards** (`open-telemetry/dashboards/dashboards.yml`): module
- **prometheus-datasource** (`open-telemetry/datasources/prometheus-datasource.yml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (57.26/100)
- **Technical Debt Score**: 42.74
- **Estimated Remediation Effort**: 97.72h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=1.56, max_cc=6, duplication=55.18%, dead_code=0 |
| Dependency Health | `C` | 78.75 | 0.15 | dependencies=128, outdated=0, vulnerable=16, has_lockfile=False |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=0.62, max_cognitive=5, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `F` | 39.00 | 0.15 | workflows=5, operational_antipatterns=8, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=61, secrets=0, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (55.18) exceeds policy threshold (15.0).

### Workspace Packages
- **app** (`packages/app`, react_ts_js, yarn) -> internal deps: `@internal/plugin-notifications-tester`
- **backend** (`packages/backend`, react_ts_js, yarn) -> internal deps: `@internal/plugin-catalog-backend-module-example-processor, @internal/plugin-notifications-tester-backend, app`
- **@internal/plugin-catalog-backend-module-example-processor** (`plugins/catalog-backend-module-example-processor`, react_ts_js, yarn)
- **@internal/plugin-notifications-tester** (`plugins/notifications-tester`, react_ts_js, yarn)
- **@internal/plugin-notifications-tester-backend** (`plugins/notifications-tester-backend`, react_ts_js, yarn)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 128 | **Vulnerabilities**: 61 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-29gx-h2m3-xw44`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29gx-h2m3-xw44`** `@backstage/plugin-scaffolder-backend-module-github` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g8g-63j4-9w3r`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-38hq-7x33-php4`** `@backstage/plugin-auth-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-39v3-f278-vj3g`** `@backstage/plugin-techdocs-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3x3f-jcp3-g22j`** `@backstage/plugin-catalog-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3x3q-ghcp-whf7`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3xr5-8w6c-p5gw`** `@backstage/backend-defaults` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4488-j8vj-vqqv`** `@backstage/plugin-techdocs-node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-472h-9c5j-prrr`** `@backstage/plugin-proxy-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4jqc-jvh2-pxg9`** `@backstage/plugin-techdocs-node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4xvq-3m68-h444`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5j94-f3mf-8685`** `@backstage/plugin-techdocs-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6jr7-99pf-8vgf`** `@backstage/plugin-techdocs-node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7649-wm97-w3j3`** `@backstage/backend-defaults` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7hfw-grcm-cqm6`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7hv8-3fr9-j2hv`** `@backstage/catalog-model` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7hv8-3fr9-j2hv`** `@backstage/core-components` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7hv8-3fr9-j2hv`** `@backstage/core-components` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7hv8-3fr9-j2hv`** `@backstage/plugin-catalog-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7mfx-xg57-53c9`** `@backstage/plugin-techdocs-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8qp7-fhr9-fw53`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8w7q-29mw-gf5c`** `@backstage/plugin-techdocs-node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8wq8-6859-qx77`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-928r-fm4v-mvrw`** `@backstage/plugin-techdocs-node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9325-vq29-gp3v`** `@backstage/plugin-search-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-95p4-vv4g-jxxm`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9ghw-48h5-v2w5`** `@backstage/plugin-proxy-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cm77-ch27-6w6v`** `@backstage/plugin-techdocs-node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cq7v-rfgc-5c7v`** `@backstage/backend-defaults` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f7v3-xhm6-w245`** `@backstage/plugin-techdocs-node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g2v8-7jhw-pp8p`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-gg96-f8wr-p89f`** `@backstage/plugin-techdocs` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h53x-hjx6-25gr`** `@backstage/plugin-kubernetes-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hmp2-4m7g-22cv`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mfvq-x7vr-rgqg`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mg3m-f475-28hv`** `@backstage/plugin-scaffolder-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-p75x-jh7p-ppcx`** `@backstage/plugin-techdocs-node` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-p795-mqf2-36mf`** `@backstage/plugin-kubernetes-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pcmq-25r3-5w9v`** `@backstage/plugin-catalog-backend` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@backstage-community/plugin-badges` `1.0.0` (npm, `packages/app/package.json`)
- `@backstage-community/plugin-badges-backend` `0.30.0` (npm, `packages/backend/package.json`)
- `@backstage-community/plugin-cost-insights` `0.34.0` (npm, `packages/app/package.json`)
- `@backstage-community/plugin-explore` `1.0.0` (npm, `packages/app/package.json`)
- `@backstage-community/plugin-explore-backend` `0.18.0` (npm, `packages/backend/package.json`)
- `@backstage-community/plugin-github-actions` `1.0.0` (npm, `packages/app/package.json`)
- `@backstage-community/plugin-search-backend-module-explore` `0.13.0` (npm, `packages/backend/package.json`)
- `@backstage-community/plugin-tech-radar` `2.0.0` (npm, `packages/app/package.json`)
- `@backstage-community/plugin-todo` `0.27.0` (npm, `packages/app/package.json`)
- `@backstage-community/plugin-todo-backend` `0.28.0` (npm, `packages/backend/package.json`)
- `@backstage/backend-defaults` `*` (npm, `packages/backend/package.json`)
- `@backstage/backend-plugin-api` `*` (npm, `packages/backend/package.json`)
- `@backstage/backend-plugin-api` `*` (npm, `plugins/catalog-backend-module-example-processor/package.json`)
- `@backstage/backend-plugin-api` `*` (npm, `plugins/notifications-tester-backend/package.json`)
- `@backstage/catalog-model` `*` (npm, `plugins/catalog-backend-module-example-processor/package.json`)
- `@backstage/cli` `*` (npm, `package.json`)
- `@backstage/cli` `*` (npm, `packages/app/package.json`)
- `@backstage/cli` `*` (npm, `packages/backend/package.json`)
- `@backstage/cli` `*` (npm, `plugins/catalog-backend-module-example-processor/package.json`)
- `@backstage/cli` `*` (npm, `plugins/notifications-tester-backend/package.json`)
- `@backstage/cli` `*` (npm, `plugins/notifications-tester/package.json`)
- `@backstage/cli-defaults` `*` (npm, `package.json`)
- `@backstage/cli-module-ai` `*` (npm, `package.json`)
- `@backstage/cli-module-plugin-analyzer` `*` (npm, `package.json`)
- `@backstage/config` `*` (npm, `plugins/notifications-tester-backend/package.json`)
- `@backstage/core-compat-api` `*` (npm, `packages/app/package.json`)
- `@backstage/core-components` `*` (npm, `packages/app/package.json`)
- `@backstage/core-components` `*` (npm, `plugins/notifications-tester/package.json`)
- `@backstage/e2e-test-utils` `*` (npm, `package.json`)
- `@backstage/frontend-defaults` `*` (npm, `packages/app/package.json`)
- ... (+98 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_712f5f89_ae34_4da9_9654_b192d90d1ee4["712f5f89-ae34-4da9-9654-b192d90d1ee4"]:::atlasCategory
        mod_open_telemetry["open-telemetry"]:::atlasCategory
        mod_packages_app["packages/app"]:::atlasCategory
        mod_packages_backend["packages/backend"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_open_telemetry_docker_compose_yaml["open-telemetry/docker-compose.yaml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_pages_yml_deploy["pages.yml#deploy"]:::atlasJob
        job_pull_yml_build["pull.yml#build"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_github_pages["github-pages"]:::atlasTarget
    end
    job_pages_yml_deploy -->|DEPLOYS_TO| env_github_pages
    mod_712f5f89_ae34_4da9_9654_b192d90d1ee4 -->|BUILT_BY| job_pull_yml_build
    mod_712f5f89_ae34_4da9_9654_b192d90d1ee4 -->|PACKAGED_BY| art_Dockerfile
    mod_open_telemetry -->|PACKAGED_BY| art_open_telemetry_docker_compose_yaml
    mod_packages_app -->|PACKAGED_BY| art_Dockerfile
    mod_packages_backend -->|PACKAGED_BY| art_Dockerfile
```

- `pages.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `712f5f89-ae34-4da9-9654-b192d90d1ee4` (code_module) --[BUILT_BY]--> `pull.yml#build` (ci_job)
- `712f5f89-ae34-4da9-9654-b192d90d1ee4` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `open-telemetry` (code_module) --[PACKAGED_BY]--> `open-telemetry/docker-compose.yaml` (container)
- `packages/app` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `packages/backend` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — backstage/demo
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["backstage/demo (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_Main_Master_Build["Main Master Build (1 jobs)"]
      direction TB
      wf_0_Main_Master_Build(["Trigger: Main Master Build"]):::atlasWorkflow
      job_0_build["build"]:::atlasJob
      wf_0_Main_Master_Build --> job_0_build
    end
    pipeline_root --> wf_0_Main_Master_Build
    subgraph sg_wf_1_PR_CI_build["PR CI build (1 jobs)"]
      direction TB
      wf_1_PR_CI_build(["Trigger: PR CI build"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      wf_1_PR_CI_build --> job_1_build
    end
    pipeline_root --> wf_1_PR_CI_build
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_2_Publish_Backstage_TechDocs["Publish Backstage TechDocs (1 jobs)"]
      direction TB
      wf_2_Publish_Backstage_TechDocs(["Trigger: Publish Backstage TechDocs"]):::atlasWorkflow
      job_2_publish_techdocs_site["publish-techdocs-site"]:::atlasJob
      wf_2_Publish_Backstage_TechDocs --> job_2_publish_techdocs_site
    end
    pipeline_root --> wf_2_Publish_Backstage_TechDocs
    subgraph sg_wf_4_Deploy_static_content_to_Pages["Deploy static content to Pages (1 jobs)"]
      direction TB
      wf_4_Deploy_static_content_to_Pages(["Trigger: Deploy static content to Pages"]):::atlasWorkflow
      job_4_deploy["deploy"]:::atlasJob
      wf_4_Deploy_static_content_to_Pages --> job_4_deploy
    end
    pipeline_root --> wf_4_Deploy_static_content_to_Pages
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_3_Version_Bump["Version Bump (1 jobs)"]
      direction TB
      wf_3_Version_Bump(["Trigger: Version Bump"]):::atlasWorkflow
      job_3_version_bump["version-bump"]:::atlasJob
      wf_3_Version_Bump --> job_3_version_bump
    end
    pipeline_root --> wf_3_Version_Bump
  end
```
