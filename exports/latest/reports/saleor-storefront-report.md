---
title: Architecture — saleor/storefront
description: Arc42 and Pipeline report for saleor/storefront
---

# Repository Architecture Analysis: saleor/storefront

## Metadata
- **SHA**: `61673d282c988ac92ec9a3a2bb55b9588017e41d`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.54
- **avg_cyclomatic_complexity**: 3.92
- **component_count**: 313
- **dead_code_count**: 27
- **dead_code_symbols**: 27 entry(ies)
- **duplication_pct**: 79.96
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 838
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 69595
- **max_cognitive_complexity**: 188
- **max_cyclomatic_complexity**: 100
- **sloc**: 56103
- **test_file_count**: 139

# Architecture: saleor/storefront

## Context
- **Repository**: `saleor/storefront`
- **SHA**: `61673d282c988ac92ec9a3a2bb55b9588017e41d`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — saleor/storefront
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["saleor/storefront (313 components)"]):::atlasRoot
    subgraph sg_dir_0_src["src (312)"]
      direction TB
      dir_0_src["src (312)"]:::atlasCategory
      sub_0_0_ui["ui (173)"]:::atlasWorkflow
      dir_0_src --> sub_0_0_ui
      sub_0_1_checkout["checkout (91)"]:::atlasWorkflow
      dir_0_src --> sub_0_1_checkout
      sub_0_2_app["app (42)"]:::atlasWorkflow
      dir_0_src --> sub_0_2_app
      sub_0_more["+2 more submodules (6)"]:::atlasMore
      dir_0_src --> sub_0_more
    end
    repo_root --> dir_0_src
    dir_1__root_["(root) (1)"]:::atlasCategory
    repo_root --> dir_1__root_
    sub_0_1_checkout -.->|"1 dep"| sub_0_0_ui
```

## Component Details

Showing top 60 representative components out of 313 across 2 module group(s):

- **Module `src`** (312 components — UI_COMPONENT: 302, API_ROUTE: 10)
- **Module `(root)`** (1 components — MODULE: 1)

- **GALLERY_REGISTRY** (`src/ui/components/pdp/gallery-registry.tsx`): UI_COMPONENT (deps: ColumnsGalleryFallback, ColumnsGallerySkeleton, ImmersiveGalleryFallback, ImmersiveGallerySkeleton, MosaicGalleryFallback, MosaicGallerySkeleton (+2 more))
- **GalleryImageThumbTrigger** (`src/ui/components/shared/gallery-image-zoom-trigger.tsx`): UI_COMPONENT (deps: GalleryImageFrame, PDP_GALLERY_EMPTY_IMAGE_FRAME_CLASS, PDP_GALLERY_IMAGE_CLIP_CLASS, PDP_GALLERY_IMAGE_FOCUS_CLASS, PDP_GALLERY_IMAGE_FOCUS_OVERLAY_CLASS, PDP_GALLERY_IMAGE_FRAME_CLASS (+1 more))
- **GalleryImageZoomTrigger** (`src/ui/components/shared/gallery-image-zoom-trigger.tsx`): UI_COMPONENT (deps: GalleryImageFrame, PDP_GALLERY_EMPTY_IMAGE_FRAME_CLASS, PDP_GALLERY_IMAGE_CLIP_CLASS, PDP_GALLERY_IMAGE_FOCUS_CLASS, PDP_GALLERY_IMAGE_FOCUS_OVERLAY_CLASS, PDP_GALLERY_IMAGE_FRAME_CLASS (+1 more))
- **SaleorCheckout** (`src/checkout/views/saleor-checkout/saleor-checkout.tsx`): UI_COMPONENT (deps: CheckoutPageShell, CheckoutSkeleton, InformationStep, OrderSummary, PaymentCompletingScreen, PaymentStep (+1 more))
- **HybridAddressSelector** (`src/checkout/components/shipping-address/hybrid-address-selector.tsx`): UI_COMPONENT (deps: AccountAddressCard, AddressCard, AddressPickerSheet, AddressSelector)
- **PlpListingClient** (`src/ui/components/plp/plp-listing-client.tsx`): UI_COMPONENT (deps: FilterBar, PlpEmptyFilterResults, ProductGrid, ProductsGridSkeleton)
- **ShippingAddressSection** (`src/checkout/views/saleor-checkout/sections/shipping-address-section.tsx`): UI_COMPONENT (deps: AddressFields, FieldError, FormInput, FormSelect)
- **VariantSelectionSection** (`src/ui/components/pdp/variant-selection/variant-selection-section.tsx`): UI_COMPONENT (deps: OptionalAttributes, VariantAttributeBadges, VariantNameSelector, VariantSelector)
- **IntegratedPaymentUi** (`src/checkout/components/payment/integrated-payment-ui.tsx`): UI_COMPONENT (deps: BillingAddressSection, DummyPaymentPlaceholder, StripePayment)
- **ProductRouteSkeleton** (`src/ui/components/pdp/product-route-skeleton.tsx`): UI_COMPONENT (deps: GallerySkeleton, VariantSectionFallback, VariantSectionSkeleton)
- **CheckoutLoadingFallback** (`src/checkout/views/saleor-checkout/checkout-loading-fallback.tsx`): UI_COMPONENT (deps: CheckoutSkeleton, PaymentCompletingScreen)
- **CheckoutRouteFallback** (`src/checkout/views/saleor-checkout/checkout-route-fallback.tsx`): UI_COMPONENT (deps: CheckoutSkeleton, PaymentCompletingScreen)
- **LoginForm** (`src/ui/components/login-form.tsx`): UI_COMPONENT (deps: LoginMode, SetPasswordMode)
- **MegaMenuDesktop** (`src/ui/components/nav/components/mega-menu-desktop.tsx`): UI_COMPONENT (deps: MegaMenuColumnHeader, MegaMenuLeafLink)
- **OrderConfirmation** (`src/checkout/views/order-confirmation/order-confirmation.tsx`): UI_COMPONENT (deps: OrderConfirmationPageShell, OrderEmailGate)
- **OrderConfirmationRouteFallback** (`src/checkout/views/order-confirmation/order-confirmation-route-fallback.tsx`): UI_COMPONENT (deps: OrderConfirmationBodySkeleton, OrderConfirmationHeaderSkeleton)
- **OrderConfirmationSkeleton** (`src/checkout/views/order-confirmation/order-confirmation-skeleton.tsx`): UI_COMPONENT (deps: OrderConfirmationBodySkeleton, OrderConfirmationPageShell)
- **Page** (`src/app/(storefront)/[locale]/[channel]/(main)/cart/page.tsx`): UI_COMPONENT (deps: CheckoutLink, DeleteLineButton)
- **PaymentMethodArea** (`src/checkout/components/payment/payment-method-area.tsx`): UI_COMPONENT (deps: BillingAddressSection, IntegratedPaymentUi)
- **PaymentStep** (`src/checkout/views/saleor-checkout/payment-step.tsx`): UI_COMPONENT (deps: CheckoutSummaryContext, MobileStickyAction)
- **ProductCardWithQuickAdd** (`src/ui/components/plp/product-card-with-quick-add.tsx`): UI_COMPONENT (deps: ProductCardBase, QuickAddOverlay)
- **ShippingStep** (`src/checkout/views/saleor-checkout/shipping-step.tsx`): UI_COMPONENT (deps: CheckoutSummaryContext, MobileStickyAction)
- **StripePayment** (`src/checkout/components/payment/stripe/stripe-payment.tsx`): UI_COMPONENT (deps: FreeOrderCheckout, StripePaymentForm)
- **StripePaymentForm** (`src/checkout/components/payment/stripe/stripe-payment-form.tsx`): UI_COMPONENT (deps: StripeExpressCheckout, StripePaymentProcessingOverlay)
- **UserMenu** (`src/ui/components/nav/components/user-menu/user-menu.tsx`): UI_COMPONENT (deps: UserAvatar, UserInfo)
- **AnnouncementBar** (`src/ui/sections/announcement-bar/announcement-bar.tsx`): UI_COMPONENT (deps: AnnouncementDismissButton)
- **AnnouncementBarSkeleton** (`src/ui/sections/announcement-bar/announcement-bar.tsx`): UI_COMPONENT (deps: AnnouncementDismissButton)
- **CartButton** (`src/ui/components/cart/cart-button.tsx`): UI_COMPONENT (deps: CartProvider)
- **CartDrawer** (`src/ui/components/cart/cart-drawer.tsx`): UI_COMPONENT (deps: CartProvider)
- **CategoryHero** (`src/ui/components/plp/category-hero.tsx`): UI_COMPONENT (deps: WavePattern)
- **CheckIcon** (`src/checkout/ui-kit/icons/check-icon.tsx`): UI_COMPONENT (deps: SvgContainer)
- **CheckoutApp** (`src/checkout/checkout-app.tsx`): UI_COMPONENT (deps: RootViews)
- **CheckoutPageShell** (`src/checkout/views/saleor-checkout/checkout-page-shell.tsx`): UI_COMPONENT (deps: CheckoutHeader)
- **CheckoutSkeleton** (`src/checkout/views/saleor-checkout/checkout-skeleton.tsx`): UI_COMPONENT (deps: CheckoutHeaderSkeleton)
- **ChevronDownIcon** (`src/checkout/ui-kit/icons/chevron-down-icon.tsx`): UI_COMPONENT (deps: SvgContainer)
- **ColumnsGallery** (`src/ui/components/pdp/columns-gallery.tsx`): UI_COMPONENT (deps: ProductGallery)
- **ColumnsGalleryFallback** (`src/ui/components/pdp/columns-gallery-fallback.tsx`): UI_COMPONENT (deps: ProductGalleryShell)
- **ColumnsGallerySkeleton** (`src/ui/components/pdp/columns-gallery-fallback.tsx`): UI_COMPONENT (deps: ProductGalleryShell)
- **EyeHiddenIcon** (`src/checkout/ui-kit/icons/eye-hidden-icon.tsx`): UI_COMPONENT (deps: SvgContainer)
- **EyeIcon** (`src/checkout/ui-kit/icons/eye-icon.tsx`): UI_COMPONENT (deps: SvgContainer)
- **FindOrderPage** (`src/app/(checkout)/order/find/page.tsx`): UI_COMPONENT (deps: FindOrderCopy)
- **FreeOrderCheckout** (`src/checkout/components/payment/stripe/free-order-checkout.tsx`): UI_COMPONENT (deps: StripePaymentForm)
- **GallerySkeleton** (`src/ui/components/pdp/variant-gallery-dynamic.tsx`): UI_COMPONENT (deps: GALLERY_REGISTRY)
- **ImmersiveGallery** (`src/ui/components/pdp/immersive-gallery.tsx`): UI_COMPONENT (deps: GalleryZoomLayer)
- **InformationStep** (`src/checkout/views/saleor-checkout/information-step.tsx`): UI_COMPONENT (deps: MobileStickyAction)
- **MainChrome** (`src/app/(storefront)/[locale]/[channel]/(main)/main-chrome.tsx`): UI_COMPONENT (deps: BrowseHeaderFrame)
- **MobileMenu** (`src/ui/components/nav/components/mobile-menu.tsx`): UI_COMPONENT (deps: Logo)
- **MosaicGallery** (`src/ui/components/pdp/mosaic-gallery.tsx`): UI_COMPONENT (deps: GalleryZoomLayer)
- **PaymentCompletingScreen** (`src/checkout/views/saleor-checkout/payment-completing-screen.tsx`): UI_COMPONENT (deps: CheckoutPageShell)
- **PhotoIcon** (`src/checkout/ui-kit/icons/photo-icon.tsx`): UI_COMPONENT (deps: SvgContainer)
- **PlpPageLoading** (`src/ui/components/plp/plp-page-loading.tsx`): UI_COMPONENT (deps: ProductsGridSkeleton)
- **ProductCard** (`src/ui/components/plp/product-card.tsx`): UI_COMPONENT (deps: ProductCardBase)
- **ProductCardBase** (`src/ui/components/plp/product-card-base.tsx`): UI_COMPONENT (deps: ProductCardLink)
- **ProductGallery** (`src/ui/components/pdp/product-gallery.tsx`): UI_COMPONENT (deps: GalleryZoomLayer)
- **ProductGalleryFallback** (`src/ui/components/pdp/product-gallery-fallback.tsx`): UI_COMPONENT (deps: ProductGalleryShell)
- **ProductGrid** (`src/ui/components/plp/product-grid.tsx`): UI_COMPONENT (deps: ProductCard)
- **ProductsGridSkeleton** (`src/ui/components/plp/products-grid-skeleton.tsx`): UI_COMPONENT (deps: ProductGrid)
- **RemoveIcon** (`src/checkout/ui-kit/icons/remove-icon.tsx`): UI_COMPONENT (deps: SvgContainer)
- **RootLayout** (`src/app/(storefront)/[locale]/[channel]/(main)/layout.tsx`): UI_COMPONENT (deps: MainChrome)
- **StripeCheckoutCompletionHost** (`src/checkout/components/payment/stripe/stripe-checkout-completion-host.tsx`): UI_COMPONENT (deps: StripeCheckoutReturnHandler)

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (46.19/100)
- **Technical Debt Score**: 53.81
- **Estimated Remediation Effort**: 165.69h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 26.32 | 0.20 | avg_cc=3.92, max_cc=100, duplication=79.96%, dead_code=27 |
| Dependency Health | `A` | 97.86 | 0.15 | dependencies=1121, outdated=0, vulnerable=48, has_lockfile=True |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=3.54, max_cognitive=188, fitness_violations=3, oversized_files=10 |
| Pipeline Health | `D` | 68.00 | 0.15 | workflows=6, operational_antipatterns=5, parallel_branches=False |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=97, secrets=3, pipeline_security_findings=2 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (79.96) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (188.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (100.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 1121 | **Vulnerabilities**: 97 | **Secrets**: 3

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-25h7-pfq9-p65f`** `flatted` `3.3.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2883-xcg3-v3hh`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-28wg-ghj8-5hjv`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2g4f-4pwh-qvx6`** `ajv` `6.12.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-2v37-7h3g-55p8`** `nanoid` `3.3.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-395f-4hp3-45gv`** `shell-quote` `1.8.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3jxr-9vmj-r5cp`** `brace-expansion` `2.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3ppc-4f35-3m26`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `2.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3v7f-55p6-f55p`** `picomatch` `4.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-434m-5hcj-pxf3`** `@graphql-tools/executor-legacy-ws` `1.1.25` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-48c2-rrv3-qjmp`** `yaml` `2.3.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4x5r-pxfx-6jf8`** `@babel/core` `7.28.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-52cp-r559-cp3m`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-58qx-3vcg-4xpx`** `ws` `8.19.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5p4m-2wfm-xmqj`** `js-yaml` `4.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68fv-2mgg-jv7q`** `source-map-js` `1.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `7.3.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6fw5-9hq8-w87g`** `@graphql-tools/executor-legacy-ws` `1.1.25` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8.5.6` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `1.1.12` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6j4f-fj2g-mc7p`** `brace-expansion` `2.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.28.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-73wf-gq98-2v4g`** `browserslist` `4.28.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7mx3-vvmw-hjmv`** `@graphql-tools/utils` `10.11.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7mx3-vvmw-hjmv`** `@graphql-tools/utils` `11.0.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7mx3-vvmw-hjmv`** `@graphql-tools/utils` `9.2.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7r86-cg39-jmmj`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7w5x-hrqm-74c2`** `smol-toml` `1.6.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `@vitest/mocker` `4.1.9` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `vitest` `4.1.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-82fw-gwwq-j7x9`** `vitest` `4.1.9` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `messages/ja.json:236` (`"invalidResetToken": "このパス***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `messages/ja.json:238` (`"invalidConfirmToken": "この確認***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `messages/ja.json:554` (`"stripeKeyMissing": "Stri***REDACTED***",`)

### Inventory Sample
- `@graphql-codegen/cli` `6.1.1` (npm, `package.json`)
- `@graphql-codegen/cli` `6.1.1` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/client-preset` `5.2.2` (npm, `package.json`)
- `@graphql-codegen/client-preset` `5.2.2` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/typescript` `5.0.7` (npm, `package.json`)
- `@graphql-codegen/typescript` `5.0.7` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/typescript-operations` `5.0.7` (npm, `package.json`)
- `@graphql-codegen/typescript-operations` `5.0.7` (npm, `pnpm-lock.yaml`)
- `@graphql-codegen/typescript-urql` `4.0.1` (npm, `package.json`)
- `@graphql-codegen/typescript-urql` `4.0.1` (npm, `pnpm-lock.yaml`)
- `@graphql-eslint/eslint-plugin` `4.4.0` (npm, `package.json`)
- `@graphql-eslint/eslint-plugin` `4.4.0` (npm, `pnpm-lock.yaml`)
- `@graphql-typed-document-node/core` `3.2.0` (npm, `package.json`)
- `@graphql-typed-document-node/core` `3.2.0` (npm, `pnpm-lock.yaml`)
- `@next/env` `16.4.5` (npm, `package.json`)
- `@next/env` `16.4.5` (npm, `pnpm-lock.yaml`)
- `@next/playwright` `16.4.5` (npm, `package.json`)
- `@next/playwright` `16.4.5` (npm, `pnpm-lock.yaml`)
- `@parcel/watcher` `2.5.6` (npm, `package.json`)
- `@parcel/watcher` `2.5.6` (npm, `pnpm-lock.yaml`)
- `@playwright/test` `1.65.0` (npm, `package.json`)
- `@playwright/test` `1.65.0` (npm, `pnpm-lock.yaml`)
- `@radix-ui/react-dialog` `1.1.17` (npm, `package.json`)
- `@radix-ui/react-dialog` `1.1.17` (npm, `pnpm-lock.yaml`)
- `@radix-ui/react-dropdown-menu` `2.1.18` (npm, `package.json`)
- `@radix-ui/react-dropdown-menu` `2.1.18` (npm, `pnpm-lock.yaml`)
- `@radix-ui/react-navigation-menu` `1.2.16` (npm, `package.json`)
- `@radix-ui/react-navigation-menu` `1.2.16` (npm, `pnpm-lock.yaml`)
- `@radix-ui/react-popover` `1.1.15` (npm, `package.json`)
- `@radix-ui/react-popover` `1.1.15` (npm, `pnpm-lock.yaml`)
- ... (+1091 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_e8d5c18d_babf_4fd9_a4c2_f5910f55c9fc["e8d5c18d-babf-4fd9-a4c2-f5910f55c9fc"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_Dockerfile["Dockerfile"]:::atlasWorkflow
        art_docker_compose_yml["docker-compose.yml"]:::atlasWorkflow
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_agent_skills_yml_restore["agent-skills.yml#restore"]:::atlasJob
        job_build_yml_build["build.yml#build"]:::atlasJob
        job_check_licenses_yaml_default["check-licenses.yaml#default"]:::atlasJob
        job_e2e_preview_yml_e2e["e2e-preview.yml#e2e"]:::atlasJob
        job_lint_yml_lint["lint.yml#lint"]:::atlasJob
        job_update_types_yml_check_saleor_release["update_types.yml#check_saleor_release"]:::atlasJob
    end
    mod_e8d5c18d_babf_4fd9_a4c2_f5910f55c9fc -->|BUILT_BY| job_agent_skills_yml_restore
    mod_e8d5c18d_babf_4fd9_a4c2_f5910f55c9fc -->|BUILT_BY| job_build_yml_build
    mod_e8d5c18d_babf_4fd9_a4c2_f5910f55c9fc -->|BUILT_BY| job_check_licenses_yaml_default
    mod_e8d5c18d_babf_4fd9_a4c2_f5910f55c9fc -->|BUILT_BY| job_e2e_preview_yml_e2e
    mod_e8d5c18d_babf_4fd9_a4c2_f5910f55c9fc -->|BUILT_BY| job_lint_yml_lint
    mod_e8d5c18d_babf_4fd9_a4c2_f5910f55c9fc -->|DEPLOYED_BY| job_update_types_yml_check_saleor_release
    mod_e8d5c18d_babf_4fd9_a4c2_f5910f55c9fc -->|PACKAGED_BY| art_Dockerfile
    mod_e8d5c18d_babf_4fd9_a4c2_f5910f55c9fc -->|PACKAGED_BY| art_docker_compose_yml
    art_Dockerfile -->|DEPLOYED_BY| job_update_types_yml_check_saleor_release
    art_docker_compose_yml -->|DEPLOYED_BY| job_update_types_yml_check_saleor_release
```

- `e8d5c18d-babf-4fd9-a4c2-f5910f55c9fc` (code_module) --[BUILT_BY]--> `agent-skills.yml#restore` (ci_job)
- `e8d5c18d-babf-4fd9-a4c2-f5910f55c9fc` (code_module) --[BUILT_BY]--> `build.yml#build` (ci_job)
- `e8d5c18d-babf-4fd9-a4c2-f5910f55c9fc` (code_module) --[BUILT_BY]--> `check-licenses.yaml#default` (ci_job)
- `e8d5c18d-babf-4fd9-a4c2-f5910f55c9fc` (code_module) --[BUILT_BY]--> `e2e-preview.yml#e2e` (ci_job)
- `e8d5c18d-babf-4fd9-a4c2-f5910f55c9fc` (code_module) --[BUILT_BY]--> `lint.yml#lint` (ci_job)
- `e8d5c18d-babf-4fd9-a4c2-f5910f55c9fc` (code_module) --[DEPLOYED_BY]--> `update_types.yml#check_saleor_release` (ci_job)
- `e8d5c18d-babf-4fd9-a4c2-f5910f55c9fc` (code_module) --[PACKAGED_BY]--> `Dockerfile` (container)
- `e8d5c18d-babf-4fd9-a4c2-f5910f55c9fc` (code_module) --[PACKAGED_BY]--> `docker-compose.yml` (container)
- `Dockerfile` (container) --[DEPLOYED_BY]--> `update_types.yml#check_saleor_release` (ci_job)
- `docker-compose.yml` (container) --[DEPLOYED_BY]--> `update_types.yml#check_saleor_release` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — saleor/storefront
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["saleor/storefront (6 workflows)"]):::atlasRoot
  subgraph sg_grp_0_Release___Deploy["Release & Deploy (3 workflows · 3 jobs)"]
    direction TB
    subgraph sg_wf_3_E2E__Vercel_preview_["E2E (Vercel preview) (1 jobs)"]
      direction TB
      wf_3_E2E__Vercel_preview_(["Trigger: E2E (Vercel preview)"]):::atlasWorkflow
      job_3_e2e["e2e"]:::atlasJob
      wf_3_E2E__Vercel_preview_ --> job_3_e2e
    end
    pipeline_root --> wf_3_E2E__Vercel_preview_
    subgraph sg_wf_4_Lint_on_deployment["Lint on deployment (1 jobs)"]
      direction TB
      wf_4_Lint_on_deployment(["Trigger: Lint on deployment"]):::atlasWorkflow
      job_4_lint["lint"]:::atlasJob
      wf_4_Lint_on_deployment --> job_4_lint
    end
    pipeline_root --> wf_4_Lint_on_deployment
    subgraph sg_wf_5_Check_Saleor_release_and_update_types["Check Saleor release and update types (1 jobs)"]
      direction TB
      wf_5_Check_Saleor_release_and_update_types(["Trigger: Check Saleor release and update types"]):::atlasWorkflow
      job_5_check_saleor_release["check_saleor_release"]:::atlasJob
      wf_5_Check_Saleor_release_and_update_types --> job_5_check_saleor_release
    end
    pipeline_root --> wf_5_Check_Saleor_release_and_update_types
  end
  subgraph sg_grp_1_CI___Verification["CI & Verification (2 workflows · 2 jobs)"]
    direction TB
    subgraph sg_wf_1_Build["Build (1 jobs)"]
      direction TB
      wf_1_Build(["Trigger: Build"]):::atlasWorkflow
      job_1_build["build"]:::atlasJob
      wf_1_Build --> job_1_build
    end
    pipeline_root --> wf_1_Build
    subgraph sg_wf_2_Check_Licenses["Check Licenses (1 jobs)"]
      direction TB
      wf_2_Check_Licenses(["Trigger: Check Licenses"]):::atlasWorkflow
      job_2_default["default"]:::atlasJob
      wf_2_Check_Licenses --> job_2_default
    end
    pipeline_root --> wf_2_Check_Licenses
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_0_Agent_skills["Agent skills (1 jobs)"]
      direction TB
      wf_0_Agent_skills(["Trigger: Agent skills"]):::atlasWorkflow
      job_0_restore["restore"]:::atlasJob
      wf_0_Agent_skills --> job_0_restore
    end
    pipeline_root --> wf_0_Agent_skills
  end
```
