---
title: Architecture — getsentry/symbolic
description: Arc42 and Pipeline report for getsentry/symbolic
---

# Repository Architecture Analysis: getsentry/symbolic

## Metadata
- **SHA**: `9f4aa1fef1e8628281f1e93a6b8b04de5670e35a`
- **Primary Ecosystem**: Rust

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 0.93
- **avg_cyclomatic_complexity**: 1.52
- **component_count**: 164
- **dead_code_count**: 4
- **dead_code_symbols**: 4 entry(ies)
- **duplication_pct**: 3.13
- **file_complexities**: 21 entry(ies)
- **files_analyzed**: 183
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Rust Cargo
- **import_edges**: 100 entry(ies)
- **loc**: 54797
- **max_cognitive_complexity**: 15
- **max_cyclomatic_complexity**: 8
- **sloc**: 37602
- **test_file_count**: 376

# Architecture: getsentry/symbolic

## Context
- **Repository**: `getsentry/symbolic`
- **SHA**: `9f4aa1fef1e8628281f1e93a6b8b04de5670e35a`
- **Ecosystem**: Rust
- **Framework**: Rust Cargo

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — getsentry/symbolic
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["getsentry/symbolic (164 components)"]):::atlasRoot
    subgraph sg_dir_0_symbolic_debuginfo["symbolic-debuginfo (36)"]
      direction TB
      dir_0_symbolic_debuginfo["symbolic-debuginfo (36)"]:::atlasCategory
      sub_0_0_src["src (30)"]:::atlasWorkflow
      dir_0_symbolic_debuginfo --> sub_0_0_src
      sub_0_1_tests["tests (4)"]:::atlasWorkflow
      dir_0_symbolic_debuginfo --> sub_0_1_tests
      sub_0_2_benches["benches (1)"]:::atlasWorkflow
      dir_0_symbolic_debuginfo --> sub_0_2_benches
      sub_0_more["+1 more submodules (1)"]:::atlasMore
      dir_0_symbolic_debuginfo --> sub_0_more
    end
    repo_root --> dir_0_symbolic_debuginfo
    subgraph sg_dir_1_symbolic_symcache["symbolic-symcache (21)"]
      direction TB
      dir_1_symbolic_symcache["symbolic-symcache (21)"]:::atlasCategory
      sub_1_0_src["src (14)"]:::atlasWorkflow
      dir_1_symbolic_symcache --> sub_1_0_src
      sub_1_1_tests["tests (5)"]:::atlasWorkflow
      dir_1_symbolic_symcache --> sub_1_1_tests
      sub_1_2_benches["benches (1)"]:::atlasWorkflow
      dir_1_symbolic_symcache --> sub_1_2_benches
      sub_1_more["+1 more submodules (1)"]:::atlasMore
      dir_1_symbolic_symcache --> sub_1_more
    end
    repo_root --> dir_1_symbolic_symcache
    subgraph sg_dir_2_symbolic_ppdb["symbolic-ppdb (15)"]
      direction TB
      dir_2_symbolic_ppdb["symbolic-ppdb (15)"]:::atlasCategory
      sub_2_0_src["src (12)"]:::atlasWorkflow
      dir_2_symbolic_ppdb --> sub_2_0_src
      sub_2_1_tests["tests (2)"]:::atlasWorkflow
      dir_2_symbolic_ppdb --> sub_2_1_tests
      sub_2_2_fuzz["fuzz (1)"]:::atlasWorkflow
      dir_2_symbolic_ppdb --> sub_2_2_fuzz
    end
    repo_root --> dir_2_symbolic_ppdb
    subgraph sg_dir_3_symbolic_debuginfo_common["symbolic-debuginfo-common (14)"]
      direction TB
      dir_3_symbolic_debuginfo_common["symbolic-debuginfo-common (14)"]:::atlasCategory
      sub_3_0_src["src (12)"]:::atlasWorkflow
      dir_3_symbolic_debuginfo_common --> sub_3_0_src
      sub_3_1_src_macho["src/macho (1)"]:::atlasWorkflow
      dir_3_symbolic_debuginfo_common --> sub_3_1_src_macho
      sub_3_2_src_pdb["src/pdb (1)"]:::atlasWorkflow
      dir_3_symbolic_debuginfo_common --> sub_3_2_src_pdb
    end
    repo_root --> dir_3_symbolic_debuginfo_common
    subgraph sg_dir_4_symbolic_debuginfo_inspect["symbolic-debuginfo-inspect (10)"]
      direction TB
      dir_4_symbolic_debuginfo_inspect["symbolic-debuginfo-inspect (10)"]:::atlasCategory
      sub_4_0_src["src (7)"]:::atlasWorkflow
      dir_4_symbolic_debuginfo_inspect --> sub_4_0_src
      sub_4_1_tests["tests (3)"]:::atlasWorkflow
      dir_4_symbolic_debuginfo_inspect --> sub_4_1_tests
    end
    repo_root --> dir_4_symbolic_debuginfo_inspect
    dir_other_modules["+11 more modules (68)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 164 across 16 module group(s):

- **Module `symbolic-debuginfo`** (36 components — module: 36)
- **Module `symbolic-symcache`** (21 components — module: 21)
- **Module `symbolic-ppdb`** (15 components — module: 15)
- **Module `symbolic-debuginfo-common`** (14 components — module: 14)
- **Module `symbolic-debuginfo-inspect`** (10 components — module: 10)
- **Module `examples`** (9 components — module: 9)
- **Module `symbolic-cabi`** (9 components — module: 9)
- **Module `symbolic-common`** (9 components — module: 9)
- **Module `symbolic-demangle`** (9 components — module: 9)
- **Module `symbolic-wasm`** (9 components — module: 8, MODULE: 1)
- **Module `symbolic-unreal`** (8 components — module: 8)
- **Module `symbolic-sourcemapcache`** (6 components — module: 6)

- **@sentry/symbolic** (`symbolic-wasm/npm/package.json`): MODULE
- **archive** (`symbolic-debuginfo-inspect/src/archive.rs`): module
- **bcsymbolmap** (`symbolic-debuginfo/src/macho/bcsymbolmap.rs`): module
- **bcsymbolmap** (`symbolic-symcache/src/transform/bcsymbolmap.rs`): module
- **bench_writer** (`symbolic-symcache/benches/bench_writer.rs`): module
- **breakpad** (`symbolic-debuginfo-common/src/breakpad.rs`): module
- **breakpad** (`symbolic-debuginfo/src/breakpad.rs`): module
- **breakpad** (`symbolic-symcache/tests/breakpad.rs`): module
- **breakpad_parser** (`symbolic-debuginfo/benches/breakpad_parser.rs`): module
- **build** (`symbolic-demangle/build.rs`): module
- **byteview** (`symbolic-common/src/byteview.rs`): module
- **cell** (`symbolic-common/src/cell.rs`): module
- **cfi** (`symbolic-cabi/src/cfi.rs`): module
- **common** (`symbolic-cabi/src/common.rs`): module
- **compact** (`symbolic-debuginfo/src/macho/compact.rs`): module
- **compression** (`symbolic-debuginfo/src/elf/compression.rs`): module
- **container** (`symbolic-unreal/src/container.rs`): module
- **context** (`symbolic-unreal/src/context.rs`): module
- **convert** (`symbolic-symcache/src/v9/convert.rs`): module
- **core** (`symbolic-cabi/src/core.rs`): module
- **debuginfo** (`symbolic-cabi/src/debuginfo.rs`): module
- **debuginfo** (`symbolic-wasm/tests/debuginfo.rs`): module
- **detection** (`symbolic-debuginfo-common/src/detection.rs`): module
- **elf** (`symbolic-debuginfo-common/src/elf.rs`): module
- **error** (`symbolic-symcache/src/error.rs`): module
- **error** (`symbolic-unreal/src/error.rs`): module
- **from_object** (`symbolic-il2cpp/src/line_mapping/from_object.rs`): module
- **function_builder** (`symbolic-debuginfo/src/function_builder.rs`): module
- **function_stack** (`symbolic-debuginfo/src/pdb/function_stack.rs`): module
- **fuzz_demangle** (`symbolic-demangle/fuzz/fuzz_targets/fuzz_demangle.rs`): module
- **fuzz_objects** (`symbolic-debuginfo/fuzz/fuzz_targets/fuzz_objects.rs`): module
- **fuzz_ppdb** (`symbolic-ppdb/fuzz/fuzz_targets/fuzz_ppdb.rs`): module
- **fuzz_sourcemapcache** (`symbolic-sourcemapcache/fuzz/fuzz_targets/fuzz_sourcemapcache.rs`): module
- **fuzz_symcache_writer** (`symbolic-symcache/fuzz/fuzz_targets/fuzz_symcache_writer.rs`): module
- **fuzz_unreal** (`symbolic-unreal/fuzz/fuzz_targets/fuzz_unreal.rs`): module
- **heuristics** (`symbolic-common/src/heuristics.rs`): module
- **il2cpp** (`symbolic-symcache/src/transform/il2cpp.rs`): module
- **il2cpp** (`symbolic-wasm/src/il2cpp.rs`): module
- **il2cpp** (`symbolic-wasm/tests/il2cpp.rs`): module
- **integration** (`symbolic-sourcemapcache/tests/integration.rs`): module
- **js** (`symbolic-debuginfo/src/js.rs`): module
- **lib** (`symbolic-cabi/src/lib.rs`): module
- **lib** (`symbolic-cfi/src/lib.rs`): module
- **lib** (`symbolic-common/src/lib.rs`): module
- **lib** (`symbolic-debuginfo-common/src/lib.rs`): module
- **lib** (`symbolic-debuginfo-inspect/src/lib.rs`): module
- **lib** (`symbolic-debuginfo/src/lib.rs`): module
- **lib** (`symbolic-demangle/src/lib.rs`): module
- **lib** (`symbolic-il2cpp/src/lib.rs`): module
- **lib** (`symbolic-ppdb/src/lib.rs`): module
- **lib** (`symbolic-sourcemapcache/src/lib.rs`): module
- **lib** (`symbolic-symcache/src/lib.rs`): module
- **lib** (`symbolic-testutils/src/lib.rs`): module
- **lib** (`symbolic-unreal/src/lib.rs`): module
- **lib** (`symbolic-wasm/src/lib.rs`): module
- **lib** (`symbolic/src/lib.rs`): module
- **logs** (`symbolic-unreal/src/logs.rs`): module
- **lookup** (`symbolic-ppdb/src/cache/lookup.rs`): module
- **lookup** (`symbolic-sourcemapcache/src/lookup.rs`): module
- **lookup** (`symbolic-symcache/src/lookup.rs`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (57.67/100)
- **Technical Debt Score**: 42.33
- **Estimated Remediation Effort**: 143.71h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `B` | 87.31 | 0.20 | avg_cc=1.52, max_cc=8, duplication=3.13%, dead_code=4 |
| Dependency Health | `A` | 96.06 | 0.15 | dependencies=559, outdated=0, vulnerable=44, has_lockfile=True |
| Maintainability | `A` | 95.00 | 0.15 | avg_cognitive=0.93, max_cognitive=15, fitness_violations=0, oversized_files=1 |
| Pipeline Health | `F` | 7.00 | 0.15 | workflows=6, operational_antipatterns=22, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=104, secrets=0, pipeline_security_findings=9 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

### Workspace Packages
- **addr2line** (`examples/addr2line`, rust, cargo) -> internal deps: `symbolic`
- **debuginfo_debug** (`examples/debuginfo_debug`, rust, cargo) -> internal deps: `symbolic`
- **dump_cfi** (`examples/dump_cfi`, rust, cargo) -> internal deps: `symbolic`
- **dump_sources** (`examples/dump_sources`, rust, cargo) -> internal deps: `symbolic`
- **minidump_stackwalk** (`examples/minidump_stackwalk`, rust, cargo) -> internal deps: `symbolic`
- **object_debug** (`examples/object_debug`, rust, cargo) -> internal deps: `symbolic`
- **sourcemapcache_debug** (`examples/sourcemapcache_debug`, rust, cargo) -> internal deps: `symbolic`
- **symcache_debug** (`examples/symcache_debug`, rust, cargo) -> internal deps: `symbolic`
- **unreal_engine_crash** (`examples/unreal_engine_crash`, rust, cargo) -> internal deps: `symbolic`
- **symbolic** (`symbolic`, rust, cargo) -> internal deps: `symbolic-cfi, symbolic-common, symbolic-debuginfo, symbolic-demangle, symbolic-il2cpp, symbolic-ppdb, symbolic-sourcemapcache, symbolic-symcache, symbolic-unreal`
- **symbolic-cabi** (`symbolic-cabi`, rust, cargo) -> internal deps: `symbolic`
- **symbolic-cfi** (`symbolic-cfi`, rust, cargo) -> internal deps: `symbolic-common, symbolic-debuginfo, symbolic-testutils`
- **symbolic-common** (`symbolic-common`, rust, cargo) -> internal deps: `symbolic-testutils`
- **symbolic-debuginfo** (`symbolic-debuginfo`, rust, cargo) -> internal deps: `symbolic-common, symbolic-debuginfo-common, symbolic-ppdb, symbolic-testutils`
- **symbolic-debuginfo-common** (`symbolic-debuginfo-common`, rust, cargo) -> internal deps: `symbolic-common`
- **symbolic-debuginfo-inspect** (`symbolic-debuginfo-inspect`, rust, cargo) -> internal deps: `symbolic-common, symbolic-debuginfo, symbolic-debuginfo-common, symbolic-testutils`
- **symbolic-demangle** (`symbolic-demangle`, rust, cargo) -> internal deps: `symbolic-common`
- **symbolic-il2cpp** (`symbolic-il2cpp`, rust, cargo) -> internal deps: `symbolic-common, symbolic-debuginfo, symbolic-testutils`
- **symbolic-ppdb** (`symbolic-ppdb`, rust, cargo) -> internal deps: `symbolic-common, symbolic-debuginfo, symbolic-debuginfo-common, symbolic-testutils`
- **symbolic-sourcemapcache** (`symbolic-sourcemapcache`, rust, cargo) -> internal deps: `symbolic-common, symbolic-testutils`
- **symbolic-symcache** (`symbolic-symcache`, rust, cargo) -> internal deps: `symbolic-common, symbolic-debuginfo, symbolic-il2cpp, symbolic-testutils`
- **symbolic-testutils** (`symbolic-testutils`, rust, cargo)
- **symbolic-unreal** (`symbolic-unreal`, rust, cargo) -> internal deps: `symbolic-testutils`
- **symbolic-wasm** (`symbolic-wasm`, rust, cargo) -> internal deps: `symbolic-common, symbolic-debuginfo, symbolic-il2cpp`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 559 | **Vulnerabilities**: 104 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2grh-hm3w-w7hv`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434x-w66g-qw3r`** `bytes` `1.11.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434x-w66g-qw3r`** `bytes` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-43w2-9j62-hq99`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4q83-7cq4-p6wg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-55m5-whcv-c49c`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5wjr-9356-4wc8`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-66p5-j55p-32r9`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-69gw-hgj3-45m7`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7rrj-xr53-82p7`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8f24-6m29-wm2r`** `tracing` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8f24-6m29-wm2r`** `tracing` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8f24-6m29-wm2r`** `tracing` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8hxf-qr8p-62x4`** `zip` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-94vh-gphv-8pm8`** `zip` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9hj8-73fh-9963`** `zip` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cq8v-f236-94qc`** `rand` `0.8.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fg7r-2g4j-5cgr`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hjqx-j4rw-g7xv`** `zip` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m5pq-gvj9-9vr8`** `regex` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-m665-v7pm-7grj`** `zip` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mm7v-vpv8-xfc3`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q7v9-x93c-xqv3`** `zip` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r6v5-fh4h-64xc`** `time` `0.3.37` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r6v5-fh4h-64xc`** `time` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rr8g-9fpq-6wmg`** `tokio` `1.43.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rr8g-9fpq-6wmg`** `tokio` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rxr4-x558-x7hw`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wcg3-cvx6-7396`** `time` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wwq9-3cpr-mm53`** `hashbrown` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-wwq9-3cpr-mm53`** `hashbrown` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xwfj-jgwm-7wp5`** `tracing-subscriber` `0.3.19` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xwfj-jgwm-7wp5`** `tracing-subscriber` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xwfj-jgwm-7wp5`** `tracing-subscriber` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2018-0003`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2018-0018`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2019-0009`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2019-0012`** `smallvec` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2020-0071`** `time` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `RUSTSEC-2020-0159`** `chrono` `` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `Microsoft.SourceLink.GitHub` `1.1.1` (NuGet, `symbolic-testutils/fixtures/ppdb-sourcelink-sample/src/ppdb-sourcelink-sample.csproj`)
- `anyhow` `*` (cargo, `examples/addr2line/Cargo.toml`)
- `anyhow` `*` (cargo, `examples/debuginfo_debug/Cargo.toml`)
- `anyhow` `*` (cargo, `examples/dump_cfi/Cargo.toml`)
- `anyhow` `*` (cargo, `examples/sourcemapcache_debug/Cargo.toml`)
- `anyhow` `*` (cargo, `examples/symcache_debug/Cargo.toml`)
- `anylog` `*` (cargo, `symbolic-unreal/Cargo.toml`)
- `async-trait` `*` (cargo, `examples/minidump_stackwalk/Cargo.toml`)
- `bitflags` `*` (cargo, `symbolic-debuginfo/Cargo.toml`)
- `bitflags` `2` (cargo, `symbolic-demangle/Cargo.toml`)
- `bytes` `*` (cargo, `symbolic-unreal/Cargo.toml`)
- `chrono` `*` (cargo, `symbolic-unreal/Cargo.toml`)
- `clap` `*` (cargo, `examples/addr2line/Cargo.toml`)
- `clap` `*` (cargo, `examples/debuginfo_debug/Cargo.toml`)
- `clap` `*` (cargo, `examples/dump_cfi/Cargo.toml`)
- `clap` `*` (cargo, `examples/dump_sources/Cargo.toml`)
- `clap` `*` (cargo, `examples/minidump_stackwalk/Cargo.toml`)
- `clap` `*` (cargo, `examples/object_debug/Cargo.toml`)
- `clap` `*` (cargo, `examples/sourcemapcache_debug/Cargo.toml`)
- `clap` `*` (cargo, `examples/symcache_debug/Cargo.toml`)
- `clap` `*` (cargo, `examples/unreal_engine_crash/Cargo.toml`)
- `cpp_demangle` `*` (cargo, `symbolic-demangle/Cargo.toml`)
- `debugid` `*` (cargo, `symbolic-common/Cargo.toml`)
- `debugid` `*` (cargo, `symbolic-debuginfo/Cargo.toml`)
- `elementtree` `*` (cargo, `symbolic-debuginfo/Cargo.toml`)
- `elsa` `*` (cargo, `symbolic-debuginfo/Cargo.toml`)
- `fallible-iterator` `*` (cargo, `symbolic-debuginfo/Cargo.toml`)
- `flate2` `*` (cargo, `symbolic-debuginfo/Cargo.toml`)
- `flate2` `*` (cargo, `symbolic-ppdb/Cargo.toml`)
- `flate2` `*` (cargo, `symbolic-unreal/Cargo.toml`)
- ... (+529 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_py["py"]:::atlasCategory
        mod_symbolic["symbolic"]:::atlasCategory
        mod_symbolic_cabi["symbolic-cabi"]:::atlasCategory
        mod_symbolic_wasm["symbolic-wasm"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_build_yml_python_wheel_linux["build.yml#python-wheel-linux"]:::atlasJob
        job_build_yml_python_wheel_mac["build.yml#python-wheel-mac"]:::atlasJob
        job_ci_yml_lints["ci.yml#lints"]:::atlasJob
        job_ci_yml_test_cabi["ci.yml#test-cabi"]:::atlasJob
        job_ci_yml_test_python["ci.yml#test-python"]:::atlasJob
        job_ci_yml_test_wasm["ci.yml#test-wasm"]:::atlasJob
        job_weekly_yml_weekly_ci["weekly.yml#weekly-ci"]:::atlasJob
    end
    mod_py -->|BUILT_BY| job_build_yml_python_wheel_linux
    mod_py -->|BUILT_BY| job_build_yml_python_wheel_mac
    mod_py -->|BUILT_BY| job_ci_yml_lints
    mod_py -->|BUILT_BY| job_ci_yml_test_python
    mod_py -->|BUILT_BY| job_weekly_yml_weekly_ci
    mod_symbolic -->|BUILT_BY| job_ci_yml_test_cabi
    mod_symbolic -->|BUILT_BY| job_ci_yml_test_wasm
    mod_symbolic_cabi -->|BUILT_BY| job_ci_yml_test_cabi
    mod_symbolic_wasm -->|BUILT_BY| job_ci_yml_test_wasm
```

- `py` (code_module) --[BUILT_BY]--> `build.yml#python-wheel-linux` (ci_job)
- `py` (code_module) --[BUILT_BY]--> `build.yml#python-wheel-mac` (ci_job)
- `py` (code_module) --[BUILT_BY]--> `ci.yml#lints` (ci_job)
- `py` (code_module) --[BUILT_BY]--> `ci.yml#test-python` (ci_job)
- `py` (code_module) --[BUILT_BY]--> `weekly.yml#weekly-ci` (ci_job)
- `symbolic` (code_module) --[BUILT_BY]--> `ci.yml#test-cabi` (ci_job)
- `symbolic` (code_module) --[BUILT_BY]--> `ci.yml#test-wasm` (ci_job)
- `symbolic-cabi` (code_module) --[BUILT_BY]--> `ci.yml#test-cabi` (ci_job)
- `symbolic-wasm` (code_module) --[BUILT_BY]--> `ci.yml#test-wasm` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — getsentry/symbolic
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["getsentry/symbolic (6 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 10 jobs)"]
    direction TB
    subgraph sg_wf_1_CI["CI (8 jobs)"]
      direction TB
      wf_1_CI(["Trigger: CI"]):::atlasWorkflow
      job_1_lints["lints"]:::atlasJob
      job_1_doc_comments["doc-comments"]:::atlasJob
      job_1_test_rust["test-rust"]:::atlasJob
      wf_1_CI --> job_1_lints
      wf_1_CI --> job_1_doc_comments
      wf_1_CI --> job_1_test_rust
    end
    pipeline_root --> wf_1_CI
    subgraph sg_wf_2_Danger["Danger (1 jobs)"]
      direction TB
      wf_2_Danger(["Trigger: Danger"]):::atlasWorkflow
      job_2_danger["danger"]:::atlasJob
      wf_2_Danger --> job_2_danger
    end
    pipeline_root --> wf_2_Danger
    subgraph sg_wf_3_Enforce_License_Compliance["Enforce License Compliance (1 jobs)"]
      direction TB
      wf_3_Enforce_License_Compliance(["Trigger: Enforce License Compliance"]):::atlasWorkflow
      job_3_enforce_license_compliance["enforce-license-compliance"]:::atlasJob
      wf_3_Enforce_License_Compliance --> job_3_enforce_license_compliance
    end
    pipeline_root --> wf_3_Enforce_License_Compliance
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (2 workflows · 6 jobs)"]
    direction TB
    subgraph sg_wf_0_Release_build["Release build (5 jobs)"]
      direction TB
      wf_0_Release_build(["Trigger: Release build"]):::atlasWorkflow
      job_0_python_wheel_mac["python-wheel-mac"]:::atlasJob
      job_0_python_wheel_linux["python-wheel-linux"]:::atlasJob
      job_0_sdist["sdist"]:::atlasJob
      wf_0_Release_build --> job_0_python_wheel_mac
      wf_0_Release_build --> job_0_python_wheel_linux
      wf_0_Release_build --> job_0_sdist
    end
    pipeline_root --> wf_0_Release_build
    subgraph sg_wf_4_Release["Release (1 jobs)"]
      direction TB
      wf_4_Release(["Trigger: Release"]):::atlasWorkflow
      job_4_release["release"]:::atlasJob
      wf_4_Release --> job_4_release
    end
    pipeline_root --> wf_4_Release
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_5_Weekly_CI["Weekly CI (2 jobs)"]
      direction TB
      wf_5_Weekly_CI(["Trigger: Weekly CI"]):::atlasWorkflow
      job_5_weekly_ci["weekly-ci"]:::atlasJob
      job_5_weekly_audit["weekly-audit"]:::atlasJob
      wf_5_Weekly_CI --> job_5_weekly_ci
      wf_5_Weekly_CI --> job_5_weekly_audit
    end
    pipeline_root --> wf_5_Weekly_CI
  end
```
