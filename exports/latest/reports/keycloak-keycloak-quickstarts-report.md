---
title: Architecture — keycloak/keycloak-quickstarts
description: Arc42 and Pipeline report for keycloak/keycloak-quickstarts
---

# Repository Architecture Analysis: keycloak/keycloak-quickstarts

## Metadata
- **SHA**: `03002a69bbca820d47bf3f548b36d64dcc96973a`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.67
- **avg_cyclomatic_complexity**: 1.26
- **component_count**: 60
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 72.74
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 124
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Spring Boot
- **import_edges**: 100 entry(ies)
- **loc**: 11027
- **max_cognitive_complexity**: 9
- **max_cyclomatic_complexity**: 7
- **sloc**: 7779
- **test_file_count**: 59

# Architecture: keycloak/keycloak-quickstarts

## Context
- **Repository**: `keycloak/keycloak-quickstarts`
- **SHA**: `03002a69bbca820d47bf3f548b36d64dcc96973a`
- **Ecosystem**: Java
- **Framework**: Spring Boot

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — keycloak/keycloak-quickstarts
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["keycloak/keycloak-quickstarts (60 components)"]):::atlasRoot
    subgraph sg_dir_0_extension["extension (31)"]
      direction TB
      dir_0_extension["extension (31)"]:::atlasCategory
      sub_0_0_extend_account_console_node["extend-account-console-node (13)"]:::atlasWorkflow
      dir_0_extension --> sub_0_0_extend_account_console_node
      sub_0_1_extend_admin_console_node["extend-admin-console-node (6)"]:::atlasWorkflow
      dir_0_extension --> sub_0_1_extend_admin_console_node
      sub_0_2_extend_account_console["extend-account-console (2)"]:::atlasWorkflow
      dir_0_extension --> sub_0_2_extend_account_console
      sub_0_more["+9 more submodules (10)"]:::atlasMore
      dir_0_extension --> sub_0_more
    end
    repo_root --> dir_0_extension
    dir_1_proxy["proxy (8)"]:::atlasCategory
    repo_root --> dir_1_proxy
    dir_2_device["device (4)"]:::atlasCategory
    repo_root --> dir_2_device
    dir_3_nodejs["nodejs (4)"]:::atlasCategory
    repo_root --> dir_3_nodejs
    dir_4_spring["spring (4)"]:::atlasCategory
    repo_root --> dir_4_spring
    dir_other_modules["+5 more modules (9)"]:::atlasMore
    repo_root --> dir_other_modules
    sub_0_0_extend_account_console_node -.->|"2 deps"| sub_0_1_extend_admin_console_node
```

## Component Details
- **device** (`device/pom.xml`): MODULE
- **provider-action-token-authenticator** (`extension/action-token-authenticator/pom.xml`): MODULE
- **provider-action-token-required-action** (`extension/action-token-required-action/pom.xml`): MODULE
- **authenticator-example** (`extension/authenticator/pom.xml`): MODULE
- **event-listener-sysout** (`extension/event-listener-sysout/pom.xml`): MODULE
- **event-store-mem** (`extension/event-store-mem/pom.xml`): MODULE
- **extend-account-console** (`extension/extend-account-console/pom.xml`): MODULE
- **my-account-ui** (`extension/extend-account-console-node/pom.xml`): MODULE
- **extend-admin-console** (`extension/extend-admin-console/pom.xml`): MODULE
- **my-admin-ui** (`extension/extend-admin-console-node/pom.xml`): MODULE
- **extend-admin-ui** (`extension/extend-admin-console-spi/pom.xml`): MODULE
- **keycloak-user-storage-jpa** (`extension/user-storage-jpa/pom.xml`): MODULE
- **keycloak-user-storage-properties** (`extension/user-storage-simple/pom.xml`): MODULE
- **jakarta-jaxrs-resource-server** (`jakarta/jaxrs-resource-server/pom.xml`): MODULE
- **jakarta-servlet-authz-client** (`jakarta/servlet-authz-client/pom.xml`): MODULE
- **servlet-saml-service-provider** (`jakarta/servlet-saml-service-provider/pom.xml`): MODULE
- **keycloak-quickstarts-test-helper** (`misc/keycloak-quickstarts-test-helper/pom.xml`): MODULE
- **keycloak-quickstarts-misc-parent** (`misc/pom.xml`): MODULE
- **keycloak-quickstart-parent** (`pom.xml`): MODULE
- **spring-rest-authz-resource-server** (`spring/rest-authz-resource-server/pom.xml`): MODULE
- **DeviceApplication** (`device/src/main/java/org/keycloak/quickstart/DeviceApplication.java`): CONFIG
- **DeviceController** (`device/src/main/java/org/keycloak/quickstart/DeviceController.java`): API_ROUTE (deps: DeviceFlowService)
- **DeviceFlowService** (`device/src/main/java/org/keycloak/quickstart/DeviceFlowService.java`): SERVICE
- **UserEntity** (`extension/user-storage-jpa/src/main/java/org/keycloak/quickstart/storage/user/UserEntity.java`): DATA_ACCESS_LAYER
- **OAuth2ResourceServerApplication** (`spring/rest-authz-resource-server/src/main/java/org/keycloak/quickstart/OAuth2ResourceServerApplication.java`): CONFIG
- **OAuth2ResourceServerController** (`spring/rest-authz-resource-server/src/main/java/org/keycloak/quickstart/OAuth2ResourceServerController.java`): API_ROUTE
- **OAuth2ResourceServerSecurityConfiguration** (`spring/rest-authz-resource-server/src/main/java/org/keycloak/quickstart/OAuth2ResourceServerSecurityConfiguration.java`): CONFIG
- **keycloak-man** (`extension/extend-account-console/src/main/resources/theme/keycloak-man/account/src/package.json`): MODULE
- **vite-project** (`extension/extend-account-console-node/package.json`): MODULE
- **MyPage** (`extension/extend-account-console-node/src/MyPage.tsx`): UI_COMPONENT
- **PageNav** (`extension/extend-account-console-node/src/PageNav.tsx`): UI_COMPONENT (deps: ApplicationsRoute, DeviceActivityRoute, GroupsRoute, LinkedAccountsRoute, MyPageRoute, PersonalInfoRoute, ResourcesRoute, RootRoute, SigningInRoute)
- **DeviceActivityRoute** (`extension/extend-account-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyPage)
- **LinkedAccountsRoute** (`extension/extend-account-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyPage)
- **SigningInRoute** (`extension/extend-account-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyPage)
- **ApplicationsRoute** (`extension/extend-account-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyPage)
- **GroupsRoute** (`extension/extend-account-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyPage)
- **ResourcesRoute** (`extension/extend-account-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyPage)
- **PersonalInfoRoute** (`extension/extend-account-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyPage)
- **MyPageRoute** (`extension/extend-account-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyPage)
- **RootRoute** (`extension/extend-account-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyPage)
- **vite-project** (`extension/extend-admin-console-node/package.json`): MODULE
- **MyComponent** (`extension/extend-admin-console-node/src/MyComponent.tsx`): UI_COMPONENT
- **PageNav** (`extension/extend-admin-console-node/src/PageNav.tsx`): UI_COMPONENT (deps: ClientsSectionRoute, RootRoute)
- **ClientsSectionRoute** (`extension/extend-admin-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyComponent)
- **RootRoute** (`extension/extend-admin-console-node/src/routes.tsx`): UI_COMPONENT (deps: MyComponent)
- **spa** (`js/spa/package.json`): MODULE
- **docker-compose** (`ldap/389ds-ppolicy/docker-compose.yml`): module
- **docker-compose** (`ldap/openldap-ppolicy/docker-compose.yml`): module
- **keycloak-resource-server** (`nodejs/resource-server/package.json`): MODULE
- **GET_public** (`nodejs/resource-server/app.js`): API_ROUTE
- **GET_secured** (`nodejs/resource-server/app.js`): API_ROUTE
- **GET_admin** (`nodejs/resource-server/app.js`): API_ROUTE
- **docker-compose** (`proxy/haproxy/passthrough/docker-compose.yaml`): module
- **docker-compose** (`proxy/haproxy/reencrypt/docker-compose.yaml`): module
- **docker-compose** (`proxy/traefik/passthrough/docker-compose.yaml`): module
- **keycloak** (`proxy/traefik/passthrough/keycloak.yaml`): module
- **traefik** (`proxy/traefik/passthrough/traefik.yaml`): module
- **docker-compose** (`proxy/traefik/reencrypt/docker-compose.yaml`): module
- **keycloak** (`proxy/traefik/reencrypt/keycloak.yaml`): module
- **traefik** (`proxy/traefik/reencrypt/traefik.yaml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `D` (62.56/100)
- **Technical Debt Score**: 37.44
- **Estimated Remediation Effort**: 1197.91h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 75.00 | 0.20 | avg_cc=1.26, max_cc=7, duplication=72.74%, dead_code=0 |
| Dependency Health | `A` | 95.09 | 0.15 | dependencies=917, outdated=0, vulnerable=90, has_lockfile=True |
| Maintainability | `B` | 89.00 | 0.15 | avg_cognitive=0.67, max_cognitive=9, fitness_violations=1, oversized_files=1 |
| Pipeline Health | `D` | 63.00 | 0.15 | workflows=6, operational_antipatterns=14, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=1129, secrets=8, pipeline_security_findings=12 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (72.74) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 917 | **Vulnerabilities**: 1129 | **Secrets**: 8

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22rm-wp4x-v5cx`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22rm-wp4x-v5cx`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22rm-wp4x-v5cx`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-22rm-wp4x-v5cx`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-237q-6hjp-pchq`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-237q-6hjp-pchq`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-237q-6hjp-pchq`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-237q-6hjp-pchq`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27gp-8389-hm4w`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27gp-8389-hm4w`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27gp-8389-hm4w`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27gp-8389-hm4w`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27xj-rqx5-2255`** `com.fasterxml.jackson.core:jackson-databind` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-288c-cq4h-88gq`** `com.fasterxml.jackson.core:jackson-databind` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2935-2wfm-hhpv`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2935-2wfm-hhpv`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2935-2wfm-hhpv`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2935-2wfm-hhpv`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2cww-fgmg-4jqc`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2cww-fgmg-4jqc`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2cww-fgmg-4jqc`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2cww-fgmg-4jqc`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `@remix-run/router` `1.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `@remix-run/router` `1.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `react-router` `6.30.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `react-router` `6.30.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2w69-qvjg-hvjx`** `@remix-run/router` `1.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2w69-qvjg-hvjx`** `@remix-run/router` `1.23.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-32h4-44jj-c5vx`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-32h4-44jj-c5vx`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-32h4-44jj-c5vx`** `org.keycloak:keycloak-services` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `extension/action-token-authenticator/src/main/webapp/submit-back.jsp:9` (`String secret = "aSqz***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `extension/action-token-required-action/src/main/webapp/submit-back.jsp:9` (`String secret = "aSqz***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `extension/user-storage-jpa/src/test/resources/quickstart-realm.json:11` (`"privateKey": "MIIC***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `extension/user-storage-jpa/src/test/resources/quickstart-realm.json:12` (`"publicKey": "MIGf***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `extension/user-storage-simple/src/test/resources/quickstart-realm.json:11` (`"privateKey": "MIIC***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `extension/user-storage-simple/src/test/resources/quickstart-realm.json:12` (`"publicKey": "MIGf***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `jakarta/servlet-saml-service-provider/config/realm-import.json:54` (`"saml.signing.private.key": "MIIE***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `jakarta/servlet-saml-service-provider/src/test/resources/quickstart-realm.json:54` (`"saml.signing.private.key": "MIIE***REDACTED***",`)

### Inventory Sample
- `com.fasterxml.jackson.core:jackson-core` `*` (Maven, `jakarta/servlet-authz-client/pom.xml`)
- `com.fasterxml.jackson.core:jackson-databind` `*` (Maven, `jakarta/servlet-authz-client/pom.xml`)
- `jakarta.servlet.jsp.jstl:jakarta.servlet.jsp.jstl-api` `3.0.0` (Maven, `jakarta/servlet-saml-service-provider/pom.xml`)
- `jakarta.servlet:jakarta.servlet-api` `6.0.0` (Maven, `jakarta/servlet-authz-client/pom.xml`)
- `jakarta.servlet:jakarta.servlet-api` `6.0.0` (Maven, `jakarta/servlet-saml-service-provider/pom.xml`)
- `jakarta.ws.rs:jakarta.ws.rs-api` `*` (Maven, `jakarta/jaxrs-resource-server/pom.xml`)
- `javax.xml.bind:jaxb-api` `*` (Maven, `extension/action-token-authenticator/pom.xml`)
- `javax.xml.bind:jaxb-api` `*` (Maven, `extension/action-token-required-action/pom.xml`)
- `javax.xml.bind:jaxb-api` `*` (Maven, `extension/event-listener-sysout/pom.xml`)
- `javax.xml.bind:jaxb-api` `*` (Maven, `extension/event-store-mem/pom.xml`)
- `javax.xml.bind:jaxb-api` `*` (Maven, `extension/user-storage-jpa/pom.xml`)
- `javax.xml.bind:jaxb-api` `*` (Maven, `extension/user-storage-simple/pom.xml`)
- `org.hamcrest:hamcrest-all` `*` (Maven, `extension/action-token-authenticator/pom.xml`)
- `org.hamcrest:hamcrest-all` `*` (Maven, `extension/action-token-required-action/pom.xml`)
- `org.hamcrest:hamcrest-all` `*` (Maven, `extension/event-listener-sysout/pom.xml`)
- `org.hamcrest:hamcrest-all` `*` (Maven, `extension/event-store-mem/pom.xml`)
- `org.jboss.arquillian.extension:arquillian-drone-webdriver` `*` (Maven, `jakarta/servlet-authz-client/pom.xml`)
- `org.jboss.arquillian.graphene:arquillian-browser-screenshooter` `*` (Maven, `extension/action-token-authenticator/pom.xml`)
- `org.jboss.arquillian.graphene:arquillian-browser-screenshooter` `*` (Maven, `extension/action-token-required-action/pom.xml`)
- `org.jboss.arquillian.graphene:arquillian-browser-screenshooter` `*` (Maven, `extension/event-listener-sysout/pom.xml`)
- `org.jboss.arquillian.graphene:arquillian-browser-screenshooter` `*` (Maven, `extension/event-store-mem/pom.xml`)
- `org.jboss.arquillian.graphene:arquillian-browser-screenshooter` `*` (Maven, `extension/user-storage-simple/pom.xml`)
- `org.jboss.arquillian.graphene:graphene-webdriver` `*` (Maven, `extension/action-token-authenticator/pom.xml`)
- `org.jboss.arquillian.graphene:graphene-webdriver` `*` (Maven, `extension/action-token-required-action/pom.xml`)
- `org.jboss.arquillian.graphene:graphene-webdriver` `*` (Maven, `extension/event-listener-sysout/pom.xml`)
- `org.jboss.arquillian.graphene:graphene-webdriver` `*` (Maven, `extension/event-store-mem/pom.xml`)
- `org.jboss.arquillian.graphene:graphene-webdriver` `*` (Maven, `extension/extend-account-console/pom.xml`)
- `org.jboss.arquillian.graphene:graphene-webdriver` `*` (Maven, `extension/extend-admin-console-spi/pom.xml`)
- `org.jboss.arquillian.graphene:graphene-webdriver` `*` (Maven, `extension/user-storage-jpa/pom.xml`)
- `org.jboss.arquillian.graphene:graphene-webdriver` `*` (Maven, `extension/user-storage-simple/pom.xml`)
- ... (+887 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_0cff81cd_03d3_47cf_88ee_768387b98043["0cff81cd-03d3-47cf-88ee-768387b98043"]:::atlasCategory
        mod_device["device"]:::atlasCategory
        mod_ldap_389ds_ppolicy["ldap/389ds-ppolicy"]:::atlasCategory
        mod_ldap_openldap_ppolicy["ldap/openldap-ppolicy"]:::atlasCategory
        mod_nodejs_resource_server["nodejs/resource-server"]:::atlasCategory
        mod_proxy_haproxy_passthrough["proxy/haproxy/passthrough"]:::atlasCategory
        mod_proxy_haproxy_reencrypt["proxy/haproxy/reencrypt"]:::atlasCategory
        mod_proxy_traefik_passthrough["proxy/traefik/passthrough"]:::atlasCategory
        mod_proxy_traefik_reencrypt["proxy/traefik/reencrypt"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_ldap_389ds_ppolicy_Dockerfile["ldap/389ds-ppolicy/Dockerfile"]:::atlasWorkflow
        art_ldap_389ds_ppolicy_docker_compose_yml["ldap/389ds-ppolicy/docker-compose.yml"]:::atlasWorkflow
        art_ldap_openldap_ppolicy_Dockerfile["ldap/openldap-ppolicy/Dockerfile"]:::atlasWorkflow
        art_ldap_openldap_ppolicy_docker_compose_yml["ldap/openldap-ppolicy/docker-compose.yml"]:::atlasWorkflow
        art_proxy_haproxy_passthrough_docker_compose_yaml["proxy/haproxy/passthrough/docker-compose.yaml"]:::atlasWorkflow
        art_proxy_haproxy_reencrypt_docker_compose_yaml["proxy/haproxy/reencrypt/docker-compose.yaml"]:::atlasWorkflow
        art_proxy_traefik_passthrough_docker_compose_yaml["proxy/traefik/passthrough/docker-compose.yaml"]:::atlasWorkflow
        art_proxy_traefik_reencrypt_docker_compose_yaml["proxy/traefik/reencrypt/docker-compose.yaml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_update_nodejs_adapter_version_yml_update_nodejs_adapter_version["update-nodejs-adapter-version.yml#update-nodejs-adapter-version"]:::atlasJob
        job_workflow_ci_yml_tests_device["workflow-ci.yml#tests-device"]:::atlasJob
        job_workflow_ci_yml_tests_haproxy_passthrough["workflow-ci.yml#tests-haproxy-passthrough"]:::atlasJob
        job_workflow_ci_yml_tests_haproxy_reencrypt["workflow-ci.yml#tests-haproxy-reencrypt"]:::atlasJob
        job_workflow_ci_yml_tests_traefik_passthrough["workflow-ci.yml#tests-traefik-passthrough"]:::atlasJob
        job_workflow_ci_yml_tests_traefik_reencrypt["workflow-ci.yml#tests-traefik-reencrypt"]:::atlasJob
    end
    mod_0cff81cd_03d3_47cf_88ee_768387b98043 -->|PACKAGED_BY| art_ldap_389ds_ppolicy_docker_compose_yml
    mod_0cff81cd_03d3_47cf_88ee_768387b98043 -->|PACKAGED_BY| art_ldap_openldap_ppolicy_docker_compose_yml
    mod_device -->|BUILT_BY| job_workflow_ci_yml_tests_device
    mod_ldap_389ds_ppolicy -->|PACKAGED_BY| art_ldap_389ds_ppolicy_Dockerfile
    mod_ldap_389ds_ppolicy -->|PACKAGED_BY| art_ldap_389ds_ppolicy_docker_compose_yml
    mod_ldap_openldap_ppolicy -->|PACKAGED_BY| art_ldap_openldap_ppolicy_Dockerfile
    mod_ldap_openldap_ppolicy -->|PACKAGED_BY| art_ldap_openldap_ppolicy_docker_compose_yml
    mod_nodejs_resource_server -->|BUILT_BY| job_update_nodejs_adapter_version_yml_update_nodejs_adapter_version
    mod_proxy_haproxy_passthrough -->|BUILT_BY| job_workflow_ci_yml_tests_haproxy_passthrough
    mod_proxy_haproxy_passthrough -->|PACKAGED_BY| art_proxy_haproxy_passthrough_docker_compose_yaml
    mod_proxy_haproxy_reencrypt -->|BUILT_BY| job_workflow_ci_yml_tests_haproxy_reencrypt
    mod_proxy_haproxy_reencrypt -->|PACKAGED_BY| art_proxy_haproxy_reencrypt_docker_compose_yaml
    mod_proxy_traefik_passthrough -->|BUILT_BY| job_workflow_ci_yml_tests_traefik_passthrough
    mod_proxy_traefik_passthrough -->|PACKAGED_BY| art_proxy_traefik_passthrough_docker_compose_yaml
    mod_proxy_traefik_reencrypt -->|BUILT_BY| job_workflow_ci_yml_tests_traefik_reencrypt
    mod_proxy_traefik_reencrypt -->|PACKAGED_BY| art_proxy_traefik_reencrypt_docker_compose_yaml
    art_proxy_haproxy_passthrough_docker_compose_yaml -->|BUILT_BY| job_workflow_ci_yml_tests_haproxy_passthrough
    art_proxy_haproxy_reencrypt_docker_compose_yaml -->|BUILT_BY| job_workflow_ci_yml_tests_haproxy_reencrypt
    art_proxy_traefik_passthrough_docker_compose_yaml -->|BUILT_BY| job_workflow_ci_yml_tests_traefik_passthrough
    art_proxy_traefik_reencrypt_docker_compose_yaml -->|BUILT_BY| job_workflow_ci_yml_tests_traefik_reencrypt
```

- `0cff81cd-03d3-47cf-88ee-768387b98043` (code_module) --[PACKAGED_BY]--> `ldap/389ds-ppolicy/docker-compose.yml` (container)
- `0cff81cd-03d3-47cf-88ee-768387b98043` (code_module) --[PACKAGED_BY]--> `ldap/openldap-ppolicy/docker-compose.yml` (container)
- `device` (code_module) --[BUILT_BY]--> `workflow-ci.yml#tests-device` (ci_job)
- `ldap/389ds-ppolicy` (code_module) --[PACKAGED_BY]--> `ldap/389ds-ppolicy/Dockerfile` (container)
- `ldap/389ds-ppolicy` (code_module) --[PACKAGED_BY]--> `ldap/389ds-ppolicy/docker-compose.yml` (container)
- `ldap/openldap-ppolicy` (code_module) --[PACKAGED_BY]--> `ldap/openldap-ppolicy/Dockerfile` (container)
- `ldap/openldap-ppolicy` (code_module) --[PACKAGED_BY]--> `ldap/openldap-ppolicy/docker-compose.yml` (container)
- `nodejs/resource-server` (code_module) --[BUILT_BY]--> `update-nodejs-adapter-version.yml#update-nodejs-adapter-version` (ci_job)
- `proxy/haproxy/passthrough` (code_module) --[BUILT_BY]--> `workflow-ci.yml#tests-haproxy-passthrough` (ci_job)
- `proxy/haproxy/passthrough` (code_module) --[PACKAGED_BY]--> `proxy/haproxy/passthrough/docker-compose.yaml` (container)
- `proxy/haproxy/reencrypt` (code_module) --[BUILT_BY]--> `workflow-ci.yml#tests-haproxy-reencrypt` (ci_job)
- `proxy/haproxy/reencrypt` (code_module) --[PACKAGED_BY]--> `proxy/haproxy/reencrypt/docker-compose.yaml` (container)
- `proxy/traefik/passthrough` (code_module) --[BUILT_BY]--> `workflow-ci.yml#tests-traefik-passthrough` (ci_job)
- `proxy/traefik/passthrough` (code_module) --[PACKAGED_BY]--> `proxy/traefik/passthrough/docker-compose.yaml` (container)
- `proxy/traefik/reencrypt` (code_module) --[BUILT_BY]--> `workflow-ci.yml#tests-traefik-reencrypt` (ci_job)
- `proxy/traefik/reencrypt` (code_module) --[PACKAGED_BY]--> `proxy/traefik/reencrypt/docker-compose.yaml` (container)
- `proxy/haproxy/passthrough/docker-compose.yaml` (container) --[BUILT_BY]--> `workflow-ci.yml#tests-haproxy-passthrough` (ci_job)
- `proxy/haproxy/reencrypt/docker-compose.yaml` (container) --[BUILT_BY]--> `workflow-ci.yml#tests-haproxy-reencrypt` (ci_job)
- `proxy/traefik/passthrough/docker-compose.yaml` (container) --[BUILT_BY]--> `workflow-ci.yml#tests-traefik-passthrough` (ci_job)
- `proxy/traefik/reencrypt/docker-compose.yaml` (container) --[BUILT_BY]--> `workflow-ci.yml#tests-traefik-reencrypt` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — keycloak/keycloak-quickstarts
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["keycloak/keycloak-quickstarts (6 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (5 workflows · 6 jobs)"]
    direction TB
    subgraph sg_wf_0_Keycloak_Integration_CI["Keycloak Integration CI (1 jobs)"]
      direction TB
      wf_0_Keycloak_Integration_CI(["Trigger: Keycloak Integration CI"]):::atlasWorkflow
      job_0_call_ci_workflow["call-ci-workflow"]:::atlasJob
      wf_0_Keycloak_Integration_CI --> job_0_call_ci_workflow
    end
    pipeline_root --> wf_0_Keycloak_Integration_CI
    subgraph sg_wf_1_Keycloak_Integration_CI_Nightly["Keycloak Integration CI Nightly (1 jobs)"]
      direction TB
      wf_1_Keycloak_Integration_CI_Nightly(["Trigger: Keycloak Integration CI Nightly"]):::atlasWorkflow
      job_1_call_ci_workflow["call-ci-workflow"]:::atlasJob
      wf_1_Keycloak_Integration_CI_Nightly --> job_1_call_ci_workflow
    end
    pipeline_root --> wf_1_Keycloak_Integration_CI_Nightly
    subgraph sg_wf_2_Scheduled_workflows["Scheduled workflows (2 jobs)"]
      direction TB
      wf_2_Scheduled_workflows(["Trigger: Scheduled workflows"]):::atlasWorkflow
      job_2_run_ci["run-ci"]:::atlasJob
      job_2_run_nightly_ci["run-nightly-ci"]:::atlasJob
      wf_2_Scheduled_workflows --> job_2_run_ci
      wf_2_Scheduled_workflows --> job_2_run_nightly_ci
    end
    pipeline_root --> wf_2_Scheduled_workflows
    subgraph sg_wf_3_Update_Keycloak_Client_Version["Update Keycloak Client Version (1 jobs)"]
      direction TB
      wf_3_Update_Keycloak_Client_Version(["Trigger: Update Keycloak Client Version"]):::atlasWorkflow
      job_3_update_keycloak_version["update-keycloak-version"]:::atlasJob
      wf_3_Update_Keycloak_Client_Version --> job_3_update_keycloak_version
    end
    pipeline_root --> wf_3_Update_Keycloak_Client_Version
    subgraph sg_wf_4_Update_Node_js_Adapter_Version["Update Node.js Adapter Version (1 jobs)"]
      direction TB
      wf_4_Update_Node_js_Adapter_Version(["Trigger: Update Node.js Adapter Version"]):::atlasWorkflow
      job_4_update_nodejs_adapter_version["update-nodejs-adapter-version"]:::atlasJob
      wf_4_Update_Node_js_Adapter_Version --> job_4_update_nodejs_adapter_version
    end
    pipeline_root --> wf_4_Update_Node_js_Adapter_Version
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (1 workflows · 10 jobs)"]
    direction TB
    subgraph sg_wf_5_Reusable_Keycloak_Integration_CI["Reusable Keycloak Integration CI (10 jobs)"]
      direction TB
      wf_5_Reusable_Keycloak_Integration_CI(["Trigger: Reusable Keycloak Integration CI"]):::atlasWorkflow
      job_5_tests["tests"]:::atlasJob
      job_5_tests_spring["tests-spring"]:::atlasJob
      job_5_tests_nodejs["tests-nodejs"]:::atlasJob
      wf_5_Reusable_Keycloak_Integration_CI --> job_5_tests
      wf_5_Reusable_Keycloak_Integration_CI --> job_5_tests_spring
      wf_5_Reusable_Keycloak_Integration_CI --> job_5_tests_nodejs
    end
    pipeline_root --> wf_5_Reusable_Keycloak_Integration_CI
  end
```
