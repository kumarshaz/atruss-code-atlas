---
title: Architecture — discourse/discourse-activity-pub
description: Arc42 and Pipeline report for discourse/discourse-activity-pub
---

# Repository Architecture Analysis: discourse/discourse-activity-pub

## Metadata
- **SHA**: `bc08202aa94cdb74159c0aec1e3d2c47b88a8f66`
- **Primary Ecosystem**: Ruby

## Quality Metrics
- **ast_engine**: fallback
- **avg_cognitive_complexity**: 0.0
- **avg_cyclomatic_complexity**: 0.0
- **component_count**: 250
- **dead_code_count**: 0
- **dead_code_symbols**: 0 entry(ies)
- **duplication_pct**: 0.0
- **file_complexities**: 0 entry(ies)
- **files_analyzed**: 256
- **fitness_passed**: True
- **fitness_violation_count**: 0
- **framework**: Ruby on Rails
- **import_edges**: 0 entry(ies)
- **loc**: 30716
- **max_cognitive_complexity**: 0
- **max_cyclomatic_complexity**: 0
- **sloc**: 25752
- **test_file_count**: 19

# Architecture: discourse/discourse-activity-pub

## Context
- **Repository**: `discourse/discourse-activity-pub`
- **SHA**: `bc08202aa94cdb74159c0aec1e3d2c47b88a8f66`
- **Ecosystem**: Ruby
- **Framework**: Ruby on Rails

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — discourse/discourse-activity-pub
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["discourse/discourse-activity-pub (250 components)"]):::atlasRoot
    subgraph sg_dir_0_spec["spec (87)"]
      direction TB
      dir_0_spec["spec (87)"]:::atlasCategory
      sub_0_0_lib["lib (41)"]:::atlasWorkflow
      dir_0_spec --> sub_0_0_lib
      sub_0_1_requests["requests (22)"]:::atlasWorkflow
      dir_0_spec --> sub_0_1_requests
      sub_0_2_fabricators["fabricators (9)"]:::atlasWorkflow
      dir_0_spec --> sub_0_2_fabricators
      sub_0_more["+6 more submodules (15)"]:::atlasMore
      dir_0_spec --> sub_0_more
    end
    repo_root --> dir_0_spec
    subgraph sg_dir_1_app["app (80)"]
      direction TB
      dir_1_app["app (80)"]:::atlasCategory
      sub_1_0_serializers["serializers (33)"]:::atlasWorkflow
      dir_1_app --> sub_1_0_serializers
      sub_1_1_models["models (22)"]:::atlasWorkflow
      dir_1_app --> sub_1_1_models
      sub_1_2_controllers["controllers (20)"]:::atlasWorkflow
      dir_1_app --> sub_1_2_controllers
      sub_1_more["+1 more submodules (5)"]:::atlasMore
      dir_1_app --> sub_1_more
    end
    repo_root --> dir_1_app
    subgraph sg_dir_2_lib["lib (57)"]
      direction TB
      dir_2_lib["lib (57)"]:::atlasCategory
      sub_2_0_discourse_activity_pub_a_p["discourse_activity_pub/a_p (30)"]:::atlasWorkflow
      dir_2_lib --> sub_2_0_discourse_activity_pub_a_p
      sub_2_1_discourse_activity_pub["discourse_activity_pub (20)"]:::atlasWorkflow
      dir_2_lib --> sub_2_1_discourse_activity_pub
      sub_2_2_discourse_activity_pub_bulk["discourse_activity_pub/bulk (4)"]:::atlasWorkflow
      dir_2_lib --> sub_2_2_discourse_activity_pub_bulk
      sub_2_more["+3 more submodules (3)"]:::atlasMore
      dir_2_lib --> sub_2_more
    end
    repo_root --> dir_2_lib
    dir_3_db["db (24)"]:::atlasCategory
    repo_root --> dir_3_db
    dir_4__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_4__root_
    dir_other_modules["+1 more modules (1)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 250 across 6 module group(s):

- **Module `spec`** (87 components — module: 87)
- **Module `app`** (80 components — module: 80)
- **Module `lib`** (57 components — module: 57)
- **Module `db`** (24 components — module: 24)
- **Module `(root)`** (1 components — module: 1)
- **Module `config`** (1 components — module: 1)

- **20230227144934_create_discourse_activity_pub_actors** (`db/migrate/20230227144934_create_discourse_activity_pub_actors.rb`): module
- **20230303134743_create_discourse_activity_pub_activities** (`db/migrate/20230303134743_create_discourse_activity_pub_activities.rb`): module
- **20230307102318_create_discourse_activity_pub_follows** (`db/migrate/20230307102318_create_discourse_activity_pub_follows.rb`): module
- **20230316073856_create_discourse_activity_pub_objects** (`db/migrate/20230316073856_create_discourse_activity_pub_objects.rb`): module
- **20230713131335_add_visibility_to_discourse_activity_pub_activities** (`db/migrate/20230713131335_add_visibility_to_discourse_activity_pub_activities.rb`): module
- **20230720101019_add_icon_to_discourse_activity_pub_actors** (`db/migrate/20230720101019_add_icon_to_discourse_activity_pub_actors.rb`): module
- **20230726115815_add_full_topic_support_to_discourse_activity_pub_object** (`db/migrate/20230726115815_add_full_topic_support_to_discourse_activity_pub_object.rb`): module
- **20230803082740_cast_discourse_activity_pub_activity_object_id_to_integer** (`db/migrate/20230803082740_cast_discourse_activity_pub_activity_object_id_to_integer.rb`): module
- **20230807055430_create_discourse_activity_pub_collections** (`db/migrate/20230807055430_create_discourse_activity_pub_collections.rb`): module
- **20231118142617_add_name_to_discourse_activity_pub_objects** (`db/migrate/20231118142617_add_name_to_discourse_activity_pub_objects.rb`): module
- **20231122103419_add_shared_inbox_to_discourse_activity_pub_actors** (`db/migrate/20231122103419_add_shared_inbox_to_discourse_activity_pub_actors.rb`): module
- **20231128200910_add_addressing_to_discourse_activity_pub** (`db/migrate/20231128200910_add_addressing_to_discourse_activity_pub.rb`): module
- **20231213105108_add_attributed_to_to_discourse_activity_pub_objects** (`db/migrate/20231213105108_add_attributed_to_to_discourse_activity_pub_objects.rb`): module
- **20240222124517_add_uniqueness_to_discourse_activity_pub_model_associations** (`db/migrate/20240222124517_add_uniqueness_to_discourse_activity_pub_model_associations.rb`): module
- **20240408094914_add_model_custom_fields_to_discourse_activity_pub_actor** (`db/migrate/20240408094914_add_model_custom_fields_to_discourse_activity_pub_actor.rb`): module
- **20241014115600_alter_activity_pub_ids_to_bigint** (`db/migrate/20241014115600_alter_activity_pub_ids_to_bigint.rb`): module
- **20241111133654_create_discourse_activity_pub_clients** (`db/migrate/20241111133654_create_discourse_activity_pub_clients.rb`): module
- **20241111134510_create_discourse_activity_pub_authorizations** (`db/migrate/20241111134510_create_discourse_activity_pub_authorizations.rb`): module
- **20250109115337_create_discourse_activity_pub_logs** (`db/migrate/20250109115337_create_discourse_activity_pub_logs.rb`): module
- **20250319134150_create_discourse_activity_pub_attachments** (`db/migrate/20250319134150_create_discourse_activity_pub_attachments.rb`): module
- **20250412144302_add_deleted_attributes_to_activity_pub_models** (`db/migrate/20250412144302_add_deleted_attributes_to_activity_pub_models.rb`): module
- **20250415114125_add_attributed_to_to_discourse_activity_pub_collections** (`db/migrate/20250415114125_add_attributed_to_to_discourse_activity_pub_collections.rb`): module
- **20251203000001_add_index_to_discourse_activity_pub_actors_ap_key** (`db/migrate/20251203000001_add_index_to_discourse_activity_pub_actors_ap_key.rb`): module
- **20260708175639_add_unique_index_to_discourse_activity_pub_follows** (`db/migrate/20260708175639_add_unique_index_to_discourse_activity_pub_follows.rb`): module
- **a_p** (`lib/discourse_activity_pub/a_p.rb`): module
- **about** (`lib/discourse_activity_pub/about.rb`): module
- **about_controller** (`app/controllers/discourse_activity_pub/about_controller.rb`): module
- **about_controller_spec** (`spec/requests/discourse_activity_pub/about_controller_spec.rb`): module
- **about_serializer** (`app/serializers/discourse_activity_pub/about_serializer.rb`): module
- **accept** (`lib/discourse_activity_pub/a_p/activity/accept.rb`): module
- **accept_serializer** (`app/serializers/discourse_activity_pub/a_p/activity/accept_serializer.rb`): module
- **accept_spec** (`spec/lib/discourse_activity_pub/ap/activity/accept_spec.rb`): module
- **activities_controller** (`app/controllers/discourse_activity_pub/a_p/activities_controller.rb`): module
- **activities_controller_spec** (`spec/requests/discourse_activity_pub/ap/activities_controller_spec.rb`): module
- **activity** (`lib/discourse_activity_pub/a_p/activity.rb`): module
- **activity_forwarder** (`lib/discourse_activity_pub/activity_forwarder.rb`): module
- **activity_forwarder_spec** (`spec/lib/discourse_activity_pub/activity_forwarder_spec.rb`): module
- **activity_pub_multisite_spec** (`spec/multisite/activity_pub_multisite_spec.rb`): module
- **activity_serializer** (`app/serializers/discourse_activity_pub/a_p/activity_serializer.rb`): module
- **activity_spec** (`spec/lib/discourse_activity_pub/ap/activity_spec.rb`): module
- **actor** (`lib/discourse_activity_pub/a_p/actor.rb`): module
- **actor_controller** (`app/controllers/admin/discourse_activity_pub/actor_controller.rb`): module
- **actor_controller** (`app/controllers/discourse_activity_pub/actor_controller.rb`): module
- **actor_controller_spec** (`spec/requests/admin/discourse_activity_pub/actor_controller_spec.rb`): module
- **actor_controller_spec** (`spec/requests/discourse_activity_pub/actor_controller_spec.rb`): module
- **actor_handler** (`lib/discourse_activity_pub/actor_handler.rb`): module
- **actor_handler_spec** (`spec/lib/discourse_activity_pub/actor_handler_spec.rb`): module
- **actor_serializer** (`app/serializers/discourse_activity_pub/a_p/actor_serializer.rb`): module
- **actor_serializer** (`app/serializers/discourse_activity_pub/actor_serializer.rb`): module
- **actor_spec** (`spec/lib/discourse_activity_pub/ap/actor_spec.rb`): module
- **actors_controller** (`app/controllers/discourse_activity_pub/a_p/actors_controller.rb`): module
- **actors_controller_spec** (`spec/requests/discourse_activity_pub/ap/actors_controller_spec.rb`): module
- **announce** (`lib/discourse_activity_pub/a_p/activity/announce.rb`): module
- **announce_serializer** (`app/serializers/discourse_activity_pub/a_p/activity/announce_serializer.rb`): module
- **announce_spec** (`spec/lib/discourse_activity_pub/ap/activity/announce_spec.rb`): module
- **application** (`lib/discourse_activity_pub/a_p/actor/application.rb`): module
- **application_serializer** (`app/serializers/discourse_activity_pub/a_p/actor/application_serializer.rb`): module
- **article** (`lib/discourse_activity_pub/a_p/object/article.rb`): module
- **article_serializer** (`app/serializers/discourse_activity_pub/a_p/object/article_serializer.rb`): module
- **auth** (`lib/discourse_activity_pub/auth.rb`): module

## 6-Dimension Repository Scorecard

- **Overall Grade**: `C` (75.30/100)
- **Technical Debt Score**: 24.70
- **Estimated Remediation Effort**: 50.17h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `A` | 100.00 | 0.20 | avg_cc=0.00, max_cc=0, duplication=0.00%, dead_code=0 |
| Dependency Health | `A` | 98.64 | 0.15 | dependencies=477, outdated=0, vulnerable=13, has_lockfile=True |
| Maintainability | `A` | 100.00 | 0.15 | avg_cognitive=0.00, max_cognitive=0, fitness_violations=0, oversized_files=0 |
| Pipeline Health | `A` | 100.00 | 0.15 | workflows=2, operational_antipatterns=0, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=41, secrets=0, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 477 | **Vulnerabilities**: 41 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2wm5-q62r-hmrv`** `colord` `2.9.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4c8g-83qw-93j6`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.5.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.28.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7p8r-x3mc-p8w7`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c83g-rgw3-j3cx`** `browserslist` `4.28.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f65p-4m7j-42xc`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f886-m6hf-6m8v`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `8.5.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h67p-54hq-rp68`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hrr3-gc8f-f4qj`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-jqff-g426-hqxp`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mh99-v99m-4gvg`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-p498-v437-472g`** `@humanfs/node` `0.16.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q2hr-2g5m-vwhr`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q3j6-qgpj-74h6`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qhr7-859c-m2p7`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qw65-cvwx-89v3`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx2v-qp2m-jg93`** `postcss` `8.5.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r28c-9q8g-f849`** `postcss` `8.5.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rgw5-rvv9-x895`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-rj75-hqrm-r3gf`** `postcss-selector-parser` `7.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v2hh-gcrm-f6hx`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-v39h-62p7-jpjc`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w5vr-8v7q-w6rv`** `baseline-browser-mapping` `2.10.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w74x-v6f9-j3xg`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w7jw-789q-3m8p`** `shell-quote` `1.8.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-w9m9-85wc-3x92`** `postcss-selector-parser` `7.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-xhq7-xmqj-769h`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `rubocop-discourse` `*` (gem, `Gemfile`)
- `syntax_tree` `*` (gem, `Gemfile`)
- `@discourse/lint-configs` `2.44.1` (npm, `package.json`)
- `@discourse/lint-configs` `2.44.1` (npm, `pnpm-lock.yaml`)
- `@glint/ember-tsc` `1.1.1` (npm, `package.json`)
- `@glint/ember-tsc` `1.1.1` (npm, `pnpm-lock.yaml`)
- `concurrently` `9.2.1` (npm, `package.json`)
- `concurrently` `9.2.1` (npm, `pnpm-lock.yaml`)
- `discourse` `2026.3.0-d02b2966` (npm, `package.json`)
- `ember-template-lint` `7.9.3` (npm, `package.json`)
- `ember-template-lint` `7.9.3` (npm, `pnpm-lock.yaml`)
- `eslint` `9.39.2` (npm, `package.json`)
- `eslint` `9.39.2` (npm, `pnpm-lock.yaml`)
- `lint-to-the-future` `2.6.4` (npm, `package.json`)
- `lint-to-the-future` `2.6.4` (npm, `pnpm-lock.yaml`)
- `lint-to-the-future-eslint` `3.3.0` (npm, `package.json`)
- `lint-to-the-future-eslint` `3.3.0` (npm, `pnpm-lock.yaml`)
- `prettier` `3.8.1` (npm, `package.json`)
- `prettier` `3.8.1` (npm, `pnpm-lock.yaml`)
- `stylelint` `17.5.0` (npm, `package.json`)
- `stylelint` `17.5.0` (npm, `pnpm-lock.yaml`)
- `@babel/code-frame` `7.29.0` (npm, `pnpm-lock.yaml`)
- `@babel/compat-data` `7.29.0` (npm, `pnpm-lock.yaml`)
- `@babel/core` `7.29.0` (npm, `pnpm-lock.yaml`)
- `@babel/eslint-parser` `7.28.6` (npm, `pnpm-lock.yaml`)
- `@babel/generator` `7.29.1` (npm, `pnpm-lock.yaml`)
- `@babel/helper-annotate-as-pure` `7.27.3` (npm, `pnpm-lock.yaml`)
- `@babel/helper-compilation-targets` `7.28.6` (npm, `pnpm-lock.yaml`)
- `@babel/helper-create-class-features-plugin` `7.28.6` (npm, `pnpm-lock.yaml`)
- `@babel/helper-globals` `7.28.0` (npm, `pnpm-lock.yaml`)
- ... (+447 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_74985f00_5dcf_4153_8d65_1d7faa4eeab1["74985f00-5dcf-4153-8d65-1d7faa4eeab1"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_d_compat_branch_yml_ci["d-compat-branch.yml#ci"]:::atlasJob
        job_discourse_plugin_yml_ci["discourse-plugin.yml#ci"]:::atlasJob
    end
    mod_74985f00_5dcf_4153_8d65_1d7faa4eeab1 -->|BUILT_BY| job_d_compat_branch_yml_ci
    mod_74985f00_5dcf_4153_8d65_1d7faa4eeab1 -->|BUILT_BY| job_discourse_plugin_yml_ci
```

- `74985f00-5dcf-4153-8d65-1d7faa4eeab1` (code_module) --[BUILT_BY]--> `d-compat-branch.yml#ci` (ci_job)
- `74985f00-5dcf-4153-8d65-1d7faa4eeab1` (code_module) --[BUILT_BY]--> `discourse-plugin.yml#ci` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — discourse/discourse-activity-pub
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["discourse/discourse-activity-pub"]):::atlasRoot
  subgraph Create_new_d_compat_branch_0["Create new d-compat branch"]
    direction TB
    0_ci["ci"]:::atlasJob
  end
  pipeline_root --> 0_ci
  subgraph Discourse_Plugin_1["Discourse Plugin"]
    direction TB
    1_ci["ci"]:::atlasJob
  end
  pipeline_root --> 1_ci
```
