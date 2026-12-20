---
title: Architecture — n8n-io/n8n-nodes-starter
description: Arc42 and Pipeline report for n8n-io/n8n-nodes-starter
---

# Repository Architecture Analysis: n8n-io/n8n-nodes-starter

## Metadata
- **SHA**: `cc23e97edc89e0fd244c8367018134ae36bc4676`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.39
- **avg_cyclomatic_complexity**: 2.0
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 80.62
- **file_complexities**: 18 entry(ies)
- **files_analyzed**: 18
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: TypeScript
- **import_edges**: 66 entry(ies)
- **loc**: 1096
- **max_cognitive_complexity**: 13
- **max_cyclomatic_complexity**: 6
- **sloc**: 975

# Architecture: n8n-io/n8n-nodes-starter

## Context
- **Repository**: `n8n-io/n8n-nodes-starter`
- **SHA**: `cc23e97edc89e0fd244c8367018134ae36bc4676`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — n8n-io/n8n-nodes-starter
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    n8n_nodes_starter["n8n-nodes-starter : MODULE"]:::atlasJob
```

## Component Details
- **n8n-nodes-starter** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (66.26/100)
- **Technical Debt Score**: 33.74
- **Estimated Remediation Effort**: 48.56h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.00, max_cc=6, duplication=80.62%, dead_code=0 |
| Dependency Health | `A` | 98.72 | 0.15 | dependencies=704, outdated=0, vulnerable=18, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=1.39, max_cognitive=13, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `C` | 79.00 | 0.15 | workflows=5, operational_antipatterns=3, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=18, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (80.62) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 704 | **Vulnerabilities**: 18 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `11.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-528h-pc64-c93x`** `stream-json` `1.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6pq8-jhm2-2vcw`** `qs` `6.16.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9j36-46c5-8qff`** `css-what` `7.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c6wh-w8c3-cv3g`** `glob` `11.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hqr4-qq8f-hg3x`** `stream-json` `1.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6qr-m48x-3xhh`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mjw6-4jj6-33hc`** `stream-json` `1.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mrhx-c7xc-m3w5`** `zod` `3.25.76` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w3gc-668g-rf8f`** `cross-spawn` `7.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w5hq-g745-h8pq`** `uuid` `10.0.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@n8n/node-cli` `*` (npm, `package.json`)
- `@n8n/node-cli` `1.6.5` (npm, `package-lock.json`)
- `eslint` `9.39.4` (npm, `package-lock.json`)
- `eslint` `9.39.4` (npm, `package.json`)
- `prettier` `3.8.3` (npm, `package-lock.json`)
- `prettier` `3.8.3` (npm, `package.json`)
- `release-it` `21.2.0` (npm, `package-lock.json`)
- `release-it` `21.2.0` (npm, `package.json`)
- `typescript` `5.9.3` (npm, `package-lock.json`)
- `typescript` `5.9.3` (npm, `package.json`)
- `@ai-sdk/provider` `4.0.41` (npm, `package-lock.json`)
- `@anthropic-ai/sdk` `0.27.3` (npm, `package-lock.json`)
- `@asteasolutions/zod-to-openapi` `7.3.4` (npm, `package-lock.json`)
- `@borewit/text-codec` `0.2.3` (npm, `package-lock.json`)
- `@browserbasehq/sdk` `2.31.0` (npm, `package-lock.json`)
- `@browserbasehq/stagehand` `1.14.0` (npm, `package-lock.json`)
- `@cfworker/json-schema` `4.1.8` (npm, `package-lock.json`)
- `@clack/core` `0.5.0` (npm, `package-lock.json`)
- `@clack/prompts` `0.11.0` (npm, `package-lock.json`)
- `@codemirror/autocomplete` `6.20.0` (npm, `package-lock.json`)
- `@codemirror/language` `6.13.1` (npm, `package-lock.json`)
- `@codemirror/state` `6.7.6` (npm, `package-lock.json`)
- `@codemirror/streamparser` `6.0.0` (npm, `package-lock.json`)
- `@codemirror/view` `6.43.15` (npm, `package-lock.json`)
- `@colors/colors` `1.6.0` (npm, `package-lock.json`)
- `@dabh/diagnostics` `2.0.9` (npm, `package-lock.json`)
- `@emnapi/core` `1.9.0` (npm, `package-lock.json`)
- `@emnapi/runtime` `1.9.0` (npm, `package-lock.json`)
- `@emnapi/wasi-threads` `1.2.0` (npm, `package-lock.json`)
- `@eslint-community/eslint-utils` `4.9.1` (npm, `package-lock.json`)
- ... (+674 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_7f8df15d_0a00_4222_94e5_aec7ac0aa085["7f8df15d-0a00-4222-94e5-aec7ac0aa085"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_automerge_scaffold_yml_approve_and_automerge["automerge-scaffold.yml#approve-and-automerge"]:::atlasJob
        job_automerge_scaffold_yml_gate["automerge-scaffold.yml#gate"]:::atlasJob
        job_ci_yml_build["ci.yml#build"]:::atlasJob
        job_notify_scaffold_failure_yml_failed_check["notify-scaffold-failure.yml#failed-check"]:::atlasJob
        job_notify_scaffold_failure_yml_stale_pr["notify-scaffold-failure.yml#stale-pr"]:::atlasJob
        job_publish_yml_publish["publish.yml#publish"]:::atlasJob
        job_verify_scaffold_yml_verify["verify-scaffold.yml#verify"]:::atlasJob
    end
    mod_7f8df15d_0a00_4222_94e5_aec7ac0aa085 -->|BUILT_BY| job_automerge_scaffold_yml_approve_and_automerge
    mod_7f8df15d_0a00_4222_94e5_aec7ac0aa085 -->|BUILT_BY| job_automerge_scaffold_yml_gate
    mod_7f8df15d_0a00_4222_94e5_aec7ac0aa085 -->|BUILT_BY| job_ci_yml_build
    mod_7f8df15d_0a00_4222_94e5_aec7ac0aa085 -->|BUILT_BY| job_notify_scaffold_failure_yml_failed_check
    mod_7f8df15d_0a00_4222_94e5_aec7ac0aa085 -->|BUILT_BY| job_notify_scaffold_failure_yml_stale_pr
    mod_7f8df15d_0a00_4222_94e5_aec7ac0aa085 -->|BUILT_BY| job_verify_scaffold_yml_verify
    mod_7f8df15d_0a00_4222_94e5_aec7ac0aa085 -->|DEPLOYED_BY| job_publish_yml_publish
```

- `7f8df15d-0a00-4222-94e5-aec7ac0aa085` (code_module) --[BUILT_BY]--> `automerge-scaffold.yml#approve-and-automerge` (ci_job)
- `7f8df15d-0a00-4222-94e5-aec7ac0aa085` (code_module) --[BUILT_BY]--> `automerge-scaffold.yml#gate` (ci_job)
- `7f8df15d-0a00-4222-94e5-aec7ac0aa085` (code_module) --[BUILT_BY]--> `ci.yml#build` (ci_job)
- `7f8df15d-0a00-4222-94e5-aec7ac0aa085` (code_module) --[BUILT_BY]--> `notify-scaffold-failure.yml#failed-check` (ci_job)
- `7f8df15d-0a00-4222-94e5-aec7ac0aa085` (code_module) --[BUILT_BY]--> `notify-scaffold-failure.yml#stale-pr` (ci_job)
- `7f8df15d-0a00-4222-94e5-aec7ac0aa085` (code_module) --[BUILT_BY]--> `verify-scaffold.yml#verify` (ci_job)
- `7f8df15d-0a00-4222-94e5-aec7ac0aa085` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — n8n-io/n8n-nodes-starter
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["n8n-io/n8n-nodes-starter (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Auto_merge_scaffold_refresh["Auto-merge scaffold refresh (2 jobs)"]
      direction TB
      wf_0_Auto_merge_scaffold_refresh(["Trigger: Auto-merge scaffold refresh"]):::atlasWorkflow
      job_0_gate["gate"]:::atlasJob
      job_0_approve_and_automerge["approve-and-automerge"]:::atlasJob
      wf_0_Auto_merge_scaffold_refresh --> job_0_gate
      job_0_gate --> job_0_approve_and_automerge
    end
    pipeline_root --> wf_0_Auto_merge_scaffold_refresh
    subgraph sg_wf_1_CI["CI (1 jobs)"]
      direction TB
      wf_1_CI(["Trigger: CI"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      wf_1_CI --> job_1_build
    end
    pipeline_root --> wf_1_CI
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_2_Notify_scaffold_failure["Notify scaffold failure (2 jobs)"]
      direction TB
      wf_2_Notify_scaffold_failure(["Trigger: Notify scaffold failure"]):::atlasWorkflow
      job_2_failed_check["failed-check"]:::atlasJob
      job_2_stale_pr["stale-pr"]:::atlasJob
      wf_2_Notify_scaffold_failure --> job_2_failed_check
      wf_2_Notify_scaffold_failure --> job_2_stale_pr
    end
    pipeline_root --> wf_2_Notify_scaffold_failure
    subgraph sg_wf_4_Verify_scaffold["Verify scaffold (1 jobs)"]
      direction TB
      wf_4_Verify_scaffold(["Trigger: Verify scaffold"]):::atlasWorkflow
      job_4_verify["verify"]:::atlasJob
      wf_4_Verify_scaffold --> job_4_verify
    end
    pipeline_root --> wf_4_Verify_scaffold
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_3_Publish["Publish (1 jobs)"]
      direction TB
      wf_3_Publish(["Trigger: Publish"]):::atlasWorkflow
      job_3_publish["publish"]:::atlasJob
      wf_3_Publish --> job_3_publish
    end
    pipeline_root --> wf_3_Publish
  end
```
