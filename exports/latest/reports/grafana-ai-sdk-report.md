---
title: Architecture — grafana/ai-sdk
description: Arc42 and Pipeline report for grafana/ai-sdk
---

# Repository Architecture Analysis: grafana/ai-sdk

## Metadata
- **SHA**: `48b0cd0a3e48a7b93542810fe0e02eeda147a28f`
- **Primary Ecosystem**: Go

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.03
- **avg_cyclomatic_complexity**: 3.47
- **component_count**: 257
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 6.35
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 1291
- **fitness_passed**: False
- **fitness_violation_count**: 2
- **framework**: Go Service
- **import_edges**: 100 entry(ies)
- **loc**: 292438
- **max_cognitive_complexity**: 459
- **max_cyclomatic_complexity**: 123
- **sloc**: 262929
- **test_file_count**: 2085

# Architecture: grafana/ai-sdk

## Context
- **Repository**: `grafana/ai-sdk`
- **SHA**: `48b0cd0a3e48a7b93542810fe0e02eeda147a28f`
- **Ecosystem**: Go
- **Framework**: Go Service

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — grafana/ai-sdk
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["grafana/ai-sdk (257 components)"]):::atlasRoot
    subgraph sg_dir_0_ai_gateway["ai-gateway (163)"]
      direction TB
      dir_0_ai_gateway["ai-gateway (163)"]:::atlasCategory
      sub_0_0_pkg["pkg (60)"]:::atlasWorkflow
      dir_0_ai_gateway --> sub_0_0_pkg
      sub_0_1_internal["internal (43)"]:::atlasWorkflow
      dir_0_ai_gateway --> sub_0_1_internal
      sub_0_2_openai["openai (29)"]:::atlasWorkflow
      dir_0_ai_gateway --> sub_0_2_openai
      sub_0_more["+4 more submodules (31)"]:::atlasMore
      dir_0_ai_gateway --> sub_0_more
    end
    repo_root --> dir_0_ai_gateway
    dir_1__root_["(root) (90)"]:::atlasCategory
    repo_root --> dir_1__root_
    dir_2_test["test (3)"]:::atlasCategory
    repo_root --> dir_2_test
    dir_3_release["release (1)"]:::atlasCategory
    repo_root --> dir_3_release
```

## Component Details

Showing top 60 representative components out of 257 across 4 module group(s):

- **Module `ai-gateway`** (163 components — module: 160, MODULE: 3)
- **Module `(root)`** (90 components — module: 90)
- **Module `test`** (3 components — MODULE: 3)
- **Module `release`** (1 components — MODULE: 1)

- **@ai-sdk/conformance-tools** (`test/conformance/tools/package.json`): MODULE
- **@ai-sdk/openai-chat-completions-adapter-contract** (`ai-gateway/test/openai-chat-completions-adapter/package.json`): MODULE
- **@ai-sdk/openai-responses-codec-contract** (`ai-gateway/test/openai-responses-codec/package.json`): MODULE
- **@ai-sdk/providerwire-v4-contract** (`ai-gateway/test/providerwire-v4/package.json`): MODULE
- **@ai-sdk/test-cli** (`test/cli/package.json`): MODULE
- **@ai-sdk/test-integration** (`test/integration/package.json`): MODULE
- **Magefile** (`ai-gateway/Magefile.go`): module
- **access** (`ai-gateway/pkg/internal/auth/access.go`): module
- **access_test** (`ai-gateway/pkg/internal/auth/access_test.go`): module
- **active_tools_test** (`active_tools_test.go`): module
- **adapter** (`ai-gateway/internal/testadapter/adapter.go`): module
- **adapter_test** (`ai-gateway/internal/execution/adapter_test.go`): module
- **adapter_test** (`ai-gateway/openai/chatcompletions/adapter_test.go`): module
- **agent** (`agent.go`): module
- **agent_test** (`agent_test.go`): module
- **agent_ui_data_conversion_test** (`agent_ui_data_conversion_test.go`): module
- **agent_ui_validation** (`agent_ui_validation.go`): module
- **agent_ui_validation_test** (`agent_ui_validation_test.go`): module
- **ai-sdk-release-tooling** (`release/tooling/package.json`): MODULE
- **attempts** (`ai-gateway/internal/execution/attempts.go`): module
- **attempts_test** (`ai-gateway/internal/execution/attempts_test.go`): module
- **attribution** (`ai-gateway/pkg/internal/clientagent/attribution.go`): module
- **attribution_test** (`ai-gateway/pkg/internal/clientagent/attribution_test.go`): module
- **bedrock** (`ai-gateway/pkg/internal/byok/bedrock.go`): module
- **bedrock** (`ai-gateway/pkg/internal/config/bedrock.go`): module
- **bedrock_test** (`ai-gateway/pkg/internal/byok/bedrock_test.go`): module
- **bedrock_test** (`ai-gateway/pkg/internal/config/bedrock_test.go`): module
- **calldefaults** (`ai-gateway/pkg/internal/calldefaults/calldefaults.go`): module
- **calldefaults_test** (`ai-gateway/pkg/internal/calldefaults/calldefaults_test.go`): module
- **capture_test** (`ai-gateway/internal/execution/capture_test.go`): module
- **catalog** (`ai-gateway/catalog/catalog.go`): module
- **catalog_outcome** (`ai-gateway/internal/execution/catalog_outcome.go`): module
- **catalog_outcome_test** (`ai-gateway/internal/execution/catalog_outcome_test.go`): module
- **chunk** (`chunk.go`): module
- **chunk_test** (`chunk_test.go`): module
- **citations** (`citations.go`): module
- **citations_test** (`citations_test.go`): module
- **classify** (`ai-gateway/internal/execution/classify.go`): module
- **classify_test** (`ai-gateway/internal/execution/classify_test.go`): module
- **claude** (`ai-gateway/pkg/internal/clientagent/claude.go`): module
- **claude_test** (`ai-gateway/pkg/internal/clientagent/claude_test.go`): module
- **close_unresolved_tool_calls** (`close_unresolved_tool_calls.go`): module
- **close_unresolved_tool_calls_test** (`close_unresolved_tool_calls_test.go`): module
- **cloud** (`ai-gateway/pkg/internal/codingagentkeys/cloud.go`): module
- **config** (`ai-gateway/openai/chatcompletions/config.go`): module
- **contract_test** (`ai-gateway/anthropic/messages/contract_test.go`): module
- **convert** (`convert.go`): module
- **convert_test** (`convert_test.go`): module
- **convert_tool_state_test** (`convert_tool_state_test.go`): module
- **default_instructions** (`ai-gateway/pkg/extension/tenanttype/default_instructions.go`): module
- **default_settings** (`ai-gateway/pkg/extension/tenanttype/default_settings.go`): module
- **defaults** (`ai-gateway/openai/chatcompletions/defaults.go`): module
- **defaults** (`ai-gateway/openai/responses/defaults.go`): module
- **definition** (`ai-gateway/pkg/extension/definition.go`): module
- **dependency_test** (`ai-gateway/catalog/dependency_test.go`): module
- **diagnostics** (`ai-gateway/openai/chatcompletions/diagnostics.go`): module
- **discovery** (`ai-gateway/internal/host/discovery.go`): module
- **doc** (`ai-gateway/catalog/doc.go`): module
- **doc** (`ai-gateway/internal/execution/doc.go`): module
- **doc** (`ai-gateway/internal/host/doc.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (44.20/100)
- **Technical Debt Score**: 55.80
- **Estimated Remediation Effort**: 61.47h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `D` | 61.59 | 0.20 | avg_cc=3.47, max_cc=123, duplication=6.35%, dead_code=1 |
| Dependency Health | `A` | 99.58 | 0.15 | dependencies=947, outdated=0, vulnerable=8, has_lockfile=True |
| Maintainability | `F` | 43.00 | 0.15 | avg_cognitive=4.03, max_cognitive=459, fitness_violations=2, oversized_files=4 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=6, operational_antipatterns=22, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=15, secrets=3, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (459.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (123.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@grafana/aigateway-app** (`ai-gateway`, react_ts_js, pnpm)
- **@ai-sdk/openai-chat-completions-adapter-contract** (`ai-gateway/test/openai-chat-completions-adapter`, react_ts_js, pnpm)
- **@ai-sdk/openai-responses-codec-contract** (`ai-gateway/test/openai-responses-codec`, react_ts_js, pnpm)
- **@ai-sdk/providerwire-v4-contract** (`ai-gateway/test/providerwire-v4`, react_ts_js, pnpm)
- **@ai-sdk/test-cli** (`test/cli`, react_ts_js, pnpm)
- **@ai-sdk/conformance-tools** (`test/conformance/tools`, react_ts_js, pnpm)
- **@ai-sdk/test-integration** (`test/integration`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 947 | **Vulnerabilities**: 15 | **Secrets**: 3

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-42h4-gpjh-8xhf`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `2.7.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5pwf-qwq7-cwxj`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-67qx-9g9r-35qr`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9j36-46c5-8qff`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c859-jr93-m5j4`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3vc-4w2g-4762`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-pvqx-4ghw-x6gp`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx47-vpjg-465w`** `domutils` `3.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.7.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `5.7.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rfgr-cjwv-66j6`** `semver` `7.8.5` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-004`** at `ai-gateway/src/pages/CatalogPage.test.tsx:249` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `ai-gateway/src/pages/NewCatalog.test.tsx:82` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `ai-gateway/test/providerwire-v4/native-provider-proxy.ts:9` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)

### Inventory Sample
- `github.com/anthropics/anthropic-sdk-go` `1.84.0` (golang, `middleware/agentobservability/go.mod`)
- `github.com/anthropics/anthropic-sdk-go/v2` `2.21.0` (golang, `ai-gateway/go.mod`)
- `github.com/anthropics/anthropic-sdk-go/v2` `2.21.0` (golang, `providers/anthropic/go.mod`)
- `github.com/anthropics/anthropic-sdk-go/v2` `2.21.0` (golang, `providers/azure/go.mod`)
- `github.com/anthropics/anthropic-sdk-go/v2` `2.21.0` (golang, `test/conformance/go.mod`)
- `github.com/anthropics/anthropic-sdk-go/v2` `2.21.0` (golang, `test/integration/testserver/go.mod`)
- `github.com/aws/aws-sdk-go-v2` `1.49.1` (golang, `ai-gateway/go.mod`)
- `github.com/aws/aws-sdk-go-v2` `1.49.1` (golang, `providers/bedrock/go.mod`)
- `github.com/aws/aws-sdk-go-v2/aws/protocol/eventstream` `1.7.30` (golang, `test/conformance/go.mod`)
- `github.com/aws/aws-sdk-go-v2/config` `1.33.30` (golang, `ai-gateway/go.mod`)
- `github.com/aws/aws-sdk-go-v2/config` `1.33.30` (golang, `providers/bedrock/go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.11` (golang, `ai-gateway/go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.11` (golang, `providers/bedrock/go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.11` (golang, `test/conformance/go.mod`)
- `github.com/aws/aws-sdk-go-v2/credentials` `1.21.11` (golang, `test/integration/testserver/go.mod`)
- `github.com/go-jose/go-jose/v4` `4.1.9` (golang, `ai-gateway/go.mod`)
- `github.com/go-openapi/runtime` `0.33.6` (golang, `ai-gateway/go.mod`)
- `github.com/grafana/agento11y/go` `0.21.0` (golang, `ai-gateway/go.mod`)
- `github.com/grafana/agento11y/go` `0.21.0` (golang, `middleware/agentobservability/go.mod`)
- `github.com/grafana/agento11y/go-providers/anthropic` `0.21.0` (golang, `middleware/agentobservability/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `ai-gateway/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `examples/agent-chat/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `examples/structured-extraction/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `middleware/agentobservability/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `middleware/enrichment/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `middleware/logger/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `middleware/prometheus/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `providers/anthropic/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `providers/azure/go.mod`)
- `github.com/grafana/ai-sdk` `0.1.0-alpha.5` (golang, `providers/bedrock/go.mod`)
- ... (+917 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_34e5fef3_9a07_4883_bca2_365aba6e0091["34e5fef3-9a07-4883-bca2-365aba6e0091"]:::atlasCategory
        mod_ai_gateway["ai-gateway"]:::atlasCategory
        mod_ai_gateway__config["ai-gateway/.config"]:::atlasCategory
        mod_providers_anthropic["providers/anthropic"]:::atlasCategory
        mod_providers_bedrock["providers/bedrock"]:::atlasCategory
        mod_providers_grafana["providers/grafana"]:::atlasCategory
        mod_release_tooling["release/tooling"]:::atlasCategory
        mod_test_conformance["test/conformance"]:::atlasCategory
        mod_test_conformance_tools["test/conformance/tools"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_ai_gateway__config_Dockerfile["ai-gateway/.config/Dockerfile"]:::atlasWorkflow
        art_ai_gateway__config_docker_compose_base_yaml["ai-gateway/.config/docker-compose-base.yaml"]:::atlasWorkflow
        art_ai_gateway_docker_compose_e2e_yaml["ai-gateway/docker-compose.e2e.yaml"]:::atlasWorkflow
        art_ai_gateway_docker_compose_enterprise_yaml["ai-gateway/docker-compose.enterprise.yaml"]:::atlasWorkflow
        art_ai_gateway_docker_compose_yaml["ai-gateway/docker-compose.yaml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_build_test["ci.yml#build-test"]:::atlasJob
        job_ci_yml_direct_conformance_test["ci.yml#direct-conformance-test"]:::atlasJob
        job_ci_yml_gateway_conformance_test["ci.yml#gateway-conformance-test"]:::atlasJob
        job_ci_yml_gateway_test["ci.yml#gateway-test"]:::atlasJob
        job_ci_yml_module_resolution["ci.yml#module-resolution"]:::atlasJob
        job_ci_yml_parity_baseline["ci.yml#parity-baseline"]:::atlasJob
        job_ci_yml_plugin_build["ci.yml#plugin-build"]:::atlasJob
        job_ci_yml_plugin_validation["ci.yml#plugin-validation"]:::atlasJob
        job_release_please_yml_release_please["release-please.yml#release-please"]:::atlasJob
    end
    mod_34e5fef3_9a07_4883_bca2_365aba6e0091 -->|PACKAGED_BY| art_ai_gateway__config_docker_compose_base_yaml
    mod_ai_gateway -->|BUILT_BY| job_ci_yml_gateway_test
    mod_ai_gateway -->|BUILT_BY| job_ci_yml_module_resolution
    mod_ai_gateway -->|BUILT_BY| job_ci_yml_plugin_build
    mod_ai_gateway -->|BUILT_BY| job_ci_yml_plugin_validation
    mod_ai_gateway -->|PACKAGED_BY| art_ai_gateway_docker_compose_e2e_yaml
    mod_ai_gateway -->|PACKAGED_BY| art_ai_gateway_docker_compose_enterprise_yaml
    mod_ai_gateway -->|PACKAGED_BY| art_ai_gateway_docker_compose_yaml
    mod_ai_gateway__config -->|PACKAGED_BY| art_ai_gateway__config_Dockerfile
    mod_ai_gateway__config -->|PACKAGED_BY| art_ai_gateway__config_docker_compose_base_yaml
    mod_ai_gateway__config -->|PACKAGED_BY| art_ai_gateway_docker_compose_yaml
    mod_providers_anthropic -->|PACKAGED_BY| art_ai_gateway_docker_compose_e2e_yaml
    mod_providers_bedrock -->|PACKAGED_BY| art_ai_gateway_docker_compose_e2e_yaml
    mod_providers_grafana -->|PACKAGED_BY| art_ai_gateway__config_Dockerfile
    mod_providers_grafana -->|PACKAGED_BY| art_ai_gateway__config_docker_compose_base_yaml
    mod_providers_grafana -->|PACKAGED_BY| art_ai_gateway_docker_compose_e2e_yaml
    mod_providers_grafana -->|PACKAGED_BY| art_ai_gateway_docker_compose_enterprise_yaml
    mod_providers_grafana -->|PACKAGED_BY| art_ai_gateway_docker_compose_yaml
    mod_release_tooling -->|BUILT_BY| job_ci_yml_build_test
    mod_release_tooling -->|DEPLOYED_BY| job_release_please_yml_release_please
    mod_test_conformance -->|BUILT_BY| job_ci_yml_gateway_conformance_test
    mod_test_conformance_tools -->|BUILT_BY| job_ci_yml_direct_conformance_test
    mod_test_conformance_tools -->|BUILT_BY| job_ci_yml_parity_baseline
    art_ai_gateway_docker_compose_e2e_yaml -->|BUILT_BY| job_ci_yml_plugin_build
    art_ai_gateway_docker_compose_e2e_yaml -->|BUILT_BY| job_ci_yml_plugin_validation
    art_ai_gateway_docker_compose_enterprise_yaml -->|BUILT_BY| job_ci_yml_plugin_build
    art_ai_gateway_docker_compose_enterprise_yaml -->|BUILT_BY| job_ci_yml_plugin_validation
    art_ai_gateway_docker_compose_yaml -->|BUILT_BY| job_ci_yml_plugin_build
    art_ai_gateway_docker_compose_yaml -->|BUILT_BY| job_ci_yml_plugin_validation
```

- `34e5fef3-9a07-4883-bca2-365aba6e0091` (code_module) --[PACKAGED_BY]--> `ai-gateway/.config/docker-compose-base.yaml` (container)
- `ai-gateway` (code_module) --[BUILT_BY]--> `ci.yml#gateway-test` (ci_job)
- `ai-gateway` (code_module) --[BUILT_BY]--> `ci.yml#module-resolution` (ci_job)
- `ai-gateway` (code_module) --[BUILT_BY]--> `ci.yml#plugin-build` (ci_job)
- `ai-gateway` (code_module) --[BUILT_BY]--> `ci.yml#plugin-validation` (ci_job)
- `ai-gateway` (code_module) --[PACKAGED_BY]--> `ai-gateway/docker-compose.e2e.yaml` (container)
- `ai-gateway` (code_module) --[PACKAGED_BY]--> `ai-gateway/docker-compose.enterprise.yaml` (container)
- `ai-gateway` (code_module) --[PACKAGED_BY]--> `ai-gateway/docker-compose.yaml` (container)
- `ai-gateway/.config` (code_module) --[PACKAGED_BY]--> `ai-gateway/.config/Dockerfile` (container)
- `ai-gateway/.config` (code_module) --[PACKAGED_BY]--> `ai-gateway/.config/docker-compose-base.yaml` (container)
- `ai-gateway/.config` (code_module) --[PACKAGED_BY]--> `ai-gateway/docker-compose.yaml` (container)
- `providers/anthropic` (code_module) --[PACKAGED_BY]--> `ai-gateway/docker-compose.e2e.yaml` (container)
- `providers/bedrock` (code_module) --[PACKAGED_BY]--> `ai-gateway/docker-compose.e2e.yaml` (container)
- `providers/grafana` (code_module) --[PACKAGED_BY]--> `ai-gateway/.config/Dockerfile` (container)
- `providers/grafana` (code_module) --[PACKAGED_BY]--> `ai-gateway/.config/docker-compose-base.yaml` (container)
- `providers/grafana` (code_module) --[PACKAGED_BY]--> `ai-gateway/docker-compose.e2e.yaml` (container)
- `providers/grafana` (code_module) --[PACKAGED_BY]--> `ai-gateway/docker-compose.enterprise.yaml` (container)
- `providers/grafana` (code_module) --[PACKAGED_BY]--> `ai-gateway/docker-compose.yaml` (container)
- `release/tooling` (code_module) --[BUILT_BY]--> `ci.yml#build-test` (ci_job)
- `release/tooling` (code_module) --[DEPLOYED_BY]--> `release-please.yml#release-please` (ci_job)
- `test/conformance` (code_module) --[BUILT_BY]--> `ci.yml#gateway-conformance-test` (ci_job)
- `test/conformance/tools` (code_module) --[BUILT_BY]--> `ci.yml#direct-conformance-test` (ci_job)
- `test/conformance/tools` (code_module) --[BUILT_BY]--> `ci.yml#parity-baseline` (ci_job)
- `ai-gateway/docker-compose.e2e.yaml` (container) --[BUILT_BY]--> `ci.yml#plugin-build` (ci_job)
- `ai-gateway/docker-compose.e2e.yaml` (container) --[BUILT_BY]--> `ci.yml#plugin-validation` (ci_job)
- `ai-gateway/docker-compose.enterprise.yaml` (container) --[BUILT_BY]--> `ci.yml#plugin-build` (ci_job)
- `ai-gateway/docker-compose.enterprise.yaml` (container) --[BUILT_BY]--> `ci.yml#plugin-validation` (ci_job)
- `ai-gateway/docker-compose.yaml` (container) --[BUILT_BY]--> `ci.yml#plugin-build` (ci_job)
- `ai-gateway/docker-compose.yaml` (container) --[BUILT_BY]--> `ci.yml#plugin-validation` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — grafana/ai-sdk
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["grafana/ai-sdk (6 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 18 jobs)"]
    direction TB
    subgraph sg_wf_0_Build___Test["Build & Test (16 jobs)"]
      direction TB
      wf_0_Build___Test(["Trigger: Build & Test"]):::atlasWorkflow
      job_0_changes["changes"]:::atlasJob
      job_0_ci["ci"]:::atlasJob
      job_0_build_test["build-test"]:::atlasJob
      wf_0_Build___Test --> job_0_changes
      job_0_build_test --> job_0_ci
      job_0_changes --> job_0_build_test
    end
    pipeline_root --> wf_0_Build___Test
    subgraph sg_wf_1_Conventional_commits["Conventional commits (1 jobs)"]
      direction TB
      wf_1_Conventional_commits(["Trigger: Conventional commits"]):::atlasWorkflow
      job_1_check["check"]:::atlasJob
      wf_1_Conventional_commits --> job_1_check
    end
    pipeline_root --> wf_1_Conventional_commits
    subgraph sg_wf_2_OpenSpec["OpenSpec (1 jobs)"]
      direction TB
      wf_2_OpenSpec(["Trigger: OpenSpec"]):::atlasWorkflow
      job_2_check["check"]:::atlasJob
      wf_2_OpenSpec --> job_2_check
    end
    pipeline_root --> wf_2_OpenSpec
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_3_Release["Release (1 jobs)"]
      direction TB
      wf_3_Release(["Trigger: Release"]):::atlasWorkflow
      job_3_release_please["release-please"]:::atlasJob
      wf_3_Release --> job_3_release_please
    end
    pipeline_root --> wf_3_Release
    subgraph sg_wf_4_Release_readiness["Release readiness (1 jobs)"]
      direction TB
      wf_4_Release_readiness(["Trigger: Release readiness"]):::atlasWorkflow
      job_4_release_readiness["release-readiness"]:::atlasJob
      wf_4_Release_readiness --> job_4_release_readiness
    end
    pipeline_root --> wf_4_Release_readiness
    subgraph sg_wf_5_Release_verification["Release verification (1 jobs)"]
      direction TB
      wf_5_Release_verification(["Trigger: Release verification"]):::atlasWorkflow
      job_5_verify_published_library["verify-published-library"]:::atlasJob
      wf_5_Release_verification --> job_5_verify_published_library
    end
    pipeline_root --> wf_5_Release_verification
  end
```
