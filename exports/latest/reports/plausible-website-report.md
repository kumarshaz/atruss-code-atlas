---
title: Architecture — plausible/website
description: Arc42 and Pipeline report for plausible/website
---

# Repository Architecture Analysis: plausible/website

## Metadata
- **SHA**: `7991b617a0d360607a86f428ec771f2cdf90063d`
- **Primary Ecosystem**: Ruby

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 1
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 1
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Ruby
- **import_edges**: 0 entry(ies)
- **loc**: 10
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 9

# Architecture: plausible/website

## Context
- **Repository**: `plausible/website`
- **SHA**: `7991b617a0d360607a86f428ec771f2cdf90063d`
- **Ecosystem**: Ruby
- **Framework**: Ruby

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — plausible/website
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    generate_last_changed["generate_last_changed : module"]:::atlasJob
```

## Component Details
- **generate_last_changed** (`_plugins/generate_last_changed.rb`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (67.51/100)
- **Technical Debt Score**: 32.49
- **Estimated Remediation Effort**: 73.12h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 95.73 | 0.15 | dependencies=211, outdated=0, vulnerable=18, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `B` | 81.00 | 0.15 | workflows=1, operational_antipatterns=2, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=62, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 211 | **Vulnerabilities**: 62 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4xjh-m3qx-49wc`** `jekyll` `3.5` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-566m-qj78-rww5`** `postcss` `7.0.32` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-566m-qj78-rww5`** `postcss` `7.0.35` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-566m-qj78-rww5`** `postcss` `6.0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67xj-gfww-g738`** `postcss-selector-parser` `6.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67xj-gfww-g738`** `postcss-selector-parser` `6.0.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6f62-3596-g6w7`** `webrick` `1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `7.0.32` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `7.0.35` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `6.0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.20.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7fh5-64p2-3v2j`** `postcss` `7.0.32` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7fh5-64p2-3v2j`** `postcss` `7.0.35` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7fh5-64p2-3v2j`** `postcss` `6.0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7fh5-64p2-3v2j`** `postcss` `8.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-952p-6rrq-rcjv`** `micromatch` `4.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c2c7-rcm5-vvqj`** `picomatch` `2.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c83g-rgw3-j3cx`** `browserslist` `4.20.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f8q6-p94x-37v3`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `7.0.32` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `7.0.35` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `6.0.23` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `8.4.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-grv7-fg5c-xmjg`** `braces` `3.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h67p-54hq-rp68`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hwj9-h5mp-3pm3`** `postcss` `7.0.32` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `jekyll` `3.5` (gem, `Gemfile`)
- `jekyll-feed` `0.9` (gem, `Gemfile`)
- `jekyll-minifier` `0.1` (gem, `Gemfile`)
- `jekyll-postcss` `*` (gem, `Gemfile`)
- `jekyll-purgecss` `*` (gem, `Gemfile`)
- `jekyll-seo-tag` `*` (gem, `Gemfile`)
- `jekyll-sitemap` `1.4` (gem, `Gemfile`)
- `kramdown-parser-gfm` `*` (gem, `Gemfile`)
- `webrick` `1.7` (gem, `Gemfile`)
- `@tailwindcss/typography` `0.2.0` (npm, `package-lock.json`)
- `@tailwindcss/typography` `0.2.0` (npm, `package.json`)
- `@tailwindcss/ui` `0.7.2` (npm, `package-lock.json`)
- `@tailwindcss/ui` `0.7.2` (npm, `package.json`)
- `autoprefixer` `9.8.8` (npm, `package-lock.json`)
- `autoprefixer` `9.8.8` (npm, `package.json`)
- `postcss-cli` `7.1.0` (npm, `package.json`)
- `postcss-cli` `7.1.2` (npm, `package-lock.json`)
- `postcss-import` `12.0.1` (npm, `package-lock.json`)
- `postcss-import` `12.0.1` (npm, `package.json`)
- `purgecss` `4.1.3` (npm, `package-lock.json`)
- `purgecss` `4.1.3` (npm, `package.json`)
- `tailwindcss` `1.4.0` (npm, `package.json`)
- `tailwindcss` `1.9.6` (npm, `package-lock.json`)
- `@fullhuman/postcss-purgecss` `2.3.0` (npm, `package-lock.json`)
- `@nodelib/fs.scandir` `2.1.4` (npm, `package-lock.json`)
- `@nodelib/fs.stat` `2.0.4` (npm, `package-lock.json`)
- `@nodelib/fs.walk` `1.2.6` (npm, `package-lock.json`)
- `@tailwindcss/custom-forms` `0.2.1` (npm, `package-lock.json`)
- `acorn` `7.4.1` (npm, `package-lock.json`)
- `acorn-node` `1.8.2` (npm, `package-lock.json`)
- ... (+181 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_6e351481_e7e1_45c8_8d5b_d83bc0d58a2b["6e351481-e7e1-45c8-8d5b-d83bc0d58a2b"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_jekyll_yml_build["jekyll.yml#build"]:::atlasJob
        job_jekyll_yml_deploy["jekyll.yml#deploy"]:::atlasJob
        job_jekyll_yml_upload["jekyll.yml#upload"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_production["production"]:::atlasTarget
    end
    job_jekyll_yml_deploy -->|DEPLOYS_TO| env_production
    job_jekyll_yml_upload -->|DEPLOYS_TO| env_production
    mod_6e351481_e7e1_45c8_8d5b_d83bc0d58a2b -->|BUILT_BY| job_jekyll_yml_build
    mod_6e351481_e7e1_45c8_8d5b_d83bc0d58a2b -->|DEPLOYED_BY| job_jekyll_yml_deploy
    mod_6e351481_e7e1_45c8_8d5b_d83bc0d58a2b -->|DEPLOYED_BY| job_jekyll_yml_upload
    mod_6e351481_e7e1_45c8_8d5b_d83bc0d58a2b -->|PACKAGED_BY| art_Dockerfile
    mod_6e351481_e7e1_45c8_8d5b_d83bc0d58a2b -->|PACKAGED_BY| art_docker_compose_yml
    art_Dockerfile -->|DEPLOYED_BY| job_jekyll_yml_deploy
    art_Dockerfile -->|DEPLOYED_BY| job_jekyll_yml_upload
    art_docker_compose_yml -->|DEPLOYED_BY| job_jekyll_yml_deploy
    art_docker_compose_yml -->|DEPLOYED_BY| job_jekyll_yml_upload
```

- `jekyll.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `production` (environment)
- `jekyll.yml#upload` (ci_job) --[DEPLOYS_TO]--> `production` (environment)
- `6e351481-e7e1-45c8-8d5b-d83bc0d58a2b` (code_module) --[BUILT_BY]--> `jekyll.yml#build` (ci_job)
- `6e351481-e7e1-45c8-8d5b-d83bc0d58a2b` (code_module) --[DEPLOYED_BY]--> `jekyll.yml#deploy` (ci_job)
- `6e351481-e7e1-45c8-8d5b-d83bc0d58a2b` (code_module) --[DEPLOYED_BY]--> `jekyll.yml#upload` (ci_job)
- `6e351481-e7e1-45c8-8d5b-d83bc0d58a2b` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `6e351481-e7e1-45c8-8d5b-d83bc0d58a2b` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `jekyll.yml#deploy` (ci_job)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `jekyll.yml#upload` (ci_job)
- `docker-compose.yml` (container) --[DEPLOYED_BY]--> `jekyll.yml#deploy` (ci_job)
- `docker-compose.yml` (container) --[DEPLOYED_BY]--> `jekyll.yml#upload` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — plausible/website
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph Jekyll_site_CI_0["Jekyll site CI"]
    direction TB
    0_build["build"]:::atlasJob
    0_deploy["deploy"]:::atlasJob
    0_build --> 0_deploy
    0_upload["upload"]:::atlasJob
    0_build --> 0_upload
  end
```
