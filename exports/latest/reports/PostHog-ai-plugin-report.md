---
title: Architecture — PostHog/ai-plugin
description: Arc42 and Pipeline report for PostHog/ai-plugin
---

# Repository Architecture Analysis: PostHog/ai-plugin

## Metadata
- **SHA**: `de8be0b2087a9c7cc5b17ffe5e8d72f021bf886c`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.71
- **avg_cyclomatic_complexity**: 2.95
- **component_count**: 0
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 63.87
- **file_complexities**: 20 entry(ies)
- **files_analyzed**: 20
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 4603
- **max_cognitive_complexity**: 57
- **max_cyclomatic_complexity**: 30
- **sloc**: 3726
- **test_file_count**: 12

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (71.80/100)
- **Technical Debt Score**: 28.20
- **Estimated Remediation Effort**: 30.32h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 52.50 | 0.20 | avg_cc=2.95, max_cc=30, duplication=63.87%, dead_code=0 |
| Dependency Health | `A` | 90.00 | 0.15 | dependencies=0 (no manifests parsed) |
| Maintainability | `F` | 52.00 | 0.15 | avg_cognitive=2.71, max_cognitive=57, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `A` | 90.00 | 0.15 | workflows=2, operational_antipatterns=4, parallel_branches=True |
| Security | `B` | 80.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (63.87) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (57.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (30.0) exceeds policy threshold (20.0).


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — PostHog/ai-plugin
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["PostHog/ai-plugin"]):::atlasRoot
  subgraph Sync_plugin_files_0["Sync plugin files"]
    direction TB
    0_sync["sync"]:::atlasJob
  end
  pipeline_root --> 0_sync
  subgraph Tests_1["Tests"]
    direction TB
    1_tests["tests"]:::atlasJob
    1_tests_macos["tests-macos"]:::atlasJob
    1_claude_code["claude-code"]:::atlasJob
    1_antigravity["antigravity"]:::atlasJob
    wf_entry_1(["Trigger: Tests"]):::atlasWorkflow
    wf_entry_1 --> 1_tests
    wf_entry_1 --> 1_tests_macos
    wf_entry_1 --> 1_claude_code
    wf_entry_1 --> 1_antigravity
  end
  pipeline_root --> wf_entry_1
```
