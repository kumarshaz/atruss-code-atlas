# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-13_22-16-08`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-13T22:16:08Z -> 2026-12-13T22:38:04Z
- **Repositories Evaluated**: 320
- **Crash-Free Completion**: 316/320 (98.75%)
- **Classification Accuracy**: 270/316 (85.44%)
- **Pipeline Parse Rate**: 272/320 (85.0%)
- **Average Runtime / Repo**: 22.734s
- **SLA Compliance (<=180s)**: 316/320 (98.75%)
- **Anomalies Recorded**: 50

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 7 | 7 | 7/7 | 20.28s |
| Container / Helm / IaC | 54 | 53 | 32/54 | 7.27s |
| Elixir | 6 | 6 | 6/6 | 11.911s |
| Go | 49 | 49 | 44/49 | 24.712s |
| Java | 20 | 20 | 20/20 | 36.961s |
| JavaScript/TypeScript | 123 | 121 | 107/123 | 26.711s |
| PHP | 13 | 13 | 11/13 | 13.971s |
| Python | 28 | 27 | 25/28 | 30.535s |
| Ruby | 7 | 7 | 7/7 | 20.639s |
| Rust | 13 | 13 | 11/13 | 19.388s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 11.77s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 4.846s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 3.396s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 6.264s |
| jeffrafter/example-github-action-typescript | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 3.949s |
| benchmark-action/github-action-benchmark | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 16 | 10 | passed | 4.912s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.881s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 2.88s |
| immich-app/immich | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 261 | passed | 91.569s |
| grafana/grafana | JavaScript/TypeScript | Go | Go Service | 107 | 261 | passed | 126.064s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 7.585s |
| pocketbase/pocketbase | Go | Go | Go Service | 1 | 251 | passed | 32.494s |
| go-gitea/gitea | Go | Go | Go Service | 18 | 250 | passed | 32.022s |
| laurent22/joplin | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 11 | 476 | passed | 140.445s |
| TryGhost/Ghost | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 2168 | passed | 141.012s |
| mastodon/mastodon | Ruby | Ruby | Ruby on Rails | 19 | 255 | passed | 63.092s |
| calcom/cal.diy | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 50 | 1685 | passed | 83.526s |
| umami-software/umami | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 613 | passed | 52.006s |
| chatwoot/chatwoot | Ruby | Ruby | Ruby on Rails | 17 | 253 | passed | 54.156s |
| mattermost/mattermost | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 64 | 390 | passed | 183.973s |
| directus/directus | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 17 | 437 | passed | 72.108s |
| plausible/analytics | Elixir | Elixir | Phoenix | 15 | 459 | passed | 34.376s |
| goharbor/harbor | Go | Go | Go Service | 11 | 5 | passed | 25.264s |
| grafana/loki | Go | Go | Go Service | 25 | 270 | passed | 71.214s |
| zulip/zulip | Python | Python | Django | 8 | 109 | passed | 130.147s |
| argoproj/argo-cd | Go | Go | Go Service | 18 | 280 | passed | 72.014s |
| saleor/saleor | Python | Python | Django | 22 | 97 | passed | 104.317s |
| argoproj/argo-workflows | Go | Go | Go Service | 18 | 290 | passed | 41.399s |
| nextcloud/all-in-one | PHP | PHP | PHP Composer | 32 | 69 | passed | 6.639s |
| getsentry/self-hosted | Container / Helm / IaC | Python | Unknown | 7 | 3 | passed | 3.248s |
| woodpecker-ci/woodpecker | Go | Go | Go Gin / Echo / Fiber | 0 | 266 | passed | 23.392s |
| supabase/realtime | Elixir | Elixir | Phoenix | 22 | 253 | passed | 19.13s |
| home-assistant/operating-system | Python | Python | Unknown | 10 | 0 | passed | 6.855s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 2.358s |
| home-assistant/frontend | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 24 | 100 | passed | 68.62s |
| grafana/mimir | Go | Go | Go Service | 19 | 306 | passed | 138.451s |
| nextcloud/desktop | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | timeout | 190.003s |
| plausible/community-edition | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.959s |
| pocketbase/js-sdk | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 19 | passed | 3.492s |
| medusajs/nextjs-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 23 | passed | 5.148s |
| supabase/auth | Go | Go | Go Service | 5 | 250 | passed | 9.168s |
| argoproj/argo-helm | Container / Helm / IaC | Python | Unknown | 10 | 304 | passed | 9.89s |
| keycloak/keycloak-quickstarts | Java | Java | Spring Boot | 6 | 60 | passed | 9.266s |
| supabase/supavisor | Elixir | Elixir | Phoenix | 7 | 254 | passed | 7.484s |
| home-assistant/supervisor | Python | Python | Django | 9 | 27 | passed | 81.873s |
| owncloud/ocis | Go | Go | Go Service | 14 | 320 | passed | 66.439s |
| grafana/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 9 | 253 | passed | 5.482s |
| discourse/discourse_docker | Container / Helm / IaC | Ruby | Ruby | 3 | 12 | passed | 2.472s |
| n8n-io/n8n-hosting | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 6 | 205 | passed | 4.143s |
| saleor/storefront | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 6 | 313 | passed | 29.116s |
| goharbor/harbor-helm | Container / Helm / IaC | Go | Unknown | 5 | 4 | passed | 2.893s |
| keycloak/keycloak-containers | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.921s |
| supabase/storage | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 7 | 142 | passed | 53.307s |
| saleor/saleor-dashboard | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 3272 | passed | 175.417s |
| zulip/zulip-desktop | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 4.383s |
| bitwarden/self-host | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 5 | 2 | passed | 1.904s |
| saleor/saleor-platform | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 2 | passed | 0.935s |
| zulip/docker-zulip | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 7 | 19 | passed | 2.847s |
| pocketbase/dart-sdk | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.53s |
| owncloud/web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 10 | 54 | passed | 57.116s |
| mattermost/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 5 | passed | 1.115s |
| TryGhost/Ghost-CLI | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 4 | 4 | passed | 9.234s |
| backstage/community-plugins | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | timeout | 190.224s |
| appwrite/console | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 8 | 1 | passed | 37.722s |
| goharbor/harbor-operator | Go | Go | Go Service | 8 | 362 | passed | 50.734s |
| RocketChat/Docker.Official.Image | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 5 | passed | 1.458s |
| open-runtimes/open-runtimes | PHP | JavaScript/TypeScript | Next.js | 3 | 103 | passed | 17.624s |
| backstage/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 7 | 48 | passed | 2.134s |
| mattermost/mattermost-operator | Go | Go | Go Service | 4 | 179 | passed | 5.635s |
| drone-runners/drone-runner-kube | Go | Go | Go Service | 0 | 67 | passed | 2.59s |
| drone-runners/drone-runner-docker | Go | Go | Go Service | 0 | 52 | passed | 2.406s |
| TryGhost/ghost-docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 6 | passed | 0.995s |
| chatwoot/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 15 | passed | 1.331s |
| PostHog/charts-clickhouse | Python | Python | Unknown | 15 | 137 | passed | 7.281s |
| PostHog/posthog-python | Python | Python | FastAPI | 12 | 48 | passed | 68.762s |
| owncloud/ocis-charts | Container / Helm / IaC | Go | Unknown | 0 | 184 | passed | 6.957s |
| woodpecker-ci/helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 45 | passed | 1.61s |
| RocketChat/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 4 | 77 | passed | 3.495s |
| kumarshaz/atruss-code-atlas | Python | Unknown | Unknown | 0 | 0 | timeout | 183.095s |
| n8n-io/self-hosted-ai-starter-kit | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 1.31s |
| triggerdotdev/jsonhero-web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 147 | passed | 5.471s |
| bitwarden/android | Java | Java | Unknown | 22 | 1 | passed | 67.674s |
| owncloud/core | PHP | PHP | Symfony | 12 | 250 | passed | 33.352s |
| getsentry/sentry-javascript | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 26 | 1397 | passed | 76.337s |
| supabase/supabase-js | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 17 | 45 | passed | 36.668s |
| owncloud/android | Java | Java | Java Maven/Gradle | 11 | 0 | passed | 34.585s |
| home-assistant/android | Java | Java | Unknown | 15 | 1 | passed | 58.276s |
| grafana/alloy | Go | Go | Go Service | 62 | 349 | passed | 43.176s |
| argoproj/argo-rollouts | Go | Go | Go Service | 13 | 300 | passed | 36.495s |
| apache/parquet-java | Java | Java | Java Maven/Gradle | 8 | 18 | passed | 54.892s |
| supabase/agent-skills | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 2.163s |
| supabase/mcp | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 7 | 37 | passed | 19.587s |
| argoproj/argo-events | Go | Go | Go Service | 11 | 281 | passed | 18.813s |
| supabase/supabase-py | Python | Python | FastAPI | 7 | 263 | passed | 28.609s |
| TryGhost/Casper | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.961s |
| apache/activemq | Java | Java | Java Maven/Gradle | 6 | 79 | passed | 79.433s |
| supabase/etl | Rust | Rust | Axum / Actix / Rocket | 17 | 270 | passed | 19.463s |
| mattermost/desktop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 25 | 230 | passed | 56.163s |
| home-assistant/apps | Container / Helm / IaC | Container / Helm / IaC | Container | 5 | 3 | passed | 2.227s |
| grafana/grafana-zabbix | JavaScript/TypeScript | Go | Unknown | 9 | 78 | passed | 7.793s |
| apache/fluss | Java | Java | Java Maven/Gradle | 20 | 442 | passed | 85.885s |
| nextcloud/spreed | JavaScript/TypeScript | PHP | PHP Composer | 40 | 250 | passed | 65.052s |
| getsentry/sentry-python | Python | Python | Django | 24 | 84 | passed | 43.248s |
| argoproj/argocd-example-apps | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 54 | passed | 1.144s |
| grafana/beyla | Go | Go | Go Service | 38 | 248 | passed | 68.725s |
| mastodon/mastodon-android | Java | Java | Spring Boot | 4 | 0 | passed | 27.061s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 5.966s |
| apache/auron | Rust | Java | Java Maven/Gradle | 18 | 249 | passed | 30.043s |
| getsentry/sentry-react-native | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 25 | 135 | passed | 47.971s |
| supabase/postgres | Container / Helm / IaC | Go | Go Service | 25 | 54 | passed | 11.47s |
| calcom/sans | Python | Python | Unknown | 0 | 0 | passed | 50.437s |
| mastodon/documentation | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 0 | passed | 13.855s |
| RocketChat/Rocket.Chat.Electron | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 179 | passed | 34.903s |
| nextcloud/vm | Container / Helm / IaC | PHP | Unknown | 6 | 1 | passed | 2.382s |
| getsentry/sentry-java | Java | Java | Spring Boot | 24 | 344 | passed | 74.112s |
| getsentry/sentry-laravel | PHP | PHP | Laravel | 4 | 141 | passed | 4.903s |
| n8n-io/n8n-nodes-starter | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 5 | 1 | passed | 2.608s |
| getsentry/skills | Python | Python | Unknown | 0 | 0 | passed | 3.333s |
| getsentry/sentry-go | Go | Go | Go Gin / Echo / Fiber | 6 | 232 | passed | 5.438s |
| nextcloud/mail | JavaScript/TypeScript | PHP | PHP Composer | 25 | 250 | passed | 25.452s |
| supabase/edge-runtime | Rust | JavaScript/TypeScript | React (Vite) | 6 | 131 | passed | 30.76s |
| keycloak/terraform-provider-keycloak | Go | Go | Go Service | 5 | 250 | passed | 14.464s |
| apache/camel-k | Go | Go | Go Service | 23 | 300 | passed | 37.272s |
| supabase/wrappers | Rust | Rust | Rust Cargo | 8 | 146 | passed | 9.051s |
| zulip/zulip-terminal | Python | Python | Unknown | 2 | 0 | passed | 8.732s |
| supabase/supabase-kt | Java | Java | Java Maven/Gradle | 9 | 0 | passed | 10.352s |
| grafana/gcx | Go | Go | Go Service | 10 | 250 | passed | 31.584s |
| apache/wicket | Java | Java | Spring Boot | 1 | 63 | passed | 64.363s |
| TryGhost/docker-library-ghost | Container / Helm / IaC | Container / Helm / IaC | Container | 3 | 4 | passed | 1.378s |
| getsentry/sentry-dotnet | .NET | .NET | ASP.NET Core | 19 | 157 | passed | 49.484s |
| metabase/dataset-generator | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 12 | passed | 3.112s |
| argoproj/argoproj | Python | Python | Unknown | 0 | 0 | passed | 2.255s |
| keycloak/keycloak-nodejs-connect | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 30 | passed | 4.176s |
| getsentry/sentry-symfony | PHP | PHP | Symfony | 4 | 234 | passed | 5.603s |
| nextcloud/photos | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 26 | 1 | passed | 91.053s |
| supabase/supabase-csharp | .NET | .NET | ASP.NET Core | 5 | 94 | passed | 50.59s |
| grafana/k8s-monitoring-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 9 | 250 | passed | 43.114s |
| nextcloud/documentation | JavaScript/TypeScript | Python | Unknown | 20 | 0 | passed | 40.416s |
| discourse/logster | Ruby | Ruby | Ruby on Rails | 1 | 55 | passed | 11.616s |
| getsentry/spotlight | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 108 | passed | 17.459s |
| n8n-io/skills | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.681s |
| getsentry/symbolic | Rust | Rust | Rust Cargo | 6 | 135 | passed | 45.865s |
| discourse/wp-discourse | PHP | PHP | PHP Composer | 4 | 95 | passed | 4.53s |
| langfuse/langfuse-python | Python | Python | Unknown | 9 | 35 | passed | 35.472s |
| bitwarden/sdk-sm | Rust | Rust | Axum / Actix / Rocket | 46 | 80 | passed | 8.323s |
| TryGhost/Starter | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 2.141s |
| grafana/grafana-kiosk | Go | Go | Go Service | 5 | 38 | passed | 2.664s |
| nextcloud/richdocuments | JavaScript/TypeScript | PHP | PHP Composer | 23 | 190 | passed | 11.098s |
| TryGhost/express-hbs | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 20 | passed | 32.86s |
| directus/rstore | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 34 | passed | 43.942s |
| getsentry/symbolicator | Rust | Rust | Axum / Actix / Rocket | 9 | 156 | passed | 9.056s |
| twentyhq/favicon | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 8 | passed | 2.753s |
| supabase/dbdev | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 10 | 26 | passed | 7.864s |
| getsentry/warden | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 10 | 64 | passed | 41.519s |
| home-assistant/home-assistant-js-websocket | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 2.677s |
| getsentry/snuba | Python | Python | Flask | 15 | 179 | passed | 49.866s |
| zulip/python-zulip-api | Python | Python | Unknown | 2 | 10 | passed | 10.208s |
| backstage/mkdocs-monorepo-plugin | Python | Python | Unknown | 2 | 0 | passed | 2.686s |
| grafana/alloy-scenarios | Python | Python | Flask | 4 | 9 | passed | 7.893s |
| TryGhost/action-deploy-theme | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 2.597s |
| supabase/supabase-grafana | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 5 | passed | 2.22s |
| nextcloud/forms | JavaScript/TypeScript | PHP | PHP Composer | 24 | 159 | passed | 13.097s |
| supabase/pg_net | Python | Python | Unknown | 1 | 0 | passed | 1.481s |
| nextcloud/groupfolders | PHP | PHP | PHP Composer | 24 | 249 | passed | 7.032s |
| apache/cayenne | Java | Java | Spring Boot | 4 | 25 | passed | 55.16s |
| backstage/community | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 0 | 1 | passed | 1.737s |
| langfuse/skills | Python | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 2.115s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 3.292s |
| nextcloud/twofactor_totp | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 18 | 1 | passed | 15.472s |
| bitwarden/directory-connector | JavaScript/TypeScript | JavaScript/TypeScript | Angular | 11 | 72 | passed | 14.794s |
| home-assistant/docker | Container / Helm / IaC | Python | Unknown | 5 | 0 | passed | 1.924s |
| bitwarden/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 1 | passed | 4.745s |
| argoproj/argoproj-deployments | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 93 | passed | 1.807s |
| medusajs/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 72 | passed | 24.791s |
| langfuse/langfuse-k8s | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 5 | 77 | passed | 2.162s |
| mastodon/joinmastodon | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 27 | passed | 11.746s |
| home-assistant/cli | Go | Go | Go Service | 5 | 195 | passed | 2.451s |
| keycloak/keycloak-community | JavaScript/TypeScript | Ruby | Ruby | 0 | 0 | passed | 6.496s |
| grafana/grafana-foundation-sdk | PHP | Java | Java Maven/Gradle | 8 | 17 | passed | 70.866s |
| medusajs/medusa-eats | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 61 | passed | 4.595s |
| grafana/ai-sdk | Go | Go | Go Service | 6 | 257 | passed | 44.367s |
| mattermost/mattermost-plugin-agents | Go | Go | Go Gin / Echo / Fiber | 11 | 449 | passed | 48.98s |
| argoproj/argo-ui | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 102 | passed | 8.732s |
| argoproj/rollouts-demo | Go | Go | Go Service | 0 | 43 | passed | 1.356s |
| medusajs/docker-medusa | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 1.043s |
| grafana/grafana-ansible-collection | Python | Python | Unknown | 8 | 0 | passed | 3.5s |
| TryGhost/ActivityPub | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 8 | 74 | passed | 18.469s |
| medusajs/medusa-agent-skills | JavaScript/TypeScript | Unknown | Unknown | 2 | 0 | passed | 2.417s |
| bitwarden/agent-access | Rust | Rust | Rust Cargo | 4 | 76 | passed | 5.388s |
| medusajs/medusa-starter-default | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 3 | passed | 3.017s |
| PostHog/wizard | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 9 | 370 | passed | 83.434s |
| mattermost/mattermost-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 125 | passed | 2.49s |
| nextcloud/files_mindmap | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 8 | 1 | passed | 19.215s |
| mastodon/chart | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 1 | 35 | passed | 1.843s |
| bitwarden/passkeys-index | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 1 | 2 | passed | 7.377s |
| backstage/demo | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 15 | passed | 4.181s |
| nextcloud/user_oidc | PHP | PHP | Symfony | 16 | 112 | passed | 5.275s |
| PostHog/duckgres | Go | Go | Go Gin / Echo / Fiber | 13 | 322 | passed | 32.749s |
| backstage/software-templates | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 6 | passed | 2.236s |
| mattermost/mattermost-plugin-github | Go | JavaScript/TypeScript | React (Vite) | 5 | 12 | passed | 8.766s |
| keycloak/keycloak-benchmark | Java | Java | Quarkus | 30 | 59 | passed | 11.163s |
| langfuse/langfuse-js | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 163 | passed | 20.401s |
| apache/airflow-site | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 59.729s |
| mastodon/mastodon-api | Ruby | Ruby | Ruby | 1 | 74 | passed | 2.939s |
| langfuse/mcp-server-langfuse | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 2.33s |
| triggerdotdev/apihero | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 232 | passed | 30.259s |
| calcom/sans-ui | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 1 | passed | 52.588s |
| appwrite/templates | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 18 | passed | 6.692s |
| RocketChat/EmbeddedChat | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 139 | passed | 27.643s |
| goharbor/harbor-cli | Go | Go | Go Service | 2 | 254 | passed | 7.668s |
| medusajs/dtc-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 48 | passed | 18.558s |
| bitwarden/ai-plugins | JavaScript/TypeScript | JavaScript/TypeScript | React | 7 | 5 | passed | 11.519s |
| chatwoot/ai-agents | Ruby | Ruby | Ruby | 2 | 79 | passed | 3.2s |
| mattermost/mattermost-plugin-gitlab | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 15 | passed | 44.414s |
| mattermost/mattermost-plugin-starter-template | Go | Go | Go Service | 3 | 17 | passed | 2.645s |
| nextcloud/notifications | JavaScript/TypeScript | PHP | Symfony | 26 | 87 | passed | 12.054s |
| langfuse/oss-llmops-stack | Container / Helm / IaC | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 3.997s |
| goharbor/terraform-provider-harbor | Go | Go | Go Service | 4 | 103 | passed | 3.094s |
| mattermost/mattermost-plugin-calls | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 312 | passed | 29.351s |
| bitwarden/passwordless-server | .NET | .NET | ASP.NET Core | 8 | 83 | passed | 17.854s |
| nextcloud/activity | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | failed | 0.517s |
| RocketChat/Rocket.Chat.js.SDK | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 4 | passed | 3.454s |
| mattermost/mattermost-plugin-boards | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 95 | passed | 31.263s |
| TryGhost/SDK | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 2 | 16 | passed | 8.762s |
| n8n-io/n8n-docker-caddy | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.967s |
| home-assistant/companion.home-assistant | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 1 | passed | 4.523s |
| nextcloud/serverinfo | JavaScript/TypeScript | PHP | PHP Composer | 22 | 174 | passed | 9.581s |
| harness/harness-skills | Python | Python | Unknown | 1 | 0 | passed | 5.743s |
| grafana/agento11y | Go | Go | Go Service | 13 | 281 | passed | 63.212s |
| TryGhost/Source | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.566s |
| triggerdotdev/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 56 | passed | 31.345s |
| plausible/ecto_ch | Elixir | Elixir | Elixir Mix | 1 | 53 | passed | 3.016s |
| nextcloud/viewer | Container / Helm / IaC | Unknown | Unknown | 3 | 0 | passed | 1.402s |
| nextcloud/twofactor_gateway | PHP | PHP | Symfony | 19 | 250 | passed | 8.834s |
| owncloud/richdocuments | JavaScript/TypeScript | PHP | Symfony | 6 | 47 | passed | 5.008s |
| bitwarden/sdk-internal | Rust | Rust | Rust Cargo | 26 | 258 | passed | 71.277s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 2.511s |
| backstage/mkdocs-techdocs-core | Python | Python | Unknown | 6 | 0 | passed | 2.648s |
| mastodon/fediverse_auxiliary_service_provider_specifications | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 2.087s |
| harness/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 25 | passed | 76.079s |
| mattermost/mattermost-plugin-zoom | Go | JavaScript/TypeScript | React (Vite) | 4 | 6 | passed | 4.07s |
| mattermost/mattermost-plugin-jira | Go | JavaScript/TypeScript | React (Vite) | 3 | 16 | passed | 8.804s |
| nextcloud/user_saml | PHP | PHP | PHP Composer | 15 | 96 | passed | 5.409s |
| grafana/cog | Go | Go | Go Service | 4 | 250 | passed | 12.205s |
| appwrite/sdk-for-cli | Go | Go | Go Service | 1 | 252 | passed | 12.118s |
| keycloak/keycloak-oauth-sig | Container / Helm / IaC | Go | Go Service | 1 | 8 | passed | 24.789s |
| nextcloud/unsplash | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 3.138s |
| mattermost/mattermost-plugin-playbooks | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 285 | passed | 50.23s |
| PostHog/ai-plugin | Python | Python | Unknown | 2 | 0 | passed | 2.126s |
| goharbor/acceleration-service | Go | Go | Go Gin / Echo / Fiber | 6 | 49 | passed | 3.548s |
| keycloak/keycloak-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 3 | passed | 4.085s |
| bitwarden/sm-action | Rust | Rust | Rust Cargo | 3 | 3 | passed | 2.137s |
| TryGhost/knex-migrator | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 4.002s |
| grafana/tempo-operator | Go | Go | Go Service | 10 | 300 | passed | 58.85s |
| zulip/zulip-archive | Python | Python | Unknown | 2 | 0 | passed | 2.124s |
| appwrite/sdk-for-go | Go | Go | Unknown | 1 | 250 | passed | 14.688s |
| mattermost/mattermost-plugin-demo | Go | JavaScript/TypeScript | React (Vite) | 2 | 156 | passed | 4.289s |
| zulip/zulipbot | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 2 | passed | 3.379s |
| PostHog/posthog-android | Java | Java | Spring Boot | 10 | 3 | passed | 25.692s |
| home-assistant/builder | Container / Helm / IaC | Container / Helm / IaC | Container | 4 | 1 | passed | 1.359s |
| triggerdotdev/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 1.052s |
| zulip/zulip-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 1 | passed | 2.769s |
| saleor/saleor-app-template | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 4 | 12 | passed | 15.531s |
| discourse/discourse-activity-pub | Ruby | Ruby | Ruby on Rails | 2 | 250 | passed | 6.96s |
| directus/mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 3.96s |
| immich-app/base-images | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 6 | 2 | passed | 1.625s |
| plausible/ch | Elixir | Elixir | Elixir Mix | 1 | 40 | passed | 2.59s |
| TryGhost/gscan | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 50 | passed | 7.998s |
| TryGhost/Edition | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 4.002s |
| goharbor/community | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 10.842s |
| grafana/grafana-csv-datasource | JavaScript/TypeScript | Go | Go Service | 5 | 11 | passed | 2.443s |
| plausible/wordpress | PHP | PHP | PHP Composer | 3 | 232 | passed | 5.59s |
| medusajs/gatsby-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 5 | passed | 3.252s |
| chatwoot/chatwoot-react-native-widget | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 2 | passed | 2.848s |
| discourse/discourse-mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 2 | passed | 8.292s |
| PostHog/skills | Python | Python | Unknown | 1 | 0 | passed | 2.501s |
| home-assistant/version | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 1.094s |
| keycloak/keycloak-client | Java | Java | Java Maven/Gradle | 7 | 15 | passed | 21.283s |
| directus/vue-split-panel | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 1 | passed | 8.861s |
| langfuse/langfuse-java | Java | Java | Java Maven/Gradle | 3 | 1 | passed | 12.23s |
| PostHog/context-mill | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 8 | 230 | passed | 40.994s |
| appwrite/mcp | Python | Rust | Axum / Actix / Rocket | 6 | 28 | passed | 5.91s |
| appwrite/playground-for-python | Python | Python | Unknown | 0 | 0 | passed | 1.769s |
| appwrite/playground-for-android | Java | Java | Java Maven/Gradle | 1 | 0 | passed | 1.94s |
| medusajs/medusa-express-nextjs | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 2.518s |
| grafana/grafana-plugin-sdk-rust | Rust | Rust | Rust Cargo | 3 | 33 | passed | 2.455s |
| TryGhost/migrate | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 40 | passed | 24.548s |
| n8n-io/n8n-heroku | Container / Helm / IaC | Container / Helm / IaC | Container | 0 | 1 | passed | 0.883s |
| grafana/traces-drilldown | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 13 | 59 | passed | 14.324s |
| saleor/cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 5 | 2 | passed | 9.719s |
| langfuse/langfuse-cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 8.333s |
| mattermost/mattermost-load-test-ng | Go | Go | Go Service | 1 | 220 | passed | 13.378s |
| bitwarden/passwordless-client-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 6 | passed | 2.092s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 4.872s |
| grafana/unused | Go | Go | Go Service | 2 | 50 | passed | 2.489s |
| RocketChat/rocketchat-compose | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 28 | passed | 1.774s |
| langfuse/langfuse-terraform-aws | Container / Helm / IaC | Container / Helm / IaC | Terraform / IaC | 3 | 24 | passed | 3.489s |
| langfuse/langfuse-workshop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 5 | passed | 4.431s |
| bitwarden/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 12 | 65 | passed | 2.86s |
| PostHog/posthog-rs | Rust | Rust | Axum / Actix / Rocket | 9 | 250 | passed | 10.641s |
| mattermost/mattermost-plugin-wrangler | Go | JavaScript/TypeScript | React (Vite) | 3 | 3 | passed | 3.475s |
| plausible/website | JavaScript/TypeScript | Ruby | Ruby | 1 | 1 | passed | 11.613s |
| keycloak/keycloak-k8s-resources | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.778s |
| umami-software/zen | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 156 | passed | 12.359s |
| medusajs/b2b-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 151 | passed | 19.646s |
| woodpecker-ci/autoscaler | Go | Go | Go Service | 0 | 93 | passed | 4.476s |
| metabase/agent-skills | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.915s |
| n8n-io/task-runner-launcher | Go | Go | Go Service | 3 | 30 | passed | 2.127s |
| PostHog/posthog-go | Go | Go | Go Service | 11 | 251 | passed | 8.56s |
| mattermost/mattermost-plugin-google-calendar | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 3 | 9 | passed | 6.653s |
| saleor/app-sdk | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 7 | passed | 8.562s |
| triggerdotdev/schema-infer | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 2.632s |
| bitwarden/passwordless-dotnet | .NET | .NET | ASP.NET Core | 1 | 17 | passed | 3.908s |
| TryGhost/gctools | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 7.102s |
| bitwarden/key-connector | .NET | .NET | ASP.NET Core | 6 | 31 | passed | 3.506s |
| goharbor/go-client | Go | Go | Unknown | 2 | 250 | passed | 7.358s |
| PostHog/hoglake | Java | Java | Unknown | 19 | 61 | passed | 41.092s |
| grafana/alloy-modules | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 6 | 1 | passed | 2.807s |
| home-assistant/services.home-assistant.io | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 1.743s |
| TryGhost/nodecmsguide | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 2 | 4 | passed | 2.587s |
