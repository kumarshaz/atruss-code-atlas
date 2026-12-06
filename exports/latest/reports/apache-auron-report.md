---
title: Architecture — apache/auron
description: Arc42 and Pipeline report for apache/auron
---

# Repository Architecture Analysis: apache/auron

## Metadata
- **SHA**: `5cc54d538d19246f1dc99da046db0661cc18020c`
- **Primary Ecosystem**: Java

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.59
- **avg_cyclomatic_complexity**: 1.47
- **component_count**: 247
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 17.07
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 358
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Java Maven/Gradle
- **import_edges**: 100 entry(ies)
- **loc**: 110884
- **max_cognitive_complexity**: 40
- **max_cyclomatic_complexity**: 34
- **sloc**: 87111
- **test_file_count**: 597

# Architecture: apache/auron

## Context
- **Repository**: `apache/auron`
- **SHA**: `5cc54d538d19246f1dc99da046db0661cc18020c`
- **Ecosystem**: Java
- **Framework**: Java Maven/Gradle

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — apache/auron
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["apache/auron (247 components)"]):::atlasRoot
    subgraph sg_dir_0_native_engine["native-engine (216)"]
      direction TB
      dir_0_native_engine["native-engine (216)"]:::atlasCategory
      sub_0_0_datafusion_ext_plans["datafusion-ext-plans (124)"]:::atlasWorkflow
      dir_0_native_engine --> sub_0_0_datafusion_ext_plans
      sub_0_1_datafusion_ext_commons["datafusion-ext-commons (29)"]:::atlasWorkflow
      dir_0_native_engine --> sub_0_1_datafusion_ext_commons
      sub_0_2_datafusion_ext_functions["datafusion-ext-functions (24)"]:::atlasWorkflow
      dir_0_native_engine --> sub_0_2_datafusion_ext_functions
      sub_0_more["+5 more submodules (39)"]:::atlasMore
      dir_0_native_engine --> sub_0_more
    end
    repo_root --> dir_0_native_engine
    subgraph sg_dir_1_auron_spark_tests["auron-spark-tests (9)"]
      direction TB
      dir_1_auron_spark_tests["auron-spark-tests (9)"]:::atlasCategory
      sub_1_0__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_auron_spark_tests --> sub_1_0__module_root_
      sub_1_1_common["common (1)"]:::atlasWorkflow
      dir_1_auron_spark_tests --> sub_1_1_common
      sub_1_2_spark31["spark31 (1)"]:::atlasWorkflow
      dir_1_auron_spark_tests --> sub_1_2_spark31
      sub_1_more["+6 more submodules (6)"]:::atlasMore
      dir_1_auron_spark_tests --> sub_1_more
    end
    repo_root --> dir_1_auron_spark_tests
    dir_2_thirdparty["thirdparty (6)"]:::atlasCategory
    repo_root --> dir_2_thirdparty
    dir_3_auron_flink_extension["auron-flink-extension (4)"]:::atlasCategory
    repo_root --> dir_3_auron_flink_extension
    dir_4_dev["dev (4)"]:::atlasCategory
    repo_root --> dir_4_dev
    dir_other_modules["+8 more modules (8)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 247 across 13 module group(s):

- **Module `native-engine`** (216 components — module: 216)
- **Module `auron-spark-tests`** (9 components — MODULE: 9)
- **Module `thirdparty`** (6 components — MODULE: 6)
- **Module `auron-flink-extension`** (4 components — MODULE: 4)
- **Module `dev`** (4 components — MODULE: 3, module: 1)
- **Module `(root)`** (1 components — MODULE: 1)
- **Module `auron-core`** (1 components — MODULE: 1)
- **Module `auron-spark-ui`** (1 components — MODULE: 1)
- **Module `common`** (1 components — MODULE: 1)
- **Module `hadoop-shim`** (1 components — MODULE: 1)
- **Module `spark-extension`** (1 components — MODULE: 1)
- **Module `spark-extension-shims-spark`** (1 components — MODULE: 1)

- **acc** (`native-engine/datafusion-ext-plans/src/agg/acc.rs`): module
- **adapters** (`native-engine/datafusion-ext-functions/src/adapters.rs`): module
- **agg** (`native-engine/datafusion-ext-plans/src/agg/agg.rs`): module
- **agg_binary_hash_map** (`native-engine/datafusion-ext-plans/src/agg/agg_binary_hash_map.rs`): module
- **agg_ctx** (`native-engine/datafusion-ext-plans/src/agg/agg_ctx.rs`): module
- **agg_exec** (`native-engine/datafusion-ext-plans/src/agg_exec.rs`): module
- **agg_hash_map** (`native-engine/datafusion-ext-plans/src/agg/agg_hash_map.rs`): module
- **agg_idx_cache** (`native-engine/datafusion-ext-plans/benches/agg_idx_cache.rs`): module
- **agg_prim_hash_map** (`native-engine/datafusion-ext-plans/src/agg/agg_prim_hash_map.rs`): module
- **agg_processor** (`native-engine/datafusion-ext-plans/src/window/processors/agg_processor.rs`): module
- **agg_row_based_hash_map** (`native-engine/datafusion-ext-plans/src/agg/agg_row_based_hash_map.rs`): module
- **agg_table** (`native-engine/datafusion-ext-plans/src/agg/agg_table.rs`): module
- **alloc** (`native-engine/auron/src/alloc.rs`): module
- **array_size** (`native-engine/datafusion-ext-commons/src/arrow/array_size.rs`): module
- **array_union** (`native-engine/datafusion-ext-functions/src/brickhouse/array_union.rs`): module
- **auron-${shimName}_${scalaVersion}** (`dev/mvn-build-helper/assembly/pom.xml`): MODULE
- **auron-celeborn_${scalaVersion}** (`thirdparty/auron-celeborn-0.5/pom.xml`): MODULE
- **auron-celeborn_${scalaVersion}** (`thirdparty/auron-celeborn-0.6/pom.xml`): MODULE
- **auron-common_${scalaVersion}** (`common/pom.xml`): MODULE
- **auron-core** (`auron-core/pom.xml`): MODULE
- **auron-flink-assembly** (`auron-flink-extension/auron-flink-assembly/pom.xml`): MODULE
- **auron-flink-extension** (`auron-flink-extension/pom.xml`): MODULE
- **auron-flink-planner** (`auron-flink-extension/auron-flink-planner/pom.xml`): MODULE
- **auron-flink-runtime** (`auron-flink-extension/auron-flink-runtime/pom.xml`): MODULE
- **auron-hudi_${scalaVersion}** (`thirdparty/auron-hudi/pom.xml`): MODULE
- **auron-iceberg_${scalaVersion}** (`thirdparty/auron-iceberg/pom.xml`): MODULE
- **auron-it-${shimName}_${scalaVersion}** (`dev/auron-it/pom.xml`): MODULE
- **auron-paimon_${scalaVersion}** (`thirdparty/auron-paimon/pom.xml`): MODULE
- **auron-parent_${scalaVersion}** (`pom.xml`): MODULE
- **auron-spark-tests** (`auron-spark-tests/pom.xml`): MODULE
- **auron-spark-tests-common** (`auron-spark-tests/common/pom.xml`): MODULE
- **auron-spark-tests-spark31** (`auron-spark-tests/spark31/pom.xml`): MODULE
- **auron-spark-tests-spark32** (`auron-spark-tests/spark32/pom.xml`): MODULE
- **auron-spark-tests-spark33** (`auron-spark-tests/spark33/pom.xml`): MODULE
- **auron-spark-tests-spark34** (`auron-spark-tests/spark34/pom.xml`): MODULE
- **auron-spark-tests-spark35** (`auron-spark-tests/spark35/pom.xml`): MODULE
- **auron-spark-tests-spark40** (`auron-spark-tests/spark40/pom.xml`): MODULE
- **auron-spark-tests-spark41** (`auron-spark-tests/spark41/pom.xml`): MODULE
- **auron-spark-ui_${scalaVersion}** (`auron-spark-ui/pom.xml`): MODULE
- **auron-uniffle_${scalaVersion}** (`thirdparty/auron-uniffle/pom.xml`): MODULE
- **avg** (`native-engine/datafusion-ext-plans/src/agg/avg.rs`): module
- **batch_serde** (`native-engine/datafusion-ext-commons/src/io/batch_serde.rs`): module
- **bloom_filter** (`native-engine/datafusion-ext-plans/src/agg/bloom_filter.rs`): module
- **bloom_filter_might_contain** (`native-engine/datafusion-ext-exprs/src/bloom_filter_might_contain.rs`): module
- **boolean** (`native-engine/datafusion-ext-commons/src/arrow/boolean.rs`): module
- **broadcast_join_build_hash_map_exec** (`native-engine/datafusion-ext-plans/src/broadcast_join_build_hash_map_exec.rs`): module
- **broadcast_join_exec** (`native-engine/datafusion-ext-plans/src/broadcast_join_exec.rs`): module
- **broadcast_nest_loop_join_exec** (`native-engine/datafusion-ext-plans/src/joins/bnlj/broadcast_nest_loop_join_exec.rs`): module
- **bucket_repartitioner** (`native-engine/datafusion-ext-plans/src/joins/bucket_repartitioner.rs`): module
- **bucketed_group** (`native-engine/datafusion-ext-plans/src/joins/bucketed_group.rs`): module
- **buffered_data** (`native-engine/datafusion-ext-plans/src/shuffle/buffered_data.rs`): module
- **build** (`native-engine/auron-planner/build.rs`): module
- **byte_key_table** (`native-engine/datafusion-ext-plans/src/agg/byte_key_table.rs`): module
- **cached_exprs_evaluator** (`native-engine/datafusion-ext-plans/src/common/cached_exprs_evaluator.rs`): module
- **cast** (`native-engine/datafusion-ext-commons/src/arrow/cast.rs`): module
- **cast** (`native-engine/datafusion-ext-exprs/src/cast.rs`): module
- **coalesce** (`native-engine/datafusion-ext-commons/src/arrow/coalesce.rs`): module
- **collect** (`native-engine/datafusion-ext-plans/src/agg/brickhouse/collect.rs`): module
- **collect** (`native-engine/datafusion-ext-plans/src/agg/collect.rs`): module
- **column_pruning** (`native-engine/datafusion-ext-plans/src/common/column_pruning.rs`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (48.78/100)
- **Technical Debt Score**: 51.22
- **Estimated Remediation Effort**: 305.72h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 50.00 | 0.20 | avg_cc=1.47, max_cc=34, duplication=17.07%, dead_code=0 |
| Dependency Health | `A` | 94.51 | 0.15 | dependencies=874, outdated=0, vulnerable=96, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=0.59, max_cognitive=40, fitness_violations=3, oversized_files=5 |
| Pipeline Health | `F` | 57.00 | 0.15 | workflows=18, operational_antipatterns=16, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=217, secrets=0, pipeline_security_findings=36 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (17.07) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (40.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (34.0) exceeds policy threshold (20.0).

### Workspace Packages
- **auron** (`native-engine/auron`, rust, cargo) -> internal deps: `auron-jni-bridge, auron-memmgr, auron-planner, datafusion-ext-commons, datafusion-ext-plans`
- **auron-jni-bridge** (`native-engine/auron-jni-bridge`, rust, cargo)
- **auron-memmgr** (`native-engine/auron-memmgr`, rust, cargo) -> internal deps: `auron-jni-bridge, datafusion-ext-commons`
- **auron-planner** (`native-engine/auron-planner`, rust, cargo) -> internal deps: `datafusion-ext-exprs, datafusion-ext-functions, datafusion-ext-plans`
- **datafusion-ext-commons** (`native-engine/datafusion-ext-commons`, rust, cargo) -> internal deps: `auron-jni-bridge`
- **datafusion-ext-exprs** (`native-engine/datafusion-ext-exprs`, rust, cargo) -> internal deps: `auron-jni-bridge, datafusion-ext-commons`
- **datafusion-ext-functions** (`native-engine/datafusion-ext-functions`, rust, cargo) -> internal deps: `auron-jni-bridge, datafusion-ext-commons`
- **datafusion-ext-plans** (`native-engine/datafusion-ext-plans`, rust, cargo) -> internal deps: `auron-jni-bridge, auron-memmgr, datafusion-ext-commons, datafusion-ext-exprs, datafusion-ext-functions`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 874 | **Vulnerabilities**: 217 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2c59-37c4-qrx5`** `org.apache.parquet:parquet-avro` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2f54-v4hm-fx73`** `org.apache.flink:flink-table-api-java` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2f54-v4hm-fx73`** `org.apache.flink:flink-table-planner_2.12` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2f54-v4hm-fx73`** `org.apache.flink:flink-table-planner_2.12` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2f54-v4hm-fx73`** `org.apache.flink:flink-table-runtime` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2f54-v4hm-fx73`** `org.apache.flink:flink-table-runtime` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2f54-v4hm-fx73`** `org.apache.flink:flink-table-runtime` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-389x-839f-4rhx`** `io.netty:netty-common` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-389x-839f-4rhx`** `io.netty:netty-common` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434x-w66g-qw3r`** `bytes` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-43w2-9j62-hq99`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-43w2-9j62-hq99`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4gg5-vx3j-xwc7`** `com.google.protobuf:protobuf-java` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-53wx-pr6q-m3j5`** `org.apache.parquet:parquet-avro` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-55m5-whcv-c49c`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-55m5-whcv-c49c`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5r9g-j7jj-hw6c`** `futures-util` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5wjr-9356-4wc8`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5wjr-9356-4wc8`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5wjr-9356-4wc8`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-66p5-j55p-32r9`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-66p5-j55p-32r9`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-69gw-hgj3-45m7`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-69gw-hgj3-45m7`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g88-99wj-8mgg`** `org.apache.flink:flink-core` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-735f-pc8j-v9w8`** `com.google.protobuf:protobuf-java` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7cjc-hvxf-gqh7`** `bitvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7j44-fv4x-79g9`** `once_cell` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7j44-fv4x-79g9`** `once_cell` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7j44-fv4x-79g9`** `once_cell` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7j44-fv4x-79g9`** `once_cell` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7j44-fv4x-79g9`** `once_cell` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7j44-fv4x-79g9`** `once_cell` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7rrj-xr53-82p7`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `com.github.scopt:scopt_${scalaVersion}` `4.1.0` (Maven, `dev/auron-it/pom.xml`)
- `com.google.code.findbugs:jsr305` `1.3.9` (Maven, `auron-core/pom.xml`)
- `com.google.protobuf:protobuf-java` `*` (Maven, `dev/mvn-build-helper/proto/pom.xml`)
- `io.netty:netty-buffer` `*` (Maven, `dev/mvn-build-helper/assembly/pom.xml`)
- `io.netty:netty-buffer` `*` (Maven, `spark-extension/pom.xml`)
- `io.netty:netty-common` `*` (Maven, `dev/mvn-build-helper/assembly/pom.xml`)
- `io.netty:netty-common` `*` (Maven, `spark-extension/pom.xml`)
- `net.bytebuddy:byte-buddy` `*` (Maven, `auron-spark-tests/spark31/pom.xml`)
- `net.bytebuddy:byte-buddy` `*` (Maven, `auron-spark-tests/spark32/pom.xml`)
- `net.bytebuddy:byte-buddy` `*` (Maven, `auron-spark-tests/spark33/pom.xml`)
- `net.bytebuddy:byte-buddy` `*` (Maven, `auron-spark-tests/spark34/pom.xml`)
- `net.bytebuddy:byte-buddy` `*` (Maven, `auron-spark-tests/spark35/pom.xml`)
- `net.bytebuddy:byte-buddy` `*` (Maven, `auron-spark-tests/spark40/pom.xml`)
- `net.bytebuddy:byte-buddy` `*` (Maven, `auron-spark-tests/spark41/pom.xml`)
- `net.bytebuddy:byte-buddy` `*` (Maven, `spark-extension-shims-spark/pom.xml`)
- `net.bytebuddy:byte-buddy-agent` `*` (Maven, `auron-spark-tests/spark31/pom.xml`)
- `net.bytebuddy:byte-buddy-agent` `*` (Maven, `auron-spark-tests/spark32/pom.xml`)
- `net.bytebuddy:byte-buddy-agent` `*` (Maven, `auron-spark-tests/spark33/pom.xml`)
- `net.bytebuddy:byte-buddy-agent` `*` (Maven, `auron-spark-tests/spark34/pom.xml`)
- `net.bytebuddy:byte-buddy-agent` `*` (Maven, `auron-spark-tests/spark35/pom.xml`)
- `net.bytebuddy:byte-buddy-agent` `*` (Maven, `auron-spark-tests/spark40/pom.xml`)
- `net.bytebuddy:byte-buddy-agent` `*` (Maven, `auron-spark-tests/spark41/pom.xml`)
- `net.bytebuddy:byte-buddy-agent` `*` (Maven, `spark-extension-shims-spark/pom.xml`)
- `org.apache.arrow:arrow-c-data` `*` (Maven, `auron-core/pom.xml`)
- `org.apache.arrow:arrow-c-data` `*` (Maven, `auron-flink-extension/auron-flink-planner/pom.xml`)
- `org.apache.arrow:arrow-c-data` `*` (Maven, `auron-flink-extension/auron-flink-runtime/pom.xml`)
- `org.apache.arrow:arrow-c-data` `*` (Maven, `spark-extension-shims-spark/pom.xml`)
- `org.apache.arrow:arrow-c-data` `*` (Maven, `spark-extension/pom.xml`)
- `org.apache.arrow:arrow-compression` `*` (Maven, `auron-core/pom.xml`)
- `org.apache.arrow:arrow-compression` `*` (Maven, `auron-flink-extension/auron-flink-planner/pom.xml`)
- ... (+844 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_auron_flink_extension["auron-flink-extension"]:::atlasCategory
        mod_auron_flink_extension_auron_flink_assembly["auron-flink-extension/auron-flink-assembly"]:::atlasCategory
        mod_auron_spark_tests_common["auron-spark-tests/common"]:::atlasCategory
        mod_common["common"]:::atlasCategory
        mod_dev_auron_it["dev/auron-it"]:::atlasCategory
        mod_dev_docker_build["dev/docker-build"]:::atlasCategory
        mod_dev_docker_build_azurelinux3["dev/docker-build/azurelinux3"]:::atlasCategory
        mod_dev_docker_build_centos7["dev/docker-build/centos7"]:::atlasCategory
        mod_dev_docker_build_debian11["dev/docker-build/debian11"]:::atlasCategory
        mod_dev_docker_build_rockylinux8["dev/docker-build/rockylinux8"]:::atlasCategory
        mod_dev_docker_build_ubuntu24["dev/docker-build/ubuntu24"]:::atlasCategory
        mod_dev_mvn_build_helper_assembly["dev/mvn-build-helper/assembly"]:::atlasCategory
        mod_dev_mvn_build_helper_proto["dev/mvn-build-helper/proto"]:::atlasCategory
        mod_native_engine_auron["native-engine/auron"]:::atlasCategory
        mod_spark_extension["spark-extension"]:::atlasCategory
        mod_spark_extension_shims_spark["spark-extension-shims-spark"]:::atlasCategory
        mod_thirdparty_auron_hudi["thirdparty/auron-hudi"]:::atlasCategory
        mod_thirdparty_auron_iceberg["thirdparty/auron-iceberg"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_dev_docker_build_azurelinux3_Dockerfile["dev/docker-build/azurelinux3/Dockerfile"]:::atlasWorkflow
        art_dev_docker_build_centos7_Dockerfile["dev/docker-build/centos7/Dockerfile"]:::atlasWorkflow
        art_dev_docker_build_debian11_Dockerfile["dev/docker-build/debian11/Dockerfile"]:::atlasWorkflow
        art_dev_docker_build_docker_compose_yml["dev/docker-build/docker-compose.yml"]:::atlasWorkflow
        art_dev_docker_build_rockylinux8_Dockerfile["dev/docker-build/rockylinux8/Dockerfile"]:::atlasWorkflow
        art_dev_docker_build_ubuntu24_Dockerfile["dev/docker-build/ubuntu24/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_flink_yml_test_flink["flink.yml#test-flink"]:::atlasJob
        job_hudi_yml_test_hudi["hudi.yml#test-hudi"]:::atlasJob
        job_iceberg_yml_test_iceberg["iceberg.yml#test-iceberg"]:::atlasJob
        job_tpcds_reusable_yml_build_auron_jar["tpcds-reusable.yml#build-auron-jar"]:::atlasJob
        job_tpcds_reusable_yml_run_tpcds_test["tpcds-reusable.yml#run-tpcds-test"]:::atlasJob
    end
    mod_auron_flink_extension -->|BUILT_BY| job_flink_yml_test_flink
    mod_auron_flink_extension_auron_flink_assembly -->|BUILT_BY| job_flink_yml_test_flink
    mod_auron_spark_tests_common -->|PACKAGED_BY| art_dev_docker_build_centos7_Dockerfile
    mod_auron_spark_tests_common -->|PACKAGED_BY| art_dev_docker_build_debian11_Dockerfile
    mod_auron_spark_tests_common -->|PACKAGED_BY| art_dev_docker_build_ubuntu24_Dockerfile
    mod_common -->|DEPLOYED_BY| job_tpcds_reusable_yml_run_tpcds_test
    mod_common -->|PACKAGED_BY| art_dev_docker_build_centos7_Dockerfile
    mod_common -->|PACKAGED_BY| art_dev_docker_build_debian11_Dockerfile
    mod_common -->|PACKAGED_BY| art_dev_docker_build_ubuntu24_Dockerfile
    mod_dev_auron_it -->|BUILT_BY| job_tpcds_reusable_yml_build_auron_jar
    mod_dev_auron_it -->|DEPLOYED_BY| job_tpcds_reusable_yml_run_tpcds_test
    mod_dev_docker_build -->|PACKAGED_BY| art_dev_docker_build_docker_compose_yml
    mod_dev_docker_build_azurelinux3 -->|PACKAGED_BY| art_dev_docker_build_azurelinux3_Dockerfile
    mod_dev_docker_build_centos7 -->|PACKAGED_BY| art_dev_docker_build_centos7_Dockerfile
    mod_dev_docker_build_centos7 -->|PACKAGED_BY| art_dev_docker_build_docker_compose_yml
    mod_dev_docker_build_debian11 -->|PACKAGED_BY| art_dev_docker_build_debian11_Dockerfile
    mod_dev_docker_build_rockylinux8 -->|PACKAGED_BY| art_dev_docker_build_rockylinux8_Dockerfile
    mod_dev_docker_build_ubuntu24 -->|PACKAGED_BY| art_dev_docker_build_ubuntu24_Dockerfile
    mod_dev_mvn_build_helper_assembly -->|PACKAGED_BY| art_dev_docker_build_docker_compose_yml
    mod_dev_mvn_build_helper_proto -->|PACKAGED_BY| art_dev_docker_build_docker_compose_yml
    mod_native_engine_auron -->|PACKAGED_BY| art_dev_docker_build_azurelinux3_Dockerfile
    mod_native_engine_auron -->|PACKAGED_BY| art_dev_docker_build_debian11_Dockerfile
    mod_native_engine_auron -->|PACKAGED_BY| art_dev_docker_build_docker_compose_yml
    mod_native_engine_auron -->|PACKAGED_BY| art_dev_docker_build_rockylinux8_Dockerfile
    mod_native_engine_auron -->|PACKAGED_BY| art_dev_docker_build_ubuntu24_Dockerfile
    mod_spark_extension -->|PACKAGED_BY| art_dev_docker_build_docker_compose_yml
    mod_spark_extension_shims_spark -->|PACKAGED_BY| art_dev_docker_build_docker_compose_yml
    mod_thirdparty_auron_hudi -->|BUILT_BY| job_hudi_yml_test_hudi
    mod_thirdparty_auron_iceberg -->|BUILT_BY| job_iceberg_yml_test_iceberg
```

- `auron-flink-extension` (code_module) --[BUILT_BY]--> `flink.yml#test-flink` (ci_job)
- `auron-flink-extension/auron-flink-assembly` (code_module) --[BUILT_BY]--> `flink.yml#test-flink` (ci_job)
- `auron-spark-tests/common` (code_module) --[PACKAGED_BY]--> `dev/docker-build/centos7/Dockerfile` (container)
- `auron-spark-tests/common` (code_module) --[PACKAGED_BY]--> `dev/docker-build/debian11/Dockerfile` (container)
- `auron-spark-tests/common` (code_module) --[PACKAGED_BY]--> `dev/docker-build/ubuntu24/Dockerfile` (container)
- `common` (code_module) --[DEPLOYED_BY]--> `tpcds-reusable.yml#run-tpcds-test` (ci_job)
- `common` (code_module) --[PACKAGED_BY]--> `dev/docker-build/centos7/Dockerfile` (container)
- `common` (code_module) --[PACKAGED_BY]--> `dev/docker-build/debian11/Dockerfile` (container)
- `common` (code_module) --[PACKAGED_BY]--> `dev/docker-build/ubuntu24/Dockerfile` (container)
- `dev/auron-it` (code_module) --[BUILT_BY]--> `tpcds-reusable.yml#build-auron-jar` (ci_job)
- `dev/auron-it` (code_module) --[DEPLOYED_BY]--> `tpcds-reusable.yml#run-tpcds-test` (ci_job)
- `dev/docker-build` (code_module) --[PACKAGED_BY]--> `dev/docker-build/docker-compose.yml` (container)
- `dev/docker-build/azurelinux3` (code_module) --[PACKAGED_BY]--> `dev/docker-build/azurelinux3/Dockerfile` (container)
- `dev/docker-build/centos7` (code_module) --[PACKAGED_BY]--> `dev/docker-build/centos7/Dockerfile` (container)
- `dev/docker-build/centos7` (code_module) --[PACKAGED_BY]--> `dev/docker-build/docker-compose.yml` (container)
- `dev/docker-build/debian11` (code_module) --[PACKAGED_BY]--> `dev/docker-build/debian11/Dockerfile` (container)
- `dev/docker-build/rockylinux8` (code_module) --[PACKAGED_BY]--> `dev/docker-build/rockylinux8/Dockerfile` (container)
- `dev/docker-build/ubuntu24` (code_module) --[PACKAGED_BY]--> `dev/docker-build/ubuntu24/Dockerfile` (container)
- `dev/mvn-build-helper/assembly` (code_module) --[PACKAGED_BY]--> `dev/docker-build/docker-compose.yml` (container)
- `dev/mvn-build-helper/proto` (code_module) --[PACKAGED_BY]--> `dev/docker-build/docker-compose.yml` (container)
- `native-engine/auron` (code_module) --[PACKAGED_BY]--> `dev/docker-build/azurelinux3/Dockerfile` (container)
- `native-engine/auron` (code_module) --[PACKAGED_BY]--> `dev/docker-build/debian11/Dockerfile` (container)
- `native-engine/auron` (code_module) --[PACKAGED_BY]--> `dev/docker-build/docker-compose.yml` (container)
- `native-engine/auron` (code_module) --[PACKAGED_BY]--> `dev/docker-build/rockylinux8/Dockerfile` (container)
- `native-engine/auron` (code_module) --[PACKAGED_BY]--> `dev/docker-build/ubuntu24/Dockerfile` (container)
- `spark-extension` (code_module) --[PACKAGED_BY]--> `dev/docker-build/docker-compose.yml` (container)
- `spark-extension-shims-spark` (code_module) --[PACKAGED_BY]--> `dev/docker-build/docker-compose.yml` (container)
- `thirdparty/auron-hudi` (code_module) --[BUILT_BY]--> `hudi.yml#test-hudi` (ci_job)
- `thirdparty/auron-iceberg` (code_module) --[BUILT_BY]--> `iceberg.yml#test-iceberg` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — apache/auron
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["apache/auron (18 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (10 workflows · 19 jobs)"]
    direction TB
    subgraph sg_wf_3_Celeborn["Celeborn (1 jobs)"]
      direction TB
      wf_3_Celeborn(["Trigger: Celeborn"]):::atlasWorkflow
      job_3_test_celeborn["test-celeborn"]:::atlasJob
      wf_3_Celeborn --> job_3_test_celeborn
    end
    pipeline_root --> wf_3_Celeborn
    subgraph sg_wf_13_Close_inactive_issues_and_PRs["Close inactive issues and PRs (1 jobs)"]
      direction TB
      wf_13_Close_inactive_issues_and_PRs(["Trigger: Close inactive issues and PRs"]):::atlasWorkflow
      job_13_close_issues["close-issues"]:::atlasJob
      wf_13_Close_inactive_issues_and_PRs --> job_13_close_issues
    end
    pipeline_root --> wf_13_Close_inactive_issues_and_PRs
    subgraph sg_wf_16_TPC_DS["TPC-DS (10 jobs)"]
      direction TB
      wf_16_TPC_DS(["Trigger: TPC-DS"]):::atlasWorkflow
      job_16_test_spark_30["test-spark-30"]:::atlasJob
      job_16_test_spark_31["test-spark-31"]:::atlasJob
      job_16_test_spark_32["test-spark-32"]:::atlasJob
      wf_16_TPC_DS --> job_16_test_spark_30
      wf_16_TPC_DS --> job_16_test_spark_31
      wf_16_TPC_DS --> job_16_test_spark_32
    end
    pipeline_root --> wf_16_TPC_DS
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_8_Pull_Request_Labeler["Pull Request Labeler (1 jobs)"]
      direction TB
      wf_8_Pull_Request_Labeler(["Trigger: Pull Request Labeler"]):::atlasWorkflow
      job_8_triage["triage"]:::atlasJob
      wf_8_Pull_Request_Labeler --> job_8_triage
    end
    pipeline_root --> wf_8_Pull_Request_Labeler
    subgraph sg_wf_9_License_check["License check (1 jobs)"]
      direction TB
      wf_9_License_check(["Trigger: License check"]):::atlasWorkflow
      job_9_rat["rat"]:::atlasJob
      wf_9_License_check --> job_9_rat
    end
    pipeline_root --> wf_9_License_check
    subgraph sg_wf_11_Pull_Request_Title_Check["Pull Request Title Check (1 jobs)"]
      direction TB
      wf_11_Pull_Request_Title_Check(["Trigger: Pull Request Title Check"]):::atlasWorkflow
      job_11_pr_title_check["pr-title-check"]:::atlasJob
      wf_11_Pull_Request_Title_Check --> job_11_pr_title_check
    end
    pipeline_root --> wf_11_Pull_Request_Title_Check
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_0_Build_amd64_Releases["Build amd64 Releases (1 jobs)"]
      direction TB
      wf_0_Build_amd64_Releases(["Trigger: Build amd64 Releases"]):::atlasWorkflow
      job_0_build_snapshot["build-snapshot"]:::atlasJob
      wf_0_Build_amd64_Releases --> job_0_build_snapshot
    end
    pipeline_root --> wf_0_Build_amd64_Releases
    subgraph sg_wf_1_Build_arm_Releases["Build arm Releases (1 jobs)"]
      direction TB
      wf_1_Build_arm_Releases(["Trigger: Build arm Releases"]):::atlasWorkflow
      job_1_build_snapshot["build-snapshot"]:::atlasJob
      wf_1_Build_arm_Releases --> job_1_build_snapshot
    end
    pipeline_root --> wf_1_Build_arm_Releases
    subgraph sg_wf_2_Build_macOS_Releases["Build macOS Releases (1 jobs)"]
      direction TB
      wf_2_Build_macOS_Releases(["Trigger: Build macOS Releases"]):::atlasWorkflow
      job_2_build_snapshot["build-snapshot"]:::atlasJob
      wf_2_Build_macOS_Releases --> job_2_build_snapshot
    end
    pipeline_root --> wf_2_Build_macOS_Releases
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_15_TPC_DS_Reusable["TPC-DS Reusable (2 jobs)"]
      direction TB
      wf_15_TPC_DS_Reusable(["Trigger: TPC-DS Reusable"]):::atlasWorkflow
      job_15_build_auron_jar["build-auron-jar"]:::atlasJob
      job_15_run_tpcds_test["run-tpcds-test"]:::atlasJob
      wf_15_TPC_DS_Reusable --> job_15_build_auron_jar
      job_15_build_auron_jar --> job_15_run_tpcds_test
    end
    pipeline_root --> wf_15_TPC_DS_Reusable
  end
  wf_more["+8 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
