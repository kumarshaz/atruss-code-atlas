---
title: Architecture — keycloak/keycloak-nodejs-connect
description: Arc42 and Pipeline report for keycloak/keycloak-nodejs-connect
---

# Repository Architecture Analysis: keycloak/keycloak-nodejs-connect

## Metadata
- **SHA**: `b50534c40bbdc58e117c39e53a0103fbe7ff3896`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.05
- **avg_cyclomatic_complexity**: 2.41
- **component_count**: 30
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 74.72
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 38
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Express / Node API
- **import_edges**: 100 entry(ies)
- **loc**: 5718
- **max_cognitive_complexity**: 22
- **max_cyclomatic_complexity**: 11
- **sloc**: 3635
- **test_file_count**: 29

# Architecture: keycloak/keycloak-nodejs-connect

## Context
- **Repository**: `keycloak/keycloak-nodejs-connect`
- **SHA**: `b50534c40bbdc58e117c39e53a0103fbe7ff3896`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Express / Node API

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — keycloak/keycloak-nodejs-connect
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["keycloak/keycloak-nodejs-connect (30 components)"]):::atlasRoot
    dir_0_test["test (17)"]:::atlasCategory
    repo_root --> dir_0_test
    dir_1__root_["(root) (9)"]:::atlasCategory
    repo_root --> dir_1__root_
    dir_2_example["example (4)"]:::atlasCategory
    repo_root --> dir_2_example
```

## Component Details
- **nodejs-keycloak-example** (`example/package.json`): MODULE
- **keycloak-connect** (`package.json`): MODULE
- **GET_special_:page** (`keycloak.d.ts`): API_ROUTE
- **GET_fancy_:page** (`keycloak.d.ts`): API_ROUTE
- **GET_complain** (`keycloak.d.ts`): API_ROUTE
- **GET_protected_resource** (`keycloak.d.ts`): API_ROUTE
- **GET_special_:page** (`keycloak.js`): API_ROUTE
- **GET_fancy_:page** (`keycloak.js`): API_ROUTE
- **GET_complain** (`keycloak.js`): API_ROUTE
- **GET_protected_resource** (`keycloak.js`): API_ROUTE
- **GET_root** (`example/index.js`): API_ROUTE
- **GET_login** (`example/index.js`): API_ROUTE
- **GET_protected_resource** (`example/index.js`): API_ROUTE
- **GET_root** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_login** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_check-sso** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_restricted** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_cookie** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_service_public** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_service_secured** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_service_admin** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_service_grant** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **POST_service_grant** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_protected_enforcer_resource** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **POST_protected_enforcer_resource** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **DELETE_protected_enforcer_resource** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_protected_enforcer_resource-view-delete** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_protected_enforcer_resource-claims** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_protected_enforcer_no-permission-defined** (`test/fixtures/node-console/index.mjs`): API_ROUTE
- **GET_protected_web_resource** (`test/fixtures/node-console/index.mjs`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (56.24/100)
- **Technical Debt Score**: 43.76
- **Estimated Remediation Effort**: 303.38h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=2.41, max_cc=11, duplication=74.72%, dead_code=0 |
| Dependency Health | `A` | 95.95 | 0.15 | dependencies=765, outdated=0, vulnerable=62, has_lockfile=True |
| Maintainability | `B` | 81.00 | 0.15 | avg_cognitive=2.05, max_cognitive=22, fitness_violations=1, oversized_files=2 |
| Pipeline Health | `F` | 28.00 | 0.15 | workflows=4, operational_antipatterns=6, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=237, secrets=11, pipeline_security_findings=4 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (74.72) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 765 | **Vulnerabilities**: 237 | **Secrets**: 11

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22p9-wv53-3rq4`** `linkify-it` `5.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-253c-mchw-3w2r`** `markdown-it` `14.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.2.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.13.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35jp-ww65-95wh`** `axios` `1.7.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37ch-88jc-xwx2`** `path-to-regexp` `0.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38c4-r59v-3vqw`** `markdown-it` `14.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g43-6gmg-66jw`** `axios` `0.29.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g43-6gmg-66jw`** `axios` `1.7.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g43-6gmg-66jw`** `axios` `0.29.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3p68-rc4w-qgx5`** `axios` `0.29.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3p68-rc4w-qgx5`** `axios` `1.7.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3p68-rc4w-qgx5`** `axios` `0.29.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3w6x-2g7m-8v23`** `axios` `1.7.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3xgq-45jj-v275`** `cross-spawn` `7.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h9-826w-cgv3`** `axios` `0.29.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-42h9-826w-cgv3`** `axios` `1.7.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `example/keycloak.json:3` (`"realm-public-key" : "MIGf***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `example/nodejs-example-realm.json:6` (`"privateKey": "MIIC***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `example/nodejs-example-realm.json:7` (`"publicKey": "MIGf***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/fixtures/auth-utils/keycloak-with-public-key.json:4` (`"realm-public-key" : "MIIB***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/fixtures/auth-utils/nodejs-test-realm.json:4264` (`"privateKey": "MIIC***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/fixtures/auth-utils/nodejs-test-realm.json:4265` (`"publicKey": "MIGf***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/fixtures/testrealm.json:6` (`"privateKey": "MIIC***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/fixtures/testrealm.json:7` (`"publicKey": "MIGf***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/utils/helper.mjs:52` (`TestVector.wrongRealmPublicKey = 'MIIB***REDACTED***'`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/utils/helper.mjs:54` (`TestVector.logoutWrongKeyPairPayload = 'eyJ0***REDACTED***'`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/utils/helper.mjs:57` (`TestVector.notBeforeWrongKeyPairPayload = 'eyJ0***REDACTED***'`)

### Inventory Sample
- `@keycloak/keycloak-admin-client` `26.2.4` (npm, `package-lock.json`)
- `@keycloak/keycloak-admin-client` `26.2.4` (npm, `package.json`)
- `@octokit/rest` `21.1.1` (npm, `package-lock.json`)
- `@octokit/rest` `21.1.1` (npm, `package.json`)
- `axios` `0.29.0` (npm, `package-lock.json`)
- `axios` `0.29.0` (npm, `package.json`)
- `blue-tape` `1.0.0` (npm, `package-lock.json`)
- `blue-tape` `1.0.0` (npm, `package.json`)
- `body-parser` `1.13.3` (npm, `package.json`)
- `body-parser` `1.20.3` (npm, `package-lock.json`)
- `chromedriver` `*` (npm, `package.json`)
- `chromedriver` `136.0.2` (npm, `package-lock.json`)
- `cookie-parser` `1.4.5` (npm, `package.json`)
- `cookie-parser` `1.4.7` (npm, `package-lock.json`)
- `coveralls` `3.0.1` (npm, `package.json`)
- `coveralls` `3.1.1` (npm, `package-lock.json`)
- `express` `*` (npm, `example/package.json`)
- `express` `4.14.0` (npm, `package.json`)
- `express` `4.21.2` (npm, `package-lock.json`)
- `express-session` `*` (npm, `example/package.json`)
- `express-session` `1.14.2` (npm, `package.json`)
- `express-session` `1.18.1` (npm, `package-lock.json`)
- `gunzip-maybe` `1.4.2` (npm, `package-lock.json`)
- `gunzip-maybe` `1.4.2` (npm, `package.json`)
- `hogan-express` `*` (npm, `example/package.json`)
- `hogan-express` `0.5.2` (npm, `package-lock.json`)
- `hogan-express` `0.5.2` (npm, `package.json`)
- `ink-docstrap` `1.1.4` (npm, `package.json`)
- `ink-docstrap` `1.3.2` (npm, `package-lock.json`)
- `jsdoc` `4.0.4` (npm, `package-lock.json`)
- ... (+735 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — keycloak/keycloak-nodejs-connect
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["keycloak/keycloak-nodejs-connect (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_1_Release_Nightly["Release Nightly (1 jobs)"]
      direction TB
      wf_1_Release_Nightly(["Trigger: Release Nightly"]):::atlasWorkflow
      job_1_release_nightly["release-nightly"]:::atlasJob
      wf_1_Release_Nightly --> job_1_release_nightly
    end
    pipeline_root --> wf_1_Release_Nightly
    subgraph sg_wf_2_Release["Release (1 jobs)"]
      direction TB
      wf_2_Release(["Trigger: Release"]):::atlasWorkflow
      job_2_release["release"]:::atlasJob
      wf_2_Release --> job_2_release
    end
    pipeline_root --> wf_2_Release
    subgraph sg_wf_3_X_Release["X Release (1 jobs)"]
      direction TB
      wf_3_X_Release(["Trigger: X Release"]):::atlasWorkflow
      job_3_release_impl["release-impl"]:::atlasJob
      wf_3_X_Release --> job_3_release_impl
    end
    pipeline_root --> wf_3_X_Release
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_0_CI["CI (1 jobs)"]
      direction TB
      wf_0_CI(["Trigger: CI"]):::atlasWorkflow
      job_0_run["run"]:::atlasJob
      wf_0_CI --> job_0_run
    end
    pipeline_root --> wf_0_CI
  end
```
