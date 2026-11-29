---
title: Architecture — medusajs/medusa-express-nextjs
description: Arc42 and Pipeline report for medusajs/medusa-express-nextjs
---

# Repository Architecture Analysis: medusajs/medusa-express-nextjs

## Metadata
- **SHA**: `7939a8d6b6e677f25ba592b86935d281c2ef1cc3`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.31
- **avg_cyclomatic_complexity**: 2.53
- **component_count**: 4
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 70.86
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 41
- **fitness_passed**: False
- **fitness_violation_count**: 2
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 2521
- **max_cognitive_complexity**: 26
- **max_cyclomatic_complexity**: 12
- **sloc**: 2323

# Architecture: medusajs/medusa-express-nextjs

## Context
- **Repository**: `medusajs/medusa-express-nextjs`
- **SHA**: `7939a8d6b6e677f25ba592b86935d281c2ef1cc3`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — medusajs/medusa-express-nextjs
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    medusa_express_nextjs["medusa-express-nextjs : MODULE"]:::atlasJob
    MedusaLogo["MedusaLogo : UI_COMPONENT"]:::atlasJob
    LogoText["LogoText : UI_COMPONENT"]:::atlasJob
    ProductProvider["ProductProvider : UI_COMPONENT"]:::atlasJob
```

## Component Details
- **medusa-express-nextjs** (`package.json`): MODULE
- **MedusaLogo** (`src/components/layout/logo.js`): UI_COMPONENT
- **LogoText** (`src/components/layout/logo.js`): UI_COMPONENT
- **ProductProvider** (`src/context/product-context.js`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (50.04/100)
- **Technical Debt Score**: 49.96
- **Estimated Remediation Effort**: 78.66h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.53, max_cc=12, duplication=70.86%, dead_code=0 |
| Dependency Health | `C` | 74.58 | 0.15 | dependencies=24, outdated=0, vulnerable=5, has_lockfile=False |
| Maintainability | `C` | 79.00 | 0.15 | avg_cognitive=2.31, max_cognitive=26, fitness_violations=2, oversized_files=0 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=49, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (70.86) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (26.0) exceeds policy threshold (25.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 24 | **Vulnerabilities**: 49 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2xp9-vwfh-vxw4`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g43-6gmg-66jw`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3p68-rc4w-qgx5`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3x4c-7xq6-9pq8`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4342-x723-ch2f`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-43fc-jf86-j433`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.15.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-54xq-cgqr-rpm3`** `sharp` `0.29.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5c9x-8gcm-mpgx`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-62hf-57xw-28j9`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6chq-wfr3-2hj9`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7gfc-8cq8-jh5f`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7q8q-rj6j-mhjq`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-898c-q2cr-xwhg`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8hfj-j24r-96c4`** `moment` `2.29.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9g9p-9gw9-jx7f`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c59h-r6p8-q9wc`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f82v-jwr5-mffw`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f88m-g3jw-g9cj`** `sharp` `0.29.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fmvm-x8mv-47mj`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fvcv-3m26-pcqx`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g5qg-72qw-gw5v`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g77x-44xx-532m`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-ggv3-7p47-pfv8`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-gp95-ppv5-3jc5`** `sharp` `0.29.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h64f-5h5j-jqjh`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-hfxv-24rg-xrqf`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-j5f8-grm9-p9fc`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jr5f-v2jv-69x6`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m7pr-hjqh-92cm`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mmx7-hfxf-jppx`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-p92q-9vqr-4j8v`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-p9j2-gv94-2wf4`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pc58-hwjq-p385`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pf86-5x62-jrwf`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pjwm-pj3p-43mv`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pmwg-cvhr-8vh7`** `axios` `0.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qpjv-v59x-3qc4`** `next` `12.0.7` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-rgj7-g3m4-5g8c`** `sharp` `0.29.3` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@babel/core` `7.15.8` (npm, `package.json`)
- `@emotion/react` `11.7.1` (npm, `package.json`)
- `@medusajs/medusa-js` `1.0.1-canary.3` (npm, `package.json`)
- `@storybook/addon-actions` `6.3.12` (npm, `package.json`)
- `@storybook/addon-essentials` `6.3.12` (npm, `package.json`)
- `@storybook/addon-links` `6.3.12` (npm, `package.json`)
- `@storybook/react` `6.3.12` (npm, `package.json`)
- `@stripe/react-stripe-js` `1.7.0` (npm, `package.json`)
- `@stripe/stripe-js` `1.22.0` (npm, `package.json`)
- `axios` `0.23.0` (npm, `package.json`)
- `babel-loader` `8.2.2` (npm, `package.json`)
- `deepmerge` `4.2.2` (npm, `package.json`)
- `formik` `2.2.9` (npm, `package.json`)
- `medusa-react` `0.1.2` (npm, `package.json`)
- `moment` `2.29.1` (npm, `package.json`)
- `next` `12.0.7` (npm, `package.json`)
- `prettier` `2.5.1` (npm, `package.json`)
- `react` `17.0.1` (npm, `package.json`)
- `react-dom` `17.0.1` (npm, `package.json`)
- `react-helmet` `6.1.0` (npm, `package.json`)
- `react-query` `3.34.7` (npm, `package.json`)
- `sharp` `0.29.3` (npm, `package.json`)
- `theme-ui` `0.11.3` (npm, `package.json`)
- `yup` `0.32.11` (npm, `package.json`)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — medusajs/medusa-express-nextjs
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
