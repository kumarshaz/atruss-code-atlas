---
title: Architecture — TryGhost/Ghost
description: Arc42 and Pipeline report for TryGhost/Ghost
---

# Repository Architecture Analysis: TryGhost/Ghost

## Metadata
- **SHA**: `a6a9ba9806af97a3e4b0e46e6b425d7560b19411`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 4.26
- **avg_cyclomatic_complexity**: 4.0
- **component_count**: 2085
- **dead_code_count**: 14
- **dead_code_symbols**: 14 entry(ies)
- **duplication_pct**: 88.87
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 7781
- **fitness_passed**: False
- **fitness_violation_count**: 58
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 1334955
- **max_cognitive_complexity**: 357
- **max_cyclomatic_complexity**: 120
- **sloc**: 1096858
- **test_file_count**: 3144

# Architecture: TryGhost/Ghost

## Context
- **Repository**: `TryGhost/Ghost`
- **SHA**: `a6a9ba9806af97a3e4b0e46e6b425d7560b19411`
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
    repo_root(["TryGhost/Ghost (2085 components)"]):::atlasRoot
    subgraph sg_dir_0_clients["clients (1125)"]
      direction TB
      dir_0_clients["clients (1125)"]:::atlasCategory
      sub_0_0_shade["shade (586)"]:::atlasWorkflow
      dir_0_clients --> sub_0_0_shade
      sub_0_1_admin["admin (404)"]:::atlasWorkflow
      dir_0_clients --> sub_0_1_admin
      sub_0_2_portal["portal (40)"]:::atlasWorkflow
      dir_0_clients --> sub_0_2_portal
      sub_0_more["+7 more submodules (95)"]:::atlasMore
      dir_0_clients --> sub_0_more
    end
    repo_root --> dir_0_clients
    subgraph sg_dir_1_ghost["ghost (480)"]
      direction TB
      dir_1_ghost["ghost (480)"]:::atlasCategory
      sub_1_0_core["core (442)"]:::atlasWorkflow
      dir_1_ghost --> sub_1_0_core
      sub_1_1_test["test (37)"]:::atlasWorkflow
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
    subgraph sg_dir_4_packages["packages (25)"]
      direction TB
      dir_4_packages["packages (25)"]:::atlasCategory
      sub_4_0_adapters["adapters (11)"]:::atlasWorkflow
      dir_4_packages --> sub_4_0_adapters
      sub_4_1_limit_service["limit-service (2)"]:::atlasWorkflow
      dir_4_packages --> sub_4_1_limit_service
      sub_4_2__template["_template (1)"]:::atlasWorkflow
      dir_4_packages --> sub_4_2__template
      sub_4_more["+11 more submodules (11)"]:::atlasMore
      dir_4_packages --> sub_4_more
    end
    repo_root --> dir_4_packages
    dir_other_modules["+5 more modules (14)"]:::atlasMore
    repo_root --> dir_other_modules
    sub_0_0_shade -.->|"1533 deps"| sub_0_1_admin
    sub_1_1_test -.->|"988 deps"| sub_1_0_core
    sub_0_1_admin -.->|"545 deps"| sub_1_0_core
    sub_0_0_shade -.->|"292 deps"| sub_0_2_portal
    sub_1_0_core -.->|"226 deps"| sub_0_1_admin
    sub_0_0_shade -.->|"194 deps"| sub_0_more
    sub_0_0_shade -.->|"144 deps"| sub_2_0_koenig_lexical
    sub_0_2_portal -.->|"66 deps"| sub_0_1_admin
    sub_0_more -.->|"64 deps"| sub_0_1_admin
    sub_1_0_core -.->|"64 deps"| sub_0_more
    sub_0_2_portal -.->|"57 deps"| sub_0_more
    sub_2_0_koenig_lexical -.->|"57 deps"| sub_0_1_admin
```

## Component Details

Showing top 60 representative components out of 2085 across 10 module group(s):

- **Module `clients`** (1125 components — UI_COMPONENT: 1115, MODULE: 10)
- **Module `ghost`** (480 components — API_ROUTE: 344, SERVICE: 99, DATA_ACCESS_LAYER: 30)
- **Module `koenig`** (408 components — UI_COMPONENT: 393, MODULE: 13, SERVICE: 2)
- **Module `e2e`** (33 components — API_ROUTE: 26, SERVICE: 6, MODULE: 1)
- **Module `packages`** (25 components — MODULE: 21, SERVICE: 4)
- **Module `tools`** (9 components — MODULE: 9)
- **Module `contracts`** (2 components — MODULE: 2)
- **Module `(root)`** (1 components — MODULE: 1)
- **Module `.github`** (1 components — MODULE: 1)
- **Module `docker`** (1 components — module: 1)

- **AppPage** (`clients/admin/src/apps/app-page.tsx`): UI_COMPONENT (deps: AdminFrame, AppCanvas, AppFooter, AppOverlay, AppOverlayContext, AppsGate (+282 more))
- **AppDetails** (`clients/admin/src/apps/app-details.tsx`): UI_COMPONENT (deps: AccessChanges, AccessIndicator, AccessLines, AppAuthor, AppBanner, AppIcon (+280 more))
- **GET_missing** (`ghost/test/unit/server/api/endpoints/utils/permissions.test.ts`): API_ROUTE (deps: DELETE_:id, DELETE_:id_dislike, DELETE_:id_like, DELETE_db, DELETE_emails_analytics, DELETE_integrations_:id (+265 more))
- **GET_plain** (`ghost/test/unit/server/api/endpoints/utils/permissions.test.ts`): API_ROUTE (deps: DELETE_:id, DELETE_:id_dislike, DELETE_:id_like, DELETE_db, DELETE_emails_analytics, DELETE_integrations_:id (+265 more))
- **GET_things_bare** (`ghost/test/unit/server/api/endpoints/utils/permissions.test.ts`): API_ROUTE (deps: DELETE_:id, DELETE_:id_dislike, DELETE_:id_like, DELETE_db, DELETE_emails_analytics, DELETE_integrations_:id (+265 more))
- **InMemoryClickEventRepository** (`ghost/test/unit/server/services/recommendations/service/recommendation-service.test.ts`): DATA_ACCESS_LAYER (deps: ActivityPubService, AppInstallationsService, AudienceFeedbackService, AutomationsService, BatchSendingService, BrowserService (+82 more))
- **InMemoryRecommendationRepository** (`ghost/test/unit/server/services/recommendations/service/in-memory-recommendation-repository.ts`): DATA_ACCESS_LAYER (deps: ActivityPubService, AppInstallationsService, AudienceFeedbackService, AutomationsService, BatchSendingService, BrowserService (+81 more))
- **CheckoutService** (`ghost/core/server/services/stripe-checkout-config/checkout-service.ts`): SERVICE (deps: ActivityPubService, AppInstallationsService, AudienceFeedbackService, AutomationsService, BatchSendingService, BrowserService (+79 more))
- **API_endpoints_index** (`ghost/core/server/api/endpoints/index.js`): API_ROUTE (deps: AUTOMATIONS_MASK_ATTRIBUTE, ArchivedListField, AutomationPerformanceStatsSchema, AutomationRunSchema, AutomationRunsResponseSchema, CollectRow (+32 more))
- **EMAIL_EDITOR_CARD_CONFIG** (`koenig/koenig-lexical/src/components/EmailEditor.tsx`): UI_COMPONENT (deps: BASIC_TRANSFORMERS, BookmarkPlugin, ButtonPlugin, CODE_BLOCK, CUSTOM_TEXT_FORMAT_TRANSFORMERS, CallToActionPlugin (+31 more))
- **AllDefaultPlugins** (`koenig/koenig-lexical/src/plugins/AllDefaultPlugins.tsx`): UI_COMPONENT (deps: AudioPlugin, BookmarkPlugin, ButtonPlugin, CallToActionPlugin, CalloutPlugin, CardMenuPlugin (+22 more))
- **CompleteExample** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **EditorScreen** (`clients/admin/src/editor/editor-screen.tsx`): UI_COMPONENT (deps: EditorHeaderActions, EditorLoading, EditorSessionCreatedProvider, EditorSessionKeyProvider, EditorStatus, EmailSizeWarning (+19 more))
- **FieldsetExample** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **HorizontalOrientation** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **InputField** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **LegendVariants** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **MultipleErrors** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **NestedFieldGroups** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **ResponsiveLayout** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **SelectField** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **SeparatorWithContent** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **TextareaField** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **TitleDescriptionSpacing** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **VerticalOrientation** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **WithFieldContent** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **WithValidationError** (`clients/shade/src/components/ui/field.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, BackButtonStyles, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField (+19 more))
- **API_output_index** (`ghost/core/server/api/endpoints/utils/serializers/output/index.js`): API_ROUTE (deps: AUTOMATIONS_MASK_ATTRIBUTE, ArchivedListField, CollectRow, DEV_BASE, Destination, FacebookCardPreview (+18 more))
- **Default** (`clients/shade/src/components/primitives/text.stories.tsx`): UI_COMPONENT (deps: ActivityPubHostLayoutProvider, AnalyticsContext, AppContext, AppContextProvider, ConfirmationContext, CustomFieldFormContext (+18 more))
- **HeaderCard** (`koenig/koenig-lexical/src/components/ui/cards/HeaderCard/v2/HeaderCard.tsx`): UI_COMPONENT (deps: Button, ButtonGroupSetting, CardSettingsPanel, ColorOptionSetting, ColorPickerSetting, CommentsAnalyticsService (+18 more))
- **HeadingTone** (`clients/shade/src/components/primitives/text.stories.tsx`): UI_COMPONENT (deps: ActivityPubHostLayoutProvider, AnalyticsContext, AppContext, AppContextProvider, ConfirmationContext, CustomFieldFormContext (+18 more))
- **SecondaryAndTruncated** (`clients/shade/src/components/primitives/text.stories.tsx`): UI_COMPONENT (deps: ActivityPubHostLayoutProvider, AnalyticsContext, AppContext, AppContextProvider, ConfirmationContext, CustomFieldFormContext (+18 more))
- **SignupCard** (`koenig/koenig-lexical/src/components/ui/cards/SignupCard.tsx`): UI_COMPONENT (deps: ButtonGroupSetting, CardSettingsPanel, ColorOptionSetting, ColorPickerSetting, CommentsAnalyticsService, DropdownSetting (+17 more))
- **Default** (`clients/shade/src/components/ui/dialog.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, AskAdminDialog, BackButtonStyles, CreateCustomFieldPopover, DirtyConfirmDialog, DisableCommentingDialog (+15 more))
- **NestedOverlayEscape** (`clients/shade/src/components/ui/dialog.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, AskAdminDialog, BackButtonStyles, CreateCustomFieldPopover, DirtyConfirmDialog, DisableCommentingDialog (+15 more))
- **PlacementExample** (`clients/shade/src/components/ui/dialog.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, AskAdminDialog, BackButtonStyles, CreateCustomFieldPopover, DirtyConfirmDialog, DisableCommentingDialog (+15 more))
- **ScrollingOverlay** (`clients/shade/src/components/ui/dialog.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, AskAdminDialog, BackButtonStyles, CreateCustomFieldPopover, DirtyConfirmDialog, DisableCommentingDialog (+15 more))
- **VideoCard** (`koenig/koenig-lexical/src/components/ui/cards/VideoCard.tsx`): UI_COMPONENT (deps: ButtonGroupSetting, CardCaptionEditor, CardSettingsPanel, CardText, ColorOptionSetting, ColorPickerSetting (+14 more))
- **EditableCards** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **Gallery** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **Image** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **NonEditableCards** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **PopupModal** (`clients/sodo-search/src/components/popup-modal.tsx`): UI_COMPONENT (deps: AdminFrame, AppContext, AppContextProvider, BillingFrame, CircleAnimatedIcon, ClearIcon (+13 more))
- **Search** (`clients/sodo-search/src/components/popup-modal.tsx`): UI_COMPONENT (deps: AdminFrame, AppContext, AppContextProvider, BillingFrame, CircleAnimatedIcon, ClearIcon (+13 more))
- **Text** (`koenig/koenig-lexical/src/components/ui/ToolbarMenu.stories.tsx`): UI_COMPONENT (deps: Add, Bold, Edit, HeadingThree, HeadingTwo, ImgFull (+13 more))
- **ToggleNodeComponent** (`koenig/koenig-lexical/src/nodes/ToggleNodeComponent.tsx`): UI_COMPONENT (deps: ActionToolbar, CardSettingsPanel, DELETE_CARD_COMMAND, DESELECT_CARD_COMMAND, EDIT_CARD_COMMAND, HIDE_CARD_VISIBILITY_SETTINGS_COMMAND (+13 more))
- **API_mappers_index** (`ghost/core/server/api/endpoints/utils/serializers/output/mappers/index.js`): API_ROUTE (deps: ArchivedListField, CollectRow, Destination, EditorHeaderActions, IMPLEMENTED_POST_ACTIONS, ListField (+12 more))
- **ButtonAsChild** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+12 more))
- **Default** (`clients/shade/src/components/ui/card.stories.tsx`): UI_COMPONENT (deps: ActionButtonStyles, AutomationCard, AutomationCardHeader, BackButtonStyles, DislikeButton, EditableEmailCard (+12 more))
- **Default** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+12 more))
- **EmailCtaCard** (`koenig/koenig-lexical/src/components/ui/cards/EmailCtaCard.tsx`): UI_COMPONENT (deps: Button, ButtonGroupSetting, CardSettingsPanel, ColorOptionSetting, ColorPickerSetting, DropdownSetting (+12 more))
- **EmailCtaNodeComponent** (`koenig/koenig-lexical/src/nodes/EmailCtaNodeComponent.tsx`): UI_COMPONENT (deps: ActionToolbar, DELETE_CARD_COMMAND, DESELECT_CARD_COMMAND, EDIT_CARD_COMMAND, EmailCtaCard, HIDE_CARD_VISIBILITY_SETTINGS_COMMAND (+12 more))
- **EmailNodeComponent** (`koenig/koenig-lexical/src/nodes/EmailNodeComponent.tsx`): UI_COMPONENT (deps: ActionToolbar, DELETE_CARD_COMMAND, DESELECT_CARD_COMMAND, EDIT_CARD_COMMAND, EmailCard, HIDE_CARD_VISIBILITY_SETTINGS_COMMAND (+12 more))
- **External** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+12 more))
- **HEADER_COLORS** (`koenig/koenig-lexical/src/components/ui/cards/HeaderCard/v1/HeaderCard.tsx`): UI_COMPONENT (deps: BackgroundImagePicker, Button, ButtonGroupSetting, CardSettingsPanel, ColorOptionSetting, ColorPickerSetting (+12 more))
- **HEADER_TEXT_COLORS** (`koenig/koenig-lexical/src/components/ui/cards/HeaderCard/v1/HeaderCard.tsx`): UI_COMPONENT (deps: BackgroundImagePicker, Button, ButtonGroupSetting, CardSettingsPanel, ColorOptionSetting, ColorPickerSetting (+12 more))
- **HeaderCard** (`koenig/koenig-lexical/src/components/ui/cards/HeaderCard/v1/HeaderCard.tsx`): UI_COMPONENT (deps: BackgroundImagePicker, Button, ButtonGroupSetting, CardSettingsPanel, ColorOptionSetting, ColorPickerSetting (+12 more))
- **InFieldDescription** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+12 more))
- **InlineInMutedText** (`clients/shade/src/components/ui/link.stories.tsx`): UI_COMPONENT (deps: AdminLink, BackgroundColorField, BodyFontField, ButtonColorField, ButtonCornersField, ButtonStyleField (+12 more))
- **LinkInputWithSearch** (`koenig/koenig-lexical/src/components/ui/LinkInputWithSearch.tsx`): UI_COMPONENT (deps: CommentsAnalyticsService, EMAIL_CARD_EASE, EmailCardClickedLinks, EmailCardCollapse, EmailCardMetrics, INPUT_CLASSES (+12 more))

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (29.66/100)
- **Technical Debt Score**: 70.34
- **Estimated Remediation Effort**: 1652.36h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 26.00 | 0.20 | avg_cc=4.00, max_cc=120, duplication=88.87%, dead_code=14 |
| Dependency Health | `A` | 93.09 | 0.15 | dependencies=1389, outdated=0, vulnerable=192, has_lockfile=True |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=4.26, max_cognitive=357, fitness_violations=58, oversized_files=22 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=25, operational_antipatterns=76, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=1348, secrets=0, pipeline_security_findings=20 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> BookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> DonationBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> GiftBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> GiftDeliveryBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-001` (LAYER_VIOLATION)**: API_ROUTE cannot directly import DATA_ACCESS_LAYER when SERVICE components exist. (RecommendationController -> OfferBookshelfRepository)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ALLOWED_IMAGE_PROPS -> GalleryNodeComponent -> ALLOWED_IMAGE_PROPS)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> RecommendationService -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> RecommendationController -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> RecommendationService -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token -> WellknownController -> RecommendationService -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token_image -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token_image -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutPreviewService -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token_image -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> BookshelfRecommendationRepository -> InMemoryRecommendationRepository -> CheckoutService -> ActivityPubService)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ActivityPubService -> IdentityTokenService -> SigningKeyService -> Settings -> GET_:token_image -> IncomingRecommendationController -> IncomingRecommendationService -> RecommendationService -> InMemoryRecommendationRepository -> ActivityPubService)
- ... (+18 more fitness violations)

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
- **ghost** (`ghost`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-test-workers, @tryghost/adapter-base-cache, @tryghost/adapter-base-jobs, @tryghost/adapter-base-redirects, @tryghost/adapter-base-route-settings, @tryghost/adapter-base-scheduling, @tryghost/adapter-base-sso, @tryghost/adapter-base-upgrade, @tryghost/admin-api-schema, @tryghost/api-framework, @tryghost/app-contracts, @tryghost/checkout, @tryghost/domain-events, @tryghost/i18n, @tryghost/image-transform, @tryghost/kg-card-factory, @tryghost/kg-converters, @tryghost/kg-default-cards, @tryghost/kg-default-nodes, @tryghost/kg-html-to-lexical, @tryghost/kg-lexical-html-renderer, @tryghost/kg-markdown-html-renderer, @tryghost/limit-service, @tryghost/metafield-csv, @tryghost/metafield-types, @tryghost/nql-string, @tryghost/parse-email-address, ghost-storage-base`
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
- **@tryghost/checkout** (`packages/checkout`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest, @tryghost/metafield-types`
- **@tryghost/domain-events** (`packages/domain-events`, react_ts_js, pnpm) -> internal deps: `@internal/cfg-eslint, @internal/cfg-typescript, @internal/cfg-vitest`

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1389 | **Vulnerabilities**: 1348 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2234-fmw7-43wr`** `hono` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-268h-hp4c-crq3`** `nodemailer` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-268h-hp4c-crq3`** `nodemailer` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-26pp-8wgv-hjvm`** `hono` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-27r3-jxmh-p828`** `body-parser` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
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
- **[MEDIUM] `GHSA-2vg6-77g8-24mp`** `better-auth` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2w69-qvjg-hvjx`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2w69-qvjg-hvjx`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2w69-qvjg-hvjx`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2x7j-588g-ccc2`** `nodemailer` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2x7j-588g-ccc2`** `nodemailer` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-337j-9hxr-rhxg`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-337j-9hxr-rhxg`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-337j-9hxr-rhxg`** `react-router` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-353f-5xf4-qw67`** `vite` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@anthropic-ai/sdk` `0.137.0` (npm, `.github/scripts/i18n-review/package-lock.json`)
- `@anthropic-ai/sdk` `0.137.0` (npm, `.github/scripts/i18n-review/package.json`)
- `@aws-sdk/client-s3` `3.1161.0` (npm, `ghost/package.json`)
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
- ... (+1359 more dependencies)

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
        mod_8b5b1c1a_1e0b_4c4b_9d5b_ee5c4bb62242["8b5b1c1a-1e0b-4c4b-9d5b-ee5c4bb62242"]:::atlasCategory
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
        mod_contracts_app_contracts_test["contracts/app-contracts/test"]:::atlasCategory
        mod_contracts_metafield_types_test["contracts/metafield-types/test"]:::atlasCategory
        mod_docker_dev_gateway["docker/dev-gateway"]:::atlasCategory
        mod_docker_dev_url_testing["docker/dev-url-testing"]:::atlasCategory
        mod_docker_fake_mailgun["docker/fake-mailgun"]:::atlasCategory
        mod_docker_fake_upgrades["docker/fake-upgrades"]:::atlasCategory
        mod_docker_ghost_dev["docker/ghost-dev"]:::atlasCategory
        mod_docker_tb_cli["docker/tb-cli"]:::atlasCategory
        mod_e2e["e2e"]:::atlasCategory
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
        mod_packages_i18n["packages/i18n"]:::atlasCategory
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
        art_e2e_Dockerfile_e2e["e2e/Dockerfile.e2e"]:::atlasWorkflow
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
        job_ci_yml_job_e2e_tests["ci.yml#job_e2e_tests"]:::atlasJob
        job_ci_yml_job_e2e_timings["ci.yml#job_e2e_timings"]:::atlasJob
        job_ci_yml_job_ghost_cli["ci.yml#job_ghost-cli"]:::atlasJob
        job_ci_yml_job_i18n["ci.yml#job_i18n"]:::atlasJob
        job_ci_yml_job_legacy_tests["ci.yml#job_legacy-tests"]:::atlasJob
        job_ci_yml_job_legacy_services["ci.yml#job_legacy_services"]:::atlasJob
        job_ci_yml_job_lint["ci.yml#job_lint"]:::atlasJob
        job_ci_yml_job_lint_docs["ci.yml#job_lint_docs"]:::atlasJob
        job_ci_yml_job_lint_packages["ci.yml#job_lint_packages"]:::atlasJob
        job_ci_yml_job_merge_e2e_reports["ci.yml#job_merge_e2e_reports"]:::atlasJob
        job_ci_yml_job_migration_integrity_check["ci.yml#job_migration_integrity_check"]:::atlasJob
        job_ci_yml_job_pack["ci.yml#job_pack"]:::atlasJob
        job_ci_yml_job_perf_tests["ci.yml#job_perf-tests"]:::atlasJob
        job_ci_yml_job_perf_tests_image["ci.yml#job_perf-tests-image"]:::atlasJob
        job_ci_yml_job_service_inventory["ci.yml#job_service_inventory"]:::atlasJob
        job_ci_yml_job_setup["ci.yml#job_setup"]:::atlasJob
        job_ci_yml_job_stripe_fixtures["ci.yml#job_stripe_fixtures"]:::atlasJob
        job_ci_yml_job_unit_tests["ci.yml#job_unit-tests"]:::atlasJob
        job_ci_yml_job_upload_sourcemaps["ci.yml#job_upload_sourcemaps"]:::atlasJob
        job_ci_yml_publish_continuous["ci.yml#publish_continuous"]:::atlasJob
        job_ci_yml_publish_ghost["ci.yml#publish_ghost"]:::atlasJob
        job_cleanup_ghcr_yml_cleanup["cleanup-ghcr.yml#cleanup"]:::atlasJob
        job_docker_nightly_yml_build["docker-nightly.yml#build"]:::atlasJob
        job_docker_nightly_yml_build_admin["docker-nightly.yml#build_admin"]:::atlasJob
        job_docker_nightly_yml_publish["docker-nightly.yml#publish"]:::atlasJob
        job_docker_nightly_yml_resolve["docker-nightly.yml#resolve"]:::atlasJob
        job_e2e_runner_image_yml_publish["e2e-runner-image.yml#publish"]:::atlasJob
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
        env_dockerhub["dockerhub"]:::atlasTarget
        env_github_pages["github-pages"]:::atlasTarget
        env_npm_release["npm-release"]:::atlasTarget
    end
    job_ci_yml_publish_continuous -->|DEPLOYS_TO| env_npm_release
    job_ci_yml_publish_ghost -->|DEPLOYS_TO| env_npm_release
    job_docker_nightly_yml_publish -->|DEPLOYS_TO| env_dockerhub
    job_koenig_demo_yml_build -->|DEPLOYS_TO| env_github_pages
    job_koenig_demo_yml_deploy -->|DEPLOYS_TO| env_github_pages
    job_publish_packages_yml_publish -->|DEPLOYS_TO| env_npm_release
    mod__github_scripts_i18n_review -->|BUILT_BY| job_i18n_review_checks_yml_check
    mod__github_scripts_i18n_review -->|BUILT_BY| job_translation_review_yml_review
    mod_8b5b1c1a_1e0b_4c4b_9d5b_ee5c4bb62242 -->|BUILT_BY| job_ci_yml_job_docker
    mod_8b5b1c1a_1e0b_4c4b_9d5b_ee5c4bb62242 -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_8b5b1c1a_1e0b_4c4b_9d5b_ee5c4bb62242 -->|BUILT_BY| job_docker_nightly_yml_build
    mod_8b5b1c1a_1e0b_4c4b_9d5b_ee5c4bb62242 -->|DEPLOYED_BY| job_e2e_runner_image_yml_publish
    mod_8b5b1c1a_1e0b_4c4b_9d5b_ee5c4bb62242 -->|DEPLOYED_BY| job_publish_tb_cli_yml_publish
    mod_8b5b1c1a_1e0b_4c4b_9d5b_ee5c4bb62242 -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_admin -->|BUILT_BY| job_ci_yml_job_apps_acceptance_tests
    mod_clients_admin -->|BUILT_BY| job_ci_yml_job_build_e2e_public_apps
    mod_clients_admin -->|BUILT_BY| job_ci_yml_job_upload_sourcemaps
    mod_clients_admin -->|PACKAGED_BY| art_Dockerfile_production
    mod_clients_admin -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_admin_toolbar -->|BUILT_BY| job_ci_yml_job_build_e2e_public_apps
    mod_clients_admin_toolbar -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_admin_toolbar_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_clients_admin_toolbar_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_clients_admin_toolbar_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_admin_toolbar_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_clients_announcement_bar -->|BUILT_BY| job_ci_yml_job_build_e2e_public_apps
    mod_clients_announcement_bar -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_announcement_bar_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_clients_announcement_bar_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_clients_announcement_bar_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_announcement_bar_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_clients_comments_ui -->|BUILT_BY| job_ci_yml_job_build_e2e_public_apps
    mod_clients_comments_ui -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_portal -->|BUILT_BY| job_ci_yml_job_build_e2e_public_apps
    mod_clients_portal -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_shade -->|BUILT_BY| job_shade_docs_yml_build
    mod_clients_signup_form -->|BUILT_BY| job_ci_yml_job_build_e2e_public_apps
    mod_clients_signup_form -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_sodo_search -->|BUILT_BY| job_ci_yml_job_build_e2e_public_apps
    mod_clients_sodo_search -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_sodo_search_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_clients_sodo_search_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_clients_sodo_search_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_clients_sodo_search_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_contracts_app_contracts_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_contracts_app_contracts_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_contracts_app_contracts_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_contracts_app_contracts_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_contracts_metafield_types_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_contracts_metafield_types_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_contracts_metafield_types_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_contracts_metafield_types_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_docker_dev_gateway -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_docker_dev_gateway -->|PACKAGED_BY| art_docker_dev_gateway_Dockerfile
    mod_docker_dev_url_testing -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_docker_fake_mailgun -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_docker_fake_mailgun -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_docker_fake_upgrades -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_docker_fake_upgrades -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_docker_ghost_dev -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_docker_ghost_dev -->|PACKAGED_BY| art_docker_dev_gateway_Dockerfile
    mod_docker_ghost_dev -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_docker_tb_cli -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_docker_tb_cli -->|PACKAGED_BY| art_docker_tb_cli_Dockerfile
    mod_e2e -->|BUILT_BY| job_ci_yml_job_acceptance_tests
    mod_e2e -->|BUILT_BY| job_ci_yml_job_better_auth_tests
    mod_e2e -->|BUILT_BY| job_ci_yml_job_build_e2e_public_apps
    mod_e2e -->|BUILT_BY| job_ci_yml_job_docker
    mod_e2e -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_e2e -->|BUILT_BY| job_ci_yml_job_e2e_timings
    mod_e2e -->|BUILT_BY| job_ci_yml_job_merge_e2e_reports
    mod_e2e -->|BUILT_BY| job_ci_yml_job_setup
    mod_e2e -->|BUILT_BY| job_ci_yml_job_stripe_fixtures
    mod_e2e -->|BUILT_BY| job_docker_nightly_yml_resolve
    mod_e2e -->|DEPLOYED_BY| job_e2e_runner_image_yml_publish
    mod_e2e -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_e2e -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_e2e -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_e2e -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_e2e -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_ghost -->|BUILT_BY| job_ci_yml_job_acceptance_tests
    mod_ghost -->|BUILT_BY| job_ci_yml_job_apps_acceptance_tests
    mod_ghost -->|BUILT_BY| job_ci_yml_job_better_auth_tests
    mod_ghost -->|BUILT_BY| job_ci_yml_job_build_admin
    mod_ghost -->|BUILT_BY| job_ci_yml_job_build_e2e_public_apps
    mod_ghost -->|BUILT_BY| job_ci_yml_job_docker
    mod_ghost -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_ghost -->|BUILT_BY| job_ci_yml_job_ghost_cli
    mod_ghost -->|BUILT_BY| job_ci_yml_job_i18n
    mod_ghost -->|BUILT_BY| job_ci_yml_job_legacy_tests
    mod_ghost -->|BUILT_BY| job_ci_yml_job_lint
    mod_ghost -->|BUILT_BY| job_ci_yml_job_pack
    mod_ghost -->|BUILT_BY| job_ci_yml_job_perf_tests
    mod_ghost -->|BUILT_BY| job_ci_yml_job_perf_tests_image
    mod_ghost -->|BUILT_BY| job_ci_yml_job_service_inventory
    mod_ghost -->|BUILT_BY| job_ci_yml_job_setup
    mod_ghost -->|BUILT_BY| job_ci_yml_job_stripe_fixtures
    mod_ghost -->|BUILT_BY| job_ci_yml_job_unit_tests
    mod_ghost -->|BUILT_BY| job_ci_yml_job_upload_sourcemaps
    mod_ghost -->|BUILT_BY| job_cleanup_ghcr_yml_cleanup
    mod_ghost -->|BUILT_BY| job_docker_nightly_yml_build
    mod_ghost -->|BUILT_BY| job_docker_nightly_yml_build_admin
    mod_ghost -->|BUILT_BY| job_docker_nightly_yml_resolve
    mod_ghost -->|BUILT_BY| job_koenig_demo_yml_build
    mod_ghost -->|BUILT_BY| job_renovate_yml_renovate
    mod_ghost -->|BUILT_BY| job_tinybird_yml_tests
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_create_github_release
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_publish_continuous
    mod_ghost -->|DEPLOYED_BY| job_ci_yml_publish_ghost
    mod_ghost -->|DEPLOYED_BY| job_e2e_runner_image_yml_publish
    mod_ghost -->|DEPLOYED_BY| job_publish_packages_yml_publish
    mod_ghost -->|PACKAGED_BY| art_Dockerfile_production
    mod_ghost -->|PACKAGED_BY| art_docker_dev_gateway_Dockerfile
    mod_ghost -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_ghost -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_ghost -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_ghost -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_ghost -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_ghost_scripts -->|PACKAGED_BY| art_Dockerfile_production
    mod_ghost_scripts -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_ghost_scripts -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_ghost_scripts -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_ghost_scripts -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_ghost_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_ghost_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_ghost_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_ghost_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_ghost_test_utils_fixtures_themes_casper -->|PACKAGED_BY| art_Dockerfile_production
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_Dockerfile_production
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    mod_ghost_test_utils_fixtures_themes_source -->|PACKAGED_BY| art_docker_tb_cli_Dockerfile
    mod_packages__template_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages__template_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages__template_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages__template_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_cache_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_cache_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_cache_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_adapters_cache_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_jobs_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_jobs_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_jobs_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_adapters_jobs_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_redirects_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_redirects_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_redirects_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_adapters_redirects_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_route_settings_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_route_settings_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_route_settings_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_adapters_route_settings_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_scheduling_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_scheduling_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_scheduling_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_adapters_scheduling_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_sso_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_sso_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_sso_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_adapters_sso_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_storage_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_storage_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_storage_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_adapters_storage_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_adapters_upgrade_base -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_upgrade_base_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_adapters_upgrade_base_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_adapters_upgrade_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_adapters_upgrade_base_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_admin_api_schema_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_admin_api_schema_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_admin_api_schema_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_admin_api_schema_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_api_framework_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_api_framework_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_api_framework_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_api_framework_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_app_sdk_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_app_sdk_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_app_sdk_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_app_sdk_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_checkout_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_checkout_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_checkout_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_checkout_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_domain_events_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_domain_events_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_domain_events_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_domain_events_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_i18n -->|PACKAGED_BY| art_Dockerfile_production
    mod_packages_i18n_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_i18n_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_i18n_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_i18n_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_image_transform_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_image_transform_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_image_transform_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_image_transform_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_limit_service_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_limit_service_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_limit_service_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_limit_service_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_metafield_csv_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_metafield_csv_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_metafield_csv_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_metafield_csv_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_nql_string_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_nql_string_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_nql_string_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_nql_string_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_packages_parse_email_address_test -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_packages_parse_email_address_test -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_packages_parse_email_address_test -->|PACKAGED_BY| art_e2e_Dockerfile_e2e
    mod_packages_parse_email_address_test -->|PACKAGED_BY| art_e2e_Dockerfile_runner
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_app_version_bump_check
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_apps_acceptance_tests
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_docker
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_e2e_tests
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_e2e_timings
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_legacy_services
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_lint_docs
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_lint_packages
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_migration_integrity_check
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_perf_tests
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_setup
    mod_tools_scripts -->|BUILT_BY| job_ci_yml_job_upload_sourcemaps
    mod_tools_scripts -->|DEPLOYED_BY| job_ci_yml_create_github_release
    mod_tools_scripts -->|DEPLOYED_BY| job_ci_yml_publish_continuous
    mod_tools_scripts -->|DEPLOYED_BY| job_publish_packages_yml_publish
    mod_tools_scripts -->|DEPLOYED_BY| job_release_yml_release
    mod_tools_scripts -->|PACKAGED_BY| art_docker_fake_mailgun_Dockerfile
    mod_tools_scripts -->|PACKAGED_BY| art_docker_fake_upgrades_Dockerfile
    mod_tools_scripts -->|PACKAGED_BY| art_docker_ghost_dev_Dockerfile
    art_Dockerfile_production -->|BUILT_BY| job_ci_yml_job_docker
    art_Dockerfile_production -->|BUILT_BY| job_docker_nightly_yml_build
    art_docker_tb_cli_Dockerfile -->|BUILT_BY| job_ci_yml_job_e2e_tests
    art_docker_tb_cli_Dockerfile -->|BUILT_BY| job_publish_tb_cli_yml_publish
    art_e2e_Dockerfile_e2e -->|BUILT_BY| job_ci_yml_job_docker
    art_e2e_Dockerfile_e2e -->|BUILT_BY| job_ci_yml_job_e2e_tests
    art_e2e_Dockerfile_e2e -->|BUILT_BY| job_ci_yml_job_merge_e2e_reports
    art_e2e_Dockerfile_e2e -->|DEPLOYED_BY| job_e2e_runner_image_yml_publish
    art_e2e_Dockerfile_runner -->|BUILT_BY| job_ci_yml_job_e2e_tests
    art_e2e_Dockerfile_runner -->|BUILT_BY| job_ci_yml_job_merge_e2e_reports
    art_e2e_Dockerfile_runner -->|BUILT_BY| job_e2e_runner_image_yml_publish
    art_e2e_Dockerfile_runner -->|DEPLOYED_BY| job_e2e_runner_image_yml_publish
```

- `ci.yml#publish_continuous` (ci_job) --[DEPLOYS_TO]--> `npm-release` (environment)
- `ci.yml#publish_ghost` (ci_job) --[DEPLOYS_TO]--> `npm-release` (environment)
- `docker-nightly.yml#publish` (ci_job) --[DEPLOYS_TO]--> `dockerhub` (environment)
- `koenig-demo.yml#build` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `koenig-demo.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `github-pages` (environment)
- `publish-packages.yml#publish` (ci_job) --[DEPLOYS_TO]--> `npm-release` (environment)
- `.github/scripts/i18n-review` (code_module) --[BUILT_BY]--> `i18n-review-checks.yml#check` (ci_job)
- `.github/scripts/i18n-review` (code_module) --[BUILT_BY]--> `translation-review.yml#review` (ci_job)
- `8b5b1c1a-1e0b-4c4b-9d5b-ee5c4bb62242` (code_module) --[BUILT_BY]--> `ci.yml#job_docker` (ci_job)
- `8b5b1c1a-1e0b-4c4b-9d5b-ee5c4bb62242` (code_module) --[BUILT_BY]--> `ci.yml#job_e2e_tests` (ci_job)
- `8b5b1c1a-1e0b-4c4b-9d5b-ee5c4bb62242` (code_module) --[BUILT_BY]--> `docker-nightly.yml#build` (ci_job)
- `8b5b1c1a-1e0b-4c4b-9d5b-ee5c4bb62242` (code_module) --[DEPLOYED_BY]--> `e2e-runner-image.yml#publish` (ci_job)
- `8b5b1c1a-1e0b-4c4b-9d5b-ee5c4bb62242` (code_module) --[DEPLOYED_BY]--> `publish-tb-cli.yml#publish` (ci_job)
- `8b5b1c1a-1e0b-4c4b-9d5b-ee5c4bb62242` (code_module) --[PACKAGED_BY]--> `Dockerfile.production` (container)
- `clients/admin` (code_module) --[BUILT_BY]--> `ci.yml#job_apps_acceptance-tests` (ci_job)
- `clients/admin` (code_module) --[BUILT_BY]--> `ci.yml#job_build_e2e_public_apps` (ci_job)
- `clients/admin` (code_module) --[BUILT_BY]--> `ci.yml#job_upload_sourcemaps` (ci_job)
- `clients/admin` (code_module) --[PACKAGED_BY]--> `Dockerfile.production` (container)
- `clients/admin` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.e2e` (container)
- `clients/admin-toolbar` (code_module) --[BUILT_BY]--> `ci.yml#job_build_e2e_public_apps` (ci_job)
- `clients/admin-toolbar` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.e2e` (container)
- `clients/admin-toolbar/test` (code_module) --[PACKAGED_BY]--> `docker/fake-mailgun/Dockerfile` (container)
- `clients/admin-toolbar/test` (code_module) --[PACKAGED_BY]--> `docker/fake-upgrades/Dockerfile` (container)
- `clients/admin-toolbar/test` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.e2e` (container)
- `clients/admin-toolbar/test` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.runner` (container)
- `clients/announcement-bar` (code_module) --[BUILT_BY]--> `ci.yml#job_build_e2e_public_apps` (ci_job)
- `clients/announcement-bar` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.e2e` (container)
- `clients/announcement-bar/test` (code_module) --[PACKAGED_BY]--> `docker/fake-mailgun/Dockerfile` (container)
- `clients/announcement-bar/test` (code_module) --[PACKAGED_BY]--> `docker/fake-upgrades/Dockerfile` (container)
- `clients/announcement-bar/test` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.e2e` (container)
- `clients/announcement-bar/test` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.runner` (container)
- `clients/comments-ui` (code_module) --[BUILT_BY]--> `ci.yml#job_build_e2e_public_apps` (ci_job)
- `clients/comments-ui` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.e2e` (container)
- `clients/portal` (code_module) --[BUILT_BY]--> `ci.yml#job_build_e2e_public_apps` (ci_job)
- `clients/portal` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.e2e` (container)
- `clients/shade` (code_module) --[BUILT_BY]--> `shade-docs.yml#build` (ci_job)
- `clients/signup-form` (code_module) --[BUILT_BY]--> `ci.yml#job_build_e2e_public_apps` (ci_job)
- `clients/signup-form` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.e2e` (container)
- `clients/sodo-search` (code_module) --[BUILT_BY]--> `ci.yml#job_build_e2e_public_apps` (ci_job)
- `clients/sodo-search` (code_module) --[PACKAGED_BY]--> `e2e/Dockerfile.e2e` (container)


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
  pipeline_root(["TryGhost/Ghost (25 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Scheduled___Manual["Scheduled & Manual (10 workflows · 15 jobs)"]
    direction TB
    subgraph sg_wf_5_Nightly_Docker_Image["Nightly Docker Image (4 jobs)"]
      direction TB
      wf_5_Nightly_Docker_Image(["Trigger: Nightly Docker Image"]):::atlasWorkflow
      job_5_resolve["resolve"]:::atlasJob
      job_5_build_admin["build_admin"]:::atlasJob
      job_5_build["build"]:::atlasJob
      wf_5_Nightly_Docker_Image --> job_5_resolve
      job_5_resolve --> job_5_build_admin
      job_5_resolve --> job_5_build
      job_5_build_admin --> job_5_build
    end
    pipeline_root --> wf_5_Nightly_Docker_Image
    subgraph sg_wf_9_Koenig_Demo["Koenig Demo (2 jobs)"]
      direction TB
      wf_9_Koenig_Demo(["Trigger: Koenig Demo"]):::atlasWorkflow
      job_9_build["build"]:::atlasJob
      job_9_deploy["deploy"]:::atlasJob
      wf_9_Koenig_Demo --> job_9_build
      job_9_build --> job_9_deploy
    end
    pipeline_root --> wf_9_Koenig_Demo
    subgraph sg_wf_17_Shade_Docs["Shade Docs (2 jobs)"]
      direction TB
      wf_17_Shade_Docs(["Trigger: Shade Docs"]):::atlasWorkflow
      job_17_build["build"]:::atlasJob
      job_17_deploy["deploy"]:::atlasJob
      wf_17_Shade_Docs --> job_17_build
      job_17_build --> job_17_deploy
    end
    pipeline_root --> wf_17_Shade_Docs
  end
  subgraph sg_grp_1_Release___Deploy["Release & Deploy (7 workflows · 9 jobs)"]
    direction TB
    subgraph sg_wf_3_Create_release_branch["Create release branch (1 jobs)"]
      direction TB
      wf_3_Create_release_branch(["Trigger: Create release branch"]):::atlasWorkflow
      job_3_create_branch["create-branch"]:::atlasJob
      wf_3_Create_release_branch --> job_3_create_branch
    end
    pipeline_root --> wf_3_Create_release_branch
    subgraph sg_wf_13_Publish_Packages["Publish Packages (2 jobs)"]
      direction TB
      wf_13_Publish_Packages(["Trigger: Publish Packages"]):::atlasWorkflow
      job_13_publish["publish"]:::atlasJob
      job_13_notify_failure["notify_failure"]:::atlasJob
      wf_13_Publish_Packages --> job_13_publish
      job_13_publish --> job_13_notify_failure
    end
    pipeline_root --> wf_13_Publish_Packages
    subgraph sg_wf_15_Release["Release (2 jobs)"]
      direction TB
      wf_15_Release(["Trigger: Release"]):::atlasWorkflow
      job_15_check_recent_release["check-recent-release"]:::atlasJob
      job_15_release["release"]:::atlasJob
      wf_15_Release --> job_15_check_recent_release
      job_15_check_recent_release --> job_15_release
    end
    pipeline_root --> wf_15_Release
  end
  subgraph sg_grp_2_CI___Verification["CI & Verification (6 workflows · 45 jobs)"]
    direction TB
    subgraph sg_wf_0_CI["CI (36 jobs)"]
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
    subgraph sg_wf_21_Tinybird["Tinybird (4 jobs)"]
      direction TB
      wf_21_Tinybird(["Trigger: Tinybird"]):::atlasWorkflow
      job_21_changes["changes"]:::atlasJob
      wf_21_Tinybird --> job_21_changes
    end
    pipeline_root --> wf_21_Tinybird
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (2 workflows · 2 jobs)"]
    direction TB
    wf_18_Close_stale_i18n_PRs["Close stale i18n PRs (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_18_Close_stale_i18n_PRs
    wf_19_Close_stale_issues_and_PRs["Close stale issues and PRs (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_19_Close_stale_issues_and_PRs
  end
  wf_more["+15 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
