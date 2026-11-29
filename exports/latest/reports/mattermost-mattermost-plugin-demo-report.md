---
title: Architecture — mattermost/mattermost-plugin-demo
description: Arc42 and Pipeline report for mattermost/mattermost-plugin-demo
---

# Repository Architecture Analysis: mattermost/mattermost-plugin-demo

## Metadata
- **SHA**: `a427ec72a7433037b44e77417d6399c90c1664c4`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.73
- **avg_cyclomatic_complexity**: 1.64
- **component_count**: 156
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 76.77
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 74
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 6334
- **max_cognitive_complexity**: 18
- **max_cyclomatic_complexity**: 14
- **sloc**: 5634
- **test_file_count**: 14

# Architecture: mattermost/mattermost-plugin-demo

## Context
- **Repository**: `mattermost/mattermost-plugin-demo`
- **SHA**: `a427ec72a7433037b44e77417d6399c90c1664c4`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-plugin-demo
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["mattermost/mattermost-plugin-demo (156 components)"]):::atlasRoot
    subgraph sg_dir_0_webapp_src["webapp/src (155)"]
      direction TB
      dir_0_webapp_src["webapp/src (155)"]:::atlasCategory
      sub_0_0_components_right_hand_sidebar["components/right_hand_sidebar (133)"]:::atlasWorkflow
      dir_0_webapp_src --> sub_0_0_components_right_hand_sidebar
      sub_0_1_components_sample_flow["components/sample_flow (9)"]:::atlasWorkflow
      dir_0_webapp_src --> sub_0_1_components_sample_flow
      sub_0_2_components["components (4)"]:::atlasWorkflow
      dir_0_webapp_src --> sub_0_2_components
      sub_0_more["+6 more submodules (9)"]:::atlasMore
      dir_0_webapp_src --> sub_0_more
    end
    repo_root --> dir_0_webapp_src
    dir_1_webapp["webapp (1)"]:::atlasCategory
    repo_root --> dir_1_webapp
    sub_0_1_components_sample_flow -.->|"3 deps"| sub_0_more
    sub_0_0_components_right_hand_sidebar -.->|"2 deps"| sub_0_more
    sub_0_0_components_right_hand_sidebar -.->|"1 dep"| sub_0_1_components_sample_flow
```

## Component Details

Showing top 60 representative components out of 156 across 2 module group(s):

- **Module `webapp/src`** (155 components — UI_COMPONENT: 155)
- **Module `webapp`** (1 components — MODULE: 1)

- **AdminConsoleHeaderDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/chrome.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **AdminConsoleHeaderPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/chrome.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **DividerDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/layout.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **DividerPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/layout.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **EmptyStateDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/layout.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **EmptyStatePreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/layout.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **FeatureDiscoveryPanelDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/chrome.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **FeatureDiscoveryPanelPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/chrome.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **RightSidebarHeaderDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/chrome.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **RightSidebarHeaderPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/chrome.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **ScrollbarDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/layout.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **ScrollbarPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/layout.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **TabsDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/layout.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **TabsPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/layout.tsx`): UI_COMPONENT (deps: EmojiDetail, EmojiPreview, Excerpt, IconDetail, IconPreview, IllustrationDetail (+12 more))
- **TicketFlowPage** (`webapp/src/components/sample_flow/ticket_flow_page.tsx`): UI_COMPONENT (deps: Facts, LABEL_OPTIONS, PRIORITY_OPTIONS, PluginPage, Reported, STATUS_OPTIONS (+2 more))
- **ModalDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/patterns.tsx`): UI_COMPONENT (deps: Excerpt, LiveMenu, LiveModal, Note, Row, Variant (+1 more))
- **ModalPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/patterns.tsx`): UI_COMPONENT (deps: Excerpt, LiveMenu, LiveModal, Note, Row, Variant (+1 more))
- **PopoverMenuDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/patterns.tsx`): UI_COMPONENT (deps: Excerpt, LiveMenu, LiveModal, Note, Row, Variant (+1 more))
- **PopoverMenuPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/patterns.tsx`): UI_COMPONENT (deps: Excerpt, LiveMenu, LiveModal, Note, Row, Variant (+1 more))
- **ProfilePopoverDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/patterns.tsx`): UI_COMPONENT (deps: Excerpt, LiveMenu, LiveModal, Note, Row, Variant (+1 more))
- **ProfilePopoverPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/patterns.tsx`): UI_COMPONENT (deps: Excerpt, LiveMenu, LiveModal, Note, Row, Variant (+1 more))
- **TicketFlowModal** (`webapp/src/components/sample_flow/ticket_flow_modal.tsx`): UI_COMPONENT (deps: LABEL_OPTIONS, ModalLayer, PRIORITY_OPTIONS, Reported, STATUS_OPTIONS, TicketForm (+1 more))
- **TicketFlowRhs** (`webapp/src/components/sample_flow/ticket_flow_rhs.tsx`): UI_COMPONENT (deps: LABEL_OPTIONS, PRIORITY_OPTIONS, Reported, STATUS_OPTIONS, TicketFlowModal, TicketForm (+1 more))
- **TourPointDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/patterns.tsx`): UI_COMPONENT (deps: Excerpt, LiveMenu, LiveModal, Note, Row, Variant (+1 more))
- **TourPointPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/patterns.tsx`): UI_COMPONENT (deps: Excerpt, LiveMenu, LiveModal, Note, Row, Variant (+1 more))
- **ActionButtonDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/actions.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ActionButtonPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/actions.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **AttachmentCardDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/cards.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **AttachmentCardPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/cards.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ButtonDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/actions.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ButtonPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/actions.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ChannelSidebarItemDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/navigation.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ChannelSidebarItemPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/navigation.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **CheckboxDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **CheckboxPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ChipDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ChipPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ComboboxDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ComboboxPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **DateRangePickerDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **DateRangePickerPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **DropdownDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **DropdownPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/forms.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **EmojiDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/images.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **EmojiPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/images.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ErrorMessageDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/feedback.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ErrorMessagePreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/feedback.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **GlobalBannerDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/banners.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **GlobalBannerPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/banners.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **IconButtonDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/actions.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **IconButtonPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/actions.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **IconDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/images.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **IconPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/images.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **IllustrationDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/images.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **IllustrationMark** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/images.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **IllustrationPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/images.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ImagePreviewDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/cards.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **ImagePreviewPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/cards.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **LinkPreviewDetail** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/cards.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)
- **LinkPreviewPreview** (`webapp/src/components/right_hand_sidebar/components_tab/specimens/cards.tsx`): UI_COMPONENT (deps: Excerpt, Note, Row, Variant, WidePreview)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (65.96/100)
- **Technical Debt Score**: 34.04
- **Estimated Remediation Effort**: 85.86h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=1.64, max_cc=14, duplication=76.77%, dead_code=0 |
| Dependency Health | `A` | 98.71 | 0.15 | dependencies=1124, outdated=0, vulnerable=29, has_lockfile=True |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=0.73, max_cognitive=18, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `C` | 77.00 | 0.15 | workflows=2, operational_antipatterns=2, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=56, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (76.77) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1124 | **Vulnerabilities**: 56 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.2.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.89.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.89.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `7.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.30.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4vvj-4cpr-p986`** `webpack` `5.89.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4vvj-4cpr-p986`** `webpack` `5.89.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.23.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.23.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5c6j-r48x-rmvq`** `serialize-javascript` `6.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.22.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-76p7-773f-r4q5`** `serialize-javascript` `6.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8fgc-7cc6-rx7x`** `webpack` `5.89.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8fgc-7cc6-rx7x`** `webpack` `5.89.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-952p-6rrq-rcjv`** `micromatch` `4.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/helpers` `7.23.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/runtime` `7.23.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-968p-4wvh-cqc8`** `@babel/runtime` `7.23.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2c7-rcm5-vvqj`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c83g-rgw3-j3cx`** `browserslist` `4.22.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fv7c-fp4j-7gwp`** `@babel/plugin-transform-modules-systemjs` `7.23.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-grv7-fg5c-xmjg`** `braces` `3.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h67p-54hq-rp68`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m5mm-p8h7-m29v`** `serialize-javascript` `6.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh29-5h37-fv8m`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh99-v99m-4gvg`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/gorilla/mux` `1.8.1` (golang, `go.mod`)
- `github.com/mattermost/mattermost-plugin-agents` `1.14.1-0.20260519141957-379b06b188d9` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.5.1-0.20261020214916-926f347bd52f` (golang, `go.mod`)
- `github.com/modelcontextprotocol/go-sdk` `1.4.1` (golang, `go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.12.1` (golang, `go.mod`)
- `@babel/cli` `7.23.4` (npm, `webapp/package-lock.json`)
- `@babel/cli` `7.23.4` (npm, `webapp/package.json`)
- `@babel/core` `7.23.5` (npm, `webapp/package-lock.json`)
- `@babel/core` `7.23.5` (npm, `webapp/package.json`)
- `@babel/eslint-parser` `7.23.3` (npm, `webapp/package-lock.json`)
- `@babel/eslint-parser` `7.23.3` (npm, `webapp/package.json`)
- `@babel/preset-env` `7.23.5` (npm, `webapp/package-lock.json`)
- `@babel/preset-env` `7.23.5` (npm, `webapp/package.json`)
- `@babel/preset-react` `7.23.3` (npm, `webapp/package-lock.json`)
- `@babel/preset-react` `7.23.3` (npm, `webapp/package.json`)
- `@babel/preset-typescript` `7.23.3` (npm, `webapp/package-lock.json`)
- `@babel/preset-typescript` `7.23.3` (npm, `webapp/package.json`)
- `@babel/runtime` `7.23.5` (npm, `webapp/package-lock.json`)
- `@babel/runtime` `7.23.5` (npm, `webapp/package.json`)
- `@mattermost/client` `11.1.0` (npm, `webapp/package-lock.json`)
- `@mattermost/client` `11.1.0` (npm, `webapp/package.json`)
- `@mattermost/compass-icons` `0.1.63` (npm, `webapp/package-lock.json`)
- `@mattermost/compass-icons` `0.1.63` (npm, `webapp/package.json`)
- `@mattermost/compass-ui` `0.1.0-alpha.19` (npm, `webapp/package-lock.json`)
- `@mattermost/compass-ui` `0.1.0-alpha.19` (npm, `webapp/package.json`)
- `@mattermost/types` `11.1.0` (npm, `webapp/package-lock.json`)
- `@mattermost/types` `11.1.0` (npm, `webapp/package.json`)
- `@testing-library/dom` `10.4.2` (npm, `webapp/package-lock.json`)
- `@testing-library/dom` `10.4.2` (npm, `webapp/package.json`)
- ... (+1094 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-plugin-demo
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost-plugin-demo"]):::atlasRoot
  subgraph ci_0["ci"]
    direction TB
    0_plugin_ci["plugin-ci"]:::atlasJob
  end
  pipeline_root --> 0_plugin_ci
  subgraph e2e_1["e2e"]
    direction TB
    1_deploy_test["deploy-test"]:::atlasJob
  end
  pipeline_root --> 1_deploy_test
```
