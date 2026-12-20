# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-20_12-52-09`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-20T12:52:09Z -> 2026-12-20T13:14:25Z
- **Repositories Evaluated**: 320
- **Crash-Free Completion**: 314/320 (98.12%)
- **Classification Accuracy**: 268/314 (85.35%)
- **Pipeline Parse Rate**: 270/320 (84.38%)
- **Average Runtime / Repo**: 23.075s
- **SLA Compliance (<=180s)**: 315/320 (98.44%)
- **Anomalies Recorded**: 52

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 7 | 7 | 7/7 | 22.284s |
| Container / Helm / IaC | 54 | 53 | 32/54 | 7.081s |
| Elixir | 6 | 6 | 6/6 | 11.718s |
| Go | 49 | 49 | 44/49 | 24.876s |
| Java | 20 | 20 | 20/20 | 37.552s |
| JavaScript/TypeScript | 123 | 119 | 105/123 | 27.349s |
| PHP | 13 | 13 | 11/13 | 13.907s |
| Python | 28 | 27 | 25/28 | 30.757s |
| Ruby | 7 | 7 | 7/7 | 20.049s |
| Rust | 13 | 13 | 11/13 | 19.925s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 14.815s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 5.475s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.992s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 5.405s |
| jeffrafter/example-github-action-typescript | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 2.074s |
| benchmark-action/github-action-benchmark | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 16 | 10 | passed | 3.471s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.385s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 3.063s |
| immich-app/immich | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 262 | passed | 94.832s |
| grafana/grafana | JavaScript/TypeScript | Go | Go Service | 108 | 261 | passed | 131.666s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 7.834s |
| pocketbase/pocketbase | Go | Go | Go Service | 1 | 251 | passed | 31.318s |
| go-gitea/gitea | Go | Go | Go Service | 18 | 250 | passed | 29.815s |
| laurent22/joplin | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 13 | 476 | passed | 136.652s |
| TryGhost/Ghost | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 2168 | passed | 137.521s |
| mastodon/mastodon | Ruby | Ruby | Ruby on Rails | 19 | 255 | passed | 62.571s |
| calcom/cal.diy | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 50 | 1685 | passed | 82.995s |
| umami-software/umami | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 613 | passed | 54.44s |
| chatwoot/chatwoot | Ruby | Ruby | Ruby on Rails | 17 | 253 | passed | 53.416s |
| mattermost/mattermost | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | timeout | 190.066s |
| directus/directus | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 17 | 438 | passed | 75.526s |
| plausible/analytics | Elixir | Elixir | Phoenix | 15 | 459 | passed | 37.483s |
| goharbor/harbor | Go | Go | Go Service | 11 | 5 | passed | 25.873s |
| grafana/loki | Go | Go | Go Service | 25 | 270 | passed | 72.793s |
| zulip/zulip | Python | Python | Django | 11 | 110 | passed | 127.356s |
| argoproj/argo-cd | Go | Go | Go Service | 18 | 280 | passed | 74.424s |
| saleor/saleor | Python | Python | Django | 22 | 97 | passed | 102.236s |
| argoproj/argo-workflows | Go | Go | Go Service | 19 | 292 | passed | 40.844s |
| nextcloud/all-in-one | PHP | PHP | PHP Composer | 32 | 69 | passed | 5.866s |
| getsentry/self-hosted | Container / Helm / IaC | Python | Unknown | 7 | 3 | passed | 3.197s |
| woodpecker-ci/woodpecker | Go | Go | Go Gin / Echo / Fiber | 0 | 266 | passed | 22.757s |
| supabase/realtime | Elixir | Elixir | Phoenix | 22 | 253 | passed | 17.208s |
| home-assistant/operating-system | Python | Python | Unknown | 11 | 0 | passed | 6.215s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.704s |
| home-assistant/frontend | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 24 | 104 | passed | 69.481s |
| grafana/mimir | Go | Go | Go Service | 18 | 306 | passed | 140.169s |
| nextcloud/desktop | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | timeout | 190.111s |
| plausible/community-edition | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.744s |
| pocketbase/js-sdk | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 19 | passed | 3.385s |
| medusajs/nextjs-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 23 | passed | 4.689s |
| supabase/auth | Go | Go | Go Service | 5 | 250 | passed | 11.182s |
| argoproj/argo-helm | Container / Helm / IaC | Python | Unknown | 10 | 304 | passed | 10.376s |
| keycloak/keycloak-quickstarts | Java | Java | Spring Boot | 6 | 60 | passed | 8.494s |
| supabase/supavisor | Elixir | Elixir | Phoenix | 8 | 254 | passed | 6.265s |
| home-assistant/supervisor | Python | Python | Django | 9 | 27 | passed | 85.133s |
| owncloud/ocis | Go | Go | Go Service | 14 | 320 | passed | 62.423s |
| grafana/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 9 | 253 | passed | 4.272s |
| discourse/discourse_docker | Container / Helm / IaC | Ruby | Ruby | 3 | 12 | passed | 2.206s |
| n8n-io/n8n-hosting | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 6 | 205 | passed | 3.601s |
| saleor/storefront | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 6 | 313 | passed | 30.403s |
| goharbor/harbor-helm | Container / Helm / IaC | Go | Unknown | 5 | 4 | passed | 3.037s |
| keycloak/keycloak-containers | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.706s |
| supabase/storage | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 7 | 145 | passed | 52.514s |
| saleor/saleor-dashboard | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | timeout | 184.125s |
| zulip/zulip-desktop | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 3.863s |
| bitwarden/self-host | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 5 | 2 | passed | 1.752s |
| saleor/saleor-platform | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 2 | passed | 0.746s |
| zulip/docker-zulip | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 8 | 19 | passed | 3.245s |
| pocketbase/dart-sdk | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.274s |
| owncloud/web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 10 | 54 | passed | 55.843s |
| mattermost/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 5 | passed | 0.993s |
| TryGhost/Ghost-CLI | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 4 | 4 | passed | 9.031s |
| backstage/community-plugins | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | timeout | 190.162s |
| appwrite/console | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 8 | 1 | passed | 39.227s |
| goharbor/harbor-operator | Go | Go | Go Service | 8 | 362 | passed | 45.93s |
| RocketChat/Docker.Official.Image | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 5 | passed | 1.205s |
| open-runtimes/open-runtimes | PHP | JavaScript/TypeScript | Next.js | 3 | 103 | passed | 17.771s |
| backstage/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 7 | 48 | passed | 2.074s |
| mattermost/mattermost-operator | Go | Go | Go Service | 4 | 179 | passed | 4.545s |
| drone-runners/drone-runner-kube | Go | Go | Go Service | 0 | 67 | passed | 2.28s |
| drone-runners/drone-runner-docker | Go | Go | Go Service | 0 | 52 | passed | 2.073s |
| TryGhost/ghost-docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 6 | passed | 0.835s |
| chatwoot/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 15 | passed | 0.883s |
| PostHog/charts-clickhouse | Python | Python | Unknown | 15 | 137 | passed | 6.707s |
| PostHog/posthog-python | Python | Python | FastAPI | 12 | 50 | passed | 73.088s |
| owncloud/ocis-charts | Container / Helm / IaC | Go | Unknown | 0 | 184 | passed | 6.844s |
| woodpecker-ci/helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 45 | passed | 1.696s |
| RocketChat/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 4 | 77 | passed | 2.918s |
| kumarshaz/atruss-code-atlas | Python | Unknown | Unknown | 0 | 0 | timeout | 185.123s |
| n8n-io/self-hosted-ai-starter-kit | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.95s |
| triggerdotdev/jsonhero-web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 147 | passed | 5.658s |
| bitwarden/android | Java | Java | Unknown | 22 | 1 | passed | 66.595s |
| owncloud/core | PHP | PHP | Symfony | 12 | 250 | passed | 32.633s |
| getsentry/sentry-javascript | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 26 | 1406 | passed | 88.345s |
| supabase/supabase-js | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 17 | 45 | passed | 33.709s |
| owncloud/android | Java | Java | Java Maven/Gradle | 11 | 0 | passed | 35.219s |
| home-assistant/android | Java | Java | Unknown | 15 | 1 | passed | 62.797s |
| grafana/alloy | Go | Go | Go Service | 62 | 352 | passed | 45.255s |
| argoproj/argo-rollouts | Go | Go | Go Service | 13 | 300 | passed | 37.164s |
| apache/parquet-java | Java | Java | Java Maven/Gradle | 8 | 18 | passed | 53.903s |
| supabase/agent-skills | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 2.552s |
| supabase/mcp | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 10 | 44 | passed | 20.623s |
| argoproj/argo-events | Go | Go | Go Service | 11 | 281 | passed | 19.982s |
| supabase/supabase-py | Python | Python | FastAPI | 7 | 275 | passed | 29.064s |
| TryGhost/Casper | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.179s |
| apache/activemq | Java | Java | Java Maven/Gradle | 6 | 80 | passed | 77.759s |
| supabase/etl | Rust | Rust | Axum / Actix / Rocket | 17 | 269 | passed | 19.578s |
| mattermost/desktop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 26 | 231 | passed | 59.167s |
| home-assistant/apps | Container / Helm / IaC | Container / Helm / IaC | Container | 5 | 3 | passed | 2.198s |
| grafana/grafana-zabbix | JavaScript/TypeScript | Go | Unknown | 9 | 78 | passed | 8.151s |
| apache/fluss | Java | Java | Java Maven/Gradle | 20 | 442 | passed | 89.698s |
| nextcloud/spreed | JavaScript/TypeScript | PHP | PHP Composer | 40 | 250 | passed | 62.247s |
| getsentry/sentry-python | Python | Python | Django | 24 | 86 | passed | 44.582s |
| argoproj/argocd-example-apps | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 54 | passed | 0.965s |
| grafana/beyla | Go | Go | Go Service | 36 | 283 | passed | 69.129s |
| mastodon/mastodon-android | Java | Java | Spring Boot | 4 | 0 | passed | 30.481s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 6.381s |
| apache/auron | Rust | Java | Java Maven/Gradle | 18 | 249 | passed | 32.973s |
| getsentry/sentry-react-native | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 26 | 135 | passed | 48.269s |
| supabase/postgres | Container / Helm / IaC | Go | Go Service | 23 | 54 | passed | 10.728s |
| calcom/sans | Python | Python | Unknown | 0 | 0 | passed | 52.008s |
| mastodon/documentation | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 0 | passed | 13.063s |
| RocketChat/Rocket.Chat.Electron | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 188 | passed | 31.842s |
| nextcloud/vm | Container / Helm / IaC | PHP | Unknown | 6 | 1 | passed | 2.952s |
| getsentry/sentry-java | Java | Java | Spring Boot | 25 | 344 | passed | 75.538s |
| getsentry/sentry-laravel | PHP | PHP | Laravel | 4 | 143 | passed | 3.409s |
| n8n-io/n8n-nodes-starter | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 5 | 1 | passed | 1.876s |
| getsentry/skills | Python | Python | Unknown | 0 | 0 | passed | 2.729s |
| getsentry/sentry-go | Go | Go | Go Gin / Echo / Fiber | 6 | 232 | passed | 5.209s |
| nextcloud/mail | JavaScript/TypeScript | PHP | PHP Composer | 23 | 250 | passed | 26.403s |
| supabase/edge-runtime | Rust | JavaScript/TypeScript | React (Vite) | 6 | 131 | passed | 32.81s |
| keycloak/terraform-provider-keycloak | Go | Go | Go Service | 5 | 250 | passed | 12.319s |
| apache/camel-k | Go | Go | Go Service | 23 | 300 | passed | 40.292s |
| supabase/wrappers | Rust | Rust | Rust Cargo | 8 | 149 | passed | 8.837s |
| zulip/zulip-terminal | Python | Python | Unknown | 2 | 0 | passed | 7.708s |
| supabase/supabase-kt | Java | Java | Java Maven/Gradle | 9 | 0 | passed | 10.223s |
| grafana/gcx | Go | Go | Go Service | 10 | 250 | passed | 31.609s |
| apache/wicket | Java | Java | Spring Boot | 1 | 64 | passed | 62.995s |
| TryGhost/docker-library-ghost | Container / Helm / IaC | Container / Helm / IaC | Container | 3 | 4 | passed | 1.094s |
| getsentry/sentry-dotnet | .NET | .NET | ASP.NET Core | 19 | 157 | passed | 54.212s |
| metabase/dataset-generator | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 12 | passed | 3.734s |
| argoproj/argoproj | Python | Python | Unknown | 0 | 0 | passed | 1.595s |
| keycloak/keycloak-nodejs-connect | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 30 | passed | 3.427s |
| getsentry/sentry-symfony | PHP | PHP | Symfony | 4 | 233 | passed | 4.827s |
| nextcloud/photos | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 26 | 1 | passed | 113.988s |
| supabase/supabase-csharp | .NET | .NET | ASP.NET Core | 5 | 108 | passed | 53.817s |
| grafana/k8s-monitoring-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 9 | 250 | passed | 43.841s |
| nextcloud/documentation | JavaScript/TypeScript | Python | Unknown | 20 | 0 | passed | 38.588s |
| discourse/logster | Ruby | Ruby | Ruby on Rails | 1 | 55 | passed | 9.325s |
| getsentry/spotlight | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 108 | passed | 17.39s |
| n8n-io/skills | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.452s |
| getsentry/symbolic | Rust | Rust | Rust Cargo | 6 | 162 | passed | 48.696s |
| discourse/wp-discourse | PHP | PHP | PHP Composer | 4 | 95 | passed | 4.407s |
| langfuse/langfuse-python | Python | Python | Unknown | 9 | 35 | passed | 37.267s |
| bitwarden/sdk-sm | Rust | Rust | Axum / Actix / Rocket | 46 | 80 | passed | 7.923s |
| TryGhost/Starter | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 1.713s |
| grafana/grafana-kiosk | Go | Go | Go Service | 5 | 38 | passed | 2.041s |
| nextcloud/richdocuments | JavaScript/TypeScript | PHP | PHP Composer | 23 | 195 | passed | 11.154s |
| TryGhost/express-hbs | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 20 | passed | 33.528s |
| directus/rstore | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 46 | passed | 63.674s |
| getsentry/symbolicator | Rust | Rust | Axum / Actix / Rocket | 9 | 158 | passed | 7.586s |
| twentyhq/favicon | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 8 | passed | 2.438s |
| supabase/dbdev | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 10 | 26 | passed | 7.546s |
| getsentry/warden | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 10 | 64 | passed | 43.525s |
| home-assistant/home-assistant-js-websocket | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 3.384s |
| getsentry/snuba | Python | Python | Flask | 15 | 179 | passed | 53.051s |
| zulip/python-zulip-api | Python | Python | Unknown | 2 | 10 | passed | 9.622s |
| backstage/mkdocs-monorepo-plugin | Python | Python | Unknown | 2 | 0 | passed | 2.771s |
| grafana/alloy-scenarios | Python | Python | Flask | 4 | 9 | passed | 7.395s |
| TryGhost/action-deploy-theme | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 2.163s |
| supabase/supabase-grafana | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 5 | passed | 1.947s |
| nextcloud/forms | JavaScript/TypeScript | PHP | PHP Composer | 24 | 182 | passed | 14.994s |
| supabase/pg_net | Python | Python | Unknown | 1 | 0 | passed | 1.4s |
| nextcloud/groupfolders | PHP | PHP | PHP Composer | 24 | 240 | passed | 8.439s |
| apache/cayenne | Java | Java | Spring Boot | 4 | 25 | passed | 61.175s |
| backstage/community | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 0 | 1 | passed | 1.644s |
| langfuse/skills | Python | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 1.673s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 2.337s |
| nextcloud/twofactor_totp | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 19 | 1 | passed | 15.401s |
| bitwarden/directory-connector | JavaScript/TypeScript | JavaScript/TypeScript | Angular | 11 | 72 | passed | 11.313s |
| home-assistant/docker | Container / Helm / IaC | Python | Unknown | 5 | 0 | passed | 1.585s |
| bitwarden/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 1 | passed | 5.024s |
| argoproj/argoproj-deployments | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 93 | passed | 1.54s |
| medusajs/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 72 | passed | 23.714s |
| langfuse/langfuse-k8s | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 5 | 79 | passed | 2.218s |
| mastodon/joinmastodon | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 27 | passed | 10.041s |
| home-assistant/cli | Go | Go | Go Service | 5 | 195 | passed | 1.888s |
| keycloak/keycloak-community | JavaScript/TypeScript | Ruby | Ruby | 0 | 0 | passed | 5.991s |
| grafana/grafana-foundation-sdk | PHP | Java | Java Maven/Gradle | 8 | 17 | passed | 68.126s |
| medusajs/medusa-eats | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 61 | passed | 3.743s |
| grafana/ai-sdk | Go | Go | Go Service | 6 | 257 | passed | 48.918s |
| mattermost/mattermost-plugin-agents | Go | Go | Go Gin / Echo / Fiber | 11 | 448 | passed | 49.645s |
| argoproj/argo-ui | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 102 | passed | 10.258s |
| argoproj/rollouts-demo | Go | Go | Go Service | 0 | 43 | passed | 0.882s |
| medusajs/docker-medusa | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 0.891s |
| grafana/grafana-ansible-collection | Python | Python | Unknown | 8 | 0 | passed | 3.789s |
| TryGhost/ActivityPub | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 8 | 74 | passed | 17.679s |
| medusajs/medusa-agent-skills | JavaScript/TypeScript | Unknown | Unknown | 2 | 0 | passed | 2.081s |
| bitwarden/agent-access | Rust | Rust | Rust Cargo | 4 | 76 | passed | 4.211s |
| medusajs/medusa-starter-default | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 3 | passed | 2.19s |
| PostHog/wizard | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 9 | 368 | passed | 76.702s |
| mattermost/mattermost-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 125 | passed | 2.992s |
| nextcloud/files_mindmap | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 8 | 1 | passed | 19.096s |
| mastodon/chart | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 1 | 35 | passed | 1.182s |
| bitwarden/passkeys-index | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 1 | 2 | passed | 8.655s |
| backstage/demo | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 16 | passed | 4.667s |
| nextcloud/user_oidc | PHP | PHP | Symfony | 15 | 112 | passed | 4.695s |
| PostHog/duckgres | Go | Go | Go Gin / Echo / Fiber | 13 | 322 | passed | 35.643s |
| backstage/software-templates | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 6 | passed | 2.547s |
| mattermost/mattermost-plugin-github | Go | JavaScript/TypeScript | React (Vite) | 5 | 12 | passed | 8.295s |
| keycloak/keycloak-benchmark | Java | Java | Quarkus | 30 | 59 | passed | 11.717s |
| langfuse/langfuse-js | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 163 | passed | 22.523s |
| apache/airflow-site | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 62.895s |
| mastodon/mastodon-api | Ruby | Ruby | Ruby | 1 | 74 | passed | 2.635s |
| langfuse/mcp-server-langfuse | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 1.793s |
| triggerdotdev/apihero | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 232 | passed | 28.696s |
| calcom/sans-ui | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 1 | passed | 54.704s |
| appwrite/templates | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 18 | passed | 5.94s |
| RocketChat/EmbeddedChat | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 139 | passed | 28.923s |
| goharbor/harbor-cli | Go | Go | Go Service | 2 | 254 | passed | 6.462s |
| medusajs/dtc-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 48 | passed | 18.986s |
| bitwarden/ai-plugins | JavaScript/TypeScript | JavaScript/TypeScript | React | 7 | 5 | passed | 10.871s |
| chatwoot/ai-agents | Ruby | Ruby | Ruby | 2 | 79 | passed | 3.228s |
| mattermost/mattermost-plugin-gitlab | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 15 | passed | 46.734s |
| mattermost/mattermost-plugin-starter-template | Go | Go | Go Service | 3 | 17 | passed | 2.049s |
| nextcloud/notifications | JavaScript/TypeScript | PHP | Symfony | 27 | 88 | passed | 10.874s |
| langfuse/oss-llmops-stack | Container / Helm / IaC | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 3.972s |
| goharbor/terraform-provider-harbor | Go | Go | Go Service | 4 | 119 | passed | 2.95s |
| mattermost/mattermost-plugin-calls | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 312 | passed | 29.776s |
| bitwarden/passwordless-server | .NET | .NET | ASP.NET Core | 8 | 83 | passed | 19.399s |
| nextcloud/activity | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | failed | 0.331s |
| RocketChat/Rocket.Chat.js.SDK | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 4 | passed | 3.701s |
| mattermost/mattermost-plugin-boards | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 95 | passed | 32.63s |
| TryGhost/SDK | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 2 | 16 | passed | 7.689s |
| n8n-io/n8n-docker-caddy | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.743s |
| home-assistant/companion.home-assistant | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 1 | passed | 3.969s |
| nextcloud/serverinfo | JavaScript/TypeScript | PHP | PHP Composer | 23 | 174 | passed | 9.487s |
| harness/harness-skills | Python | Python | Unknown | 1 | 0 | passed | 5.802s |
| grafana/agento11y | Go | Go | Go Service | 13 | 281 | passed | 65.523s |
| TryGhost/Source | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.256s |
| triggerdotdev/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 87 | passed | 44.591s |
| plausible/ecto_ch | Elixir | Elixir | Elixir Mix | 1 | 53 | passed | 2.599s |
| nextcloud/viewer | Container / Helm / IaC | Unknown | Unknown | 3 | 0 | passed | 0.985s |
| nextcloud/twofactor_gateway | PHP | PHP | Symfony | 19 | 250 | passed | 8.4s |
| owncloud/richdocuments | JavaScript/TypeScript | PHP | Symfony | 6 | 47 | passed | 4.948s |
| bitwarden/sdk-internal | Rust | Rust | Rust Cargo | 26 | 258 | passed | 73.826s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 2.114s |
| backstage/mkdocs-techdocs-core | Python | Python | Unknown | 6 | 0 | passed | 1.932s |
| mastodon/fediverse_auxiliary_service_provider_specifications | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.869s |
| harness/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 25 | passed | 79.532s |
| mattermost/mattermost-plugin-zoom | Go | JavaScript/TypeScript | React (Vite) | 4 | 6 | passed | 4.466s |
| mattermost/mattermost-plugin-jira | Go | JavaScript/TypeScript | React (Vite) | 4 | 16 | passed | 11.103s |
| nextcloud/user_saml | PHP | PHP | PHP Composer | 16 | 101 | passed | 6.072s |
| grafana/cog | Go | Go | Go Service | 4 | 250 | passed | 9.981s |
| appwrite/sdk-for-cli | Go | Go | Go Service | 1 | 252 | passed | 11.526s |
| keycloak/keycloak-oauth-sig | Container / Helm / IaC | Go | Go Service | 1 | 8 | passed | 23.988s |
| nextcloud/unsplash | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 3.112s |
| mattermost/mattermost-plugin-playbooks | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 286 | passed | 52.073s |
| PostHog/ai-plugin | Python | Python | Unknown | 2 | 0 | passed | 2.18s |
| goharbor/acceleration-service | Go | Go | Go Gin / Echo / Fiber | 6 | 49 | passed | 2.912s |
| keycloak/keycloak-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 3 | passed | 3.485s |
| bitwarden/sm-action | Rust | Rust | Rust Cargo | 3 | 3 | passed | 2.054s |
| TryGhost/knex-migrator | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 4.135s |
| grafana/tempo-operator | Go | Go | Go Service | 10 | 300 | passed | 60.095s |
| zulip/zulip-archive | Python | Python | Unknown | 2 | 0 | passed | 1.762s |
| appwrite/sdk-for-go | Go | Go | Unknown | 1 | 250 | passed | 14.931s |
| mattermost/mattermost-plugin-demo | Go | JavaScript/TypeScript | React (Vite) | 2 | 156 | passed | 3.102s |
| zulip/zulipbot | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 2 | passed | 3.159s |
| PostHog/posthog-android | Java | Java | Spring Boot | 11 | 3 | passed | 25.801s |
| home-assistant/builder | Container / Helm / IaC | Container / Helm / IaC | Container | 4 | 1 | passed | 1.225s |
| triggerdotdev/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 0.778s |
| zulip/zulip-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 1 | passed | 2.457s |
| saleor/saleor-app-template | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 4 | 12 | passed | 17.408s |
| discourse/discourse-activity-pub | Ruby | Ruby | Ruby on Rails | 2 | 250 | passed | 7.054s |
| directus/mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 3.602s |
| immich-app/base-images | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 6 | 2 | passed | 1.095s |
| plausible/ch | Elixir | Elixir | Elixir Mix | 1 | 40 | passed | 2.591s |
| TryGhost/gscan | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 38 | passed | 7.372s |
| TryGhost/Edition | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.912s |
| goharbor/community | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 9.687s |
| grafana/grafana-csv-datasource | JavaScript/TypeScript | Go | Go Service | 5 | 11 | passed | 2.569s |
| plausible/wordpress | PHP | PHP | PHP Composer | 3 | 233 | passed | 9.763s |
| medusajs/gatsby-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 5 | passed | 3.238s |
| chatwoot/chatwoot-react-native-widget | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 2 | passed | 2.003s |
| discourse/discourse-mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 2 | passed | 8.365s |
| PostHog/skills | Python | Python | Unknown | 1 | 0 | passed | 2.696s |
| home-assistant/version | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 0.939s |
| keycloak/keycloak-client | Java | Java | Java Maven/Gradle | 7 | 15 | passed | 20.454s |
| directus/vue-split-panel | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 1 | passed | 10.19s |
| langfuse/langfuse-java | Java | Java | Java Maven/Gradle | 3 | 1 | passed | 12.03s |
| PostHog/context-mill | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 8 | 232 | passed | 41.666s |
| appwrite/mcp | Python | Rust | Axum / Actix / Rocket | 6 | 31 | passed | 4.953s |
| appwrite/playground-for-python | Python | Python | Unknown | 0 | 0 | passed | 1.367s |
| appwrite/playground-for-android | Java | Java | Java Maven/Gradle | 1 | 0 | passed | 1.785s |
| medusajs/medusa-express-nextjs | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 2.224s |
| grafana/grafana-plugin-sdk-rust | Rust | Rust | Rust Cargo | 3 | 33 | passed | 2.25s |
| TryGhost/migrate | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 40 | passed | 26.706s |
| n8n-io/n8n-heroku | Container / Helm / IaC | Container / Helm / IaC | Container | 0 | 1 | passed | 0.658s |
| grafana/traces-drilldown | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 14 | 60 | passed | 12.163s |
| saleor/cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 5 | 2 | passed | 9.102s |
| langfuse/langfuse-cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 8.262s |
| mattermost/mattermost-load-test-ng | Go | Go | Go Service | 1 | 253 | passed | 17.897s |
| bitwarden/passwordless-client-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 6 | passed | 1.676s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 4.163s |
| grafana/unused | Go | Go | Go Service | 2 | 50 | passed | 2.043s |
| RocketChat/rocketchat-compose | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 28 | passed | 1.829s |
| langfuse/langfuse-terraform-aws | Container / Helm / IaC | Container / Helm / IaC | Terraform / IaC | 3 | 24 | passed | 3.665s |
| langfuse/langfuse-workshop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 5 | passed | 4.242s |
| bitwarden/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 12 | 65 | passed | 2.727s |
| PostHog/posthog-rs | Rust | Rust | Axum / Actix / Rocket | 9 | 250 | passed | 10.45s |
| mattermost/mattermost-plugin-wrangler | Go | JavaScript/TypeScript | React (Vite) | 3 | 3 | passed | 3.699s |
| plausible/website | JavaScript/TypeScript | Ruby | Ruby | 1 | 1 | passed | 12.795s |
| keycloak/keycloak-k8s-resources | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.718s |
| umami-software/zen | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 156 | passed | 12.366s |
| medusajs/b2b-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 151 | passed | 18.732s |
| woodpecker-ci/autoscaler | Go | Go | Go Service | 0 | 93 | passed | 3.687s |
| metabase/agent-skills | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.773s |
| n8n-io/task-runner-launcher | Go | Go | Go Service | 3 | 30 | passed | 1.658s |
| PostHog/posthog-go | Go | Go | Go Service | 11 | 251 | passed | 10.676s |
| mattermost/mattermost-plugin-google-calendar | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 3 | 9 | passed | 4.954s |
| saleor/app-sdk | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 7 | passed | 8.995s |
| triggerdotdev/schema-infer | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 2.148s |
| bitwarden/passwordless-dotnet | .NET | .NET | ASP.NET Core | 1 | 17 | passed | 4.062s |
| TryGhost/gctools | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 7.753s |
| bitwarden/key-connector | .NET | .NET | ASP.NET Core | 6 | 31 | passed | 4.21s |
| goharbor/go-client | Go | Go | Unknown | 2 | 250 | passed | 7.108s |
| PostHog/hoglake | Java | Java | Unknown | 19 | 63 | passed | 39.919s |
| grafana/alloy-modules | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 6 | 1 | passed | 2.747s |
| home-assistant/services.home-assistant.io | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 1.53s |
| TryGhost/nodecmsguide | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 2 | 4 | passed | 2.306s |
