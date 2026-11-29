---
title: Architecture — medusajs/dtc-starter
description: Arc42 and Pipeline report for medusajs/dtc-starter
---

# Repository Architecture Analysis: medusajs/dtc-starter

## Metadata
- **SHA**: `2e5004fbb3e053869566f093532aac65a6797fbc`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.6
- **avg_cyclomatic_complexity**: 3.3
- **component_count**: 48
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 71.7
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 290
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 20696
- **max_cognitive_complexity**: 46
- **max_cyclomatic_complexity**: 35
- **sloc**: 18116

# Architecture: medusajs/dtc-starter

## Context
- **Repository**: `medusajs/dtc-starter`
- **SHA**: `2e5004fbb3e053869566f093532aac65a6797fbc`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — medusajs/dtc-starter
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["medusajs/dtc-starter (48 components)"]):::atlasRoot
    subgraph sg_dir_0_apps["apps (47)"]
      direction TB
      dir_0_apps["apps (47)"]:::atlasCategory
      sub_0_0_storefront["storefront (44)"]:::atlasWorkflow
      dir_0_apps --> sub_0_0_storefront
      sub_0_1_backend["backend (3)"]:::atlasWorkflow
      dir_0_apps --> sub_0_1_backend
    end
    repo_root --> dir_0_apps
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
```

## Component Details
- **@dtc/backend** (`apps/backend/package.json`): MODULE
- **@dtc/storefront** (`apps/storefront/package.json`): MODULE
- **dtc-starter-monorepo** (`package.json`): MODULE
- **API_custom_route** (`apps/backend/src/api/admin/custom/route.ts`): API_ROUTE
- **API_custom_route** (`apps/backend/src/api/store/custom/route.ts`): API_ROUTE
- **RootLayout** (`apps/storefront/src/app/layout.tsx`): UI_COMPONENT
- **NotFound** (`apps/storefront/src/app/not-found.tsx`): UI_COMPONENT
- **CheckoutLayout** (`apps/storefront/src/app/[countryCode]/(checkout)/layout.tsx`): UI_COMPONENT
- **NotFound** (`apps/storefront/src/app/[countryCode]/(main)/not-found.tsx`): UI_COMPONENT
- **Loading** (`apps/storefront/src/app/[countryCode]/(main)/account/loading.tsx`): UI_COMPONENT
- **Default** (`apps/storefront/src/app/[countryCode]/(main)/account/@dashboard/default.tsx`): UI_COMPONENT
- **Loading** (`apps/storefront/src/app/[countryCode]/(main)/account/@dashboard/loading.tsx`): UI_COMPONENT
- **Login** (`apps/storefront/src/app/[countryCode]/(main)/account/@login/page.tsx`): UI_COMPONENT
- **Loading** (`apps/storefront/src/app/[countryCode]/(main)/cart/loading.tsx`): UI_COMPONENT
- **NotFound** (`apps/storefront/src/app/[countryCode]/(main)/cart/not-found.tsx`): UI_COMPONENT
- **ContactPage** (`apps/storefront/src/app/[countryCode]/(main)/contact/page.tsx`): UI_COMPONENT
- **Loading** (`apps/storefront/src/app/[countryCode]/(main)/order/[id]/confirmed/loading.tsx`): UI_COMPONENT
- **PrivacyPage** (`apps/storefront/src/app/[countryCode]/(main)/privacy/page.tsx`): UI_COMPONENT
- **TermsPage** (`apps/storefront/src/app/[countryCode]/(main)/terms/page.tsx`): UI_COMPONENT
- **VerifyAccountPage** (`apps/storefront/src/app/[countryCode]/(main)/verify-account/page.tsx`): UI_COMPONENT
- **API_payment-return_route** (`apps/storefront/src/app/api/payment-return/route.ts`): API_ROUTE
- **ModalProvider** (`apps/storefront/src/lib/context/modal-context.tsx`): UI_COMPONENT
- **TransferRequestForm** (`apps/storefront/src/modules/account/components/transfer-request-form/index.tsx`): UI_COMPONENT
- **CategoryTemplate** (`apps/storefront/src/modules/categories/templates/index.tsx`): UI_COMPONENT
- **StripePaymentContainer** (`apps/storefront/src/modules/checkout/components/payment-container/index.tsx`): UI_COMPONENT (deps: StripeContext)
- **StripeContext** (`apps/storefront/src/modules/checkout/components/payment-wrapper/stripe-wrapper.tsx`): UI_COMPONENT
- **SubmitButton** (`apps/storefront/src/modules/checkout/components/submit-button/index.tsx`): UI_COMPONENT
- **CollectionTemplate** (`apps/storefront/src/modules/collections/templates/index.tsx`): UI_COMPONENT
- **Text** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **Heading** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **Button** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **Container** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **Badge** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **IconBadge** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **IconButton** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **Label** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **Input** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **Table** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **RadioGroup** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **Checkbox** (`apps/storefront/src/modules/common/components/ui/index.tsx`): UI_COMPONENT
- **PolicyPage** (`apps/storefront/src/modules/policies/templates/index.tsx`): UI_COMPONENT
- **PoliciesUnavailable** (`apps/storefront/src/modules/policies/templates/index.tsx`): UI_COMPONENT
- **ShippingSummary** (`apps/storefront/src/modules/policies/templates/index.tsx`): UI_COMPONENT
- **PlaceholderNotice** (`apps/storefront/src/modules/policies/templates/index.tsx`): UI_COMPONENT
- **ProductActions** (`apps/storefront/src/modules/products/components/product-actions/index.tsx`): UI_COMPONENT
- **ProductPrice** (`apps/storefront/src/modules/products/components/product-price/index.tsx`): UI_COMPONENT
- **ShippingPriceNudge** (`apps/storefront/src/modules/shipping/components/free-shipping-price-nudge/index.tsx`): UI_COMPONENT
- **Pagination** (`apps/storefront/src/modules/store/components/pagination/index.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (52.59/100)
- **Technical Debt Score**: 47.41
- **Estimated Remediation Effort**: 82.44h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 46.80 | 0.20 | avg_cc=3.30, max_cc=35, duplication=71.70%, dead_code=1 |
| Dependency Health | `A` | 99.17 | 0.15 | dependencies=1737, outdated=0, vulnerable=29, has_lockfile=True |
| Maintainability | `F` | 52.00 | 0.15 | avg_cognitive=2.60, max_cognitive=46, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `A` | 97.00 | 0.15 | workflows=1, operational_antipatterns=1, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=48, secrets=0, pipeline_security_findings=1 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (71.7) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (46.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (35.0) exceeds policy threshold (20.0).

### Workspace Packages
- **@dtc/backend** (`apps/backend`, react_ts_js, pnpm)
- **@dtc/storefront** (`apps/storefront`, react_ts_js, pnpm)

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1737 | **Vulnerabilities**: 48 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `3.15.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `8.13.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3qcw-2rhx-2726`** `turbo` `2.0.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.12.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mjr-xmp4-gh2g`** `qs` `6.15.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.17.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-673q-mjm6-r5xr`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-673q-mjm6-r5xr`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6pq8-jhm2-2vcw`** `qs` `6.12.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6pq8-jhm2-2vcw`** `qs` `6.15.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6rw7-vpxm-498p`** `qs` `6.12.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7fh5-64p2-3v2j`** `postcss` `8.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7qx7-33qx-rqx2`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7qx7-33qx-rqx2`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8r9p-f939-6h3c`** `follow-redirects` `1.16.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f3mh-rxg3-f5g2`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f3mh-rxg3-f5g2`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `8.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g3hv-75wg-m249`** `minimatch` `10.2.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hcf7-66rw-9f5r`** `turbo` `2.0.14` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-mfr8-8qww-v76h`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mfr8-8qww-v76h`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-mrwp-f3q8-3g9p`** `follow-redirects` `1.16.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-p3m5-59mp-jv5r`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-p3m5-59mp-jv5r`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pc58-hwjq-p385`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-pc58-hwjq-p385`** `next` `16.3.8` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-q2hr-2g5m-vwhr`** `brace-expansion` `1.1.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q3jh-wrc6-jgq8`** `follow-redirects` `1.16.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-q8mj-m7cp-5q26`** `qs` `6.12.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qhr7-859c-m2p7`** `brace-expansion` `1.1.18` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-qx2v-qp2m-jg93`** `postcss` `8.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r28c-9q8g-f849`** `postcss` `8.4.8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-r5fr-rjxr-66jc`** `lodash` `4.17.21` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@adyen/adyen-web` `6.46.0` (npm, `apps/storefront/package.json`)
- `@adyen/adyen-web` `6.48.0` (npm, `pnpm-lock.yaml`)
- `@babel/core` `7.17.5` (npm, `apps/storefront/package.json`)
- `@babel/core` `7.29.7` (npm, `pnpm-lock.yaml`)
- `@headlessui/react` `2.2.0` (npm, `apps/storefront/package.json`)
- `@headlessui/react` `2.2.10` (npm, `pnpm-lock.yaml`)
- `@medusajs/admin-sdk` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/admin-sdk` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/admin-shared` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/admin-shared` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/caching` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/caching` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/cli` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/cli` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/dashboard` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/dashboard` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/draft-order` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/draft-order` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/eslint-plugin` `2.23.1` (npm, `package.json`)
- `@medusajs/eslint-plugin` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/framework` `2.23.1` (npm, `apps/backend/package.json`)
- `@medusajs/framework` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/icons` `2.23.0` (npm, `pnpm-lock.yaml`)
- `@medusajs/icons` `2.23.1` (npm, `apps/storefront/package.json`)
- `@medusajs/icons` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/instantsearch-adapter` `2.23.1` (npm, `apps/storefront/package.json`)
- `@medusajs/instantsearch-adapter` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/js-sdk` `2.23.1` (npm, `apps/storefront/package.json`)
- `@medusajs/js-sdk` `2.23.1` (npm, `pnpm-lock.yaml`)
- `@medusajs/medusa` `2.23.1` (npm, `apps/backend/package.json`)
- ... (+1707 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — medusajs/dtc-starter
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
