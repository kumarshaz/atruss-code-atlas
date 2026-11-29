---
title: Architecture — calcom/cal.diy
description: Arc42 and Pipeline report for calcom/cal.diy
---

# Repository Architecture Analysis: calcom/cal.diy

## Metadata
- **SHA**: `ae027bb70e694e2d2c44569f398d6cbcee0389b1`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.56
- **avg_cyclomatic_complexity**: 3.75
- **component_count**: 1685
- **dead_code_count**: 15
- **dead_code_symbols**: 15 entry(ies)
- **duplication_pct**: 87.05
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 5075
- **fitness_passed**: False
- **fitness_violation_count**: 32
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 551717
- **max_cognitive_complexity**: 204
- **max_cyclomatic_complexity**: 197
- **sloc**: 473608
- **test_file_count**: 517

# Architecture: calcom/cal.diy

## Context
- **Repository**: `calcom/cal.diy`
- **SHA**: `ae027bb70e694e2d2c44569f398d6cbcee0389b1`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — calcom/cal.diy
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["calcom/cal.diy (1685 components)"]):::atlasRoot
    subgraph sg_dir_0_packages["packages (1014)"]
      direction TB
      dir_0_packages["packages (1014)"]:::atlasCategory
      sub_0_0_app_store["app-store (237)"]:::atlasWorkflow
      dir_0_packages --> sub_0_0_app_store
      sub_0_1_features["features (220)"]:::atlasWorkflow
      dir_0_packages --> sub_0_1_features
      sub_0_2_coss_ui["coss-ui (155)"]:::atlasWorkflow
      dir_0_packages --> sub_0_2_coss_ui
      sub_0_more["+16 more submodules (402)"]:::atlasMore
      dir_0_packages --> sub_0_more
    end
    repo_root --> dir_0_packages
    subgraph sg_dir_1_apps["apps (666)"]
      direction TB
      dir_1_apps["apps (666)"]:::atlasCategory
      sub_1_0_web["web (506)"]:::atlasWorkflow
      dir_1_apps --> sub_1_0_web
      sub_1_1_api["api (159)"]:::atlasWorkflow
      dir_1_apps --> sub_1_1_api
      sub_1_2_docs["docs (1)"]:::atlasWorkflow
      dir_1_apps --> sub_1_2_docs
    end
    repo_root --> dir_1_apps
    dir_2_example_apps["example-apps (4)"]:::atlasCategory
    repo_root --> dir_2_example_apps
    dir_3__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_3__root_
    sub_0_more -.->|"614 deps"| sub_0_1_features
    sub_1_0_web -.->|"350 deps"| sub_0_1_features
    sub_0_0_app_store -.->|"222 deps"| sub_0_1_features
    sub_0_more -.->|"220 deps"| sub_1_0_web
    sub_0_1_features -.->|"41 deps"| sub_0_more
    sub_1_0_web -.->|"31 deps"| sub_0_more
    sub_0_more -.->|"30 deps"| sub_0_0_app_store
    sub_0_1_features -.->|"29 deps"| sub_1_0_web
    sub_0_0_app_store -.->|"13 deps"| sub_0_more
    sub_0_more -.->|"12 deps"| sub_1_1_api
    sub_1_0_web -.->|"3 deps"| sub_0_0_app_store
    sub_0_more -.->|"2 deps"| dir_2_example_apps
    linkStyle 12 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
    linkStyle 16 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details

Showing top 60 representative components out of 1685 across 4 module group(s):

- **Module `packages`** (1014 components — UI_COMPONENT: 600, SERVICE: 141, MODULE: 113)
- **Module `apps`** (666 components — UI_COMPONENT: 425, API_ROUTE: 114, SERVICE: 82)
- **Module `example-apps`** (4 components — API_ROUTE: 2, MODULE: 1, UI_COMPONENT: 1)
- **Module `(root)`** (1 components — MODULE: 1)

- **DisconnectIntegrationComponent** (`packages/ui/components/disconnect-calendar-integration/DisconnectIntegration.tsx`): UI_COMPONENT (deps: AcceptBookingButton, AccountDialog, AddFilterButton, AddGuestsDialog, AppSetDefaultLinkDialog, ArrowButton (+45 more))
- **AvailabilitySettings** (`packages/platform/atoms/availability/AvailabilitySettings.tsx`): UI_COMPONENT (deps: API_api-key_index, API_api-to-internal_index, API_api_index, API_internal-to-api_index, API_or-guard_index, API_transformed_index (+38 more))
- **EmailField** (`packages/ui/components/form/inputs/Input.tsx`): UI_COMPONENT (deps: Arrow, Bookings, Content, Input, InputField, Label (+29 more))
- **EmailInput** (`packages/ui/components/form/inputs/Input.tsx`): UI_COMPONENT (deps: Arrow, Bookings, Content, Input, InputField, Label (+29 more))
- **FilterSearchField** (`packages/ui/components/form/inputs/Input.tsx`): UI_COMPONENT (deps: Arrow, Bookings, Content, Input, InputField, Label (+29 more))
- **NumberInput** (`packages/ui/components/form/inputs/Input.tsx`): UI_COMPONENT (deps: Arrow, Bookings, Content, Input, InputField, Label (+29 more))
- **PasswordField** (`packages/ui/components/form/inputs/Input.tsx`): UI_COMPONENT (deps: Arrow, Bookings, Content, Input, InputField, Label (+29 more))
- **TextArea** (`packages/ui/components/form/inputs/Input.tsx`): UI_COMPONENT (deps: Arrow, Bookings, Content, Input, InputField, Label (+29 more))
- **TextAreaField** (`packages/ui/components/form/inputs/Input.tsx`): UI_COMPONENT (deps: Arrow, Bookings, Content, Input, InputField, Label (+29 more))
- **Booker** (`apps/web/modules/bookings/components/Booker.tsx`): UI_COMPONENT (deps: AvailableTimeSlots, Away, BookEventForm, BookEventFormWrapperComponent, BookFormAsModal, Bookings (+26 more))
- **BookingAuditTaskerProducerService** (`packages/features/booking-audit/lib/service/BookingAuditTaskerProducerService.ts`): SERVICE (deps: AcceptedAuditActionService, AttendeeAddedAuditActionService, AttendeeRemovedAuditActionService, Bookings, CancelledAuditActionService, CreatedAuditActionService (+25 more))
- **FilterSelect** (`packages/ui/components/filter-select/index.tsx`): UI_COMPONENT (deps: AcceptBookingButton, AddFilterButton, AnimatedPopover, ArrowButton, Badge, Button (+25 more))
- **ConfirmationContent** (`packages/ui/components/dialog/ConfirmationDialogContent.tsx`): UI_COMPONENT (deps: AccountDialog, AddGuestsDialog, AppSetDefaultLinkDialog, CancelBookingDialog, ChargeCardDialog, ConfirmDialog (+23 more))
- **ConfirmationDialogContent** (`packages/ui/components/dialog/ConfirmationDialogContent.tsx`): UI_COMPONENT (deps: AccountDialog, AddGuestsDialog, AppSetDefaultLinkDialog, CancelBookingDialog, ChargeCardDialog, ConfirmDialog (+23 more))
- **WizardLayout** (`packages/ui/components/layout/WizardLayout.tsx`): UI_COMPONENT (deps: AcceptBookingButton, AccountsStepCard, AddFilterButton, ArrowButton, Button, ClearFiltersButton (+21 more))
- **CalendarSettingsPlatformWrapper** (`packages/platform/atoms/calendar-settings/wrappers/CalendarSettingsPlatformWrapper.tsx`): UI_COMPONENT (deps: API_api-key_index, API_api-to-internal_index, API_api_index, API_internal-to-api_index, API_or-guard_index, API_transformed_index (+20 more))
- **OOOWebhookService** (`packages/features/webhooks/lib/service/OOOWebhookService.ts`): SERVICE (deps: API_alby_webhook, API_btcpayserver_webhook, API_paypal_webhook, API_stripe_webhook, API_stripepayment_webhook, BookingWebhookService (+20 more))
- **BookingDetailsSheet** (`apps/web/modules/bookings/components/BookingDetailsSheet.tsx`): UI_COMPONENT (deps: AcceptBookingButton, BookingActionsDropdown, BookingActionsStoreContext, BookingActionsStoreProvider, BookingDetailsSheetStoreProvider, Bookings (+19 more))
- **EditUserSheet** (`apps/web/modules/users/components/UserTable/EditSheet/EditUserSheet.tsx`): UI_COMPONENT (deps: Bookings, CalendarStoreContext, CompanyEmailOrganizationBanner, DisplayInfo, EditForm, OrganizationBanner (+18 more))
- **BookingCalendarContainer** (`apps/web/modules/bookings/components/BookingCalendarContainer.tsx`): UI_COMPONENT (deps: BookingCalendarView, BookingDetailsSheet, BookingDetailsSheetStoreProvider, Bookings, SYSTEM_SEGMENT_PREFIX, ViewToggleButton (+17 more))
- **BookingWebhookService** (`packages/features/webhooks/lib/service/BookingWebhookService.ts`): SERVICE (deps: API_alby_webhook, API_btcpayserver_webhook, API_paypal_webhook, API_stripe_webhook, API_stripepayment_webhook, Bookings (+17 more))
- **Editor** (`packages/ui/components/editor/Editor.tsx`): UI_COMPONENT (deps: AddVariablesPlugin, Bookings, EditablePlugin, PlainTextPlugin, PlaygroundAutoLinkPlugin, SYSTEM_SEGMENT_PREFIX (+17 more))
- **RecordingWebhookService** (`packages/features/webhooks/lib/service/RecordingWebhookService.ts`): SERVICE (deps: API_alby_webhook, API_btcpayserver_webhook, API_paypal_webhook, API_stripe_webhook, API_stripepayment_webhook, Bookings (+17 more))
- **Select** (`packages/ui/components/form/select/Select.tsx`): UI_COMPONENT (deps: Bookings, Input, InputField, Label, SYSTEM_SEGMENT_PREFIX, TextField (+17 more))
- **SelectField** (`packages/ui/components/form/select/Select.tsx`): UI_COMPONENT (deps: Bookings, Input, InputField, Label, SYSTEM_SEGMENT_PREFIX, TextField (+17 more))
- **SelectWithValidation** (`packages/ui/components/form/select/Select.tsx`): UI_COMPONENT (deps: Bookings, Input, InputField, Label, SYSTEM_SEGMENT_PREFIX, TextField (+17 more))
- **BookingAuditViewerService** (`packages/features/booking-audit/lib/service/BookingAuditViewerService.ts`): SERVICE (deps: BookingAuditAccessService, Bookings, EnrichmentDataStore, RescheduledAuditActionService, SYSTEM_SEGMENT_PREFIX, SeatRescheduledAuditActionService (+16 more))
- **BookingListContainer** (`apps/web/modules/bookings/components/BookingListContainer.tsx`): UI_COMPONENT (deps: BookingDetailsSheet, BookingDetailsSheetStoreProvider, BookingList, Bookings, SYSTEM_SEGMENT_PREFIX, ViewToggleButton (+16 more))
- **Input** (`packages/ui/components/form/inputs/TextField.tsx`): UI_COMPONENT (deps: Bookings, HintsOrErrors, Label, PlanIcon, SYSTEM_SEGMENT_PREFIX, ThemeLabel (+16 more))
- **InputField** (`packages/ui/components/form/inputs/TextField.tsx`): UI_COMPONENT (deps: Bookings, HintsOrErrors, Label, PlanIcon, SYSTEM_SEGMENT_PREFIX, ThemeLabel (+16 more))
- **InstallAppButtonWithoutPlanCheck** (`packages/app-store/InstallAppButtonWithoutPlanCheck.tsx`): UI_COMPONENT (deps: AppSettingsComponentsMap, Bookings, EventTypeAddonMap, EventTypeSettingsMap, InstallAppButtonMap, SYSTEM_SEGMENT_PREFIX (+16 more))
- **TextField** (`packages/ui/components/form/inputs/TextField.tsx`): UI_COMPONENT (deps: Bookings, HintsOrErrors, Label, PlanIcon, SYSTEM_SEGMENT_PREFIX, ThemeLabel (+16 more))
- **AppListCard** (`packages/ui/components/app-list-card/AppListCard.tsx`): UI_COMPONENT (deps: AppList, Avatar, Badge, BlockedList, BookingList, CreditsBadge (+15 more))
- **AvailabilitySettingsPlatformWrapper** (`packages/platform/atoms/availability/wrappers/AvailabilitySettingsPlatformWrapper.tsx`): UI_COMPONENT (deps: AtomsWrapper, AvailabilitySettings, Bookings, QUERY_KEY, SYSTEM_SEGMENT_PREFIX, ZActiveFilter (+15 more))
- **BookerEmbed** (`packages/platform/atoms/booker-embed/BookerEmbed.tsx`): UI_COMPONENT (deps: BaseCalProvider, BookerPlatformWrapper, Bookings, CalProvider, SYSTEM_SEGMENT_PREFIX, ZActiveFilter (+15 more))
- **BookerPlatformWrapper** (`packages/platform/atoms/booker/BookerPlatformWrapper.tsx`): UI_COMPONENT (deps: AtomsContext, AtomsWrapper, Bookings, QUERY_KEY, SYSTEM_SEGMENT_PREFIX, ZActiveFilter (+15 more))
- **EventTypePlatformWrapper** (`packages/platform/atoms/event-types/wrappers/EventTypePlatformWrapper.tsx`): UI_COMPONENT (deps: AtomsContext, AtomsWrapper, Bookings, QUERY_KEY, SYSTEM_SEGMENT_PREFIX, ZActiveFilter (+15 more))
- **OverlayCalendar** (`apps/web/modules/bookings/components/OverlayCalendar/OverlayCalendar.tsx`): UI_COMPONENT (deps: Bookings, OverlayCalendarContinueModal, OverlayCalendarSettingsModal, OverlayCalendarSwitch, SYSTEM_SEGMENT_PREFIX, ZActiveFilter (+15 more))
- **RegularBookingService** (`packages/features/bookings/lib/service/RegularBookingService.ts`): SERVICE (deps: BookingEventHandlerService, BookingRepository, Bookings, LuckyUserService, SYSTEM_SEGMENT_PREFIX, ZActiveFilter (+15 more))
- **BookingActionsDropdown** (`apps/web/components/booking/actions/BookingActionsDropdown.tsx`): UI_COMPONENT (deps: BookingActionsStoreContext, BookingActionsStoreProvider, Bookings, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters (+14 more))
- **PlatformManagedUsersTable** (`apps/web/modules/users/components/UserTable/PlatformManagedUsersTable.tsx`): UI_COMPONENT (deps: Bookings, DeleteBulkUsers, DeleteMemberModal, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters (+14 more))
- **SplitButton** (`packages/ui/components/button/SplitButton.tsx`): UI_COMPONENT (deps: AcceptBookingButton, AddFilterButton, ArrowButton, Button, ClearFiltersButton, ColumnVisibilityButton (+14 more))
- **AppCard** (`packages/app-store/_components/AppCard.tsx`): UI_COMPONENT (deps: Bookings, OmniInstallAppButton, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **AppSettings** (`packages/app-store/zapier/components/AppSettingsInterface.tsx`): UI_COMPONENT (deps: Bookings, SYSTEM_SEGMENT_PREFIX, TemplateCard, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **BookerWebWrapper** (`apps/web/modules/bookings/components/BookerWebWrapper.tsx`): UI_COMPONENT (deps: Booker, Bookings, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **BookingCalendarView** (`apps/web/modules/bookings/components/BookingCalendarView.tsx`): UI_COMPONENT (deps: BookingDetailsSheetStoreProvider, Bookings, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **CalendarsTaskService** (`packages/features/calendars/lib/tasker/CalendarsTaskService.ts`): SERVICE (deps: Bookings, SYSTEM_SEGMENT_PREFIX, UserRepository, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **EditForm** (`apps/web/modules/users/components/UserTable/EditSheet/EditUserForm.tsx`): UI_COMPONENT (deps: Bookings, CalendarStoreContext, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **EventTypeAppCard** (`packages/app-store/_components/EventTypeAppCardInterface.tsx`): UI_COMPONENT (deps: Bookings, DynamicComponent, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **EventTypeAppSettings** (`packages/app-store/_components/EventTypeAppSettingsInterface.tsx`): UI_COMPONENT (deps: Bookings, DynamicComponent, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **InstallAppButton** (`packages/app-store/InstallAppButton.tsx`): UI_COMPONENT (deps: Bookings, InstallAppButtonWithoutPlanCheck, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **InstallAppButton** (`packages/app-store/office365video/components/InstallAppButton.tsx`): UI_COMPONENT (deps: AccountDialog, Bookings, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **MockPermissionCheckService** (`packages/trpc/server/routers/viewer/me/get.handler.test.ts`): SERVICE (deps: Bookings, PermissionCheckService, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **MockUserRepository** (`packages/trpc/server/routers/viewer/me/get.handler.test.ts`): DATA_ACCESS_LAYER (deps: Bookings, PermissionCheckService, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **OmniInstallAppButton** (`packages/app-store/_components/OmniInstallAppButton.tsx`): UI_COMPONENT (deps: Bookings, InstallAppButton, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **OutOfOfficeEntriesList** (`apps/web/modules/settings/outOfOffice/OutOfOfficeEntriesList.tsx`): UI_COMPONENT (deps: Bookings, OutOfOfficeToggleGroup, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **QUERY_KEY** (`packages/platform/atoms/event-types/hooks/useAtomGetAllEventTypes.ts`): UI_COMPONENT (deps: AtomsContext, Bookings, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **QUERY_KEY** (`packages/platform/atoms/hooks/schedules/useAtomGetAllSchedules.ts`): UI_COMPONENT (deps: AtomsContext, Bookings, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **ToolbarPlugin** (`packages/ui/components/editor/plugins/ToolbarPlugin.tsx`): UI_COMPONENT (deps: AddVariablesDropdown, Bookings, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter (+13 more))
- **AvailableSlotsService** (`packages/trpc/server/routers/viewer/slots/util.ts`): SERVICE (deps: Bookings, SYSTEM_SEGMENT_PREFIX, ZActiveFilter, ZActiveFilters, ZColumnFilter, ZColumnSizing (+12 more))

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (28.17/100)
- **Technical Debt Score**: 71.83
- **Estimated Remediation Effort**: 541.12h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 27.00 | 0.20 | avg_cc=3.75, max_cc=197, duplication=87.05%, dead_code=15 |
| Dependency Health | `B` | 81.77 | 0.15 | dependencies=837, outdated=0, vulnerable=54, has_lockfile=False |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=3.56, max_cognitive=204, fitness_violations=32, oversized_files=20 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=50, operational_antipatterns=53, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=240, secrets=15, pipeline_security_findings=59 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AdminWatchlistOperationsService -> OrganizationWatchlistOperationsService -> AdminWatchlistOperationsService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AdminWatchlistOperationsService -> PermissionCheckService -> AdminWatchlistOperationsService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingActionsDropdown -> BookingActionsStoreContext -> CalendarStoreContext -> PermissionCheckService -> Bookings -> BookingListContainer -> BookingDetailsSheet -> BookingActionsDropdown)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingActionsDropdown -> BookingActionsStoreProvider -> CalendarStoreContext -> PermissionCheckService -> Bookings -> BookingListContainer -> BookingDetailsSheet -> BookingActionsDropdown)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingActionsDropdown -> Bookings -> BookingListContainer -> BookingDetailsSheet -> BookingActionsDropdown)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingActionsStoreContext -> CalendarStoreContext -> PermissionCheckService -> Bookings -> BookingListContainer -> BookingDetailsSheet -> BookingActionsStoreContext)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingActionsStoreProvider -> CalendarStoreContext -> PermissionCheckService -> Bookings -> BookingListContainer -> BookingDetailsSheet -> BookingActionsStoreProvider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingDetailsSheet -> BookingDetailsSheetStoreProvider -> Bookings -> BookingListContainer -> BookingDetailsSheet)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingDetailsSheet -> Bookings -> BookingListContainer -> BookingDetailsSheet)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingDetailsSheetStoreProvider -> Bookings -> BookingListContainer -> BookingDetailsSheetStoreProvider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingList -> Bookings -> BookingListContainer -> BookingList)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (BookingListContainer -> Bookings -> BookingListContainer)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (CalendarViewPlatformWrapper -> EventTypeCalendarViewComponent -> CalendarViewPlatformWrapper)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ComponentForField -> Components -> ComponentForField)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Components -> FormBuilderField -> Components)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (LocationInfo -> PersonInfo -> LocationInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (LocationInfo -> PersonInfo -> WhenInfo -> LocationInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (LocationInfo -> PersonInfo -> WhenInfo -> WhoInfo -> LocationInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (LocationInfo -> WhenInfo -> LocationInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (LocationInfo -> WhenInfo -> PersonInfo -> LocationInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (LocationInfo -> WhenInfo -> WhoInfo -> LocationInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (LocationInfo -> WhoInfo -> LocationInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (LocationInfo -> WhoInfo -> WhenInfo -> LocationInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (LocationInfo -> WhoInfo -> WhenInfo -> PersonInfo -> LocationInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (OAuthClientCreateDialog -> OAuthClientFormFields -> OAuthClientCreateDialog)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (OrganizationBillingPortalService -> TeamBillingPortalService -> OrganizationBillingPortalService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (PersonInfo -> WhenInfo -> PersonInfo)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (PopularAppsSlider -> RecentAppsSlider -> PopularAppsSlider)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (WhenInfo -> WhoInfo -> WhenInfo)
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (87.05) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (204.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (197.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@calcom/api-proxy** (`apps/api`, react_ts_js, yarn)
- **@calcom/api-v2** (`apps/api/v2`, react_ts_js, yarn) -> internal deps: `@calcom/platform-constants, @calcom/platform-enums, @calcom/platform-libraries, @calcom/platform-types, @calcom/platform-utils, @calcom/prisma`
- **@calcom/docs** (`apps/docs`, react_ts_js, yarn)
- **@calcom/web** (`apps/web`, react_ts_js, yarn) -> internal deps: `@calcom/app-store, @calcom/app-store-cli, @calcom/config, @calcom/dayjs, @calcom/embed-core, @calcom/embed-react, @calcom/embed-snippet, @calcom/features, @calcom/lib, @calcom/platform-enums, @calcom/platform-types, @calcom/prisma, @calcom/testing, @calcom/trpc, @calcom/tsconfig, @calcom/types, @calcom/ui, @coss/ui`
- **@calcom/example-app-credential-sync** (`example-apps/credential-sync`, react_ts_js, yarn) -> internal deps: `@calcom/atoms`
- **@calcom/app-store** (`packages/app-store`, react_ts_js, yarn) -> internal deps: `@calcom/dailyvideo, @calcom/dayjs, @calcom/features, @calcom/i18n, @calcom/lib, @calcom/office365video, @calcom/testing, @calcom/types, @calcom/ui, @calcom/zoomvideo`
- **@calcom/app-store-cli** (`packages/app-store-cli`, react_ts_js, yarn) -> internal deps: `@calcom/lib`
- **@calcom/alby** (`packages/app-store/alby`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/applecalendar** (`packages/app-store/applecalendar`, react_ts_js, yarn) -> internal deps: `@calcom/prisma, @calcom/types`
- **@calcom/attio** (`packages/app-store/attio`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/basecamp3** (`packages/app-store/basecamp3`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/btcpayserver** (`packages/app-store/btcpayserver`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/caldavcalendar** (`packages/app-store/caldavcalendar`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types, @calcom/ui`
- **@calcom/campfire** (`packages/app-store/campfire`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/closecom** (`packages/app-store/closecom`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types`
- **@calcom/dailyvideo** (`packages/app-store/dailyvideo`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types`
- **@calcom/databuddy** (`packages/app-store/databuddy`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/demodesk** (`packages/app-store/demodesk`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/dialpad** (`packages/app-store/dialpad`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/discord** (`packages/app-store/discord`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/dub** (`packages/app-store/dub`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/eightxeight** (`packages/app-store/eightxeight`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/element-call** (`packages/app-store/element-call`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/exchange2013calendar** (`packages/app-store/exchange2013calendar`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types, @calcom/ui`
- **@calcom/exchange2016calendar** (`packages/app-store/exchange2016calendar`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types, @calcom/ui`
- **@calcom/exchangecalendar** (`packages/app-store/exchangecalendar`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types`
- **@calcom/facetime** (`packages/app-store/facetime`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/famulor** (`packages/app-store/famulor`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/fathom** (`packages/app-store/fathom`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/feishucalendar** (`packages/app-store/feishucalendar`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types`
- **@calcom/ga4** (`packages/app-store/ga4`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/giphy** (`packages/app-store/giphy`, react_ts_js, yarn) -> internal deps: `@calcom/prisma, @calcom/types`
- **@calcom/googlecalendar** (`packages/app-store/googlecalendar`, react_ts_js, yarn) -> internal deps: `@calcom/prisma, @calcom/types`
- **@calcom/googlevideo** (`packages/app-store/googlevideo`, react_ts_js, yarn) -> internal deps: `@calcom/prisma, @calcom/types`
- **@calcom/gtm** (`packages/app-store/gtm`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/hitpay** (`packages/app-store/hitpay`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types`
- **@calcom/horizon-workrooms** (`packages/app-store/horizon-workrooms`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/hubspot** (`packages/app-store/hubspot`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types`
- **@calcom/huddle01video** (`packages/app-store/huddle01video`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/types`
- **@calcom/ics-feed** (`packages/app-store/ics-feedcalendar`, react_ts_js, yarn) -> internal deps: `@calcom/lib, @calcom/prisma, @calcom/types, @calcom/ui`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 837 | **Vulnerabilities**: 240 | **Secrets**: 15

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-253c-mchw-3w2r`** `markdown-it` `14.1.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-268h-hp4c-crq3`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-268h-hp4c-crq3`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `1.20.3` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2x7j-588g-ccc2`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2x7j-588g-ccc2`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-35jp-ww65-95wh`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-36xv-jgw5-4q75`** `@nestjs/core` `10.4.20` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-39m8-27wv-hr27`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-39m8-27wv-hr27`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-39q2-94rc-95cp`** `dompurify` `3.3.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-39q2-94rc-95cp`** `dompurify` `3.3.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `10.4.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g43-6gmg-66jw`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3pq3-5fj3-cg6v`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3qcw-2rhx-2726`** `turbo` `2.5.5` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-3qcw-2rhx-2726`** `turbo` `2.7.1` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-3w6x-2g7m-8v23`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-42h9-826w-cgv3`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-445q-vr5w-6q77`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-44g4-m2mj-wpvx`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4672-hwv6-gq62`** `trigger.dev` `4.5.4` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-4ffr-jq9g-5ffx`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4ffr-jq9g-5ffx`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4g23-2xm8-66gc`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4g23-2xm8-66gc`** `nodemailer` `7.0.12` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4hqw-qxg8-jxx2`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.26.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-542g-h47m-68v8`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-55q2-fjhq-7xh7`** `dompurify` `3.3.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-55q2-fjhq-7xh7`** `dompurify` `3.3.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `6.4.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `6.4.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `6.4.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `6.4.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `6.4.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-59h8-w5q6-mfmp`** `trigger.dev` `4.5.4` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-5c9x-8gcm-mpgx`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-5j98-mcp5-4vw2`** `glob` `10.4.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-62hf-57xw-28j9`** `axios` `1.15.0` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `.github/actions/docker-build-and-test/action.yml:157` (`NEXTAUTH_SECRET: "EI4q***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `.github/actions/docker-build-and-test/action.yml:158` (`CALENDSO_ENCRYPTION_KEY: "0zfL***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/api/v2/.env.example:14` (`NEXTAUTH_SECRET="RbyB***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/api/v2/.env.example:26` (`CALENDSO_ENCRYPTION_KEY="Lmqy***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/api/v2/README-PLATFORM.md:50` (`"secret": "eyJh***REDACTED***",`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `apps/api/v2/src/modules/cal-unified-calendars/services/google-calendar.service.spec.ts:163` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `apps/api/v2/src/modules/cal-unified-calendars/services/google-calendar.service.spec.ts:203` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `apps/api/v2/src/modules/cal-unified-calendars/services/google-calendar.service.spec.ts:240` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `apps/api/v2/src/modules/cal-unified-calendars/services/google-calendar.service.spec.ts:418` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/api/v2/src/modules/oauth-clients/controllers/oauth-clients/responses/CreateOAuthClientResponse.dto.ts:16` (`clientSecret: "eyJh***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/api/v2/test/setEnvVars.ts:11` (`NEXTAUTH_SECRET: "XF+H***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/api/v2/test/setEnvVars.ts:12` (`JWT_SECRET: "XF+H***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/api/v2/test/setEnvVars.ts:38` (`VAPID_PRIVATE_KEY: "6cJt***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/web/calendso.yaml:349` (`access_token: ya29***REDACTED***`)
- **[HIGH] `ATRUSS-SEC-005`** at `apps/web/calendso.yaml:350` (`refresh_token: 1//0***REDACTED***`)

### Inventory Sample
- `@axiomhq/winston` `1.2.0` (npm, `apps/api/v2/package.json`)
- `@babel/core` `7.26.10` (npm, `apps/web/package.json`)
- `@base-ui/react` `1.0.0` (npm, `packages/coss-ui/package.json`)
- `@biomejs/biome` `2.3.10` (npm, `apps/web/package.json`)
- `@biomejs/biome` `2.3.10` (npm, `package.json`)
- `@biomejs/biome` `2.3.10` (npm, `packages/coss-ui/package.json`)
- `@biomejs/biome` `2.3.10` (npm, `packages/embeds/embed-core/package.json`)
- `@biomejs/biome` `2.3.10` (npm, `packages/lib/package.json`)
- `@biomejs/biome` `2.3.10` (npm, `packages/testing/package.json`)
- `@biomejs/biome` `2.3.10` (npm, `packages/trpc/package.json`)
- `@biomejs/biome` `2.3.8` (npm, `apps/api/v2/package.json`)
- `@biomejs/biome` `2.3.8` (npm, `packages/app-store-cli/package.json`)
- `@biomejs/biome` `2.3.8` (npm, `packages/ui/package.json`)
- `@boxyhq/saml-jackson` `1.52.2` (npm, `apps/web/package.json`)
- `@calcom/app-store` `*` (npm, `apps/web/package.json`)
- `@calcom/app-store` `*` (npm, `packages/app-store/stripepayment/package.json`)
- `@calcom/app-store-cli` `*` (npm, `apps/web/package.json`)
- `@calcom/atoms` `*` (npm, `example-apps/credential-sync/package.json`)
- `@calcom/atoms` `*` (npm, `packages/features/package.json`)
- `@calcom/atoms` `*` (npm, `packages/platform/examples/base/package.json`)
- `@calcom/config` `*` (npm, `apps/web/package.json`)
- `@calcom/config` `*` (npm, `packages/lib/package.json`)
- `@calcom/config` `*` (npm, `packages/ui/package.json`)
- `@calcom/dailyvideo` `*` (npm, `packages/app-store/package.json`)
- `@calcom/dayjs` `*` (npm, `apps/web/package.json`)
- `@calcom/dayjs` `*` (npm, `packages/app-store/package.json`)
- `@calcom/dayjs` `*` (npm, `packages/app-store/stripepayment/package.json`)
- `@calcom/dayjs` `*` (npm, `packages/emails/package.json`)
- `@calcom/dayjs` `*` (npm, `packages/features/auth/package.json`)
- `@calcom/dayjs` `*` (npm, `packages/features/package.json`)
- ... (+807 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_6ba5d48f_ea85_4180_95fe_fb53a91109cd["6ba5d48f-ea85-4180-95fe-fb53a91109cd"]:::atlasCategory
        mod_apps_api["apps/api"]:::atlasCategory
        mod_apps_api_v2["apps/api/v2"]:::atlasCategory
        mod_apps_web["apps/web"]:::atlasCategory
        mod_apps_web_test["apps/web/test"]:::atlasCategory
        mod_packages_emails["packages/emails"]:::atlasCategory
        mod_packages_embeds_embed_core["packages/embeds/embed-core"]:::atlasCategory
        mod_packages_features["packages/features"]:::atlasCategory
        mod_packages_platform_atoms["packages/platform/atoms"]:::atlasCategory
        mod_packages_platform_examples_base["packages/platform/examples/base"]:::atlasCategory
        mod_packages_prisma["packages/prisma"]:::atlasCategory
        mod_packages_trpc["packages/trpc"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_apps_api_v2_Dockerfile["apps/api/v2/Dockerfile"]:::atlasWorkflow
        art_apps_api_v2_docker_compose_yaml["apps/api/v2/docker-compose.yaml"]:::atlasWorkflow
        art_apps_web_test_docker_compose_yml["apps/web/test/docker-compose.yml"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
        art_packages_emails_docker_compose_yml["packages/emails/docker-compose.yml"]:::atlasWorkflow
        art_packages_prisma_docker_compose_yml["packages/prisma/docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_api_v2_production_build_yml_build["api-v2-production-build.yml#build"]:::atlasJob
        job_api_v2_unit_tests_yml_test["api-v2-unit-tests.yml#test"]:::atlasJob
        job_atoms_production_build_yml_build["atoms-production-build.yml#build"]:::atlasJob
        job_check_prisma_migrations_yml_check_prisma_migrations["check-prisma-migrations.yml#check-prisma-migrations"]:::atlasJob
        job_draft_release_yml_draft_release["draft-release.yml#draft_release"]:::atlasJob
        job_e2e_api_v2_yml_e2e["e2e-api-v2.yml#e2e"]:::atlasJob
        job_e2e_atoms_yml_e2e_atoms["e2e-atoms.yml#e2e-atoms"]:::atlasJob
        job_nextjs_bundle_analysis_annotation_yml_annotate["nextjs-bundle-analysis-annotation.yml#annotate"]:::atlasJob
        job_nextjs_bundle_analysis_yml_analyze["nextjs-bundle-analysis.yml#analyze"]:::atlasJob
    end
    mod_6ba5d48f_ea85_4180_95fe_fb53a91109cd -->|PACKAGED_BY| art_Dockerfile
    mod_6ba5d48f_ea85_4180_95fe_fb53a91109cd -->|PACKAGED_BY| art_docker_compose_yml
    mod_apps_api -->|DEPLOYED_BY| job_draft_release_yml_draft_release
    mod_apps_api -->|PACKAGED_BY| art_Dockerfile
    mod_apps_api -->|PACKAGED_BY| art_docker_compose_yml
    mod_apps_api_v2 -->|BUILT_BY| job_api_v2_production_build_yml_build
    mod_apps_api_v2 -->|BUILT_BY| job_api_v2_unit_tests_yml_test
    mod_apps_api_v2 -->|BUILT_BY| job_e2e_api_v2_yml_e2e
    mod_apps_api_v2 -->|DEPLOYED_BY| job_draft_release_yml_draft_release
    mod_apps_api_v2 -->|PACKAGED_BY| art_Dockerfile
    mod_apps_api_v2 -->|PACKAGED_BY| art_apps_api_v2_Dockerfile
    mod_apps_api_v2 -->|PACKAGED_BY| art_apps_api_v2_docker_compose_yaml
    mod_apps_api_v2 -->|PACKAGED_BY| art_docker_compose_yml
    mod_apps_web -->|BUILT_BY| job_nextjs_bundle_analysis_annotation_yml_annotate
    mod_apps_web -->|BUILT_BY| job_nextjs_bundle_analysis_yml_analyze
    mod_apps_web -->|DEPLOYED_BY| job_draft_release_yml_draft_release
    mod_apps_web -->|PACKAGED_BY| art_Dockerfile
    mod_apps_web_test -->|PACKAGED_BY| art_apps_api_v2_docker_compose_yaml
    mod_apps_web_test -->|PACKAGED_BY| art_apps_web_test_docker_compose_yml
    mod_apps_web_test -->|PACKAGED_BY| art_docker_compose_yml
    mod_apps_web_test -->|PACKAGED_BY| art_packages_emails_docker_compose_yml
    mod_apps_web_test -->|PACKAGED_BY| art_packages_prisma_docker_compose_yml
    mod_packages_emails -->|PACKAGED_BY| art_packages_emails_docker_compose_yml
    mod_packages_embeds_embed_core -->|PACKAGED_BY| art_Dockerfile
    mod_packages_features -->|DEPLOYED_BY| job_draft_release_yml_draft_release
    mod_packages_platform_atoms -->|BUILT_BY| job_atoms_production_build_yml_build
    mod_packages_platform_examples_base -->|BUILT_BY| job_e2e_atoms_yml_e2e_atoms
    mod_packages_prisma -->|BUILT_BY| job_check_prisma_migrations_yml_check_prisma_migrations
    mod_packages_prisma -->|PACKAGED_BY| art_Dockerfile
    mod_packages_prisma -->|PACKAGED_BY| art_packages_prisma_docker_compose_yml
    mod_packages_trpc -->|PACKAGED_BY| art_Dockerfile
    art_apps_api_v2_Dockerfile -->|BUILT_BY| job_api_v2_production_build_yml_build
    art_apps_api_v2_Dockerfile -->|BUILT_BY| job_api_v2_unit_tests_yml_test
    art_apps_api_v2_Dockerfile -->|BUILT_BY| job_e2e_api_v2_yml_e2e
    art_apps_api_v2_Dockerfile -->|DEPLOYED_BY| job_draft_release_yml_draft_release
    art_apps_api_v2_docker_compose_yaml -->|BUILT_BY| job_api_v2_production_build_yml_build
    art_apps_api_v2_docker_compose_yaml -->|BUILT_BY| job_api_v2_unit_tests_yml_test
    art_apps_api_v2_docker_compose_yaml -->|BUILT_BY| job_e2e_api_v2_yml_e2e
    art_apps_api_v2_docker_compose_yaml -->|DEPLOYED_BY| job_draft_release_yml_draft_release
    art_packages_prisma_docker_compose_yml -->|BUILT_BY| job_check_prisma_migrations_yml_check_prisma_migrations
```

- `6ba5d48f-ea85-4180-95fe-fb53a91109cd` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `6ba5d48f-ea85-4180-95fe-fb53a91109cd` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `apps/api` (code_module) --[DEPLOYED_BY]--> `draft-release.yml#draft_release` (ci_job)
- `apps/api` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `apps/api` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `apps/api/v2` (code_module) --[BUILT_BY]--> `api-v2-production-build.yml#build` (ci_job)
- `apps/api/v2` (code_module) --[BUILT_BY]--> `api-v2-unit-tests.yml#test` (ci_job)
- `apps/api/v2` (code_module) --[BUILT_BY]--> `e2e-api-v2.yml#e2e` (ci_job)
- `apps/api/v2` (code_module) --[DEPLOYED_BY]--> `draft-release.yml#draft_release` (ci_job)
- `apps/api/v2` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `apps/api/v2` (code_module) --[PACKAGED_BY]--> `apps/api/v2/Dockerfile` (container)
- `apps/api/v2` (code_module) --[PACKAGED_BY]--> `apps/api/v2/docker-compose.yaml` (container)
- `apps/api/v2` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `apps/web` (code_module) --[BUILT_BY]--> `nextjs-bundle-analysis-annotation.yml#annotate` (ci_job)
- `apps/web` (code_module) --[BUILT_BY]--> `nextjs-bundle-analysis.yml#analyze` (ci_job)
- `apps/web` (code_module) --[DEPLOYED_BY]--> `draft-release.yml#draft_release` (ci_job)
- `apps/web` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `apps/web/test` (code_module) --[PACKAGED_BY]--> `apps/api/v2/docker-compose.yaml` (container)
- `apps/web/test` (code_module) --[PACKAGED_BY]--> `apps/web/test/docker-compose.yml` (container)
- `apps/web/test` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `apps/web/test` (code_module) --[PACKAGED_BY]--> `packages/emails/docker-compose.yml` (container)
- `apps/web/test` (code_module) --[PACKAGED_BY]--> `packages/prisma/docker-compose.yml` (container)
- `packages/emails` (code_module) --[PACKAGED_BY]--> `packages/emails/docker-compose.yml` (container)
- `packages/embeds/embed-core` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `packages/features` (code_module) --[DEPLOYED_BY]--> `draft-release.yml#draft_release` (ci_job)
- `packages/platform/atoms` (code_module) --[BUILT_BY]--> `atoms-production-build.yml#build` (ci_job)
- `packages/platform/examples/base` (code_module) --[BUILT_BY]--> `e2e-atoms.yml#e2e-atoms` (ci_job)
- `packages/prisma` (code_module) --[BUILT_BY]--> `check-prisma-migrations.yml#check-prisma-migrations` (ci_job)
- `packages/prisma` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `packages/prisma` (code_module) --[PACKAGED_BY]--> `packages/prisma/docker-compose.yml` (container)
- `packages/trpc` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `apps/api/v2/Dockerfile` (container) --[BUILT_BY]--> `api-v2-production-build.yml#build` (ci_job)
- `apps/api/v2/Dockerfile` (container) --[BUILT_BY]--> `api-v2-unit-tests.yml#test` (ci_job)
- `apps/api/v2/Dockerfile` (container) --[BUILT_BY]--> `e2e-api-v2.yml#e2e` (ci_job)
- `apps/api/v2/Dockerfile` (container) --[DEPLOYED_BY]--> `draft-release.yml#draft_release` (ci_job)
- `apps/api/v2/docker-compose.yaml` (container) --[BUILT_BY]--> `api-v2-production-build.yml#build` (ci_job)
- `apps/api/v2/docker-compose.yaml` (container) --[BUILT_BY]--> `api-v2-unit-tests.yml#test` (ci_job)
- `apps/api/v2/docker-compose.yaml` (container) --[BUILT_BY]--> `e2e-api-v2.yml#e2e` (ci_job)
- `apps/api/v2/docker-compose.yaml` (container) --[DEPLOYED_BY]--> `draft-release.yml#draft_release` (ci_job)
- `packages/prisma/docker-compose.yml` (container) --[BUILT_BY]--> `check-prisma-migrations.yml#check-prisma-migrations` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — calcom/cal.diy
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["calcom/cal.diy (50 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (17 workflows · 17 jobs)"]
    direction TB
    subgraph sg_wf_3_Atoms_production_Build["Atoms production Build (1 jobs)"]
      direction TB
      wf_3_Atoms_production_Build(["Trigger: Atoms production Build"]):::atlasWorkflow
      job_3_build["build"]:::atlasJob
      wf_3_Atoms_production_Build --> job_3_build
    end
    pipeline_root --> wf_3_Atoms_production_Build
    subgraph sg_wf_36_Changes_Requested["Changes Requested (1 jobs)"]
      direction TB
      wf_36_Changes_Requested(["Trigger: Changes Requested"]):::atlasWorkflow
      job_36_changes_requested["changes-requested"]:::atlasJob
      wf_36_Changes_Requested --> job_36_changes_requested
    end
    pipeline_root --> wf_36_Changes_Requested
  end
  subgraph sg_grp_1_Scheduled___Manual["Scheduled & Manual (16 workflows · 50 jobs)"]
    direction TB
    subgraph sg_wf_0_All_checks["All checks (13 jobs)"]
      direction TB
      wf_0_All_checks(["Trigger: All checks"]):::atlasWorkflow
      job_0_type_check["type-check"]:::atlasJob
      job_0_lint["lint"]:::atlasJob
      job_0_unit_test["unit-test"]:::atlasJob
      wf_0_All_checks --> job_0_type_check
      wf_0_All_checks --> job_0_lint
      wf_0_All_checks --> job_0_unit_test
    end
    pipeline_root --> wf_0_All_checks
    subgraph sg_wf_40_PR_Update["PR Update (20 jobs)"]
      direction TB
      wf_40_PR_Update(["Trigger: PR Update"]):::atlasWorkflow
      job_40_trust_check["trust-check"]:::atlasJob
      job_40_prepare["prepare"]:::atlasJob
      job_40_type_check["type-check"]:::atlasJob
      wf_40_PR_Update --> job_40_trust_check
      job_40_trust_check --> job_40_prepare
      job_40_prepare --> job_40_type_check
    end
    pipeline_root --> wf_40_PR_Update
  end
  subgraph sg_grp_2_Automation___Other["Automation & Other (9 workflows · 10 jobs)"]
    direction TB
    subgraph sg_wf_2_API_v2_Unit["API v2 Unit (1 jobs)"]
      direction TB
      wf_2_API_v2_Unit(["Trigger: API v2 Unit"]):::atlasWorkflow
      job_2_test["test"]:::atlasJob
      wf_2_API_v2_Unit --> job_2_test
    end
    pipeline_root --> wf_2_API_v2_Unit
    subgraph sg_wf_43_Re_draft["Re-draft (2 jobs)"]
      direction TB
      wf_43_Re_draft(["Trigger: Re-draft"]):::atlasWorkflow
      job_43_download_context["download-context"]:::atlasJob
      job_43_re_draft["re-draft"]:::atlasJob
      wf_43_Re_draft --> job_43_download_context
      job_43_download_context --> job_43_re_draft
    end
    pipeline_root --> wf_43_Re_draft
  end
  subgraph sg_grp_3_Release___Deploy["Release & Deploy (6 workflows · 8 jobs)"]
    direction TB
    subgraph sg_wf_5_Create_PR_containing_updated_CHANGELOG_md_and_release_packages_to_NPM_once_PR_is_merged["Create PR containing updated CHANGELOG.md and release packages to NPM once PR is merged (1 jobs)"]
      direction TB
      wf_5_Create_PR_containing_updated_CHANGELOG_md_and_release_packages_to_NPM_once_PR_is_merged(["Trigger: Create PR containing updated CHANGELOG.md and release packages to NPM once PR is merged"]):::atlasWorkflow
      job_5_release["release"]:::atlasJob
      wf_5_Create_PR_containing_updated_CHANGELOG_md_and_release_packages_to_NPM_once_PR_is_merged --> job_5_release
    end
    pipeline_root --> wf_5_Create_PR_containing_updated_CHANGELOG_md_and_release_packages_to_NPM_once_PR_is_merged
    subgraph sg_wf_44_Release_Docker["Release Docker (3 jobs)"]
      direction TB
      wf_44_Release_Docker(["Trigger: Release Docker"]):::atlasWorkflow
      job_44_prepare["prepare"]:::atlasJob
      job_44_release_amd64["release-amd64"]:::atlasJob
      job_44_release_arm["release-arm"]:::atlasJob
      wf_44_Release_Docker --> job_44_prepare
      job_44_prepare --> job_44_release_amd64
      job_44_prepare --> job_44_release_arm
    end
    pipeline_root --> wf_44_Release_Docker
  end
  subgraph sg_grp_4_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_18_Cron___mark_stale_for_inactive_issues["Cron - mark stale for inactive issues (1 jobs)"]
      direction TB
      wf_18_Cron___mark_stale_for_inactive_issues(["Trigger: Cron - mark stale for inactive issues"]):::atlasWorkflow
      job_18_stale["stale"]:::atlasJob
      wf_18_Cron___mark_stale_for_inactive_issues --> job_18_stale
    end
    pipeline_root --> wf_18_Cron___mark_stale_for_inactive_issues
    wf_46_Security_Audit["Security Audit (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_46_Security_Audit
  end
  wf_more["+40 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
