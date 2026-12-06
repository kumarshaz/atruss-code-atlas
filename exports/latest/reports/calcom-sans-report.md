---
title: Architecture — calcom/sans
description: Arc42 and Pipeline report for calcom/sans
---

# Repository Architecture Analysis: calcom/sans

## Metadata
- **SHA**: `5f316830c1292e726ed2d619621091bd174ea406`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 8.81
- **avg_cyclomatic_complexity**: 5.62
- **component_count**: 0
- **dead_code_count**: 3
- **dead_code_symbols**: 3 entry(ies)
- **duplication_pct**: 56.02
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 26
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 8676
- **max_cognitive_complexity**: 81
- **max_cyclomatic_complexity**: 55
- **sloc**: 6879

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (31.54/100)
- **Technical Debt Score**: 68.46
- **Estimated Remediation Effort**: 69.57h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 33.52 | 0.20 | avg_cc=5.62, max_cc=55, duplication=56.02%, dead_code=3 |
| Dependency Health | `D` | 60.00 | 0.15 | dependencies=8, outdated=0, vulnerable=4, has_lockfile=False |
| Maintainability | `F` | 25.57 | 0.15 | avg_cognitive=8.81, max_cognitive=81, fitness_violations=3, oversized_files=4 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=30, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (56.02) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (81.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (55.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 8 | **Vulnerabilities**: 30 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2fc2-6r4j-p65h`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2qfp-q593-8484`** `brotli` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5545-2q6w-2gh6`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5v8v-66v8-mwm7`** `brotli` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6673-4983-2vx5`** `fontTools` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6p56-wp2h-9hxr`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-768j-98cg-p3fv`** `fontTools` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9fq2-x9r6-wfmf`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9v8h-qqgm-4m35`** `brotli` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cw6w-4rcx-xphc`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f7c7-j99h-c22f`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fpfv-jqm9-f5jm`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-frgw-fgh6-9g52`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g7vv-2v7x-gj9p`** `tqdm` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-r7q7-xcjw-qx8q`** `tqdm` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2017-1`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2017-74`** `tqdm` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2018-33`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2018-34`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2019-108`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2020-29`** `brotli` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2021-854`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2021-855`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2021-856`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2021-857`** `numpy` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1388`** `fontTools` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1389`** `fontTools` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1976`** `tqdm` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-2401`** `brotli` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4322`** `brotli` `` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `brotli` `*` (PyPI, `requirements.txt`)
- `fontTools` `*` (PyPI, `requirements.txt`)
- `fontmake` `*` (PyPI, `requirements.txt`)
- `glyphsLib` `6.17.2` (PyPI, `requirements.txt`)
- `numpy` `*` (PyPI, `requirements.txt`)
- `skia-pathops` `*` (PyPI, `requirements.txt`)
- `tqdm` `*` (PyPI, `requirements.txt`)
- `uharfbuzz` `*` (PyPI, `requirements.txt`)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — calcom/sans
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
