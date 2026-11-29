---
title: Architecture — supabase/pg_net
description: Arc42 and Pipeline report for supabase/pg_net
---

# Repository Architecture Analysis: supabase/pg_net

## Metadata
- **SHA**: `3c1a963dce18b2962e336a6d4a72a08918561a4b`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.25
- **avg_cyclomatic_complexity**: 1.22
- **component_count**: 0
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 83.2
- **file_complexities**: 20 entry(ies)
- **files_analyzed**: 20
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 3303
- **max_cognitive_complexity**: 4
- **max_cyclomatic_complexity**: 4
- **sloc**: 2478
- **test_file_count**: 24

## 6-Dimension Repository Scorecard

- **Overall Grade**: `B` (86.30/100)
- **Technical Debt Score**: 13.70
- **Estimated Remediation Effort**: 25.07h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=1.22, max_cc=4, duplication=83.20%, dead_code=0 |
| Dependency Health | `A` | 90.00 | 0.15 | dependencies=0 (no manifests parsed) |
| Maintainability | `B` | 89.00 | 0.15 | avg_cognitive=0.25, max_cognitive=4, fitness_violations=1, oversized_files=1 |
| Pipeline Health | `A` | 93.00 | 0.15 | workflows=1, operational_antipatterns=4, parallel_branches=True |
| Security | `A` | 100.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (83.2) exceeds policy threshold (15.0).


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — supabase/pg_net
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph CI_0["CI"]
    direction TB
    0_common_extension_workflows["common-extension-workflows"]:::atlasJob
    0_loadtest["loadtest"]:::atlasJob
    0_coverage["coverage"]:::atlasJob
    0_validate_sql_snapshot["validate-sql-snapshot"]:::atlasJob
    0_style["style"]:::atlasJob
    wf_entry_0(["Trigger: CI"]):::atlasWorkflow
    wf_entry_0 --> 0_common_extension_workflows
    wf_entry_0 --> 0_loadtest
    wf_entry_0 --> 0_coverage
    wf_entry_0 --> 0_validate_sql_snapshot
    wf_entry_0 --> 0_style
  end
```
