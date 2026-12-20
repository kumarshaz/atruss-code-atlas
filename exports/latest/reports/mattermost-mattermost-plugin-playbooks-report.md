---
title: Architecture — mattermost/mattermost-plugin-playbooks
description: Arc42 and Pipeline report for mattermost/mattermost-plugin-playbooks
---

# Repository Architecture Analysis: mattermost/mattermost-plugin-playbooks

## Metadata
- **SHA**: `aaac5de761bd34543503df4e1968777221941494`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.41
- **avg_cyclomatic_complexity**: 3.44
- **component_count**: 286
- **dead_code_count**: 2
- **dead_code_symbols**: 2 entry(ies)
- **duplication_pct**: 86.86
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 812
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 146481
- **max_cognitive_complexity**: 295
- **max_cyclomatic_complexity**: 226
- **sloc**: 111353
- **test_file_count**: 644

# Architecture: mattermost/mattermost-plugin-playbooks

## Context
- **Repository**: `mattermost/mattermost-plugin-playbooks`
- **SHA**: `aaac5de761bd34543503df4e1968777221941494`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — mattermost/mattermost-plugin-playbooks
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["mattermost/mattermost-plugin-playbooks (286 components)"]):::atlasRoot
    subgraph sg_dir_0_webapp["webapp (253)"]
      direction TB
      dir_0_webapp["webapp (253)"]:::atlasCategory
      sub_0_0_src["src (252)"]:::atlasWorkflow
      dir_0_webapp --> sub_0_0_src
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_webapp --> sub_0_1__module_root_
    end
    repo_root --> dir_0_webapp
    dir_1_client["client (28)"]:::atlasCategory
    repo_root --> dir_1_client
    dir_2_e2e_tests["e2e-tests (4)"]:::atlasCategory
    repo_root --> dir_2_e2e_tests
    dir_3_loadtest["loadtest (1)"]:::atlasCategory
    repo_root --> dir_3_loadtest
```

## Component Details

Showing top 60 representative components out of 286 across 4 module group(s):

- **Module `webapp`** (253 components — UI_COMPONENT: 252, MODULE: 1)
- **Module `client`** (28 components — module: 28)
- **Module `e2e-tests`** (4 components — MODULE: 2, SERVICE: 1, API_ROUTE: 1)
- **Module `loadtest`** (1 components — MODULE: 1)

- **ArchiveIcon** (`webapp/src/components/backstage/playbook_list_row.tsx`): UI_COMPONENT (deps: AutoFollowToggle, AutomationCard, AutomationCardSetting, AutomationCardTitle, AutomationHeader, AutomationLabel (+51 more))
- **RetrospectivePost** (`webapp/src/components/retrospective_post.tsx`): UI_COMPONENT (deps: AnchorLinkTitle, AutomationCard, AutomationCardSetting, AutomationCardTitle, AutomationHeader, AutomationLabel (+42 more))
- **LHSRunDotMenu** (`webapp/src/components/backstage/lhs_run_dot_menu.tsx`): UI_COMPONENT (deps: AnchorLinkTitle, AutoFollowToggle, Back, Badge, CONTEXT_MENU_LOCATION, ChecklistHoverMenuButton (+39 more))
- **LHSPlaybookDotMenu** (`webapp/src/components/backstage/lhs_playbook_dot_menu.tsx`): UI_COMPONENT (deps: AnchorLinkTitle, AutoFollowToggle, Back, Badge, ChecklistHoverMenuButton, Content (+37 more))
- **StarButton** (`webapp/src/components/backstage/playbook_editor/playbook_editor.tsx`): UI_COMPONENT (deps: AutoFollowToggle, Back, CopyPlaybook, CopyPlaybookLinkMenuItem, CopyRunLinkMenuItem, ExportChannelLogsMenuItem (+22 more))
- **CheckboxContainer** (`webapp/src/components/checklist_item/checklist_item.tsx`): UI_COMPONENT (deps: AssignToContainer, BaseInput, BaseTextArea, CancelSaveButtons, CancelSaveContainer, CheckBoxButton (+21 more))
- **ChecklistItem** (`webapp/src/components/checklist_item/checklist_item.tsx`): UI_COMPONENT (deps: AssignToContainer, BaseInput, BaseTextArea, CancelSaveButtons, CancelSaveContainer, CheckBoxButton (+21 more))
- **SelectionCheckbox** (`webapp/src/components/checklist_item/checklist_item.tsx`): UI_COMPONENT (deps: AssignToContainer, BaseInput, BaseTextArea, CancelSaveButtons, CancelSaveContainer, CheckBoxButton (+21 more))
- **CONTEXT_MENU_LOCATION** (`webapp/src/components/backstage/playbook_runs/playbook_run/context_menu.tsx`): UI_COMPONENT (deps: AutoFollowToggle, Back, CopyPlaybook, CopyPlaybookLinkMenuItem, CopyRunLinkMenuItem, ExportChannelLogsMenuItem (+20 more))
- **ContextMenu** (`webapp/src/components/backstage/playbook_runs/playbook_run/context_menu.tsx`): UI_COMPONENT (deps: AutoFollowToggle, Back, CopyPlaybook, CopyPlaybookLinkMenuItem, CopyRunLinkMenuItem, ExportChannelLogsMenuItem (+20 more))
- **RenderedText** (`webapp/src/components/markdown_edit.tsx`): UI_COMPONENT (deps: BaseInput, BaseTextArea, ButtonIcon, CancelSaveButtons, CancelSaveContainer, CheckBoxButton (+7 more))
- **RenderedText** (`webapp/src/components/text_edit.tsx`): UI_COMPONENT (deps: BaseInput, BaseTextArea, ButtonIcon, CancelSaveButtons, CancelSaveContainer, CheckBoxButton (+7 more))
- **PlaybooksCategoryName** (`webapp/src/components/sidebar/playbooks_sidebar.tsx`): UI_COMPONENT (deps: CheckboxContainer, ChecklistItem, Icon, ItemContainer, ItemDisplayLabel, MetaItem (+3 more))
- **RunsCategoryName** (`webapp/src/components/sidebar/playbooks_sidebar.tsx`): UI_COMPONENT (deps: CheckboxContainer, ChecklistItem, Icon, ItemContainer, ItemDisplayLabel, MetaItem (+3 more))
- **RetrospectiveFirstReminder** (`webapp/src/components/retrospective_reminder_posts.tsx`): UI_COMPONENT (deps: ButtonIcon, DestructiveButton, FutureTimeSpec, PastTimeSpec, PrimaryButton, SecondaryButton (+2 more))
- **RetrospectiveReminder** (`webapp/src/components/retrospective_reminder_posts.tsx`): UI_COMPONENT (deps: ButtonIcon, DestructiveButton, FutureTimeSpec, PastTimeSpec, PrimaryButton, SecondaryButton (+2 more))
- **ChecklistInputComponent** (`webapp/src/components/checklist/collapsible_checklist.tsx`): UI_COMPONENT (deps: DotMenuIcon, DropdownIcon, DropdownIconRed, StyledDotMenuButton, StyledDropdownMenu, StyledDropdownMenuItem (+1 more))
- **HorizontalBG** (`webapp/src/components/checklist/collapsible_checklist.tsx`): UI_COMPONENT (deps: DotMenuIcon, DropdownIcon, DropdownIconRed, StyledDotMenuButton, StyledDropdownMenu, StyledDropdownMenuItem (+1 more))
- **TitleHelpTextWrapper** (`webapp/src/components/checklist/collapsible_checklist.tsx`): UI_COMPONENT (deps: DotMenuIcon, DropdownIcon, DropdownIconRed, StyledDotMenuButton, StyledDropdownMenu, StyledDropdownMenuItem (+1 more))
- **HoverMenu** (`webapp/src/components/checklist_item/hover_menu.tsx`): UI_COMPONENT (deps: AssignToContainer, DropdownArrow, DueDateButton, DueDateHoverMenuButton, EXTRA_OPTION_PREFIX_PROPERTY_USER, EXTRA_OPTION_PREFIX_ROLE)
- **ExpandRight** (`webapp/src/components/backstage/rhs/rhs.tsx`): UI_COMPONENT (deps: StyledDropdownMenu, StyledDropdownMenuItem, TaskInboxTitle)
- **ParticipantStatusUpdate** (`webapp/src/components/backstage/playbook_runs/playbook_run/status_update.tsx`): UI_COMPONENT (deps: ExpandRight, HeaderSubtitle, HeaderVerticalDivider)
- **ViewerStatusUpdate** (`webapp/src/components/backstage/playbook_runs/playbook_run/status_update.tsx`): UI_COMPONENT (deps: ExpandRight, HeaderSubtitle, HeaderVerticalDivider)
- **AssignToContainer** (`webapp/src/components/checklist_item/assign_to.tsx`): UI_COMPONENT (deps: AssigneeOnlyCompleteControl)
- **BackstageID** (`webapp/src/components/backstage/backstage.tsx`): UI_COMPONENT (deps: ToastProvider)
- **DropdownArrow** (`webapp/src/components/checklist_item/assign_to.tsx`): UI_COMPONENT (deps: AssigneeOnlyCompleteControl)
- **EXTRA_OPTION_PREFIX_PROPERTY_USER** (`webapp/src/components/checklist_item/assign_to.tsx`): UI_COMPONENT (deps: AssigneeOnlyCompleteControl)
- **EXTRA_OPTION_PREFIX_ROLE** (`webapp/src/components/checklist_item/assign_to.tsx`): UI_COMPONENT (deps: AssigneeOnlyCompleteControl)
- **Participants** (`webapp/src/components/backstage/playbook_runs/playbook_run/rhs_participants.tsx`): UI_COMPONENT (deps: SendMessageButton)
- **Placeholder** (`webapp/src/components/backstage/playbook_editor/outline/section_status_updates.tsx`): UI_COMPONENT (deps: WebhooksInput)
- **ScrollNav** (`webapp/src/components/backstage/playbook_editor/outline/outline.tsx`): UI_COMPONENT (deps: Placeholder)
- **Sections** (`webapp/src/components/backstage/playbook_editor/outline/outline.tsx`): UI_COMPONENT (deps: Placeholder)
- **TemplateDropdown** (`webapp/src/components/templates/template_selector.tsx`): UI_COMPONENT (deps: PresetTemplates)
- **ToastProvider** (`webapp/src/components/backstage/toast_banner.tsx`): UI_COMPONENT (deps: Toast)
- **API_api_index** (`e2e-tests/cypress/tests/support/api/index.js`): API_ROUTE
- **ActionsContainer** (`webapp/src/components/actions_modal.tsx`): UI_COMPONENT
- **AltHeading** (`webapp/src/components/backstage/playbook_list.tsx`): UI_COMPONENT
- **AnchorLinkTitle** (`webapp/src/components/backstage/playbook_runs/shared.tsx`): UI_COMPONENT
- **AssigneeOnlyCompleteControl** (`webapp/src/components/checklist_item/assignee_only_complete_control.tsx`): UI_COMPONENT
- **AssigneeTypeCreator** (`webapp/src/types/playbook.ts`): UI_COMPONENT
- **AssigneeTypeOwner** (`webapp/src/types/playbook.ts`): UI_COMPONENT
- **AssigneeTypePropertyUser** (`webapp/src/types/playbook.ts`): UI_COMPONENT
- **AttachToPlaybookRunPostMenuText** (`webapp/src/components/post_menu.tsx`): UI_COMPONENT
- **AutoAssignOwner** (`webapp/src/components/backstage/playbook_edit/automation/auto_assign_owner.tsx`): UI_COMPONENT
- **AutoFollowToggle** (`webapp/src/components/backstage/playbook_editor/controls.tsx`): UI_COMPONENT
- **AutomationCard** (`webapp/src/components/backstage/playbook_edit/automation/styles.tsx`): UI_COMPONENT
- **AutomationCardSetting** (`webapp/src/components/backstage/playbook_edit/automation/styles.tsx`): UI_COMPONENT
- **AutomationCardTitle** (`webapp/src/components/backstage/playbook_edit/automation/styles.tsx`): UI_COMPONENT
- **AutomationHeader** (`webapp/src/components/backstage/playbook_edit/automation/styles.tsx`): UI_COMPONENT
- **AutomationLabel** (`webapp/src/components/backstage/playbook_edit/automation/styles.tsx`): UI_COMPONENT
- **AutomationTitle** (`webapp/src/components/backstage/playbook_edit/automation/styles.tsx`): UI_COMPONENT
- **Back** (`webapp/src/components/backstage/playbook_editor/controls.tsx`): UI_COMPONENT
- **BackstageSubheader** (`webapp/src/components/backstage/styles.tsx`): UI_COMPONENT
- **BackstageSubheaderDescription** (`webapp/src/components/backstage/styles.tsx`): UI_COMPONENT
- **Badge** (`webapp/src/components/backstage/playbook_runs/playbook_run/rhs_info_waiting_time.tsx`): UI_COMPONENT
- **Badge** (`webapp/src/components/backstage/playbook_runs/shared.tsx`): UI_COMPONENT
- **Banner** (`webapp/src/components/backstage/styles.tsx`): UI_COMPONENT
- **BarButton** (`webapp/src/components/checklist/multi_select_action_bar.tsx`): UI_COMPONENT
- **BaseInput** (`webapp/src/components/assets/inputs.tsx`): UI_COMPONENT
- **BaseTextArea** (`webapp/src/components/assets/inputs.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (44.31/100)
- **Technical Debt Score**: 55.69
- **Estimated Remediation Effort**: 741.79h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 44.24 | 0.20 | avg_cc=3.44, max_cc=226, duplication=86.86%, dead_code=2 |
| Dependency Health | `A` | 96.40 | 0.15 | dependencies=2899, outdated=0, vulnerable=209, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=3.41, max_cognitive=295, fitness_violations=3, oversized_files=12 |
| Pipeline Health | `F` | 33.00 | 0.15 | workflows=4, operational_antipatterns=18, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=634, secrets=2, pipeline_security_findings=24 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (86.86) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (295.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (226.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2899 | **Vulnerabilities**: 634 | **Secrets**: 2

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2328-f5f3-gj25`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-259r-337f-4rfw`** `github.com/klauspost/compress` `1.18.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g46-22mc-6gwp`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.8.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2vgq-wchc-25w7`** `node-forge` `1.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2wm5-q62r-hmrv`** `colord` `2.9.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-32h7-7j94-8fc2`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20260626143749-f31c2869bad3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3487-3j7c-7gwj`** `github.com/mattermost/mattermost/server/v8` `8.0.0-20260626143749-f31c2869bad3` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `e2e-tests/cypress/package.json:36` (`"client-oauth2": "gith***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `e2e-tests/cypress/tests/support/api/keycloak_realm.json:558` (`"saml.signing.private.key" : "MIIE***REDACTED***",`)

### Inventory Sample
- `github.com/Masterminds/squirrel` `1.5.4` (golang, `go.mod`)
- `github.com/MicahParks/jwkset` `0.11.0` (golang, `go.mod`)
- `github.com/MicahParks/keyfunc/v3` `3.3.3` (golang, `go.mod`)
- `github.com/blang/semver` `3.5.1+incompatible` (golang, `go.mod`)
- `github.com/golang-jwt/jwt/v5` `5.3.1` (golang, `go.mod`)
- `github.com/golang/mock` `1.6.0` (golang, `go.mod`)
- `github.com/google/go-querystring` `1.1.0` (golang, `client/go.mod`)
- `github.com/google/uuid` `1.6.0` (golang, `go.mod`)
- `github.com/gorilla/mux` `1.8.1` (golang, `go.mod`)
- `github.com/graph-gophers/dataloader/v7` `7.1.0` (golang, `go.mod`)
- `github.com/graph-gophers/graphql-go` `1.11.2` (golang, `go.mod`)
- `github.com/hashicorp/go-multierror` `1.1.1` (golang, `go.mod`)
- `github.com/jmoiron/sqlx` `1.4.0` (golang, `go.mod`)
- `github.com/lib/pq` `1.12.3` (golang, `go.mod`)
- `github.com/mattermost/mattermost-load-test-ng` `1.31.1-0.20260126111505-259c9598ea05` (golang, `go.mod`)
- `github.com/mattermost/mattermost-plugin-agents` `1.14.1-0.20260501175157-27e12955f081` (golang, `go.mod`)
- `github.com/mattermost/mattermost-plugin-playbooks/client` `0.8.0` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.1.12` (golang, `client/go.mod`)
- `github.com/mattermost/mattermost/server/public` `0.4.3` (golang, `go.mod`)
- `github.com/mattermost/mattermost/server/v8` `8.0.0-20260626143749-f31c2869bad3` (golang, `go.mod`)
- `github.com/mattermost/morph` `1.1.0` (golang, `go.mod`)
- `github.com/microcosm-cc/bluemonday` `1.0.27` (golang, `go.mod`)
- `github.com/mitchellh/mapstructure` `1.5.0` (golang, `go.mod`)
- `github.com/modelcontextprotocol/go-sdk` `1.5.0` (golang, `go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `client/go.mod`)
- `github.com/pkg/errors` `0.9.1` (golang, `go.mod`)
- `github.com/prometheus/client_golang` `1.23.2` (golang, `go.mod`)
- `github.com/sirupsen/logrus` `1.9.4` (golang, `go.mod`)
- `github.com/stretchr/testify` `1.10.0` (golang, `client/go.mod`)
- `github.com/stretchr/testify` `1.11.1` (golang, `go.mod`)
- ... (+2869 more dependencies)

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
        mod_client["client"]:::atlasCategory
        mod_e2e_tests_cypress["e2e-tests/cypress"]:::atlasCategory
        mod_e2e_tests_playwright["e2e-tests/playwright"]:::atlasCategory
        mod_loadtest_browser["loadtest/browser"]:::atlasCategory
        mod_webapp["webapp"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__cursor_Dockerfile[".cursor/Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yaml_lint_web["ci.yaml#lint-web"]:::atlasJob
        job_ci_yaml_upload["ci.yaml#upload"]:::atlasJob
        job_ci_yaml_upload_fips["ci.yaml#upload-fips"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_aws["aws"]:::atlasTarget
    end
    job_ci_yaml_upload -->|DEPLOYS_TO| env_aws
    job_ci_yaml_upload_fips -->|DEPLOYS_TO| env_aws
    mod__cursor -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_client -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_e2e_tests_cypress -->|BUILT_BY| job_ci_yaml_lint_web
    mod_e2e_tests_playwright -->|BUILT_BY| job_ci_yaml_lint_web
    mod_loadtest_browser -->|PACKAGED_BY| art__cursor_Dockerfile
    mod_webapp -->|BUILT_BY| job_ci_yaml_lint_web
```

- `ci.yaml#upload` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `ci.yaml#upload-fips` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `.cursor` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `client` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `e2e-tests/cypress` (code_module) --[BUILT_BY]--> `ci.yaml#lint-web` (ci_job)
- `e2e-tests/playwright` (code_module) --[BUILT_BY]--> `ci.yaml#lint-web` (ci_job)
- `loadtest/browser` (code_module) --[PACKAGED_BY]--> `.cursor/Dockerfile` (container)
- `webapp` (code_module) --[BUILT_BY]--> `ci.yaml#lint-web` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — mattermost/mattermost-plugin-playbooks
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["mattermost/mattermost-plugin-playbooks (4 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (2 workflows · 16 jobs)"]
    direction TB
    subgraph sg_wf_0_ci["ci (15 jobs)"]
      direction TB
      wf_0_ci(["Trigger: ci"]):::atlasWorkflow
      job_0_buildenv["buildenv"]:::atlasJob
      job_0_lint_web["lint-web"]:::atlasJob
      job_0_lint_go["lint-go"]:::atlasJob
      wf_0_ci --> job_0_buildenv
      job_0_buildenv --> job_0_lint_web
      job_0_buildenv --> job_0_lint_go
    end
    pipeline_root --> wf_0_ci
    subgraph sg_wf_3_PR_Test_Analysis["PR Test Analysis (1 jobs)"]
      direction TB
      wf_3_PR_Test_Analysis(["Trigger: PR Test Analysis"]):::atlasWorkflow
      job_3_analyze["analyze"]:::atlasJob
      wf_3_PR_Test_Analysis --> job_3_analyze
    end
    pipeline_root --> wf_3_PR_Test_Analysis
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_2_PR_Test_Analysis_Override["PR Test Analysis Override (1 jobs)"]
      direction TB
      wf_2_PR_Test_Analysis_Override(["Trigger: PR Test Analysis Override"]):::atlasWorkflow
      job_2_override["override"]:::atlasJob
      wf_2_PR_Test_Analysis_Override --> job_2_override
    end
    pipeline_root --> wf_2_PR_Test_Analysis_Override
  end
  subgraph sg_grp_2_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_1_CodeQL["CodeQL (1 jobs)"]
      direction TB
      wf_1_CodeQL(["Trigger: CodeQL"]):::atlasWorkflow
      job_1_analyze["analyze"]:::atlasJob
      wf_1_CodeQL --> job_1_analyze
    end
    pipeline_root --> wf_1_CodeQL
  end
```
