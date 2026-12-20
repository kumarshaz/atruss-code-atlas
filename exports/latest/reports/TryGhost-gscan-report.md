---
title: Architecture — TryGhost/gscan
description: Arc42 and Pipeline report for TryGhost/gscan
---

# Repository Architecture Analysis: TryGhost/gscan

## Metadata
- **SHA**: `54ee4c928aa15de92c1db019bbf5227964b24eea`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.69
- **avg_cyclomatic_complexity**: 3.5
- **component_count**: 38
- **dead_code_count**: 3
- **dead_code_symbols**: 3 entry(ies)
- **duplication_pct**: 90.85
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 110
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 18925
- **max_cognitive_complexity**: 36
- **max_cyclomatic_complexity**: 27
- **sloc**: 14623
- **test_file_count**: 648

# Architecture: TryGhost/gscan

## Context
- **Repository**: `TryGhost/gscan`
- **SHA**: `54ee4c928aa15de92c1db019bbf5227964b24eea`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — TryGhost/gscan
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["TryGhost/gscan (38 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (37)"]
      direction TB
      dir_0_packages["packages (37)"]:::atlasCategory
      sub_0_0_gscan_test["gscan/test (36)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_gscan_test
      sub_0_1_gscan["gscan (1)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_gscan
    end
    repo_root --> dir_0_packages
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
```

## Component Details
- **gscan-root** (`package.json`): MODULE
- **gscan** (`packages/gscan/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/bad-config/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/bad-config-2/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/deprecated-engines-ghost-api-v01/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/deprecated-engines-ghost-api-v2/package.json`): MODULE
- **ATheme_test** (`packages/gscan/test/fixtures/themes/010-packagejson/fields-are-invalid/package.json`): MODULE
- **fields-are-missing** (`packages/gscan/test/fixtures/themes/010-packagejson/fields-are-missing/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/fields-are-valid/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/fields-are-valid-v3/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/ghost-api-use/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/invalid-custom-theme/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/no-config/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/010-packagejson/valid-custom-theme/package.json`): MODULE
- **theme** (`packages/gscan/test/fixtures/themes/020-structure/recommendation/package.json`): MODULE
- **valid-card-assets** (`packages/gscan/test/fixtures/themes/050-koenig-css-classes/valid-card-assets/package.json`): MODULE
- **valid-card-assets-exclude** (`packages/gscan/test/fixtures/themes/050-koenig-css-classes/valid-card-assets-exclude/package.json`): MODULE
- **valid-card-assets-exclude-callout** (`packages/gscan/test/fixtures/themes/050-koenig-css-classes/valid-card-assets-exclude-callout/package.json`): MODULE
- **valid-card-assets-include** (`packages/gscan/test/fixtures/themes/050-koenig-css-classes/valid-card-assets-include/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/080-helper-usage/v4/invalid/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/080-helper-usage/v4/invalid-folder/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/080-helper-usage/v4/invalid_all/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/080-helper-usage/v4/mixed/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/080-helper-usage/v4/valid/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/080-helper-usage/v5/invalid-no-empty-translations/package.json`): MODULE
- **my-theme** (`packages/gscan/test/fixtures/themes/080-helper-usage/v5/valid/package.json`): MODULE
- **custom-settings-filter-attribute** (`packages/gscan/test/fixtures/themes/100-custom-template-settings-usage/filter-attribute/package.json`): MODULE
- **custom-settings-filter-attribute-uppercase** (`packages/gscan/test/fixtures/themes/100-custom-template-settings-usage/filter-attribute-uppercase/package.json`): MODULE
- **no-custom-settings** (`packages/gscan/test/fixtures/themes/100-custom-template-settings-usage/no-custom-settings/package.json`): MODULE
- **custom-settings-partial** (`packages/gscan/test/fixtures/themes/100-custom-template-settings-usage/partial/package.json`): MODULE
- **custom-settings-unused** (`packages/gscan/test/fixtures/themes/100-custom-template-settings-usage/unused/package.json`): MODULE
- **custom-settings-valid** (`packages/gscan/test/fixtures/themes/100-custom-template-settings-usage/valid/package.json`): MODULE
- **custom-settings-with-partials** (`packages/gscan/test/fixtures/themes/100-custom-template-settings-usage/with-partials/package.json`): MODULE
- **theme-with-custom-settings** (`packages/gscan/test/fixtures/themes/theme-with-custom-settings/package.json`): MODULE
- **anothertheme** (`packages/gscan/test/fixtures/themes/zip-content/bad-example-folder/package.json`): MODULE
- **ATheme** (`packages/gscan/test/fixtures/themes/zip-content/example/package.json`): MODULE
- **anothertheme** (`packages/gscan/test/fixtures/themes/zip-content/multi-example/theme/theme-name/package.json`): MODULE
- **anothertheme** (`packages/gscan/test/fixtures/themes/zip-content/nested-example/bad-example-folder/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (68.03/100)
- **Technical Debt Score**: 31.97
- **Estimated Remediation Effort**: 38.41h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 49.00 | 0.20 | avg_cc=3.50, max_cc=27, duplication=90.85%, dead_code=3 |
| Dependency Health | `B` | 82.22 | 0.15 | dependencies=18, outdated=0, vulnerable=1, has_lockfile=False |
| Maintainability | `F` | 58.00 | 0.15 | avg_cognitive=3.69, max_cognitive=36, fitness_violations=3, oversized_files=0 |
| Pipeline Health | `B` | 82.00 | 0.15 | workflows=3, operational_antipatterns=5, parallel_branches=False |
| Security | `C` | 72.00 | 0.20 | vulnerabilities=4, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (90.85) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (36.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (27.0) exceeds policy threshold (20.0).

### Workspace Packages
- **gscan** (`packages/gscan`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 18 | **Vulnerabilities**: 4 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-9965-vmph-33xx`** `validator` `13.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qgmg-gppg-76g5`** `validator` `13.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-vghf-hv5q-vc2g`** `validator` `13.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-xx4c-jj58-r7x6`** `validator` `13.0.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@eslint/compat` `2.1.1` (npm, `package.json`)
- `@eslint/eslintrc` `3.3.7` (npm, `package.json`)
- `@eslint/js` `10.0.1` (npm, `package.json`)
- `@tryghost/debug` `2.3.19` (npm, `packages/gscan/package.json`)
- `@tryghost/errors` `3.4.5` (npm, `packages/gscan/package.json`)
- `@tryghost/nql` `0.14.0` (npm, `packages/gscan/package.json`)
- `@tryghost/pretty-cli` `3.4.1` (npm, `packages/gscan/package.json`)
- `@tryghost/pro-ship` `2.0.0` (npm, `packages/gscan/package.json`)
- `@tryghost/zip` `4.0.0` (npm, `packages/gscan/package.json`)
- `@vitest/coverage-v8` `5.1.2` (npm, `package.json`)
- `chalk` `6.0.1` (npm, `packages/gscan/package.json`)
- `eslint` `10.17.0` (npm, `package.json`)
- `eslint-plugin-ghost` `4.0.1` (npm, `package.json`)
- `handlebars` `4.7.10` (npm, `packages/gscan/package.json`)
- `lodash` `4.18.1` (npm, `packages/gscan/package.json`)
- `semver` `7.8.6` (npm, `packages/gscan/package.json`)
- `validator` `13.0.0` (npm, `packages/gscan/package.json`)
- `vitest` `5.1.2` (npm, `package.json`)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_packages_gscan["packages/gscan"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_check_links_yml_build["check-links.yml#build"]:::atlasJob
        job_publish_yml_publish["publish.yml#publish"]:::atlasJob
    end
    mod_packages_gscan -->|BUILT_BY| job_check_links_yml_build
    mod_packages_gscan -->|DEPLOYED_BY| job_publish_yml_publish
```

- `packages/gscan` (code_module) --[BUILT_BY]--> `check-links.yml#build` (ci_job)
- `packages/gscan` (code_module) --[DEPLOYED_BY]--> `publish.yml#publish` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — TryGhost/gscan
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["TryGhost/gscan"]):::atlasRoot
  subgraph Check_Links_0["Check Links"]
    direction TB
    0_build["build"]:::atlasJob
  end
  pipeline_root --> 0_build
  subgraph CI_1["CI"]
    direction TB
    1_test["test"]:::atlasJob
    1_required_checks_pass["required-checks-pass"]:::atlasJob
    1_test --> 1_required_checks_pass
  end
  pipeline_root --> 1_test
  subgraph Publish_2["Publish"]
    direction TB
    2_test["test"]:::atlasJob
    2_publish["publish"]:::atlasJob
    2_test --> 2_publish
  end
  pipeline_root --> 2_test
```
