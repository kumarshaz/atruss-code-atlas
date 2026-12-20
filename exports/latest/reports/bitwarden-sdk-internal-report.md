---
title: Architecture — bitwarden/sdk-internal
description: Arc42 and Pipeline report for bitwarden/sdk-internal
---

# Repository Architecture Analysis: bitwarden/sdk-internal

## Metadata
- **SHA**: `69320d32075c0dc27a893e35ecaecbc7671b3e7e`
- **Primary Ecosystem**: Rust

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.13
- **avg_cyclomatic_complexity**: 3.35
- **component_count**: 258
- **dead_code_count**: 7
- **dead_code_symbols**: 7 entry(ies)
- **duplication_pct**: 4.26
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 2115
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Rust Cargo
- **import_edges**: 100 entry(ies)
- **loc**: 353498
- **max_cognitive_complexity**: 19
- **max_cyclomatic_complexity**: 27
- **sloc**: 259243
- **test_file_count**: 252

# Architecture: bitwarden/sdk-internal

## Context
- **Repository**: `bitwarden/sdk-internal`
- **SHA**: `69320d32075c0dc27a893e35ecaecbc7671b3e7e`
- **Ecosystem**: Rust
- **Framework**: Rust Cargo

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — bitwarden/sdk-internal
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["bitwarden/sdk-internal (258 components)"]):::atlasRoot
    subgraph sg_dir_0_crates["crates (132)"]
      direction TB
      dir_0_crates["crates (132)"]:::atlasCategory
      sub_0_0_bitwarden_api_api["bitwarden-api-api (116)"]:::atlasWorkflow
      dir_0_crates --> sub_0_0_bitwarden_api_api
      sub_0_1_bitwarden_access_token_crypto["bitwarden-access-token-crypto (8)"]:::atlasWorkflow
      dir_0_crates --> sub_0_1_bitwarden_access_token_crypto
      sub_0_2_bitwarden_access_token["bitwarden-access-token (6)"]:::atlasWorkflow
      dir_0_crates --> sub_0_2_bitwarden_access_token
      sub_0_more["+1 more submodules (2)"]:::atlasMore
      dir_0_crates --> sub_0_more
    end
    repo_root --> dir_0_crates
    subgraph sg_dir_1_bitwarden_license["bitwarden_license (120)"]
      direction TB
      dir_1_bitwarden_license["bitwarden_license (120)"]:::atlasCategory
      sub_1_0_bitwarden_access_connector["bitwarden-access-connector (51)"]:::atlasWorkflow
      dir_1_bitwarden_license --> sub_1_0_bitwarden_access_connector
      sub_1_1_bitwarden_pam["bitwarden-pam (34)"]:::atlasWorkflow
      dir_1_bitwarden_license --> sub_1_1_bitwarden_pam
      sub_1_2_bitwarden_sm["bitwarden-sm (21)"]:::atlasWorkflow
      dir_1_bitwarden_license --> sub_1_2_bitwarden_sm
      sub_1_more["+4 more submodules (14)"]:::atlasMore
      dir_1_bitwarden_license --> sub_1_more
    end
    repo_root --> dir_1_bitwarden_license
    dir_2_e2e["e2e (6)"]:::atlasCategory
    repo_root --> dir_2_e2e
```

## Component Details

Showing top 60 representative components out of 258 across 3 module group(s):

- **Module `crates`** (132 components — module: 130, MODULE: 2)
- **Module `bitwarden_license`** (120 components — module: 120)
- **Module `e2e`** (6 components — DATA_ACCESS_LAYER: 5, MODULE: 1)

- **MasterPasswordUnlockAndAuthenticationDataModel** (`e2e/wasm/server-emulator/dto/key-rotation.ts`): DATA_ACCESS_LAYER (deps: KdfModel, MasterPasswordAuthenticationDataModel, MasterPasswordUnlockDataModel)
- **MasterPasswordAuthenticationDataModel** (`e2e/wasm/server-emulator/dto/master-password.ts`): DATA_ACCESS_LAYER (deps: KdfModel)
- **MasterPasswordUnlockDataModel** (`e2e/wasm/server-emulator/dto/master-password.ts`): DATA_ACCESS_LAYER (deps: KdfModel)
- **@bitwarden/commercial-sdk-internal** (`crates/bitwarden-wasm-internal/bitwarden_license/npm/package.json`): MODULE
- **@bitwarden/sdk-internal** (`crates/bitwarden-wasm-internal/npm/package.json`): MODULE
- **KdfModel** (`e2e/wasm/server-emulator/dto/kdf.ts`): DATA_ACCESS_LAYER
- **TestRepository** (`e2e/wasm/client-emulator/local-state.ts`): DATA_ACCESS_LAYER
- **accept_organization_invite_link_request_model** (`crates/bitwarden-api-api/src/models/accept_organization_invite_link_request_model.rs`): module
- **access_approval_mode** (`crates/bitwarden-api-api/src/models/access_approval_mode.rs`): module
- **access_audit_event_response_model** (`crates/bitwarden-api-api/src/models/access_audit_event_response_model.rs`): module
- **access_audit_event_response_model_list_response_model** (`crates/bitwarden-api-api/src/models/access_audit_event_response_model_list_response_model.rs`): module
- **access_audit_item_response_model** (`crates/bitwarden-api-api/src/models/access_audit_item_response_model.rs`): module
- **access_audit_item_response_model_list_response_model** (`crates/bitwarden-api-api/src/models/access_audit_item_response_model_list_response_model.rs`): module
- **access_connector_flow** (`bitwarden_license/bitwarden-access-connector/tests/access_connector_flow.rs`): module
- **access_decider_kind** (`crates/bitwarden-api-api/src/models/access_decider_kind.rs`): module
- **access_decision_request_model** (`crates/bitwarden-api-api/src/models/access_decision_request_model.rs`): module
- **access_decision_verdict** (`crates/bitwarden-api-api/src/models/access_decision_verdict.rs`): module
- **access_lease_extension_request_model** (`crates/bitwarden-api-api/src/models/access_lease_extension_request_model.rs`): module
- **access_lease_response_model** (`crates/bitwarden-api-api/src/models/access_lease_response_model.rs`): module
- **access_lease_response_model_list_response_model** (`crates/bitwarden-api-api/src/models/access_lease_response_model_list_response_model.rs`): module
- **access_lease_revoke_request_model** (`crates/bitwarden-api-api/src/models/access_lease_revoke_request_model.rs`): module
- **access_lease_status** (`crates/bitwarden-api-api/src/models/access_lease_status.rs`): module
- **access_policies_api** (`crates/bitwarden-api-api/src/apis/access_policies_api.rs`): module
- **access_policy_request** (`crates/bitwarden-api-api/src/models/access_policy_request.rs`): module
- **access_pre_check_response_model** (`crates/bitwarden-api-api/src/models/access_pre_check_response_model.rs`): module
- **access_request_create_request_model** (`crates/bitwarden-api-api/src/models/access_request_create_request_model.rs`): module
- **access_request_decision_response_model** (`crates/bitwarden-api-api/src/models/access_request_decision_response_model.rs`): module
- **access_request_details_response_model** (`crates/bitwarden-api-api/src/models/access_request_details_response_model.rs`): module
- **access_request_details_response_model_list_response_model** (`crates/bitwarden-api-api/src/models/access_request_details_response_model_list_response_model.rs`): module
- **access_request_history_page_response_model** (`crates/bitwarden-api-api/src/models/access_request_history_page_response_model.rs`): module
- **access_request_history_requester_response_model** (`crates/bitwarden-api-api/src/models/access_request_history_requester_response_model.rs`): module
- **access_request_result_response_model** (`crates/bitwarden-api-api/src/models/access_request_result_response_model.rs`): module
- **access_request_revoke_request_model** (`crates/bitwarden-api-api/src/models/access_request_revoke_request_model.rs`): module
- **access_request_status** (`crates/bitwarden-api-api/src/models/access_request_status.rs`): module
- **access_requests_api** (`crates/bitwarden-api-api/src/apis/access_requests_api.rs`): module
- **access_rule_request_model** (`crates/bitwarden-api-api/src/models/access_rule_request_model.rs`): module
- **access_rule_response_model** (`crates/bitwarden-api-api/src/models/access_rule_response_model.rs`): module
- **access_rule_response_model_list_response_model** (`crates/bitwarden-api-api/src/models/access_rule_response_model_list_response_model.rs`): module
- **access_rules_api** (`crates/bitwarden-api-api/src/apis/access_rules_api.rs`): module
- **access_token** (`crates/bitwarden-access-token-crypto/examples/access_token.rs`): module
- **access_token_create_request_model** (`crates/bitwarden-api-api/src/models/access_token_create_request_model.rs`): module
- **access_token_creation_response_model** (`crates/bitwarden-api-api/src/models/access_token_creation_response_model.rs`): module
- **access_token_response_model** (`crates/bitwarden-api-api/src/models/access_token_response_model.rs`): module
- **account_billing_v_next_api** (`crates/bitwarden-api-api/src/apis/account_billing_v_next_api.rs`): module
- **accounts_api** (`crates/bitwarden-api-api/src/apis/accounts_api.rs`): module
- **accounts_billing_api** (`crates/bitwarden-api-api/src/apis/accounts_billing_api.rs`): module
- **accounts_key_management_api** (`crates/bitwarden-api-api/src/apis/accounts_key_management_api.rs`): module
- **actions** (`bitwarden_license/bitwarden-pam/src/rotation/actions.rs`): module
- **active_directory_integration** (`bitwarden_license/bitwarden-access-connector/tests/active_directory_integration.rs`): module
- **audit_api** (`crates/bitwarden-api-api/src/apis/audit_api.rs`): module
- **auth_requests_api** (`crates/bitwarden-api-api/src/apis/auth_requests_api.rs`): module
- **cipher** (`bitwarden_license/bitwarden-access-connector/src/executor/rotation/cipher.rs`): module
- **cipher** (`bitwarden_license/bitwarden-access-connector/tests/e2e/cipher.rs`): module
- **cipher** (`bitwarden_license/bitwarden-pam/src/rotation/cipher.rs`): module
- **cipher_lease_api** (`crates/bitwarden-api-api/src/apis/cipher_lease_api.rs`): module
- **ciphers_api** (`crates/bitwarden-api-api/src/apis/ciphers_api.rs`): module
- **claim** (`bitwarden_license/bitwarden-pam/src/rotation/claim.rs`): module
- **classify** (`bitwarden_license/bitwarden-access-connector/src/integrations/active_directory/classify.rs`): module
- **cli** (`bitwarden_license/bitwarden-access-connector/src/cli.rs`): module
- **cli_exit_codes** (`bitwarden_license/bitwarden-access-connector/tests/cli_exit_codes.rs`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (48.70/100)
- **Technical Debt Score**: 51.30
- **Estimated Remediation Effort**: 1168.43h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `D` | 60.21 | 0.20 | avg_cc=3.35, max_cc=27, duplication=4.26%, dead_code=7 |
| Dependency Health | `A` | 95.42 | 0.15 | dependencies=2367, outdated=0, vulnerable=217, has_lockfile=True |
| Maintainability | `C` | 79.00 | 0.15 | avg_cognitive=2.13, max_cognitive=19, fitness_violations=1, oversized_files=3 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=26, operational_antipatterns=53, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=795, secrets=118, pipeline_security_findings=52 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (27.0) exceeds policy threshold (20.0).

### Workspace Packages
- **bitwarden-access-connector** (`bitwarden_license/bitwarden-access-connector`, rust, cargo) -> internal deps: `bitwarden-access-token, bitwarden-api-api, bitwarden-api-base, bitwarden-commercial-marker, bitwarden-core, bitwarden-crypto, bitwarden-encoding, bitwarden-generators, bitwarden-pam, bitwarden-pam-sealed, bitwarden-sensitive-value, bitwarden-state, bitwarden-test, bitwarden-threading, bitwarden-vault`
- **bitwarden-commercial-marker** (`bitwarden_license/bitwarden-commercial-marker`, rust, cargo)
- **bitwarden-commercial-vault** (`bitwarden_license/bitwarden-commercial-vault`, rust, cargo) -> internal deps: `bitwarden-commercial-marker, bitwarden-core, bitwarden-ffi`
- **bitwarden-organization-device-approvals** (`bitwarden_license/bitwarden-organization-device-approvals`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-commercial-marker, bitwarden-core, bitwarden-crypto, bitwarden-encoding, bitwarden-error, bitwarden-ffi, bitwarden-organization-account-recovery, bitwarden-organization-crypto, bitwarden-organizations, bitwarden-uuid`
- **bitwarden-pam** (`bitwarden_license/bitwarden-pam`, rust, cargo) -> internal deps: `bitwarden-access-token, bitwarden-api-api, bitwarden-collections, bitwarden-commercial-marker, bitwarden-core, bitwarden-crypto, bitwarden-error, bitwarden-ffi, bitwarden-generators, bitwarden-pam-sealed, bitwarden-sensitive-value, bitwarden-uuid, bitwarden-vault`
- **bitwarden-pam-sealed** (`bitwarden_license/bitwarden-pam-sealed`, rust, cargo) -> internal deps: `bitwarden-commercial-marker, bitwarden-crypto, bitwarden-encoding, bitwarden-generators`
- **bitwarden-sm** (`bitwarden_license/bitwarden-sm`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-auth, bitwarden-commercial-marker, bitwarden-core, bitwarden-crypto, bitwarden-generators`
- **bitwarden-access-token** (`crates/bitwarden-access-token`, rust, cargo) -> internal deps: `bitwarden-access-token-crypto, bitwarden-crypto, bitwarden-encoding, bitwarden-sensitive-value`
- **bitwarden-access-token-crypto** (`crates/bitwarden-access-token-crypto`, rust, cargo) -> internal deps: `bitwarden-crypto, bitwarden-encoding, bitwarden-random`
- **bitwarden-api-api** (`crates/bitwarden-api-api`, rust, cargo) -> internal deps: `bitwarden-api-base`
- **bitwarden-api-base** (`crates/bitwarden-api-base`, rust, cargo) -> internal deps: `bitwarden-uniffi-error`
- **bitwarden-api-identity** (`crates/bitwarden-api-identity`, rust, cargo) -> internal deps: `bitwarden-api-base`
- **bitwarden-api-key-connector** (`crates/bitwarden-api-key-connector`, rust, cargo) -> internal deps: `bitwarden-api-base`
- **bitwarden-auth** (`crates/bitwarden-auth`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-api-identity, bitwarden-api-key-connector, bitwarden-core, bitwarden-crypto, bitwarden-encoding, bitwarden-error, bitwarden-ffi, bitwarden-policies, bitwarden-state, bitwarden-test`
- **bitwarden-autotype** (`crates/bitwarden-autotype`, rust, cargo) -> internal deps: `bitwarden-ffi, bitwarden-ipc, bitwarden-threading`
- **bitwarden-cli** (`crates/bitwarden-cli`, rust, cargo)
- **bitwarden-collections** (`crates/bitwarden-collections`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-core, bitwarden-crypto, bitwarden-error, bitwarden-ffi, bitwarden-uuid`
- **bitwarden-core** (`crates/bitwarden-core`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-api-base, bitwarden-api-identity, bitwarden-api-key-connector, bitwarden-core-macro, bitwarden-crypto, bitwarden-encoding, bitwarden-error, bitwarden-ffi, bitwarden-logging, bitwarden-managed-settings-types, bitwarden-random, bitwarden-state, bitwarden-state-bridge-macro, bitwarden-test, bitwarden-threading, bitwarden-uniffi-error, bitwarden-uuid`
- **bitwarden-core-macro** (`crates/bitwarden-core-macro`, rust, cargo)
- **bitwarden-crypto** (`crates/bitwarden-crypto`, rust, cargo) -> internal deps: `bitwarden-api-key-connector, bitwarden-crypto-primitives, bitwarden-encoding, bitwarden-error, bitwarden-ffi, bitwarden-logging, bitwarden-random, bitwarden-sensitive-value, bitwarden-uniffi-error, bitwarden-uuid`
- **bitwarden-crypto-cipher-suite** (`crates/bitwarden-crypto-cipher-suite`, rust, cargo) -> internal deps: `bitwarden-core, bitwarden-crypto, bitwarden-ffi`
- **bitwarden-crypto-primitives** (`crates/bitwarden-crypto-primitives`, rust, cargo) -> internal deps: `bitwarden-encoding`
- **bitwarden-crypto-sync-handler** (`crates/bitwarden-crypto-sync-handler`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-core, bitwarden-crypto, bitwarden-encrypted-migrator, bitwarden-error, bitwarden-ffi, bitwarden-sync`
- **bitwarden-emergency-access** (`crates/bitwarden-emergency-access`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-core, bitwarden-crypto, bitwarden-encoding, bitwarden-error, bitwarden-ffi, bitwarden-policies, bitwarden-uuid, bitwarden-vault`
- **bitwarden-encoding** (`crates/bitwarden-encoding`, rust, cargo) -> internal deps: `bitwarden-ffi, bitwarden-uniffi-error`
- **bitwarden-encrypted-migrator** (`crates/bitwarden-encrypted-migrator`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-core, bitwarden-crypto, bitwarden-ffi, bitwarden-organization-account-recovery, bitwarden-organizations, bitwarden-sensitive-value, bitwarden-state, bitwarden-test, bitwarden-threading`
- **bitwarden-error** (`crates/bitwarden-error`, rust, cargo) -> internal deps: `bitwarden-error-macro`
- **bitwarden-error-macro** (`crates/bitwarden-error-macro`, rust, cargo)
- **bitwarden-exporters** (`crates/bitwarden-exporters`, rust, cargo) -> internal deps: `bitwarden-collections, bitwarden-core, bitwarden-crypto, bitwarden-crypto-primitives, bitwarden-encoding, bitwarden-error, bitwarden-ffi, bitwarden-fido, bitwarden-ssh, bitwarden-vault`
- **bitwarden-ffi** (`crates/bitwarden-ffi`, rust, cargo) -> internal deps: `bitwarden-error, bitwarden-ffi-macro`
- **bitwarden-ffi-macro** (`crates/bitwarden-ffi-macro`, rust, cargo)
- **bitwarden-fido** (`crates/bitwarden-fido`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-core, bitwarden-crypto, bitwarden-crypto-primitives, bitwarden-encoding, bitwarden-random, bitwarden-vault`
- **bitwarden-generators** (`crates/bitwarden-generators`, rust, cargo) -> internal deps: `bitwarden-api-base, bitwarden-core, bitwarden-crypto, bitwarden-error, bitwarden-ffi, bitwarden-random`
- **bitwarden-importers** (`crates/bitwarden-importers`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-api-base, bitwarden-collections, bitwarden-core, bitwarden-crypto, bitwarden-crypto-primitives, bitwarden-error, bitwarden-exporters, bitwarden-ffi, bitwarden-random, bitwarden-ssh, bitwarden-threading, bitwarden-vault`
- **bitwarden-ipc** (`crates/bitwarden-ipc`, rust, cargo) -> internal deps: `bitwarden-error, bitwarden-ffi, bitwarden-random, bitwarden-threading`
- **bitwarden-logging** (`crates/bitwarden-logging`, rust, cargo) -> internal deps: `bitwarden-ffi, bitwarden-ipc, bitwarden-logging-macro, bitwarden-threading`
- **bitwarden-logging-macro** (`crates/bitwarden-logging-macro`, rust, cargo)
- **bitwarden-managed-settings** (`crates/bitwarden-managed-settings`, rust, cargo) -> internal deps: `bitwarden-core, bitwarden-ffi, bitwarden-managed-settings-types`
- **bitwarden-managed-settings-types** (`crates/bitwarden-managed-settings-types`, rust, cargo) -> internal deps: `bitwarden-error, bitwarden-ffi`
- **bitwarden-member-administration** (`crates/bitwarden-member-administration`, rust, cargo) -> internal deps: `bitwarden-api-api, bitwarden-core, bitwarden-error, bitwarden-ffi, bitwarden-organizations`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2367 | **Vulnerabilities**: 795 | **Secrets**: 118

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjx-qc3c-rqvc`** `rustls` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3924-r96c-gp9w`** `minimatch` `11.0.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-423w-p2w9-r7vq`** `aes-gcm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/keyed_login.json:6` (`"key": "2.lG***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/keyed_login.json:8` (`"password": "2.2s***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/keyed_login.json:25` (`"password": "2.eS***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/keyed_login_with_attachment.json:6` (`"key": "2.vm***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/keyed_login_with_attachment.json:16` (`"key": "2.kB***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/keyed_login_with_attachment.json:18` (`"password": "2.V2***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/keyed_login_with_attachment.json:35` (`"password": "2.S3***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/keyless_login.json:5` (`"password": "2.GQ***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/keyless_login.json:21` (`"password": "2.rM***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-access-connector/tests/fixtures/ciphers/restricted_login.json:6` (`"key": "2.lG***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/keyed_login.json:6` (`"key": "2.lG***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/keyed_login.json:8` (`"password": "2.2s***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/keyed_login.json:25` (`"password": "2.eS***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/keyed_login_with_attachment.json:6` (`"key": "2.vm***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/keyed_login_with_attachment.json:16` (`"key": "2.kB***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/keyed_login_with_attachment.json:18` (`"password": "2.V2***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/keyed_login_with_attachment.json:35` (`"password": "2.S3***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/keyless_login.json:5` (`"password": "2.GQ***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/keyless_login.json:21` (`"password": "2.rM***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-pam/tests/fixtures/ciphers/restricted_login.json:6` (`"key": "2.lG***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-sm/src/client_secrets.rs:153` (`"key":"2.pM***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-sm/src/client_secrets.rs:166` (`"key":"2.pM***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `bitwarden_license/bitwarden-sm/src/client_secrets.rs:180` (`access_token: "0.ec***REDACTED***".into(),`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `crates/bitwarden-api-base/tests/fixtures/client_certificate/p256-other.key:1` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `crates/bitwarden-api-base/tests/fixtures/client_certificate/p256.key:1` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `crates/bitwarden-api-base/tests/fixtures/client_certificate/p384.key:1` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `crates/bitwarden-api-base/tests/fixtures/client_certificate/rsa.key:1` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-auth/src/login/api/send_login_request.rs:164` (`"Key": "2.Q/***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-auth/src/login/api/send_login_request.rs:165` (`"PrivateKey": "2.pM***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-auth/src/login/api/send_login_request.rs:179` (`"MasterKeyEncryptedUserKey": "2.Q/***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-auth/src/login/models/webauthn_prf_user_decryption_option.rs:46` (`encrypted_private_key: "2.fk***REDACTED***".parse().unwrap(),`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-auth/src/login/models/webauthn_prf_user_decryption_option.rs:47` (`encrypted_user_key: "4.DM***REDACTED***".parse().unwrap(),`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-auth/src/login/models/webauthn_prf_user_decryption_option.rs:63` (`encrypted_private_key: "2.fk***REDACTED***".parse().unwrap(),`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-auth/src/login/models/webauthn_prf_user_decryption_option.rs:64` (`encrypted_user_key: "4.DM***REDACTED***".parse().unwrap(),`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-core/src/auth/access_token.rs:96` (`let access_token = "0.ec***REDACTED***";`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-core/src/auth/auth_request.rs:168` (`let user_key = "2.Q/***REDACTED***".parse().unwrap();`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-core/src/auth/auth_request.rs:169` (`let private_key ="2.yN***REDACTED***".parse().unwrap();`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-core/src/auth/auth_request.rs:199` (`let private_key = "MIIE***REDACTED***".parse()`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-core/src/auth/auth_request.rs:202` (`let enc_user_key = "4.dx***REDACTED***".parse().unwrap();`)
- **[HIGH] `ATRUSS-SEC-005`** at `crates/bitwarden-core/src/auth/auth_request.rs:259` (`let user_key = "2.Q/***REDACTED***".parse().unwrap();`)

### Inventory Sample
- `androidx.activity:activity-compose` `1.13.0` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `androidx.biometric:biometric` `1.1.0` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `androidx.compose.material3:material3` `*` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `androidx.compose.ui:ui` `*` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `androidx.compose.ui:ui-graphics` `*` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `androidx.compose.ui:ui-test-manifest` `*` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `androidx.compose.ui:ui-tooling` `*` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `androidx.compose.ui:ui-tooling-preview` `*` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `androidx.core:core-ktx` `1.19.1` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `androidx.core:core-ktx` `1.19.1` (Maven, `crates/bitwarden-uniffi/kotlin/sdk/build.gradle`)
- `androidx.lifecycle:lifecycle-runtime-ktx` `2.11.0` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `io.ktor:ktor-client-cio` `3.6.1` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `io.ktor:ktor-client-content-negotiation` `3.6.1` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `io.ktor:ktor-client-core` `3.6.1` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `io.ktor:ktor-serialization-kotlinx-json` `3.6.1` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `junit:junit` `4.13.2` (Maven, `crates/bitwarden-uniffi/kotlin/app/build.gradle`)
- `junit:junit` `4.13.2` (Maven, `crates/bitwarden-uniffi/kotlin/sdk/build.gradle`)
- `junit:junit` `4.13.2` (Maven, `e2e/kotlin/build.gradle`)
- `net.java.dev.jna:jna` `*` (Maven, `crates/bitwarden-uniffi/kotlin/sdk/build.gradle`)
- `net.java.dev.jna:jna` `5.19.1` (Maven, `e2e/kotlin/build.gradle`)
- `org.jetbrains.kotlinx:kotlinx-coroutines-android` `1.11.0` (Maven, `crates/bitwarden-uniffi/kotlin/sdk/build.gradle`)
- `org.jetbrains.kotlinx:kotlinx-coroutines-core` `1.11.0` (Maven, `e2e/kotlin/build.gradle`)
- `aes` `*` (cargo, `crates/bitwarden-crypto-primitives/Cargo.toml`)
- `aes-gcm` `*` (cargo, `crates/bitwarden-crypto-primitives/Cargo.toml`)
- `anyhow` `*` (cargo, `bitwarden_license/bitwarden-access-connector/Cargo.toml`)
- `anyhow` `1.0` (cargo, `crates/bitwarden-uniffi-error/Cargo.toml`)
- `argon2` `0.6.0` (cargo, `crates/bitwarden-crypto-primitives/Cargo.toml`)
- `async-trait` `*` (cargo, `bitwarden_license/bitwarden-access-connector/Cargo.toml`)
- `async-trait` `*` (cargo, `crates/bitwarden-api-api/Cargo.toml`)
- `async-trait` `*` (cargo, `crates/bitwarden-api-identity/Cargo.toml`)
- ... (+2337 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_bitwarden_license_bitwarden_access_connector["bitwarden_license/bitwarden-access-connector"]:::atlasCategory
        mod_crates_bitwarden_api_api["crates/bitwarden-api-api"]:::atlasCategory
        mod_crates_bitwarden_api_identity["crates/bitwarden-api-identity"]:::atlasCategory
        mod_crates_bitwarden_uniffi["crates/bitwarden-uniffi"]:::atlasCategory
        mod_crates_bitwarden_uniffi_kotlin["crates/bitwarden-uniffi/kotlin"]:::atlasCategory
        mod_crates_bitwarden_uniffi_kotlin_app["crates/bitwarden-uniffi/kotlin/app"]:::atlasCategory
        mod_crates_bitwarden_uniffi_kotlin_sdk["crates/bitwarden-uniffi/kotlin/sdk"]:::atlasCategory
        mod_crates_bitwarden_wasm_internal["crates/bitwarden-wasm-internal"]:::atlasCategory
        mod_crates_bw["crates/bw"]:::atlasCategory
        mod_crates_memory_testing["crates/memory-testing"]:::atlasCategory
        mod_e2e_kotlin["e2e/kotlin"]:::atlasCategory
        mod_e2e_wasm["e2e/wasm"]:::atlasCategory
        mod_eca2c5f0_23ab_4012_a24c_d7f12e2a2d4b["eca2c5f0-23ab-4012-a24c-d7f12e2a2d4b"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_____env__DOCKERFILE___["${{ env._DOCKERFILE }}"]:::atlasWorkflow
        art_bitwarden_license_bitwarden_access_connector_Dockerfile["bitwarden_license/bitwarden-access-connector/Dockerfile"]:::atlasWorkflow
        art_crates_memory_testing_Dockerfile["crates/memory-testing/Dockerfile"]:::atlasWorkflow
        art_crates_memory_testing_Dockerfile_dockerignore["crates/memory-testing/Dockerfile.dockerignore"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_access_connector_yml_build["build-access-connector.yml#build"]:::atlasJob
        job_build_android_yml_combine["build-android.yml#combine"]:::atlasJob
        job_build_android_yml_e2e_tests["build-android.yml#e2e-tests"]:::atlasJob
        job_build_swift_yml_build["build-swift.yml#build"]:::atlasJob
        job_build_wasm_internal_yml_build["build-wasm-internal.yml#build"]:::atlasJob
        job_build_wasm_internal_yml_e2e_tests["build-wasm-internal.yml#e2e-tests"]:::atlasJob
        job_detect_breaking_changes_yml_detect_breaking_changes["detect-breaking-changes.yml#detect-breaking-changes"]:::atlasJob
        job_memory_testing_yml_memory_test["memory-testing.yml#memory-test"]:::atlasJob
        job_release_swift_yml_release["release-swift.yml#release"]:::atlasJob
        job_rustdoc_yml_deploy["rustdoc.yml#deploy"]:::atlasJob
        job_rustdoc_yml_rustdoc["rustdoc.yml#rustdoc"]:::atlasJob
        job_update_api_bindings_yml_download["update-api-bindings.yml#download"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_github_pages["github-pages"]:::atlasTarget
    end
    job_rustdoc_yml_deploy -->|DEPLOYS_TO| env_github_pages
    job_rustdoc_yml_rustdoc -->|DEPLOYS_TO| env_github_pages
    mod_bitwarden_license_bitwarden_access_connector -->|BUILT_BY| job_build_access_connector_yml_build
    mod_bitwarden_license_bitwarden_access_connector -->|PACKAGED_BY| art_bitwarden_license_bitwarden_access_connector_Dockerfile
    mod_crates_bitwarden_api_api -->|BUILT_BY| job_update_api_bindings_yml_download
    mod_crates_bitwarden_api_identity -->|BUILT_BY| job_update_api_bindings_yml_download
    mod_crates_bitwarden_uniffi -->|BUILT_BY| job_build_android_yml_e2e_tests
    mod_crates_bitwarden_uniffi -->|BUILT_BY| job_build_swift_yml_build
    mod_crates_bitwarden_uniffi -->|DEPLOYED_BY| job_release_swift_yml_release
    mod_crates_bitwarden_uniffi_kotlin -->|BUILT_BY| job_build_android_yml_combine
    mod_crates_bitwarden_uniffi_kotlin -->|BUILT_BY| job_build_android_yml_e2e_tests
    mod_crates_bitwarden_uniffi_kotlin_app -->|PACKAGED_BY| art_crates_memory_testing_Dockerfile
    mod_crates_bitwarden_uniffi_kotlin_sdk -->|BUILT_BY| job_build_android_yml_combine
    mod_crates_bitwarden_wasm_internal -->|BUILT_BY| job_build_wasm_internal_yml_build
    mod_crates_bw -->|PACKAGED_BY| art_bitwarden_license_bitwarden_access_connector_Dockerfile
    mod_crates_memory_testing -->|BUILT_BY| job_memory_testing_yml_memory_test
    mod_crates_memory_testing -->|PACKAGED_BY| art_crates_memory_testing_Dockerfile
    mod_crates_memory_testing -->|PACKAGED_BY| art_crates_memory_testing_Dockerfile_dockerignore
    mod_e2e_kotlin -->|BUILT_BY| job_build_android_yml_e2e_tests
    mod_e2e_wasm -->|BUILT_BY| job_build_wasm_internal_yml_build
    mod_e2e_wasm -->|BUILT_BY| job_build_wasm_internal_yml_e2e_tests
    mod_eca2c5f0_23ab_4012_a24c_d7f12e2a2d4b -->|BUILT_BY| job_detect_breaking_changes_yml_detect_breaking_changes
    mod_eca2c5f0_23ab_4012_a24c_d7f12e2a2d4b -->|BUILT_BY| job_update_api_bindings_yml_download
    mod_eca2c5f0_23ab_4012_a24c_d7f12e2a2d4b -->|PACKAGED_BY| art_____env__DOCKERFILE___
    art_bitwarden_license_bitwarden_access_connector_Dockerfile -->|BUILT_BY| job_build_access_connector_yml_build
    art_crates_memory_testing_Dockerfile -->|BUILT_BY| job_memory_testing_yml_memory_test
    art_crates_memory_testing_Dockerfile_dockerignore -->|BUILT_BY| job_memory_testing_yml_memory_test
```

- `rustdoc.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `rustdoc.yml#rustdoc` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `bitwarden_license/bitwarden-access-connector` (code_module) --[BUILT_BY]--> `build-access-connector.yml#build` (ci_job)
- `bitwarden_license/bitwarden-access-connector` (code_module) --[PACKAGED_BY]--> `bitwarden_license/bitwarden-access-connector/Dockerfile` (container)
- `crates/bitwarden-api-api` (code_module) --[BUILT_BY]--> `update-api-bindings.yml#download` (ci_job)
- `crates/bitwarden-api-identity` (code_module) --[BUILT_BY]--> `update-api-bindings.yml#download` (ci_job)
- `crates/bitwarden-uniffi` (code_module) --[BUILT_BY]--> `build-android.yml#e2e-tests` (ci_job)
- `crates/bitwarden-uniffi` (code_module) --[BUILT_BY]--> `build-swift.yml#build` (ci_job)
- `crates/bitwarden-uniffi` (code_module) --[DEPLOYED_BY]--> `release-swift.yml#release` (ci_job)
- `crates/bitwarden-uniffi/kotlin` (code_module) --[BUILT_BY]--> `build-android.yml#combine` (ci_job)
- `crates/bitwarden-uniffi/kotlin` (code_module) --[BUILT_BY]--> `build-android.yml#e2e-tests` (ci_job)
- `crates/bitwarden-uniffi/kotlin/app` (code_module) --[PACKAGED_BY]--> `crates/memory-testing/Dockerfile` (container)
- `crates/bitwarden-uniffi/kotlin/sdk` (code_module) --[BUILT_BY]--> `build-android.yml#combine` (ci_job)
- `crates/bitwarden-wasm-internal` (code_module) --[BUILT_BY]--> `build-wasm-internal.yml#build` (ci_job)
- `crates/bw` (code_module) --[PACKAGED_BY]--> `bitwarden_license/bitwarden-access-connector/Dockerfile` (container)
- `crates/memory-testing` (code_module) --[BUILT_BY]--> `memory-testing.yml#memory-test` (ci_job)
- `crates/memory-testing` (code_module) --[PACKAGED_BY]--> `crates/memory-testing/Dockerfile` (container)
- `crates/memory-testing` (code_module) --[PACKAGED_BY]--> `crates/memory-testing/Dockerfile.dockerignore` (container)
- `e2e/kotlin` (code_module) --[BUILT_BY]--> `build-android.yml#e2e-tests` (ci_job)
- `e2e/wasm` (code_module) --[BUILT_BY]--> `build-wasm-internal.yml#build` (ci_job)
- `e2e/wasm` (code_module) --[BUILT_BY]--> `build-wasm-internal.yml#e2e-tests` (ci_job)
- `eca2c5f0-23ab-4012-a24c-d7f12e2a2d4b` (code_module) --[BUILT_BY]--> `detect-breaking-changes.yml#detect-breaking-changes` (ci_job)
- `eca2c5f0-23ab-4012-a24c-d7f12e2a2d4b` (code_module) --[BUILT_BY]--> `update-api-bindings.yml#download` (ci_job)
- `eca2c5f0-23ab-4012-a24c-d7f12e2a2d4b` (code_module) --[PACKAGED_BY]--> `${{ env._DOCKERFILE }}` (container)
- `bitwarden_license/bitwarden-access-connector/Dockerfile` (container) --[BUILT_BY]--> `build-access-connector.yml#build` (ci_job)
- `crates/memory-testing/Dockerfile` (container) --[BUILT_BY]--> `memory-testing.yml#memory-test` (ci_job)
- `crates/memory-testing/Dockerfile.dockerignore` (container) --[BUILT_BY]--> `memory-testing.yml#memory-test` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — bitwarden/sdk-internal
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["bitwarden/sdk-internal (26 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (16 workflows · 41 jobs)"]
    direction TB
    subgraph sg_wf_3_Build_Android["Build Android (5 jobs)"]
      direction TB
      wf_3_Build_Android(["Trigger: Build Android"]):::atlasWorkflow
      job_3_build["build"]:::atlasJob
      job_3_combine["combine"]:::atlasJob
      job_3_e2e_tests["e2e-tests"]:::atlasJob
      wf_3_Build_Android --> job_3_build
      job_3_build --> job_3_combine
      wf_3_Build_Android --> job_3_e2e_tests
    end
    pipeline_root --> wf_3_Build_Android
    subgraph sg_wf_5_Build_Swift_Package["Build Swift Package (5 jobs)"]
      direction TB
      wf_5_Build_Swift_Package(["Trigger: Build Swift Package"]):::atlasWorkflow
      job_5_version["version"]:::atlasJob
      job_5_fetch_crates["fetch-crates"]:::atlasJob
      job_5_build["build"]:::atlasJob
      wf_5_Build_Swift_Package --> job_5_version
      wf_5_Build_Swift_Package --> job_5_fetch_crates
      job_5_version --> job_5_build
      job_5_fetch_crates --> job_5_build
    end
    pipeline_root --> wf_5_Build_Swift_Package
    subgraph sg_wf_21_Rust_tests["Rust tests (5 jobs)"]
      direction TB
      wf_21_Rust_tests(["Trigger: Rust tests"]):::atlasWorkflow
      job_21_ci_pass["ci-pass"]:::atlasJob
      job_21_fetch_crates["fetch-crates"]:::atlasJob
      job_21_test["test"]:::atlasJob
      job_21_test --> job_21_ci_pass
      wf_21_Rust_tests --> job_21_fetch_crates
      job_21_fetch_crates --> job_21_test
    end
    pipeline_root --> wf_21_Rust_tests
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (6 workflows · 11 jobs)"]
    direction TB
    subgraph sg_wf_1_Breaking_change_check__Fork_PR_["Breaking change check (Fork PR) (5 jobs)"]
      direction TB
      wf_1_Breaking_change_check__Fork_PR_(["Trigger: Breaking change check (Fork PR)"]):::atlasWorkflow
      job_1_check_run["check-run"]:::atlasJob
      job_1_remove_label["remove-label"]:::atlasJob
      job_1_check_approval["check-approval"]:::atlasJob
      wf_1_Breaking_change_check__Fork_PR_ --> job_1_check_run
      job_1_check_run --> job_1_remove_label
      job_1_check_run --> job_1_check_approval
    end
    pipeline_root --> wf_1_Breaking_change_check__Fork_PR_
    subgraph sg_wf_20_Code_Review["Code Review (1 jobs)"]
      direction TB
      wf_20_Code_Review(["Trigger: Code Review"]):::atlasWorkflow
      job_20_review["review"]:::atlasJob
      wf_20_Code_Review --> job_20_review
    end
    pipeline_root --> wf_20_Code_Review
    subgraph sg_wf_22_Rustdoc["Rustdoc (2 jobs)"]
      direction TB
      wf_22_Rustdoc(["Trigger: Rustdoc"]):::atlasWorkflow
      job_22_rustdoc["rustdoc"]:::atlasJob
      job_22_deploy["deploy"]:::atlasJob
      wf_22_Rustdoc --> job_22_rustdoc
      job_22_rustdoc --> job_22_deploy
    end
    pipeline_root --> wf_22_Rustdoc
  end
  subgraph sg_grp_2_Automation___Other["Automation & Other (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_Fetch_crates_through_Aikido["Fetch crates through Aikido (1 jobs)"]
      direction TB
      wf_0_Fetch_crates_through_Aikido(["Trigger: Fetch crates through Aikido"]):::atlasWorkflow
      job_0_fetch["fetch"]:::atlasJob
      wf_0_Fetch_crates_through_Aikido --> job_0_fetch
    end
    pipeline_root --> wf_0_Fetch_crates_through_Aikido
    wf_10_SDK_Breaking_Change_Detection["SDK Breaking Change Detection (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_10_SDK_Breaking_Change_Detection
  end
  subgraph sg_grp_3_Release___Deploy["Release & Deploy (2 workflows · 2 jobs)"]
    direction TB
    wf_17_Publish_Rust_crates["Publish Rust crates (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_17_Publish_Rust_crates
    wf_18_Release_Swift_Package["Release Swift Package (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_18_Release_Swift_Package
  end
  wf_more["+16 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
