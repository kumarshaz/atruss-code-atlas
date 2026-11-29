---
title: Architecture — mattermost/mattermost-plugin-calls
description: Arc42 and Pipeline report for mattermost/mattermost-plugin-calls
---

# Repository Architecture Analysis: mattermost/mattermost-plugin-calls

## Metadata
- **SHA**: `fc54f17ec647757b35ec2da7b4186b1158220884`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.96
- **avg_cyclomatic_complexity**: 3.21
- **component_count**: 312
- **dead_code_count**: 75
- **dead_code_symbols**: 50 entry(ies)
- **duplication_pct**: 87.16
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 324
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 51097
- **max_cognitive_complexity**: 172
- **max_cyclomatic_complexity**: 110
- **sloc**: 41345
- **test_file_count**: 222

# Architecture: mattermost/mattermost-plugin-calls

## Context
- **Repository**: `mattermost/mattermost-plugin-calls`
- **SHA**: `fc54f17ec647757b35ec2da7b4186b1158220884`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-plugin-calls
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["mattermost/mattermost-plugin-calls (312 components)"]):::atlasRoot
    subgraph sg_dir_0_webapp["webapp (292)"]
      direction TB
      dir_0_webapp["webapp (292)"]:::atlasCategory
      sub_0_0_src["src (291)"]:::atlasWorkflow
      dir_0_webapp --> sub_0_0_src
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_webapp --> sub_0_1__module_root_
    end
    repo_root --> dir_0_webapp
    dir_1_server["server (11)"]:::atlasCategory
    repo_root --> dir_1_server
    dir_2_lt["lt (6)"]:::atlasCategory
    repo_root --> dir_2_lt
    dir_3_e2e["e2e (2)"]:::atlasCategory
    repo_root --> dir_3_e2e
    dir_4_standalone["standalone (1)"]:::atlasCategory
    repo_root --> dir_4_standalone
```

## Component Details

Showing top 60 representative components out of 312 across 5 module group(s):

- **Module `webapp`** (292 components — UI_COMPONENT: 289, SERVICE: 2, MODULE: 1)
- **Module `server`** (11 components — module: 11)
- **Module `lt`** (6 components — module: 6)
- **Module `e2e`** (2 components — MODULE: 1, module: 1)
- **Module `standalone`** (1 components — MODULE: 1)

- **CallSettings** (`webapp/src/components/expanded_view/call_settings.tsx`): UI_COMPONENT (deps: CallThreadIcon, ControlsButton, MentionsCounter, UnreadDot)
- **CallSettingsButton** (`webapp/src/components/expanded_view/call_settings.tsx`): UI_COMPONENT (deps: CallThreadIcon, ControlsButton, MentionsCounter, UnreadDot)
- **ParticipantsGrid** (`webapp/src/components/expanded_view/participants_grid.tsx`): UI_COMPONENT (deps: ParticipantCell, ParticipantTile, ParticipantTileLoading)
- **RecordingInfoPrompt** (`webapp/src/components/expanded_view/recording_info_prompt.tsx`): UI_COMPONENT (deps: DefaultLeftButton, DefaultRightButton, InCallPrompt)
- **CallParticipantAvatar** (`webapp/src/components/call_widget/call_participant_avatar.tsx`): UI_COMPONENT (deps: ParticipantAvatar, SpeakerAvatar)
- **CallStatusText** (`webapp/src/components/call_widget/call_status_text.tsx`): UI_COMPONENT (deps: ParticipantName, SpeakerName)
- **AudioInputMissingError** (`webapp/src/client.ts`): UI_COMPONENT (deps: WebSocketClient)
- **AudioInputPermissionsError** (`webapp/src/client.ts`): UI_COMPONENT (deps: WebSocketClient)
- **CallStatusTimer** (`webapp/src/components/call_status_timer/index.tsx`): UI_COMPONENT (deps: ElapsedTimer)
- **CallsClient** (`webapp/src/client.ts`): SERVICE (deps: WebSocketClient)
- **DefaultVideoTrackOptions** (`webapp/src/client.ts`): UI_COMPONENT (deps: WebSocketClient)
- **ParticipantTile** (`webapp/src/components/expanded_view/participant_tile.tsx`): UI_COMPONENT (deps: ParticipantCell)
- **ParticipantTileLoading** (`webapp/src/components/expanded_view/participant_tile_loading.tsx`): UI_COMPONENT (deps: ParticipantCell)
- **VideoInputMissingError** (`webapp/src/client.ts`): UI_COMPONENT (deps: WebSocketClient)
- **VideoInputPermissionsError** (`webapp/src/client.ts`): UI_COMPONENT (deps: WebSocketClient)
- **WidgetButton** (`webapp/src/components/call_widget/widget_button.tsx`): UI_COMPONENT (deps: UnavailableIconWrapper)
- **ADD_INCOMING_CALL** (`webapp/src/action_types.ts`): UI_COMPONENT
- **ActiveCallIcon** (`webapp/src/components/icons/active_call_icon.tsx`): UI_COMPONENT
- **AllowScreenSharing** (`webapp/src/components/admin_console_settings/allow_screen_sharing.tsx`): UI_COMPONENT
- **AudioDevicesSettingsSection** (`webapp/src/components/user_settings/audio_devices_settings_section.tsx`): UI_COMPONENT
- **Badge** (`webapp/src/components/badge.tsx`): UI_COMPONENT
- **Button** (`webapp/src/components/buttons/index.tsx`): UI_COMPONENT
- **CALL_END** (`webapp/src/action_types.ts`): UI_COMPONENT
- **CALL_EVENT_POST_TYPE** (`webapp/src/constants.ts`): UI_COMPONENT
- **CALL_HOST** (`webapp/src/action_types.ts`): UI_COMPONENT
- **CALL_LIVE_CAPTIONS_STATE** (`webapp/src/action_types.ts`): UI_COMPONENT
- **CALL_RECORDING_POST_TYPE** (`webapp/src/constants.ts`): UI_COMPONENT
- **CALL_RECORDING_STATE** (`webapp/src/action_types.ts`): UI_COMPONENT
- **CALL_REC_PROMPT_DISMISSED** (`webapp/src/action_types.ts`): UI_COMPONENT
- **CALL_STATE** (`webapp/src/action_types.ts`): UI_COMPONENT
- **CALL_TRANSCRIPTION_POST_TYPE** (`webapp/src/constants.ts`): UI_COMPONENT
- **CCIcon** (`webapp/src/components/icons/cc_icon.tsx`): UI_COMPONENT
- **CLIENT_CONNECTING** (`webapp/src/action_types.ts`): UI_COMPONENT
- **CallAlertConfigs** (`webapp/src/constants.ts`): UI_COMPONENT
- **CallAlertStatesDefault** (`webapp/src/types/types.ts`): UI_COMPONENT
- **CallErrorModal** (`webapp/src/components/call_error_modal.tsx`): UI_COMPONENT
- **CallErrorModalID** (`webapp/src/components/call_error_modal.tsx`): UI_COMPONENT
- **CallIcon** (`webapp/src/components/icons/call_icon.tsx`): UI_COMPONENT
- **CallIncoming** (`webapp/src/components/incoming_calls/call_incoming.tsx`): UI_COMPONENT
- **CallIncomingCondensed** (`webapp/src/components/incoming_calls/call_incoming_condensed.tsx`): UI_COMPONENT
- **CallLiveCaptionsSection** (`webapp/src/components/admin_console_settings/sections/call_live_captions.tsx`): UI_COMPONENT
- **CallRecordingDisclaimerStrings** (`webapp/src/constants.ts`): UI_COMPONENT
- **CallRecordingsSection** (`webapp/src/components/admin_console_settings/sections/call_recordings.tsx`): UI_COMPONENT
- **CallThreadIcon** (`webapp/src/components/expanded_view/controls_button.tsx`): UI_COMPONENT
- **CallTranscribingDisclaimerStrings** (`webapp/src/constants.ts`): UI_COMPONENT
- **CallTranscriptionsSection** (`webapp/src/components/admin_console_settings/sections/call_transcriptions.tsx`): UI_COMPONENT
- **CallsConfigDefault** (`webapp/src/types/types.ts`): UI_COMPONENT
- **CallsInTestModeModal** (`webapp/src/components/modals/index.tsx`): UI_COMPONENT
- **CallsUserPreferencesDefault** (`webapp/src/types/types.ts`): UI_COMPONENT
- **ChatThreadIcon** (`webapp/src/components/icons/chat_thread.tsx`): UI_COMPONENT
- **CloudFreeTrialModalAdmin** (`webapp/src/cloud_pricing/modals.tsx`): UI_COMPONENT
- **CloudFreeTrialModalUser** (`webapp/src/cloud_pricing/modals.tsx`): UI_COMPONENT
- **CollapseIcon** (`webapp/src/components/icons/collapse.tsx`): UI_COMPONENT
- **ColumnContainer** (`webapp/src/components/generic_error_modal.tsx`): UI_COMPONENT
- **CompassIcon** (`webapp/src/components/icons/compassIcon.tsx`): UI_COMPONENT
- **ControlsButton** (`webapp/src/components/expanded_view/controls_button.tsx`): UI_COMPONENT
- **CurrentCallDataDefault** (`webapp/src/types/types.ts`): UI_COMPONENT
- **CustomPostButtonRow** (`webapp/src/components/custom_post_types/custom_post_styles.tsx`): UI_COMPONENT
- **CustomPostContainer** (`webapp/src/components/custom_post_types/custom_post_styles.tsx`): UI_COMPONENT
- **CustomPostContent** (`webapp/src/components/custom_post_types/custom_post_styles.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (45.14/100)
- **Technical Debt Score**: 54.86
- **Estimated Remediation Effort**: 534.90h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 29.16 | 0.20 | avg_cc=3.21, max_cc=110, duplication=87.16%, dead_code=75 |
| Dependency Health | `A` | 97.04 | 0.15 | dependencies=3976, outdated=0, vulnerable=235, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=2.96, max_cognitive=172, fitness_violations=3, oversized_files=13 |
| Pipeline Health | `F` | 58.00 | 0.15 | workflows=5, operational_antipatterns=9, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=447, secrets=0, pipeline_security_findings=6 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (87.16) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (172.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (110.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 3976 | **Vulnerabilities**: 447 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-238p-pmpm-9mq7`** `katex` `0.16.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23hp-3jrh-7fpw`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.2.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2p49-hgcm-8545`** `svgo` `2.8.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2wm5-q62r-hmrv`** `colord` `2.9.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34rh-wp3j-6cxc`** `github.com/pion/stun/v3` `3.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34rh-wp3j-6cxc`** `github.com/pion/stun/v3` `3.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-34x7-hfp2-rc4v`** `tar` `6.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `5.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-378v-28hj-76wf`** `bn.js` `4.12.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.74.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.74.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.74.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-38r7-794h-5758`** `webpack` `5.74.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-39q2-94rc-95cp`** `dompurify` `2.4.7` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `github.com/Masterminds/semver` `1.5.0` (golang, `go.mod`)
- `github.com/aws/aws-sdk-go` `1.55.8` (golang, `lt/go.mod`)
- `github.com/gorilla/mux` `1.8.1` (golang, `go.mod`)
- `github.com/grafana/pyroscope-go/godeltaprof` `0.1.12` (golang, `go.mod`)
- `github.com/hajimehoshi/go-mp3` `0.3.4` (golang, `lt/go.mod`)
- `github.com/jmoiron/sqlx` `1.4.0` (golang, `go.mod`)
- `github.com/lib/pq` `1.12.3` (golang, `go.mod`)
- `github.com/mattermost/calls-offloader` `0.9.6` (golang, `go.mod`)
- `github.com/mattermost/calls-recorder` `0.8.13` (golang, `go.mod`)
- `github.com/mattermost/calls-transcriber` `1.0.1` (golang, `go.mod`)
- `github.com/mattermost/logr/v2` `2.0.25` (golang, `go.mod`)
- `github.com/mattermost/mattermost-plugin-calls/server/public` `0.0.3` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.1.10` (golang, `lt/go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.6.0` (golang, `go.mod`)
- `github.com/mattermost/morph` `1.1.0` (golang, `go.mod`)
- `github.com/mattermost/rtcd` `1.2.6` (golang, `go.mod`)
- `github.com/mattermost/rtcd` `1.2.6` (golang, `lt/go.mod`)
- `github.com/mattermost/squirrel` `0.5.0` (golang, `go.mod`)
- `github.com/pion/rtp` `1.10.1` (golang, `lt/go.mod`)
- `github.com/pion/webrtc/v4` `4.2.6` (golang, `lt/go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/prometheus/client_golang` `1.25.0` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.12.1` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.8.4` (golang, `server/public/go.mod`)
- `github.com/testcontainers/testcontainers-go` `0.45.0` (golang, `go.mod`)
- `github.com/testcontainers/testcontainers-go/modules/postgres` `0.45.0` (golang, `go.mod`)
- `golang.org/x/time` `0.16.0` (golang, `go.mod`)
- `gopkg.in/hraban/opus.v2` `2.0.0-20230925203106-0188a62cb302` (golang, `lt/go.mod`)
- `gopkg.in/yaml.v3` `3.0.1` (golang, `go.mod`)
- `@babel/core` `7.16.0` (npm, `standalone/package-lock.json`)
- ... (+3946 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__cursor[".cursor"]:::atlasCategory
        mod_447a9ba1_6d92_4dc6_a26c_0d74aa3a488a["447a9ba1-6d92-4dc6-a26c-0d74aa3a488a"]:::atlasCategory
        mod_e2e["e2e"]:::atlasCategory
        mod_e2e_docker["e2e/docker"]:::atlasCategory
        mod_lt["lt"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__cursor_Dockerfile[".cursor/Dockerfile"]:::atlasWorkflow
        art_e2e_docker_docker_compose_yaml["e2e/docker/docker-compose.yaml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_lt["ci.yml#lt"]:::atlasJob
        job_e2e_yml_build_rtcd_image["e2e.yml#build-rtcd-image"]:::atlasJob
        job_e2e_yml_e2e_playwright_test["e2e.yml#e2e-playwright-test"]:::atlasJob
        job_generate_e2e_report_yml_generate_report["generate-e2e-report.yml#generate-report"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_aws["aws"]:::atlasTarget
    end
    job_generate_e2e_report_yml_generate_report -->|DEPLOYS_TO| env_aws
    mod__cursor -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_447a9ba1_6d92_4dc6_a26c_0d74aa3a488a -->|BUILT_BY| job_e2e_yml_e2e_playwright_test
    mod_e2e -->|BUILT_BY| job_e2e_yml_e2e_playwright_test
    mod_e2e -->|DEPLOYED_BY| job_e2e_yml_build_rtcd_image
    mod_e2e -->|DEPLOYED_BY| job_generate_e2e_report_yml_generate_report
    mod_e2e -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_docker -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_docker -->|PACKAGED_BY| art_e2e_docker_docker_compose_yaml
    mod_lt -->|BUILT_BY| job_ci_yml_lt
    mod_lt -->|DEPLOYED_BY| job_generate_e2e_report_yml_generate_report
    mod_lt -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_lt -->|PACKAGED_BY| art_e2e_docker_docker_compose_yaml
    art_e2e_docker_docker_compose_yaml -->|BUILT_BY| job_e2e_yml_e2e_playwright_test
```

- `generate-e2e-report.yml#generate-report` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `.cursor` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `447a9ba1-6d92-4dc6-a26c-0d74aa3a488a` (code_module) --[BUILT_BY]--> `e2e.yml#e2e-playwright-test` (ci_job)
- `e2e` (code_module) --[BUILT_BY]--> `e2e.yml#e2e-playwright-test` (ci_job)
- `e2e` (code_module) --[DEPLOYED_BY]--> `e2e.yml#build-rtcd-image` (ci_job)
- `e2e` (code_module) --[DEPLOYED_BY]--> `generate-e2e-report.yml#generate-report` (ci_job)
- `e2e` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e/docker` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e/docker` (code_module) --[PACKAGED_BY]--> `e2e/docker/docker-compose.yaml` (container)
- `lt` (code_module) --[BUILT_BY]--> `ci.yml#lt` (ci_job)
- `lt` (code_module) --[DEPLOYED_BY]--> `generate-e2e-report.yml#generate-report` (ci_job)
- `lt` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `lt` (code_module) --[PACKAGED_BY]--> `e2e/docker/docker-compose.yaml` (container)
- `e2e/docker/docker-compose.yaml` (container) --[BUILT_BY]--> `e2e.yml#e2e-playwright-test` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-plugin-calls
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost-plugin-calls (5 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (3 workflows · 8 jobs)"]
    direction TB
    subgraph sg_wf_0_ci["ci (3 jobs)"]
      direction TB
      wf_0_ci(["Trigger: ci"]):::atlasWorkflow
      job_0_plugin_ci["plugin-ci"]:::atlasJob
      job_0_code_coverage["code-coverage"]:::atlasJob
      job_0_lt["lt"]:::atlasJob
      wf_0_ci --> job_0_plugin_ci
      wf_0_ci --> job_0_code_coverage
      wf_0_ci --> job_0_lt
    end
    pipeline_root --> wf_0_ci
    subgraph sg_wf_1_E2E_Testing["E2E Testing (4 jobs)"]
      direction TB
      wf_1_E2E_Testing(["Trigger: E2E Testing"]):::atlasWorkflow
      job_1_build_mattermost_plugin_calls["build-mattermost-plugin-calls"]:::atlasJob
      job_1_build_rtcd_image["build-rtcd-image"]:::atlasJob
      job_1_generate_matrix["generate-matrix"]:::atlasJob
      wf_1_E2E_Testing --> job_1_build_mattermost_plugin_calls
      wf_1_E2E_Testing --> job_1_build_rtcd_image
      wf_1_E2E_Testing --> job_1_generate_matrix
    end
    pipeline_root --> wf_1_E2E_Testing
    subgraph sg_wf_3_PR_Test_Analysis_Override["PR Test Analysis Override (1 jobs)"]
      direction TB
      wf_3_PR_Test_Analysis_Override(["Trigger: PR Test Analysis Override"]):::atlasWorkflow
      job_3_override["override"]:::atlasJob
      wf_3_PR_Test_Analysis_Override --> job_3_override
    end
    pipeline_root --> wf_3_PR_Test_Analysis_Override
  end
  subgraph sg_grp_1_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_2_E2E_Report_Generation["E2E Report Generation (1 jobs)"]
      direction TB
      wf_2_E2E_Report_Generation(["Trigger: E2E Report Generation"]):::atlasWorkflow
      job_2_generate_report["generate-report"]:::atlasJob
      wf_2_E2E_Report_Generation --> job_2_generate_report
    end
    pipeline_root --> wf_2_E2E_Report_Generation
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_4_PR_Test_Analysis["PR Test Analysis (1 jobs)"]
      direction TB
      wf_4_PR_Test_Analysis(["Trigger: PR Test Analysis"]):::atlasWorkflow
      job_4_analyze["analyze"]:::atlasJob
      wf_4_PR_Test_Analysis --> job_4_analyze
    end
    pipeline_root --> wf_4_PR_Test_Analysis
  end
```
