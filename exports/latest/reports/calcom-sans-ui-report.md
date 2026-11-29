---
title: Architecture — calcom/sans-ui
description: Arc42 and Pipeline report for calcom/sans-ui
---

# Repository Architecture Analysis: calcom/sans-ui

## Metadata
- **SHA**: `d7051f40a2a2fb9883f793e9780eadd709d6d04d`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 8.0
- **avg_cyclomatic_complexity**: 6.0
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 73.42
- **file_complexities**: 1 entry(ies)
- **files_analyzed**: 1
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Next.js
- **import_edges**: 6 entry(ies)
- **loc**: 54
- **max_cognitive_complexity**: 8
- **max_cyclomatic_complexity**: 6
- **sloc**: 50

# Architecture: calcom/sans-ui

## Context
- **Repository**: `calcom/sans-ui`
- **SHA**: `d7051f40a2a2fb9883f793e9780eadd709d6d04d`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — calcom/sans-ui
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    _calcom_cal_sans_ui["@calcom/cal-sans-ui : MODULE"]:::atlasJob
```

## Component Details
- **@calcom/cal-sans-ui** (`packages/npm/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (63.00/100)
- **Technical Debt Score**: 37.00
- **Estimated Remediation Effort**: 29.43h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `D` | 63.00 | 0.20 | avg_cc=6.00, max_cc=6, duplication=73.42%, dead_code=0 |
| Dependency Health | `C` | 75.00 | 0.15 | dependencies=5, outdated=0, vulnerable=1, has_lockfile=False |
| Maintainability | `B` | 85.00 | 0.15 | avg_cognitive=8.00, max_cognitive=8, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `C` | 72.00 | 0.20 | vulnerabilities=4, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (73.42) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 5 | **Vulnerabilities**: 4 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-6673-4983-2vx5`** `fonttools` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-768j-98cg-p3fv`** `fonttools` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-1388`** `fonttools` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-1389`** `fonttools` `` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `fontbakery` `*` (PyPI, `archive/requirements.txt`)
- `fontmake` `*` (PyPI, `archive/requirements.txt`)
- `fonttools` `*` (PyPI, `archive/requirements.txt`)
- `gftools` `*` (PyPI, `archive/requirements.txt`)
- `ufo2ft` `*` (PyPI, `archive/requirements.txt`)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — calcom/sans-ui
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
