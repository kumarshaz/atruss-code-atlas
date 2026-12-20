---
title: Architecture — PostHog/posthog-python
description: Arc42 and Pipeline report for PostHog/posthog-python
---

# Repository Architecture Analysis: PostHog/posthog-python

## Metadata
- **SHA**: `7e9009942691e233c381c35992b2de3d56d9ea3c`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.52
- **avg_cyclomatic_complexity**: 2.09
- **component_count**: 50
- **dead_code_count**: 33
- **dead_code_symbols**: 33 entry(ies)
- **duplication_pct**: 83.17
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 443
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: FastAPI
- **import_edges**: 100 entry(ies)
- **loc**: 200759
- **max_cognitive_complexity**: 89
- **max_cyclomatic_complexity**: 44
- **sloc**: 164875
- **test_file_count**: 288

# Architecture: PostHog/posthog-python

## Context
- **Repository**: `PostHog/posthog-python`
- **SHA**: `7e9009942691e233c381c35992b2de3d56d9ea3c`
- **Ecosystem**: Python
- **Framework**: FastAPI

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — PostHog/posthog-python
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["PostHog/posthog-python (50 components)"]):::atlasRoot
    subgraph sg_dir_0_posthog["posthog (26)"]
      direction TB
      dir_0_posthog["posthog (26)"]:::atlasCategory
      sub_0_0_test["test (21)"]:::atlasWorkflow
      dir_0_posthog --> sub_0_0_test
      sub_0_1_ai["ai (2)"]:::atlasWorkflow
      dir_0_posthog --> sub_0_1_ai
      sub_0_2_tracing["tracing (2)"]:::atlasWorkflow
      dir_0_posthog --> sub_0_2_tracing
      sub_0_more["+1 more submodules (1)"]:::atlasMore
      dir_0_posthog --> sub_0_more
    end
    repo_root --> dir_0_posthog
    subgraph sg_dir_1_playgrounds["playgrounds (12)"]
      direction TB
      dir_1_playgrounds["playgrounds (12)"]:::atlasCategory
      sub_1_0_fastapi_async_client["fastapi-async-client (10)"]:::atlasWorkflow
      dir_1_playgrounds --> sub_1_0_fastapi_async_client
      sub_1_1_fastapi_exception_capture["fastapi-exception-capture (2)"]:::atlasWorkflow
      dir_1_playgrounds --> sub_1_1_fastapi_exception_capture
    end
    repo_root --> dir_1_playgrounds
    dir_2_sdk_compliance_adapter["sdk_compliance_adapter (11)"]:::atlasCategory
    repo_root --> dir_2_sdk_compliance_adapter
    dir_3_examples["examples (1)"]:::atlasCategory
    repo_root --> dir_3_examples
    sub_0_0_test -.->|"4 deps"| sub_0_1_ai
    sub_0_0_test -.->|"3 deps"| sub_0_2_tracing
    sub_0_1_ai -.->|"2 deps"| sub_0_2_tracing
```

## Component Details
- **UserInfo** (`examples/example-ai-instructor/extract.py`): DATA_ACCESS_LAYER
- **root** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **capture** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **capture_immediate** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **identify** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **group_identify** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **alias** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **evaluate_flags** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **remote_config** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **flush** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **test_exception** (`playgrounds/fastapi-async-client/main.py`): API_ROUTE
- **root** (`playgrounds/fastapi-exception-capture/app.py`): API_ROUTE
- **test_exception** (`playgrounds/fastapi-exception-capture/app.py`): API_ROUTE
- **_GatedExporter** (`posthog/_metrics_autocapture.py`): SERVICE
- **_PackingExporter** (`posthog/ai/otel/_size.py`): SERVICE (deps: SpanExporter)
- **PostHogTraceExporter** (`posthog/ai/otel/exporter.py`): SERVICE (deps: SpanExporter)
- **ModelV2** (`posthog/test/test_utils.py`): DATA_ACCESS_LAYER
- **NestedModel** (`posthog/test/test_utils.py`): DATA_ACCESS_LAYER
- **_Parsed** (`posthog/test/ai/test_privacy_mode.py`): DATA_ACCESS_LAYER (deps: PostHogTraceExporter)
- **TestPostHogTraceExporter** (`posthog/test/ai/otel/test_exporter.py`): SERVICE (deps: PostHogTraceExporter)
- **RecordingExporter** (`posthog/test/ai/otel/test_processor.py`): SERVICE (deps: SpanExporter, _PackingExporter)
- **SizeRecordingExporter** (`posthog/test/ai/otel/test_processor.py`): SERVICE (deps: SpanExporter, _PackingExporter)
- **view** (`posthog/test/integrations/test_flask_integration.py`): API_ROUTE
- **privacy_failure** (`posthog/test/integrations/test_flask_integration.py`): API_ROUTE
- **failure** (`posthog/test/integrations/test_flask_integration.py`): API_ROUTE
- **handled** (`posthog/test/integrations/test_flask_integration.py`): API_ROUTE
- **missing** (`posthog/test/integrations/test_flask_integration.py`): API_ROUTE
- **capture_event** (`posthog/test/integrations/test_flask_integration.py`): API_ROUTE
- **ignored** (`posthog/test/integrations/test_flask_integration.py`): API_ROUTE
- **identity** (`posthog/test/integrations/test_flask_integration.py`): API_ROUTE
- **view** (`posthog/test/integrations/test_flask_spans.py`): API_ROUTE
- **view** (`posthog/test/integrations/test_tracing_headers.py`): API_ROUTE
- **StrictResult** (`posthog/test/mcp/test_client_conversation_session.py`): DATA_ACCESS_LAYER
- **StrictResult** (`posthog/test/mcp/test_minted_handle_custom_events.py`): DATA_ACCESS_LAYER
- **Totals** (`posthog/test/mcp/test_review_fixes.py`): DATA_ACCESS_LAYER
- **RecordingExporter** (`posthog/test/tracing/helpers.py`): SERVICE (deps: SpanExporter)
- **TestContextManager** (`posthog/test/tracing/test_span.py`): SERVICE
- **SpanExporter** (`posthog/tracing/_export.py`): SERVICE
- **Exporter** (`posthog/tracing/_pipeline.py`): SERVICE
- **health** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **init** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **capture** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **capture_ai** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **identify** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **flush** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **get_state** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **reload_feature_flag_definitions** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **get_feature_flag** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **get_feature_flag_payload** (`sdk_compliance_adapter/adapter.py`): API_ROUTE
- **reset** (`sdk_compliance_adapter/adapter.py`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (37.91/100)
- **Technical Debt Score**: 62.09
- **Estimated Remediation Effort**: 797.91h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=2.09, max_cc=44, duplication=83.17%, dead_code=33 |
| Dependency Health | `A` | 92.72 | 0.15 | dependencies=2426, outdated=0, vulnerable=353, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=1.52, max_cognitive=89, fitness_violations=3, oversized_files=24 |
| Pipeline Health | `F` | 13.00 | 0.15 | workflows=12, operational_antipatterns=23, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=678, secrets=10, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (83.17) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (89.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (44.0) exceeds policy threshold (20.0).

### Workspace Packages
- **openfeature-provider-posthog** (`openfeature-provider`, python, uv)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2426 | **Vulnerabilities**: 678 | **Secrets**: 10

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22hg-r758-rrw9`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22hg-r758-rrw9`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22hg-r758-rrw9`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22hg-r758-rrw9`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22wc-j8c9-7gxg`** `filelock` `3.25.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22wc-j8c9-7gxg`** `filelock` `3.25.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22wc-j8c9-7gxg`** `filelock` `3.25.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22wc-j8c9-7gxg`** `filelock` `3.25.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22wc-j8c9-7gxg`** `filelock` `3.25.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22wc-j8c9-7gxg`** `filelock` `3.32.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-24rc-8hj2-v98c`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-24rc-8hj2-v98c`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-24rc-8hj2-v98c`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-24rc-8hj2-v98c`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-254f-3936-288h`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-254f-3936-288h`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-254f-3936-288h`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-254f-3936-288h`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27h8-gf7j-v5hc`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27h8-gf7j-v5hc`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27h8-gf7j-v5hc`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27h8-gf7j-v5hc`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27x4-j476-jp5f`** `setuptools` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2c2j-9gv5-cj73`** `starlette` `0.46.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2f9m-qhxg-w5v5`** `django` `5.2.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g6r-c272-w58r`** `langchain-core` `1.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m8g-3cmr-wg3w`** `djangorestframework` `3.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2q44-jvmf-fqjp`** `django` `5.2.15` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2wm9-hf6c-p5cr`** `chromadb` `1.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2xpw-w6gg-jr37`** `urllib3` `2.5.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2xpw-w6gg-jr37`** `urllib3` `1.26` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-332p-7hrc-92wf`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-332p-7hrc-92wf`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-332p-7hrc-92wf`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-332p-7hrc-92wf`** `pillow` `12.3.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-33wh-fxxf-88vv`** `djangorestframework` `3.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34jh-p97f-mpxf`** `urllib3` `1.26` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3547-9m27-7rxg`** `djangorestframework` `3.15` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-36p7-vc44-83pf`** `chromadb` `1.5.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-386w-3w6q-9c53`** `filelock` `3.25.2` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-003`** at `posthog/test/mcp/test_error_properties.py:302` (`error=ValueError("auth failed for sk-p***REDACTED***"),`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `posthog/test/mcp/test_feedback.py:405` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `posthog/test/mcp/test_pipeline.py:274` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `posthog/test/mcp/test_pipeline.py:295` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/test/mcp/test_posthog_mcp.py:546` (`token = "phc_***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/test/test_code_variables.py:532` (`secret = "n8fK***REDACTED***"`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `posthog/test/test_code_variables.py:1214` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `posthog/test/test_code_variables.py:1215` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/test/test_code_variables.py:1369` (`secret = "n8fK***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `posthog/test/test_utils.py:26` (`TEST_API_KEY = "kOOl***REDACTED***"`)

### Inventory Sample
- `anthropic` `0.72` (PyPI, `pyproject.toml`)
- `anthropic` `0.80.0` (PyPI, `examples/example-ai-anthropic/pyproject.toml`)
- `anthropic` `0.87.0` (PyPI, `examples/example-ai-anthropic/uv.lock`)
- `anthropic` `2.17.0` (PyPI, `uv.lock`)
- `autogen-agentchat` `0.4.0` (PyPI, `examples/example-ai-autogen/pyproject.toml`)
- `autogen-agentchat` `0.7.5` (PyPI, `examples/example-ai-autogen/uv.lock`)
- `autogen-ext` `0.4.0` (PyPI, `examples/example-ai-autogen/pyproject.toml`)
- `autogen-ext` `0.7.5` (PyPI, `examples/example-ai-autogen/uv.lock`)
- `azure-ai-agents` `1.2.0b6` (PyPI, `examples/example-ai-semantic-kernel/pyproject.toml`)
- `azure-ai-agents` `1.2.0b6` (PyPI, `examples/example-ai-semantic-kernel/uv.lock`)
- `boto3` `1.35.0` (PyPI, `examples/example-ai-aws-bedrock/pyproject.toml`)
- `boto3` `1.42.76` (PyPI, `examples/example-ai-aws-bedrock/uv.lock`)
- `celery` `5.3` (PyPI, `pyproject.toml`)
- `celery` `5.6.3` (PyPI, `uv.lock`)
- `claude-agent-sdk` `*` (PyPI, `examples/example-ai-claude-agent-sdk/requirements.txt`)
- `claude-agent-sdk` `*` (PyPI, `pyproject.toml`)
- `claude-agent-sdk` `0.2.184` (PyPI, `uv.lock`)
- `coverage` `*` (PyPI, `pyproject.toml`)
- `coverage` `7.9.2` (PyPI, `uv.lock`)
- `crewai` `0.80.0` (PyPI, `examples/example-ai-crewai/pyproject.toml`)
- `crewai` `0.95.0` (PyPI, `examples/example-ai-crewai/uv.lock`)
- `distro` `1.5.0` (PyPI, `pyproject.toml`)
- `distro` `1.9.0` (PyPI, `uv.lock`)
- `django` `5.2.15` (PyPI, `pyproject.toml`)
- `django` `5.2.20` (PyPI, `integration_tests/django5/pyproject.toml`)
- `django` `5.2.20` (PyPI, `integration_tests/django5/uv.lock`)
- `django` `5.2.20` (PyPI, `uv.lock`)
- `django-stubs` `*` (PyPI, `pyproject.toml`)
- `django-stubs` `5.2.1` (PyPI, `uv.lock`)
- `djangorestframework` `3.15` (PyPI, `pyproject.toml`)
- ... (+2396 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_benchmarks["benchmarks"]:::atlasCategory
        mod_eebe3b10_226c_4f96_9766_c16b311e81d3["eebe3b10-226c-4f96-9766-c16b311e81d3"]:::atlasCategory
        mod_integration_tests_django5["integration_tests/django5"]:::atlasCategory
        mod_openfeature_provider["openfeature-provider"]:::atlasCategory
        mod_sdk_compliance_adapter["sdk_compliance_adapter"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_sdk_compliance_adapter_Dockerfile["sdk_compliance_adapter/Dockerfile"]:::atlasWorkflow
        art_sdk_compliance_adapter_docker_compose_yml["sdk_compliance_adapter/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_benchmarks_yml_benchmark["benchmarks.yml#benchmark"]:::atlasJob
        job_ci_yml_django5_integration["ci.yml#django5-integration"]:::atlasJob
        job_ci_yml_openfeature_provider["ci.yml#openfeature-provider"]:::atlasJob
        job_generate_references_yml_generate_references["generate-references.yml#generate-references"]:::atlasJob
        job_release_yml_version_bump["release.yml#version-bump"]:::atlasJob
        job_sdk_compliance_yml_adapter_tests["sdk-compliance.yml#adapter-tests"]:::atlasJob
        job_sdk_compliance_yml_compliance["sdk-compliance.yml#compliance"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_Release["Release"]:::atlasTarget
    end
    job_generate_references_yml_generate_references -->|DEPLOYS_TO| env_Release
    job_release_yml_version_bump -->|DEPLOYS_TO| env_Release
    mod_benchmarks -->|BUILT_BY| job_benchmarks_yml_benchmark
    mod_eebe3b10_226c_4f96_9766_c16b311e81d3 -->|BUILT_BY| job_sdk_compliance_yml_compliance
    mod_integration_tests_django5 -->|BUILT_BY| job_ci_yml_django5_integration
    mod_openfeature_provider -->|BUILT_BY| job_ci_yml_openfeature_provider
    mod_openfeature_provider -->|DEPLOYED_BY| job_release_yml_version_bump
    mod_sdk_compliance_adapter -->|BUILT_BY| job_sdk_compliance_yml_adapter_tests
    mod_sdk_compliance_adapter -->|BUILT_BY| job_sdk_compliance_yml_compliance
    mod_sdk_compliance_adapter -->|PACKAGED_BY| art_sdk_compliance_adapter_Dockerfile
    mod_sdk_compliance_adapter -->|PACKAGED_BY| art_sdk_compliance_adapter_docker_compose_yml
    art_sdk_compliance_adapter_Dockerfile -->|BUILT_BY| job_sdk_compliance_yml_adapter_tests
    art_sdk_compliance_adapter_Dockerfile -->|BUILT_BY| job_sdk_compliance_yml_compliance
    art_sdk_compliance_adapter_docker_compose_yml -->|BUILT_BY| job_sdk_compliance_yml_adapter_tests
    art_sdk_compliance_adapter_docker_compose_yml -->|BUILT_BY| job_sdk_compliance_yml_compliance
```

- `generate-references.yml#generate-references` (ci_job) --[DEPLOYS_TO]--> `Release` (environment)
- `release.yml#version-bump` (ci_job) --[DEPLOYS_TO]--> `Release` (environment)
- `benchmarks` (code_module) --[BUILT_BY]--> `benchmarks.yml#benchmark` (ci_job)
- `eebe3b10-226c-4f96-9766-c16b311e81d3` (code_module) --[BUILT_BY]--> `sdk-compliance.yml#compliance` (ci_job)
- `integration_tests/django5` (code_module) --[BUILT_BY]--> `ci.yml#django5-integration` (ci_job)
- `openfeature-provider` (code_module) --[BUILT_BY]--> `ci.yml#openfeature-provider` (ci_job)
- `openfeature-provider` (code_module) --[DEPLOYED_BY]--> `release.yml#version-bump` (ci_job)
- `sdk_compliance_adapter` (code_module) --[BUILT_BY]--> `sdk-compliance.yml#adapter-tests` (ci_job)
- `sdk_compliance_adapter` (code_module) --[BUILT_BY]--> `sdk-compliance.yml#compliance` (ci_job)
- `sdk_compliance_adapter` (code_module) --[PACKAGED_BY]--> `sdk_compliance_adapter/Dockerfile` (container)
- `sdk_compliance_adapter` (code_module) --[PACKAGED_BY]--> `sdk_compliance_adapter/docker-compose.yml` (container)
- `sdk_compliance_adapter/Dockerfile` (container) --[BUILT_BY]--> `sdk-compliance.yml#adapter-tests` (ci_job)
- `sdk_compliance_adapter/Dockerfile` (container) --[BUILT_BY]--> `sdk-compliance.yml#compliance` (ci_job)
- `sdk_compliance_adapter/docker-compose.yml` (container) --[BUILT_BY]--> `sdk-compliance.yml#adapter-tests` (ci_job)
- `sdk_compliance_adapter/docker-compose.yml` (container) --[BUILT_BY]--> `sdk-compliance.yml#compliance` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — PostHog/posthog-python
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["PostHog/posthog-python (12 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (5 workflows · 18 jobs)"]
    direction TB
    subgraph sg_wf_1_Python_SDK_benchmarks["Python SDK benchmarks (2 jobs)"]
      direction TB
      wf_1_Python_SDK_benchmarks(["Trigger: Python SDK benchmarks"]):::atlasWorkflow
      job_1_benchmark["benchmark"]:::atlasJob
      job_1_collect["collect"]:::atlasJob
      wf_1_Python_SDK_benchmarks --> job_1_benchmark
      job_1_benchmark --> job_1_collect
    end
    pipeline_root --> wf_1_Python_SDK_benchmarks
    subgraph sg_wf_3_CI["CI (12 jobs)"]
      direction TB
      wf_3_CI(["Trigger: CI"]):::atlasWorkflow
      job_3_ruff_format["ruff-format"]:::atlasJob
      job_3_ruff_lint["ruff-lint"]:::atlasJob
      job_3_mypy["mypy"]:::atlasJob
      wf_3_CI --> job_3_ruff_format
      wf_3_CI --> job_3_ruff_lint
      wf_3_CI --> job_3_mypy
    end
    pipeline_root --> wf_3_CI
    subgraph sg_wf_10_SDK_Compliance_Tests["SDK Compliance Tests (2 jobs)"]
      direction TB
      wf_10_SDK_Compliance_Tests(["Trigger: SDK Compliance Tests"]):::atlasWorkflow
      job_10_adapter_tests["adapter-tests"]:::atlasJob
      job_10_compliance["compliance"]:::atlasJob
      wf_10_SDK_Compliance_Tests --> job_10_adapter_tests
      wf_10_SDK_Compliance_Tests --> job_10_compliance
    end
    pipeline_root --> wf_10_SDK_Compliance_Tests
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 8 jobs)"]
    direction TB
    subgraph sg_wf_8_Release_failure_notification["Release failure notification (1 jobs)"]
      direction TB
      wf_8_Release_failure_notification(["Trigger: Release failure notification"]):::atlasWorkflow
      job_8_notify_failed["notify-failed"]:::atlasJob
      wf_8_Release_failure_notification --> job_8_notify_failed
    end
    pipeline_root --> wf_8_Release_failure_notification
    subgraph sg_wf_9_Release["Release (7 jobs)"]
      direction TB
      wf_9_Release(["Trigger: Release"]):::atlasWorkflow
      job_9_check_changesets["check-changesets"]:::atlasJob
      job_9_notify_approval_needed["notify-approval-needed"]:::atlasJob
      job_9_preserve_slack_thread["preserve-slack-thread"]:::atlasJob
      wf_9_Release --> job_9_check_changesets
      job_9_check_changesets --> job_9_notify_approval_needed
      job_9_notify_approval_needed --> job_9_preserve_slack_thread
    end
    pipeline_root --> wf_9_Release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_5_Generate_references["Generate references (1 jobs)"]
      direction TB
      wf_5_Generate_references(["Trigger: Generate references"]):::atlasWorkflow
      job_5_generate_references["generate-references"]:::atlasJob
      wf_5_Generate_references --> job_5_generate_references
    end
    pipeline_root --> wf_5_Generate_references
    subgraph sg_wf_7_PostHog_Upgrade["PostHog Upgrade (1 jobs)"]
      direction TB
      wf_7_PostHog_Upgrade(["Trigger: PostHog Upgrade"]):::atlasWorkflow
      job_7_posthog_upgrade["posthog-upgrade"]:::atlasJob
      wf_7_PostHog_Upgrade --> job_7_posthog_upgrade
    end
    pipeline_root --> wf_7_PostHog_Upgrade
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_4_CodeQL_Advanced["CodeQL Advanced (1 jobs)"]
      direction TB
      wf_4_CodeQL_Advanced(["Trigger: CodeQL Advanced"]):::atlasWorkflow
      job_4_analyze["analyze"]:::atlasJob
      wf_4_CodeQL_Advanced --> job_4_analyze
    end
    pipeline_root --> wf_4_CodeQL_Advanced
    subgraph sg_wf_11_Handle_stale_issues_and_PRs["Handle stale issues and PRs (1 jobs)"]
      direction TB
      wf_11_Handle_stale_issues_and_PRs(["Trigger: Handle stale issues and PRs"]):::atlasWorkflow
      job_11_stale["stale"]:::atlasJob
      wf_11_Handle_stale_issues_and_PRs --> job_11_stale
    end
    pipeline_root --> wf_11_Handle_stale_issues_and_PRs
  end
  subgraph sg_grp_4_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_0_Python_SDK_benchmark_report["Python SDK benchmark report (1 jobs)"]
      direction TB
      wf_0_Python_SDK_benchmark_report(["Trigger: Python SDK benchmark report"]):::atlasWorkflow
      job_0_report["report"]:::atlasJob
      wf_0_Python_SDK_benchmark_report --> job_0_report
    end
    pipeline_root --> wf_0_Python_SDK_benchmark_report
  end
  wf_more["+2 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
