---
title: Architecture — backstage/software-templates
description: Arc42 and Pipeline report for backstage/software-templates
---

# Repository Architecture Analysis: backstage/software-templates

## Metadata
- **SHA**: `318927c03bd9d191a16852ed330b8553d5e3a986`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.33
- **avg_cyclomatic_complexity**: 1.11
- **component_count**: 6
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 21 entry(ies)
- **files_analyzed**: 21
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Next.js
- **import_edges**: 44 entry(ies)
- **loc**: 245
- **max_cognitive_complexity**: 2
- **max_cyclomatic_complexity**: 3
- **sloc**: 193
- **test_file_count**: 3

# Architecture: backstage/software-templates

## Context
- **Repository**: `backstage/software-templates`
- **SHA**: `318927c03bd9d191a16852ed330b8553d5e3a986`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — backstage/software-templates
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    ___values_component_id__["${{values.component_id}} : MODULE"]:::atlasJob
    ____values_component_id___["${{ values.component_id }} : MODULE"]:::atlasJob
    Header["Header : UI_COMPONENT"]:::atlasJob
    API_api_ping["API_api_ping : API_ROUTE"]:::atlasJob
    ___values_artifact_id__["${{values.artifact_id}} : MODULE"]:::atlasJob
    Application["Application : CONFIG"]:::atlasJob
    repo_root(["backstage/software-templates"]):::atlasRoot
    repo_root --> API_api_ping
    repo_root --> Application
    repo_root --> Header
    repo_root --> ____values_component_id___
    repo_root --> ___values_artifact_id__
    repo_root --> ___values_component_id__
```

## Component Details
- **${{values.component_id}}** (`scaffolder-templates/create-react-app/skeleton/package.json`): MODULE
- **${{ values.component_id }}** (`scaffolder-templates/react-ssr-template/skeleton/package.json`): MODULE
- **Header** (`scaffolder-templates/react-ssr-template/skeleton/src/components/Header.tsx`): UI_COMPONENT
- **API_api_ping** (`scaffolder-templates/react-ssr-template/skeleton/src/pages/api/ping.ts`): API_ROUTE
- **${{values.artifact_id}}** (`scaffolder-templates/springboot-grpc-template/skeleton/pom.xml`): MODULE
- **Application** (`scaffolder-templates/springboot-grpc-template/skeleton/src/main/java/com/example/${{values.java_package_name}}/Application.java`): CONFIG

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (71.41/100)
- **Technical Debt Score**: 28.59
- **Estimated Remediation Effort**: 16.15h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=1.11, max_cc=3, duplication=0.00%, dead_code=0 |
| Dependency Health | `B` | 83.39 | 0.15 | dependencies=31, outdated=0, vulnerable=1, has_lockfile=False |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.33, max_cognitive=2, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 37.00 | 0.20 | vulnerabilities=9, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 31 | **Vulnerabilities**: 9 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-25mp-g6fv-mqxx`** `next` `9.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4342-x723-ch2f`** `next` `9.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c59h-r6p8-q9wc`** `next` `9.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fq77-7p7r-83rj`** `next` `9.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-g5qg-72qw-gw5v`** `next` `9.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pc58-hwjq-p385`** `next` `9.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-qpjv-v59x-3qc4`** `next` `9.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-vxf5-wxwp-m7g9`** `next` `9.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-xv57-4mr9-wg8v`** `next` `9.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `io.github.lognet:grpc-spring-boot-starter` `3.5.1` (Maven, `scaffolder-templates/springboot-grpc-template/skeleton/pom.xml`)
- `org.apache.tomcat:annotations-api` `6.0.53` (Maven, `scaffolder-templates/springboot-grpc-template/skeleton/pom.xml`)
- `org.springframework.boot:spring-boot-starter-test` `*` (Maven, `scaffolder-templates/springboot-grpc-template/skeleton/pom.xml`)
- `@spotify/tsconfig` `5.0.0` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `@spotify/web-scripts` `5.0.0` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `@testing-library/jest-dom` `5.11.4` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `@testing-library/react` `11.1.0` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `@testing-library/react` `8.0.1` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `@testing-library/user-event` `12.1.10` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `@types/jest` `26.0.15` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `@types/node` `12.0.0` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `@types/node` `14.14.32` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `@types/react` `16.8.7` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `@types/react` `17.0.0` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `@types/react-dom` `16.8.2` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `@types/react-dom` `17.0.0` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `@types/styled-components` `4.1.18` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `@zeit/next-typescript` `1.1.1` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `babel-plugin-styled-components` `1.10.6` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `husky` `2.7.0` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `jest-junit` `8.0.0` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `next` `9.1.1` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `react` `16.8.5` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `react` `17.0.2` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `react-dom` `16.8.5` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `react-dom` `17.0.2` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `react-scripts` `4.0.3` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- `styled-components` `4.3.2` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `typescript` `3.9.2` (npm, `scaffolder-templates/react-ssr-template/skeleton/package.json`)
- `typescript` `4.1.2` (npm, `scaffolder-templates/create-react-app/skeleton/package.json`)
- ... (+1 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_scaffolder_templates_springboot_grpc_template_skeleton["scaffolder-templates/springboot-grpc-template/skeleton"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_scaffolder_templates_springboot_grpc_template_skeleton_Dockerfile["scaffolder-templates/springboot-grpc-template/skeleton/Dockerfile"]:::atlasWorkflow
    end
    mod_scaffolder_templates_springboot_grpc_template_skeleton -->|PACKAGED_BY| art_scaffolder_templates_springboot_grpc_template_skeleton_Dockerfile
```

- `scaffolder-templates/springboot-grpc-template/skeleton` (code_module) --[PACKAGED_BY]--> `scaffolder-templates/springboot-grpc-template/skeleton/Dockerfile` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — backstage/software-templates
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
