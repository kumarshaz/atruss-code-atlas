---
title: Architecture — triggerdotdev/jsonhero-web
description: Arc42 and Pipeline report for triggerdotdev/jsonhero-web
---

# Repository Architecture Analysis: triggerdotdev/jsonhero-web

## Metadata
- **SHA**: `15157053174ba7a0a79c77b2925fbde7e05a6334`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.43
- **avg_cyclomatic_complexity**: 3.64
- **component_count**: 147
- **dead_code_count**: 3
- **dead_code_symbols**: 3 entry(ies)
- **duplication_pct**: 65.95
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 195
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 13558
- **max_cognitive_complexity**: 103
- **max_cyclomatic_complexity**: 54
- **sloc**: 11813
- **test_file_count**: 8

# Architecture: triggerdotdev/jsonhero-web

## Context
- **Repository**: `triggerdotdev/jsonhero-web`
- **SHA**: `15157053174ba7a0a79c77b2925fbde7e05a6334`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — triggerdotdev/jsonhero-web
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["triggerdotdev/jsonhero-web (147 components)"]):::atlasRoot
    subgraph sg_dir_0_app["app (146)"]
      direction TB
      dir_0_app["app (146)"]:::atlasCategory
      sub_0_0_components["components (132)"]:::atlasWorkflow
      dir_0_app --> sub_0_0_components
      sub_0_1_routes["routes (7)"]:::atlasWorkflow
      dir_0_app --> sub_0_1_routes
      sub_0_2_hooks["hooks (6)"]:::atlasWorkflow
      dir_0_app --> sub_0_2_hooks
      sub_0_more["+1 more submodules (1)"]:::atlasMore
      dir_0_app --> sub_0_more
    end
    repo_root --> dir_0_app
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
    sub_0_0_components -.->|"8 deps"| sub_0_2_hooks
    sub_0_more -.->|"1 dep"| sub_0_0_components
```

## Component Details

Showing top 60 representative components out of 147 across 2 module group(s):

- **Module `app`** (146 components — UI_COMPONENT: 146)
- **Module `(root)`** (1 components — MODULE: 1)

- **Header** (`app/components/Header.tsx`): UI_COMPONENT (deps: DiscordIconTransparent, DocumentTitle, EmailIconTransparent, GithubStar, Logo, LogoTriggerdotdev (+6 more))
- **HomeHeader** (`app/components/Home/HomeHeader.tsx`): UI_COMPONENT (deps: DiscordIconTransparent, EmailIconTransparent, GithubStar, Logo, LogoTriggerdotdev, NewDocument (+5 more))
- **InfoHeader** (`app/components/InfoHeader.tsx`): UI_COMPONENT (deps: Body, CopyTextButton, DocumentTitle, ExtraLargeTitle, LargeMono, LargeTitle (+5 more))
- **NewDocument** (`app/components/NewDocument.tsx`): UI_COMPONENT (deps: DocumentTitle, DragAndDropForm, ExtraLargeTitle, LargeTitle, PageNotFoundTitle, SampleUrls (+3 more))
- **NewFile** (`app/components/NewFile.tsx`): UI_COMPONENT (deps: DocumentTitle, DragAndDropForm, ExtraLargeTitle, LargeTitle, PageNotFoundTitle, SampleUrls (+3 more))
- **SearchBar** (`app/components/SearchBar.tsx`): UI_COMPONENT (deps: Body, CopyShortcutIcon, Dialog, DialogContent, DialogTrigger, SearchItem (+3 more))
- **SearchItem** (`app/components/SearchPalette.tsx`): UI_COMPONENT (deps: ArrowKeysUpDownIcon, Body, CopyShortcutIcon, EscapeKeyIcon, LargeMono, LoadingIcon (+3 more))
- **SearchPalette** (`app/components/SearchPalette.tsx`): UI_COMPONENT (deps: ArrowKeysUpDownIcon, Body, CopyShortcutIcon, EscapeKeyIcon, LargeMono, LoadingIcon (+3 more))
- **Footer** (`app/components/Footer.tsx`): UI_COMPONENT (deps: ArrowKeysIcon, Body, CopyShortcutIcon, EscapeKeyIcon, GithubStarSmall, SmallBody (+2 more))
- **HomeGridFeatureItem** (`app/components/Home/HomeGridFeatureItem.tsx`): UI_COMPONENT (deps: Body, DocumentTitle, ExtraLargeTitle, LargeTitle, PageNotFoundTitle, SmallBody (+2 more))
- **Column** (`app/components/Column.tsx`): UI_COMPONENT (deps: DocumentTitle, ExtraLargeTitle, JsonProvider, LargeTitle, PageNotFoundTitle, SmallTitle (+1 more))
- **DataTable** (`app/components/DataTable.tsx`): UI_COMPONENT (deps: CopyTextButton, DocumentTitle, ExtraLargeTitle, LargeTitle, PageNotFoundTitle, SmallTitle (+1 more))
- **PreviewString** (`app/components/Preview/Types/PreviewString.tsx`): UI_COMPONENT (deps: PreviewAudioUri, PreviewBox, PreviewDate, PreviewIPFSImage, PreviewImageUri, PreviewUri (+1 more))
- **SideBar** (`app/components/SideBar.tsx`): UI_COMPONENT (deps: Body, CopyShortcutIcon, NonFlashOfWrongThemeEls, ShortcutIcon, SmallBody, ThemeProvider (+1 more))
- **CalendarMonth** (`app/components/Preview/CalendarMonth.tsx`): UI_COMPONENT (deps: DocumentTitle, ExtraLargeTitle, LargeTitle, PageNotFoundTitle, SmallTitle, Title)
- **HomeFeatureGridSection** (`app/components/Home/HomeFeatureGridSection.tsx`): UI_COMPONENT (deps: Body, ExtraLargeTitle, HomeGridFeatureItem, HomeSection, LargeTitle, SmallBody)
- **HomeInfoBoxSection** (`app/components/Home/HomeInfoBoxSection.tsx`): UI_COMPONENT (deps: ExtraLargeTitle, HomeSection, JsonPreview, PreviewValue, PropertiesValue, SmallSubtitle)
- **PreviewBox** (`app/components/Preview/PreviewBox.tsx`): UI_COMPONENT (deps: DocumentTitle, ExtraLargeTitle, LargeTitle, PageNotFoundTitle, SmallTitle, Title)
- **RelatedValues** (`app/components/RelatedValues.tsx`): UI_COMPONENT (deps: JsonColumnViewProvider, JsonProvider, LargeMono, Mono, PathPreview, SmallBody)
- **HomeFooter** (`app/components/Home/HomeFooter.tsx`): UI_COMPONENT (deps: DiscordIcon, EmailIcon, GithubIcon, Logo, TwitterIcon)
- **InfoPanel** (`app/components/InfoPanel.tsx`): UI_COMPONENT (deps: ContainerInfo, InfoHeader, PreviewValue, PropertiesValue, RelatedValues)
- **JsonTreeView** (`app/components/JsonTreeView.tsx`): UI_COMPONENT (deps: Body, CopySelectedNodeShortcut, LargeMono, Mono, SmallBody)
- **JsonView** (`app/components/JsonView.tsx`): UI_COMPONENT (deps: PathBar, PathBarLink, PathBarText, PathHistoryControls, SearchBar)
- **ColumnItem** (`app/components/ColumnItem.tsx`): UI_COMPONENT (deps: Body, LargeMono, Mono, SmallBody)
- **ContainerInfo** (`app/components/ContainerInfo.tsx`): UI_COMPONENT (deps: JsonPreview, JsonSchemaViewer, TabContent, Tabs)
- **GithubStar** (`app/components/UI/GithubStar.tsx`): UI_COMPONENT (deps: Body, GithubIconSimple, SmallBody, StarCountProvider)
- **GithubStarSmall** (`app/components/UI/GithubStarSmall.tsx`): UI_COMPONENT (deps: Body, GithubIconSimple, SmallBody, StarCountProvider)
- **HomeCollaborateSection** (`app/components/Home/HomeCollaborateSection.tsx`): UI_COMPONENT (deps: AutoplayVideo, ExtraLargeTitle, HomeSection, SmallSubtitle)
- **HomeEdgeCasesSection** (`app/components/Home/HomeEdgeCasesSection.tsx`): UI_COMPONENT (deps: AutoplayVideo, ExtraLargeTitle, HomeSection, SmallSubtitle)
- **HomeHeroSection** (`app/components/Home/HomeHeroSection.tsx`): UI_COMPONENT (deps: AutoplayVideo, ExtraLargeTitle, NewFile, SmallSubtitle)
- **HomeSearchSection** (`app/components/Home/HomeSearchSection.tsx`): UI_COMPONENT (deps: AutoplayVideo, ExtraLargeTitle, HomeSection, SmallSubtitle)
- **ThemeModeToggler** (`app/components/ThemeModeToggle.tsx`): UI_COMPONENT (deps: MoonIcon, NonFlashOfWrongThemeEls, SunIcon, ThemeProvider)
- **Columns** (`app/components/Columns.tsx`): UI_COMPONENT (deps: BlankColumn, Column, ColumnItem)
- **CopyTextButton** (`app/components/CopyTextButton.tsx`): UI_COMPONENT (deps: Body, CopyText, SmallBody)
- **GithubBanner** (`app/components/Home/HomeGithubBanner.tsx`): UI_COMPONENT (deps: Body, GithubStar, SmallBody)
- **HomeApiHeroBanner** (`app/components/Home/HomeApiHeroBanner.tsx`): UI_COMPONENT (deps: Body, HomeApiHeroLaptop, SmallBody)
- **JsonColumnView** (`app/components/JsonColumnView.tsx`): UI_COMPONENT (deps: Columns, CopySelectedNodeShortcut, JsonColumnViewProvider)
- **JsonPreview** (`app/components/JsonPreview.tsx`): UI_COMPONENT (deps: CopyTextButton, NonFlashOfWrongThemeEls, ThemeProvider)
- **PathBar** (`app/components/PathBar.tsx`): UI_COMPONENT (deps: Body, JsonColumnViewProvider, SmallBody)
- **PathBarLink** (`app/components/PathBar.tsx`): UI_COMPONENT (deps: Body, JsonColumnViewProvider, SmallBody)
- **PathBarText** (`app/components/PathBar.tsx`): UI_COMPONENT (deps: Body, JsonColumnViewProvider, SmallBody)
- **PathHistoryControls** (`app/components/PathBar.tsx`): UI_COMPONENT (deps: Body, JsonColumnViewProvider, SmallBody)
- **PreviewUriElement** (`app/components/Preview/Types/PreviewUriElement.tsx`): UI_COMPONENT (deps: PreviewHtml, PreviewImage, PreviewJson)
- **PropertiesValue** (`app/components/Properties/PropertiesValue.tsx`): UI_COMPONENT (deps: PropertiesFloat, PropertiesInt, PropertiesString)
- **CodeEditor** (`app/components/CodeEditor.tsx`): UI_COMPONENT (deps: NonFlashOfWrongThemeEls, ThemeProvider)
- **CodeViewer** (`app/components/CodeViewer.tsx`): UI_COMPONENT (deps: NonFlashOfWrongThemeEls, ThemeProvider)
- **IndentPreference** (`app/components/IndentPreference.tsx`): UI_COMPONENT (deps: Body, SmallBody)
- **JsonColumnViewProvider** (`app/hooks/useJsonColumnView.tsx`): UI_COMPONENT (deps: JsonDocProvider, JsonProvider)
- **JsonSchemaViewer** (`app/components/JsonSchemaViewer.tsx`): UI_COMPONENT (deps: CodeViewer, CopyTextButton)
- **JsonTreeViewProvider** (`app/hooks/useJsonTree.tsx`): UI_COMPONENT (deps: JsonDocProvider, JsonProvider)
- **PathPreview** (`app/components/PathPreview.tsx`): UI_COMPONENT (deps: Body, SmallBody)
- **PreviewImage** (`app/components/Preview/Types/PreviewImage.tsx`): UI_COMPONENT (deps: PreviewBox, PreviewProperties)
- **PreviewProperties** (`app/components/Preview/PreviewProperties.tsx`): UI_COMPONENT (deps: Body, SmallBody)
- **PreviewUri** (`app/components/Preview/Types/PreviewUri.tsx`): UI_COMPONENT (deps: PreviewBox, PreviewUriElement)
- **PropertiesFloat** (`app/components/Properties/PropertiesFloat.tsx`): UI_COMPONENT (deps: DataTable, ValueIcon)
- **PropertiesInt** (`app/components/Properties/PropertiesInt.tsx`): UI_COMPONENT (deps: DataTable, ValueIcon)
- **Share** (`app/components/Share.tsx`): UI_COMPONENT (deps: Body, SmallBody)
- **AppWithProviders** (`app/root.tsx`): UI_COMPONENT (deps: StarCountProvider)
- **JsonEditor** (`app/components/JsonEditor.tsx`): UI_COMPONENT (deps: CodeEditor)
- **JsonSchemaProvider** (`app/hooks/useJsonSchema.tsx`): UI_COMPONENT (deps: JsonProvider)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (54.04/100)
- **Technical Debt Score**: 45.96
- **Estimated Remediation Effort**: 275.43h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 41.44 | 0.20 | avg_cc=3.64, max_cc=54, duplication=65.95%, dead_code=3 |
| Dependency Health | `A` | 97.00 | 0.15 | dependencies=1302, outdated=0, vulnerable=78, has_lockfile=True |
| Maintainability | `F` | 47.00 | 0.15 | avg_cognitive=3.43, max_cognitive=103, fitness_violations=3, oversized_files=2 |
| Pipeline Health | `A` | 91.00 | 0.15 | workflows=1, operational_antipatterns=2, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=238, secrets=0, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (65.95) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (103.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (54.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1302 | **Vulnerabilities**: 238 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2328-f5f3-gj25`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27p8-2357-5qqv`** `@xmldom/xmldom` `0.8.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27p8-2357-5qqv`** `@xmldom/xmldom` `0.8.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.2.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `5.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjp-6q6p-2qxm`** `undici` `5.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v35-w6hq-6mfw`** `@xmldom/xmldom` `0.8.6` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v35-w6hq-6mfw`** `@xmldom/xmldom` `0.8.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.2.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2vgq-wchc-25w7`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `6.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35p6-xmwp-9g52`** `undici` `5.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-36p8-mvp6-cv38`** `wrangler` `2.4.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-36p8-mvp6-cv38`** `wrangler` `2.4.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3787-6prv-h9w3`** `undici` `5.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37ch-88jc-xwx2`** `path-to-regexp` `0.1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `8.11.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `8.11.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `8.11.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3h5v-q93c-6h6q`** `ws` `7.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3rfm-jhwj-7488`** `loader-utils` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `6.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `7.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `7.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4487-j8r4-4g2f`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4642-5mcj-2rqw`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `1.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4992-7rv2-5pvq`** `undici` `5.9.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.11.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4qx8-w7c3-pj3p`** `toml` `3.0.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@apihero/fetch` `0.1.0` (npm, `package-lock.json`)
- `@apihero/fetch` `0.1.0` (npm, `package.json`)
- `@cloudflare/workers-types` `2.2.2` (npm, `package-lock.json`)
- `@cloudflare/workers-types` `2.2.2` (npm, `package.json`)
- `@codemirror/lang-json` `0.19.1` (npm, `package-lock.json`)
- `@codemirror/lang-json` `0.19.1` (npm, `package.json`)
- `@codemirror/rangeset` `0.19.6` (npm, `package-lock.json`)
- `@codemirror/rangeset` `0.19.6` (npm, `package.json`)
- `@heroicons/react` `1.0.5` (npm, `package-lock.json`)
- `@heroicons/react` `1.0.5` (npm, `package.json`)
- `@js-temporal/polyfill` `0.3.0` (npm, `package-lock.json`)
- `@js-temporal/polyfill` `0.3.0` (npm, `package.json`)
- `@jsonhero/fuzzy-json-search` `0.2.0` (npm, `package.json`)
- `@jsonhero/fuzzy-json-search` `0.2.1` (npm, `package-lock.json`)
- `@jsonhero/json-infer-types` `1.2.11` (npm, `package-lock.json`)
- `@jsonhero/json-infer-types` `1.2.x` (npm, `package.json`)
- `@jsonhero/json-schema-fns` `0.0.1` (npm, `package-lock.json`)
- `@jsonhero/json-schema-fns` `0.0.1` (npm, `package.json`)
- `@jsonhero/path` `1.0.17` (npm, `package.json`)
- `@jsonhero/path` `1.0.21` (npm, `package-lock.json`)
- `@jsonhero/schema-infer` `0.1.4` (npm, `package-lock.json`)
- `@jsonhero/schema-infer` `0.1.x` (npm, `package.json`)
- `@radix-ui/react-dialog` `0.1.7` (npm, `package-lock.json`)
- `@radix-ui/react-dialog` `0.1.7` (npm, `package.json`)
- `@radix-ui/react-popover` `0.1.5` (npm, `package-lock.json`)
- `@radix-ui/react-popover` `0.1.5` (npm, `package.json`)
- `@radix-ui/react-tabs` `0.1.5` (npm, `package-lock.json`)
- `@radix-ui/react-tabs` `0.1.5` (npm, `package.json`)
- `@radix-ui/react-toast` `1.0.0` (npm, `package-lock.json`)
- `@radix-ui/react-toast` `1.0.0` (npm, `package.json`)
- ... (+1272 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_0c23e0a7_7b79_403f_8de4_218121324186["0c23e0a7-7b79-403f-8de4-218121324186"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_main_yml_build["main.yml#build"]:::atlasJob
    end
    mod_0c23e0a7_7b79_403f_8de4_218121324186 -->|BUILT_BY| job_main_yml_build
    mod_0c23e0a7_7b79_403f_8de4_218121324186 -->|PACKAGED_BY| art_Dockerfile
```

- `0c23e0a7-7b79-403f-8de4-218121324186` (code_module) --[BUILT_BY]--> `main.yml#build` (ci_job)
- `0c23e0a7-7b79-403f-8de4-218121324186` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — triggerdotdev/jsonhero-web
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph CI_0["CI"]
    direction TB
    0_build["build"]:::atlasJob
  end
```
