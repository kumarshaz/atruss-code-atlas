---
title: Architecture — appwrite/console
description: Arc42 and Pipeline report for appwrite/console
---

# Repository Architecture Analysis: appwrite/console

## Metadata
- **SHA**: `843f17e6e0ebe1f6c6ef01efa1ec96ae9bb2f85c`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.63
- **avg_cyclomatic_complexity**: 3.27
- **component_count**: 1
- **dead_code_count**: 7
- **dead_code_symbols**: 7 entry(ies)
- **duplication_pct**: 73.43
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 424
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 28645
- **max_cognitive_complexity**: 38
- **max_cyclomatic_complexity**: 54
- **sloc**: 24361
- **test_file_count**: 29

# Architecture: appwrite/console

## Context
- **Repository**: `appwrite/console`
- **SHA**: `843f17e6e0ebe1f6c6ef01efa1ec96ae9bb2f85c`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — appwrite/console
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _appwrite_console["@appwrite/console : MODULE"]:::atlasJob
```

## Component Details
- **@appwrite/console** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (35.11/100)
- **Technical Debt Score**: 64.89
- **Estimated Remediation Effort**: 106.16h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 34.92 | 0.20 | avg_cc=3.27, max_cc=54, duplication=73.43%, dead_code=7 |
| Dependency Health | `B` | 80.51 | 0.15 | dependencies=78, outdated=0, vulnerable=7, has_lockfile=False |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=2.63, max_cognitive=38, fitness_violations=3, oversized_files=4 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=8, operational_antipatterns=18, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=31, secrets=1, pipeline_security_findings=8 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (73.43) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (38.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (54.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 78 | **Vulnerabilities**: 31 | **Secrets**: 1

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-27mw-82g8-phjj`** `@sveltejs/kit` `2.61.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29g2-3rmr-qm68`** `@sveltejs/kit` `2.61.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3r8g-jcqq-3p5j`** `@sveltejs/kit` `2.61.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-55q2-fjhq-7xh7`** `dompurify` `3.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6688-9rhm-gjv2`** `dompurify` `3.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6cf5-gc4q-fm3x`** `@sveltejs/kit` `2.61.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `vitest` `4.1.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-866w-xmhq-wj7x`** `@sveltejs/kit` `2.61.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9jrq-w75r-8gcw`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c6gr-qvv4-5v3f`** `dompurify` `3.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cg2g-xh64-v4q7`** `dompurify` `3.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fgmj-fm8m-jvvx`** `echarts` `5.6.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fx2h-pf6j-xcff`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hrxw-jjj6-2g2j`** `dompurify` `3.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jf9x-2fg2-hx4w`** `@sveltejs/adapter-static` `3.0.10` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mrv2-3pqr-j5jr`** `dompurify` `3.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mw6w-2fmv-pvw3`** `@sveltejs/kit` `2.61.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-p4f5-76q4-ffq7`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-p9ff-h696-f583`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pfhg-q3qv-9q6r`** `@sveltejs/kit` `2.61.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qm7q-q8h9-jg8q`** `dompurify` `3.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r825-w8mm-5pxw`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r9w7-75q6-r884`** `cron-parser` `4.9.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rq7h-c2jc-7f22`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rqp5-r3wg-vg35`** `@sveltejs/kit` `2.61.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-v2wj-q39q-566r`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-v6wh-96g9-6wx3`** `vite` `7.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-wqjv-9729-c5q2`** `@sveltejs/kit` `2.61.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `src/routes/(console)/project-[region]-[project]/auth/(providers)/mainOAuth.svelte:345` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `@ai-sdk/svelte` `1.1.24` (npm, `package.json`)
- `@appwrite.io/console` `*` (npm, `package.json`)
- `@appwrite.io/pink-icons` `0.25.0` (npm, `package.json`)
- `@appwrite.io/pink-icons-svelte` `*` (npm, `package.json`)
- `@appwrite.io/pink-legacy` `1.0.3` (npm, `package.json`)
- `@appwrite.io/pink-svelte` `*` (npm, `package.json`)
- `@codemirror/autocomplete` `6.20.2` (npm, `package.json`)
- `@codemirror/commands` `6.10.3` (npm, `package.json`)
- `@codemirror/language` `6.12.3` (npm, `package.json`)
- `@codemirror/lint` `6.9.6` (npm, `package.json`)
- `@codemirror/search` `6.7.0` (npm, `package.json`)
- `@codemirror/state` `6.6.0` (npm, `package.json`)
- `@codemirror/view` `6.43.0` (npm, `package.json`)
- `@eslint/compat` `1.4.1` (npm, `package.json`)
- `@eslint/js` `9.39.4` (npm, `package.json`)
- `@faker-js/faker` `10.6.0` (npm, `package.json`)
- `@lezer/common` `1.5.2` (npm, `package.json`)
- `@lezer/highlight` `1.2.3` (npm, `package.json`)
- `@melt-ui/pp` `0.3.2` (npm, `package.json`)
- `@melt-ui/svelte` `0.86.6` (npm, `package.json`)
- `@plausible-analytics/tracker` `0.4.5` (npm, `package.json`)
- `@playwright/test` `1.60.0` (npm, `package.json`)
- `@popperjs/core` `2.11.8` (npm, `package.json`)
- `@sentry/sveltekit` `8.55.2` (npm, `package.json`)
- `@stripe/stripe-js` `3.5.0` (npm, `package.json`)
- `@sveltejs/adapter-static` `3.0.10` (npm, `package.json`)
- `@sveltejs/kit` `2.61.1` (npm, `package.json`)
- `@sveltejs/vite-plugin-svelte` `5.1.1` (npm, `package.json`)
- `@testing-library/dom` `10.4.1` (npm, `package.json`)
- `@testing-library/jest-dom` `6.9.1` (npm, `package.json`)
- ... (+48 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b["4b935bec-4c46-4f51-8e94-5a2e9431c34b"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_copilot_setup_steps_yml_copilot_setup_steps["copilot-setup-steps.yml#copilot-setup-steps"]:::atlasJob
        job_dockerize_profiles_yml_dockerize_profiles["dockerize-profiles.yml#dockerize-profiles"]:::atlasJob
        job_e2e_yml_e2e["e2e.yml#e2e"]:::atlasJob
        job_production_yml_build["production.yml#build"]:::atlasJob
        job_production_yml_deploy["production.yml#deploy"]:::atlasJob
        job_publish_yml_publish_cloud_no_regions["publish.yml#publish-cloud-no-regions"]:::atlasJob
        job_publish_yml_publish_self_hosted["publish.yml#publish-self-hosted"]:::atlasJob
        job_staging_yml_build["staging.yml#build"]:::atlasJob
        job_staging_yml_deploy["staging.yml#deploy"]:::atlasJob
        job_stale_yml_stale["stale.yml#stale"]:::atlasJob
        job_tests_yml_build["tests.yml#build"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_staging["staging"]:::atlasTarget
    end
    job_staging_yml_build -->|DEPLOYS_TO| env_staging
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|BUILT_BY| job_copilot_setup_steps_yml_copilot_setup_steps
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|BUILT_BY| job_dockerize_profiles_yml_dockerize_profiles
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|BUILT_BY| job_e2e_yml_e2e
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|BUILT_BY| job_production_yml_build
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|BUILT_BY| job_stale_yml_stale
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|BUILT_BY| job_tests_yml_build
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|DEPLOYED_BY| job_production_yml_deploy
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|DEPLOYED_BY| job_publish_yml_publish_cloud_no_regions
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|DEPLOYED_BY| job_publish_yml_publish_self_hosted
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|DEPLOYED_BY| job_staging_yml_build
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|DEPLOYED_BY| job_staging_yml_deploy
    mod_4b935bec_4c46_4f51_8e94_5a2e9431c34b -->|PACKAGED_BY| art_Dockerfile
    art_Dockerfile -->|BUILT_BY| job_dockerize_profiles_yml_dockerize_profiles
    art_Dockerfile -->|BUILT_BY| job_production_yml_build
    art_Dockerfile -->|BUILT_BY| job_publish_yml_publish_cloud_no_regions
    art_Dockerfile -->|BUILT_BY| job_publish_yml_publish_self_hosted
    art_Dockerfile -->|BUILT_BY| job_staging_yml_build
    art_Dockerfile -->|DEPLOYED_BY| job_production_yml_deploy
    art_Dockerfile -->|DEPLOYED_BY| job_staging_yml_deploy
```

- `staging.yml#build` (ci_job) --[DEPLOYS_TO]--> `staging` (environment)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[BUILT_BY]--> `copilot-setup-steps.yml#copilot-setup-steps` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[BUILT_BY]--> `dockerize-profiles.yml#dockerize-profiles` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[BUILT_BY]--> `e2e.yml#e2e` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[BUILT_BY]--> `production.yml#build` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[BUILT_BY]--> `stale.yml#stale` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[BUILT_BY]--> `tests.yml#build` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[DEPLOYED_BY]--> `production.yml#deploy` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish-cloud-no-regions` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish-self-hosted` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[DEPLOYED_BY]--> `staging.yml#build` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[DEPLOYED_BY]--> `staging.yml#deploy` (ci_job)
- `4b935bec-4c46-4f51-8e94-5a2e9431c34b` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `Dockerfile` (container) --[BUILT_BY]--> `dockerize-profiles.yml#dockerize-profiles` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `production.yml#build` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `publish.yml#publish-cloud-no-regions` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `publish.yml#publish-self-hosted` (ci_job)
- `Dockerfile` (container) --[BUILT_BY]--> `staging.yml#build` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `production.yml#deploy` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `staging.yml#deploy` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — appwrite/console
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["appwrite/console (8 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (3 workflows · 6 jobs)"]
    direction TB
    subgraph sg_wf_3_Production_deployment["Production deployment (2 jobs)"]
      direction TB
      wf_3_Production_deployment(["Trigger: Production deployment"]):::atlasWorkflow
      job_3_build["build"]:::atlasJob
      job_3_deploy["deploy"]:::atlasJob
      wf_3_Production_deployment --> job_3_build
      job_3_build --> job_3_deploy
    end
    pipeline_root --> wf_3_Production_deployment
    subgraph sg_wf_4_Publish["Publish (2 jobs)"]
      direction TB
      wf_4_Publish(["Trigger: Publish"]):::atlasWorkflow
      job_4_publish_self_hosted["publish-self-hosted"]:::atlasJob
      job_4_publish_cloud_no_regions["publish-cloud-no-regions"]:::atlasJob
      wf_4_Publish --> job_4_publish_self_hosted
      wf_4_Publish --> job_4_publish_cloud_no_regions
    end
    pipeline_root --> wf_4_Publish
    subgraph sg_wf_5_Staging_deployment["Staging deployment (2 jobs)"]
      direction TB
      wf_5_Staging_deployment(["Trigger: Staging deployment"]):::atlasWorkflow
      job_5_build["build"]:::atlasJob
      job_5_deploy["deploy"]:::atlasJob
      wf_5_Staging_deployment --> job_5_build
      job_5_build --> job_5_deploy
    end
    pipeline_root --> wf_5_Staging_deployment
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_2_E2E["E2E (1 jobs)"]
      direction TB
      wf_2_E2E(["Trigger: E2E"]):::atlasWorkflow
      job_2_e2e["e2e"]:::atlasJob
      wf_2_E2E --> job_2_e2e
    end
    pipeline_root --> wf_2_E2E
    subgraph sg_wf_7_Tests["Tests (1 jobs)"]
      direction TB
      wf_7_Tests(["Trigger: Tests"]):::atlasWorkflow
      job_7_build["build"]:::atlasJob
      wf_7_Tests --> job_7_build
    end
    pipeline_root --> wf_7_Tests
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_Copilot_Setup_Steps["Copilot Setup Steps (1 jobs)"]
      direction TB
      wf_0_Copilot_Setup_Steps(["Trigger: Copilot Setup Steps"]):::atlasWorkflow
      job_0_copilot_setup_steps["copilot-setup-steps"]:::atlasJob
      wf_0_Copilot_Setup_Steps --> job_0_copilot_setup_steps
    end
    pipeline_root --> wf_0_Copilot_Setup_Steps
    subgraph sg_wf_1_Dockerize_Profiles["Dockerize Profiles (1 jobs)"]
      direction TB
      wf_1_Dockerize_Profiles(["Trigger: Dockerize Profiles"]):::atlasWorkflow
      job_1_dockerize_profiles["dockerize-profiles"]:::atlasJob
      wf_1_Dockerize_Profiles --> job_1_dockerize_profiles
    end
    pipeline_root --> wf_1_Dockerize_Profiles
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_6_Mark_stale_issues["Mark stale issues (1 jobs)"]
      direction TB
      wf_6_Mark_stale_issues(["Trigger: Mark stale issues"]):::atlasWorkflow
      job_6_stale["stale"]:::atlasJob
      wf_6_Mark_stale_issues --> job_6_stale
    end
    pipeline_root --> wf_6_Mark_stale_issues
  end
```
