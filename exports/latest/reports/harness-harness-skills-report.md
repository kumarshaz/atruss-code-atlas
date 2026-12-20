---
title: Architecture — harness/harness-skills
description: Arc42 and Pipeline report for harness/harness-skills
---

# Repository Architecture Analysis: harness/harness-skills

## Metadata
- **SHA**: `f773fb0a5ae6189ace95669bbba80bd6b68b0280`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.82
- **avg_cyclomatic_complexity**: 3.65
- **component_count**: 0
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 61.79
- **file_complexities**: 19 entry(ies)
- **files_analyzed**: 19
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 6064
- **max_cognitive_complexity**: 95
- **max_cyclomatic_complexity**: 56
- **sloc**: 4946
- **test_file_count**: 5

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (52.58/100)
- **Technical Debt Score**: 47.42
- **Estimated Remediation Effort**: 46.96h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 45.40 | 0.20 | avg_cc=3.65, max_cc=56, duplication=61.79%, dead_code=1 |
| Dependency Health | `A` | 90.00 | 0.15 | dependencies=0 (no manifests parsed) |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=3.82, max_cognitive=95, fitness_violations=3, oversized_files=4 |
| Pipeline Health | `A` | 93.00 | 0.15 | workflows=1, operational_antipatterns=3, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=0, secrets=3, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (61.79) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (95.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (56.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 0 | **Vulnerabilities**: 0 | **Secrets**: 3

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-001`** at `examples/connectors/cloud-connectors.yaml:15` (`accessKey: AKIA***REDACTED***`)
- **[CRITICAL] `ATRUSS-SEC-001`** at `examples/connectors/cloud-connectors.yaml:47` (`accessKey: AKIA***REDACTED***`)
- **[CRITICAL] `ATRUSS-SEC-001`** at `examples/connectors/registry-connectors.yaml:46` (`accessKey: AKIA***REDACTED***`)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — harness/harness-skills
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph Validate_Skills_0["Validate Skills"]
    direction TB
    0_skill_standards["skill-standards"]:::atlasJob
    0_plugin_install["plugin-install"]:::atlasJob
  end
```
