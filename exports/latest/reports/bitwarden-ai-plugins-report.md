---
title: Architecture — bitwarden/ai-plugins
description: Arc42 and Pipeline report for bitwarden/ai-plugins
---

# Repository Architecture Analysis: bitwarden/ai-plugins

## Metadata
- **SHA**: `b9570d33a67c20bf0818a218844acc81bc09bad9`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.85
- **avg_cyclomatic_complexity**: 4.61
- **component_count**: 5
- **dead_code_count**: 2
- **dead_code_symbols**: 2 entry(ies)
- **duplication_pct**: 85.02
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 57
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React
- **import_edges**: 100 entry(ies)
- **loc**: 13598
- **max_cognitive_complexity**: 137
- **max_cyclomatic_complexity**: 98
- **sloc**: 10824
- **test_file_count**: 33

# Architecture: bitwarden/ai-plugins

## Context
- **Repository**: `bitwarden/ai-plugins`
- **SHA**: `b9570d33a67c20bf0818a218844acc81bc09bad9`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — bitwarden/ai-plugins
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _bitwarden_ai_plugins["@bitwarden/ai-plugins : MODULE"]:::atlasJob
    _bitwarden_atlassian_tools_mcp["@bitwarden/atlassian-tools-mcp : MODULE"]:::atlasJob
    _bitwarden_auditing_external_claude_plugins_beautify["@bitwarden/auditing-external-claude-plugins-beautify : MODULE"]:::atlasJob
    ConfluenceClient["ConfluenceClient : SERVICE"]:::atlasJob
    JiraClient["JiraClient : SERVICE"]:::atlasJob
    repo_root(["bitwarden/ai-plugins"]):::atlasRoot
    repo_root --> ConfluenceClient
    repo_root --> JiraClient
    repo_root --> _bitwarden_ai_plugins
    repo_root --> _bitwarden_atlassian_tools_mcp
    repo_root --> _bitwarden_auditing_external_claude_plugins_beautify
```

## Component Details
- **@bitwarden/ai-plugins** (`package.json`): MODULE
- **@bitwarden/atlassian-tools-mcp** (`plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`): MODULE
- **@bitwarden/auditing-external-claude-plugins-beautify** (`plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package.json`): MODULE
- **ConfluenceClient** (`plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/src/confluence/client.ts`): SERVICE
- **JiraClient** (`plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/src/jira/client.ts`): SERVICE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (53.13/100)
- **Technical Debt Score**: 46.87
- **Estimated Remediation Effort**: 55.72h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 39.56 | 0.20 | avg_cc=4.61, max_cc=98, duplication=85.02%, dead_code=2 |
| Dependency Health | `A` | 95.45 | 0.15 | dependencies=33, outdated=0, vulnerable=3, has_lockfile=True |
| Maintainability | `F` | 52.00 | 0.15 | avg_cognitive=4.85, max_cognitive=137, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `B` | 84.00 | 0.15 | workflows=7, operational_antipatterns=6, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=5, secrets=3, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (85.02) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (137.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (98.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 33 | **Vulnerabilities**: 5 | **Secrets**: 3

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-26pv-57r2-4g6r`** `axios` `1.20.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6746-99mh-37fc`** `axios` `1.20.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qxr8-q827-836c`** `glob` `13.0.7` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `plugins/bitwarden-security-engineer/skills/detecting-secrets/SKILL.md:16` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-003`** at `plugins/bitwarden-security-engineer/skills/detecting-secrets/SKILL.md:40` (`var apiKey = "sk-p***REDACTED***";`)
- **[CRITICAL] `ATRUSS-SEC-003`** at `plugins/bitwarden-security-engineer/skills/detecting-secrets/SKILL.md:59` (`"apiKey": "sk-p***REDACTED***"`)

### Inventory Sample
- `@modelcontextprotocol/sdk` `1.32.0` (npm, `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`)
- `@types/node` `26.6.6` (npm, `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`)
- `axios` `1.20.0` (npm, `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`)
- `corepack` `0.36.0` (npm, `package.json`)
- `corepack` `0.36.0` (npm, `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`)
- `cspell` `10.2.2` (npm, `package.json`)
- `husky` `9.1.7` (npm, `package.json`)
- `js-beautify` `2.0.3` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `js-beautify` `2.0.3` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package.json`)
- `lint-staged` `17.5.0` (npm, `package.json`)
- `marked` `16.4.2` (npm, `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`)
- `marklassian` `1.2.1` (npm, `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`)
- `prettier` `3.9.6` (npm, `package.json`)
- `typescript` `7.0.2` (npm, `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`)
- `vitest` `5.0.2` (npm, `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`)
- `zod` `4.6.6` (npm, `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server/package.json`)
- `@one-ini/wasm` `0.2.1` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `abbrev` `5.0.0` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `balanced-match` `4.0.4` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `brace-expansion` `5.0.13` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `commander` `14.0.3` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `config-chain` `1.1.13` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `editorconfig` `3.0.2` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `glob` `13.0.7` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `ini` `1.3.8` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `js-cookie` `3.0.8` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `lru-cache` `11.5.3` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `minimatch` `10.2.6` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `minipass` `7.1.3` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- `nopt` `10.0.1` (npm, `plugins/bitwarden-security-engineer/skills/auditing-external-claude-plugins/scripts/package-lock.json`)
- ... (+3 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_plugins_bitwarden_atlassian_tools_mcp_bitwarden_atlassian_mcp_server["plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_atlassian_mcp_server_test_yml_launch["atlassian-mcp-server-test.yml#launch"]:::atlasJob
    end
    mod_plugins_bitwarden_atlassian_tools_mcp_bitwarden_atlassian_mcp_server -->|BUILT_BY| job_atlassian_mcp_server_test_yml_launch
```

- `plugins/bitwarden-atlassian-tools/mcp/bitwarden-atlassian-mcp-server` (code_module) --[BUILT_BY]--> `atlassian-mcp-server-test.yml#launch` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — bitwarden/ai-plugins
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["bitwarden/ai-plugins (7 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (4 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_0_Atlassian_MCP_Server_Build["Atlassian MCP Server Build (1 jobs)"]
      direction TB
      wf_0_Atlassian_MCP_Server_Build(["Trigger: Atlassian MCP Server Build"]):::atlasWorkflow
      job_0_build["build"]:::atlasJob
      wf_0_Atlassian_MCP_Server_Build --> job_0_build
    end
    pipeline_root --> wf_0_Atlassian_MCP_Server_Build
    subgraph sg_wf_1_Atlassian_MCP_Server_Testing["Atlassian MCP Server Testing (2 jobs)"]
      direction TB
      wf_1_Atlassian_MCP_Server_Testing(["Trigger: Atlassian MCP Server Testing"]):::atlasWorkflow
      job_1_testing["testing"]:::atlasJob
      job_1_launch["launch"]:::atlasJob
      wf_1_Atlassian_MCP_Server_Testing --> job_1_testing
      wf_1_Atlassian_MCP_Server_Testing --> job_1_launch
    end
    pipeline_root --> wf_1_Atlassian_MCP_Server_Testing
    subgraph sg_wf_3_Lint["Lint (1 jobs)"]
      direction TB
      wf_3_Lint(["Trigger: Lint"]):::atlasWorkflow
      job_3_lint["lint"]:::atlasJob
      wf_3_Lint --> job_3_lint
    end
    pipeline_root --> wf_3_Lint
    subgraph sg_wf_4_Plugin_Mod_Testing["Plugin Mod Testing (1 jobs)"]
      direction TB
      wf_4_Plugin_Mod_Testing(["Trigger: Plugin Mod Testing"]):::atlasWorkflow
      job_4_testing["testing"]:::atlasJob
      wf_4_Plugin_Mod_Testing --> job_4_testing
    end
    pipeline_root --> wf_4_Plugin_Mod_Testing
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_5_Respond["Respond (1 jobs)"]
      direction TB
      wf_5_Respond(["Trigger: Respond"]):::atlasWorkflow
      job_5_respond["respond"]:::atlasJob
      wf_5_Respond --> job_5_respond
    end
    pipeline_root --> wf_5_Respond
    subgraph sg_wf_6_Code_Review["Code Review (1 jobs)"]
      direction TB
      wf_6_Code_Review(["Trigger: Code Review"]):::atlasWorkflow
      job_6_review["review"]:::atlasJob
      wf_6_Code_Review --> job_6_review
    end
    pipeline_root --> wf_6_Code_Review
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_2_Audit_External_Claude_Plugin["Audit External Claude Plugin (1 jobs)"]
      direction TB
      wf_2_Audit_External_Claude_Plugin(["Trigger: Audit External Claude Plugin"]):::atlasWorkflow
      job_2_audit["audit"]:::atlasJob
      wf_2_Audit_External_Claude_Plugin --> job_2_audit
    end
    pipeline_root --> wf_2_Audit_External_Claude_Plugin
  end
```
