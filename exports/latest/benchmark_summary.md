# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-27_13-58-21`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-27T13:58:21Z -> 2026-12-27T14:12:00Z
- **Repositories Evaluated**: 320
- **Crash-Free Completion**: 318/320 (99.38%)
- **Classification Accuracy**: 271/318 (85.22%)
- **Pipeline Parse Rate**: 274/320 (85.62%)
- **Average Runtime / Repo**: 13.768s
- **SLA Compliance (<=180s)**: 319/320 (99.69%)
- **Anomalies Recorded**: 49

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 7 | 7 | 7/7 | 12.423s |
| Container / Helm / IaC | 54 | 54 | 32/54 | 5.168s |
| Elixir | 6 | 6 | 6/6 | 6.249s |
| Go | 49 | 49 | 44/49 | 13.809s |
| Java | 20 | 20 | 20/20 | 21.137s |
| JavaScript/TypeScript | 123 | 121 | 107/123 | 16.791s |
| PHP | 13 | 13 | 11/13 | 8.074s |
| Python | 28 | 28 | 26/28 | 18.326s |
| Ruby | 7 | 7 | 7/7 | 10.87s |
| Rust | 13 | 13 | 11/13 | 11.032s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.756s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.229s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 11.85s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.943s |
| jeffrafter/example-github-action-typescript | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 2.547s |
| benchmark-action/github-action-benchmark | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 16 | 10 | passed | 3.243s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.61s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.884s |
| immich-app/immich | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 262 | passed | 50.53s |
| grafana/grafana | JavaScript/TypeScript | Go | Go Service | 108 | 261 | passed | 71.469s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 4.712s |
| pocketbase/pocketbase | Go | Go | Go Service | 1 | 251 | passed | 17.193s |
| go-gitea/gitea | Go | Go | Go Service | 18 | 250 | passed | 16.935s |
| laurent22/joplin | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 13 | 476 | passed | 80.665s |
| TryGhost/Ghost | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 2168 | passed | 77.142s |
| mastodon/mastodon | Ruby | Ruby | Ruby on Rails | 19 | 255 | passed | 31.995s |
| calcom/cal.diy | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 50 | 1686 | passed | 51.58s |
| umami-software/umami | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 613 | passed | 30.828s |
| chatwoot/chatwoot | Ruby | Ruby | Ruby on Rails | 17 | 253 | passed | 27.095s |
| mattermost/mattermost | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 66 | 390 | passed | 105.673s |
| directus/directus | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 17 | 438 | passed | 40.05s |
| plausible/analytics | Elixir | Elixir | Phoenix | 15 | 459 | passed | 16.373s |
| goharbor/harbor | Go | Go | Go Service | 11 | 5 | passed | 13.804s |
| grafana/loki | Go | Go | Go Service | 25 | 270 | passed | 39.591s |
| zulip/zulip | Python | Python | Django | 12 | 110 | passed | 78.822s |
| argoproj/argo-cd | Go | Go | Go Service | 18 | 280 | passed | 40.591s |
| saleor/saleor | Python | Python | Django | 22 | 97 | passed | 66.583s |
| argoproj/argo-workflows | Go | Go | Go Service | 19 | 292 | passed | 20.176s |
| nextcloud/all-in-one | PHP | PHP | PHP Composer | 32 | 69 | passed | 4.06s |
| getsentry/self-hosted | Container / Helm / IaC | Python | Unknown | 7 | 3 | passed | 2.329s |
| woodpecker-ci/woodpecker | Go | Go | Go Gin / Echo / Fiber | 0 | 266 | passed | 13.152s |
| supabase/realtime | Elixir | Elixir | Phoenix | 22 | 253 | passed | 10.349s |
| home-assistant/operating-system | Python | Python | Unknown | 11 | 0 | passed | 3.859s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.851s |
| home-assistant/frontend | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 25 | 106 | passed | 39.854s |
| grafana/mimir | Go | Go | Go Service | 12 | 303 | passed | 89.585s |
| nextcloud/desktop | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 23 | 0 | passed | 156.345s |
| plausible/community-edition | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.741s |
| pocketbase/js-sdk | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 19 | passed | 2.464s |
| medusajs/nextjs-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 23 | passed | 3.494s |
| supabase/auth | Go | Go | Go Service | 5 | 250 | passed | 6.29s |
| argoproj/argo-helm | Container / Helm / IaC | Python | Unknown | 10 | 305 | passed | 5.599s |
| keycloak/keycloak-quickstarts | Java | Java | Spring Boot | 6 | 60 | passed | 5.508s |
| supabase/supavisor | Elixir | Elixir | Phoenix | 8 | 254 | passed | 3.946s |
| home-assistant/supervisor | Python | Python | Django | 9 | 27 | passed | 48.273s |
| owncloud/ocis | Go | Go | Go Service | 14 | 320 | passed | 37.838s |
| grafana/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 9 | 253 | passed | 2.887s |
| discourse/discourse_docker | Container / Helm / IaC | Ruby | Ruby | 3 | 12 | passed | 1.468s |
| n8n-io/n8n-hosting | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 6 | 205 | passed | 2.001s |
| saleor/storefront | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 6 | 313 | passed | 18.556s |
| goharbor/harbor-helm | Container / Helm / IaC | Go | Unknown | 5 | 4 | passed | 1.76s |
| keycloak/keycloak-containers | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.785s |
| supabase/storage | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 7 | 152 | passed | 36.457s |
| saleor/saleor-dashboard | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 3276 | passed | 93.608s |
| zulip/zulip-desktop | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 3.212s |
| bitwarden/self-host | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 5 | 2 | passed | 1.488s |
| saleor/saleor-platform | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 2 | passed | 0.864s |
| zulip/docker-zulip | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 8 | 21 | passed | 2.079s |
| pocketbase/dart-sdk | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.457s |
| owncloud/web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 10 | 54 | passed | 28.348s |
| mattermost/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 5 | passed | 0.667s |
| TryGhost/Ghost-CLI | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 4 | 4 | passed | 5.788s |
| backstage/community-plugins | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | timeout | 190.611s |
| appwrite/console | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 8 | 1 | passed | 20.513s |
| goharbor/harbor-operator | Go | Go | Go Service | 8 | 362 | passed | 23.603s |
| RocketChat/Docker.Official.Image | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 5 | passed | 1.042s |
| open-runtimes/open-runtimes | PHP | JavaScript/TypeScript | Next.js | 3 | 102 | passed | 10.737s |
| backstage/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 7 | 48 | passed | 1.625s |
| mattermost/mattermost-operator | Go | Go | Go Service | 4 | 179 | passed | 3.007s |
| drone-runners/drone-runner-kube | Go | Go | Go Service | 0 | 67 | passed | 1.676s |
| drone-runners/drone-runner-docker | Go | Go | Go Service | 0 | 52 | passed | 1.427s |
| TryGhost/ghost-docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 6 | passed | 0.829s |
| chatwoot/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 15 | passed | 0.876s |
| PostHog/charts-clickhouse | Python | Python | Unknown | 15 | 137 | passed | 4.19s |
| PostHog/posthog-python | Python | Python | FastAPI | 12 | 50 | passed | 39.414s |
| owncloud/ocis-charts | Container / Helm / IaC | Go | Unknown | 0 | 184 | passed | 3.854s |
| woodpecker-ci/helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 46 | passed | 1.17s |
| RocketChat/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 4 | 77 | passed | 1.782s |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 101.334s |
| n8n-io/self-hosted-ai-starter-kit | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 1.19s |
| triggerdotdev/jsonhero-web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 147 | passed | 4.958s |
| bitwarden/android | Java | Java | Unknown | 22 | 1 | passed | 34.876s |
| owncloud/core | PHP | PHP | Symfony | 12 | 250 | passed | 18.783s |
| getsentry/sentry-javascript | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 26 | 1378 | passed | 46.726s |
| supabase/supabase-js | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 17 | 45 | passed | 20.171s |
| owncloud/android | Java | Java | Java Maven/Gradle | 11 | 0 | passed | 19.896s |
| home-assistant/android | Java | Java | Unknown | 16 | 1 | passed | 36.639s |
| grafana/alloy | Go | Go | Go Service | 62 | 352 | passed | 23.955s |
| argoproj/argo-rollouts | Go | Go | Go Service | 13 | 300 | passed | 18.347s |
| apache/parquet-java | Java | Java | Java Maven/Gradle | 8 | 18 | passed | 31.887s |
| supabase/agent-skills | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 1.853s |
| supabase/mcp | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 10 | 57 | passed | 13.015s |
| argoproj/argo-events | Go | Go | Go Service | 11 | 282 | passed | 10.704s |
| supabase/supabase-py | Python | Python | FastAPI | 8 | 276 | passed | 18.286s |
| TryGhost/Casper | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 2.833s |
| apache/activemq | Java | Java | Java Maven/Gradle | 6 | 80 | passed | 43.003s |
| supabase/etl | Rust | Rust | Axum / Actix / Rocket | 17 | 269 | passed | 11.144s |
| mattermost/desktop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 26 | 231 | passed | 31.116s |
| home-assistant/apps | Container / Helm / IaC | Container / Helm / IaC | Container | 5 | 3 | passed | 1.543s |
| grafana/grafana-zabbix | JavaScript/TypeScript | Go | Unknown | 9 | 80 | passed | 5.766s |
| apache/fluss | Java | Java | Java Maven/Gradle | 19 | 444 | passed | 52.804s |
| nextcloud/spreed | JavaScript/TypeScript | PHP | PHP Composer | 39 | 250 | passed | 32.246s |
| getsentry/sentry-python | Python | Python | Django | 24 | 86 | passed | 28.827s |
| argoproj/argocd-example-apps | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 54 | passed | 0.922s |
| grafana/beyla | Go | Go | Go Service | 36 | 283 | passed | 35.791s |
| mastodon/mastodon-android | Java | Java | Spring Boot | 4 | 0 | passed | 16.55s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 3.193s |
| apache/auron | Rust | Java | Java Maven/Gradle | 18 | 249 | passed | 15.55s |
| getsentry/sentry-react-native | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 26 | 137 | passed | 24.719s |
| supabase/postgres | Container / Helm / IaC | Go | Go Service | 21 | 54 | passed | 6.275s |
| calcom/sans | Python | Python | Unknown | 0 | 0 | passed | 26.341s |
| mastodon/documentation | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 0 | passed | 7.938s |
| RocketChat/Rocket.Chat.Electron | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 197 | passed | 24.359s |
| nextcloud/vm | Container / Helm / IaC | PHP | Unknown | 6 | 1 | passed | 2.325s |
| getsentry/sentry-java | Java | Java | Spring Boot | 25 | 344 | passed | 38.516s |
| getsentry/sentry-laravel | PHP | PHP | Laravel | 4 | 143 | passed | 2.892s |
| n8n-io/n8n-nodes-starter | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 5 | 1 | passed | 2.414s |
| getsentry/skills | Python | Python | Unknown | 0 | 0 | passed | 2.825s |
| getsentry/sentry-go | Go | Go | Go Gin / Echo / Fiber | 6 | 232 | passed | 2.61s |
| nextcloud/mail | JavaScript/TypeScript | PHP | PHP Composer | 23 | 250 | passed | 14.691s |
| supabase/edge-runtime | Rust | JavaScript/TypeScript | React (Vite) | 6 | 132 | passed | 20.092s |
| keycloak/terraform-provider-keycloak | Go | Go | Go Service | 5 | 250 | passed | 7.801s |
| apache/camel-k | Go | Go | Go Service | 23 | 300 | passed | 16.092s |
| supabase/wrappers | Rust | Rust | Rust Cargo | 8 | 150 | passed | 5.563s |
| zulip/zulip-terminal | Python | Python | Unknown | 2 | 0 | passed | 5.331s |
| supabase/supabase-kt | Java | Java | Java Maven/Gradle | 9 | 0 | passed | 5.192s |
| grafana/gcx | Go | Go | Go Service | 10 | 250 | passed | 15.853s |
| apache/wicket | Java | Java | Spring Boot | 1 | 70 | passed | 34.441s |
| TryGhost/docker-library-ghost | Container / Helm / IaC | Container / Helm / IaC | Container | 3 | 4 | passed | 1.011s |
| getsentry/sentry-dotnet | .NET | .NET | ASP.NET Core | 19 | 157 | passed | 29.85s |
| metabase/dataset-generator | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 12 | passed | 3.018s |
| argoproj/argoproj | Python | Python | Unknown | 0 | 0 | passed | 1.612s |
| keycloak/keycloak-nodejs-connect | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 30 | passed | 3.23s |
| getsentry/sentry-symfony | PHP | PHP | Symfony | 4 | 233 | passed | 3.245s |
| nextcloud/photos | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 26 | 1 | passed | 76.873s |
| supabase/supabase-csharp | .NET | .NET | ASP.NET Core | 5 | 109 | passed | 29.714s |
| grafana/k8s-monitoring-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 9 | 250 | passed | 20.517s |
| nextcloud/documentation | JavaScript/TypeScript | Python | Unknown | 20 | 0 | passed | 22.304s |
| discourse/logster | Ruby | Ruby | Ruby on Rails | 1 | 55 | passed | 4.827s |
| getsentry/spotlight | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 108 | passed | 9.53s |
| n8n-io/skills | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 2.103s |
| getsentry/symbolic | Rust | Rust | Rust Cargo | 6 | 164 | passed | 26.018s |
| discourse/wp-discourse | PHP | PHP | PHP Composer | 4 | 95 | passed | 2.472s |
| langfuse/langfuse-python | Python | Python | Unknown | 9 | 35 | passed | 19.686s |
| bitwarden/sdk-sm | Rust | Rust | Axum / Actix / Rocket | 46 | 80 | passed | 5.231s |
| TryGhost/Starter | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 2.019s |
| grafana/grafana-kiosk | Go | Go | Go Service | 5 | 38 | passed | 1.793s |
| nextcloud/richdocuments | JavaScript/TypeScript | PHP | PHP Composer | 23 | 197 | passed | 6.11s |
| TryGhost/express-hbs | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 20 | passed | 21.439s |
| directus/rstore | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 46 | passed | 31.733s |
| getsentry/symbolicator | Rust | Rust | Axum / Actix / Rocket | 9 | 158 | passed | 6.756s |
| twentyhq/favicon | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 8 | passed | 2.111s |
| supabase/dbdev | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 10 | 26 | passed | 4.325s |
| getsentry/warden | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 10 | 64 | passed | 24.728s |
| home-assistant/home-assistant-js-websocket | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 2.843s |
| getsentry/snuba | Python | Python | Flask | 15 | 179 | passed | 31.95s |
| zulip/python-zulip-api | Python | Python | Unknown | 2 | 10 | passed | 6.705s |
| backstage/mkdocs-monorepo-plugin | Python | Python | Unknown | 2 | 0 | passed | 2.382s |
| grafana/alloy-scenarios | Python | Python | Flask | 4 | 9 | passed | 4.705s |
| TryGhost/action-deploy-theme | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 2.014s |
| supabase/supabase-grafana | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 5 | passed | 1.179s |
| nextcloud/forms | JavaScript/TypeScript | PHP | Symfony | 24 | 236 | passed | 10.63s |
| supabase/pg_net | Python | Python | Unknown | 1 | 0 | passed | 1.13s |
| nextcloud/groupfolders | PHP | PHP | PHP Composer | 24 | 241 | passed | 4.811s |
| apache/cayenne | Java | Java | Spring Boot | 5 | 25 | passed | 29.784s |
| backstage/community | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 0 | 1 | passed | 1.594s |
| langfuse/skills | Python | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 1.488s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.73s |
| nextcloud/twofactor_totp | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 19 | 1 | passed | 9.833s |
| bitwarden/directory-connector | JavaScript/TypeScript | JavaScript/TypeScript | Angular | 11 | 72 | passed | 6.989s |
| home-assistant/docker | Container / Helm / IaC | Python | Unknown | 5 | 0 | passed | 1.34s |
| bitwarden/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 1 | passed | 3.363s |
| argoproj/argoproj-deployments | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 93 | passed | 1.342s |
| medusajs/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 72 | passed | 13.594s |
| langfuse/langfuse-k8s | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 5 | 79 | passed | 1.998s |
| mastodon/joinmastodon | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 27 | passed | 6.325s |
| home-assistant/cli | Go | Go | Go Service | 5 | 195 | passed | 1.255s |
| keycloak/keycloak-community | JavaScript/TypeScript | Ruby | Ruby | 0 | 0 | passed | 3.691s |
| grafana/grafana-foundation-sdk | PHP | Java | Java Maven/Gradle | 8 | 17 | passed | 36.787s |
| medusajs/medusa-eats | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 61 | passed | 2.751s |
| grafana/ai-sdk | Go | Go | Go Service | 6 | 257 | passed | 26.527s |
| mattermost/mattermost-plugin-agents | Go | Go | Go Gin / Echo / Fiber | 11 | 448 | passed | 30.542s |
| argoproj/argo-ui | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 102 | passed | 5.73s |
| argoproj/rollouts-demo | Go | Go | Go Service | 0 | 43 | passed | 1.049s |
| medusajs/docker-medusa | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 0.793s |
| grafana/grafana-ansible-collection | Python | Python | Unknown | 8 | 0 | passed | 2.219s |
| TryGhost/ActivityPub | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 8 | 74 | passed | 11.285s |
| medusajs/medusa-agent-skills | JavaScript/TypeScript | Unknown | Unknown | 2 | 0 | passed | 1.594s |
| bitwarden/agent-access | Rust | Rust | Rust Cargo | 4 | 76 | passed | 3.107s |
| medusajs/medusa-starter-default | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 3 | passed | 2.11s |
| PostHog/wizard | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 9 | 365 | passed | 47.8s |
| mattermost/mattermost-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 125 | passed | 1.645s |
| nextcloud/files_mindmap | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 8 | 1 | passed | 9.605s |
| mastodon/chart | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 1 | 35 | passed | 1.054s |
| bitwarden/passkeys-index | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 1 | 2 | passed | 5.101s |
| backstage/demo | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 16 | passed | 2.981s |
| nextcloud/user_oidc | PHP | PHP | Symfony | 15 | 112 | passed | 3.934s |
| PostHog/duckgres | Go | Go | Go Gin / Echo / Fiber | 13 | 322 | passed | 17.352s |
| backstage/software-templates | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 6 | passed | 1.917s |
| mattermost/mattermost-plugin-github | Go | JavaScript/TypeScript | React (Vite) | 5 | 12 | passed | 4.411s |
| keycloak/keycloak-benchmark | Java | Java | Quarkus | 30 | 59 | passed | 5.576s |
| langfuse/langfuse-js | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 163 | passed | 13.559s |
| apache/airflow-site | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 32.972s |
| mastodon/mastodon-api | Ruby | Ruby | Ruby | 1 | 74 | passed | 1.995s |
| langfuse/mcp-server-langfuse | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 1.84s |
| triggerdotdev/apihero | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 232 | passed | 18.492s |
| calcom/sans-ui | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 1 | passed | 27.402s |
| appwrite/templates | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 18 | passed | 3.491s |
| RocketChat/EmbeddedChat | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 7 | 139 | passed | 18.001s |
| goharbor/harbor-cli | Go | Go | Go Service | 2 | 254 | passed | 4.611s |
| medusajs/dtc-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 48 | passed | 11.76s |
| bitwarden/ai-plugins | JavaScript/TypeScript | JavaScript/TypeScript | React | 7 | 5 | passed | 6.511s |
| chatwoot/ai-agents | Ruby | Ruby | Ruby | 2 | 79 | passed | 2.612s |
| mattermost/mattermost-plugin-gitlab | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 15 | passed | 21.656s |
| mattermost/mattermost-plugin-starter-template | Go | Go | Go Service | 3 | 17 | passed | 1.828s |
| nextcloud/notifications | JavaScript/TypeScript | PHP | Symfony | 27 | 88 | passed | 6.241s |
| langfuse/oss-llmops-stack | Container / Helm / IaC | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 2.305s |
| goharbor/terraform-provider-harbor | Go | Go | Go Service | 4 | 119 | passed | 1.72s |
| mattermost/mattermost-plugin-calls | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 312 | passed | 17.684s |
| bitwarden/passwordless-server | .NET | .NET | ASP.NET Core | 8 | 83 | passed | 12.036s |
| nextcloud/activity | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | failed | 0.403s |
| RocketChat/Rocket.Chat.js.SDK | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 4 | passed | 2.766s |
| mattermost/mattermost-plugin-boards | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 95 | passed | 18.507s |
| TryGhost/SDK | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 2 | 16 | passed | 5.498s |
| n8n-io/n8n-docker-caddy | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.72s |
| home-assistant/companion.home-assistant | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 1 | passed | 3.267s |
| nextcloud/serverinfo | JavaScript/TypeScript | PHP | PHP Composer | 23 | 174 | passed | 6.207s |
| harness/harness-skills | Python | Python | Unknown | 1 | 0 | passed | 3.687s |
| grafana/agento11y | Go | Go | Go Service | 13 | 281 | passed | 35.52s |
| TryGhost/Source | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 2.589s |
| triggerdotdev/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 87 | passed | 26.258s |
| plausible/ecto_ch | Elixir | Elixir | Elixir Mix | 1 | 53 | passed | 2.258s |
| nextcloud/viewer | Container / Helm / IaC | Unknown | Unknown | 3 | 0 | passed | 0.852s |
| nextcloud/twofactor_gateway | PHP | PHP | Symfony | 19 | 250 | passed | 5.313s |
| owncloud/richdocuments | JavaScript/TypeScript | PHP | Symfony | 6 | 47 | passed | 3.126s |
| bitwarden/sdk-internal | Rust | Rust | Rust Cargo | 26 | 258 | passed | 35.381s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.771s |
| backstage/mkdocs-techdocs-core | Python | Python | Unknown | 6 | 0 | passed | 1.418s |
| mastodon/fediverse_auxiliary_service_provider_specifications | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.395s |
| harness/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 25 | passed | 53.809s |
| mattermost/mattermost-plugin-zoom | Go | JavaScript/TypeScript | React (Vite) | 4 | 6 | passed | 3.302s |
| mattermost/mattermost-plugin-jira | Go | JavaScript/TypeScript | React (Vite) | 4 | 16 | passed | 7.536s |
| nextcloud/user_saml | PHP | PHP | PHP Composer | 16 | 101 | passed | 4.777s |
| grafana/cog | Go | Go | Go Service | 4 | 250 | passed | 6.225s |
| appwrite/sdk-for-cli | Go | Go | Go Service | 1 | 252 | passed | 7.348s |
| keycloak/keycloak-oauth-sig | Container / Helm / IaC | Go | Go Service | 1 | 8 | passed | 12.602s |
| nextcloud/unsplash | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 2.609s |
| mattermost/mattermost-plugin-playbooks | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 287 | passed | 32.761s |
| PostHog/ai-plugin | Python | Python | Unknown | 2 | 0 | passed | 1.69s |
| goharbor/acceleration-service | Go | Go | Go Gin / Echo / Fiber | 6 | 49 | passed | 2.676s |
| keycloak/keycloak-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 3 | passed | 2.85s |
| bitwarden/sm-action | Rust | Rust | Rust Cargo | 3 | 3 | passed | 1.879s |
| TryGhost/knex-migrator | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 2.947s |
| grafana/tempo-operator | Go | Go | Go Service | 10 | 300 | passed | 29.255s |
| zulip/zulip-archive | Python | Python | Unknown | 2 | 0 | passed | 1.606s |
| appwrite/sdk-for-go | Go | Go | Unknown | 1 | 250 | passed | 6.589s |
| mattermost/mattermost-plugin-demo | Go | JavaScript/TypeScript | React (Vite) | 2 | 156 | passed | 2.898s |
| zulip/zulipbot | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 2 | passed | 2.452s |
| PostHog/posthog-android | Java | Java | Spring Boot | 11 | 3 | passed | 17.872s |
| home-assistant/builder | Container / Helm / IaC | Container / Helm / IaC | Container | 4 | 1 | passed | 0.99s |
| triggerdotdev/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 0.861s |
| zulip/zulip-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 1 | passed | 2.05s |
| saleor/saleor-app-template | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 4 | 12 | passed | 11.372s |
| discourse/discourse-activity-pub | Ruby | Ruby | Ruby on Rails | 2 | 250 | passed | 5.796s |
| directus/mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 2.775s |
| immich-app/base-images | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 6 | 2 | passed | 1.002s |
| plausible/ch | Elixir | Elixir | Elixir Mix | 1 | 40 | passed | 1.649s |
| TryGhost/gscan | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 38 | passed | 4.56s |
| TryGhost/Edition | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 2.455s |
| goharbor/community | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 8.544s |
| grafana/grafana-csv-datasource | JavaScript/TypeScript | Go | Go Service | 5 | 11 | passed | 1.876s |
| plausible/wordpress | PHP | PHP | PHP Composer | 3 | 233 | passed | 3.958s |
| medusajs/gatsby-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 5 | passed | 2.286s |
| chatwoot/chatwoot-react-native-widget | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 2 | passed | 1.873s |
| discourse/discourse-mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 2 | passed | 4.732s |
| PostHog/skills | Python | Python | Unknown | 1 | 0 | passed | 2.524s |
| home-assistant/version | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 1.453s |
| keycloak/keycloak-client | Java | Java | Java Maven/Gradle | 7 | 15 | passed | 11.232s |
| directus/vue-split-panel | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 1 | passed | 5.967s |
| langfuse/langfuse-java | Java | Java | Java Maven/Gradle | 3 | 1 | passed | 6.235s |
| PostHog/context-mill | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 8 | 232 | passed | 25.361s |
| appwrite/mcp | Python | Rust | Axum / Actix / Rocket | 6 | 31 | passed | 5.122s |
| appwrite/playground-for-python | Python | Python | Unknown | 0 | 0 | passed | 1.129s |
| appwrite/playground-for-android | Java | Java | Java Maven/Gradle | 1 | 0 | passed | 1.832s |
| medusajs/medusa-express-nextjs | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 1.877s |
| grafana/grafana-plugin-sdk-rust | Rust | Rust | Rust Cargo | 3 | 33 | passed | 1.742s |
| TryGhost/migrate | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 40 | passed | 18.046s |
| n8n-io/n8n-heroku | Container / Helm / IaC | Container / Helm / IaC | Container | 0 | 1 | passed | 0.623s |
| grafana/traces-drilldown | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 14 | 60 | passed | 8.313s |
| saleor/cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 5 | 2 | passed | 6.106s |
| langfuse/langfuse-cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 4.742s |
| mattermost/mattermost-load-test-ng | Go | Go | Go Service | 1 | 253 | passed | 7.568s |
| bitwarden/passwordless-client-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 6 | passed | 2.279s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.917s |
| grafana/unused | Go | Go | Go Service | 2 | 50 | passed | 1.805s |
| RocketChat/rocketchat-compose | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 28 | passed | 1.259s |
| langfuse/langfuse-terraform-aws | Container / Helm / IaC | Container / Helm / IaC | Terraform / IaC | 3 | 24 | passed | 1.68s |
| langfuse/langfuse-workshop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 5 | passed | 2.73s |
| bitwarden/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 12 | 65 | passed | 1.532s |
| PostHog/posthog-rs | Rust | Rust | Axum / Actix / Rocket | 9 | 250 | passed | 6.242s |
| mattermost/mattermost-plugin-wrangler | Go | JavaScript/TypeScript | React (Vite) | 3 | 3 | passed | 2.191s |
| plausible/website | JavaScript/TypeScript | Ruby | Ruby | 1 | 1 | passed | 8.804s |
| keycloak/keycloak-k8s-resources | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.707s |
| umami-software/zen | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 161 | passed | 6.064s |
| medusajs/b2b-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 151 | passed | 11.17s |
| woodpecker-ci/autoscaler | Go | Go | Go Service | 0 | 93 | passed | 2.908s |
| metabase/agent-skills | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.452s |
| n8n-io/task-runner-launcher | Go | Go | Go Service | 3 | 30 | passed | 1.837s |
| PostHog/posthog-go | Go | Go | Go Service | 11 | 251 | passed | 5.665s |
| mattermost/mattermost-plugin-google-calendar | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 3 | 9 | passed | 3.733s |
| saleor/app-sdk | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 7 | passed | 5.625s |
| triggerdotdev/schema-infer | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 2.389s |
| bitwarden/passwordless-dotnet | .NET | .NET | ASP.NET Core | 1 | 17 | passed | 3.132s |
| TryGhost/gctools | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 4.417s |
| bitwarden/key-connector | .NET | .NET | ASP.NET Core | 6 | 31 | passed | 2.246s |
| goharbor/go-client | Go | Go | Unknown | 2 | 250 | passed | 4.502s |
| PostHog/hoglake | Java | Java | Unknown | 19 | 63 | passed | 27.413s |
| grafana/alloy-modules | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 6 | 1 | passed | 2.35s |
| home-assistant/services.home-assistant.io | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 1.405s |
| TryGhost/nodecmsguide | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 2 | 4 | passed | 2.193s |
