---
title: Architecture — medusajs/medusa-eats
description: Arc42 and Pipeline report for medusajs/medusa-eats
---

# Repository Architecture Analysis: medusajs/medusa-eats

## Metadata
- **SHA**: `734e7a2fb2d5e2671daaacf2b79fb72fd75073a7`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 1.29
- **avg_cyclomatic_complexity**: 2.12
- **component_count**: 61
- **dead_code_count**: 2
- **dead_code_symbols**: 2 entry(ies)
- **duplication_pct**: 83.69
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 167
- **fitness_passed**: False
- **fitness_violation_count**: 1
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 9654
- **max_cognitive_complexity**: 17
- **max_cyclomatic_complexity**: 13
- **sloc**: 8625

# Architecture: medusajs/medusa-eats

## Context
- **Repository**: `medusajs/medusa-eats`
- **SHA**: `734e7a2fb2d5e2671daaacf2b79fb72fd75073a7`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — medusajs/medusa-eats
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["medusajs/medusa-eats (61 components)"]):::atlasRoot
    subgraph sg_dir_0_frontend["frontend (34)"]
      direction TB
      dir_0_frontend["frontend (34)"]:::atlasCategory
      sub_0_0_src["src (33)"]:::atlasWorkflow
      dir_0_frontend --> sub_0_0_src
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_frontend --> sub_0_1__module_root_
    end
    repo_root --> dir_0_frontend
    subgraph sg_dir_1_backend["backend (27)"]
      direction TB
      dir_1_backend["backend (27)"]:::atlasCategory
      sub_1_0_src["src (26)"]:::atlasWorkflow
      dir_1_backend --> sub_1_0_src
      sub_1_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_backend --> sub_1_1__module_root_
    end
    repo_root --> dir_1_backend
```

## Component Details

Showing top 60 representative components out of 61 across 2 module group(s):

- **Module `frontend`** (34 components — UI_COMPONENT: 32, MODULE: 1, API_ROUTE: 1)
- **Module `backend`** (27 components — API_ROUTE: 21, UI_COMPONENT: 3, SERVICE: 2)

- **CartButton** (`frontend/src/components/store/cart/cart-button.tsx`): UI_COMPONENT (deps: CartCounter, CartModal)
- **MenuActions** (`frontend/src/components/dashboard/menu/menu-actions.tsx`): UI_COMPONENT (deps: CreateCategoryDrawer, CreateProductDrawer)
- **CreateProductDrawer** (`frontend/src/components/dashboard/menu/create-product-drawer.tsx`): UI_COMPONENT (deps: CreateProductForm)
- **OrderStatus** (`frontend/src/components/store/order/order-status.tsx`): UI_COMPONENT (deps: LottiePlayer)
- **RestaurantCategories** (`frontend/src/components/store/restaurant/restaurant-categories.tsx`): UI_COMPONENT (deps: DishCard)
- **API_[id]_route** (`backend/src/api/store/deliveries/[id]/route.ts`): API_ROUTE
- **API_[id]_route** (`backend/src/api/store/drivers/[id]/route.ts`): API_ROUTE
- **API_[id]_route** (`backend/src/api/store/restaurants/[id]/route.ts`): API_ROUTE
- **API_accept_route** (`backend/src/api/store/deliveries/[id]/accept/route.ts`): API_ROUTE
- **API_admins_route** (`backend/src/api/store/restaurants/[id]/admins/route.ts`): API_ROUTE
- **API_claim_route** (`backend/src/api/store/deliveries/[id]/claim/route.ts`): API_ROUTE
- **API_complete_route** (`backend/src/api/store/deliveries/[id]/complete/route.ts`): API_ROUTE
- **API_decline_route** (`backend/src/api/store/deliveries/[id]/decline/route.ts`): API_ROUTE
- **API_deliveries_route** (`backend/src/api/store/deliveries/route.ts`): API_ROUTE
- **API_drivers_route** (`backend/src/api/store/drivers/route.ts`): API_ROUTE
- **API_me_route** (`backend/src/api/store/users/me/route.ts`): API_ROUTE
- **API_pass_route** (`backend/src/api/store/deliveries/[id]/pass/route.ts`): API_ROUTE
- **API_pick-up_route** (`backend/src/api/store/deliveries/[id]/pick-up/route.ts`): API_ROUTE
- **API_prepare_route** (`backend/src/api/store/deliveries/[id]/prepare/route.ts`): API_ROUTE
- **API_products_route** (`backend/src/api/store/restaurants/[id]/products/route.ts`): API_ROUTE
- **API_ready_route** (`backend/src/api/store/deliveries/[id]/ready/route.ts`): API_ROUTE
- **API_restaurants_route** (`backend/src/api/store/restaurants/route.ts`): API_ROUTE
- **API_status_route** (`backend/src/api/store/restaurants/[id]/status/route.ts`): API_ROUTE
- **API_subscribe_route** (`backend/src/api/store/deliveries/[id]/subscribe/route.ts`): API_ROUTE
- **API_subscribe_route** (`backend/src/api/store/deliveries/subscribe/route.ts`): API_ROUTE
- **API_subscribe_route** (`frontend/src/app/api/subscribe/route.ts`): API_ROUTE
- **API_users_route** (`backend/src/api/store/users/route.ts`): API_ROUTE
- **BikeIcon** (`backend/src/admin/components/icons.tsx`): UI_COMPONENT
- **BikeIcon** (`frontend/src/components/common/icons.tsx`): UI_COMPONENT
- **CartCounter** (`frontend/src/components/store/cart/cart-counter.tsx`): UI_COMPONENT
- **CartModal** (`frontend/src/components/store/cart/cart-modal.tsx`): UI_COMPONENT
- **CheckoutForm** (`frontend/src/components/store/checkout/checkout-form.tsx`): UI_COMPONENT
- **CreateCategoryDrawer** (`frontend/src/components/dashboard/driver/create-category-drawer.tsx`): UI_COMPONENT
- **CreateCategoryDrawer** (`frontend/src/components/dashboard/menu/create-category-drawer.tsx`): UI_COMPONENT
- **CreateProductForm** (`frontend/src/components/dashboard/menu/create-product-form.tsx`): UI_COMPONENT
- **DeliveryModuleService** (`backend/src/modules/delivery/service.ts`): SERVICE
- **DemoModal** (`frontend/src/components/common/demo-modal.tsx`): UI_COMPONENT
- **DishCard** (`frontend/src/components/store/restaurant/dish-card.tsx`): UI_COMPONENT
- **DriverDeliveryButtons** (`frontend/src/components/dashboard/driver/delivery-buttons.tsx`): UI_COMPONENT
- **Footer** (`frontend/src/components/common/footer.tsx`): UI_COMPONENT
- **LoginForm** (`frontend/src/components/dashboard/login-form.tsx`): UI_COMPONENT
- **LoginPage** (`frontend/src/app/(store)/login/page.tsx`): UI_COMPONENT
- **LottiePlayer** (`frontend/src/components/store/order/lottie-player.tsx`): UI_COMPONENT
- **MenuProductActions** (`frontend/src/components/dashboard/menu/menu-product-actions.tsx`): UI_COMPONENT
- **OrderStatusContentTab** (`frontend/src/components/store/order/order-status-content-tab.tsx`): UI_COMPONENT
- **PizzaIcon** (`backend/src/admin/components/icons.tsx`): UI_COMPONENT
- **PizzaIcon** (`frontend/src/components/common/icons.tsx`): UI_COMPONENT
- **ProfileBadge** (`frontend/src/components/common/profile-badge.tsx`): UI_COMPONENT
- **RealtimeClient** (`frontend/src/components/dashboard/realtime-client.tsx`): UI_COMPONENT
- **RestaurantCategory** (`frontend/src/components/store/restaurant/restaurant-category.tsx`): UI_COMPONENT
- **RestaurantDeliveryButtons** (`frontend/src/components/dashboard/restaurant/delivery-buttons.tsx`): UI_COMPONENT
- **RestaurantModuleService** (`backend/src/modules/restaurant/service.ts`): SERVICE
- **RestaurantStatus** (`frontend/src/components/dashboard/restaurant/restaurant-status.tsx`): UI_COMPONENT
- **RootLayout** (`frontend/src/app/(store)/login/layout.tsx`): UI_COMPONENT
- **RootLayout** (`frontend/src/app/(store)/signup/layout.tsx`): UI_COMPONENT
- **RootLayout** (`frontend/src/app/layout.tsx`): UI_COMPONENT
- **SignupForm** (`frontend/src/components/dashboard/signup-form.tsx`): UI_COMPONENT
- **StoreIcon** (`backend/src/admin/components/icons.tsx`): UI_COMPONENT
- **StoreIcon** (`frontend/src/components/common/icons.tsx`): UI_COMPONENT
- **medusa-eats** (`frontend/package.json`): MODULE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (52.24/100)
- **Technical Debt Score**: 47.76
- **Estimated Remediation Effort**: 102.68h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `C` | 71.00 | 0.20 | avg_cc=2.12, max_cc=13, duplication=83.69%, dead_code=2 |
| Dependency Health | `C` | 79.62 | 0.15 | dependencies=65, outdated=0, vulnerable=7, has_lockfile=False |
| Maintainability | `A` | 94.00 | 0.15 | avg_cognitive=1.29, max_cognitive=17, fitness_violations=1, oversized_files=0 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=72, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (83.69) exceeds policy threshold (15.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 65 | **Vulnerabilities**: 72 | **Secrets**: 0

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-2464-fhr4-w9xw`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-2xp9-vwfh-vxw4`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-356w-63v5-8wf4`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-36qx-fr4f-26g5`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3g8h-86w9-wvmq`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3h52-269p-cp9r`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3x4c-7xq6-9pq8`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4342-x723-ch2f`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4633-3j49-mh5q`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4c39-4ccg-62r3`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4r4m-qw57-chr8`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4w7w-66w2-5vf9`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-566m-qj78-rww5`** `postcss` `8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-587h-7wmj-h5pm`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5j59-xgg2-r9c4`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-64vr-g452-qvp3`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-68g3-v927-f742`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-698v-4r3x-3vcv`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6g55-p6wh-862q`** `postcss` `8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7fh5-64p2-3v2j`** `postcss` `8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7gfc-8cq8-jh5f`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-7m27-7ghc-44w9`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-859w-5945-r5v3`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-89xv-2m56-2m9x`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-8h8q-6873-q5fj`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-93m4-6634-74q7`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-955p-x3mx-jcvp`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9cwx-2883-4wfx`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9g9p-9gw9-jx7f`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-9jrq-w75r-8gcw`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c27g-q93r-2cwf`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-c4j6-fc7j-m34r`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-cfw5-68c4-ffqp`** `@mikro-orm/knex` `5.9.7` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-f82v-jwr5-mffw`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-f88m-g3jw-g9cj`** `sharp` `0.33.4` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-ffhc-5mcf-pf4q`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fx2h-pf6j-xcff`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fxqj-rqcc-2cmp`** `postcss` `8` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g4jq-h2w9-997c`** `vite` `5.2.11` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g5qg-72qw-gw5v`** `next` `14.1.4` (fixed: `none`, REACHABLE_FROM_RUNTIME)

### Inventory Sample
- `@dotlottie/react-player` `1.6.19` (npm, `frontend/package.json`)
- `@medusajs/admin-sdk` `2.0.0` (npm, `backend/package.json`)
- `@medusajs/cli` `2.0.0` (npm, `backend/package.json`)
- `@medusajs/framework` `2.0.0` (npm, `backend/package.json`)
- `@medusajs/icons` `1.2.2-preview-20240925090259` (npm, `frontend/package.json`)
- `@medusajs/js-sdk` `0.0.2-preview-20241008090600` (npm, `frontend/package.json`)
- `@medusajs/medusa` `2.0.0` (npm, `backend/package.json`)
- `@medusajs/test-utils` `2.0.0` (npm, `backend/package.json`)
- `@medusajs/types` `preview` (npm, `frontend/package.json`)
- `@medusajs/ui` `preview` (npm, `frontend/package.json`)
- `@medusajs/ui-preset` `preview` (npm, `frontend/package.json`)
- `@mikro-orm/cli` `5.9.7` (npm, `backend/package.json`)
- `@mikro-orm/core` `5.9.7` (npm, `backend/package.json`)
- `@mikro-orm/knex` `5.9.7` (npm, `backend/package.json`)
- `@mikro-orm/migrations` `5.9.7` (npm, `backend/package.json`)
- `@mikro-orm/postgresql` `5.9.7` (npm, `backend/package.json`)
- `@next/third-parties` `14.2.5` (npm, `frontend/package.json`)
- `@stdlib/number-float64-base-normalize` `0.0.8` (npm, `backend/package.json`)
- `@swc/core` `1.5.7` (npm, `backend/package.json`)
- `@swc/jest` `0.2.36` (npm, `backend/package.json`)
- `@types/eventsource` `1.1.15` (npm, `frontend/package.json`)
- `@types/express` `4.17.13` (npm, `backend/package.json`)
- `@types/jest` `29.5.13` (npm, `backend/package.json`)
- `@types/jsonwebtoken` `9.0.6` (npm, `backend/package.json`)
- `@types/jsonwebtoken` `9.0.6` (npm, `frontend/package.json`)
- `@types/mime` `1.3.5` (npm, `backend/package.json`)
- `@types/node` `20` (npm, `frontend/package.json`)
- `@types/node` `20.0.0` (npm, `backend/package.json`)
- `@types/react` `18` (npm, `frontend/package.json`)
- `@types/react` `18.3.2` (npm, `backend/package.json`)
- ... (+35 more dependencies)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — medusajs/medusa-eats
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
