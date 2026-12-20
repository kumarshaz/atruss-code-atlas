---
title: Architecture — TryGhost/Ghost
description: Arc42 and Pipeline report for TryGhost/Ghost
---

# Repository Architecture Analysis: TryGhost/Ghost

## Metadata
- **SHA**: `7fd13bcbced2e074e4b3ea1598f19a09174c0875`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.13
- **avg_cyclomatic_complexity**: 3.93
- **component_count**: 2168
- **dead_code_count**: 18
- **dead_code_symbols**: 18 entry(ies)
- **duplication_pct**: 88.99
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 8135
- **fitness_passed**: False
- **fitness_violation_count**: 85
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 1403656
- **max_cognitive_complexity**: 361
- **max_cyclomatic_complexity**: 127
- **sloc**: 1154603
- **test_file_count**: 3302

# Architecture: TryGhost/Ghost

## Context
- **Repository**: `TryGhost/Ghost`
- **SHA**: `7fd13bcbced2e074e4b3ea1598f19a09174c0875`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — TryGhost/Ghost
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["TryGhost/Ghost (2168 components)"]):::atlasRoot
    subgraph sg_dir_0_clients["clients (1197)"]
      direction TB
      dir_0_clients["clients (1197)"]:::atlasCategory
      sub_0_0_shade["shade (590)"]:::atlasWorkflow
      dir_0_clients --> sub_0_0_shade
      sub_0_1_admin["admin (467)"]:::atlasWorkflow
      dir_0_clients --> sub_0_1_admin
      sub_0_2_portal["portal (41)"]:::atlasWorkflow
      dir_0_clients --> sub_0_2_portal
      sub_0_more["+7 more submodules (99)"]:::atlasMore
      dir_0_clients --> sub_0_more
    end
    repo_root --> dir_0_clients
    subgraph sg_dir_1_ghost["ghost (486)"]
      direction TB
      dir_1_ghost["ghost (486)"]:::atlasCategory
      sub_1_0_core["core (453)"]:::atlasWorkflow
      dir_1_ghost --> sub_1_0_core
      sub_1_1_test["test (32)"]:::atlasWorkflow
      dir_1_ghost --> sub_1_1_test
      sub_1_2__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_ghost --> sub_1_2__module_root_
    end
    repo_root --> dir_1_ghost
    subgraph sg_dir_2_koenig["koenig (408)"]
      direction TB
      dir_2_koenig["koenig (408)"]:::atlasCategory
      sub_2_0_koenig_lexical["koenig-lexical (392)"]:::atlasWorkflow
      dir_2_koenig --> sub_2_0_koenig_lexical
      sub_2_1_kg_unsplash_selector["kg-unsplash-selector (5)"]:::atlasWorkflow
      dir_2_koenig --> sub_2_1_kg_unsplash_selector
      sub_2_2_kg_card_factory["kg-card-factory (1)"]:::atlasWorkflow
      dir_2_koenig --> sub_2_2_kg_card_factory
      sub_2_more["+10 more submodules (10)"]:::atlasMore
      dir_2_koenig --> sub_2_more
    end
    repo_root --> dir_2_koenig
    subgraph sg_dir_3_e2e["e2e (33)"]
      direction TB
      dir_3_e2e["e2e (33)"]:::atlasCategory
      sub_3_0_helpers["helpers (32)"]:::atlasWorkflow
      dir_3_e2e --> sub_3_0_helpers
      sub_3_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_3_e2e --> sub_3_1__module_root_
    end
    repo_root --> dir_3_e2e
    subgraph sg_dir_4_packages["packages (26)"]
      direction TB
      dir_4_packages["packages (26)"]:::atlasCategory
      sub_4_0_adapters["adapters (11)"]:::atlasWorkflow
      dir_4_packages --> sub_4_0_adapters
      sub_4_1_limit_service["limit-service (2)"]:::atlasWorkflow
      dir_4_packages --> sub_4_1_limit_service
      sub_4_2__template["_template (1)"]:::atlasWorkflow
      dir_4_packages --> sub_4_2__template
      sub_4_more["+12 more submodules (12)"]:::atlasMore
      dir_4_packages --> sub_4_more
    end
    repo_root --> dir_4_packages
    dir_other_modules["+6 more modules (18)"]:::atlasMore
    repo_root --> dir_other_modules
    sub_0_0_shade -.->|"1881 deps"| sub_0_1_admin
    sub_0_1_admin -.->|"561 deps"| sub_1_0_core
    sub_1_0_core -.->|"322 deps"| sub_0_1_admin
    sub_0_0_shade -.->|"292 deps"| sub_0_2_portal
    sub_0_0_shade -.->|"194 deps"| sub_0_more
    sub_1_1_test -.->|"172 deps"| sub_1_0_core
    sub_1_0_core -.->|"157 deps"| sub_0_0_shade
    sub_0_0_shade -.->|"144 deps"| sub_2_0_koenig_lexical
    sub_0_2_portal -.->|"78 deps"| sub_0_1_admin
    sub_1_0_core -.->|"77 deps"| sub_0_more
    sub_0_more -.->|"70 deps"| sub_0_1_admin
    sub_0_2_portal -.->|"59 deps"| sub_0_more
```

## Component Details

Showing top 60 representative components out of 2168 across 11 module group(s):

- **Module `clients`** (1197 components — UI_COMPONENT: 1187, MODULE: 10)
- **Module `ghost`** (486 components — API_ROUTE: 347, SERVICE: 100, DATA_ACCESS_LAYER: 32)
- **Module `koenig`** (408 components — UI_COMPONENT: 393, MODULE: 13, SERVICE: 2)
- **Module `e2e`** (33 components — API_ROUTE: 26, SERVICE: 6, MODULE: 1)
- **Module `packages`** (26 components — MODULE: 22, SERVICE: 4)
- **Module `tools`** (10 components — MODULE: 9, SERVICE: 1)
- **Module `contracts`** (3 components — MODULE: 3)
- **Module `framework`** (2 components — MODULE: 2)
- **Module `(root)`** (1 components — MODULE: 1)
- **Module `.github`** (1 components — MODULE: 1)
- **Module `docker`** (1 components — module: 1)

- **AppDetails** (`clients/admin/src/apps/app-details.tsx`): UI_COMPONENT (deps: AccessChanges, AccessIndicator, AccessLines, AppAuthor, AppBanner, AppIcon (+288 more))
- **AppsListing** (`clients/admin/src/apps/apps.tsx`): UI_COMPONENT (deps: AppsGate, DELETE_:id, DELETE_:id_dislike, DELETE_:id_like, DELETE_db, DELETE_emails_analytics (+275 more))
- **InMemoryClickEventRepository** (`ghost/test/unit/server/services/recommendations/service/recommendation-service.test.ts`): DATA_ACCESS_LAYER (deps: ActivityPubService, AppInstallationsService, AudienceFeedbackService, AutomationsService, BatchSendingService, BrowserService (+82 more))
- **InMemoryRecommendationRepository** (`ghost/test/unit/server/services/recommendations/service/in-memory-recommendation-repository.ts`): DATA_ACCESS_LAYER (deps: ActivityPubService, AppInstallationsService, AudienceFeedbackService, AutomationsService, BatchSendingService, BrowserService (+81 more))
- **CheckoutService** (`ghost/core/server/services/stripe-checkout-config/checkout-service.ts`): SERVICE (deps: ActivityPubService, AppInstallationsService, AudienceFeedbackService, AutomationsService, BatchSendingService, BrowserService (+79 more))
- **API_endpoints_index** (`ghost/core/server/api/endpoints/index.js`): API_ROUTE (deps: AUTOMATIONS_MASK_ATTRIBUTE, ArchivedListField, AutomationEnrollmentsResponseSchema, AutomationPerformanceStatsSchema, AutomationReferencesResponseSchema, AutomationRunSchema (+41 more))
- **EMAIL_EDITOR_CARD_CONFIG** (`koenig/koenig-lexical/src/components/EmailEditor.tsx`): UI_COMPONENT (deps: BASIC_TRANSFORMERS, BookmarkPlugin, ButtonPlugin, CODE_BLOCK, CUSTOM_TEXT_FORMAT_TRANSFORMERS, CallToActionPlugin (+31 more))
- **RouterController** (`ghost/core/server/services/members/members-api/controllers/router-controller.js`): API_ROUTE (deps: AppInstallationsRepository, BookshelfClickEventRepository, BookshelfMentionRepository, BookshelfMilestoneRepository, BookshelfPostsRepository, BookshelfRecommendationRepository (+29 more))
- **Default** (`clients/shade/src/components/ui/dialog.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, ApproveChangesDialog, AskAdminDialog, BackButtonStyles, CreateCustomFieldPopover, DeleteSegmentDialog (+25 more))
- **NestedOverlayEscape** (`clients/shade/src/components/ui/dialog.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, ApproveChangesDialog, AskAdminDialog, BackButtonStyles, CreateCustomFieldPopover, DeleteSegmentDialog (+25 more))
- **PlacementExample** (`clients/shade/src/components/ui/dialog.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, ApproveChangesDialog, AskAdminDialog, BackButtonStyles, CreateCustomFieldPopover, DeleteSegmentDialog (+25 more))
- **ScrollingOverlay** (`clients/shade/src/components/ui/dialog.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, ApproveChangesDialog, AskAdminDialog, BackButtonStyles, CreateCustomFieldPopover, DeleteSegmentDialog (+25 more))
- **EditorScreen** (`clients/admin/src/editor/editor-screen.tsx`): UI_COMPONENT (deps: CATCH_UP_MS, EditorHeaderActions, EditorLoading, EditorSessionCreatedProvider, EditorSessionKeyProvider, EditorStatus (+24 more))
- **AllDefaultPlugins** (`koenig/koenig-lexical/src/plugins/AllDefaultPlugins.tsx`): UI_COMPONENT (deps: AudioPlugin, BookmarkPlugin, ButtonPlugin, CallToActionPlugin, CalloutPlugin, CardMenuPlugin (+22 more))
- **CompleteExample** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **FieldsetExample** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **HorizontalOrientation** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **InputField** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **LegendVariants** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **MultipleErrors** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **NestedFieldGroups** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **ResponsiveLayout** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **SelectField** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **SeparatorWithContent** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **TextareaField** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **TitleDescriptionSpacing** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **VerticalOrientation** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **WithFieldContent** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **WithValidationError** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+22 more))
- **API_output_index** (`ghost/core/server/api/endpoints/utils/serializers/output/index.js`): API_ROUTE (deps: AUTOMATIONS_MASK_ATTRIBUTE, ArchivedListField, CollectRow, DEV_BASE, Destination, FacebookCardPreview (+20 more))
- **Default** (`clients/shade/src/components/primitives/text.stories.tsx`): UI_COMPONENT (deps: ActivityPubHostLayoutProvider, AnalyticsContext, AppContext, AppContextProvider, ConfirmationContext, CustomFieldFormContext (+19 more))
- **Default** (`clients/shade/src/components/ui/list.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, AnalyticsDataList, AnalyticsDataListBar, AnalyticsDataListItemContent, AnalyticsDataListItemValue, AnalyticsDataListRow (+19 more))
- **HeadingTone** (`clients/shade/src/components/primitives/text.stories.tsx`): UI_COMPONENT (deps: ActivityPubHostLayoutProvider, AnalyticsContext, AppContext, AppContextProvider, ConfirmationContext, CustomFieldFormContext (+19 more))
- **SecondaryAndTruncated** (`clients/shade/src/components/primitives/text.stories.tsx`): UI_COMPONENT (deps: ActivityPubHostLayoutProvider, AnalyticsContext, AppContext, AppContextProvider, ConfirmationContext, CustomFieldFormContext (+19 more))
- **HeaderCard** (`koenig/koenig-lexical/src/components/ui/cards/HeaderCard/v2/HeaderCard.tsx`): UI_COMPONENT (deps: Button, ButtonGroupSetting, CardSettingsPanel, ColorOptionSetting, ColorPickerSetting, CommentsAnalyticsService (+18 more))
- **SignupCard** (`koenig/koenig-lexical/src/components/ui/cards/SignupCard.tsx`): UI_COMPONENT (deps: ButtonGroupSetting, CardSettingsPanel, ColorOptionSetting, ColorPickerSetting, CommentsAnalyticsService, DropdownSetting (+17 more))
- **API_input_index** (`ghost/core/server/api/endpoints/utils/serializers/input/index.js`): API_ROUTE (deps: ArchivedListField, AutomationEnrollmentsResponseSchema, AutomationPerformanceStatsSchema, AutomationReferencesResponseSchema, AutomationRunSchema, AutomationRunsResponseSchema (+16 more))
- **API_mappers_index** (`ghost/core/server/api/endpoints/utils/serializers/output/mappers/index.js`): API_ROUTE (deps: ArchivedListField, CollectRow, Destination, EditorHeaderActions, IMPLEMENTED_POST_ACTIONS, ListField (+14 more))
- **Default** (`clients/shade/src/components/ui/card.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, AutomationCard, AutomationCardHeader, BackButtonStyles, DislikeButton, EditSegmentButton (+14 more))
- **MembersLoading** (`clients/admin/src/members/members.tsx`): UI_COMPONENT (deps: BulkMemberItems, ClearFiltersButton, ExportMembersItem, ImportMembersDialog, ImportMembersItem, MEMBER_VIEW_NAME_MAX_LENGTH (+14 more))
- **Ruled** (`clients/shade/src/components/ui/card.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, AutomationCard, AutomationCardHeader, BackButtonStyles, DislikeButton, EditSegmentButton (+14 more))
- **Toolbar** (`clients/admin-toolbar/src/components.ts`): UI_COMPONENT (deps: AUTOMATIONS_MASK_ATTRIBUTE, CircleAnimatedIcon, ClearIcon, CompletedGlyph, DEV_BASE, EditorHeaderActions (+14 more))
- **VideoCard** (`koenig/koenig-lexical/src/components/ui/cards/VideoCard.tsx`): UI_COMPONENT (deps: ButtonGroupSetting, CardCaptionEditor, CardSettingsPanel, CardText, ColorOptionSetting, ColorPickerSetting (+14 more))
- **ButtonAsChild** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+13 more))
- **Default** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+13 more))
- **EditableCards** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **External** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+13 more))
- **Gallery** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **Image** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **InFieldDescription** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+13 more))
- **InlineInMutedText** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+13 more))
- **NonEditableCards** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **PopupModal** (`clients/sodo-search/src/components/popup-modal.tsx`): UI_COMPONENT (deps: AdminFrame, AppContext, AppContextProvider, BillingFrame, CircleAnimatedIcon, ClearIcon (+13 more))
- **Search** (`clients/sodo-search/src/components/popup-modal.tsx`): UI_COMPONENT (deps: AdminFrame, AppContext, AppContextProvider, BillingFrame, CircleAnimatedIcon, ClearIcon (+13 more))
- **Text** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **ToggleNodeComponent** (`koenig/koenig-lexical/src/nodes/ToggleNodeComponent.tsx`): UI_COMPONENT (deps: ActionToolbar, CardSettingsPanel, DELETE_CARD_COMMAND, DESELECT_CARD_COMMAND, EDIT_CARD_COMMAND, HIDE_CARD_VISIBILITY_SETTINGS_COMMAND (+13 more))
- **API_input_index** (`ghost/core/server/api/endpoints/utils/validators/input/index.js`): API_ROUTE (deps: ArchivedListField, CollectRow, Destination, ListField, MembersLoading, MultiPicker (+12 more))
- **Checked** (`clients/shade/src/components/ui/switch.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, ArchivedVisibilityField, BackButtonStyles, CustomFieldForm, DislikeButton, EditSegmentButton (+12 more))
- **Controlled** (`clients/shade/src/components/ui/switch.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, ArchivedVisibilityField, BackButtonStyles, CustomFieldForm, DislikeButton, EditSegmentButton (+12 more))
- **Default** (`clients/shade/src/components/ui/switch.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, ArchivedVisibilityField, BackButtonStyles, CustomFieldForm, DislikeButton, EditSegmentButton (+12 more))

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (29.71/100)
- **Technical Debt Score**: 70.29
- **Estimated Remediation Effort**: 1836.37h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 26.28 | 0.20 | avg_cc=3.93, max_cc=127, duplication=88.99%, dead_code=18 |
| Dependency Health | `A` | 93.02 | 0.15 | dependencies=1433, outdated=0, vulnerable=200, has_lockfile=True |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=4.13, max_cognitive=361, fitness_violations=85, oversized_files=25 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=27, operational_antipatterns=81, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=1456, secrets=0, pipeline_security_findings=19 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> BookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> DonationBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> GiftBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> GiftDeliveryBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> OfferBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> AppInstallationsRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> BookshelfClickEventRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> BookshelfMentionRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> BookshelfMilestoneRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> BookshelfPostsRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> BookshelfRecommendationRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> BookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> BookshelfSubscribeEventRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> DonationBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> EventRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> FeedbackRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> GiftBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> GiftDeliveryBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> InMemoryMentionRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> InMemoryMilestoneRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> InMemoryRecommendationRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> InMemoryRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> InMemoryTierRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> LinkClickRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> LinkRedirectRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> MachinePaymentEventRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> MemberRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> OfferBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> PendingCheckoutRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> PostLinkRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> ProductRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RouterController -> TierRepository)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ALLOWED_IMAGE_PROPS -> GalleryNodeComponent -> ALLOWED_IMAGE_PROPS)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> ActivityPubService)
- ... (+45 more fitness violations)

### Workspace Packages
- **@tryghost/activitypub** (`clients/activitypub`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint-react, @tryghost/admin-x-framework, @tryghost/shade`
- **@tryghost/admin** (`clients/admin`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-eslint-react, @internal/cfg-test-workers, @tryghost/activitypub, @tryghost/admin-x-framework, @tryghost/app-contracts, @tryghost/app-sdk, @tryghost/checkout, @tryghost/i18n, @tryghost/kg-clean-basic-html, @tryghost/kg-converters, @tryghost/kg-unsplash-selector, @tryghost/koenig-lexical, @tryghost/metafield-types, @tryghost/nql-string, @tryghost/shade, @tryghost/test-data`
- **@tryghost/admin-toolbar** (`clients/admin-toolbar`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint-react, @internal/cfg-vite-public-app`
- **@tryghost/admin-x-framework** (`clients/admin-x-framework`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint-react, @tryghost/adapter-base-upgrade, @tryghost/app-contracts, @tryghost/checkout, @tryghost/limit-service, @tryghost/metafield-csv, @tryghost/metafield-types, @tryghost/nql-string, @tryghost/shade`
- **@tryghost/announcement-bar** (`clients/announcement-bar`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint-react, @internal/cfg-vite-public-app`
- **@tryghost/comments-ui** (`clients/comments-ui`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint-react, @internal/cfg-typescript, @internal/cfg-vite-public-app, @tryghost/i18n`
- **@tryghost/portal** (`clients/portal`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint-react, @internal/cfg-vite-public-app, @tryghost/checkout, @tryghost/i18n, @tryghost/metafield-types`
- **@tryghost/shade** (`clients/shade`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint-react`
- **@tryghost/signup-form** (`clients/signup-form`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint-react, @internal/cfg-typescript, @internal/cfg-vite-public-app, @tryghost/i18n`
- **@tryghost/sodo-search** (`clients/sodo-search`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint-react, @internal/cfg-vite-public-app, @tryghost/i18n`
- **@tryghost/app-contracts** (`contracts/app-contracts`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/metafield-types** (`contracts/metafield-types`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/e2e** (`e2e`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-test-workers, @tryghost/adapter-base-upgrade, @tryghost/app-sdk, @tryghost/checkout, @tryghost/metafield-types, @tryghost/test-data`
- **@tryghost/foundation** (`framework/foundation`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/support** (`framework/support`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **ghost** (`ghost`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-test-workers, @tryghost/adapter-base-cache, @tryghost/adapter-base-jobs, @tryghost/adapter-base-redirects, @tryghost/adapter-base-route-settings, @tryghost/adapter-base-scheduling, @tryghost/adapter-base-sso, @tryghost/adapter-base-upgrade, @tryghost/admin-api-schema, @tryghost/api-framework, @tryghost/app-contracts, @tryghost/checkout, @tryghost/domain-events, @tryghost/foundation, @tryghost/i18n, @tryghost/image-transform, @tryghost/kg-card-factory, @tryghost/kg-converters, @tryghost/kg-default-cards, @tryghost/kg-default-nodes, @tryghost/kg-html-to-lexical, @tryghost/kg-lexical-html-renderer, @tryghost/kg-markdown-html-renderer, @tryghost/limit-service, @tryghost/metafield-csv, @tryghost/metafield-types, @tryghost/mw-error-handler, @tryghost/nql-string, @tryghost/parse-email-address, @tryghost/support, ghost-storage-base`
- **@tryghost/kg-card-factory** (`koenig/kg-card-factory`, react_ts_js, pnpm)
- **@tryghost/kg-clean-basic-html** (`koenig/kg-clean-basic-html`, react_ts_js, pnpm)
- **@tryghost/kg-converters** (`koenig/kg-converters`, react_ts_js, pnpm)
- **@tryghost/kg-default-cards** (`koenig/kg-default-cards`, react_ts_js, pnpm) -> internal deps: `@tryghost/kg-markdown-html-renderer, @tryghost/kg-utils`
- **@tryghost/kg-default-nodes** (`koenig/kg-default-nodes`, react_ts_js, pnpm) -> internal deps: `@tryghost/kg-clean-basic-html, @tryghost/kg-markdown-html-renderer`
- **@tryghost/kg-default-transforms** (`koenig/kg-default-transforms`, react_ts_js, pnpm) -> internal deps: `@tryghost/kg-default-nodes`
- **@tryghost/kg-html-to-lexical** (`koenig/kg-html-to-lexical`, react_ts_js, pnpm) -> internal deps: `@tryghost/kg-default-nodes, @tryghost/kg-default-transforms`
- **@tryghost/kg-lexical-html-renderer** (`koenig/kg-lexical-html-renderer`, react_ts_js, pnpm) -> internal deps: `@tryghost/kg-default-nodes, @tryghost/kg-default-transforms, @tryghost/kg-utils`
- **@tryghost/kg-markdown-html-renderer** (`koenig/kg-markdown-html-renderer`, react_ts_js, pnpm) -> internal deps: `@tryghost/kg-utils`
- **@tryghost/kg-simplemde** (`koenig/kg-simplemde`, react_ts_js, pnpm)
- **@tryghost/kg-unsplash-selector** (`koenig/kg-unsplash-selector`, react_ts_js, pnpm)
- **@tryghost/kg-utils** (`koenig/kg-utils`, react_ts_js, pnpm)
- **@tryghost/koenig-lexical** (`koenig/koenig-lexical`, react_ts_js, pnpm) -> internal deps: `@tryghost/kg-clean-basic-html, @tryghost/kg-default-nodes, @tryghost/kg-default-transforms, @tryghost/kg-markdown-html-renderer, @tryghost/kg-simplemde, @tryghost/kg-unsplash-selector`
- **@tryghost/adapter-base-cache** (`packages/adapters/cache-base`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/adapter-base-jobs** (`packages/adapters/jobs-base`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/adapter-base-redirects** (`packages/adapters/redirects-base`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/adapter-base-route-settings** (`packages/adapters/route-settings-base`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/adapter-base-scheduling** (`packages/adapters/scheduling-base`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/adapter-base-sso** (`packages/adapters/sso-base`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **ghost-storage-base** (`packages/adapters/storage-base`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/adapter-base-upgrade** (`packages/adapters/upgrade-base`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/admin-api-schema** (`packages/admin-api-schema`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/api-framework** (`packages/api-framework`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`
- **@tryghost/app-sdk** (`packages/app-sdk`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest, @tryghost/app-contracts`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1433 | **Vulnerabilities**: 1456 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2234-fmw7-43wr`** `hono` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-268h-hp4c-crq3`** `nodemailer` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-268h-hp4c-crq3`** `nodemailer` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26pp-8wgv-hjvm`** `hono` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-29mw-wpgm-hmr9`** `lodash` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2gcr-mfcq-wcc3`** `hono` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2gqq-gqf2-x968`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2j2x-hqr9-3h42`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2jfj-6hjv-fm6j`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2mjp-6q6p-2qxm`** `undici` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pr6-76vf-7546`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pr6-76vf-7546`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pr6-76vf-7546`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2pr6-76vf-7546`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2rq8-3rm6-2w8f`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2rq8-3rm6-2w8f`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2rq8-3rm6-2w8f`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2vg6-77g8-24mp`** `better-auth` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2w69-qvjg-hvjx`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2w69-qvjg-hvjx`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2w69-qvjg-hvjx`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2x7j-588g-ccc2`** `nodemailer` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2x7j-588g-ccc2`** `nodemailer` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-337j-9hxr-rhxg`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-337j-9hxr-rhxg`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-337j-9hxr-rhxg`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-34rq-ghfm-r98r`** `html-minifier-next` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@anthropic-ai/sdk` `1.22.0` (npm, `.github/scripts/i18n-review/package-lock.json`)
- `@anthropic-ai/sdk` `1.22.0` (npm, `.github/scripts/i18n-review/package.json`)
- `@aws-sdk/client-s3` `3.1192.0` (npm, `ghost/package.json`)
- `@better-auth/core` `*` (npm, `ghost/package.json`)
- `@better-auth/oauth-provider` `*` (npm, `ghost/package.json`)
- `@better-auth/test-utils` `*` (npm, `ghost/package.json`)
- `@breejs/later` `*` (npm, `ghost/package.json`)
- `@codemirror/autocomplete` `*` (npm, `koenig/koenig-lexical/package.json`)
- `@codemirror/commands` `*` (npm, `koenig/koenig-lexical/package.json`)
- `@codemirror/lang-css` `*` (npm, `clients/admin/package.json`)
- `@codemirror/lang-css` `*` (npm, `koenig/koenig-lexical/package.json`)
- `@codemirror/lang-html` `*` (npm, `clients/admin/package.json`)
- `@codemirror/lang-html` `*` (npm, `koenig/koenig-lexical/package.json`)
- `@codemirror/lang-javascript` `*` (npm, `clients/admin/package.json`)
- `@codemirror/lang-javascript` `*` (npm, `koenig/koenig-lexical/package.json`)
- `@codemirror/lang-json` `*` (npm, `clients/admin/package.json`)
- `@codemirror/lang-markdown` `*` (npm, `clients/admin/package.json`)
- `@codemirror/lang-yaml` `*` (npm, `clients/admin/package.json`)
- `@codemirror/language` `*` (npm, `koenig/koenig-lexical/package.json`)
- `@codemirror/search` `*` (npm, `clients/admin/package.json`)
- `@codemirror/state` `*` (npm, `clients/admin/package.json`)
- `@codemirror/state` `*` (npm, `clients/shade/package.json`)
- `@codemirror/theme-one-dark` `*` (npm, `clients/admin/package.json`)
- `@codemirror/view` `*` (npm, `koenig/koenig-lexical/package.json`)
- `@dnd-kit/core` `*` (npm, `clients/admin/package.json`)
- `@dnd-kit/core` `*` (npm, `clients/shade/package.json`)
- `@dnd-kit/sortable` `*` (npm, `clients/admin/package.json`)
- `@dnd-kit/sortable` `*` (npm, `clients/shade/package.json`)
- `@dnd-kit/utilities` `*` (npm, `clients/admin/package.json`)
- `@dnd-kit/utilities` `*` (npm, `clients/shade/package.json`)
- ... (+1403 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod__github_scripts_i18n_review[".github/scripts/i18n-review"]:::atlasCategory
        mod_ade2cb8c_c78b_42a7_b765_acaacbfd6e1d["ade2cb8c-c78b-42a7-b765-acaacbfd6e1d"]:::atlasCategory
        mod_clients_admin["clients/admin"]:::atlasCategory
        mod_clients_admin_toolbar["clients/admin-toolbar"]:::atlasCategory
        mod_clients_admin_toolbar_test["clients/admin-toolbar/test"]:::atlasCategory
        mod_clients_announcement_bar["clients/announcement-bar"]:::atlasCategory
        mod_clients_announcement_bar_test["clients/announcement-bar/test"]:::atlasCategory
        mod_clients_comments_ui["clients/comments-ui"]:::atlasCategory
        mod_clients_portal["clients/portal"]:::atlasCategory
        mod_clients_shade["clients/shade"]:::atlasCategory
        mod_clients_signup_form["clients/signup-form"]:::atlasCategory
        mod_clients_sodo_search["clients/sodo-search"]:::atlasCategory
        mod_clients_sodo_search_test["clients/sodo-search/test"]:::atlasCategory
        mod_contracts__template_test["contracts/_template/test"]:::atlasCategory
        mod_contracts_app_contracts_test["contracts/app-contracts/test"]:::atlasCategory
        mod_contracts_metafield_types_test["contracts/metafield-types/test"]:::atlasCategory
        mod_docker_dev_gateway["docker/dev-gateway"]:::atlasCategory
        mod_docker_dev_url_testing["docker/dev-url-testing"]:::atlasCategory
        mod_docker_fake_mailgun["docker/fake-mailgun"]:::atlasCategory
        mod_docker_fake_upgrades["docker/fake-upgrades"]:::atlasCategory
        mod_docker_ghost_dev["docker/ghost-dev"]:::atlasCategory
        mod_docker_tb_cli["docker/tb-cli"]:::atlasCategory
        mod_e2e["e2e"]:::atlasCategory
        mod_framework_foundation_test["framework/foundation/test"]:::atlasCategory
        mod_framework_support_test["framework/support/test"]:::atlasCategory
        mod_ghost["ghost"]:::atlasCategory
        mod_ghost_scripts["ghost/scripts"]:::atlasCategory
        mod_ghost_test["ghost/test"]:::atlasCategory
        mod_ghost_test_utils_fixtures_themes_casper["ghost/test/utils/fixtures/themes/casper"]:::atlasCategory
        mod_ghost_test_utils_fixtures_themes_source["ghost/test/utils/fixtures/themes/source"]:::atlasCategory
        mod_packages__template_test["packages/_template/test"]:::atlasCategory
        mod_packages_adapters_cache_base_test["packages/adapters/cache-base/test"]:::atlasCategory
        mod_packages_adapters_jobs_base_test["packages/adapters/jobs-base/test"]:::atlasCategory
        mod_packages_adapters_redirects_base_test["packages/adapters/redirects-base/test"]:::atlasCategory
        mod_packages_adapters_route_settings_base_test["packages/adapters/route-settings-base/test"]:::atlasCategory
        mod_packages_adapters_scheduling_base_test["packages/adapters/scheduling-base/test"]:::atlasCategory
        mod_packages_adapters_sso_base_test["packages/adapters/sso-base/test"]:::atlasCategory
        mod_packages_adapters_storage_base_test["packages/adapters/storage-base/test"]:::atlasCategory
        mod_packages_adapters_upgrade_base["packages/adapters/upgrade-base"]:::atlasCategory
        mod_packages_adapters_upgrade_base_test["packages/adapters/upgrade-base/test"]:::atlasCategory
        mod_packages_admin_api_schema_test["packages/admin-api-schema/test"]:::atlasCategory
        mod_packages_api_framework_test["packages/api-framework/test"]:::atlasCategory
        mod_packages_app_sdk_test["packages/app-sdk/test"]:::atlasCategory
        mod_packages_checkout_test["packages/checkout/test"]:::atlasCategory
        mod_packages_domain_events_test["packages/domain-events/test"]:::atlasCategory
        mod_packages_i18n_test["packages/i18n/test"]:::atlasCategory
        mod_packages_image_transform_test["packages/image-transform/test"]:::atlasCategory
        mod_packages_limit_service_test["packages/limit-service/test"]:::atlasCategory
        mod_packages_metafield_csv_test["packages/metafield-csv/test"]:::atlasCategory
        mod_packages_nql_string_test["packages/nql-string/test"]:::atlasCategory
        mod_packages_parse_email_address_test["packages/parse-email-address/test"]:::atlasCategory
        mod_tools_scripts["tools/scripts"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile_production["Dockerfile.production"]:::atlasWorkflow
        art_docker_dev_gateway_Dockerfile["docker/dev-gateway/Dockerfile"]:::atlasWorkflow
        art_docker_fake_mailgun_Dockerfile["docker/fake-mailgun/Dockerfile"]:::atlasWorkflow
        art_docker_fake_upgrades_Dockerfile["docker/fake-upgrades/Dockerfile"]:::atlasWorkflow
        art_docker_ghost_dev_Dockerfile["docker/ghost-dev/Dockerfile"]:::atlasWorkflow
        art_docker_tb_cli_Dockerfile["docker/tb-cli/Dockerfile"]:::atlasWorkflow
        art_e2e_Dockerfile_runner["e2e/Dockerfile.runner"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_ci_yml_create_github_release["ci.yml#create_github_release"]:::atlasJob
        job_ci_yml_job_acceptance_tests["ci.yml#job_acceptance-tests"]:::atlasJob
        job_ci_yml_job_app_version_bump_check["ci.yml#job_app_version_bump_check"]:::atlasJob
        job_ci_yml_job_apps_acceptance_tests["ci.yml#job_apps_acceptance-tests"]:::atlasJob
        job_ci_yml_job_better_auth_tests["ci.yml#job_better-auth-tests"]:::atlasJob
        job_ci_yml_job_build_admin["ci.yml#job_build_admin"]:::atlasJob
        job_ci_yml_job_build_e2e_public_apps["ci.yml#job_build_e2e_public_apps"]:::atlasJob
        job_ci_yml_job_docker["ci.yml#job_docker"]:::atlasJob
        job_ci_yml_job_ghost_cli["ci.yml#job_ghost-cli"]:::atlasJob
        job_ci_yml_job_i18n["ci.yml#job_i18n"]:::atlasJob
        job_ci_yml_job_legacy_tests["ci.yml#job_legacy-tests"]:::atlasJob
        job_ci_yml_job_legacy_services["ci.yml#job_legacy_services"]:::atlasJob
        job_ci_yml_job_lint["ci.yml#job_lint"]:::atlasJob
        job_ci_yml_job_lint_contracts["ci.yml#job_lint_contracts"]:::atlasJob
        job_ci_yml_job_lint_docs["ci.yml#job_lint_docs"]:::atlasJob
        job_ci_yml_job_lint_packages["ci.yml#job_lint_packages"]:::atlasJob
        job_ci_yml_job_migration_integrity_check["ci.yml#job_migration_integrity_check"]:::atlasJob
        job_ci_yml_job_nx_cloud["ci.yml#job_nx_cloud"]:::atlasJob
        job_ci_yml_job_nx_cloud_acceptance["ci.yml#job_nx_cloud_acceptance"]:::atlasJob
        job_ci_yml_job_pack["ci.yml#job_pack"]:::atlasJob
        job_ci_yml_job_perf_tests["ci.yml#job_perf-tests"]:::atlasJob
        job_ci_yml_job_perf_tests_image["ci.yml#job_perf-tests-image"]:::atlasJob
        job_ci_yml_job_service_inventory["ci.yml#job_service_inventory"]:::atlasJob
        job_ci_yml_job_setup["ci.yml#job_setup"]:::atlasJob
        job_ci_yml_job_stripe_fixtures["ci.yml#job_stripe_fixtures"]:::atlasJob
        job_ci_yml_job_typecheck["ci.yml#job_typecheck"]:::atlasJob
        job_ci_yml_job_unit_tests["ci.yml#job_unit-tests"]:::atlasJob
        job_ci_yml_job_upload_sourcemaps["ci.yml#job_upload_sourcemaps"]:::atlasJob
        job_ci_yml_publish_continuous["ci.yml#publish_continuous"]:::atlasJob
        job_ci_yml_publish_ghost["ci.yml#publish_ghost"]:::atlasJob
        job_cleanup_ghcr_yml_cleanup["cleanup-ghcr.yml#cleanup"]:::atlasJob
        job_docker_nightly_yml_build["docker-nightly.yml#build"]:::atlasJob
        job_docker_nightly_yml_publish["docker-nightly.yml#publish"]:::atlasJob
        job_docker_nightly_yml_resolve["docker-nightly.yml#resolve"]:::atlasJob
        job_e2e_runner_image_yml_publish["e2e-runner-image.yml#publish"]:::atlasJob
        job_e2e_scheduled_yml_build["e2e-scheduled.yml#build"]:::atlasJob
        job_e2e_scheduled_yml_dispatch_seven["e2e-scheduled.yml#dispatch-seven"]:::atlasJob
        job_e2e_scheduled_yml_setup["e2e-scheduled.yml#setup"]:::atlasJob
        job_e2e_tests_yml_merge_reports["e2e-tests.yml#merge_reports"]:::atlasJob
        job_e2e_tests_yml_tests["e2e-tests.yml#tests"]:::atlasJob
        job_e2e_tests_yml_timings["e2e-tests.yml#timings"]:::atlasJob
        job_i18n_review_checks_yml_check["i18n-review-checks.yml#check"]:::atlasJob
        job_koenig_demo_yml_build["koenig-demo.yml#build"]:::atlasJob
        job_koenig_demo_yml_deploy["koenig-demo.yml#deploy"]:::atlasJob
        job_publish_packages_yml_publish["publish-packages.yml#publish"]:::atlasJob
        job_publish_tb_cli_yml_publish["publish-tb-cli.yml#publish"]:::atlasJob
        job_release_yml_release["release.yml#release"]:::atlasJob
        job_renovate_yml_renovate["renovate.yml#renovate"]:::atlasJob
        job_shade_docs_yml_build["shade-docs.yml#build"]:::atlasJob
        job_tinybird_yml_tests["tinybird.yml#tests"]:::atlasJob
        job_translation_review_yml_review["translation-review.yml#review"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_____github_ref_____refs_heads_main______nx_cloud_main__________["${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}"]:::atlasTarget
        env_dockerhub["dockerhub"]:::atlasTarget
        env_github_pages["github-pages"]:::atlasTarget
        env_npm_release["npm-release"]:::atlasTarget
    end
    job_ci_yml_job_acceptance_tests -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_apps_acceptance_tests -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_better_auth_tests -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_build_admin -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_build_e2e_public_apps -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_legacy_tests -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_lint -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_nx_cloud -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_nx_cloud_acceptance -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_perf_tests -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_setup -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_stripe_fixtures -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_typecheck -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_job_unit_tests -->|DEPLOYS_TO| env_____github_ref_____refs_heads_main______nx_cloud_main__________
    job_ci_yml_publish_continuous -->|DEPLOYS_TO| env_npm_release
    job_ci_yml_publish_ghost -->|DEPLOYS_TO| env_npm_release
    job_docker_nightly_yml_publish -->|DEPLOYS_TO| env_dockerhub
    job_koenig_demo_yml_build -->|DEPLOYS_TO| env_github_pages
    job_koenig_demo_yml_deploy -->|DEPLOYS_TO| env_github_pages
    job_publish_packages_yml_publish -->|DEPLOYS_TO| env_npm_release
    mod__github_scripts_i18n_review -->|BUILT_BY| job_i18n_review_checks_yml_check
    mod__github_scripts_i18n_review -->|BUILT_BY| job_translation_review_yml_review
    mod_ade2cb8c_c78b_42a7_b765_acaacbfd6e1d -->|BUILT_BY| job_ci_yml_job_docker
    mod_ade2cb8c_c78b_42a7_b765_acaacbfd6e1d -->|BUILT_BY| job_docker_nightly_yml_build
    mod_ade2cb8c_c78b_42a7_b765_acaacbfd6e1d -->|BUILT_BY| job_e2e_scheduled_yml_build
    mod_ade2cb8c_c78b_42a7_b765_acaacbfd6e1d -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_ade2cb8c_c78b_42a7_b765_acaacbfd6e1d -->|DEPLOYED_BY| job_e2e_runner_image_yml_publish
    mod_ade2cb8c_c78b_42a7_b765_acaacbfd6e1d -->|DEPLOYED_BY| job_publish_tb_cli_yml_publish
    mod_ade2cb8c_c78b_42a7_b765_acaacbfd6e1d -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_admin -->|BUILT_BY| job_ci_yml_job_upload_sourcemaps
    mod_clients_admin -->|DEPLOYED_BY| job_ci_yml_job_apps_acceptance_tests
    mod_clients_admin -->|DEPLOYED_BY| job_ci_yml_job_nx_cloud_acceptance
    mod_clients_admin -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_admin_toolbar -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_admin_toolbar_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_admin_toolbar_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_clients_admin_toolbar_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_clients_admin_toolbar_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_clients_announcement_bar -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_announcement_bar_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_announcement_bar_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_clients_announcement_bar_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_clients_announcement_bar_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_clients_comments_ui -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_portal -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_shade -->|BUILT_BY| job_shade_docs_yml_build
    mod_clients_signup_form -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_sodo_search -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_sodo_search_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_sodo_search_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_clients_sodo_search_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_clients_sodo_search_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_contracts__template_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_contracts__template_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_contracts__template_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_contracts__template_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_contracts_app_contracts_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_contracts_app_contracts_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_contracts_app_contracts_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_contracts_app_contracts_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_contracts_metafield_types_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_contracts_metafield_types_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_contracts_metafield_types_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_contracts_metafield_types_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_docker_dev_gateway -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_docker_dev_gateway -->|PACKAGED_BY| art_docker_dev_gateway_Dockerfile
    mod_docker_dev_url_testing -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_docker_fake_mailgun -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_docker_fake_mailgun -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_docker_fake_upgrades -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_docker_fake_upgrades -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_docker_ghost_dev -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_docker_ghost_dev -->|PACKAGED_BY| art_docker_dev_gateway_Dockerfile
    mod_docker_ghost_dev -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_docker_tb_cli -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_docker_tb_cli -->|PACKAGED_BY| art_docker_tb_cli_Dockerfile
    mod_e2e -->|BUILT_BY| job_ci_yml_job_docker
    mod_e2e -->|BUILT_BY| job_docker_nightly_yml_resolve
    mod_e2e -->|BUILT_BY| job_e2e_scheduled_yml_build
    mod_e2e -->|BUILT_BY| job_e2e_scheduled_yml_dispatch_seven
    mod_e2e -->|BUILT_BY| job_e2e_scheduled_yml_setup
    mod_e2e -->|BUILT_BY| job_e2e_tests_yml_merge_reports
    mod_e2e -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_e2e -->|BUILT_BY| job_e2e_tests_yml_timings
    mod_e2e -->|DEPLOYED_BY| job_ci_yml_job_better_auth_tests
    mod_e2e -->|DEPLOYED_BY| job_ci_yml_job_build_e2e_public_apps
    mod_e2e -->|DEPLOYED_BY| job_ci_yml_job_setup
    mod_e2e -->|DEPLOYED_BY| job_ci_yml_job_stripe_fixtures
    mod_e2e -->|DEPLOYED_BY| job_e2e_runner_image_yml_publish
    mod_e2e -->|PACKAGED_BY| art_Dockerfile_production
    mod_e2e -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_e2e -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_e2e -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_e2e -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_framework_foundation_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_framework_foundation_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_framework_foundation_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_framework_foundation_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_framework_support_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_framework_support_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_framework_support_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_framework_support_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_ghost -->|BUILT_BY| job_ci_yml_job_docker
    mod_ghost -->|BUILT_BY| job_ci_yml_job_ghost_cli
    mod_ghost -->|BUILT_BY| job_ci_yml_job_i18n
    mod_ghost -->|BUILT_BY| job_ci_yml_job_pack
    mod_ghost -->|BUILT_BY| job_ci_yml_job_perf_tests_image
    mod_ghost -->|BUILT_BY| job_ci_yml_job_service_inventory
    mod_ghost -->|BUILT_BY| job_ci_yml_job_upload_sourcemaps
    mod_ghost -->|BUILT_BY| job_cleanup_ghcr_yml_cleanup
    mod_ghost -->|BUILT_BY| job_docker_nightly_yml_build
    mod_ghost -->|BUILT_BY| job_docker_nightly_yml_resolve
    mod_ghost -->|BUILT_BY| job_e2e_scheduled_yml_build
    mod_ghost -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_ghost -->|BUILT_BY| job_koenig_demo_yml_build
    mod_ghost -->|BUILT_BY| job_renovate_yml_renovate
    mod_ghost -->|BUILT_BY| job_tinybird_yml_tests
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_create_github_release
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_acceptance_tests
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_apps_acceptance_tests
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_better_auth_tests
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_build_admin
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_build_e2e_public_apps
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_legacy_tests
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_lint
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_nx_cloud
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_nx_cloud_acceptance
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_perf_tests
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_setup
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_stripe_fixtures
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_job_unit_tests
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_publish_continuous
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_publish_ghost
    mod_ghost -->|DEPLOYED_BY| job_e2e_runner_image_yml_publish
    mod_ghost -->|DEPLOYED_BY| job_publish_packages_yml_publish
    mod_ghost -->|PACKAGED_BY| art_Dockerfile_production
    mod_ghost -->|PACKAGED_BY| art_docker_dev_gateway_Dockerfile
    mod_ghost -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_ghost -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_ghost -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_ghost -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_ghost_scripts -->|PACKAGED_BY| art_Dockerfile_production
    mod_ghost_scripts -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_ghost_scripts -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_ghost_scripts -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_ghost_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_ghost_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_ghost_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_ghost_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_ghost_test_utils_fixtures_themes_casper -->|PACKAGED_BY| art_Dockerfile_production
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_Dockerfile_production
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_docker_tb_cli_Dockerfile
    mod_packages__template_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages__template_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages__template_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages__template_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_cache_base_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_adapters_cache_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_cache_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_cache_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_jobs_base_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_adapters_jobs_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_jobs_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_jobs_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_redirects_base_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_adapters_redirects_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_redirects_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_redirects_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_route_settings_base_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_adapters_route_settings_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_route_settings_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_route_settings_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_scheduling_base_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_adapters_scheduling_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_scheduling_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_scheduling_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_sso_base_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_adapters_sso_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_sso_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_sso_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_storage_base_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_adapters_storage_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_storage_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_storage_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_upgrade_base -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_upgrade_base_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_adapters_upgrade_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_upgrade_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_upgrade_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_admin_api_schema_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_admin_api_schema_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_admin_api_schema_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_admin_api_schema_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_api_framework_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_api_framework_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_api_framework_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_api_framework_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_app_sdk_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_app_sdk_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_app_sdk_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_app_sdk_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_checkout_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_checkout_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_checkout_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_checkout_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_domain_events_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_domain_events_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_domain_events_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_domain_events_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_i18n_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_i18n_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_i18n_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_i18n_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_image_transform_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_image_transform_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_image_transform_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_image_transform_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_limit_service_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_limit_service_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_limit_service_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_limit_service_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_metafield_csv_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_metafield_csv_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_metafield_csv_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_metafield_csv_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_nql_string_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_nql_string_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_nql_string_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_nql_string_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_parse_email_address_test -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_parse_email_address_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_parse_email_address_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_parse_email_address_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_app_version_bump_check
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_docker
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_legacy_services
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_lint_contracts
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_lint_docs
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_lint_packages
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_migration_integrity_check
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_upload_sourcemaps
    mod_tools_scripts -->|BUILT_BY| job_e2e_tests_yml_tests
    mod_tools_scripts -->|BUILT_BY| job_e2e_tests_yml_timings
    mod_tools_scripts -->|DEPLOYED_BY| job_ci_yml_create_github_release
    mod_tools_scripts -->|DEPLOYED_BY| job_ci_yml_job_apps_acceptance_tests
    mod_tools_scripts -->|DEPLOYED_BY| job_ci_yml_job_nx_cloud_acceptance
    mod_tools_scripts -->|DEPLOYED_BY| job_ci_yml_job_perf_tests
    mod_tools_scripts -->|DEPLOYED_BY| job_ci_yml_job_setup
    mod_tools_scripts -->|DEPLOYED_BY| job_ci_yml_publish_continuous
    mod_tools_scripts -->|DEPLOYED_BY| job_publish_packages_yml_publish
    mod_tools_scripts -->|DEPLOYED_BY| job_release_yml_release
    mod_tools_scripts -->|PACKAGED_BY| art_Dockerfile_production
    mod_tools_scripts -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_tools_scripts -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_tools_scripts -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    art_Dockerfile_production -->|BUILT_BY| job_ci_yml_job_docker
    art_Dockerfile_production -->|BUILT_BY| job_docker_nightly_yml_build
    art_Dockerfile_production -->|BUILT_BY| job_e2e_scheduled_yml_build
    art_docker_tb_cli_Dockerfile -->|BUILT_BY| job_e2e_tests_yml_tests
    art_docker_tb_cli_Dockerfile -->|BUILT_BY| job_publish_tb_cli_yml_publish
    art_e2e_Dockerfile_runner -->|BUILT_BY| job_e2e_runner_image_yml_publish
    art_e2e_Dockerfile_runner -->|BUILT_BY| job_e2e_tests_yml_merge_reports
    art_e2e_Dockerfile_runner -->|BUILT_BY| job_e2e_tests_yml_tests
    art_e2e_Dockerfile_runner -->|DEPLOYED_BY| job_e2e_runner_image_yml_publish
```

- `ci.yml#job_acceptance-tests` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_apps_acceptance-tests` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_better-auth-tests` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_build_admin` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_build_e2e_public_apps` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_legacy-tests` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_lint` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_nx_cloud` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_nx_cloud_acceptance` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_perf-tests` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_setup` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_stripe_fixtures` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_typecheck` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#job_unit-tests` (ci_job) --[DEPLOYS_TO]--> `${{ github.ref == 'refs/heads/main' && 'nx-cloud-main' || '' }}` (environment)
- `ci.yml#publish_continuous` (ci_job) --[DEPLOYS_TO]--> `npm-release` (environment)
- `ci.yml#publish_ghost` (ci_job) --[DEPLOYS_TO]--> `npm-release` (environment)
- `docker-nightly.yml#publish` (ci_job) --[DEPLOYS_TO]--> `dockerhub` (environment)
- `koenig-demo.yml#build` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `koenig-demo.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `publish-packages.yml#publish` (ci_job) --[DEPLOYS_TO]--> `npm-release` (environment)
- `.github/scripts/i18n-review` (code_module) --[BUILT_BY]--> `i18n-review-checks.yml#check` (ci_job)
- `.github/scripts/i18n-review` (code_module) --[BUILT_BY]--> `translation-review.yml#review` (ci_job)
- `ade2cb8c-c78b-42a7-b765-acaacbfd6e1d` (code_module) --[BUILT_BY]--> `ci.yml#job_docker` (ci_job)
- `ade2cb8c-c78b-42a7-b765-acaacbfd6e1d` (code_module) --[BUILT_BY]--> `docker-nightly.yml#build` (ci_job)
- `ade2cb8c-c78b-42a7-b765-acaacbfd6e1d` (code_module) --[BUILT_BY]--> `e2e-scheduled.yml#build` (ci_job)
- `ade2cb8c-c78b-42a7-b765-acaacbfd6e1d` (code_module) --[BUILT_BY]--> `e2e-tests.yml#tests` (ci_job)
- `ade2cb8c-c78b-42a7-b765-acaacbfd6e1d` (code_module) --[DEPLOYED_BY]--> `e2e-runner-image.yml#publish` (ci_job)
- `ade2cb8c-c78b-42a7-b765-acaacbfd6e1d` (code_module) --[DEPLOYED_BY]--> `publish-tb-cli.yml#publish` (ci_job)
- `ade2cb8c-c78b-42a7-b765-acaacbfd6e1d` (code_module) --[PACKAGED_BY]--> `Dockerfile.production` (container)
- `clients/admin` (code_module) --[BUILT_BY]--> `ci.yml#job_upload_sourcemaps` (ci_job)
- `clients/admin` (code_module) --[DEPLOYED_BY]--> `ci.yml#job_apps_acceptance-tests` (ci_job)
- `clients/admin` (code_module) --[DEPLOYED_BY]--> `ci.yml#job_nx_cloud_acceptance` (ci_job)
- `clients/admin` (code_module) --[PACKAGED_BY]--> `Dockerfile.production` (container)
- `clients/admin-toolbar` (code_module) --[PACKAGED_BY]--> `Dockerfile.production` (container)
- `clients/admin-toolbar/test` (code_module) --[PACKAGED_BY]--> `Dockerfile.production` (container)
- `clients/admin-toolbar/test` (code_module) --[PACKAGED_BY]--> `docker/fake-mailgun/Dockerfile` (container)
- `clients/admin-toolbar/test` (code_module) --[PACKAGED_BY]--> `docker/fake-upgrades/Dockerfile` (container)
- `clients/admin-toolbar/test` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.runner` (container)
- `clients/announcement-bar` (code_module) --[PACKAGED_BY]--> `Dockerfile.production` (container)
- `clients/announcement-bar/test` (code_module) --[PACKAGED_BY]--> `Dockerfile.production` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — TryGhost/Ghost
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["TryGhost/Ghost (27 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (11 workflows · 19 jobs)"]
    direction TB
    subgraph sg_wf_5_Nightly_Docker_Image["Nightly Docker Image (3 jobs)"]
      direction TB
      wf_5_Nightly_Docker_Image(["Trigger: Nightly Docker Image"]):::atlasWorkflow
      job_5_resolve["resolve"]:::atlasJob
      job_5_build["build"]:::atlasJob
      job_5_publish["publish"]:::atlasJob
      wf_5_Nightly_Docker_Image --> job_5_resolve
      job_5_resolve --> job_5_build
      job_5_resolve --> job_5_publish
      job_5_build --> job_5_publish
    end
    pipeline_root --> wf_5_Nightly_Docker_Image
    subgraph sg_wf_7_Scheduled_E2E["Scheduled E2E (5 jobs)"]
      direction TB
      wf_7_Scheduled_E2E(["Trigger: Scheduled E2E"]):::atlasWorkflow
      job_7_setup["setup"]:::atlasJob
      job_7_build["build"]:::atlasJob
      job_7_e2e["e2e"]:::atlasJob
      wf_7_Scheduled_E2E --> job_7_setup
      job_7_setup --> job_7_build
      job_7_setup --> job_7_e2e
      job_7_build --> job_7_e2e
    end
    pipeline_root --> wf_7_Scheduled_E2E
    subgraph sg_wf_11_Koenig_Demo["Koenig Demo (2 jobs)"]
      direction TB
      wf_11_Koenig_Demo(["Trigger: Koenig Demo"]):::atlasWorkflow
      job_11_build["build"]:::atlasJob
      job_11_deploy["deploy"]:::atlasJob
      wf_11_Koenig_Demo --> job_11_build
      job_11_build --> job_11_deploy
    end
    pipeline_root --> wf_11_Koenig_Demo
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (7 workflows · 50 jobs)"]
    direction TB
    subgraph sg_wf_0_CI["CI (37 jobs)"]
      direction TB
      wf_0_CI(["Trigger: CI"]):::atlasWorkflow
      job_0_job_setup["job_setup"]:::atlasJob
      job_0_job_app_version_bump_check["job_app_version_bump_check"]:::atlasJob
      job_0_job_migration_integrity_check["job_migration_integrity_check"]:::atlasJob
      wf_0_CI --> job_0_job_setup
      job_0_job_setup --> job_0_job_app_version_bump_check
      job_0_job_setup --> job_0_job_migration_integrity_check
    end
    pipeline_root --> wf_0_CI
    subgraph sg_wf_8_E2E_tests["E2E tests (4 jobs)"]
      direction TB
      wf_8_E2E_tests(["Trigger: E2E tests"]):::atlasWorkflow
      job_8_plan["plan"]:::atlasJob
      job_8_tests["tests"]:::atlasJob
      job_8_merge_reports["merge_reports"]:::atlasJob
      wf_8_E2E_tests --> job_8_plan
      job_8_plan --> job_8_tests
      job_8_tests --> job_8_merge_reports
    end
    pipeline_root --> wf_8_E2E_tests
    subgraph sg_wf_23_Tinybird["Tinybird (4 jobs)"]
      direction TB
      wf_23_Tinybird(["Trigger: Tinybird"]):::atlasWorkflow
      job_23_changes["changes"]:::atlasJob
      job_23_tests["tests"]:::atlasJob
      wf_23_Tinybird --> job_23_changes
      job_23_changes --> job_23_tests
    end
    pipeline_root --> wf_23_Tinybird
  end
  subgraph sg_grp_2_Release___Deploy["Release & Deploy (7 workflows · 9 jobs)"]
    direction TB
    wf_15_Publish_Packages["Publish Packages (2 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_15_Publish_Packages
    wf_17_Release["Release (2 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_17_Release
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    wf_20_Close_stale_i18n_PRs["Close stale i18n PRs (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_20_Close_stale_i18n_PRs
    wf_21_Close_stale_issues_and_PRs["Close stale issues and PRs (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_21_Close_stale_issues_and_PRs
  end
  wf_more["+17 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
