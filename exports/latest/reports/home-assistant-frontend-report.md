---
title: Architecture — home-assistant/frontend
description: Arc42 and Pipeline report for home-assistant/frontend
---

# Repository Architecture Analysis: home-assistant/frontend

## Metadata
- **SHA**: `d4e8337112790d9a79797f86b468ac7c2033beb4`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.97
- **avg_cyclomatic_complexity**: 3.43
- **component_count**: 106
- **dead_code_count**: 1372
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 79.72
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 3970
- **fitness_passed**: False
- **fitness_violation_count**: 171
- **framework**: TypeScript
- **import_edges**: 100 entry(ies)
- **loc**: 812553
- **max_cognitive_complexity**: 350
- **max_cyclomatic_complexity**: 165
- **sloc**: 711277
- **test_file_count**: 629

# Architecture: home-assistant/frontend

## Context
- **Repository**: `home-assistant/frontend`
- **SHA**: `d4e8337112790d9a79797f86b468ac7c2033beb4`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: TypeScript

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — home-assistant/frontend
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["home-assistant/frontend (106 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (90)"]
      direction TB
      dir_0_src["src (90)"]:::atlasCategory
      sub_0_0_fake_data["fake_data (22)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_fake_data
      sub_0_1_common["common (20)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_common
      sub_0_2_panels["panels (20)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_panels
      sub_0_more["+6 more submodules (28)"]:::atlasMore
      dir_0_src --> sub_0_more
    end
    repo_root --> dir_0_src
    dir_1_gallery["gallery (9)"]:::atlasCategory
    repo_root --> dir_1_gallery
    dir_2_packages["packages (3)"]:::atlasCategory
    repo_root --> dir_2_packages
    dir_3_test["test (3)"]:::atlasCategory
    repo_root --> dir_3_test
    dir_4__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_4__root_
    sub_0_2_panels -.->|"84 deps"| sub_0_0_fake_data
    sub_0_more -.->|"43 deps"| sub_0_0_fake_data
    sub_0_1_common -.->|"42 deps"| sub_0_0_fake_data
    sub_0_2_panels -.->|"36 deps"| sub_0_1_common
    sub_0_more -.->|"23 deps"| sub_0_1_common
    dir_1_gallery -.->|"9 deps"| sub_0_0_fake_data
    dir_3_test -.->|"6 deps"| sub_0_1_common
    sub_0_1_common -.->|"6 deps"| sub_0_2_panels
    sub_0_more -.->|"6 deps"| sub_0_2_panels
    sub_0_2_panels -.->|"1 dep"| sub_0_more
    linkStyle 9 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
    linkStyle 10 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
    linkStyle 11 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
    linkStyle 16 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
    linkStyle 17 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details

Showing top 60 representative components out of 106 across 5 module group(s):

- **Module `src`** (90 components — API_ROUTE: 37, UI_COMPONENT: 28, DATA_ACCESS_LAYER: 25)
- **Module `gallery`** (9 components — DATA_ACCESS_LAYER: 9)
- **Module `packages`** (3 components — MODULE: 2, API_ROUTE: 1)
- **Module `test`** (3 components — API_ROUTE: 3)
- **Module `(root)`** (1 components — MODULE: 1)

- **DEFAULT_ASPECT_RATIO** (`src/panels/lovelace/cards/hui-area-card.ts`): UI_COMPONENT (deps: ContextController, ContextSubscriptionController, DialogExposeEntity, EntityStatesHubController, FilteredEntityStatesController, HaCardConditionNumericStateNoEntity (+22 more))
- **DEVICE_CLASSES** (`src/panels/lovelace/cards/hui-area-card.ts`): UI_COMPONENT (deps: ContextController, ContextSubscriptionController, DialogExposeEntity, EntityStatesHubController, FilteredEntityStatesController, HaCardConditionNumericStateNoEntity (+22 more))
- **SENSOR_ATTRIBUTE_SOURCES** (`src/panels/lovelace/cards/hui-area-card.ts`): UI_COMPONENT (deps: ContextController, ContextSubscriptionController, DialogExposeEntity, EntityStatesHubController, FilteredEntityStatesController, HaCardConditionNumericStateNoEntity (+22 more))
- **SUM_DEVICE_CLASSES** (`src/panels/lovelace/cards/hui-area-card.ts`): UI_COMPONENT (deps: ContextController, ContextSubscriptionController, DialogExposeEntity, EntityStatesHubController, FilteredEntityStatesController, HaCardConditionNumericStateNoEntity (+22 more))
- **MAP_CARD_MARKER_LABEL_MODES** (`src/components/map/ha-map.ts`): UI_COMPONENT (deps: ContextController, ContextSubscriptionController, DialogExposeEntity, HaCardConditionNumericStateNoEntity, HaCardConditionStateNoEntity, MockAlarmControlPanelEntity (+21 more))
- **TargetExclusionsController** (`src/components/target-picker/target-exclusions-controller.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController, DialogExposeEntity, HaCardConditionNumericStateNoEntity, HaCardConditionStateNoEntity, MockAlarmControlPanelEntity (+20 more))
- **DOMAIN_OPTIONS_ATTRIBUTES** (`src/common/entity/get_states.ts`): UI_COMPONENT (deps: DialogExposeEntity, HaCardConditionNumericStateNoEntity, HaCardConditionStateNoEntity, MockAlarmControlPanelEntity, MockAutomationEntity, MockBaseEntity (+18 more))
- **FIXED_DOMAIN_STATES** (`src/common/entity/get_states.ts`): UI_COMPONENT (deps: DialogExposeEntity, HaCardConditionNumericStateNoEntity, HaCardConditionStateNoEntity, MockAlarmControlPanelEntity, MockAutomationEntity, MockBaseEntity (+18 more))
- **StrategyDependenciesController** (`src/panels/lovelace/strategies/strategy-dependencies-controller.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController, DEFAULT_DEVICE_SECTION_CATEGORIES, DEVICE_SECTION_CATEGORIES, DEVICE_SECTION_HEADINGS, ENTITIES_SECTION_GROUPS (+1 more))
- **DialogZWaveJSHardResetController** (`src/panels/config/integrations/integration-panels/zwave_js/dialog-zwave_js-hard-reset-controller.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController, EntityStatesHubController, FilteredEntityStatesController)
- **UNKNOWN_ROW_ID** (`src/panels/config/storage/storage-database-card.ts`): UI_COMPONENT (deps: ContextController, ContextSubscriptionController, EntityStatesHubController, FilteredEntityStatesController)
- **AutomationFieldErrorsController** (`src/panels/config/automation/automation-field-errors.ts`): API_ROUTE (deps: AutomationPathController, ContextController, ContextSubscriptionController)
- **ConditionEvaluatorController** (`src/common/controllers/condition-evaluator-controller.ts`): API_ROUTE (deps: ConditionStateReadsController, ContextController, ContextSubscriptionController)
- **ConditionalListenerMixin** (`src/mixins/conditional-listener-mixin.ts`): UI_COMPONENT (deps: ConditionEvaluatorController, ContextController, ContextSubscriptionController)
- **DEFAULT_CHART_WIDTH** (`src/components/chart/ha-chart-base.ts`): UI_COMPONENT (deps: ContextController, ContextSubscriptionController, LegendFitController)
- **EnergyCollectionController** (`src/data/energy-collection-controller.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController, SkeletonLoadingController)
- **MIN_TIME_BETWEEN_UPDATES** (`src/components/chart/ha-chart-base.ts`): UI_COMPONENT (deps: ContextController, ContextSubscriptionController, LegendFitController)
- **ServiceInfoController** (`src/data/service-info-controller.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController, ENTITY_COMPONENT_ICONS)
- **AutomationPathController** (`src/panels/config/automation/automation-path.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **AutomationTriggerController** (`src/panels/config/automation/trigger/automation-trigger-controller.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **ConditionStateReadsController** (`src/common/condition/subscribe-state-reads.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **ConnectionSubscriptionController** (`src/data/connection-subscription-controller.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **DialogExposeEntity** (`src/panels/config/voice-assistants/dialog-expose-entity.ts`): DATA_ACCESS_LAYER (deps: ContextController, ContextSubscriptionController)
- **ESPHomeSetupController** (`src/panels/config/devices/device-detail/integration-elements/esphome/esphome-setup-controller.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **EntityStatesHubController** (`src/common/decorators/consume-context-entry.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **FilteredEntityStatesController** (`src/common/decorators/consume-context-entry.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **LAYOUT_ANIMATION_TIMEOUT** (`src/components/chart/network-layout-controller.ts`): UI_COMPONENT (deps: DEFAULT_CHART_WIDTH, MIN_TIME_BETWEEN_UPDATES)
- **LegacyHassStatesController** (`src/state/legacy-hass-states.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **NavigationPathInfoController** (`src/data/navigation-path-controller.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **NetworkLayoutController** (`src/components/chart/network-layout-controller.ts`): API_ROUTE (deps: DEFAULT_CHART_WIDTH, MIN_TIME_BETWEEN_UPDATES)
- **TestConsumeController** (`test/common/decorators/consume.test.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **TestController** (`test/common/decorators/consume.test.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **TestTypedController** (`test/common/decorators/consume.test.ts`): API_ROUTE (deps: ContextController, ContextSubscriptionController)
- **DataTableSettingsController** (`src/common/controllers/data-table-settings-controller.ts`): API_ROUTE (deps: QueryParamsController)
- **DemoAlarmPanelEntity** (`gallery/src/pages/lovelace/alarm-panel-card.ts`): DATA_ACCESS_LAYER (deps: ENTITY_COMPONENT_ICONS)
- **DemoButtonEntity** (`gallery/src/pages/lovelace/entity-button-card.ts`): DATA_ACCESS_LAYER (deps: ENTITY_COMPONENT_ICONS)
- **DemoGaugeEntity** (`gallery/src/pages/lovelace/gauge-card.ts`): DATA_ACCESS_LAYER (deps: ENTITY_COMPONENT_ICONS)
- **DemoGlanceEntity** (`gallery/src/pages/lovelace/glance-card.ts`): DATA_ACCESS_LAYER (deps: ENTITY_COMPONENT_ICONS)
- **DemoLightEntity** (`gallery/src/pages/lovelace/light-card.ts`): DATA_ACCESS_LAYER (deps: ENTITY_COMPONENT_ICONS)
- **DemoPictureEntity** (`gallery/src/pages/lovelace/picture-entity-card.ts`): DATA_ACCESS_LAYER (deps: ENTITY_COMPONENT_ICONS)
- **DemoPlantEntity** (`gallery/src/pages/lovelace/plant-card.ts`): DATA_ACCESS_LAYER (deps: ENTITY_COMPONENT_ICONS)
- **DemoThermostatEntity** (`gallery/src/pages/lovelace/thermostat-card.ts`): DATA_ACCESS_LAYER (deps: ENTITY_COMPONENT_ICONS)
- **DemoTodoListEntity** (`gallery/src/pages/lovelace/todo-list-card.ts`): DATA_ACCESS_LAYER (deps: ENTITY_COMPONENT_ICONS)
- **MockAlarmControlPanelEntity** (`src/fake_data/entities/alarm-control-panel-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockAutomationEntity** (`src/fake_data/entities/automation-entity.ts`): DATA_ACCESS_LAYER (deps: MockToggleEntity)
- **MockClimateEntity** (`src/fake_data/entities/climate-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockCoverEntity** (`src/fake_data/entities/cover-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockFanEntity** (`src/fake_data/entities/fan-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockGenericEntity** (`src/fake_data/entities/generic-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockGroupEntity** (`src/fake_data/entities/group-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockHumidifierEntity** (`src/fake_data/entities/humidifier-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockInputNumberEntity** (`src/fake_data/entities/input-number-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockInputSelectEntity** (`src/fake_data/entities/input-select-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockInputTextEntity** (`src/fake_data/entities/input-text-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockLawnMowerEntity** (`src/fake_data/entities/lawn-mower-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockLightEntity** (`src/fake_data/entities/light-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockLocationEntity** (`src/fake_data/entities/location-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockLockEntity** (`src/fake_data/entities/lock-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockMediaPlayerEntity** (`src/fake_data/entities/media-player-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)
- **MockToggleEntity** (`src/fake_data/entities/toggle-entity.ts`): DATA_ACCESS_LAYER (deps: MockBaseEntity)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (28.91/100)
- **Technical Debt Score**: 71.09
- **Estimated Remediation Effort**: 952.72h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 28.28 | 0.20 | avg_cc=3.43, max_cc=165, duplication=79.72%, dead_code=1372 |
| Dependency Health | `B` | 85.00 | 0.15 | dependencies=196, outdated=0, vulnerable=0, has_lockfile=False |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=2.97, max_cognitive=350, fitness_violations=171, oversized_files=24 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=25, operational_antipatterns=55, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=0, secrets=0, pipeline_security_findings=47 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> DialogExposeEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> HaCardConditionNumericStateNoEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> HaCardConditionStateNoEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockAlarmControlPanelEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockAutomationEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockBaseEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockClimateEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockCoverEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockFanEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockGenericEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockGroupEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockHumidifierEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockInputNumberEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockInputSelectEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockInputTextEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockLawnMowerEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockLightEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockLocationEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockLockEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockMediaPlayerEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockToggleEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockVacuumEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockValveEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEFAULT_ASPECT_RATIO -> MockWaterHeaterEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> DialogExposeEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> HaCardConditionNumericStateNoEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> HaCardConditionStateNoEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockAlarmControlPanelEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockAutomationEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockBaseEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockClimateEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockCoverEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockFanEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockGenericEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockGroupEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockHumidifierEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockInputNumberEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockInputSelectEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockInputTextEntity)
- **[HIGH] `ATRUSS-ARCH-002` (LAYER_VIOLATION)**: UI_COMPONENT cannot directly import DATA_ACCESS_LAYER. (DEVICE_CLASSES -> MockLawnMowerEntity)
- ... (+131 more fitness violations)

### Workspace Packages
- **@home-assistant/components** (`packages/components`, react_ts_js, pnpm)
- **@home-assistant/frontend-sdk** (`packages/frontend-sdk`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 196 | **Vulnerabilities**: 0 | **Secrets**: 0

### Inventory Sample
- `@ampproject/remapping` `2.3.0` (npm, `package.json`)
- `@babel/core` `8.1.9` (npm, `package.json`)
- `@babel/helper-compilation-targets` `8.1.5` (npm, `package.json`)
- `@babel/helper-define-polyfill-provider` `1.0.0` (npm, `package.json`)
- `@babel/plugin-transform-class-properties` `8.1.5` (npm, `package.json`)
- `@babel/plugin-transform-private-methods` `8.1.5` (npm, `package.json`)
- `@babel/plugin-transform-runtime` `8.1.6` (npm, `package.json`)
- `@babel/preset-env` `8.1.5` (npm, `package.json`)
- `@babel/runtime` `8.1.8` (npm, `package.json`)
- `@braintree/sanitize-url` `7.1.2` (npm, `package.json`)
- `@bundle-stats/plugin-webpack-filter` `4.23.1` (npm, `package.json`)
- `@codemirror/autocomplete` `6.20.4` (npm, `package.json`)
- `@codemirror/commands` `6.11.2` (npm, `package.json`)
- `@codemirror/lang-jinja` `6.0.1` (npm, `package.json`)
- `@codemirror/lang-python` `6.2.1` (npm, `package.json`)
- `@codemirror/lang-yaml` `6.1.4` (npm, `package.json`)
- `@codemirror/language` `6.13.1` (npm, `package.json`)
- `@codemirror/lint` `6.9.8` (npm, `package.json`)
- `@codemirror/search` `6.7.3` (npm, `package.json`)
- `@codemirror/state` `6.7.6` (npm, `package.json`)
- `@codemirror/view` `6.44.4` (npm, `package.json`)
- `@custom-elements-manifest/analyzer` `0.11.0` (npm, `packages/components/package.json`)
- `@date-fns/tz` `1.5.0` (npm, `package.json`)
- `@egjs/hammerjs` `2.0.17` (npm, `package.json`)
- `@eslint/js` `10.0.1` (npm, `package.json`)
- `@floating-ui/dom` `1.8.1` (npm, `packages/components/package.json`)
- `@formatjs/intl-datetimeformat` `9.0.1` (npm, `package.json`)
- `@formatjs/intl-displaynames` `8.0.7` (npm, `package.json`)
- `@formatjs/intl-durationformat` `0.13.3` (npm, `package.json`)
- `@formatjs/intl-getcanonicallocales` `4.0.2` (npm, `package.json`)
- ... (+166 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__devcontainer[".devcontainer"]:::atlasCategory
        mod__github_scripts[".github/scripts"]:::atlasCategory
        mod_test_e2e["test/e2e"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__devcontainer_Dockerfile[".devcontainer/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_cast_deployment_yaml_deploy_dev["cast_deployment.yaml#deploy_dev"]:::atlasJob
        job_cast_deployment_yaml_deploy_master["cast_deployment.yaml#deploy_master"]:::atlasJob
        job_components_storybook_yaml_deploy["components_storybook.yaml#deploy"]:::atlasJob
        job_demo_deployment_yaml_deploy_dev["demo_deployment.yaml#deploy_dev"]:::atlasJob
        job_demo_deployment_yaml_deploy_master["demo_deployment.yaml#deploy_master"]:::atlasJob
        job_design_deployment_yaml_deploy["design_deployment.yaml#deploy"]:::atlasJob
        job_e2e_yaml_report["e2e.yaml#report"]:::atlasJob
        job_packages_yaml_release_dry_run["packages.yaml#release-dry-run"]:::atlasJob
        job_release_yaml_publish_packages["release.yaml#publish-packages"]:::atlasJob
        job_release_yaml_release["release.yaml#release"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env______inputs_production____inputs_alias______Components_Storybook_____github_event_name_____pull_request______Components_Storybook_preview______Components_Storybook_dev____["${{ (inputs.production || inputs.alias) && 'Components Storybook' || github.event_name == 'pull_request' && 'Components Storybook preview' || 'Components Storybook dev' }}"]:::atlasTarget
        env_Cast_Development["Cast Development"]:::atlasTarget
        env_Cast_Production["Cast Production"]:::atlasTarget
        env_Demo_Development["Demo Development"]:::atlasTarget
        env_Demo_Production["Demo Production"]:::atlasTarget
        env_Design["Design"]:::atlasTarget
        env_npm["npm"]:::atlasTarget
        env_pypi["pypi"]:::atlasTarget
    end
    job_cast_deployment_yaml_deploy_dev -->|DEPLOYS_TO| env_Cast_Development
    job_cast_deployment_yaml_deploy_master -->|DEPLOYS_TO| env_Cast_Production
    job_components_storybook_yaml_deploy -->|DEPLOYS_TO| env______inputs_production____inputs_alias______Components_Storybook_____github_event_name_____pull_request______Components_Storybook_preview______Components_Storybook_dev____
    job_demo_deployment_yaml_deploy_dev -->|DEPLOYS_TO| env_Demo_Development
    job_demo_deployment_yaml_deploy_master -->|DEPLOYS_TO| env_Demo_Production
    job_design_deployment_yaml_deploy -->|DEPLOYS_TO| env_Design
    job_release_yaml_publish_packages -->|DEPLOYS_TO| env_npm
    job_release_yaml_release -->|DEPLOYS_TO| env_pypi
    mod__devcontainer -->|PACKAGED_BY| art__devcontainer_Dockerfile
    mod__github_scripts -->|DEPLOYED_BY| job_packages_yaml_release_dry_run
    mod__github_scripts -->|DEPLOYED_BY| job_release_yaml_publish_packages
    mod_test_e2e -->|BUILT_BY| job_e2e_yaml_report
```

- `cast_deployment.yaml#deploy_dev` (ci_job) --[DEPLOYS_TO]--> `Cast Development` (environment)
- `cast_deployment.yaml#deploy_master` (ci_job) --[DEPLOYS_TO]--> `Cast Production` (environment)
- `components_storybook.yaml#deploy` (ci_job) --[DEPLOYS_TO]--> `${{ (inputs.production || inputs.alias) && 'Components Storybook' || github.event_name == 'pull_request' && 'Components Storybook preview' || 'Components Storybook dev' }}` (environment)
- `demo_deployment.yaml#deploy_dev` (ci_job) --[DEPLOYS_TO]--> `Demo Development` (environment)
- `demo_deployment.yaml#deploy_master` (ci_job) --[DEPLOYS_TO]--> `Demo Production` (environment)
- `design_deployment.yaml#deploy` (ci_job) --[DEPLOYS_TO]--> `Design` (environment)
- `release.yaml#publish-packages` (ci_job) --[DEPLOYS_TO]--> `npm` (environment)
- `release.yaml#release` (ci_job) --[DEPLOYS_TO]--> `pypi` (environment)
- `.devcontainer` (code_module) --[PACKAGED_BY]--> `.devcontainer/Dockerfile` (container)
- `.github/scripts` (code_module) --[DEPLOYED_BY]--> `packages.yaml#release-dry-run` (ci_job)
- `.github/scripts` (code_module) --[DEPLOYED_BY]--> `release.yaml#publish-packages` (ci_job)
- `test/e2e` (code_module) --[BUILT_BY]--> `e2e.yaml#report` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — home-assistant/frontend
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["home-assistant/frontend (25 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (9 workflows · 23 jobs)"]
    direction TB
    subgraph sg_wf_3_CI["CI (4 jobs)"]
      direction TB
      wf_3_CI(["Trigger: CI"]):::atlasWorkflow
      job_3_prepare_dependencies["prepare-dependencies"]:::atlasJob
      job_3_lint["lint"]:::atlasJob
      job_3_test["test"]:::atlasJob
      wf_3_CI --> job_3_prepare_dependencies
      job_3_prepare_dependencies --> job_3_lint
      job_3_prepare_dependencies --> job_3_test
    end
    pipeline_root --> wf_3_CI
    subgraph sg_wf_5_Components_Storybook["Components Storybook (2 jobs)"]
      direction TB
      wf_5_Components_Storybook(["Trigger: Components Storybook"]):::atlasWorkflow
      job_5_build["build"]:::atlasJob
      job_5_deploy["deploy"]:::atlasJob
      wf_5_Components_Storybook --> job_5_build
      job_5_build --> job_5_deploy
    end
    pipeline_root --> wf_5_Components_Storybook
    subgraph sg_wf_11_E2E_Tests["E2E Tests (9 jobs)"]
      direction TB
      wf_11_E2E_Tests(["Trigger: E2E Tests"]):::atlasWorkflow
      job_11_prepare_dependencies["prepare-dependencies"]:::atlasJob
      job_11_prepare_container_dependencies["prepare-container-dependencies"]:::atlasJob
      job_11_build_demo["build-demo"]:::atlasJob
      wf_11_E2E_Tests --> job_11_prepare_dependencies
      wf_11_E2E_Tests --> job_11_prepare_container_dependencies
      job_11_prepare_dependencies --> job_11_build_demo
    end
    pipeline_root --> wf_11_E2E_Tests
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (6 workflows · 9 jobs)"]
    direction TB
    subgraph sg_wf_0_Lint_workflow_files["Lint workflow files (2 jobs)"]
      direction TB
      wf_0_Lint_workflow_files(["Trigger: Lint workflow files"]):::atlasWorkflow
      job_0_actionlint["actionlint"]:::atlasJob
      job_0_zizmor["zizmor"]:::atlasJob
      wf_0_Lint_workflow_files --> job_0_actionlint
      wf_0_Lint_workflow_files --> job_0_zizmor
    end
    pipeline_root --> wf_0_Lint_workflow_files
    subgraph sg_wf_15_Packages["Packages (2 jobs)"]
      direction TB
      wf_15_Packages(["Trigger: Packages"]):::atlasWorkflow
      job_15_changelog["changelog"]:::atlasJob
      job_15_release_dry_run["release-dry-run"]:::atlasJob
      wf_15_Packages --> job_15_changelog
      wf_15_Packages --> job_15_release_dry_run
    end
    pipeline_root --> wf_15_Packages
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (5 workflows · 11 jobs)"]
    direction TB
    subgraph sg_wf_2_Cast_deployment["Cast deployment (2 jobs)"]
      direction TB
      wf_2_Cast_deployment(["Trigger: Cast deployment"]):::atlasWorkflow
      job_2_deploy_dev["deploy_dev"]:::atlasJob
      job_2_deploy_master["deploy_master"]:::atlasJob
      wf_2_Cast_deployment --> job_2_deploy_dev
      wf_2_Cast_deployment --> job_2_deploy_master
    end
    pipeline_root --> wf_2_Cast_deployment
    subgraph sg_wf_19_Release["Release (5 jobs)"]
      direction TB
      wf_19_Release(["Trigger: Release"]):::atlasWorkflow
      job_19_release["release"]:::atlasJob
      job_19_wheels_init["wheels-init"]:::atlasJob
      wf_19_Release --> job_19_release
      job_19_release --> job_19_wheels_init
    end
    pipeline_root --> wf_19_Release
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (4 workflows · 4 jobs)"]
    direction TB
    wf_4_CodeQL["CodeQL (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_4_CodeQL
    wf_13_Lock["Lock (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_13_Lock
  end
  subgraph sg_grp_4_Automation___Other["Automation & Other (1 workflows · 2 jobs)"]
    direction TB
    wf_20_Restrict_task_creation["Restrict task creation (2 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_20_Restrict_task_creation
  end
  wf_more["+15 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
