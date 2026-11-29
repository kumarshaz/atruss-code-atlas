---
title: Architecture — medusajs/b2b-starter
description: Arc42 and Pipeline report for medusajs/b2b-starter
---

# Repository Architecture Analysis: medusajs/b2b-starter

## Metadata
- **SHA**: `165774d8bba36e96a93a45ba56a95c44647de861`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.05
- **avg_cyclomatic_complexity**: 2.83
- **component_count**: 151
- **dead_code_count**: 3
- **dead_code_symbols**: 3 entry(ies)
- **duplication_pct**: 79.02
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 626
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 38478
- **max_cognitive_complexity**: 56
- **max_cyclomatic_complexity**: 43
- **sloc**: 34033
- **test_file_count**: 3

# Architecture: medusajs/b2b-starter

## Context
- **Repository**: `medusajs/b2b-starter`
- **SHA**: `165774d8bba36e96a93a45ba56a95c44647de861`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — medusajs/b2b-starter
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["medusajs/b2b-starter (151 components)"]):::atlasRoot
    subgraph sg_dir_0_apps["apps (150)"]
      direction TB
      dir_0_apps["apps (150)"]:::atlasCategory
      sub_0_0_backend["backend (93)"]:::atlasWorkflow
      dir_0_apps --> sub_0_0_backend
      sub_0_1_storefront["storefront (57)"]:::atlasWorkflow
      dir_0_apps --> sub_0_1_storefront
    end
    repo_root --> dir_0_apps
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
    sub_0_0_backend -.->|"42 deps"| sub_0_1_storefront
```

## Component Details

Showing top 60 representative components out of 151 across 2 module group(s):

- **Module `apps`** (150 components — UI_COMPONENT: 113, API_ROUTE: 32, SERVICE: 3)
- **Module `(root)`** (1 components — MODULE: 1)

- **CompanyActionsMenu** (`apps/backend/src/admin/routes/companies/components/company-actions-menu.tsx`): UI_COMPONENT (deps: API_[customerGroupId]_route, API_[employeeId]_route, API_[id]_route, API_accept_route, API_api_index, API_approval-settings_route (+113 more))
- **RouteFocusModal** (`apps/backend/src/admin/components/common/modals/route-focus-modal/route-focus-modal.tsx`): UI_COMPONENT (deps: RouteModalForm, RouteModalProvider, StackedModalProvider)
- **ManageItemsSection** (`apps/backend/src/admin/routes/quotes/components/quote-manage/manage-items-section.tsx`): UI_COMPONENT (deps: ManageItemsTable, RouteFocusModal)
- **ManageQuoteForm** (`apps/backend/src/admin/routes/quotes/components/quote-manage/manage-quote-form.tsx`): UI_COMPONENT (deps: ManageItemsSection, RouteFocusModal)
- **ManageQuoteFormSchema** (`apps/backend/src/admin/routes/quotes/components/quote-manage/manage-quote-form.tsx`): UI_COMPONENT (deps: ManageItemsSection, RouteFocusModal)
- **AmountCell** (`apps/backend/src/admin/components/common/table/table-cells/amount-cell.tsx`): UI_COMPONENT (deps: PlaceholderCell)
- **CompanyCreateDrawer** (`apps/backend/src/admin/routes/companies/components/company-create-drawer.tsx`): UI_COMPONENT (deps: CompanyForm)
- **CompanyUpdateDrawer** (`apps/backend/src/admin/routes/companies/components/company-update-drawer.tsx`): UI_COMPONENT (deps: CompanyForm)
- **DateCell** (`apps/backend/src/admin/components/common/table/table-cells/date-cell.tsx`): UI_COMPONENT (deps: PlaceholderCell)
- **DateHeader** (`apps/backend/src/admin/components/common/table/table-cells/date-cell.tsx`): UI_COMPONENT (deps: PlaceholderCell)
- **EmployeeCreateDrawer** (`apps/backend/src/admin/routes/companies/components/employees/employees-create-drawer.tsx`): UI_COMPONENT (deps: EmployeesCreateForm)
- **ProductCell** (`apps/backend/src/admin/components/common/table/table-cells/product-cell.tsx`): UI_COMPONENT (deps: Thumbnail)
- **ProductHeader** (`apps/backend/src/admin/components/common/table/table-cells/product-cell.tsx`): UI_COMPONENT (deps: Thumbnail)
- **QuoteDetailsHeader** (`apps/backend/src/admin/routes/quotes/components/quote-details/quote-details-header.tsx`): UI_COMPONENT (deps: QuoteStatusBadge)
- **RouteModalProvider** (`apps/backend/src/admin/components/common/modals/route-focus-modal/route-modal-provider.tsx`): UI_COMPONENT (deps: RouteModalProviderContext)
- **StackedModalProvider** (`apps/backend/src/admin/components/common/modals/route-focus-modal/stacked-modal-provider.tsx`): UI_COMPONENT (deps: StackedModalContext)
- **TextCell** (`apps/backend/src/admin/components/common/table/table-cells/text-cell.tsx`): UI_COMPONENT (deps: PlaceholderCell)
- **TextHeader** (`apps/backend/src/admin/components/common/table/table-cells/text-cell.tsx`): UI_COMPONENT (deps: PlaceholderCell)
- **@b2b-starter/backend** (`apps/backend/package.json`): MODULE
- **@b2b-starter/storefront** (`apps/storefront/package.json`): MODULE
- **API_[customerGroupId]_route** (`apps/backend/src/api/admin/companies/[id]/customer-group/[customerGroupId]/route.ts`): API_ROUTE
- **API_[employeeId]_route** (`apps/backend/src/api/admin/companies/[id]/employees/[employeeId]/route.ts`): API_ROUTE
- **API_[employeeId]_route** (`apps/backend/src/api/store/companies/[id]/employees/[employeeId]/route.ts`): API_ROUTE
- **API_[id]_route** (`apps/backend/src/api/admin/approvals/[id]/route.ts`): API_ROUTE
- **API_[id]_route** (`apps/backend/src/api/admin/companies/[id]/route.ts`): API_ROUTE
- **API_[id]_route** (`apps/backend/src/api/admin/quotes/[id]/route.ts`): API_ROUTE
- **API_[id]_route** (`apps/backend/src/api/store/approvals/[id]/route.ts`): API_ROUTE
- **API_[id]_route** (`apps/backend/src/api/store/companies/[id]/route.ts`): API_ROUTE
- **API_[id]_route** (`apps/backend/src/api/store/quotes/[id]/route.ts`): API_ROUTE
- **API_accept_route** (`apps/backend/src/api/store/quotes/[id]/accept/route.ts`): API_ROUTE
- **API_api_index** (`apps/backend/src/admin/hooks/api/index.ts`): API_ROUTE
- **API_approval-settings_route** (`apps/backend/src/api/admin/companies/[id]/approval-settings/route.ts`): API_ROUTE
- **API_approval-settings_route** (`apps/backend/src/api/store/companies/[id]/approval-settings/route.ts`): API_ROUTE
- **API_approvals_route** (`apps/backend/src/api/admin/approvals/route.ts`): API_ROUTE
- **API_approvals_route** (`apps/backend/src/api/store/approvals/route.ts`): API_ROUTE
- **API_approvals_route** (`apps/backend/src/api/store/carts/[id]/approvals/route.ts`): API_ROUTE
- **API_bulk_route** (`apps/backend/src/api/store/carts/[id]/line-items/bulk/route.ts`): API_ROUTE
- **API_companies_route** (`apps/backend/src/api/admin/companies/route.ts`): API_ROUTE
- **API_companies_route** (`apps/backend/src/api/store/companies/route.ts`): API_ROUTE
- **API_customer-group_route** (`apps/backend/src/api/admin/companies/[id]/customer-group/route.ts`): API_ROUTE
- **API_employees_route** (`apps/backend/src/api/admin/companies/[id]/employees/route.ts`): API_ROUTE
- **API_employees_route** (`apps/backend/src/api/store/companies/[id]/employees/route.ts`): API_ROUTE
- **API_messages_route** (`apps/backend/src/api/admin/quotes/[id]/messages/route.ts`): API_ROUTE
- **API_messages_route** (`apps/backend/src/api/store/quotes/[id]/messages/route.ts`): API_ROUTE
- **API_payment-return_route** (`apps/storefront/src/app/api/payment-return/route.ts`): API_ROUTE
- **API_preview_route** (`apps/backend/src/api/store/quotes/[id]/preview/route.ts`): API_ROUTE
- **API_prices_route** (`apps/backend/src/api/store/free-shipping/prices/route.ts`): API_ROUTE
- **API_quotes_route** (`apps/backend/src/api/admin/quotes/route.ts`): API_ROUTE
- **API_quotes_route** (`apps/backend/src/api/store/quotes/route.ts`): API_ROUTE
- **API_reject_route** (`apps/backend/src/api/admin/quotes/[id]/reject/route.ts`): API_ROUTE
- **API_reject_route** (`apps/backend/src/api/store/quotes/[id]/reject/route.ts`): API_ROUTE
- **API_send_route** (`apps/backend/src/api/admin/quotes/[id]/send/route.ts`): API_ROUTE
- **AccountButton** (`apps/storefront/src/modules/account/components/account-button/index.tsx`): UI_COMPONENT
- **ActionMenu** (`apps/backend/src/admin/components/common/action-menu.tsx`): UI_COMPONENT
- **AmountCell** (`apps/storefront/src/modules/common/components/amount-cell/index.tsx`): UI_COMPONENT
- **ApprovalActions** (`apps/backend/src/admin/routes/approvals/components/approval-actions.tsx`): UI_COMPONENT
- **ApprovalModuleService** (`apps/backend/src/modules/approval/service.ts`): SERVICE
- **ApprovalsTable** (`apps/backend/src/admin/routes/approvals/components/approvals-table.tsx`): UI_COMPONENT
- **CartButton** (`apps/storefront/src/modules/cart/components/cart-button/index.tsx`): UI_COMPONENT
- **CartProvider** (`apps/storefront/src/lib/context/cart-context.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (55.71/100)
- **Technical Debt Score**: 44.29
- **Estimated Remediation Effort**: 144.13h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 44.00 | 0.20 | avg_cc=2.83, max_cc=43, duplication=79.02%, dead_code=3 |
| Dependency Health | `A` | 98.71 | 0.15 | dependencies=1824, outdated=0, vulnerable=47, has_lockfile=True |
| Maintainability | `F` | 47.00 | 0.15 | avg_cognitive=2.05, max_cognitive=56, fitness_violations=3, oversized_files=2 |
| Pipeline Health | `A` | 97.00 | 0.15 | workflows=1, operational_antipatterns=1, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=107, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (79.02) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (56.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (43.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@b2b-starter/backend** (`apps/backend`, react_ts_js, pnpm)
- **@b2b-starter/storefront** (`apps/storefront`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1824 | **Vulnerabilities**: 107 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.17.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2pr8-phx7-x9h3`** `protobufjs` `7.5.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.16` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-333x-w4r6-6crp`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3qcw-2rhx-2726`** `turbo` `2.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3qcw-2rhx-2726`** `turbo` `2.6.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4c8g-83qw-93j6`** `fast-uri` `3.1.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.15.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4vvj-4cpr-p986`** `webpack` `5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.17.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.28.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5c6j-r48x-rmvq`** `serialize-javascript` `6.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `3.14.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-62ch-8vmq-8xm7`** `figlet` `1.9.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-66ff-xgx4-vchm`** `protobufjs` `7.5.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-673q-mjm6-r5xr`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-673q-mjm6-r5xr`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-685m-2w69-288q`** `protobufjs` `7.5.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6pq8-jhm2-2vcw`** `qs` `6.15.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73rr-hh4g-fpgx`** `diff` `4.0.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.28.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-75px-5xx7-5xc7`** `protobufjs` `7.5.4` (fixed: `none`, UNREACHABLE_DORMANT)

### Inventory Sample
- `@adyen/adyen-web` `6.46.0` (npm, `apps/storefront/package.json`)
- `@adyen/adyen-web` `6.48.0` (npm, `pnpm-lock.yaml`)
- `@babel/core` `7.17.5` (npm, `apps/storefront/package.json`)
- `@babel/core` `7.28.5` (npm, `pnpm-lock.yaml`)
- `@babel/core` `7.29.7` (npm, `pnpm-lock.yaml`)
- `@headlessui/react` `2.2.0` (npm, `apps/storefront/package.json`)
- `@headlessui/react` `2.2.9` (npm, `pnpm-lock.yaml`)
- `@hookform/resolvers` `5.5.7` (npm, `apps/backend/package.json`)
- `@hookform/resolvers` `5.5.7` (npm, `apps/storefront/package.json`)
- `@hookform/resolvers` `5.5.7` (npm, `pnpm-lock.yaml`)
- `@hookform/resolvers` `6.0.0` (npm, `pnpm-lock.yaml`)
- `@medusajs/admin-sdk` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/admin-sdk` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/admin-shared` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/admin-shared` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/cli` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/cli` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/dashboard` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/dashboard` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/eslint-plugin` `2.23.1` (npm, `package.json`)
- `@medusajs/eslint-plugin` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/framework` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/framework` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/icons` `2.23.0` (npm, `pnpm-lock.yaml`)
- `@medusajs/icons` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/icons` `2.23.1` (npm, `apps/storefront/package.json`)
- `@medusajs/icons` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/instantsearch-adapter` `2.23.1` (npm, `apps/storefront/package.json`)
- `@medusajs/instantsearch-adapter` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/js-sdk` `2.23.1` (npm, `apps/backend/package.json`)
- ... (+1794 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — medusajs/b2b-starter
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  subgraph Update_Medusa_0["Update Medusa"]
    direction TB
    0_update["update"]:::atlasJob
  end
```
