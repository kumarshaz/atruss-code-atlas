---
title: Architecture — nextcloud/files_mindmap
description: Arc42 and Pipeline report for nextcloud/files_mindmap
---

# Repository Architecture Analysis: nextcloud/files_mindmap

## Metadata
- **SHA**: `016c0f54496928da72321119e9c2377eabc274de`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.69
- **avg_cyclomatic_complexity**: 2.12
- **component_count**: 1
- **dead_code_count**: 9
- **dead_code_symbols**: 9 entry(ies)
- **duplication_pct**: 77.94
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 113
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 5773
- **max_cognitive_complexity**: 51
- **max_cyclomatic_complexity**: 27
- **sloc**: 5276
- **test_file_count**: 9

# Architecture: nextcloud/files_mindmap

## Context
- **Repository**: `nextcloud/files_mindmap`
- **SHA**: `016c0f54496928da72321119e9c2377eabc274de`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — nextcloud/files_mindmap
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    files_mindmap["files_mindmap : MODULE"]:::atlasJob
```

## Component Details
- **files_mindmap** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (42.19/100)
- **Technical Debt Score**: 57.81
- **Estimated Remediation Effort**: 175.79h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 39.00 | 0.20 | avg_cc=2.12, max_cc=27, duplication=77.94%, dead_code=9 |
| Dependency Health | `A` | 97.24 | 0.15 | dependencies=1160, outdated=0, vulnerable=64, has_lockfile=True |
| Maintainability | `F` | 57.00 | 0.15 | avg_cognitive=1.69, max_cognitive=51, fitness_violations=3, oversized_files=0 |
| Pipeline Health | `F` | 5.00 | 0.15 | workflows=8, operational_antipatterns=18, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=115, secrets=0, pipeline_security_findings=5 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (77.94) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (51.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (27.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1160 | **Vulnerabilities**: 115 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22p9-wv53-3rq4`** `linkify-it` `2.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-253c-mchw-3w2r`** `markdown-it` `8.4.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-253c-mchw-3w2r`** `markdown-it` `8.x` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.10.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `5.5.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2pr6-76vf-7546`** `js-yaml` `3.10.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35jh-r3h4-6jhm`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35jh-r3h4-6jhm`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35jh-r3h4-6jhm`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35jh-r3h4-6jhm`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `5.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-43f8-2h32-f4cj`** `hosted-git-info` `2.7.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.5.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4xc9-xhrj-v574`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4xc9-xhrj-v574`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4xc9-xhrj-v574`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4xc9-xhrj-v574`** `lodash` `4.17.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.10.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52f5-9888-hmc6`** `tmp` `0.0.33` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.10.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6chw-6frg-f759`** `acorn` `5.7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6rw7-vpxm-498p`** `qs` `6.5.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6v5v-wf23-fmfq`** `markdown-it` `8.4.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6v5v-wf23-fmfq`** `markdown-it` `8.x` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6vfc-qv3f-vr6c`** `markdown-it` `8.4.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6vfc-qv3f-vr6c`** `markdown-it` `8.x` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73rr-hh4g-fpgx`** `diff` `1.0.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@babel/core` `7.3.3` (npm, `vendor/jquery/package.json`)
- `@babel/plugin-transform-for-of` `7.2.0` (npm, `vendor/jquery/package.json`)
- `@markedjs/html-differ` `2.0.0` (npm, `vendor/marked/package-lock.json`)
- `@markedjs/html-differ` `2.0.0` (npm, `vendor/marked/package.json`)
- `@nextcloud/auth` `2.5.0` (npm, `package.json`)
- `@nextcloud/auth` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/axios` `2.4.0` (npm, `package.json`)
- `@nextcloud/axios` `2.6.0` (npm, `package-lock.json`)
- `@nextcloud/browserslist-config` `3.0.0` (npm, `package.json`)
- `@nextcloud/browserslist-config` `3.1.2` (npm, `package-lock.json`)
- `@nextcloud/dialogs` `8.0.0` (npm, `package-lock.json`)
- `@nextcloud/dialogs` `8.0.0` (npm, `package.json`)
- `@nextcloud/eslint-config` `9.1.0` (npm, `package-lock.json`)
- `@nextcloud/eslint-config` `9.1.0` (npm, `package.json`)
- `@nextcloud/event-bus` `3.1.0` (npm, `package.json`)
- `@nextcloud/event-bus` `3.3.3` (npm, `package-lock.json`)
- `@nextcloud/files` `4.2.1` (npm, `package-lock.json`)
- `@nextcloud/files` `4.2.1` (npm, `package.json`)
- `@nextcloud/l10n` `3.5.0` (npm, `package-lock.json`)
- `@nextcloud/l10n` `3.5.0` (npm, `package.json`)
- `@nextcloud/logger` `3.0.0` (npm, `package.json`)
- `@nextcloud/logger` `3.0.3` (npm, `package-lock.json`)
- `@nextcloud/paths` `3.1.0` (npm, `package-lock.json`)
- `@nextcloud/paths` `3.1.0` (npm, `package.json`)
- `@nextcloud/router` `3.2.0` (npm, `package-lock.json`)
- `@nextcloud/router` `3.2.0` (npm, `package.json`)
- `@nextcloud/sharing` `0.4.0` (npm, `package-lock.json`)
- `@nextcloud/sharing` `0.4.0` (npm, `package.json`)
- `@nextcloud/viewer` `2.0.0-beta.22` (npm, `package-lock.json`)
- `@nextcloud/viewer` `2.0.0-beta.22` (npm, `package.json`)
- ... (+1130 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_aa851f14_3a58_4313_8469_8915ddc76caa["aa851f14-3a58-4313-8469-8915ddc76caa"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ai_policy_yml_check_ai_trailers["ai-policy.yml#check-ai-trailers"]:::atlasJob
        job_appstore_build_publish_yml_build_and_publish["appstore-build-publish.yml#build_and_publish"]:::atlasJob
        job_lint_eslint_yml_changes["lint-eslint.yml#changes"]:::atlasJob
        job_lint_eslint_yml_lint["lint-eslint.yml#lint"]:::atlasJob
        job_lint_eslint_yml_summary["lint-eslint.yml#summary"]:::atlasJob
        job_node_test_yml_changes["node-test.yml#changes"]:::atlasJob
        job_node_test_yml_summary["node-test.yml#summary"]:::atlasJob
        job_node_test_yml_test["node-test.yml#test"]:::atlasJob
        job_npm_audit_fix_yml_build["npm-audit-fix.yml#build"]:::atlasJob
        job_pr_feedback_yml_pr_feedback["pr-feedback.yml#pr-feedback"]:::atlasJob
        job_release_relay_yml_notify["release-relay.yml#notify"]:::atlasJob
        job_sync_workflow_templates_yml_dispatch["sync-workflow-templates.yml#dispatch"]:::atlasJob
    end
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_ai_policy_yml_check_ai_trailers
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_lint_eslint_yml_changes
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_lint_eslint_yml_lint
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_lint_eslint_yml_summary
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_node_test_yml_changes
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_node_test_yml_summary
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_node_test_yml_test
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_npm_audit_fix_yml_build
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_pr_feedback_yml_pr_feedback
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|BUILT_BY| job_sync_workflow_templates_yml_dispatch
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|DEPLOYED_BY| job_appstore_build_publish_yml_build_and_publish
    mod_aa851f14_3a58_4313_8469_8915ddc76caa -->|DEPLOYED_BY| job_release_relay_yml_notify
```

- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `ai-policy.yml#check-ai-trailers` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `lint-eslint.yml#changes` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `lint-eslint.yml#lint` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `lint-eslint.yml#summary` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `node-test.yml#changes` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `node-test.yml#summary` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `node-test.yml#test` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `npm-audit-fix.yml#build` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `pr-feedback.yml#pr-feedback` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[BUILT_BY]--> `sync-workflow-templates.yml#dispatch` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[DEPLOYED_BY]--> `appstore-build-publish.yml#build_and_publish` (ci_job)
- `aa851f14-3a58-4313-8469-8915ddc76caa` (code_module) --[DEPLOYED_BY]--> `release-relay.yml#notify` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/files_mindmap
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/files_mindmap (8 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (4 workflows · 8 jobs)"]
    direction TB
    subgraph sg_wf_0_AI_Policy["AI Policy (1 jobs)"]
      direction TB
      wf_0_AI_Policy(["Trigger: AI Policy"]):::atlasWorkflow
      job_0_check_ai_trailers["check-ai-trailers"]:::atlasJob
      wf_0_AI_Policy --> job_0_check_ai_trailers
    end
    pipeline_root --> wf_0_AI_Policy
    subgraph sg_wf_2_Lint_eslint["Lint eslint (3 jobs)"]
      direction TB
      wf_2_Lint_eslint(["Trigger: Lint eslint"]):::atlasWorkflow
      job_2_changes["changes"]:::atlasJob
      job_2_lint["lint"]:::atlasJob
      job_2_summary["summary"]:::atlasJob
      wf_2_Lint_eslint --> job_2_changes
      job_2_changes --> job_2_lint
      job_2_changes --> job_2_summary
      job_2_lint --> job_2_summary
    end
    pipeline_root --> wf_2_Lint_eslint
    subgraph sg_wf_3_Node_tests["Node tests (3 jobs)"]
      direction TB
      wf_3_Node_tests(["Trigger: Node tests"]):::atlasWorkflow
      job_3_changes["changes"]:::atlasJob
      job_3_test["test"]:::atlasJob
      job_3_summary["summary"]:::atlasJob
      wf_3_Node_tests --> job_3_changes
      job_3_changes --> job_3_test
      job_3_changes --> job_3_summary
      job_3_test --> job_3_summary
    end
    pipeline_root --> wf_3_Node_tests
    subgraph sg_wf_5_No_op_please_remove_this_workflow["No-op please remove this workflow (1 jobs)"]
      direction TB
      wf_5_No_op_please_remove_this_workflow(["Trigger: No-op please remove this workflow"]):::atlasWorkflow
      job_5_pr_feedback["pr-feedback"]:::atlasJob
      wf_5_No_op_please_remove_this_workflow --> job_5_pr_feedback
    end
    pipeline_root --> wf_5_No_op_please_remove_this_workflow
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Build_and_publish_app_release["Build and publish app release (1 jobs)"]
      direction TB
      wf_1_Build_and_publish_app_release(["Trigger: Build and publish app release"]):::atlasWorkflow
      job_1_build_and_publish["build_and_publish"]:::atlasJob
      wf_1_Build_and_publish_app_release --> job_1_build_and_publish
    end
    pipeline_root --> wf_1_Build_and_publish_app_release
    subgraph sg_wf_6_Notify_release_relay_on_release["Notify release-relay on release (1 jobs)"]
      direction TB
      wf_6_Notify_release_relay_on_release(["Trigger: Notify release-relay on release"]):::atlasWorkflow
      job_6_notify["notify"]:::atlasJob
      wf_6_Notify_release_relay_on_release --> job_6_notify
    end
    pipeline_root --> wf_6_Notify_release_relay_on_release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_7_Update_workflows["Update workflows (1 jobs)"]
      direction TB
      wf_7_Update_workflows(["Trigger: Update workflows"]):::atlasWorkflow
      job_7_dispatch["dispatch"]:::atlasJob
      wf_7_Update_workflows --> job_7_dispatch
    end
    pipeline_root --> wf_7_Update_workflows
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_Npm_audit_fix_and_compile["Npm audit fix and compile (1 jobs)"]
      direction TB
      wf_4_Npm_audit_fix_and_compile(["Trigger: Npm audit fix and compile"]):::atlasWorkflow
      job_4_build["build"]:::atlasJob
      wf_4_Npm_audit_fix_and_compile --> job_4_build
    end
    pipeline_root --> wf_4_Npm_audit_fix_and_compile
  end
```
