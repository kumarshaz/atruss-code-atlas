---
title: Architecture — chatwoot/chatwoot-react-native-widget
description: Arc42 and Pipeline report for chatwoot/chatwoot-react-native-widget
---

# Repository Architecture Analysis: chatwoot/chatwoot-react-native-widget

## Metadata
- **SHA**: `cd280c2642b6d054606df81d55062018f76091ae`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.08
- **avg_cyclomatic_complexity**: 2.33
- **component_count**: 2
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 91.61
- **file_complexities**: 17 entry(ies)
- **files_analyzed**: 17
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: React (Vite)
- **import_edges**: 83 entry(ies)
- **loc**: 884
- **max_cognitive_complexity**: 16
- **max_cyclomatic_complexity**: 10
- **sloc**: 823

# Architecture: chatwoot/chatwoot-react-native-widget

## Context
- **Repository**: `chatwoot/chatwoot-react-native-widget`
- **SHA**: `cd280c2642b6d054606df81d55062018f76091ae`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — chatwoot/chatwoot-react-native-widget
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    example["example : MODULE"]:::atlasJob
    _chatwoot_react_native_widget["@chatwoot/react-native-widget : MODULE"]:::atlasJob
```

## Component Details
- **example** (`Example/package.json`): MODULE
- **@chatwoot/react-native-widget** (`package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (55.77/100)
- **Technical Debt Score**: 44.23
- **Estimated Remediation Effort**: 213.88h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.33, max_cc=10, duplication=91.61%, dead_code=0 |
| Dependency Health | `A` | 97.80 | 0.15 | dependencies=1225, outdated=0, vulnerable=54, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=2.08, max_cognitive=16, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=183, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (91.61) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1225 | **Vulnerabilities**: 183 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2328-f5f3-gj25`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27p8-2357-5qqv`** `@xmldom/xmldom` `0.7.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27p8-2357-5qqv`** `@xmldom/xmldom` `0.8.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v35-w6hq-6mfw`** `@xmldom/xmldom` `0.7.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v35-w6hq-6mfw`** `@xmldom/xmldom` `0.8.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vgq-wchc-25w7`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.4.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.4.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `3.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `7.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `6.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4487-j8r4-4g2f`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4528-x5fx-h6hg`** `joi` `17.13.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4642-5mcj-2rqw`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-474x-hrwr-fgx4`** `fast-xml-parser` `4.5.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `2.5.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w3w-2rp5-g8jm`** `@xmldom/xmldom` `0.7.13` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w3w-2rp5-g8jm`** `@xmldom/xmldom` `0.8.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.25.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.20.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-525v-9gp9-w22h`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@babel/core` `7.20.0` (npm, `Example/package.json`)
- `@babel/core` `7.25.2` (npm, `Example/package-lock.json`)
- `@chatwoot/react-native-widget` `0.0.19` (npm, `Example/package-lock.json`)
- `@chatwoot/react-native-widget` `0.0.20` (npm, `Example/package.json`)
- `@react-native-async-storage/async-storage` `1.23.1` (npm, `Example/package-lock.json`)
- `@react-native-async-storage/async-storage` `1.23.1` (npm, `Example/package.json`)
- `@react-native-community/eslint-config` `2.0.0` (npm, `package.json`)
- `@react-native-community/eslint-plugin` `1.1.0` (npm, `package.json`)
- `eslint` `7.21.0` (npm, `package.json`)
- `eslint-plugin-prettier` `3.3.1` (npm, `package.json`)
- `expo` `51.0.28` (npm, `Example/package.json`)
- `expo` `51.0.32` (npm, `Example/package-lock.json`)
- `expo-status-bar` `1.12.1` (npm, `Example/package-lock.json`)
- `expo-status-bar` `1.12.1` (npm, `Example/package.json`)
- `husky` `5.1.3` (npm, `package.json`)
- `lint-staged` `10.5.4` (npm, `package.json`)
- `metro-react-native-babel-preset` `0.65.2` (npm, `package.json`)
- `prettier` `2.2.1` (npm, `package.json`)
- `react` `18.2.0` (npm, `Example/package-lock.json`)
- `react` `18.2.0` (npm, `Example/package.json`)
- `react-native` `0.74.5` (npm, `Example/package-lock.json`)
- `react-native` `0.74.5` (npm, `Example/package.json`)
- `react-native-modal` `13.0.1` (npm, `Example/package-lock.json`)
- `react-native-modal` `13.0.1` (npm, `Example/package.json`)
- `react-native-modal` `13.0.1` (npm, `package.json`)
- `react-native-webview` `13.8.6` (npm, `Example/package-lock.json`)
- `react-native-webview` `13.8.6` (npm, `Example/package.json`)
- `@ampproject/remapping` `2.3.0` (npm, `Example/package-lock.json`)
- `@babel/code-frame` `7.10.4` (npm, `Example/package-lock.json`)
- `@babel/code-frame` `7.10.4` (npm, `Example/package-lock.json`)
- ... (+1195 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — chatwoot/chatwoot-react-native-widget
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
