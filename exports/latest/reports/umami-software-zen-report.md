---
title: Architecture — umami-software/zen
description: Arc42 and Pipeline report for umami-software/zen
---

# Repository Architecture Analysis: umami-software/zen

## Metadata
- **SHA**: `a09956f0d5e36129a0b7700fd0c89c8fe58fcfe3`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.65
- **avg_cyclomatic_complexity**: 3.03
- **component_count**: 161
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 73.45
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 197
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 24102
- **max_cognitive_complexity**: 90
- **max_cyclomatic_complexity**: 62
- **sloc**: 21488
- **test_file_count**: 6

# Architecture: umami-software/zen

## Context
- **Repository**: `umami-software/zen`
- **SHA**: `a09956f0d5e36129a0b7700fd0c89c8fe58fcfe3`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — umami-software/zen
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["umami-software/zen (161 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (96)"]
      direction TB
      dir_0_packages["packages (96)"]:::atlasCategory
      sub_0_0_react_zen_src["react-zen/src (67)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_react_zen_src
      sub_0_1_react_zen_codemods["react-zen/codemods (28)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_react_zen_codemods
      sub_0_2_react_zen["react-zen (1)"]:::atlasWorkflow
      dir_0_packages --> sub_0_2_react_zen
    end
    repo_root --> dir_0_packages
    subgraph sg_dir_1_apps["apps (64)"]
      direction TB
      dir_1_apps["apps (64)"]:::atlasCategory
      sub_1_0_docs_app["docs/app (61)"]:::atlasWorkflow
      dir_1_apps --> sub_1_0_docs_app
      sub_1_1_docs_content["docs/content (2)"]:::atlasWorkflow
      dir_1_apps --> sub_1_1_docs_content
      sub_1_2_docs["docs (1)"]:::atlasWorkflow
      dir_1_apps --> sub_1_2_docs
    end
    repo_root --> dir_1_apps
    dir_2__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_2__root_
    sub_0_0_react_zen_src -.->|"4 deps"| sub_1_0_docs_app
    sub_0_1_react_zen_codemods -.->|"2 deps"| sub_0_0_react_zen_src
    sub_1_1_docs_content -.->|"2 deps"| sub_1_0_docs_app
```

## Component Details

Showing top 60 representative components out of 161 across 3 module group(s):

- **Module `packages`** (96 components — UI_COMPONENT: 95, MODULE: 1)
- **Module `apps`** (64 components — UI_COMPONENT: 63, MODULE: 1)
- **Module `(root)`** (1 components — MODULE: 1)

- **Dots** (`packages/react-zen/src/components/Dots.tsx`): UI_COMPONENT (deps: Box, ExampleBox, Row)
- **Container** (`packages/react-zen/src/components/Container.tsx`): UI_COMPONENT (deps: Box, ExampleBox)
- **Flexbox** (`packages/react-zen/src/components/Flexbox.tsx`): UI_COMPONENT (deps: Box, ExampleBox)
- **Grid** (`packages/react-zen/src/components/Grid.tsx`): UI_COMPONENT (deps: Box, ExampleBox)
- **Blockquote** (`packages/react-zen/src/components/Blockquote.tsx`): UI_COMPONENT (deps: Text)
- **Code** (`packages/react-zen/src/components/Code.tsx`): UI_COMPONENT (deps: Text)
- **Column** (`packages/react-zen/src/components/Column.tsx`): UI_COMPONENT (deps: Flexbox)
- **Example** (`apps/docs/app/examples/Example.tsx`): UI_COMPONENT (deps: ExampleCode)
- **Heading** (`packages/react-zen/src/components/Heading.tsx`): UI_COMPONENT (deps: Text)
- **HomePage** (`apps/docs/content/pages/home.tsx`): UI_COMPONENT (deps: BrushStrokeBackground)
- **Layout** (`packages/react-zen/codemods/__fixtures__/layout-colors.input.tsx`): UI_COMPONENT (deps: Text)
- **Layout** (`packages/react-zen/codemods/__fixtures__/layout-colors.output.tsx`): UI_COMPONENT (deps: Text)
- **PlaygroundPage** (`apps/docs/content/pages/playground.tsx`): UI_COMPONENT (deps: PaletteSwitcher)
- **Row** (`packages/react-zen/src/components/Row.tsx`): UI_COMPONENT (deps: Flexbox)
- **@umami/react-zen** (`packages/react-zen/package.json`): MODULE
- **AccentColorsExample** (`apps/docs/app/examples/AccentColorsExample.tsx`): UI_COMPONENT
- **ActionSelect** (`packages/react-zen/codemods/__fixtures__/structural.input.tsx`): UI_COMPONENT
- **ActionSelect** (`packages/react-zen/codemods/__fixtures__/structural.output.tsx`): UI_COMPONENT
- **AlertDialogExample** (`apps/docs/app/examples/AlertDialogExample.tsx`): UI_COMPONENT
- **Autocomplete** (`packages/react-zen/src/components/Autocomplete.tsx`): UI_COMPONENT
- **Box** (`packages/react-zen/src/components/Box.tsx`): UI_COMPONENT
- **BreakpointExample** (`apps/docs/app/examples/BreakpointExample.tsx`): UI_COMPONENT
- **BrushStrokeBackground** (`apps/docs/app/components/BrushStrokeBackground.tsx`): UI_COMPONENT
- **Buttons** (`packages/react-zen/codemods/__fixtures__/button.input.tsx`): UI_COMPONENT
- **Buttons** (`packages/react-zen/codemods/__fixtures__/button.output.tsx`): UI_COMPONENT
- **CalendarExample** (`apps/docs/app/examples/CalendarExample.tsx`): UI_COMPONENT
- **CarouselApiExample** (`apps/docs/app/examples/CarouselExample.tsx`): UI_COMPONENT
- **CarouselSizesExample** (`apps/docs/app/examples/CarouselExample.tsx`): UI_COMPONENT
- **ChartAreaExample** (`apps/docs/app/examples/ChartExample.tsx`): UI_COMPONENT
- **ChartBarExample** (`apps/docs/app/examples/ChartExample.tsx`): UI_COMPONENT
- **ChartLineExample** (`apps/docs/app/examples/ChartExample.tsx`): UI_COMPONENT
- **CheckboxGroup** (`packages/react-zen/src/components/CheckboxGroup.tsx`): UI_COMPONENT
- **CheckboxGroupExample** (`apps/docs/app/examples/CheckboxGroupExample.tsx`): UI_COMPONENT
- **CodeBlockDiffExample** (`apps/docs/app/examples/CodeBlockExample.tsx`): UI_COMPONENT
- **CodeBlockExample** (`apps/docs/app/examples/CodeBlockExample.tsx`): UI_COMPONENT
- **CodeBlockFloatingActionsExample** (`apps/docs/app/examples/CodeBlockExample.tsx`): UI_COMPONENT
- **CodeBlockLineNumbersExample** (`apps/docs/app/examples/CodeBlockExample.tsx`): UI_COMPONENT
- **ColorSwatchesExample** (`apps/docs/app/examples/ColorSwatchesExample.tsx`): UI_COMPONENT
- **ComboBoxEmptyExample** (`apps/docs/app/examples/ComboBoxEmptyExample.tsx`): UI_COMPONENT
- **ComboboxMultipleExample** (`apps/docs/app/examples/ComboboxExample.tsx`): UI_COMPONENT
- **CommandDialogExample** (`apps/docs/app/examples/CommandExample.tsx`): UI_COMPONENT
- **CommandExample** (`apps/docs/app/examples/CommandExample.tsx`): UI_COMPONENT
- **ConfirmationDialog** (`packages/react-zen/src/components/ConfirmationDialog.tsx`): UI_COMPONENT
- **ConfirmationDialogExample** (`apps/docs/app/examples/ConfirmationDialogExample.tsx`): UI_COMPONENT
- **ControlledTabs** (`packages/react-zen/codemods/__fixtures__/tabs.input.tsx`): UI_COMPONENT
- **ControlledTabs** (`packages/react-zen/codemods/__fixtures__/tabs.output.tsx`): UI_COMPONENT
- **Controls** (`packages/react-zen/codemods/__fixtures__/form-controls.input.tsx`): UI_COMPONENT
- **Controls** (`packages/react-zen/codemods/__fixtures__/form-controls.output.tsx`): UI_COMPONENT
- **CopyButton** (`packages/react-zen/src/components/CopyButton.tsx`): UI_COMPONENT
- **DataCard** (`packages/react-zen/src/components/DataCard.tsx`): UI_COMPONENT
- **DataColumn** (`packages/react-zen/src/components/DataTable.tsx`): UI_COMPONENT
- **DataTable** (`packages/react-zen/src/components/DataTable.tsx`): UI_COMPONENT
- **DataTableCardLayout** (`packages/react-zen/src/components/data-table/DataTableLayouts.tsx`): UI_COMPONENT
- **DataTableCustomCardExample** (`apps/docs/app/examples/DataTableExample.tsx`): UI_COMPONENT
- **DataTableFilterExample** (`apps/docs/app/examples/DataTableExample.tsx`): UI_COMPONENT
- **DataTablePaginationExample** (`apps/docs/app/examples/DataTableExample.tsx`): UI_COMPONENT
- **DataTableSortingExample** (`apps/docs/app/examples/DataTableExample.tsx`): UI_COMPONENT
- **DataTableTableLayout** (`packages/react-zen/src/components/data-table/DataTableLayouts.tsx`): UI_COMPONENT
- **DatePicker** (`packages/react-zen/src/components/DatePicker.tsx`): UI_COMPONENT
- **DatePickerExample** (`apps/docs/app/examples/DatePickerExample.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (46.79/100)
- **Technical Debt Score**: 53.21
- **Estimated Remediation Effort**: 91.99h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 49.88 | 0.20 | avg_cc=3.03, max_cc=62, duplication=73.45%, dead_code=0 |
| Dependency Health | `A` | 98.44 | 0.15 | dependencies=897, outdated=0, vulnerable=28, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=2.65, max_cognitive=90, fitness_violations=3, oversized_files=5 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=52, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (73.45) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (90.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (62.0) exceeds policy threshold (20.0).

### Workspace Packages
- **react-zen-docs** (`apps/docs`, react_ts_js, pnpm) -> internal deps: `@umami/react-zen`
- **@umami/react-zen** (`packages/react-zen`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 897 | **Vulnerabilities**: 52 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-238p-pmpm-9mq7`** `katex` `0.16.47` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3924-r96c-gp9w`** `minimatch` `11.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3qcw-2rhx-2726`** `turbo` `2.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3qcw-2rhx-2726`** `turbo` `2.8.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `1.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4qx8-w7c3-pj3p`** `toml` `3.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67xj-gfww-g738`** `postcss-selector-parser` `7.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.28.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-82x6-q7mm-w9cf`** `toml` `3.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9j65-hcg3-gc64`** `toml` `3.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9qmh-m7c6-f92p`** `toml` `3.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2c7-rcm5-vvqj`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c83g-rgw3-j3cx`** `browserslist` `4.28.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f23m-r3pf-42rh`** `lodash-es` `4.17.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ghv9-86vm-4v8m`** `cross-spawn` `6.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h895-cgqg-jf52`** `toml` `3.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hcf7-66rw-9f5r`** `turbo` `2.4.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hcf7-66rw-9f5r`** `turbo` `2.8.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m6qr-m48x-3xhh`** `cross-spawn` `6.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh99-v99m-4gvg`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mw96-cpmx-2vgc`** `rollup` `4.57.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q2hr-2g5m-vwhr`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qhr7-859c-m2p7`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx2v-qp2m-jg93`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx2v-qp2m-jg93`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@base-ui/react` `1.10.0` (npm, `pnpm-lock.yaml`)
- `@base-ui/react` `1.8.0` (npm, `packages/react-zen/package.json`)
- `@base-ui/react` `1.8.0` (npm, `pnpm-lock.yaml`)
- `@biomejs/biome` `2.3.14` (npm, `pnpm-lock.yaml`)
- `@biomejs/biome` `2.3.7` (npm, `package.json`)
- `@biomejs/biome` `2.3.7` (npm, `packages/react-zen/package.json`)
- `@hyrious/esbuild-plugin-commonjs` `0.2.6` (npm, `packages/react-zen/package.json`)
- `@hyrious/esbuild-plugin-commonjs` `0.2.6` (npm, `pnpm-lock.yaml`)
- `@react-spring/web` `9.7.5` (npm, `packages/react-zen/package.json`)
- `@react-spring/web` `9.7.5` (npm, `pnpm-lock.yaml`)
- `@tailwindcss/cli` `4.1.18` (npm, `packages/react-zen/package.json`)
- `@tailwindcss/cli` `4.1.18` (npm, `pnpm-lock.yaml`)
- `@tailwindcss/postcss` `4.1.18` (npm, `packages/react-zen/package.json`)
- `@tailwindcss/postcss` `4.1.18` (npm, `pnpm-lock.yaml`)
- `@tanstack/react-table` `9.3.1` (npm, `packages/react-zen/package.json`)
- `@tanstack/react-table` `9.3.1` (npm, `pnpm-lock.yaml`)
- `@types/node` `22.19.1` (npm, `packages/react-zen/package.json`)
- `@types/node` `22.19.8` (npm, `pnpm-lock.yaml`)
- `@types/react` `19.2.11` (npm, `pnpm-lock.yaml`)
- `@types/react` `19.2.7` (npm, `packages/react-zen/package.json`)
- `@types/react-dom` `19.2.3` (npm, `packages/react-zen/package.json`)
- `@types/react-dom` `19.2.3` (npm, `pnpm-lock.yaml`)
- `@umami/esbuild-plugin-css-modules` `0.4.0` (npm, `packages/react-zen/package.json`)
- `@umami/esbuild-plugin-css-modules` `0.4.0` (npm, `pnpm-lock.yaml`)
- `@umami/react-zen` `*` (npm, `apps/docs/package.json`)
- `@umami/shiso` `1.21.0` (npm, `apps/docs/package.json`)
- `@umami/shiso` `1.21.0` (npm, `pnpm-lock.yaml`)
- `autoprefixer` `10.4.23` (npm, `packages/react-zen/package.json`)
- `autoprefixer` `10.4.24` (npm, `pnpm-lock.yaml`)
- `class-variance-authority` `0.7.1` (npm, `packages/react-zen/package.json`)
- ... (+867 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — umami-software/zen
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
