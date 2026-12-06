---
title: Architecture — grafana/grafana-ansible-collection
description: Arc42 and Pipeline report for grafana/grafana-ansible-collection
---

# Repository Architecture Analysis: grafana/grafana-ansible-collection

## Metadata
- **SHA**: `e312340e870ad9384e6bc2d89022afcafd9a2fdd`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.16
- **avg_cyclomatic_complexity**: 3.55
- **component_count**: 0
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 88.1
- **file_complexities**: 16 entry(ies)
- **files_analyzed**: 16
- **fitness_passed**: False
- **fitness_violation_count**: 2
- **framework**: Unknown
- **import_edges**: 51 entry(ies)
- **loc**: 2909
- **max_cognitive_complexity**: 41
- **max_cyclomatic_complexity**: 16
- **sloc**: 2465
- **test_file_count**: 19

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (48.87/100)
- **Technical Debt Score**: 51.13
- **Estimated Remediation Effort**: 64.40h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 71.30 | 0.20 | avg_cc=3.55, max_cc=16, duplication=88.10%, dead_code=0 |
| Dependency Health | `C` | 78.75 | 0.15 | dependencies=16, outdated=0, vulnerable=2, has_lockfile=False |
| Maintainability | `F` | 58.00 | 0.15 | avg_cognitive=4.16, max_cognitive=41, fitness_violations=2, oversized_files=1 |
| Pipeline Health | `F` | 24.00 | 0.15 | workflows=8, operational_antipatterns=17, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=17, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (88.1) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (41.0) exceeds policy threshold (25.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 16 | **Vulnerabilities**: 17 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22qq-2fwx-7p67`** `pylint` `2.16.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-652x-xj99-gmcc`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9hjg-9r4m-mvj7`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9wx4-h78v-vm56`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cfj3-7x9c-4p3h`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-gc5v-m9x4-r6x2`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-j8r2-6x86-q33q`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pg2w-x9wp-vw92`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-x84v-xcm2-53pg`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2014-13`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2014-14`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2015-17`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2018-28`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2023-74`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1872`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-1873`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `PYSEC-2026-2275`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `ansible` `15.0.0` (PyPI, `roles/opentelemetry_collector/molecule/requirements.txt`)
- `ansible-core` `2.22.0` (PyPI, `roles/opentelemetry_collector/molecule/requirements.txt`)
- `ansible-lint` `6.13.1` (PyPI, `requirements.txt`)
- `docker` `7.2.0` (PyPI, `roles/opentelemetry_collector/molecule/requirements.txt`)
- `molecule` `26.11.0` (PyPI, `roles/opentelemetry_collector/molecule/requirements.txt`)
- `molecule-plugins` `26.11.0` (PyPI, `roles/opentelemetry_collector/molecule/requirements.txt`)
- `pylint` `2.16.2` (PyPI, `requirements.txt`)
- `pytest-testinfra` `10.2.2` (PyPI, `roles/opentelemetry_collector/molecule/requirements.txt`)
- `requests` `*` (PyPI, `tests/integration/requirements.txt`)
- `yamllint` `1.35.1` (PyPI, `requirements.txt`)
- `editorconfig-checker` `5.0.1` (npm, `package.json`)
- `markdownlint-cli2` `0.6.0` (npm, `package.json`)
- `textlint` `12.5.1` (npm, `package.json`)
- `textlint-rule-common-misspellings` `1.0.1` (npm, `package.json`)
- `textlint-rule-no-todo` `2.0.1` (npm, `package.json`)
- `textlint-rule-terminology` `3.0.4` (npm, `package.json`)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — grafana/grafana-ansible-collection
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["grafana/grafana-ansible-collection (8 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (5 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_0_Alloy_Molecule["Alloy Molecule (1 jobs)"]
      direction TB
      wf_0_Alloy_Molecule(["Trigger: Alloy Molecule"]):::atlasWorkflow
      job_0_molecule["molecule"]:::atlasJob
      wf_0_Alloy_Molecule --> job_0_molecule
    end
    pipeline_root --> wf_0_Alloy_Molecule
    subgraph sg_wf_2_Lint["Lint (1 jobs)"]
      direction TB
      wf_2_Lint(["Trigger: Lint"]):::atlasWorkflow
      job_2_lint["lint"]:::atlasJob
      wf_2_Lint --> job_2_lint
    end
    pipeline_root --> wf_2_Lint
    subgraph sg_wf_3_Loki_Molecule["Loki Molecule (1 jobs)"]
      direction TB
      wf_3_Loki_Molecule(["Trigger: Loki Molecule"]):::atlasWorkflow
      job_3_molecule["molecule"]:::atlasJob
      wf_3_Loki_Molecule --> job_3_molecule
    end
    pipeline_root --> wf_3_Loki_Molecule
    subgraph sg_wf_4_Mimir_Molecule["Mimir Molecule (1 jobs)"]
      direction TB
      wf_4_Mimir_Molecule(["Trigger: Mimir Molecule"]):::atlasWorkflow
      job_4_molecule["molecule"]:::atlasJob
      wf_4_Mimir_Molecule --> job_4_molecule
    end
    pipeline_root --> wf_4_Mimir_Molecule
    subgraph sg_wf_6_OpenTelemetry_Collector_Molecule["OpenTelemetry Collector Molecule (1 jobs)"]
      direction TB
      wf_6_OpenTelemetry_Collector_Molecule(["Trigger: OpenTelemetry Collector Molecule"]):::atlasWorkflow
      job_6_molecule["molecule"]:::atlasJob
      wf_6_OpenTelemetry_Collector_Molecule --> job_6_molecule
    end
    pipeline_root --> wf_6_OpenTelemetry_Collector_Molecule
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_1_Full_Integration_Test["Full Integration Test (1 jobs)"]
      direction TB
      wf_1_Full_Integration_Test(["Trigger: Full Integration Test"]):::atlasWorkflow
      job_1_integration["integration"]:::atlasJob
      wf_1_Full_Integration_Test --> job_1_integration
    end
    pipeline_root --> wf_1_Full_Integration_Test
    subgraph sg_wf_5_Modules_Test["Modules Test (2 jobs)"]
      direction TB
      wf_5_Modules_Test(["Trigger: Modules Test"]):::atlasWorkflow
      job_5_sanity["sanity"]:::atlasJob
      job_5_integration["integration"]:::atlasJob
      wf_5_Modules_Test --> job_5_sanity
      wf_5_Modules_Test --> job_5_integration
    end
    pipeline_root --> wf_5_Modules_Test
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (1 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_7_GitHub_Release["GitHub Release (4 jobs)"]
      direction TB
      wf_7_GitHub_Release(["Trigger: GitHub Release"]):::atlasWorkflow
      job_7_sanity["sanity"]:::atlasJob
      job_7_integration["integration"]:::atlasJob
      job_7_publish["publish"]:::atlasJob
      wf_7_GitHub_Release --> job_7_sanity
      wf_7_GitHub_Release --> job_7_integration
      job_7_sanity --> job_7_publish
      job_7_integration --> job_7_publish
    end
    pipeline_root --> wf_7_GitHub_Release
  end
```
