---
title: Architecture — zulip/zulip-archive
description: Arc42 and Pipeline report for zulip/zulip-archive
---

# Repository Architecture Analysis: zulip/zulip-archive

## Metadata
- **SHA**: `7546f0c850ea07bed6e18be18fb4a8ca6ac603df`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.54
- **avg_cyclomatic_complexity**: 2.07
- **component_count**: 0
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 47.02
- **file_complexities**: 14 entry(ies)
- **files_analyzed**: 14
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Unknown
- **import_edges**: 72 entry(ies)
- **loc**: 1607
- **max_cognitive_complexity**: 17
- **max_cyclomatic_complexity**: 13
- **sloc**: 1196
- **test_file_count**: 1

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (70.25/100)
- **Technical Debt Score**: 29.75
- **Estimated Remediation Effort**: 28.84h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.07, max_cc=13, duplication=47.02%, dead_code=0 |
| Dependency Health | `D` | 68.33 | 0.15 | dependencies=3, outdated=0, vulnerable=1, has_lockfile=False |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=1.54, max_cognitive=17, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `B` | 88.00 | 0.15 | workflows=2, operational_antipatterns=3, parallel_branches=False |
| Security | `F` | 36.00 | 0.20 | vulnerabilities=4, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (47.02) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 3 | **Vulnerabilities**: 4 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-6757-jp84-gxfx`** `pyyaml` `5.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8q59-q68h-6hv4`** `pyyaml` `5.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2020-96`** `pyyaml` `5.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2021-142`** `pyyaml` `5.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `pyyaml` `5.2` (PyPI, `requirements.txt`)
- `xml-sitemap-writer` `0.6.0` (PyPI, `requirements.txt`)
- `zulip` `0.8.2` (PyPI, `requirements.txt`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_56a7ecdc_a03d_4d5a_96cf_8038e860dc79["56a7ecdc-a03d-4d5a-96cf-8038e860dc79"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_lint_yml_black["lint.yml#black"]:::atlasJob
        job_test_yml_test["test.yml#test"]:::atlasJob
    end
    mod_56a7ecdc_a03d_4d5a_96cf_8038e860dc79 -->|BUILT_BY| job_lint_yml_black
    mod_56a7ecdc_a03d_4d5a_96cf_8038e860dc79 -->|BUILT_BY| job_test_yml_test
    mod_56a7ecdc_a03d_4d5a_96cf_8038e860dc79 -->|PACKAGED_BY| art_Dockerfile
```

- `56a7ecdc-a03d-4d5a-96cf-8038e860dc79` (code_module) --[BUILT_BY]--> `lint.yml#black` (ci_job)
- `56a7ecdc-a03d-4d5a-96cf-8038e860dc79` (code_module) --[BUILT_BY]--> `test.yml#test` (ci_job)
- `56a7ecdc-a03d-4d5a-96cf-8038e860dc79` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — zulip/zulip-archive
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["zulip/zulip-archive"]):::atlasRoot
  subgraph Linting_0["Linting"]
    direction TB
    0_black["black"]:::atlasJob
  end
  pipeline_root --> 0_black
  subgraph build_1["build"]
    direction TB
    1_test["test"]:::atlasJob
  end
  pipeline_root --> 1_test
```
