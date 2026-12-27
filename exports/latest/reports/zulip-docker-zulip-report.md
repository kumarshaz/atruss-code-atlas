---
title: Architecture — zulip/docker-zulip
description: Arc42 and Pipeline report for zulip/docker-zulip
---

# Repository Architecture Analysis: zulip/docker-zulip

## Metadata
- **SHA**: `c5bb6665d881461d9871e86aeced5bdbd9b949f4`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 21
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 20
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Unknown
- **import_edges**: 0 entry(ies)
- **loc**: 196
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 180
- **test_file_count**: 8

# Architecture: zulip/docker-zulip

## Context
- **Repository**: `zulip/docker-zulip`
- **SHA**: `c5bb6665d881461d9871e86aeced5bdbd9b949f4`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — zulip/docker-zulip
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    d2186123_c4d1_419f_8ff5_9dca1f194594["d2186123-c4d1-419f-8ff5-9dca1f194594 : MODULE"]:::atlasJob
    compose["compose : module"]:::atlasJob
    self_signed["self-signed : module"]:::atlasJob
    allow_empty_database["allow-empty-database : module"]:::atlasJob
    with_loadbalancer_ips["with-loadbalancer-ips : module"]:::atlasJob
    link_settings["link-settings : module"]:::atlasJob
    new_hostname["new-hostname : module"]:::atlasJob
    no_envs["no-envs : module"]:::atlasJob
    low_memory["low-memory : module"]:::atlasJob
    multiprocess["multiprocess : module"]:::atlasJob
    multithreaded["multithreaded : module"]:::atlasJob
    repo_root(["zulip/docker-zulip"]):::atlasRoot
    repo_root --> allow_empty_database
    repo_root --> compose
    repo_root --> d2186123_c4d1_419f_8ff5_9dca1f194594
    repo_root --> link_settings
    repo_root --> low_memory
    repo_root --> multiprocess
    repo_root --> multithreaded
    repo_root --> new_hostname
    repo_root --> no_envs
    repo_root --> self_signed
    repo_root --> with_loadbalancer_ips
```

## Component Details
- **d2186123-c4d1-419f-8ff5-9dca1f194594** (`package.json`): MODULE
- **compose** (`ci/backup-restore/compose.yaml`): module
- **compose** (`ci/backup-restore-volume/compose.yaml`): module
- **compose** (`ci/basic/compose.yaml`): module
- **compose** (`ci/certbot/compose.yaml`): module
- **self-signed** (`ci/certbot/self-signed.yaml`): module
- **compose** (`ci/config/compose.yaml`): module
- **allow-empty-database** (`ci/empty-database/allow-empty-database.yaml`): module
- **compose** (`ci/empty-database/compose.yaml`): module
- **compose** (`ci/http-only/compose.yaml`): module
- **with-loadbalancer-ips** (`ci/http-only/with-loadbalancer-ips.yaml`): module
- **compose** (`ci/legacy-env/compose.yaml`): module
- **compose** (`ci/manual_configuration/compose.yaml`): module
- **link-settings** (`ci/manual_configuration/link-settings.yaml`): module
- **new-hostname** (`ci/manual_configuration/new-hostname.yaml`): module
- **no-envs** (`ci/manual_configuration/no-envs.yaml`): module
- **compose** (`ci/memory/compose.yaml`): module
- **low-memory** (`ci/memory/low-memory.yaml`): module
- **multiprocess** (`ci/memory/multiprocess.yaml`): module
- **multithreaded** (`ci/memory/multithreaded.yaml`): module
- **compose** (`ci/settings/compose.yaml`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (59.20/100)
- **Technical Debt Score**: 40.80
- **Estimated Remediation Effort**: 69.70h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 91.30 | 0.15 | dependencies=46, outdated=0, vulnerable=8, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=8, operational_antipatterns=24, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=34, secrets=0, pipeline_security_findings=3 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 46 | **Vulnerabilities**: 34 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-5239-wwwm-4pmq`** `pygments` `2.19.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p39-cfhj-2xmp`** `anyio` `4.12.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-65pc-fj4g-8rjx`** `idna` `3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6q48-6c7w-9gw2`** `certifi` `2026.1.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-82r6-8w77-94w6`** `anyio` `4.12.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-82w8-qh3p-5jfq`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-86qp-5c8j-p5mr`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8988-9cw3-xx77`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c3cf-rq9c-2hg9`** `docutils` `0.22.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gc5v-m9x4-r6x2`** `requests` `2.32.5` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-gh4c-6fx4-qh6g`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jp82-jpqv-5vv3`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mf9v-mfxr-j63j`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qccp-gfcp-xxvc`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v94f-35v7-v735`** `docutils` `0.22.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-vxq7-64xx-v4gw`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wqp7-x3pw-xc5r`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-x746-7m8f-x49c`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-141`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-142`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-161`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-215`** `idna` `3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-2275`** `requests` `2.32.5` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `PYSEC-2026-2280`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-2281`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-248`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-249`** `starlette` `0.52.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-2987`** `pygments` `2.19.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4024`** `anyio` `4.12.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4025`** `anyio` `4.12.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4175`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4176`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4177`** `urllib3` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `PYSEC-2026-4320`** `certifi` `2026.1.4` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `myst-parser` `*` (PyPI, `docs/pyproject.toml`)
- `myst-parser` `5.1.0` (PyPI, `docs/uv.lock`)
- `pyyaml` `6.0.3` (PyPI, `docs/pyproject.toml`)
- `pyyaml` `6.0.3` (PyPI, `docs/uv.lock`)
- `sphinx` `*` (PyPI, `docs/pyproject.toml`)
- `sphinx` `9.1.0` (PyPI, `docs/uv.lock`)
- `sphinx-autobuild` `2025.8.25` (PyPI, `docs/pyproject.toml`)
- `sphinx-autobuild` `2025.8.25` (PyPI, `docs/uv.lock`)
- `sphinx-copybutton` `*` (PyPI, `docs/pyproject.toml`)
- `sphinx-copybutton` `0.5.2` (PyPI, `docs/uv.lock`)
- `sphinx-rtd-theme` `*` (PyPI, `docs/pyproject.toml`)
- `sphinx-rtd-theme` `3.1.0` (PyPI, `docs/uv.lock`)
- `prettier` `3.8.4` (npm, `package.json`)
- `alabaster` `1.0.0` (PyPI, `docs/uv.lock`)
- `anyio` `4.12.1` (PyPI, `docs/uv.lock`)
- `babel` `2.18.0` (PyPI, `docs/uv.lock`)
- `certifi` `2026.1.4` (PyPI, `docs/uv.lock`)
- `charset-normalizer` `3.4.4` (PyPI, `docs/uv.lock`)
- `click` `8.3.1` (PyPI, `docs/uv.lock`)
- `colorama` `0.4.6` (PyPI, `docs/uv.lock`)
- `docutils` `0.22.4` (PyPI, `docs/uv.lock`)
- `h11` `0.16.0` (PyPI, `docs/uv.lock`)
- `idna` `3.11` (PyPI, `docs/uv.lock`)
- `imagesize` `1.4.1` (PyPI, `docs/uv.lock`)
- `jinja2` `3.1.6` (PyPI, `docs/uv.lock`)
- `markdown-it-py` `4.2.0` (PyPI, `docs/uv.lock`)
- `markupsafe` `3.0.3` (PyPI, `docs/uv.lock`)
- `mdit-py-plugins` `0.6.1` (PyPI, `docs/uv.lock`)
- `mdurl` `0.1.2` (PyPI, `docs/uv.lock`)
- `packaging` `26.0` (PyPI, `docs/uv.lock`)
- ... (+16 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_ci_certbot["ci/certbot"]:::atlasCategory
        mod_ci_config["ci/config"]:::atlasCategory
        mod_ci_memory["ci/memory"]:::atlasCategory
        mod_ci_settings["ci/settings"]:::atlasCategory
        mod_d2186123_c4d1_419f_8ff5_9dca1f194594["d2186123-c4d1-419f-8ff5-9dca1f194594"]:::atlasCategory
        mod_docs["docs"]:::atlasCategory
        mod_helm_zulip["helm/zulip"]:::atlasCategory
        mod_postgresql["postgresql"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__github_workflows_dockerfile_yaml[".github/workflows/dockerfile.yaml"]:::atlasWorkflow
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_helm_zulip_Chart_yaml["helm/zulip/Chart.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_certificates_values_yaml["helm/zulip/ci/certificates-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_existing_pvc_values_yaml["helm/zulip/ci/existing-pvc-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_existing_secrets_values_yaml["helm/zulip/ci/existing-secrets-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_external_services_values_yaml["helm/zulip/ci/external-services-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_external_valuefrom_values_yaml["helm/zulip/ci/external-valuefrom-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_extra_objects_values_yaml["helm/zulip/ci/extra-objects-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_ingress_values_yaml["helm/zulip/ci/ingress-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_loadbalancer_values_yaml["helm/zulip/ci/loadbalancer-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_metadata_values_yaml["helm/zulip/ci/metadata-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_persistence_values_yaml["helm/zulip/ci/persistence-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_post_setup_values_yaml["helm/zulip/ci/post-setup-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_serviceaccount_values_yaml["helm/zulip/ci/serviceaccount-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_sidecar_values_yaml["helm/zulip/ci/sidecar-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_simple_values_yaml["helm/zulip/ci/simple-values.yaml"]:::atlasWorkflow
        art_helm_zulip_ci_valuefrom_values_yaml["helm/zulip/ci/valuefrom-values.yaml"]:::atlasWorkflow
        art_helm_zulip_templates_cm_post_setup_scripts_yaml["helm/zulip/templates/cm-post-setup-scripts.yaml"]:::atlasWorkflow
        art_helm_zulip_templates_extra_objects_yaml["helm/zulip/templates/extra-objects.yaml"]:::atlasWorkflow
        art_helm_zulip_templates_ingress_yaml["helm/zulip/templates/ingress.yaml"]:::atlasWorkflow
        art_helm_zulip_templates_pvc_yaml["helm/zulip/templates/pvc.yaml"]:::atlasWorkflow
        art_helm_zulip_templates_service_yaml["helm/zulip/templates/service.yaml"]:::atlasWorkflow
        art_helm_zulip_templates_serviceaccount_yaml["helm/zulip/templates/serviceaccount.yaml"]:::atlasWorkflow
        art_helm_zulip_templates_statefulset_yaml["helm/zulip/templates/statefulset.yaml"]:::atlasWorkflow
        art_helm_zulip_tests_configmap_test_yaml["helm/zulip/tests/configmap_test.yaml"]:::atlasWorkflow
        art_helm_zulip_tests_extra_objects_test_yaml["helm/zulip/tests/extra_objects_test.yaml"]:::atlasWorkflow
        art_helm_zulip_tests_ingress_test_yaml["helm/zulip/tests/ingress_test.yaml"]:::atlasWorkflow
        art_helm_zulip_tests_pvc_test_yaml["helm/zulip/tests/pvc_test.yaml"]:::atlasWorkflow
        art_helm_zulip_tests_service_test_yaml["helm/zulip/tests/service_test.yaml"]:::atlasWorkflow
        art_helm_zulip_tests_serviceaccount_test_yaml["helm/zulip/tests/serviceaccount_test.yaml"]:::atlasWorkflow
        art_helm_zulip_tests_statefulset_test_yaml["helm/zulip/tests/statefulset_test.yaml"]:::atlasWorkflow
        art_helm_zulip_tests_subchart_propagation_test_yaml["helm/zulip/tests/subchart_propagation_test.yaml"]:::atlasWorkflow
        art_helm_zulip_values_yaml["helm/zulip/values.yaml"]:::atlasWorkflow
        art_postgresql_Dockerfile["postgresql/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_dockerfile_build_yaml_build["dockerfile-build.yaml#build"]:::atlasJob
        job_dockerfile_yaml_build["dockerfile.yaml#build"]:::atlasJob
        job_dockerfile_yaml_helm_docs["dockerfile.yaml#helm-docs"]:::atlasJob
        job_dockerfile_yaml_helm_lint["dockerfile.yaml#helm-lint"]:::atlasJob
        job_dockerfile_yaml_helm_test["dockerfile.yaml#helm-test"]:::atlasJob
        job_dockerfile_yaml_lint["dockerfile.yaml#lint"]:::atlasJob
        job_helm_push_yaml_push["helm-push.yaml#push"]:::atlasJob
        job_postgresql_build_yaml_build["postgresql-build.yaml#build"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_azure["azure"]:::atlasTarget
        env_kubernetes["kubernetes"]:::atlasTarget
    end
    job_dockerfile_yaml_helm_lint -->|DEPLOYS_TO| env_azure
    job_dockerfile_yaml_helm_lint -->|DEPLOYS_TO| env_kubernetes
    job_dockerfile_yaml_helm_test -->|DEPLOYS_TO| env_azure
    job_dockerfile_yaml_helm_test -->|DEPLOYS_TO| env_kubernetes
    job_helm_push_yaml_push -->|DEPLOYS_TO| env_kubernetes
    mod_ci_certbot -->|PACKAGED_BY| art_Dockerfile
    mod_ci_config -->|PACKAGED_BY| art__github_workflows_dockerfile_yaml
    mod_ci_config -->|PACKAGED_BY| art_postgresql_Dockerfile
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_ci_external_services_values_yaml
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_ci_extra_objects_values_yaml
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_ci_persistence_values_yaml
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_ci_post_setup_values_yaml
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_templates_cm_post_setup_scripts_yaml
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_templates_statefulset_yaml
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_tests_configmap_test_yaml
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_tests_extra_objects_test_yaml
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_tests_statefulset_test_yaml
    mod_ci_config -->|PACKAGED_BY| art_helm_zulip_values_yaml
    mod_ci_memory -->|PACKAGED_BY| art_helm_zulip_values_yaml
    mod_ci_settings -->|PACKAGED_BY| art_Dockerfile
    mod_ci_settings -->|PACKAGED_BY| art_helm_zulip_tests_serviceaccount_test_yaml
    mod_ci_settings -->|PACKAGED_BY| art_helm_zulip_values_yaml
    mod_d2186123_c4d1_419f_8ff5_9dca1f194594 -->|BUILT_BY| job_dockerfile_build_yaml_build
    mod_d2186123_c4d1_419f_8ff5_9dca1f194594 -->|BUILT_BY| job_dockerfile_yaml_build
    mod_d2186123_c4d1_419f_8ff5_9dca1f194594 -->|PACKAGED_BY| art_Dockerfile
    mod_docs -->|PACKAGED_BY| art__github_workflows_dockerfile_yaml
    mod_docs -->|PACKAGED_BY| art_Dockerfile
    mod_docs -->|PACKAGED_BY| art_helm_zulip_values_yaml
    mod_helm_zulip -->|BUILT_BY| job_dockerfile_yaml_helm_docs
    mod_helm_zulip -->|BUILT_BY| job_helm_push_yaml_push
    mod_helm_zulip -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    mod_helm_zulip -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    mod_helm_zulip -->|PACKAGED_BY| art__github_workflows_dockerfile_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_Dockerfile
    mod_helm_zulip -->|PACKAGED_BY| art_postgresql_Dockerfile
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_Chart_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_certificates_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_existing_pvc_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_existing_secrets_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_external_services_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_external_valuefrom_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_extra_objects_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_ingress_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_loadbalancer_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_metadata_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_persistence_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_post_setup_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_serviceaccount_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_sidecar_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_simple_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_ci_valuefrom_values_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_templates_cm_post_setup_scripts_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_templates_extra_objects_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_templates_ingress_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_templates_pvc_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_templates_service_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_templates_serviceaccount_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_templates_statefulset_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_tests_configmap_test_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_tests_extra_objects_test_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_tests_ingress_test_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_tests_pvc_test_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_tests_service_test_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_tests_serviceaccount_test_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_tests_statefulset_test_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_tests_subchart_propagation_test_yaml
    mod_helm_zulip -->|PACKAGED_BY| art_helm_zulip_values_yaml
    mod_postgresql -->|BUILT_BY| job_dockerfile_yaml_lint
    mod_postgresql -->|BUILT_BY| job_postgresql_build_yaml_build
    mod_postgresql -->|PACKAGED_BY| art__github_workflows_dockerfile_yaml
    mod_postgresql -->|PACKAGED_BY| art_Dockerfile
    mod_postgresql -->|PACKAGED_BY| art_postgresql_Dockerfile
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_Chart_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_certificates_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_existing_pvc_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_existing_secrets_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_external_services_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_external_valuefrom_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_extra_objects_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_ingress_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_loadbalancer_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_metadata_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_persistence_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_post_setup_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_serviceaccount_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_sidecar_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_simple_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_ci_valuefrom_values_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_tests_subchart_propagation_test_yaml
    mod_postgresql -->|PACKAGED_BY| art_helm_zulip_values_yaml
    art_Dockerfile -->|BUILT_BY| job_dockerfile_build_yaml_build
    art_Dockerfile -->|BUILT_BY| job_dockerfile_yaml_build
    art_Dockerfile -->|BUILT_BY| job_postgresql_build_yaml_build
    art_postgresql_Dockerfile -->|BUILT_BY| job_dockerfile_yaml_lint
    art_postgresql_Dockerfile -->|BUILT_BY| job_postgresql_build_yaml_build
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_Chart_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_certificates_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_existing_pvc_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_existing_secrets_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_external_services_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_external_valuefrom_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_extra_objects_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_ingress_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_loadbalancer_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_metadata_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_persistence_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_post_setup_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_serviceaccount_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_sidecar_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_simple_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_ci_valuefrom_values_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_tests_subchart_propagation_test_yaml
    art_postgresql_Dockerfile -->|PACKAGED_BY| art_helm_zulip_values_yaml
    art_helm_zulip_Chart_yaml -->|BUILT_BY| job_dockerfile_yaml_helm_docs
    art_helm_zulip_Chart_yaml -->|BUILT_BY| job_helm_push_yaml_push
    art_helm_zulip_Chart_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_Chart_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_certificates_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_certificates_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_existing_pvc_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_existing_pvc_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_existing_secrets_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_existing_secrets_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_external_services_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_external_services_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_external_valuefrom_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_external_valuefrom_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_extra_objects_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_extra_objects_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_ingress_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_ingress_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_loadbalancer_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_loadbalancer_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_metadata_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_metadata_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_persistence_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_persistence_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_post_setup_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_post_setup_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_serviceaccount_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_serviceaccount_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_sidecar_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_sidecar_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_simple_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_simple_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_ci_valuefrom_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_ci_valuefrom_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
    art_helm_zulip_values_yaml -->|BUILT_BY| job_dockerfile_yaml_helm_docs
    art_helm_zulip_values_yaml -->|BUILT_BY| job_helm_push_yaml_push
    art_helm_zulip_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_lint
    art_helm_zulip_values_yaml -->|DEPLOYED_BY| job_dockerfile_yaml_helm_test
```

- `dockerfile.yaml#helm-lint` (ci_job) --[DEPLOYS_TO]--> `azure` (environment)
- `dockerfile.yaml#helm-lint` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `dockerfile.yaml#helm-test` (ci_job) --[DEPLOYS_TO]--> `azure` (environment)
- `dockerfile.yaml#helm-test` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `helm-push.yaml#push` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `ci/certbot` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `ci/config` (code_module) --[PACKAGED_BY]--> `.github/workflows/dockerfile.yaml` (container)
- `ci/config` (code_module) --[PACKAGED_BY]--> `postgresql/Dockerfile` (container)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/ci/external-services-values.yaml` (iac)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/ci/extra-objects-values.yaml` (iac)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/ci/persistence-values.yaml` (iac)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/ci/post-setup-values.yaml` (iac)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/templates/cm-post-setup-scripts.yaml` (iac)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/templates/statefulset.yaml` (iac)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/tests/configmap_test.yaml` (iac)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/tests/extra_objects_test.yaml` (iac)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/tests/statefulset_test.yaml` (iac)
- `ci/config` (code_module) --[PACKAGED_BY]--> `helm/zulip/values.yaml` (iac)
- `ci/memory` (code_module) --[PACKAGED_BY]--> `helm/zulip/values.yaml` (iac)
- `ci/settings` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `ci/settings` (code_module) --[PACKAGED_BY]--> `helm/zulip/tests/serviceaccount_test.yaml` (iac)
- `ci/settings` (code_module) --[PACKAGED_BY]--> `helm/zulip/values.yaml` (iac)
- `d2186123-c4d1-419f-8ff5-9dca1f194594` (code_module) --[BUILT_BY]--> `dockerfile-build.yaml#build` (ci_job)
- `d2186123-c4d1-419f-8ff5-9dca1f194594` (code_module) --[BUILT_BY]--> `dockerfile.yaml#build` (ci_job)
- `d2186123-c4d1-419f-8ff5-9dca1f194594` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `docs` (code_module) --[PACKAGED_BY]--> `.github/workflows/dockerfile.yaml` (container)
- `docs` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `docs` (code_module) --[PACKAGED_BY]--> `helm/zulip/values.yaml` (iac)
- `helm/zulip` (code_module) --[BUILT_BY]--> `dockerfile.yaml#helm-docs` (ci_job)
- `helm/zulip` (code_module) --[BUILT_BY]--> `helm-push.yaml#push` (ci_job)
- `helm/zulip` (code_module) --[DEPLOYED_BY]--> `dockerfile.yaml#helm-lint` (ci_job)
- `helm/zulip` (code_module) --[DEPLOYED_BY]--> `dockerfile.yaml#helm-test` (ci_job)
- `helm/zulip` (code_module) --[PACKAGED_BY]--> `.github/workflows/dockerfile.yaml` (container)
- `helm/zulip` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `helm/zulip` (code_module) --[PACKAGED_BY]--> `postgresql/Dockerfile` (container)
- `helm/zulip` (code_module) --[PACKAGED_BY]--> `helm/zulip/Chart.yaml` (iac)
- `helm/zulip` (code_module) --[PACKAGED_BY]--> `helm/zulip/ci/certificates-values.yaml` (iac)
- `helm/zulip` (code_module) --[PACKAGED_BY]--> `helm/zulip/ci/existing-pvc-values.yaml` (iac)
- `helm/zulip` (code_module) --[PACKAGED_BY]--> `helm/zulip/ci/existing-secrets-values.yaml` (iac)
- `helm/zulip` (code_module) --[PACKAGED_BY]--> `helm/zulip/ci/external-services-values.yaml` (iac)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — zulip/docker-zulip
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["zulip/docker-zulip (8 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (6 workflows · 14 jobs)"]
    direction TB
    subgraph sg_wf_0_Build_and_push_images_to_ghcr_io_zulip_zulip_server["Build and push images to ghcr.io/zulip/zulip-server (3 jobs)"]
      direction TB
      wf_0_Build_and_push_images_to_ghcr_io_zulip_zulip_server(["Trigger: Build and push images to ghcr.io/zulip/zulip-server"]):::atlasWorkflow
      job_0_build["build"]:::atlasJob
      job_0_merge["merge"]:::atlasJob
      job_0_release["release"]:::atlasJob
      wf_0_Build_and_push_images_to_ghcr_io_zulip_zulip_server --> job_0_build
      job_0_build --> job_0_merge
      job_0_merge --> job_0_release
    end
    pipeline_root --> wf_0_Build_and_push_images_to_ghcr_io_zulip_zulip_server
    subgraph sg_wf_1_Dockerfile_lint_and_build["Dockerfile lint and build (7 jobs)"]
      direction TB
      wf_1_Dockerfile_lint_and_build(["Trigger: Dockerfile lint and build"]):::atlasWorkflow
      job_1_lint["lint"]:::atlasJob
      job_1_build["build"]:::atlasJob
      job_1_helm_docs["helm-docs"]:::atlasJob
      wf_1_Dockerfile_lint_and_build --> job_1_lint
      job_1_lint --> job_1_build
      wf_1_Dockerfile_lint_and_build --> job_1_helm_docs
    end
    pipeline_root --> wf_1_Dockerfile_lint_and_build
    subgraph sg_wf_2_Push_Helm_chart_to_ghcr_io_zulip_helm_charts_zulip["Push Helm chart to ghcr.io/zulip/helm-charts/zulip (1 jobs)"]
      direction TB
      wf_2_Push_Helm_chart_to_ghcr_io_zulip_helm_charts_zulip(["Trigger: Push Helm chart to ghcr.io/zulip/helm-charts/zulip"]):::atlasWorkflow
      job_2_push["push"]:::atlasJob
      wf_2_Push_Helm_chart_to_ghcr_io_zulip_helm_charts_zulip --> job_2_push
    end
    pipeline_root --> wf_2_Push_Helm_chart_to_ghcr_io_zulip_helm_charts_zulip
    subgraph sg_wf_4_Lint_markdown_files_prettier["Lint markdown files prettier (1 jobs)"]
      direction TB
      wf_4_Lint_markdown_files_prettier(["Trigger: Lint markdown files prettier"]):::atlasWorkflow
      job_4_prettier["prettier"]:::atlasJob
      wf_4_Lint_markdown_files_prettier --> job_4_prettier
    end
    pipeline_root --> wf_4_Lint_markdown_files_prettier
    subgraph sg_wf_5_Shell_check_and_lint["Shell check and lint (1 jobs)"]
      direction TB
      wf_5_Shell_check_and_lint(["Trigger: Shell check and lint"]):::atlasWorkflow
      job_5_shellcheck["shellcheck"]:::atlasJob
      wf_5_Shell_check_and_lint --> job_5_shellcheck
    end
    pipeline_root --> wf_5_Shell_check_and_lint
    subgraph sg_wf_6_Spelling["Spelling (1 jobs)"]
      direction TB
      wf_6_Spelling(["Trigger: Spelling"]):::atlasWorkflow
      job_6_spelling["spelling"]:::atlasJob
      wf_6_Spelling --> job_6_spelling
    end
    pipeline_root --> wf_6_Spelling
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_3_Build_and_push_images_to_ghcr_io_zulip_zulip_postgresql["Build and push images to ghcr.io/zulip/zulip-postgresql (1 jobs)"]
      direction TB
      wf_3_Build_and_push_images_to_ghcr_io_zulip_zulip_postgresql(["Trigger: Build and push images to ghcr.io/zulip/zulip-postgresql"]):::atlasWorkflow
      job_3_build["build"]:::atlasJob
      wf_3_Build_and_push_images_to_ghcr_io_zulip_zulip_postgresql --> job_3_build
    end
    pipeline_root --> wf_3_Build_and_push_images_to_ghcr_io_zulip_zulip_postgresql
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_7_GitHub_Actions_Security_Analysis_with_zizmor["GitHub Actions Security Analysis with zizmor (1 jobs)"]
      direction TB
      wf_7_GitHub_Actions_Security_Analysis_with_zizmor(["Trigger: GitHub Actions Security Analysis with zizmor"]):::atlasWorkflow
      job_7_zizmor["zizmor"]:::atlasJob
      wf_7_GitHub_Actions_Security_Analysis_with_zizmor --> job_7_zizmor
    end
    pipeline_root --> wf_7_GitHub_Actions_Security_Analysis_with_zizmor
  end
```
