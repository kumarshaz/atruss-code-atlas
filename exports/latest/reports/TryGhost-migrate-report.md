---
title: Architecture — TryGhost/migrate
description: Arc42 and Pipeline report for TryGhost/migrate
---

# Repository Architecture Analysis: TryGhost/migrate

## Metadata
- **SHA**: `4281406ba9549d7d61e349954f77dbed9fddc1c0`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.13
- **avg_cyclomatic_complexity**: 3.65
- **component_count**: 40
- **dead_code_count**: 10
- **dead_code_symbols**: 10 entry(ies)
- **duplication_pct**: 89.64
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 568
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: TypeScript
- **import_edges**: 100 entry(ies)
- **loc**: 112278
- **max_cognitive_complexity**: 204
- **max_cyclomatic_complexity**: 147
- **sloc**: 94984
- **test_file_count**: 341

# Architecture: TryGhost/migrate

## Context
- **Repository**: `TryGhost/migrate`
- **SHA**: `4281406ba9549d7d61e349954f77dbed9fddc1c0`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — TryGhost/migrate
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["TryGhost/migrate (40 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (39)"]
      direction TB
      dir_0_packages["packages (39)"]:::atlasCategory
      sub_0_0_listr_smart_renderer["listr-smart-renderer (1)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_listr_smart_renderer
      sub_0_1_mg_assetscraper_db["mg-assetscraper-db (1)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_mg_assetscraper_db
      sub_0_2_mg_beehiiv["mg-beehiiv (1)"]:::atlasWorkflow
      dir_0_packages --> sub_0_2_mg_beehiiv
      sub_0_more["+36 more submodules (36)"]:::atlasMore
      dir_0_packages --> sub_0_more
    end
    repo_root --> dir_0_packages
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
```

## Component Details
- **7cb57be9-4c42-4585-ac6d-126d1371706b** (`package.json`): MODULE
- **@tryghost/listr-smart-renderer** (`packages/listr-smart-renderer/package.json`): MODULE
- **@tryghost/mg-assetscraper-db** (`packages/mg-assetscraper-db/package.json`): MODULE
- **@tryghost/mg-beehiiv** (`packages/mg-beehiiv/package.json`): MODULE
- **@tryghost/mg-beehiiv-api** (`packages/mg-beehiiv-api/package.json`): MODULE
- **@tryghost/mg-beehiiv-api-members** (`packages/mg-beehiiv-api-members/package.json`): MODULE
- **@tryghost/mg-beehiiv-members** (`packages/mg-beehiiv-members/package.json`): MODULE
- **@tryghost/mg-blogger** (`packages/mg-blogger/package.json`): MODULE
- **@tryghost/mg-buttondown** (`packages/mg-buttondown/package.json`): MODULE
- **@tryghost/mg-chorus** (`packages/mg-chorus/package.json`): MODULE
- **@tryghost/mg-clean-html** (`packages/mg-clean-html/package.json`): MODULE
- **@tryghost/mg-context** (`packages/mg-context/package.json`): MODULE
- **@tryghost/mg-curated-export** (`packages/mg-curated-export/package.json`): MODULE
- **@tryghost/mg-curated-members-csv** (`packages/mg-curated-members-csv/package.json`): MODULE
- **@tryghost/mg-fs-utils** (`packages/mg-fs-utils/package.json`): MODULE
- **@tryghost/mg-ghost-api** (`packages/mg-ghost-api/package.json`): MODULE
- **@tryghost/mg-ghost-authors** (`packages/mg-ghost-authors/package.json`): MODULE
- **@tryghost/mg-html-lexical** (`packages/mg-html-lexical/package.json`): MODULE
- **@tryghost/mg-jekyll-export** (`packages/mg-jekyll-export/package.json`): MODULE
- **@tryghost/mg-json** (`packages/mg-json/package.json`): MODULE
- **@tryghost/mg-letterdrop** (`packages/mg-letterdrop/package.json`): MODULE
- **@tryghost/mg-libsyn** (`packages/mg-libsyn/package.json`): MODULE
- **@tryghost/mg-linkfixer** (`packages/mg-linkfixer/package.json`): MODULE
- **@tryghost/mg-mailchimp-members** (`packages/mg-mailchimp-members/package.json`): MODULE
- **@tryghost/mg-medium-export** (`packages/mg-medium-export/package.json`): MODULE
- **@tryghost/mg-medium-members** (`packages/mg-medium-members/package.json`): MODULE
- **@tryghost/mg-queue** (`packages/mg-queue/package.json`): MODULE
- **@tryghost/mg-shortcodes** (`packages/mg-shortcodes/package.json`): MODULE
- **@tryghost/mg-squarespace-xml** (`packages/mg-squarespace-xml/package.json`): MODULE
- **@tryghost/mg-stripe** (`packages/mg-stripe/package.json`): MODULE
- **@tryghost/mg-substack** (`packages/mg-substack/package.json`): MODULE
- **@tryghost/mg-substack-members-csv** (`packages/mg-substack-members-csv/package.json`): MODULE
- **@tryghost/mg-tinynews** (`packages/mg-tinynews/package.json`): MODULE
- **@tryghost/mg-tinynews-members** (`packages/mg-tinynews-members/package.json`): MODULE
- **@tryghost/mg-utils** (`packages/mg-utils/package.json`): MODULE
- **@tryghost/mg-webscraper** (`packages/mg-webscraper/package.json`): MODULE
- **@tryghost/mg-wix-csv** (`packages/mg-wix-csv/package.json`): MODULE
- **@tryghost/mg-wp-api** (`packages/mg-wp-api/package.json`): MODULE
- **@tryghost/mg-wp-xml** (`packages/mg-wp-xml/package.json`): MODULE
- **@tryghost/migrate** (`packages/migrate/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (44.52/100)
- **Technical Debt Score**: 55.48
- **Estimated Remediation Effort**: 164.30h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 27.40 | 0.20 | avg_cc=3.65, max_cc=147, duplication=89.64%, dead_code=10 |
| Dependency Health | `B` | 83.29 | 0.15 | dependencies=381, outdated=0, vulnerable=13, has_lockfile=False |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=4.13, max_cognitive=204, fitness_violations=3, oversized_files=10 |
| Pipeline Health | `C` | 70.00 | 0.15 | workflows=2, operational_antipatterns=5, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=106, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (89.64) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (204.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (147.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@tryghost/listr-smart-renderer** (`packages/listr-smart-renderer`, react_ts_js, pnpm)
- **@tryghost/mg-assetscraper-db** (`packages/mg-assetscraper-db`, react_ts_js, pnpm) -> internal deps: `@tryghost/listr-smart-renderer, @tryghost/mg-fs-utils`
- **@tryghost/mg-beehiiv** (`packages/mg-beehiiv`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-beehiiv-api** (`packages/mg-beehiiv-api`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-beehiiv, @tryghost/mg-context, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-beehiiv-api-members** (`packages/mg-beehiiv-api-members`, react_ts_js, pnpm)
- **@tryghost/mg-beehiiv-members** (`packages/mg-beehiiv-members`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-fs-utils`
- **@tryghost/mg-blogger** (`packages/mg-blogger`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-buttondown** (`packages/mg-buttondown`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-utils`
- **@tryghost/mg-chorus** (`packages/mg-chorus`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-clean-html** (`packages/mg-clean-html`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-utils`
- **@tryghost/mg-context** (`packages/mg-context`, react_ts_js, pnpm) -> internal deps: `@tryghost/listr-smart-renderer, @tryghost/mg-queue`
- **@tryghost/mg-curated-export** (`packages/mg-curated-export`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-curated-members-csv** (`packages/mg-curated-members-csv`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-fs-utils`
- **@tryghost/mg-fs-utils** (`packages/mg-fs-utils`, react_ts_js, pnpm)
- **@tryghost/mg-ghost-api** (`packages/mg-ghost-api`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context`
- **@tryghost/mg-ghost-authors** (`packages/mg-ghost-authors`, react_ts_js, pnpm)
- **@tryghost/mg-html-lexical** (`packages/mg-html-lexical`, react_ts_js, pnpm) -> internal deps: `@tryghost/listr-smart-renderer`
- **@tryghost/mg-jekyll-export** (`packages/mg-jekyll-export`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-json** (`packages/mg-json`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-utils`
- **@tryghost/mg-letterdrop** (`packages/mg-letterdrop`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-libsyn** (`packages/mg-libsyn`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-linkfixer** (`packages/mg-linkfixer`, react_ts_js, pnpm) -> internal deps: `@tryghost/listr-smart-renderer, @tryghost/mg-json, @tryghost/mg-utils`
- **@tryghost/mg-mailchimp-members** (`packages/mg-mailchimp-members`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-fs-utils`
- **@tryghost/mg-medium-export** (`packages/mg-medium-export`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-medium-members** (`packages/mg-medium-members`, react_ts_js, pnpm)
- **@tryghost/mg-queue** (`packages/mg-queue`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context`
- **@tryghost/mg-shortcodes** (`packages/mg-shortcodes`, react_ts_js, pnpm)
- **@tryghost/mg-squarespace-xml** (`packages/mg-squarespace-xml`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-stripe** (`packages/mg-stripe`, react_ts_js, pnpm)
- **@tryghost/mg-substack** (`packages/mg-substack`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-substack-members-csv** (`packages/mg-substack-members-csv`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-fs-utils`
- **@tryghost/mg-tinynews** (`packages/mg-tinynews`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-tinynews-members** (`packages/mg-tinynews-members`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-fs-utils`
- **@tryghost/mg-utils** (`packages/mg-utils`, react_ts_js, pnpm)
- **@tryghost/mg-webscraper** (`packages/mg-webscraper`, react_ts_js, pnpm)
- **@tryghost/mg-wix-csv** (`packages/mg-wix-csv`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-utils`
- **@tryghost/mg-wp-api** (`packages/mg-wp-api`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-clean-html, @tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-shortcodes, @tryghost/mg-utils, @tryghost/mg-webscraper`
- **@tryghost/mg-wp-xml** (`packages/mg-wp-xml`, react_ts_js, pnpm) -> internal deps: `@tryghost/mg-context, @tryghost/mg-fs-utils, @tryghost/mg-ghost-authors, @tryghost/mg-utils, @tryghost/mg-wp-api`
- **@tryghost/migrate** (`packages/migrate`, react_ts_js, pnpm) -> internal deps: `@tryghost/listr-smart-renderer, @tryghost/mg-assetscraper-db, @tryghost/mg-beehiiv, @tryghost/mg-beehiiv-api, @tryghost/mg-beehiiv-api-members, @tryghost/mg-beehiiv-members, @tryghost/mg-blogger, @tryghost/mg-buttondown, @tryghost/mg-chorus, @tryghost/mg-context, @tryghost/mg-curated-export, @tryghost/mg-curated-members-csv, @tryghost/mg-fs-utils, @tryghost/mg-ghost-api, @tryghost/mg-ghost-authors, @tryghost/mg-html-lexical, @tryghost/mg-jekyll-export, @tryghost/mg-json, @tryghost/mg-letterdrop, @tryghost/mg-libsyn, @tryghost/mg-linkfixer, @tryghost/mg-mailchimp-members, @tryghost/mg-medium-export, @tryghost/mg-medium-members, @tryghost/mg-squarespace-xml, @tryghost/mg-stripe, @tryghost/mg-substack, @tryghost/mg-substack-members-csv, @tryghost/mg-tinynews, @tryghost/mg-tinynews-members, @tryghost/mg-utils, @tryghost/mg-webscraper, @tryghost/mg-wix-csv, @tryghost/mg-wp-api, @tryghost/mg-wp-xml`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 381 | **Vulnerabilities**: 106 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-253c-mchw-3w2r`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-253c-mchw-3w2r`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-253c-mchw-3w2r`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-374f-7chj-9948`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-374f-7chj-9948`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-374f-7chj-9948`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-37qj-frw5-hhjh`** `fast-xml-parser` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-38c4-r59v-3vqw`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-38c4-r59v-3vqw`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-38c4-r59v-3vqw`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3j7m-hmh3-9jmp`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3j7m-hmh3-9jmp`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3j7m-hmh3-9jmp`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-474x-hrwr-fgx4`** `fast-xml-parser` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-54xq-cgqr-rpm3`** `sharp` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-54xq-cgqr-rpm3`** `sharp` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6v5v-wf23-fmfq`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6v5v-wf23-fmfq`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6v5v-wf23-fmfq`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6vfc-qv3f-vr6c`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6vfc-qv3f-vr6c`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6vfc-qv3f-vr6c`** `markdown-it` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6w63-h3fj-q4vw`** `fast-xml-parser` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7cfw-w2rf-f3jc`** `fast-xml-parser` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8g6g-w2rq-xcmc`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8g6g-w2rq-xcmc`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8g6g-w2rq-xcmc`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8gc5-j5rx-235r`** `fast-xml-parser` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8r6m-32jq-jx6q`** `fast-xml-parser` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9mrh-v2v3-xpfm`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9mrh-v2v3-xpfm`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9mrh-v2v3-xpfm`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c9rx-x947-fp3h`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c9rx-x947-fp3h`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c9rx-x947-fp3h`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cgfm-xwp7-2cvr`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cgfm-xwp7-2cvr`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cgfm-xwp7-2cvr`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cv27-6wvh-8x7j`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cv27-6wvh-8x7j`** `sanitize-html` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@inquirer/input` `7.0.2` (npm, `packages/mg-stripe/package.json`)
- `@inquirer/prompts` `10.0.2` (npm, `packages/mg-stripe/package.json`)
- `@inquirer/select` `7.0.2` (npm, `packages/mg-stripe/package.json`)
- `@nx/js` `24.2.1` (npm, `package.json`)
- `@tryghost/admin-api` `*` (npm, `packages/mg-ghost-api/package.json`)
- `@tryghost/admin-api` `*` (npm, `packages/mg-ghost-authors/package.json`)
- `@tryghost/debug` `*` (npm, `packages/mg-substack/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-assetscraper-db/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-beehiiv-api-members/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-beehiiv-api/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-blogger/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-context/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-fs-utils/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-ghost-api/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-ghost-authors/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-html-lexical/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-letterdrop/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-libsyn/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-mailchimp-members/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-medium-members/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-substack-members-csv/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-utils/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-webscraper/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-wp-api/package.json`)
- `@tryghost/errors` `*` (npm, `packages/mg-wp-xml/package.json`)
- `@tryghost/image-transform` `1.4.19` (npm, `packages/mg-fs-utils/package.json`)
- `@tryghost/kg-default-cards` `*` (npm, `packages/mg-utils/package.json`)
- `@tryghost/kg-default-cards` `*` (npm, `packages/mg-wix-csv/package.json`)
- `@tryghost/kg-html-to-lexical` `*` (npm, `packages/mg-html-lexical/package.json`)
- `@tryghost/listr-smart-renderer` `*` (npm, `packages/mg-assetscraper-db/package.json`)
- ... (+351 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — TryGhost/migrate
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["TryGhost/migrate"]):::atlasRoot
  subgraph Release_and_Publish_0["Release and Publish"]
    direction TB
    0_publish["publish"]:::atlasJob
  end
  pipeline_root --> 0_publish
  subgraph Test_1["Test"]
    direction TB
    1_lint["lint"]:::atlasJob
    1_build["build"]:::atlasJob
    1_required_checks_pass["required-checks-pass"]:::atlasJob
    1_build --> 1_required_checks_pass
    1_lint --> 1_required_checks_pass
  end
  pipeline_root --> 1_lint
```
