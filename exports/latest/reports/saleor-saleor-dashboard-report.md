---
title: Architecture — saleor/saleor-dashboard
description: Arc42 and Pipeline report for saleor/saleor-dashboard
---

# Repository Architecture Analysis: saleor/saleor-dashboard

## Metadata
- **SHA**: `70ce24d1388c092ab98191d0ae76c95861963bf9`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.04
- **avg_cyclomatic_complexity**: 2.71
- **component_count**: 3272
- **dead_code_count**: 29
- **dead_code_symbols**: 29 entry(ies)
- **duplication_pct**: 87.45
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 5149
- **fitness_passed**: False
- **fitness_violation_count**: 49
- **framework**: React (Vite)
- **import_edges**: 100 entry(ies)
- **loc**: 708143
- **max_cognitive_complexity**: 163
- **max_cyclomatic_complexity**: 98
- **sloc**: 557319
- **test_file_count**: 1126

# Architecture: saleor/saleor-dashboard

## Context
- **Repository**: `saleor/saleor-dashboard`
- **SHA**: `70ce24d1388c092ab98191d0ae76c95861963bf9`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: React (Vite)

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — saleor/saleor-dashboard
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["saleor/saleor-dashboard (3272 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (3263)"]
      direction TB
      dir_0_src["src (3263)"]:::atlasCategory
      sub_0_0_components["components (864)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_components
      sub_0_1_graphql["graphql (713)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_graphql
      sub_0_2_orders["orders (388)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_orders
      sub_0_more["+42 more submodules (1298)"]:::atlasMore
      dir_0_src --> sub_0_more
    end
    repo_root --> dir_0_src
    dir_1_e2e_legacy["e2e-legacy (3)"]:::atlasCategory
    repo_root --> dir_1_e2e_legacy
    dir_2_testUtils["testUtils (2)"]:::atlasCategory
    repo_root --> dir_2_testUtils
    dir_3__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_3__root_
    dir_4__devcontainer[".devcontainer (1)"]:::atlasCategory
    repo_root --> dir_4__devcontainer
    dir_other_modules["+2 more modules (2)"]:::atlasMore
    repo_root --> dir_other_modules
    sub_0_0_components -.->|"1457 deps"| sub_0_more
    sub_0_2_orders -.->|"347 deps"| sub_0_more
    sub_0_0_components -.->|"345 deps"| sub_0_2_orders
    sub_0_more -.->|"176 deps"| sub_0_0_components
    sub_0_more -.->|"72 deps"| sub_0_2_orders
    sub_0_2_orders -.->|"70 deps"| sub_0_0_components
    dir_2_testUtils -.->|"1 dep"| dir_1_e2e_legacy
    linkStyle 12 stroke:#ba1a1a,stroke-width:2px,stroke-dasharray: 5 5
```

## Component Details

Showing top 60 representative components out of 3272 across 7 module group(s):

- **Module `src`** (3263 components — UI_COMPONENT: 3261, DATA_ACCESS_LAYER: 2)
- **Module `e2e-legacy`** (3 components — SERVICE: 3)
- **Module `testUtils`** (2 components — UI_COMPONENT: 2)
- **Module `(root)`** (1 components — MODULE: 1)
- **Module `.devcontainer`** (1 components — module: 1)
- **Module `.featureFlags`** (1 components — UI_COMPONENT: 1)
- **Module `.github`** (1 components — MODULE: 1)

- **Datagrid** (`src/components/Datagrid/Datagrid.tsx`): UI_COMPONENT (deps: AppConnectionsCard, AppOverviewCard, AppPermissionsCard, AppWidgetCard, AssignListCard, AssignListRequiredMeta (+82 more))
- **Attributes** (`src/components/Attributes/Attributes.tsx`): UI_COMPONENT (deps: AppConnectionsCard, AppOverviewCard, AppPermissionsCard, AppWidgetCard, AssignListCard, AssignListRequiredMeta (+71 more))
- **MetadataCard** (`src/components/Metadata/MetadataCard.tsx`): UI_COMPONENT (deps: AppConnectionsCard, AppOverviewCard, AppPermissionsCard, AppWidgetCard, AssignListCard, AssignListRequiredMeta (+69 more))
- **MetadataLoadingCard** (`src/components/Metadata/MetadataLoadingCard.tsx`): UI_COMPONENT (deps: AppConnectionsCard, AppOverviewCard, AppPermissionsCard, AppWidgetCard, AssignListCard, AssignListRequiredMeta (+68 more))
- **Collapsed** (`src/components/Sidebar/menu/RailMenuItem.stories.tsx`): UI_COMPONENT (deps: AppWidgetExtensionItem, AttributeListItem, AvailabilityChannelItem, CategoryItem, ChannelAvailabilityItem, ChannelAvailabilityListItem (+34 more))
- **CollapsedWithDeprecationBanner** (`src/components/Sidebar/menu/RailMenuItem.stories.tsx`): UI_COMPONENT (deps: AppWidgetExtensionItem, AttributeListItem, AvailabilityChannelItem, CategoryItem, ChannelAvailabilityItem, ChannelAvailabilityListItem (+34 more))
- **Expanded** (`src/components/Sidebar/menu/RailMenuItem.stories.tsx`): UI_COMPONENT (deps: AppWidgetExtensionItem, AttributeListItem, AvailabilityChannelItem, CategoryItem, ChannelAvailabilityItem, ChannelAvailabilityListItem (+34 more))
- **ExpandedWithDeprecationBanner** (`src/components/Sidebar/menu/RailMenuItem.stories.tsx`): UI_COMPONENT (deps: AppWidgetExtensionItem, AttributeListItem, AvailabilityChannelItem, CategoryItem, ChannelAvailabilityItem, ChannelAvailabilityListItem (+34 more))
- **GroupWithOwnPage** (`src/components/Sidebar/menu/RailMenuItem.stories.tsx`): UI_COMPONENT (deps: AppWidgetExtensionItem, AttributeListItem, AvailabilityChannelItem, CategoryItem, ChannelAvailabilityItem, ChannelAvailabilityListItem (+34 more))
- **All** (`src/icons/IconShowcase.stories.tsx`): UI_COMPONENT (deps: AlertExclamationIcon, Attributes, AttributesIcon, CategoryProducts, ConfigurationIcon, ConfigurationModelingIcon (+28 more))
- **FeatureFlagsModal** (`src/components/Sidebar/user/FeatureFlagsModal/index.tsx`): UI_COMPONENT (deps: AttributeCreateFormContent, AttributeHeader, CommandContent, Content, ContextHeader, DeprecationBannerContent (+28 more))
- **Menu** (`src/components/Sidebar/menu/Menu.tsx`): UI_COMPONENT (deps: AppWidgetExtensionItem, AttributeListItem, AvailabilityChannelItem, CategoryItem, ChannelAvailabilityItem, ChannelAvailabilityListItem (+28 more))
- **Default** (`src/components/Sidebar/SidebarAppBar.stories.tsx`): UI_COMPONENT (deps: AppWidgetExtensionItem, AttributeListItem, AvailabilityChannelItem, CategoryItem, ChannelAvailabilityItem, ChannelAvailabilityListItem (+26 more))
- **WithoutSearchPermission** (`src/components/Sidebar/SidebarAppBar.stories.tsx`): UI_COMPONENT (deps: AppWidgetExtensionItem, AttributeListItem, AvailabilityChannelItem, CategoryItem, ChannelAvailabilityItem, ChannelAvailabilityListItem (+26 more))
- **SubmenuItems** (`src/components/Sidebar/menu/SubmenuItems.tsx`): UI_COMPONENT (deps: AppWidgetExtensionItem, AttributeListItem, AvailabilityChannelItem, CategoryItem, ChannelAvailabilityItem, ChannelAvailabilityListItem (+24 more))
- **CommandContent** (`src/components/NavigatorSearch/CommandContent.tsx`): UI_COMPONENT (deps: ADD_BY_LINK_LABEL, ADD_BY_LINK_PROMPT, ADD_EMBED_LABEL, ADD_EMBED_PROMPT, Actions, AppActions (+21 more))
- **LazyMetadataDialog** (`src/components/MetadataDialog/LazyMetadataDialog.tsx`): UI_COMPONENT (deps: AttributeMetadataDialog, CategoryMetadataDialog, ChannelMetadataDialog, CollectionMetadataDialog, CustomerMetadataDialog, CustomerTypeMetadataDialog (+20 more))
- **ShippingZoneDetailsPage** (`src/shipping/components/ShippingZoneDetailsPage/ShippingZoneDetailsPage.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AttributeDetailsTitle, CLOUD_PLUGIN_ID, CardTitle, ChannelDetailsTitle, CustomerDetailsTitle (+20 more))
- **Filters** (`src/components/ConditionalFilter/UI/Filters.tsx`): UI_COMPONENT (deps: ASSIGN_LIST_PREVIEW_COUNT, AssignListShowAllRow, AssignVariantLoadMoreRow, BasicAttributeRow, BulkPublishReviewRow, ChannelInventoryWarehouseRow (+18 more))
- **DiscountDetailsPage** (`src/discounts/components/DiscountDetailsPage/DiscountDetailsPage.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, CustomerDetailsTitle, CustomerTypeDetailsTitle (+17 more))
- **Sidebar** (`src/components/Sidebar/Sidebar.tsx`): UI_COMPONENT (deps: AttributeCreateFormContent, CommandContent, Content, DeprecationBannerContent, DeprecationBannerIcon, DetailPageContent (+17 more))
- **DiscountRules** (`src/discounts/components/DiscountRules/DiscountRules.tsx`): UI_COMPONENT (deps: AddButton, AppPermissionsDialogMessages, ConditionalAttributesFilterProvider, ConditionalCollectionFilterProvider, ConditionalCustomerFilterProvider, ConditionalDiscountFilterProvider (+16 more))
- **AppDetailsPage** (`src/extensions/views/EditManifestExtension/components/AppDetailsPage/AppDetailsPage.tsx`): UI_COMPONENT (deps: AppActionsMenu, AppManageTabs, AppPermissionsDialogMessages, AppWebhooksDisplay, AttributeHeader, ContextHeader (+15 more))
- **AvailabilityChannelItem** (`src/products/components/ProductDoctor/AvailabilityChannelItem.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AvailabilityCard, AvailableForPurchaseSection, ChannelAvailabilityCard, ChannelIcon, CollectionChannelAvailabilityCard (+15 more))
- **ContextHeader** (`src/components/Modal/ContextHeader.tsx`): UI_COMPONENT (deps: AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, Close, CustomerDetailsTitle, CustomerTypeDetailsTitle (+15 more))
- **Default** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **Empty** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **Header** (`src/components/Modal/Header.tsx`): UI_COMPONENT (deps: AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, Close, ContextHeader, CustomerDetailsTitle (+15 more))
- **Loading** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **Readonly** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **ShowEmptyDatagrid** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **WithColumnGroups** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **WithRowClick** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **WithoutMenuItems** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **WithoutRowMarkers** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **WithoutTopBorder** (`src/components/Datagrid/Datagrid.stories.tsx`): UI_COMPONENT (deps: AttributeListDatagrid, CategoryListDatagrid, CollectionListDatagrid, CustomerListDatagrid, Datagrid, DatagridChangeStateContext (+15 more))
- **AssignVariantDialogMulti** (`src/components/AssignVariantDialog/AssignVariantDialogMulti.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AssignPickerListEmptyState, AssignPickerListEmptyStateRow, AssignPickerListLoading, AssignPickerListLoadingRow, AssignVariantLoadMoreRow (+14 more))
- **CustomerDetailsPageLoading** (`src/customers/components/CustomerDetailsPage/CustomerDetailsPageLoading.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, CustomerDetailsTitle, CustomerOrders (+14 more))
- **OrderManualTransactionForm** (`src/orders/components/OrderManualTransactionForm/index.ts`): UI_COMPONENT (deps: CategoryDetailsForm, ChannelForm, CompanyAddressForm, CustomerEditForm, DescriptionField, DiscountCreateForm (+14 more))
- **PickerHeader** (`src/components/Modal/PickerHeader.tsx`): UI_COMPONENT (deps: AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, Close, CustomerDetailsTitle, CustomerTypeDetailsTitle (+14 more))
- **SidebarContent** (`src/components/Sidebar/Content.tsx`): UI_COMPONENT (deps: AppActionsMenu, AppDisabledInfo, DeprecationBanner, DiscountGeneralInfo, FailedInstallationInfo, InstallationPendingInfo (+14 more))
- **CustomerTypeDetailsPage** (`src/customerTypes/components/CustomerTypeDetailsPage/CustomerTypeDetailsPage.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, CustomerDetailsTitle, CustomerTypeDetailsPageLoading (+13 more))
- **Default** (`src/components/AppLayout/TopNav/TopNav.stories.tsx`): UI_COMPONENT (deps: CustomerSection, EmptyImage, EnvironmentHeader, ExtensionsSection, FeatureFlagsModal, OrderDraftDetails (+13 more))
- **LeftAligned** (`src/components/AppLayout/TopNav/TopNav.stories.tsx`): UI_COMPONENT (deps: CustomerSection, EmptyImage, EnvironmentHeader, ExtensionsSection, FeatureFlagsModal, OrderDraftDetails (+13 more))
- **MountingPoint** (`src/components/Sidebar/MountingPoint.tsx`): UI_COMPONENT (deps: AttributeCreateFormContent, CommandContent, Content, DeprecationBannerContent, DeprecationBannerIcon, DetailPageContent (+13 more))
- **ProductTypeDetailsPageLoading** (`src/productTypes/components/ProductTypeDetailsPage/ProductTypeDetailsPageLoading.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, CustomerDetailsTitle, CustomerTypeDetailsTitle (+13 more))
- **WithBackLink** (`src/components/AppLayout/TopNav/TopNav.stories.tsx`): UI_COMPONENT (deps: CustomerSection, EmptyImage, EnvironmentHeader, ExtensionsSection, FeatureFlagsModal, OrderDraftDetails (+13 more))
- **WithChildren** (`src/components/AppLayout/TopNav/TopNav.stories.tsx`): UI_COMPONENT (deps: CustomerSection, EmptyImage, EnvironmentHeader, ExtensionsSection, FeatureFlagsModal, OrderDraftDetails (+13 more))
- **WithDetailPageActions** (`src/components/AppLayout/TopNav/TopNav.stories.tsx`): UI_COMPONENT (deps: CustomerSection, EmptyImage, EnvironmentHeader, ExtensionsSection, FeatureFlagsModal, OrderDraftDetails (+13 more))
- **WithMenu** (`src/components/AppLayout/TopNav/TopNav.stories.tsx`): UI_COMPONENT (deps: CustomerSection, EmptyImage, EnvironmentHeader, ExtensionsSection, FeatureFlagsModal, OrderDraftDetails (+13 more))
- **WithSubtitle** (`src/components/AppLayout/TopNav/TopNav.stories.tsx`): UI_COMPONENT (deps: CustomerSection, EmptyImage, EnvironmentHeader, ExtensionsSection, FeatureFlagsModal, OrderDraftDetails (+13 more))
- **WithSubtitleTop** (`src/components/AppLayout/TopNav/TopNav.stories.tsx`): UI_COMPONENT (deps: CustomerSection, EmptyImage, EnvironmentHeader, ExtensionsSection, FeatureFlagsModal, OrderDraftDetails (+13 more))
- **WithoutBorder** (`src/components/AppLayout/TopNav/TopNav.stories.tsx`): UI_COMPONENT (deps: CustomerSection, EmptyImage, EnvironmentHeader, ExtensionsSection, FeatureFlagsModal, OrderDraftDetails (+13 more))
- **AttributePageLoading** (`src/attributes/components/AttributePage/AttributePageLoading.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, CustomerDetailsTitle, CustomerTypeDetailsTitle (+12 more))
- **CustomerTypeDetailsPageLoading** (`src/customerTypes/components/CustomerTypeDetailsPage/CustomerTypeDetailsPageLoading.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, CustomerDetailsTitle, CustomerTypeDetailsTitle (+12 more))
- **Default** (`src/components/Table/Table.stories.tsx`): UI_COMPONENT (deps: AssignableListCell, AssignableListLinkCell, AssignableListTable, MetadataCardTable, OrderDetailsRefundTable, OrderTransactionRefundTable (+12 more))
- **InsideResponsiveTable** (`src/components/Table/Table.stories.tsx`): UI_COMPONENT (deps: AssignableListCell, AssignableListLinkCell, AssignableListTable, MetadataCardTable, OrderDetailsRefundTable, OrderTransactionRefundTable (+12 more))
- **PageTypeDetailsPageLoading** (`src/modelTypes/components/PageTypeDetailsPage/PageTypeDetailsPageLoading.tsx`): UI_COMPONENT (deps: AppPermissionsDialogMessages, AttributeDetailsTitle, CardTitle, ChannelDetailsTitle, CustomerDetailsTitle, CustomerTypeDetailsTitle (+12 more))
- **SelectedRow** (`src/components/Table/Table.stories.tsx`): UI_COMPONENT (deps: AssignableListCell, AssignableListLinkCell, AssignableListTable, MetadataCardTable, OrderDetailsRefundTable, OrderTransactionRefundTable (+12 more))
- **OrderDetailsRefundLine** (`src/orders/components/OrderDetailsRefundTable/OrderDetailsRefundLine.tsx`): UI_COMPONENT (deps: ADD_BY_LINK_LABEL, ADD_BY_LINK_PROMPT, ADD_EMBED_LABEL, ADD_EMBED_PROMPT, CLOUD_PLUGIN_ID, EMBED_TITLE (+11 more))

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (31.20/100)
- **Technical Debt Score**: 68.80
- **Estimated Remediation Effort**: 481.94h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 30.00 | 0.20 | avg_cc=2.71, max_cc=98, duplication=87.45%, dead_code=29 |
| Dependency Health | `A` | 98.03 | 0.15 | dependencies=2102, outdated=0, vulnerable=83, has_lockfile=True |
| Maintainability | `F` | 0.00 | 0.15 | avg_cognitive=2.04, max_cognitive=163, fitness_violations=49, oversized_files=12 |
| Pipeline Health | `F` | 0.00 | 0.15 | workflows=27, operational_antipatterns=70, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=216, secrets=0, pipeline_security_findings=17 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AddCustomExtension -> PermissionCheckbox -> AddCustomExtension)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataCard -> MetadataLoadingCard -> OrderFulfillmentCard -> CancelButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataCard -> MetadataLoadingCard -> OrderFulfillmentCard -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataCard -> MetadataLoadingCard -> OrderFulfillmentCard -> DeleteButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataCard -> OrderFulfillmentCard -> CancelButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataCard -> OrderFulfillmentCard -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataCard -> OrderFulfillmentCard -> DeleteButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataLoadingCard -> MetadataCard -> OrderFulfillmentCard -> CancelButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataLoadingCard -> MetadataCard -> OrderFulfillmentCard -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataLoadingCard -> MetadataCard -> OrderFulfillmentCard -> DeleteButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataLoadingCard -> OrderFulfillmentCard -> CancelButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataLoadingCard -> OrderFulfillmentCard -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> MetadataLoadingCard -> OrderFulfillmentCard -> DeleteButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> OrderFulfillmentCard -> CancelButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> OrderFulfillmentCard -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Attributes -> OrderFulfillmentCard -> DeleteButton -> ConfirmButton -> Root -> Filters -> DropdownRow -> Attributes)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AvailabilityCard -> AvailabilityChannelItem -> AvailabilityCard)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (AvailabilityChannelItem -> PublicApiVerificationBadge -> AvailabilityChannelItem)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ChannelForm -> ChannelOrdersSection -> ChannelForm)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ChannelForm -> ChannelPaymentsCheckoutSection -> ChannelForm)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (DescriptionField -> ManualTransactionContext -> OrderManualTransactionForm -> DescriptionField)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ErrorText -> ManualTransactionContext -> OrderManualTransactionForm -> ErrorText)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Filters -> Root -> Filters)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Filters -> RowComponent -> RightOperator -> ProductReferenceMultiselect -> Root -> Filters)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Filters -> RowComponent -> RightOperator -> Root -> Filters)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Filters -> RowComponent -> RightOperator -> SwatchAttributeMultiselect -> Root -> Filters)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Filters -> RowComponent -> RightOperator -> VariantReferenceMultiselect -> Root -> Filters)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Filters -> RowComponent -> Root -> Filters)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (Form -> ManualTransactionContext -> OrderManualTransactionForm -> Form)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ItemGroup -> SubmenuItems -> MenuItem -> ItemGroup)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ManualTransactionContext -> OrderManualTransactionForm -> ManualTransactionContext)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ManualTransactionContext -> OrderManualTransactionForm -> PriceInputField -> ManualTransactionContext)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ManualTransactionContext -> OrderManualTransactionForm -> PspReferenceField -> ManualTransactionContext)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (ManualTransactionContext -> OrderManualTransactionForm -> SubmitButton -> ManualTransactionContext)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (MetadataCard -> MetadataLoadingCard -> MetadataCard)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (MountingPoint -> SidebarContent -> MountingPoint)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (OrderCardTitle -> StatusIndicator -> OrderCardTitle)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (PluginSettings -> PluginsDetailsPage -> PluginSettings)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (RailGroup -> SubmenuItems -> RailMenuItem -> RailGroup)
- **[HIGH] `ATRUSS-ARCH-004` (CIRCULAR_DEPENDENCY)**: Circular dependency detected between architectural components. (SavebarRoot -> Spacer -> SavebarRoot)
- ... (+9 more fitness violations)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 2102 | **Vulnerabilities**: 216 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22p9-wv53-3rq4`** `linkify-it` `3.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `5.1.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `8.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-253c-mchw-3w2r`** `markdown-it` `12.3.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2m5v-pch6-74hx`** `undici` `5.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2mjp-6q6p-2qxm`** `undici` `5.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2xp8-p559-r942`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-35p6-xmwp-9g52`** `undici` `5.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `7.5.10` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-37g9-w4hg-h9qr`** `ws` `8.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `13.0.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3g3m-2fjr-6pw4`** `glob` `9.3.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `5.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434m-5hcj-pxf3`** `@graphql-tools/executor-legacy-ws` `1.1.25` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `1.10.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4992-7rv2-5pvq`** `undici` `5.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.15.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.15.2` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.30.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4p3w-j4w9-5jqw`** `moment` `2.30.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x64-245j-54h4`** `css-what` `6.2.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-55q2-fjhq-7xh7`** `dompurify` `3.4.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-55q2-fjhq-7xh7`** `dompurify` `3.4.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `7.3.5` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@actions/core` `1.11.1` (npm, `.github/scripts/pnpm-lock.yaml`)
- `@actions/core` `1.9.1` (npm, `.github/scripts/package.json`)
- `@apollo/client` `3.14.0` (npm, `pnpm-lock.yaml`)
- `@apollo/client` `3.4.17` (npm, `package.json`)
- `@apollo/client` `3.4.17` (npm, `pnpm-lock.yaml`)
- `@changesets/changelog-github` `0.6.0` (npm, `package.json`)
- `@changesets/changelog-github` `0.6.0` (npm, `pnpm-lock.yaml`)
- `@changesets/cli` `2.31.0` (npm, `package.json`)
- `@changesets/cli` `2.31.0` (npm, `pnpm-lock.yaml`)
- `@dnd-kit/core` `6.3.1` (npm, `package.json`)
- `@dnd-kit/core` `6.3.1` (npm, `pnpm-lock.yaml`)
- `@dnd-kit/modifiers` `9.0.0` (npm, `package.json`)
- `@dnd-kit/modifiers` `9.0.0` (npm, `pnpm-lock.yaml`)
- `@dnd-kit/sortable` `10.0.0` (npm, `package.json`)
- `@dnd-kit/sortable` `10.0.0` (npm, `pnpm-lock.yaml`)
- `@dnd-kit/utilities` `3.2.2` (npm, `package.json`)
- `@dnd-kit/utilities` `3.2.2` (npm, `pnpm-lock.yaml`)
- `@editorjs/editorjs` `2.31.7` (npm, `package.json`)
- `@editorjs/editorjs` `2.31.7` (npm, `pnpm-lock.yaml`)
- `@editorjs/embed` `2.7.6` (npm, `package.json`)
- `@editorjs/embed` `2.7.6` (npm, `pnpm-lock.yaml`)
- `@editorjs/header` `2.8.8` (npm, `package.json`)
- `@editorjs/header` `2.8.8` (npm, `pnpm-lock.yaml`)
- `@editorjs/image` `2.10.3` (npm, `package.json`)
- `@editorjs/image` `2.10.3` (npm, `pnpm-lock.yaml`)
- `@editorjs/list` `2.0.8` (npm, `package.json`)
- `@editorjs/list` `2.0.8` (npm, `pnpm-lock.yaml`)
- `@editorjs/paragraph` `2.11.7` (npm, `package.json`)
- `@editorjs/paragraph` `2.11.7` (npm, `pnpm-lock.yaml`)
- `@editorjs/quote` `2.7.6` (npm, `package.json`)
- ... (+2072 more dependencies)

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
        mod_d95ad006_2f9a_4883_901a_a70d53c1901e["d95ad006-2f9a-4883-901a-a70d53c1901e"]:::atlasCategory
        mod_e2e["e2e"]:::atlasCategory
        mod_scripts["scripts"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art__devcontainer_Dockerfile[".devcontainer/Dockerfile"]:::atlasWorkflow
        art__devcontainer_docker_compose_yaml[".devcontainer/docker-compose.yaml"]:::atlasWorkflow
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_automation_tests_on_repository_dispatch_yml_extract_version["automation-tests-on-repository-dispatch.yml#extract-version"]:::atlasJob
        job_deploy_cloud_yaml_deploy["deploy-cloud.yaml#deploy"]:::atlasJob
        job_deploy_dev_yaml_build["deploy-dev.yaml#build"]:::atlasJob
        job_deploy_master_staging_yaml_deploy["deploy-master-staging.yaml#deploy"]:::atlasJob
        job_deploy_staging_and_prepare_release_yaml_deploy["deploy-staging-and-prepare-release.yaml#deploy"]:::atlasJob
        job_e2e_local_yml_e2e["e2e-local.yml#e2e"]:::atlasJob
        job_e2e_local_yml_summarize_failure["e2e-local.yml#summarize-failure"]:::atlasJob
        job_pr_automation_yml_deploy["pr-automation.yml#deploy"]:::atlasJob
        job_test_env_cleanup_yml_cleanup["test-env-cleanup.yml#cleanup"]:::atlasJob
    end
    subgraph runtime_envs["Runtime Environments"]
        env_aws["aws"]:::atlasTarget
        env_deploy_cloud["deploy-cloud"]:::atlasTarget
        env_deploy_staging["deploy-staging"]:::atlasTarget
    end
    job_deploy_cloud_yaml_deploy -->|DEPLOYS_TO| env_aws
    job_deploy_cloud_yaml_deploy -->|DEPLOYS_TO| env_deploy_cloud
    job_deploy_dev_yaml_build -->|DEPLOYS_TO| env_aws
    job_deploy_master_staging_yaml_deploy -->|DEPLOYS_TO| env_aws
    job_deploy_master_staging_yaml_deploy -->|DEPLOYS_TO| env_deploy_staging
    job_deploy_staging_and_prepare_release_yaml_deploy -->|DEPLOYS_TO| env_aws
    job_deploy_staging_and_prepare_release_yaml_deploy -->|DEPLOYS_TO| env_deploy_staging
    job_pr_automation_yml_deploy -->|DEPLOYS_TO| env_aws
    job_test_env_cleanup_yml_cleanup -->|DEPLOYS_TO| env_aws
    mod__devcontainer -->|PACKAGED_BY| art__devcontainer_Dockerfile
    mod__devcontainer -->|PACKAGED_BY| art__devcontainer_docker_compose_yaml
    mod__github_scripts -->|BUILT_BY| job_automation_tests_on_repository_dispatch_yml_extract_version
    mod__github_scripts -->|PACKAGED_BY| art__devcontainer_Dockerfile
    mod__github_scripts -->|PACKAGED_BY| art__devcontainer_docker_compose_yaml
    mod__github_scripts -->|PACKAGED_BY| art_Dockerfile
    mod_d95ad006_2f9a_4883_901a_a70d53c1901e -->|PACKAGED_BY| art_Dockerfile
    mod_e2e -->|BUILT_BY| job_e2e_local_yml_e2e
    mod_e2e -->|BUILT_BY| job_e2e_local_yml_summarize_failure
    mod_scripts -->|BUILT_BY| job_automation_tests_on_repository_dispatch_yml_extract_version
    mod_scripts -->|PACKAGED_BY| art__devcontainer_Dockerfile
    mod_scripts -->|PACKAGED_BY| art__devcontainer_docker_compose_yaml
    mod_scripts -->|PACKAGED_BY| art_Dockerfile
```

- `deploy-cloud.yaml#deploy` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `deploy-cloud.yaml#deploy` (ci_job) --[DEPLOYS_TO]--> `deploy-cloud` (environment)
- `deploy-dev.yaml#build` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `deploy-master-staging.yaml#deploy` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `deploy-master-staging.yaml#deploy` (ci_job) --[DEPLOYS_TO]--> `deploy-staging` (environment)
- `deploy-staging-and-prepare-release.yaml#deploy` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `deploy-staging-and-prepare-release.yaml#deploy` (ci_job) --[DEPLOYS_TO]--> `deploy-staging` (environment)
- `pr-automation.yml#deploy` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `test-env-cleanup.yml#cleanup` (ci_job) --[DEPLOYS_TO]--> `aws` (environment)
- `.devcontainer` (code_module) --[PACKAGED_BY]--> `.devcontainer/Dockerfile` (container)
- `.devcontainer` (code_module) --[PACKAGED_BY]--> `.devcontainer/docker-compose.yaml` (container)
- `.github/scripts` (code_module) --[BUILT_BY]--> `automation-tests-on-repository-dispatch.yml#extract-version` (ci_job)
- `.github/scripts` (code_module) --[PACKAGED_BY]--> `.devcontainer/Dockerfile` (container)
- `.github/scripts` (code_module) --[PACKAGED_BY]--> `.devcontainer/docker-compose.yaml` (container)
- `.github/scripts` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `d95ad006-2f9a-4883-901a-a70d53c1901e` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `e2e` (code_module) --[BUILT_BY]--> `e2e-local.yml#e2e` (ci_job)
- `e2e` (code_module) --[BUILT_BY]--> `e2e-local.yml#summarize-failure` (ci_job)
- `scripts` (code_module) --[BUILT_BY]--> `automation-tests-on-repository-dispatch.yml#extract-version` (ci_job)
- `scripts` (code_module) --[PACKAGED_BY]--> `.devcontainer/Dockerfile` (container)
- `scripts` (code_module) --[PACKAGED_BY]--> `.devcontainer/docker-compose.yaml` (container)
- `scripts` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — saleor/saleor-dashboard
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["saleor/saleor-dashboard (27 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (11 workflows · 34 jobs)"]
    direction TB
    subgraph sg_wf_6_Create_Draft_Release["Create Draft Release (4 jobs)"]
      direction TB
      wf_6_Create_Draft_Release(["Trigger: Create Draft Release"]):::atlasWorkflow
      job_6_prepare_draft_release["prepare-draft-release"]:::atlasJob
      job_6_create_draft_release["create-draft-release"]:::atlasJob
      job_6_load_failure_secrets["load-failure-secrets"]:::atlasJob
      wf_6_Create_Draft_Release --> job_6_prepare_draft_release
      job_6_prepare_draft_release --> job_6_create_draft_release
      job_6_create_draft_release --> job_6_load_failure_secrets
    end
    pipeline_root --> wf_6_Create_Draft_Release
    subgraph sg_wf_11_Deploy_Dashboard_to_staging["Deploy Dashboard to staging (7 jobs)"]
      direction TB
      wf_11_Deploy_Dashboard_to_staging(["Trigger: Deploy Dashboard to staging"]):::atlasWorkflow
      job_11_prepare_release["prepare-release"]:::atlasJob
      job_11_prepare_build["prepare-build"]:::atlasJob
      job_11_build["build"]:::atlasJob
      wf_11_Deploy_Dashboard_to_staging --> job_11_prepare_release
      job_11_prepare_release --> job_11_prepare_build
      job_11_prepare_build --> job_11_build
      job_11_prepare_release --> job_11_build
    end
    pipeline_root --> wf_11_Deploy_Dashboard_to_staging
    subgraph sg_wf_22_Publish_container_image["Publish container image (5 jobs)"]
      direction TB
      wf_22_Publish_container_image(["Trigger: Publish container image"]):::atlasWorkflow
      job_22_prepare_variables["prepare-variables"]:::atlasJob
      job_22_build_push["build-push"]:::atlasJob
      job_22_summary["summary"]:::atlasJob
      wf_22_Publish_container_image --> job_22_prepare_variables
      job_22_prepare_variables --> job_22_build_push
      job_22_prepare_variables --> job_22_summary
      job_22_build_push --> job_22_summary
    end
    pipeline_root --> wf_22_Publish_container_image
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (9 workflows · 16 jobs)"]
    direction TB
    subgraph sg_wf_1_Execute_automation_tests["Execute automation tests (3 jobs)"]
      direction TB
      wf_1_Execute_automation_tests(["Trigger: Execute automation tests"]):::atlasWorkflow
      job_1_extract_version["extract-version"]:::atlasJob
      job_1_run_tests_on_release["run-tests-on-release"]:::atlasJob
      job_1_add_comment_to_release_pr["add-comment-to-release-pr"]:::atlasJob
      wf_1_Execute_automation_tests --> job_1_extract_version
      job_1_extract_version --> job_1_run_tests_on_release
      job_1_run_tests_on_release --> job_1_add_comment_to_release_pr
    end
    pipeline_root --> wf_1_Execute_automation_tests
    subgraph sg_wf_7_MacawUI_migration["MacawUI migration (2 jobs)"]
      direction TB
      wf_7_MacawUI_migration(["Trigger: MacawUI migration"]):::atlasWorkflow
      job_7_current_state["current_state"]:::atlasJob
      job_7_check_migation_status["check_migation_status"]:::atlasJob
      wf_7_MacawUI_migration --> job_7_current_state
      job_7_current_state --> job_7_check_migation_status
    end
    pipeline_root --> wf_7_MacawUI_migration
    subgraph sg_wf_17_QA["QA (5 jobs)"]
      direction TB
      wf_17_QA(["Trigger: QA"]):::atlasWorkflow
      job_17_tsc_and_linters["tsc-and-linters"]:::atlasJob
      job_17_jest_tests["jest-tests"]:::atlasJob
      wf_17_QA --> job_17_tsc_and_linters
      wf_17_QA --> job_17_jest_tests
    end
    pipeline_root --> wf_17_QA
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (5 workflows · 16 jobs)"]
    direction TB
    wf_12_E2E__local_stack_["E2E (local stack) (3 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_12_E2E__local_stack_
    wf_19_PR_automation["PR automation (7 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_19_PR_automation
  end
  subgraph sg_grp_3_Automation___Other["Automation & Other (1 workflows · 1 jobs)"]
    direction TB
    wf_14_Notify_Discord_on_Help_Wanted_Issue["Notify Discord on Help Wanted Issue (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_14_Notify_Discord_on_Help_Wanted_Issue
  end
  subgraph sg_grp_4_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    wf_5_CodeQL_Advanced["CodeQL Advanced (1 jobs)"]:::atlasWorkflow
    pipeline_root --> wf_5_CodeQL_Advanced
  end
  wf_more["+17 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
