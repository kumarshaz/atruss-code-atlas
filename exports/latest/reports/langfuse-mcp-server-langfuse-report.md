---
title: Architecture — langfuse/mcp-server-langfuse
description: Arc42 and Pipeline report for langfuse/mcp-server-langfuse
---

# Repository Architecture Analysis: langfuse/mcp-server-langfuse

## Metadata
- **SHA**: `0359eb1537162ad2d55bd5add9a7c92f48b55594`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.0
- **avg_cyclomatic_complexity**: 3.4
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 30.98
- **file_complexities**: 2 entry(ies)
- **files_analyzed**: 2
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: TypeScript
- **import_edges**: 13 entry(ies)
- **loc**: 250
- **max_cognitive_complexity**: 10
- **max_cyclomatic_complexity**: 8
- **sloc**: 215

# Architecture: langfuse/mcp-server-langfuse

## Context
- **Repository**: `langfuse/mcp-server-langfuse`
- **SHA**: `0359eb1537162ad2d55bd5add9a7c92f48b55594`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — langfuse/mcp-server-langfuse
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    mcp_server_langfuse["mcp-server-langfuse : MODULE"]:::atlasJob
```

## Component Details
- **mcp-server-langfuse** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (60.71/100)
- **Technical Debt Score**: 39.29
- **Estimated Remediation Effort**: 27.52h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 73.40 | 0.20 | avg_cc=3.40, max_cc=8, duplication=30.98%, dead_code=0 |
| Dependency Health | `A` | 92.86 | 0.15 | dependencies=28, outdated=0, vulnerable=4, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=3.00, max_cognitive=10, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 30.00 | 0.20 | vulnerabilities=10, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (30.98) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 28 | **Vulnerabilities**: 10 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/sdk` `1.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-46jr-4wx8-v453`** `@modelcontextprotocol/sdk` `1.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6prh-2h8m-c8cw`** `@modelcontextprotocol/sdk` `1.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6prh-2h8m-c8cw`** `@modelcontextprotocol/sdk` `1.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8r9q-7v3j-jr4g`** `@modelcontextprotocol/sdk` `1.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8r9q-7v3j-jr4g`** `@modelcontextprotocol/sdk` `1.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mrhx-c7xc-m3w5`** `zod` `3.24.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mrhx-c7xc-m3w5`** `zod` `3.24.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-w48q-cv73-mx4w`** `@modelcontextprotocol/sdk` `1.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-w48q-cv73-mx4w`** `@modelcontextprotocol/sdk` `1.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@modelcontextprotocol/sdk` `1.5.0` (npm, `package-lock.json`)
- `@modelcontextprotocol/sdk` `1.5.0` (npm, `package.json`)
- `@types/node` `22.13.4` (npm, `package-lock.json`)
- `@types/node` `22.13.4` (npm, `package.json`)
- `langfuse` `3.35.2` (npm, `package-lock.json`)
- `langfuse` `3.35.2` (npm, `package.json`)
- `typescript` `5.7.3` (npm, `package-lock.json`)
- `typescript` `5.7.3` (npm, `package.json`)
- `zod` `3.24.2` (npm, `package-lock.json`)
- `zod` `3.24.2` (npm, `package.json`)
- `bytes` `3.1.2` (npm, `package-lock.json`)
- `content-type` `1.0.5` (npm, `package-lock.json`)
- `depd` `2.0.0` (npm, `package-lock.json`)
- `eventsource` `3.0.5` (npm, `package-lock.json`)
- `eventsource-parser` `3.0.0` (npm, `package-lock.json`)
- `http-errors` `2.0.0` (npm, `package-lock.json`)
- `iconv-lite` `0.6.3` (npm, `package-lock.json`)
- `inherits` `2.0.4` (npm, `package-lock.json`)
- `langfuse-core` `3.35.2` (npm, `package-lock.json`)
- `mustache` `4.2.0` (npm, `package-lock.json`)
- `raw-body` `3.0.0` (npm, `package-lock.json`)
- `safer-buffer` `2.1.2` (npm, `package-lock.json`)
- `setprototypeof` `1.2.0` (npm, `package-lock.json`)
- `statuses` `2.0.1` (npm, `package-lock.json`)
- `toidentifier` `1.0.1` (npm, `package-lock.json`)
- `undici-types` `6.20.0` (npm, `package-lock.json`)
- `unpipe` `1.0.0` (npm, `package-lock.json`)
- `zod-to-json-schema` `3.24.1` (npm, `package-lock.json`)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — langfuse/mcp-server-langfuse
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
