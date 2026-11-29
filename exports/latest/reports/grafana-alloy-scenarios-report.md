---
title: Architecture — grafana/alloy-scenarios
description: Arc42 and Pipeline report for grafana/alloy-scenarios
---

# Repository Architecture Analysis: grafana/alloy-scenarios

## Metadata
- **SHA**: `a98cbb8c03b2b6909bbeffeac9e19b3a0be1a3f1`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 7.2
- **avg_cyclomatic_complexity**: 6.58
- **component_count**: 9
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 16.66
- **file_complexities**: 4 entry(ies)
- **files_analyzed**: 10
- **fitness_passed**: False
- **fitness_violation_count**: 2
- **framework**: Flask
- **import_edges**: 23 entry(ies)
- **loc**: 941
- **max_cognitive_complexity**: 38
- **max_cyclomatic_complexity**: 20
- **sloc**: 699

# Architecture: grafana/alloy-scenarios

## Context
- **Repository**: `grafana/alloy-scenarios`
- **SHA**: `a98cbb8c03b2b6909bbeffeac9e19b3a0be1a3f1`
- **Ecosystem**: Python
- **Framework**: Flask

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — grafana/alloy-scenarios
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    docker_compose["docker-compose : module"]:::atlasJob
    prom_config["prom-config : module"]:::atlasJob
    dashboards["dashboards : module"]:::atlasJob
    datasources["datasources : module"]:::atlasJob
    main["main : module"]:::atlasJob
    LoggingExample["LoggingExample : MODULE"]:::atlasJob
    orders_metrics["orders-metrics : MODULE"]:::atlasJob
    App["App : MODULE"]:::atlasJob
    repo_root(["grafana/alloy-scenarios"]):::atlasRoot
    repo_root --> App
    repo_root --> LoggingExample
    repo_root --> dashboards
    repo_root --> datasources
    repo_root --> docker_compose
    repo_root --> main
    repo_root --> orders_metrics
    repo_root --> prom_config
```

## Component Details
- **docker-compose** (`alloy-clustering/docker-compose.yml`): module
- **prom-config** (`alloy-clustering/prom-config.yaml`): module
- **dashboards** (`alloy-clustering/grafana/dashboards/dashboards.yaml`): module
- **datasources** (`alloy-clustering/grafana/datasources/datasources.yaml`): module
- **main** (`app-instrumentation/logging/popular-logging-frameworks/go/main.go`): module
- **LoggingExample** (`app-instrumentation/logging/popular-logging-frameworks/csharp/LoggingExample.csproj`): MODULE
- **orders-metrics** (`app-instrumentation/metrics/opentelemetry-sdk/java/pom.xml`): MODULE
- **App** (`app-instrumentation/metrics/opentelemetry-sdk/csharp/App.csproj`): MODULE
- **main** (`app-instrumentation/metrics/opentelemetry-sdk/go/main.go`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (54.81/100)
- **Technical Debt Score**: 45.19
- **Estimated Remediation Effort**: 260.63h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 53.19 | 0.20 | avg_cc=6.58, max_cc=20, duplication=16.66%, dead_code=0 |
| Dependency Health | `D` | 69.09 | 0.15 | dependencies=154, outdated=0, vulnerable=49, has_lockfile=False |
| Maintainability | `F` | 56.40 | 0.15 | avg_cognitive=7.20, max_cognitive=38, fitness_violations=2, oversized_files=0 |
| Pipeline Health | `A` | 99.00 | 0.15 | workflows=4, operational_antipatterns=1, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=239, secrets=1, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (16.66) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (38.0) exceeds policy threshold (25.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 154 | **Vulnerabilities**: 239 | **Secrets**: 1

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-3633-r77q-h3v3`** `ddtrace` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4grg-w6v8-c28g`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-562c-5r94-xh97`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5wv5-4vpf-pj6m`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-652x-xj99-gmcc`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-652x-xj99-gmcc`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-652x-xj99-gmcc`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-652x-xj99-gmcc`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-652x-xj99-gmcc`** `requests` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-68rp-wp8r-4726`** `flask` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-002`** at `log-secret-filtering/app/main.py:8` (`'Setting API_KEY=ghp_***REDACTED***',`)

### Inventory Sample
- `io.opentelemetry:opentelemetry-api` `*` (Maven, `app-instrumentation/metrics/opentelemetry-sdk/java/pom.xml`)
- `io.opentelemetry:opentelemetry-api` `*` (Maven, `app-instrumentation/traces/opentelemetry-sdk/java/pom.xml`)
- `io.opentelemetry:opentelemetry-exporter-otlp` `*` (Maven, `app-instrumentation/metrics/opentelemetry-sdk/java/pom.xml`)
- `io.opentelemetry:opentelemetry-exporter-otlp` `*` (Maven, `app-instrumentation/traces/opentelemetry-sdk/java/pom.xml`)
- `io.opentelemetry:opentelemetry-sdk` `*` (Maven, `app-instrumentation/metrics/opentelemetry-sdk/java/pom.xml`)
- `io.opentelemetry:opentelemetry-sdk` `*` (Maven, `app-instrumentation/traces/opentelemetry-sdk/java/pom.xml`)
- `io.opentelemetry:opentelemetry-sdk-extension-autoconfigure` `*` (Maven, `app-instrumentation/metrics/opentelemetry-sdk/java/pom.xml`)
- `io.opentelemetry:opentelemetry-sdk-extension-autoconfigure` `*` (Maven, `app-instrumentation/traces/opentelemetry-sdk/java/pom.xml`)
- `io.prometheus:prometheus-metrics-core` `*` (Maven, `app-instrumentation/metrics/prometheus-client/java/pom.xml`)
- `io.prometheus:prometheus-metrics-exporter-httpserver` `*` (Maven, `app-instrumentation/metrics/prometheus-client/java/pom.xml`)
- `Microsoft.Extensions.Hosting` `10.0.15` (NuGet, `app-instrumentation/logging/popular-logging-frameworks/csharp/LoggingExample.csproj`)
- `Microsoft.Extensions.Logging` `10.0.15` (NuGet, `app-instrumentation/logging/popular-logging-frameworks/csharp/LoggingExample.csproj`)
- `Microsoft.Extensions.Logging.Console` `10.0.15` (NuGet, `app-instrumentation/logging/popular-logging-frameworks/csharp/LoggingExample.csproj`)
- `OpenTelemetry` `1.17.0` (NuGet, `app-instrumentation/metrics/opentelemetry-sdk/csharp/App.csproj`)
- `OpenTelemetry` `1.17.0` (NuGet, `app-instrumentation/traces/opentelemetry-sdk/csharp/App.csproj`)
- `OpenTelemetry.Exporter.OpenTelemetryProtocol` `1.17.0` (NuGet, `app-instrumentation/metrics/opentelemetry-sdk/csharp/App.csproj`)
- `OpenTelemetry.Exporter.OpenTelemetryProtocol` `1.17.0` (NuGet, `app-instrumentation/traces/opentelemetry-sdk/csharp/App.csproj`)
- `prometheus-net.AspNetCore` `8.2.1` (NuGet, `app-instrumentation/metrics/prometheus-client/csharp/App.csproj`)
- `PyYAML` `6.0.3` (PyPI, `.github/scripts/requirements.txt`)
- `datadog` `*` (PyPI, `datadog-receiver-migration/generator/requirements.txt`)
- `ddtrace` `*` (PyPI, `datadog-receiver-migration/generator/requirements.txt`)
- `flask` `*` (PyPI, `otel-basic-tracing/app/requirements.txt`)
- `flask` `*` (PyPI, `otel-examples/cost-control/app/requirements.txt`)
- `flask` `*` (PyPI, `otel-examples/count-connector/app/requirements.txt`)
- `flask` `*` (PyPI, `otel-examples/kafka-buffer/app/requirements.txt`)
- `flask` `*` (PyPI, `otel-examples/multi-pipeline-fanout/app/requirements.txt`)
- `flask` `*` (PyPI, `otel-examples/pii-redaction/app/requirements.txt`)
- `flask` `*` (PyPI, `otel-examples/resource-enrichment/app/requirements.txt`)
- `flask` `*` (PyPI, `otel-span-metrics/app/requirements.txt`)
- `flask` `*` (PyPI, `otel-tail-sampling/app/requirements.txt`)
- ... (+124 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__github_scripts[".github/scripts"]:::atlasCategory
        mod_alloy_clustering["alloy-clustering"]:::atlasCategory
        mod_app_instrumentation_logging_popular_logging_frameworks["app-instrumentation/logging/popular-logging-frameworks"]:::atlasCategory
        mod_app_instrumentation_logging_popular_logging_frameworks_cpp["app-instrumentation/logging/popular-logging-frameworks/cpp"]:::atlasCategory
        mod_app_instrumentation_logging_popular_logging_frameworks_csharp["app-instrumentation/logging/popular-logging-frameworks/csharp"]:::atlasCategory
        mod_app_instrumentation_logging_popular_logging_frameworks_go["app-instrumentation/logging/popular-logging-frameworks/go"]:::atlasCategory
        mod_app_instrumentation_logging_popular_logging_frameworks_java["app-instrumentation/logging/popular-logging-frameworks/java"]:::atlasCategory
        mod_app_instrumentation_logging_popular_logging_frameworks_javascript["app-instrumentation/logging/popular-logging-frameworks/javascript"]:::atlasCategory
        mod_app_instrumentation_logging_popular_logging_frameworks_php["app-instrumentation/logging/popular-logging-frameworks/php"]:::atlasCategory
        mod_app_instrumentation_logging_popular_logging_frameworks_python["app-instrumentation/logging/popular-logging-frameworks/python"]:::atlasCategory
        mod_app_instrumentation_metrics_opentelemetry_sdk["app-instrumentation/metrics/opentelemetry-sdk"]:::atlasCategory
        mod_app_instrumentation_metrics_opentelemetry_sdk_csharp["app-instrumentation/metrics/opentelemetry-sdk/csharp"]:::atlasCategory
        mod_app_instrumentation_metrics_opentelemetry_sdk_go["app-instrumentation/metrics/opentelemetry-sdk/go"]:::atlasCategory
        mod_app_instrumentation_metrics_opentelemetry_sdk_java["app-instrumentation/metrics/opentelemetry-sdk/java"]:::atlasCategory
        mod_app_instrumentation_metrics_opentelemetry_sdk_node["app-instrumentation/metrics/opentelemetry-sdk/node"]:::atlasCategory
        mod_app_instrumentation_metrics_opentelemetry_sdk_python["app-instrumentation/metrics/opentelemetry-sdk/python"]:::atlasCategory
        mod_app_instrumentation_metrics_prometheus_client["app-instrumentation/metrics/prometheus-client"]:::atlasCategory
        mod_app_instrumentation_metrics_prometheus_client_csharp["app-instrumentation/metrics/prometheus-client/csharp"]:::atlasCategory
        mod_app_instrumentation_metrics_prometheus_client_go["app-instrumentation/metrics/prometheus-client/go"]:::atlasCategory
        mod_app_instrumentation_metrics_prometheus_client_java["app-instrumentation/metrics/prometheus-client/java"]:::atlasCategory
        mod_app_instrumentation_metrics_prometheus_client_node["app-instrumentation/metrics/prometheus-client/node"]:::atlasCategory
        mod_app_instrumentation_metrics_prometheus_client_python["app-instrumentation/metrics/prometheus-client/python"]:::atlasCategory
        mod_app_instrumentation_traces_opentelemetry_sdk["app-instrumentation/traces/opentelemetry-sdk"]:::atlasCategory
        mod_app_instrumentation_traces_opentelemetry_sdk_csharp["app-instrumentation/traces/opentelemetry-sdk/csharp"]:::atlasCategory
        mod_app_instrumentation_traces_opentelemetry_sdk_go["app-instrumentation/traces/opentelemetry-sdk/go"]:::atlasCategory
        mod_app_instrumentation_traces_opentelemetry_sdk_java["app-instrumentation/traces/opentelemetry-sdk/java"]:::atlasCategory
        mod_app_instrumentation_traces_opentelemetry_sdk_node["app-instrumentation/traces/opentelemetry-sdk/node"]:::atlasCategory
        mod_app_instrumentation_traces_opentelemetry_sdk_python["app-instrumentation/traces/opentelemetry-sdk/python"]:::atlasCategory
        mod_aws_firehose_logs["aws-firehose-logs"]:::atlasCategory
        mod_azure_event_hubs_logs["azure-event-hubs-logs"]:::atlasCategory
        mod_beyla_zero_code_instrumentation["beyla-zero-code-instrumentation"]:::atlasCategory
        mod_beyla_zero_code_instrumentation_app["beyla-zero-code-instrumentation/app"]:::atlasCategory
        mod_blackbox_probing["blackbox-probing"]:::atlasCategory
        mod_cloudwatch_metrics["cloudwatch-metrics"]:::atlasCategory
        mod_continuous_profiling["continuous-profiling"]:::atlasCategory
        mod_continuous_profiling_app["continuous-profiling/app"]:::atlasCategory
        mod_datadog_receiver_migration["datadog-receiver-migration"]:::atlasCategory
        mod_datadog_receiver_migration_generator["datadog-receiver-migration/generator"]:::atlasCategory
        mod_dns_service_discovery["dns-service-discovery"]:::atlasCategory
        mod_docker_monitoring["docker-monitoring"]:::atlasCategory
        mod_ebpf_host_profiling["ebpf-host-profiling"]:::atlasCategory
        mod_ebpf_host_profiling_app["ebpf-host-profiling/app"]:::atlasCategory
        mod_elasticsearch_monitoring["elasticsearch-monitoring"]:::atlasCategory
        mod_faro_frontend_observability["faro-frontend-observability"]:::atlasCategory
        mod_game_of_tracing["game-of-tracing"]:::atlasCategory
        mod_game_of_tracing_ai_opponent["game-of-tracing/ai_opponent"]:::atlasCategory
        mod_game_of_tracing_app["game-of-tracing/app"]:::atlasCategory
        mod_game_of_tracing_war_map["game-of-tracing/war_map"]:::atlasCategory
        mod_gelf_log_ingestion["gelf-log-ingestion"]:::atlasCategory
        mod_java_profiling["java-profiling"]:::atlasCategory
        mod_java_profiling_app["java-profiling/app"]:::atlasCategory
        mod_kafka["kafka"]:::atlasCategory
        mod_linux["linux"]:::atlasCategory
        mod_log_api_gateway["log-api-gateway"]:::atlasCategory
        mod_log_secret_filtering["log-secret-filtering"]:::atlasCategory
        mod_log_to_metrics["log-to-metrics"]:::atlasCategory
        mod_logs_file["logs-file"]:::atlasCategory
        mod_logs_tcp["logs-tcp"]:::atlasCategory
        mod_mail_house["mail-house"]:::atlasCategory
        mod_memcached_monitoring["memcached-monitoring"]:::atlasCategory
        mod_metric_cardinality_control["metric-cardinality-control"]:::atlasCategory
        mod_mongodb_monitoring["mongodb-monitoring"]:::atlasCategory
        mod_mssql_monitoring["mssql-monitoring"]:::atlasCategory
        mod_mysql_monitoring["mysql-monitoring"]:::atlasCategory
        mod_nginx_monitoring["nginx-monitoring"]:::atlasCategory
        mod_otel_basic_tracing["otel-basic-tracing"]:::atlasCategory
        mod_otel_basic_tracing_app["otel-basic-tracing/app"]:::atlasCategory
        mod_otel_collector_to_alloy_migration["otel-collector-to-alloy-migration"]:::atlasCategory
        mod_otel_collector_to_alloy_migration_app["otel-collector-to-alloy-migration/app"]:::atlasCategory
        mod_otel_examples_cost_control["otel-examples/cost-control"]:::atlasCategory
        mod_otel_examples_cost_control_app["otel-examples/cost-control/app"]:::atlasCategory
        mod_otel_examples_count_connector["otel-examples/count-connector"]:::atlasCategory
        mod_otel_examples_count_connector_app["otel-examples/count-connector/app"]:::atlasCategory
        mod_otel_examples_filelog_processing["otel-examples/filelog-processing"]:::atlasCategory
        mod_otel_examples_host_metrics["otel-examples/host-metrics"]:::atlasCategory
        mod_otel_examples_kafka_buffer["otel-examples/kafka-buffer"]:::atlasCategory
        mod_otel_examples_kafka_buffer_app["otel-examples/kafka-buffer/app"]:::atlasCategory
        mod_otel_examples_multi_pipeline_fanout["otel-examples/multi-pipeline-fanout"]:::atlasCategory
        mod_otel_examples_multi_pipeline_fanout_app["otel-examples/multi-pipeline-fanout/app"]:::atlasCategory
        mod_otel_examples_ottl_transform["otel-examples/ottl-transform"]:::atlasCategory
        mod_otel_examples_ottl_transform_app["otel-examples/ottl-transform/app"]:::atlasCategory
        mod_otel_examples_pii_redaction["otel-examples/pii-redaction"]:::atlasCategory
        mod_otel_examples_pii_redaction_app["otel-examples/pii-redaction/app"]:::atlasCategory
        mod_otel_examples_resource_enrichment["otel-examples/resource-enrichment"]:::atlasCategory
        mod_otel_examples_resource_enrichment_app["otel-examples/resource-enrichment/app"]:::atlasCategory
        mod_otel_examples_routing_multi_tenant["otel-examples/routing-multi-tenant"]:::atlasCategory
        mod_otel_examples_routing_multi_tenant_app["otel-examples/routing-multi-tenant/app"]:::atlasCategory
        mod_otel_jaeger_zipkin_receiver["otel-jaeger-zipkin-receiver"]:::atlasCategory
        mod_otel_jaeger_zipkin_receiver_app_jaeger_client["otel-jaeger-zipkin-receiver/app/jaeger-client"]:::atlasCategory
        mod_otel_jaeger_zipkin_receiver_app_zipkin_client["otel-jaeger-zipkin-receiver/app/zipkin-client"]:::atlasCategory
        mod_otel_loadbalancing["otel-loadbalancing"]:::atlasCategory
        mod_otel_loadbalancing_app["otel-loadbalancing/app"]:::atlasCategory
        mod_otel_metrics_pipeline["otel-metrics-pipeline"]:::atlasCategory
        mod_otel_span_metrics["otel-span-metrics"]:::atlasCategory
        mod_otel_span_metrics_app["otel-span-metrics/app"]:::atlasCategory
        mod_otel_tail_sampling["otel-tail-sampling"]:::atlasCategory
        mod_otel_tail_sampling_app["otel-tail-sampling/app"]:::atlasCategory
        mod_otel_tracing_service_graphs["otel-tracing-service-graphs"]:::atlasCategory
        mod_otel_tracing_service_graphs_app["otel-tracing-service-graphs/app"]:::atlasCategory
        mod_postgres_monitoring["postgres-monitoring"]:::atlasCategory
        mod_prometheus_pushgateway["prometheus-pushgateway"]:::atlasCategory
        mod_promtail_to_alloy_migration["promtail-to-alloy-migration"]:::atlasCategory
        mod_rabbitmq_monitoring["rabbitmq-monitoring"]:::atlasCategory
        mod_redis_monitoring["redis-monitoring"]:::atlasCategory
        mod_routing["routing"]:::atlasCategory
        mod_self_monitoring["self-monitoring"]:::atlasCategory
        mod_snmp["snmp"]:::atlasCategory
        mod_snmp_snmpd["snmp/snmpd"]:::atlasCategory
        mod_statsd_metrics["statsd-metrics"]:::atlasCategory
        mod_syslog["syslog"]:::atlasCategory
        mod_systemd_journal["systemd-journal"]:::atlasCategory
        mod_trace_delivery["trace-delivery"]:::atlasCategory
        mod_trace_delivery_app["trace-delivery/app"]:::atlasCategory
        mod_trace_log_correlation_exemplars["trace-log-correlation-exemplars"]:::atlasCategory
        mod_trace_log_correlation_exemplars_app["trace-log-correlation-exemplars/app"]:::atlasCategory
        mod_vault_secrets["vault-secrets"]:::atlasCategory
        mod_windows["windows"]:::atlasCategory
        mod_windows_events["windows-events"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_alloy_clustering_docker_compose_yml["alloy-clustering/docker-compose.yml"]:::atlasWorkflow
        art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile["app-instrumentation/logging/popular-logging-frameworks/cpp/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile["app-instrumentation/logging/popular-logging-frameworks/csharp/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml["app-instrumentation/logging/popular-logging-frameworks/docker-compose.coda.yml"]:::atlasWorkflow
        art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml["app-instrumentation/logging/popular-logging-frameworks/docker-compose.yml"]:::atlasWorkflow
        art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile["app-instrumentation/logging/popular-logging-frameworks/go/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile["app-instrumentation/logging/popular-logging-frameworks/java/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile["app-instrumentation/logging/popular-logging-frameworks/javascript/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile["app-instrumentation/logging/popular-logging-frameworks/php/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile["app-instrumentation/logging/popular-logging-frameworks/python/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile["app-instrumentation/metrics/opentelemetry-sdk/csharp/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml["app-instrumentation/metrics/opentelemetry-sdk/docker-compose.coda.yml"]:::atlasWorkflow
        art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml["app-instrumentation/metrics/opentelemetry-sdk/docker-compose.yml"]:::atlasWorkflow
        art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile["app-instrumentation/metrics/opentelemetry-sdk/go/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile["app-instrumentation/metrics/opentelemetry-sdk/java/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile["app-instrumentation/metrics/opentelemetry-sdk/node/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile["app-instrumentation/metrics/opentelemetry-sdk/python/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile["app-instrumentation/metrics/prometheus-client/csharp/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml["app-instrumentation/metrics/prometheus-client/docker-compose.coda.yml"]:::atlasWorkflow
        art_app_instrumentation_metrics_prometheus_client_docker_compose_yml["app-instrumentation/metrics/prometheus-client/docker-compose.yml"]:::atlasWorkflow
        art_app_instrumentation_metrics_prometheus_client_go_Dockerfile["app-instrumentation/metrics/prometheus-client/go/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_prometheus_client_java_Dockerfile["app-instrumentation/metrics/prometheus-client/java/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_prometheus_client_node_Dockerfile["app-instrumentation/metrics/prometheus-client/node/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_metrics_prometheus_client_python_Dockerfile["app-instrumentation/metrics/prometheus-client/python/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile["app-instrumentation/traces/opentelemetry-sdk/csharp/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml["app-instrumentation/traces/opentelemetry-sdk/docker-compose.coda.yml"]:::atlasWorkflow
        art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml["app-instrumentation/traces/opentelemetry-sdk/docker-compose.yml"]:::atlasWorkflow
        art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile["app-instrumentation/traces/opentelemetry-sdk/go/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile["app-instrumentation/traces/opentelemetry-sdk/java/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile["app-instrumentation/traces/opentelemetry-sdk/node/Dockerfile"]:::atlasWorkflow
        art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile["app-instrumentation/traces/opentelemetry-sdk/python/Dockerfile"]:::atlasWorkflow
        art_aws_firehose_logs_docker_compose_yml["aws-firehose-logs/docker-compose.yml"]:::atlasWorkflow
        art_azure_event_hubs_logs_docker_compose_yml["azure-event-hubs-logs/docker-compose.yml"]:::atlasWorkflow
        art_beyla_zero_code_instrumentation_docker_compose_coda_yml["beyla-zero-code-instrumentation/docker-compose.coda.yml"]:::atlasWorkflow
        art_beyla_zero_code_instrumentation_docker_compose_yml["beyla-zero-code-instrumentation/docker-compose.yml"]:::atlasWorkflow
        art_blackbox_probing_docker_compose_coda_yml["blackbox-probing/docker-compose.coda.yml"]:::atlasWorkflow
        art_blackbox_probing_docker_compose_yml["blackbox-probing/docker-compose.yml"]:::atlasWorkflow
        art_cloudwatch_metrics_docker_compose_yml["cloudwatch-metrics/docker-compose.yml"]:::atlasWorkflow
        art_continuous_profiling_docker_compose_coda_yml["continuous-profiling/docker-compose.coda.yml"]:::atlasWorkflow
        art_continuous_profiling_docker_compose_yml["continuous-profiling/docker-compose.yml"]:::atlasWorkflow
        art_datadog_receiver_migration_docker_compose_yml["datadog-receiver-migration/docker-compose.yml"]:::atlasWorkflow
        art_datadog_receiver_migration_generator_Dockerfile["datadog-receiver-migration/generator/Dockerfile"]:::atlasWorkflow
        art_dns_service_discovery_docker_compose_yml["dns-service-discovery/docker-compose.yml"]:::atlasWorkflow
        art_docker_monitoring_docker_compose_yml["docker-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_ebpf_host_profiling_docker_compose_coda_yml["ebpf-host-profiling/docker-compose.coda.yml"]:::atlasWorkflow
        art_ebpf_host_profiling_docker_compose_yml["ebpf-host-profiling/docker-compose.yml"]:::atlasWorkflow
        art_elasticsearch_monitoring_docker_compose_coda_yml["elasticsearch-monitoring/docker-compose.coda.yml"]:::atlasWorkflow
        art_elasticsearch_monitoring_docker_compose_yml["elasticsearch-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_faro_frontend_observability_docker_compose_coda_yml["faro-frontend-observability/docker-compose.coda.yml"]:::atlasWorkflow
        art_faro_frontend_observability_docker_compose_yml["faro-frontend-observability/docker-compose.yml"]:::atlasWorkflow
        art_game_of_tracing_ai_opponent_Dockerfile["game-of-tracing/ai_opponent/Dockerfile"]:::atlasWorkflow
        art_game_of_tracing_app_Dockerfile["game-of-tracing/app/Dockerfile"]:::atlasWorkflow
        art_game_of_tracing_docker_compose_otel_yml["game-of-tracing/docker-compose-otel.yml"]:::atlasWorkflow
        art_game_of_tracing_docker_compose_coda_yml["game-of-tracing/docker-compose.coda.yml"]:::atlasWorkflow
        art_game_of_tracing_docker_compose_yml["game-of-tracing/docker-compose.yml"]:::atlasWorkflow
        art_game_of_tracing_war_map_Dockerfile["game-of-tracing/war_map/Dockerfile"]:::atlasWorkflow
        art_gelf_log_ingestion_docker_compose_coda_yml["gelf-log-ingestion/docker-compose.coda.yml"]:::atlasWorkflow
        art_gelf_log_ingestion_docker_compose_yml["gelf-log-ingestion/docker-compose.yml"]:::atlasWorkflow
        art_java_profiling_app_Dockerfile["java-profiling/app/Dockerfile"]:::atlasWorkflow
        art_java_profiling_docker_compose_coda_yml["java-profiling/docker-compose.coda.yml"]:::atlasWorkflow
        art_java_profiling_docker_compose_yml["java-profiling/docker-compose.yml"]:::atlasWorkflow
        art_k8s_events_alloy_deployment_yaml["k8s/events/alloy-deployment.yaml"]:::atlasWorkflow
        art_k8s_events_kind_yml["k8s/events/kind.yml"]:::atlasWorkflow
        art_k8s_events_loki_values_yml["k8s/events/loki-values.yml"]:::atlasWorkflow
        art_k8s_kube_state_metrics_cadvisor_alloy_values_yml["k8s/kube-state-metrics-cadvisor/alloy-values.yml"]:::atlasWorkflow
        art_k8s_kube_state_metrics_cadvisor_grafana_values_yml["k8s/kube-state-metrics-cadvisor/grafana-values.yml"]:::atlasWorkflow
        art_k8s_kube_state_metrics_cadvisor_kind_yml["k8s/kube-state-metrics-cadvisor/kind.yml"]:::atlasWorkflow
        art_k8s_kube_state_metrics_cadvisor_ksm_values_yml["k8s/kube-state-metrics-cadvisor/ksm-values.yml"]:::atlasWorkflow
        art_k8s_kube_state_metrics_cadvisor_prometheus_values_yml["k8s/kube-state-metrics-cadvisor/prometheus-values.yml"]:::atlasWorkflow
        art_k8s_logs_killercoda_loki_values_yml["k8s/logs/killercoda/loki-values.yml"]:::atlasWorkflow
        art_k8s_logs_kind_yml["k8s/logs/kind.yml"]:::atlasWorkflow
        art_k8s_logs_loki_values_yml["k8s/logs/loki-values.yml"]:::atlasWorkflow
        art_k8s_metrics_kind_yml["k8s/metrics/kind.yml"]:::atlasWorkflow
        art_k8s_metrics_prometheus_values_yml["k8s/metrics/prometheus-values.yml"]:::atlasWorkflow
        art_k8s_profiling_grafana_values_yml["k8s/profiling/grafana-values.yml"]:::atlasWorkflow
        art_k8s_profiling_kind_yml["k8s/profiling/kind.yml"]:::atlasWorkflow
        art_k8s_prometheus_operator_probes_kind_yml["k8s/prometheus-operator-probes/kind.yml"]:::atlasWorkflow
        art_k8s_tracing_k8s_monitoring_values_yml["k8s/tracing/k8s-monitoring-values.yml"]:::atlasWorkflow
        art_k8s_tracing_kind_yml["k8s/tracing/kind.yml"]:::atlasWorkflow
        art_kafka_docker_compose_coda_yml["kafka/docker-compose.coda.yml"]:::atlasWorkflow
        art_kafka_docker_compose_yml["kafka/docker-compose.yml"]:::atlasWorkflow
        art_linux_docker_compose_yml["linux/docker-compose.yml"]:::atlasWorkflow
        art_log_api_gateway_docker_compose_coda_yml["log-api-gateway/docker-compose.coda.yml"]:::atlasWorkflow
        art_log_api_gateway_docker_compose_yml["log-api-gateway/docker-compose.yml"]:::atlasWorkflow
        art_log_secret_filtering_docker_compose_coda_yml["log-secret-filtering/docker-compose.coda.yml"]:::atlasWorkflow
        art_log_secret_filtering_docker_compose_yml["log-secret-filtering/docker-compose.yml"]:::atlasWorkflow
        art_log_to_metrics_docker_compose_coda_yml["log-to-metrics/docker-compose.coda.yml"]:::atlasWorkflow
        art_log_to_metrics_docker_compose_yml["log-to-metrics/docker-compose.yml"]:::atlasWorkflow
        art_logs_file_docker_compose_coda_yml["logs-file/docker-compose.coda.yml"]:::atlasWorkflow
        art_logs_file_docker_compose_yml["logs-file/docker-compose.yml"]:::atlasWorkflow
        art_logs_tcp_docker_compose_coda_yml["logs-tcp/docker-compose.coda.yml"]:::atlasWorkflow
        art_logs_tcp_docker_compose_yml["logs-tcp/docker-compose.yml"]:::atlasWorkflow
        art_mail_house_docker_compose_coda_yml["mail-house/docker-compose.coda.yml"]:::atlasWorkflow
        art_mail_house_docker_compose_yml["mail-house/docker-compose.yml"]:::atlasWorkflow
        art_memcached_monitoring_docker_compose_coda_yml["memcached-monitoring/docker-compose.coda.yml"]:::atlasWorkflow
        art_memcached_monitoring_docker_compose_yml["memcached-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_metric_cardinality_control_docker_compose_coda_yml["metric-cardinality-control/docker-compose.coda.yml"]:::atlasWorkflow
        art_metric_cardinality_control_docker_compose_yml["metric-cardinality-control/docker-compose.yml"]:::atlasWorkflow
        art_mongodb_monitoring_docker_compose_coda_yml["mongodb-monitoring/docker-compose.coda.yml"]:::atlasWorkflow
        art_mongodb_monitoring_docker_compose_yml["mongodb-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_mssql_monitoring_docker_compose_coda_yml["mssql-monitoring/docker-compose.coda.yml"]:::atlasWorkflow
        art_mssql_monitoring_docker_compose_yml["mssql-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_mysql_monitoring_docker_compose_coda_yml["mysql-monitoring/docker-compose.coda.yml"]:::atlasWorkflow
        art_mysql_monitoring_docker_compose_yml["mysql-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_nginx_monitoring_docker_compose_yml["nginx-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_otel_basic_tracing_app_Dockerfile["otel-basic-tracing/app/Dockerfile"]:::atlasWorkflow
        art_otel_basic_tracing_docker_compose_otel_yml["otel-basic-tracing/docker-compose-otel.yml"]:::atlasWorkflow
        art_otel_basic_tracing_docker_compose_coda_yml["otel-basic-tracing/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_basic_tracing_docker_compose_yml["otel-basic-tracing/docker-compose.yml"]:::atlasWorkflow
        art_otel_collector_to_alloy_migration_app_Dockerfile["otel-collector-to-alloy-migration/app/Dockerfile"]:::atlasWorkflow
        art_otel_collector_to_alloy_migration_docker_compose_yml["otel-collector-to-alloy-migration/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_cost_control_app_Dockerfile["otel-examples/cost-control/app/Dockerfile"]:::atlasWorkflow
        art_otel_examples_cost_control_docker_compose_coda_yml["otel-examples/cost-control/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_cost_control_docker_compose_yml["otel-examples/cost-control/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_count_connector_app_Dockerfile["otel-examples/count-connector/app/Dockerfile"]:::atlasWorkflow
        art_otel_examples_count_connector_docker_compose_coda_yml["otel-examples/count-connector/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_count_connector_docker_compose_yml["otel-examples/count-connector/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_filelog_processing_docker_compose_coda_yml["otel-examples/filelog-processing/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_filelog_processing_docker_compose_yml["otel-examples/filelog-processing/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_host_metrics_docker_compose_coda_yml["otel-examples/host-metrics/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_host_metrics_docker_compose_yml["otel-examples/host-metrics/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_kafka_buffer_app_Dockerfile["otel-examples/kafka-buffer/app/Dockerfile"]:::atlasWorkflow
        art_otel_examples_kafka_buffer_docker_compose_coda_yml["otel-examples/kafka-buffer/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_kafka_buffer_docker_compose_yml["otel-examples/kafka-buffer/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_multi_pipeline_fanout_app_Dockerfile["otel-examples/multi-pipeline-fanout/app/Dockerfile"]:::atlasWorkflow
        art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml["otel-examples/multi-pipeline-fanout/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_multi_pipeline_fanout_docker_compose_yml["otel-examples/multi-pipeline-fanout/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_ottl_transform_app_Dockerfile["otel-examples/ottl-transform/app/Dockerfile"]:::atlasWorkflow
        art_otel_examples_ottl_transform_docker_compose_coda_yml["otel-examples/ottl-transform/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_ottl_transform_docker_compose_yml["otel-examples/ottl-transform/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_pii_redaction_app_Dockerfile["otel-examples/pii-redaction/app/Dockerfile"]:::atlasWorkflow
        art_otel_examples_pii_redaction_docker_compose_coda_yml["otel-examples/pii-redaction/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_pii_redaction_docker_compose_yml["otel-examples/pii-redaction/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_resource_enrichment_app_Dockerfile["otel-examples/resource-enrichment/app/Dockerfile"]:::atlasWorkflow
        art_otel_examples_resource_enrichment_docker_compose_coda_yml["otel-examples/resource-enrichment/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_resource_enrichment_docker_compose_yml["otel-examples/resource-enrichment/docker-compose.yml"]:::atlasWorkflow
        art_otel_examples_routing_multi_tenant_docker_compose_coda_yml["otel-examples/routing-multi-tenant/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_examples_routing_multi_tenant_docker_compose_yml["otel-examples/routing-multi-tenant/docker-compose.yml"]:::atlasWorkflow
        art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml["otel-jaeger-zipkin-receiver/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_jaeger_zipkin_receiver_docker_compose_yml["otel-jaeger-zipkin-receiver/docker-compose.yml"]:::atlasWorkflow
        art_otel_loadbalancing_app_Dockerfile["otel-loadbalancing/app/Dockerfile"]:::atlasWorkflow
        art_otel_loadbalancing_docker_compose_coda_yml["otel-loadbalancing/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_loadbalancing_docker_compose_yml["otel-loadbalancing/docker-compose.yml"]:::atlasWorkflow
        art_otel_metrics_pipeline_docker_compose_otel_yml["otel-metrics-pipeline/docker-compose-otel.yml"]:::atlasWorkflow
        art_otel_metrics_pipeline_docker_compose_coda_yml["otel-metrics-pipeline/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_metrics_pipeline_docker_compose_yml["otel-metrics-pipeline/docker-compose.yml"]:::atlasWorkflow
        art_otel_span_metrics_docker_compose_otel_yml["otel-span-metrics/docker-compose-otel.yml"]:::atlasWorkflow
        art_otel_span_metrics_docker_compose_coda_yml["otel-span-metrics/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_span_metrics_docker_compose_yml["otel-span-metrics/docker-compose.yml"]:::atlasWorkflow
        art_otel_tail_sampling_app_Dockerfile["otel-tail-sampling/app/Dockerfile"]:::atlasWorkflow
        art_otel_tail_sampling_docker_compose_otel_yml["otel-tail-sampling/docker-compose-otel.yml"]:::atlasWorkflow
        art_otel_tail_sampling_docker_compose_coda_yml["otel-tail-sampling/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_tail_sampling_docker_compose_yml["otel-tail-sampling/docker-compose.yml"]:::atlasWorkflow
        art_otel_tracing_service_graphs_app_Dockerfile["otel-tracing-service-graphs/app/Dockerfile"]:::atlasWorkflow
        art_otel_tracing_service_graphs_docker_compose_otel_yml["otel-tracing-service-graphs/docker-compose-otel.yml"]:::atlasWorkflow
        art_otel_tracing_service_graphs_docker_compose_coda_yml["otel-tracing-service-graphs/docker-compose.coda.yml"]:::atlasWorkflow
        art_otel_tracing_service_graphs_docker_compose_yml["otel-tracing-service-graphs/docker-compose.yml"]:::atlasWorkflow
        art_postgres_monitoring_docker_compose_coda_yml["postgres-monitoring/docker-compose.coda.yml"]:::atlasWorkflow
        art_postgres_monitoring_docker_compose_yml["postgres-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_prometheus_pushgateway_docker_compose_yml["prometheus-pushgateway/docker-compose.yml"]:::atlasWorkflow
        art_promtail_to_alloy_migration_docker_compose_coda_yml["promtail-to-alloy-migration/docker-compose.coda.yml"]:::atlasWorkflow
        art_promtail_to_alloy_migration_docker_compose_yml["promtail-to-alloy-migration/docker-compose.yml"]:::atlasWorkflow
        art_rabbitmq_monitoring_docker_compose_coda_yml["rabbitmq-monitoring/docker-compose.coda.yml"]:::atlasWorkflow
        art_rabbitmq_monitoring_docker_compose_yml["rabbitmq-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_redis_monitoring_docker_compose_coda_yml["redis-monitoring/docker-compose.coda.yml"]:::atlasWorkflow
        art_redis_monitoring_docker_compose_yml["redis-monitoring/docker-compose.yml"]:::atlasWorkflow
        art_routing_docker_compose_yaml["routing/docker-compose.yaml"]:::atlasWorkflow
        art_self_monitoring_docker_compose_yaml["self-monitoring/docker-compose.yaml"]:::atlasWorkflow
        art_snmp_docker_compose_yml["snmp/docker-compose.yml"]:::atlasWorkflow
        art_snmp_snmpd_Dockerfile["snmp/snmpd/Dockerfile"]:::atlasWorkflow
        art_statsd_metrics_docker_compose_yml["statsd-metrics/docker-compose.yml"]:::atlasWorkflow
        art_syslog_docker_compose_coda_yml["syslog/docker-compose.coda.yml"]:::atlasWorkflow
        art_syslog_docker_compose_yml["syslog/docker-compose.yml"]:::atlasWorkflow
        art_systemd_journal_docker_compose_yml["systemd-journal/docker-compose.yml"]:::atlasWorkflow
        art_trace_delivery_app_Dockerfile["trace-delivery/app/Dockerfile"]:::atlasWorkflow
        art_trace_delivery_docker_compose_otel_yml["trace-delivery/docker-compose-otel.yml"]:::atlasWorkflow
        art_trace_delivery_docker_compose_coda_yml["trace-delivery/docker-compose.coda.yml"]:::atlasWorkflow
        art_trace_delivery_docker_compose_yml["trace-delivery/docker-compose.yml"]:::atlasWorkflow
        art_trace_log_correlation_exemplars_app_Dockerfile["trace-log-correlation-exemplars/app/Dockerfile"]:::atlasWorkflow
        art_trace_log_correlation_exemplars_docker_compose_coda_yml["trace-log-correlation-exemplars/docker-compose.coda.yml"]:::atlasWorkflow
        art_trace_log_correlation_exemplars_docker_compose_yml["trace-log-correlation-exemplars/docker-compose.yml"]:::atlasWorkflow
        art_vault_secrets_docker_compose_yml["vault-secrets/docker-compose.yml"]:::atlasWorkflow
        art_windows_events_docker_compose_yml["windows-events/docker-compose.yml"]:::atlasWorkflow
        art_windows_docker_compose_yml["windows/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_check_scenarios_docs_yml_check["check-scenarios-docs.yml#check"]:::atlasJob
        job_validate_k8s_scenarios_yml_kind_integration["validate-k8s-scenarios.yml#kind-integration"]:::atlasJob
        job_validate_k8s_scenarios_yml_validate["validate-k8s-scenarios.yml#validate"]:::atlasJob
        job_validate_scenarios_yml_scan["validate-scenarios.yml#scan"]:::atlasJob
        job_validate_scenarios_yml_smoke["validate-scenarios.yml#smoke"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_kubernetes["kubernetes"]:::atlasTarget
    end
    job_validate_k8s_scenarios_yml_kind_integration -->|DEPLOYS_TO| env_kubernetes
    job_validate_k8s_scenarios_yml_validate -->|DEPLOYS_TO| env_kubernetes
    mod__github_scripts -->|BUILT_BY| job_check_scenarios_docs_yml_check
    mod_alloy_clustering -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_cpp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_cpp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_cpp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_csharp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_csharp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_csharp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_csharp -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_csharp -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_go -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_java -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_javascript -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_javascript -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_javascript -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_javascript -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_javascript -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_javascript -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_javascript -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_php -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_php -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_php -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_aws_firehose_logs_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_cloudwatch_metrics_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_logs_file_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_logs_file_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_logs_tcp_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_mail_house_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_mail_house_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_app_instrumentation_logging_popular_logging_frameworks_python -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_go -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_java -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_datadog_receiver_migration_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_elasticsearch_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_elasticsearch_monitoring_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_kafka_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_kafka_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_events_kind_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_alloy_values_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_grafana_values_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_kind_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_ksm_values_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_prometheus_values_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_logs_kind_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_metrics_kind_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_metrics_prometheus_values_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_profiling_kind_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_prometheus_operator_probes_kind_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_tracing_kind_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_aws_firehose_logs_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_cloudwatch_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_logs_file_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_logs_file_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_logs_tcp_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_mail_house_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_mail_house_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_app_instrumentation_metrics_opentelemetry_sdk_python -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_csharp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_csharp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_csharp -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_csharp -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_app_instrumentation_metrics_prometheus_client_go -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_java -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_datadog_receiver_migration_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_elasticsearch_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_elasticsearch_monitoring_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_kafka_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_kafka_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_events_kind_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_alloy_values_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_grafana_values_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_kind_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_ksm_values_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_prometheus_values_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_logs_kind_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_metrics_kind_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_metrics_prometheus_values_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_profiling_kind_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_prometheus_operator_probes_kind_yml
    mod_app_instrumentation_metrics_prometheus_client_node -->|PACKAGED_BY| art_k8s_tracing_kind_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_aws_firehose_logs_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_cloudwatch_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_logs_file_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_logs_file_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_logs_tcp_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_mail_house_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_mail_house_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_app_instrumentation_metrics_prometheus_client_python -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_csharp -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_go -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_java -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_datadog_receiver_migration_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_elasticsearch_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_elasticsearch_monitoring_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_kafka_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_kafka_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_events_kind_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_alloy_values_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_grafana_values_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_kind_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_ksm_values_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_prometheus_values_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_logs_kind_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_metrics_kind_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_metrics_prometheus_values_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_profiling_kind_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_prometheus_operator_probes_kind_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_node -->|PACKAGED_BY| art_k8s_tracing_kind_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_aws_firehose_logs_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_cloudwatch_metrics_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_logs_file_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_logs_file_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_logs_tcp_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_mail_house_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_mail_house_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_app_instrumentation_traces_opentelemetry_sdk_python -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_aws_firehose_logs -->|PACKAGED_BY| art_aws_firehose_logs_docker_compose_yml
    mod_azure_event_hubs_logs -->|PACKAGED_BY| art_azure_event_hubs_logs_docker_compose_yml
    mod_beyla_zero_code_instrumentation -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_beyla_zero_code_instrumentation_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_blackbox_probing -->|PACKAGED_BY| art_blackbox_probing_docker_compose_coda_yml
    mod_blackbox_probing -->|PACKAGED_BY| art_blackbox_probing_docker_compose_yml
    mod_cloudwatch_metrics -->|PACKAGED_BY| art_cloudwatch_metrics_docker_compose_yml
    mod_continuous_profiling -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_continuous_profiling -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_continuous_profiling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_continuous_profiling_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_datadog_receiver_migration -->|PACKAGED_BY| art_datadog_receiver_migration_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_datadog_receiver_migration_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_datadog_receiver_migration_generator -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_dns_service_discovery -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_docker_monitoring -->|PACKAGED_BY| art_docker_monitoring_docker_compose_yml
    mod_ebpf_host_profiling -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_ebpf_host_profiling -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_ebpf_host_profiling_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_elasticsearch_monitoring -->|PACKAGED_BY| art_elasticsearch_monitoring_docker_compose_coda_yml
    mod_elasticsearch_monitoring -->|PACKAGED_BY| art_elasticsearch_monitoring_docker_compose_yml
    mod_faro_frontend_observability -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_faro_frontend_observability -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_game_of_tracing -->|BUILT_BY| job_validate_scenarios_yml_scan
    mod_game_of_tracing -->|PACKAGED_BY| art_game_of_tracing_docker_compose_otel_yml
    mod_game_of_tracing -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_game_of_tracing -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_game_of_tracing_ai_opponent -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_game_of_tracing_ai_opponent -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_game_of_tracing_ai_opponent -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_game_of_tracing_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_game_of_tracing_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_game_of_tracing_war_map -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_game_of_tracing_war_map -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_game_of_tracing_war_map -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_gelf_log_ingestion -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_gelf_log_ingestion -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_java_profiling -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_java_profiling -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_java_profiling_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_java_profiling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_java_profiling_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_java_profiling_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_kafka -->|PACKAGED_BY| art_azure_event_hubs_logs_docker_compose_yml
    mod_kafka -->|PACKAGED_BY| art_kafka_docker_compose_coda_yml
    mod_kafka -->|PACKAGED_BY| art_kafka_docker_compose_yml
    mod_kafka -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_kafka -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_linux -->|BUILT_BY| job_validate_k8s_scenarios_yml_validate
    mod_linux -->|DEPLOYED_BY| job_validate_k8s_scenarios_yml_kind_integration
    mod_linux -->|PACKAGED_BY| art_linux_docker_compose_yml
    mod_linux -->|PACKAGED_BY| art_mssql_monitoring_docker_compose_coda_yml
    mod_linux -->|PACKAGED_BY| art_mssql_monitoring_docker_compose_yml
    mod_linux -->|PACKAGED_BY| art_otel_examples_host_metrics_docker_compose_coda_yml
    mod_linux -->|PACKAGED_BY| art_otel_examples_host_metrics_docker_compose_yml
    mod_log_api_gateway -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_log_api_gateway -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_log_secret_filtering -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_log_secret_filtering -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_log_to_metrics -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_log_to_metrics -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_logs_file -->|PACKAGED_BY| art_logs_file_docker_compose_coda_yml
    mod_logs_file -->|PACKAGED_BY| art_logs_file_docker_compose_yml
    mod_logs_tcp -->|PACKAGED_BY| art_logs_tcp_docker_compose_coda_yml
    mod_logs_tcp -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_mail_house -->|PACKAGED_BY| art_mail_house_docker_compose_coda_yml
    mod_mail_house -->|PACKAGED_BY| art_mail_house_docker_compose_yml
    mod_memcached_monitoring -->|PACKAGED_BY| art_memcached_monitoring_docker_compose_coda_yml
    mod_memcached_monitoring -->|PACKAGED_BY| art_memcached_monitoring_docker_compose_yml
    mod_metric_cardinality_control -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_metric_cardinality_control -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_mongodb_monitoring -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_coda_yml
    mod_mongodb_monitoring -->|PACKAGED_BY| art_mongodb_monitoring_docker_compose_yml
    mod_mssql_monitoring -->|PACKAGED_BY| art_mssql_monitoring_docker_compose_coda_yml
    mod_mssql_monitoring -->|PACKAGED_BY| art_mssql_monitoring_docker_compose_yml
    mod_mysql_monitoring -->|PACKAGED_BY| art_mysql_monitoring_docker_compose_coda_yml
    mod_mysql_monitoring -->|PACKAGED_BY| art_mysql_monitoring_docker_compose_yml
    mod_nginx_monitoring -->|PACKAGED_BY| art_nginx_monitoring_docker_compose_yml
    mod_otel_basic_tracing -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_basic_tracing -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_basic_tracing -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_basic_tracing_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_collector_to_alloy_migration -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_collector_to_alloy_migration_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_examples_cost_control -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_examples_cost_control -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_examples_cost_control_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_examples_count_connector -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_examples_count_connector -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_examples_count_connector_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_examples_filelog_processing -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_examples_filelog_processing -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_examples_host_metrics -->|PACKAGED_BY| art_otel_examples_host_metrics_docker_compose_coda_yml
    mod_otel_examples_host_metrics -->|PACKAGED_BY| art_otel_examples_host_metrics_docker_compose_yml
    mod_otel_examples_kafka_buffer -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_examples_kafka_buffer_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_examples_multi_pipeline_fanout -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_examples_multi_pipeline_fanout_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_examples_ottl_transform -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_examples_ottl_transform -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_examples_ottl_transform_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_examples_pii_redaction -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_examples_pii_redaction -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_examples_pii_redaction_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_examples_resource_enrichment -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_examples_resource_enrichment_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_examples_routing_multi_tenant -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_examples_routing_multi_tenant_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_jaeger_zipkin_receiver -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_jaeger_zipkin_receiver -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_jaeger_zipkin_receiver_app_jaeger_client -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_jaeger_zipkin_receiver_app_jaeger_client -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_jaeger_zipkin_receiver_app_zipkin_client -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_jaeger_zipkin_receiver_app_zipkin_client -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_loadbalancing -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_loadbalancing -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_loadbalancing_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_metrics_pipeline -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_otel_yml
    mod_otel_metrics_pipeline -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_metrics_pipeline -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_span_metrics -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_otel_yml
    mod_otel_span_metrics -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_span_metrics -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_span_metrics_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_tail_sampling -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_otel_yml
    mod_otel_tail_sampling -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_tail_sampling -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_tail_sampling_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_otel_tracing_service_graphs -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_tracing_service_graphs -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_tracing_service_graphs -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_otel_tracing_service_graphs_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_postgres_monitoring -->|PACKAGED_BY| art_postgres_monitoring_docker_compose_coda_yml
    mod_postgres_monitoring -->|PACKAGED_BY| art_postgres_monitoring_docker_compose_yml
    mod_prometheus_pushgateway -->|PACKAGED_BY| art_prometheus_pushgateway_docker_compose_yml
    mod_prometheus_pushgateway -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_prometheus_values_yml
    mod_prometheus_pushgateway -->|PACKAGED_BY| art_k8s_metrics_prometheus_values_yml
    mod_promtail_to_alloy_migration -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_promtail_to_alloy_migration -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_rabbitmq_monitoring -->|PACKAGED_BY| art_rabbitmq_monitoring_docker_compose_coda_yml
    mod_rabbitmq_monitoring -->|PACKAGED_BY| art_rabbitmq_monitoring_docker_compose_yml
    mod_redis_monitoring -->|PACKAGED_BY| art_redis_monitoring_docker_compose_coda_yml
    mod_redis_monitoring -->|PACKAGED_BY| art_redis_monitoring_docker_compose_yml
    mod_routing -->|BUILT_BY| job_validate_scenarios_yml_smoke
    mod_routing -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_self_monitoring -->|BUILT_BY| job_validate_scenarios_yml_smoke
    mod_self_monitoring -->|PACKAGED_BY| art_self_monitoring_docker_compose_yaml
    mod_snmp -->|PACKAGED_BY| art_snmp_docker_compose_yml
    mod_snmp -->|PACKAGED_BY| art_snmp_snmpd_Dockerfile
    mod_snmp_snmpd -->|PACKAGED_BY| art_snmp_docker_compose_yml
    mod_snmp_snmpd -->|PACKAGED_BY| art_snmp_snmpd_Dockerfile
    mod_statsd_metrics -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_syslog -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_syslog -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_syslog -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_systemd_journal -->|PACKAGED_BY| art_systemd_journal_docker_compose_yml
    mod_trace_delivery -->|PACKAGED_BY| art_trace_delivery_docker_compose_otel_yml
    mod_trace_delivery -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_trace_delivery -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_trace_delivery_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_trace_delivery_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_trace_delivery_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_trace_delivery_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_trace_log_correlation_exemplars -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_alloy_clustering_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_cpp_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_csharp_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_java_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_javascript_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_php_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_logging_popular_logging_frameworks_python_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_csharp_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_java_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_opentelemetry_sdk_python_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_csharp_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_go_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_java_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_node_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_metrics_prometheus_client_python_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_csharp_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_java_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_app_instrumentation_traces_opentelemetry_sdk_python_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_beyla_zero_code_instrumentation_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_continuous_profiling_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_datadog_receiver_migration_generator_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_dns_service_discovery_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_ebpf_host_profiling_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_faro_frontend_observability_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_game_of_tracing_ai_opponent_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_game_of_tracing_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_game_of_tracing_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_game_of_tracing_war_map_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_gelf_log_ingestion_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_java_profiling_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_java_profiling_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_java_profiling_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_log_api_gateway_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_log_secret_filtering_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_log_to_metrics_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_logs_tcp_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_metric_cardinality_control_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_basic_tracing_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_otel_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_basic_tracing_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_collector_to_alloy_migration_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_cost_control_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_cost_control_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_count_connector_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_count_connector_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_filelog_processing_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_kafka_buffer_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_multi_pipeline_fanout_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_ottl_transform_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_pii_redaction_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_resource_enrichment_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_examples_routing_multi_tenant_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_jaeger_zipkin_receiver_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_loadbalancing_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_loadbalancing_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_metrics_pipeline_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_span_metrics_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_tail_sampling_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_tail_sampling_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_otel_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_otel_tracing_service_graphs_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_promtail_to_alloy_migration_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_routing_docker_compose_yaml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_statsd_metrics_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_syslog_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_syslog_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_trace_delivery_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_trace_delivery_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_app_Dockerfile
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_coda_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_trace_log_correlation_exemplars_docker_compose_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    mod_trace_log_correlation_exemplars_app -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    mod_vault_secrets -->|PACKAGED_BY| art_vault_secrets_docker_compose_yml
    mod_windows -->|PACKAGED_BY| art_windows_docker_compose_yml
    mod_windows_events -->|PACKAGED_BY| art_windows_events_docker_compose_yml
    art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_app_instrumentation_logging_popular_logging_frameworks_go_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_go_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_events_kind_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_alloy_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_grafana_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_kind_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_ksm_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_prometheus_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_logs_kind_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_metrics_kind_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_metrics_prometheus_values_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_kind_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_prometheus_operator_probes_kind_yml
    art_app_instrumentation_metrics_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_kind_yml
    art_app_instrumentation_metrics_prometheus_client_go_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_app_instrumentation_metrics_prometheus_client_go_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_app_instrumentation_metrics_prometheus_client_go_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_events_kind_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_alloy_values_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_grafana_values_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_kind_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_ksm_values_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_prometheus_values_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_logs_kind_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_metrics_kind_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_metrics_prometheus_values_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_kind_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_prometheus_operator_probes_kind_yml
    art_app_instrumentation_metrics_prometheus_client_node_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_kind_yml
    art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_app_instrumentation_traces_opentelemetry_sdk_go_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_events_kind_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_alloy_values_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_grafana_values_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_kind_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_ksm_values_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_prometheus_values_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_logs_kind_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_metrics_kind_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_metrics_prometheus_values_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_kind_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_prometheus_operator_probes_kind_yml
    art_app_instrumentation_traces_opentelemetry_sdk_node_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_kind_yml
    art_game_of_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_game_of_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_game_of_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_game_of_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_game_of_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_game_of_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_java_profiling_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_java_profiling_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_java_profiling_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_java_profiling_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_java_profiling_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_java_profiling_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_basic_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_basic_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_basic_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_basic_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_basic_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_basic_tracing_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_collector_to_alloy_migration_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_collector_to_alloy_migration_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_collector_to_alloy_migration_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_collector_to_alloy_migration_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_collector_to_alloy_migration_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_collector_to_alloy_migration_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_examples_cost_control_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_examples_cost_control_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_examples_cost_control_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_examples_cost_control_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_examples_cost_control_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_examples_cost_control_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_examples_count_connector_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_examples_count_connector_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_examples_count_connector_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_examples_count_connector_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_examples_count_connector_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_examples_count_connector_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_examples_kafka_buffer_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_examples_kafka_buffer_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_examples_kafka_buffer_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_examples_kafka_buffer_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_examples_kafka_buffer_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_examples_kafka_buffer_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_examples_multi_pipeline_fanout_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_examples_multi_pipeline_fanout_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_examples_multi_pipeline_fanout_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_examples_multi_pipeline_fanout_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_examples_multi_pipeline_fanout_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_examples_multi_pipeline_fanout_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_examples_ottl_transform_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_examples_ottl_transform_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_examples_ottl_transform_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_examples_ottl_transform_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_examples_ottl_transform_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_examples_ottl_transform_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_examples_pii_redaction_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_examples_pii_redaction_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_examples_pii_redaction_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_examples_pii_redaction_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_examples_pii_redaction_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_examples_pii_redaction_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_examples_resource_enrichment_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_examples_resource_enrichment_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_examples_resource_enrichment_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_examples_resource_enrichment_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_examples_resource_enrichment_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_examples_resource_enrichment_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_loadbalancing_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_loadbalancing_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_loadbalancing_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_loadbalancing_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_loadbalancing_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_loadbalancing_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_tail_sampling_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_tail_sampling_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_tail_sampling_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_tail_sampling_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_tail_sampling_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_tail_sampling_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_otel_tracing_service_graphs_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_otel_tracing_service_graphs_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_otel_tracing_service_graphs_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_otel_tracing_service_graphs_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_otel_tracing_service_graphs_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_otel_tracing_service_graphs_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_prometheus_pushgateway_docker_compose_yml -->|PACKAGED_BY| art_k8s_kube_state_metrics_cadvisor_prometheus_values_yml
    art_prometheus_pushgateway_docker_compose_yml -->|PACKAGED_BY| art_k8s_metrics_prometheus_values_yml
    art_trace_delivery_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_trace_delivery_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_trace_delivery_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_trace_delivery_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_trace_delivery_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_trace_delivery_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
    art_trace_log_correlation_exemplars_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_alloy_deployment_yaml
    art_trace_log_correlation_exemplars_app_Dockerfile -->|PACKAGED_BY| art_k8s_events_loki_values_yml
    art_trace_log_correlation_exemplars_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_killercoda_loki_values_yml
    art_trace_log_correlation_exemplars_app_Dockerfile -->|PACKAGED_BY| art_k8s_logs_loki_values_yml
    art_trace_log_correlation_exemplars_app_Dockerfile -->|PACKAGED_BY| art_k8s_profiling_grafana_values_yml
    art_trace_log_correlation_exemplars_app_Dockerfile -->|PACKAGED_BY| art_k8s_tracing_k8s_monitoring_values_yml
```

- `validate-k8s-scenarios.yml#kind-integration` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `validate-k8s-scenarios.yml#validate` (ci_job) --[DEPLOYS_TO]--> `kubernetes` (environment)
- `.github/scripts` (code_module) --[BUILT_BY]--> `check-scenarios-docs.yml#check` (ci_job)
- `alloy-clustering` (code_module) --[PACKAGED_BY]--> `alloy-clustering/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/cpp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/cpp/Dockerfile` (container)
- `app-instrumentation/logging/popular-logging-frameworks/cpp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/cpp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/csharp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/csharp/Dockerfile` (container)
- `app-instrumentation/logging/popular-logging-frameworks/csharp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/csharp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/csharp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/opentelemetry-sdk/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/csharp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/opentelemetry-sdk/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/csharp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/prometheus-client/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/csharp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/prometheus-client/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/csharp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/traces/opentelemetry-sdk/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/csharp` (code_module) --[PACKAGED_BY]--> `app-instrumentation/traces/opentelemetry-sdk/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/logging/popular-logging-frameworks/go/Dockerfile` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/opentelemetry-sdk/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/opentelemetry-sdk/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/opentelemetry-sdk/go/Dockerfile` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/opentelemetry-sdk/java/Dockerfile` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/prometheus-client/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/prometheus-client/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/prometheus-client/go/Dockerfile` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/metrics/prometheus-client/java/Dockerfile` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/traces/opentelemetry-sdk/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/traces/opentelemetry-sdk/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/traces/opentelemetry-sdk/go/Dockerfile` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `app-instrumentation/traces/opentelemetry-sdk/java/Dockerfile` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `beyla-zero-code-instrumentation/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `beyla-zero-code-instrumentation/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `continuous-profiling/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `continuous-profiling/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `ebpf-host-profiling/docker-compose.coda.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `ebpf-host-profiling/docker-compose.yml` (container)
- `app-instrumentation/logging/popular-logging-frameworks/go` (code_module) --[PACKAGED_BY]--> `game-of-tracing/docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — grafana/alloy-scenarios
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["grafana/alloy-scenarios (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_0_check_image_versions["check-image-versions (1 jobs)"]
      direction TB
      wf_0_check_image_versions(["Trigger: check-image-versions"]):::atlasWorkflow
      job_0_check["check"]:::atlasJob
      wf_0_check_image_versions --> job_0_check
    end
    pipeline_root --> wf_0_check_image_versions
    subgraph sg_wf_1_check_scenarios_docs["check-scenarios-docs (1 jobs)"]
      direction TB
      wf_1_check_scenarios_docs(["Trigger: check-scenarios-docs"]):::atlasWorkflow
      job_1_check["check"]:::atlasJob
      wf_1_check_scenarios_docs --> job_1_check
    end
    pipeline_root --> wf_1_check_scenarios_docs
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (2 workflows · 5 jobs)"]
    direction TB
    subgraph sg_wf_2_validate_k8s_scenarios["validate-k8s-scenarios (2 jobs)"]
      direction TB
      wf_2_validate_k8s_scenarios(["Trigger: validate-k8s-scenarios"]):::atlasWorkflow
      job_2_validate["validate"]:::atlasJob
      job_2_kind_integration["kind-integration"]:::atlasJob
      wf_2_validate_k8s_scenarios --> job_2_validate
      wf_2_validate_k8s_scenarios --> job_2_kind_integration
    end
    pipeline_root --> wf_2_validate_k8s_scenarios
    subgraph sg_wf_3_validate_scenarios["validate-scenarios (3 jobs)"]
      direction TB
      wf_3_validate_scenarios(["Trigger: validate-scenarios"]):::atlasWorkflow
      job_3_detect["detect"]:::atlasJob
      job_3_scan["scan"]:::atlasJob
      job_3_smoke["smoke"]:::atlasJob
      wf_3_validate_scenarios --> job_3_detect
      job_3_detect --> job_3_scan
      job_3_detect --> job_3_smoke
      job_3_scan --> job_3_smoke
    end
    pipeline_root --> wf_3_validate_scenarios
  end
```
