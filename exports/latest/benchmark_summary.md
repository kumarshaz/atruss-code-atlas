# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-06_15-57-49`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-06T15:57:49Z -> 2026-12-06T16:10:49Z
- **Repositories Evaluated**: 320
- **Crash-Free Completion**: 318/320 (99.38%)
- **Classification Accuracy**: 272/318 (85.53%)
- **Pipeline Parse Rate**: 274/320 (85.62%)
- **Average Runtime / Repo**: 13.259s
- **SLA Compliance (<=180s)**: 319/320 (99.69%)
- **Anomalies Recorded**: 48

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 7 | 7 | 7/7 | 11.315s |
| Container / Helm / IaC | 54 | 54 | 32/54 | 4.545s |
| Elixir | 6 | 6 | 6/6 | 6.012s |
| Go | 49 | 49 | 44/49 | 13.644s |
| Java | 20 | 20 | 20/20 | 21.396s |
| JavaScript/TypeScript | 123 | 121 | 107/123 | 15.935s |
| PHP | 13 | 13 | 11/13 | 8.153s |
| Python | 28 | 28 | 27/28 | 17.901s |
| Ruby | 7 | 7 | 7/7 | 11.246s |
| Rust | 13 | 13 | 11/13 | 10.753s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.38s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.182s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.258s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.008s |
| jeffrafter/example-github-action-typescript | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 2.162s |
| benchmark-action/github-action-benchmark | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 16 | 10 | passed | 2.665s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.886s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.897s |
| immich-app/immich | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 257 | passed | 51.98s |
| grafana/grafana | JavaScript/TypeScript | Go | Go Service | 105 | 261 | passed | 68.817s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 69 | passed | 4.076s |
| pocketbase/pocketbase | Go | Go | Go Service | 1 | 251 | passed | 16.433s |
| go-gitea/gitea | Go | Go | Go Service | 18 | 250 | passed | 17.525s |
| laurent22/joplin | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 11 | 476 | passed | 81.402s |
| TryGhost/Ghost | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 25 | 2147 | passed | 74.775s |
| mastodon/mastodon | Ruby | Ruby | Ruby on Rails | 22 | 255 | passed | 36.116s |
| calcom/cal.diy | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 50 | 1685 | passed | 48.464s |
| umami-software/umami | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 613 | passed | 33.056s |
| chatwoot/chatwoot | Ruby | Ruby | Ruby on Rails | 17 | 253 | passed | 28.209s |
| mattermost/mattermost | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 64 | 389 | passed | 108.787s |
| directus/directus | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 18 | 437 | passed | 44.633s |
| plausible/analytics | Elixir | Elixir | Phoenix | 15 | 459 | passed | 16.85s |
| goharbor/harbor | Go | Go | Go Service | 11 | 5 | passed | 14.53s |
| grafana/loki | Go | Go | Go Service | 26 | 270 | passed | 41.591s |
| zulip/zulip | Python | Python | Django | 8 | 108 | passed | 69.725s |
| argoproj/argo-cd | Go | Go | Go Service | 18 | 280 | passed | 39.661s |
| saleor/saleor | Python | Python | Django | 22 | 97 | passed | 62.295s |
| argoproj/argo-workflows | Go | Go | Go Service | 18 | 290 | passed | 21.788s |
| nextcloud/all-in-one | PHP | PHP | PHP Composer | 32 | 69 | passed | 3.805s |
| getsentry/self-hosted | Container / Helm / IaC | Python | Unknown | 7 | 3 | passed | 1.227s |
| woodpecker-ci/woodpecker | Go | Go | Go Gin / Echo / Fiber | 0 | 266 | passed | 14.103s |
| supabase/realtime | Elixir | Elixir | Phoenix | 22 | 253 | passed | 9.921s |
| home-assistant/operating-system | Python | Python | Unknown | 10 | 0 | passed | 3.417s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.272s |
| home-assistant/frontend | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 23 | 98 | passed | 42.19s |
| grafana/mimir | Go | Go | Go Service | 19 | 306 | passed | 78.063s |
| nextcloud/desktop | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 22 | 0 | passed | 131.992s |
| plausible/community-edition | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.422s |
| pocketbase/js-sdk | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 19 | passed | 2.19s |
| medusajs/nextjs-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 23 | passed | 2.807s |
| supabase/auth | Go | Go | Go Service | 5 | 250 | passed | 7.302s |
| argoproj/argo-helm | Container / Helm / IaC | Python | Unknown | 10 | 304 | passed | 5.667s |
| keycloak/keycloak-quickstarts | Java | Java | Spring Boot | 6 | 60 | passed | 5.381s |
| supabase/supavisor | Elixir | Elixir | Phoenix | 7 | 254 | passed | 3.542s |
| home-assistant/supervisor | Python | Python | Django | 9 | 27 | passed | 48.16s |
| owncloud/ocis | Go | Go | Go Service | 14 | 320 | passed | 37.069s |
| grafana/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 9 | 253 | passed | 2.478s |
| discourse/discourse_docker | Container / Helm / IaC | Ruby | Ruby | 3 | 12 | passed | 1.315s |
| n8n-io/n8n-hosting | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 6 | 205 | passed | 2.704s |
| saleor/storefront | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 6 | 313 | passed | 18.318s |
| goharbor/harbor-helm | Container / Helm / IaC | Go | Unknown | 5 | 4 | passed | 1.667s |
| keycloak/keycloak-containers | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.448s |
| supabase/storage | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 8 | 139 | passed | 29.433s |
| saleor/saleor-dashboard | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 3272 | passed | 100.199s |
| zulip/zulip-desktop | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 2.452s |
| bitwarden/self-host | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 5 | 2 | passed | 1.069s |
| saleor/saleor-platform | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 2 | passed | 0.501s |
| zulip/docker-zulip | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 7 | 19 | passed | 6.083s |
| pocketbase/dart-sdk | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.841s |
| owncloud/web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 10 | 54 | passed | 30.095s |
| mattermost/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 5 | passed | 0.468s |
| TryGhost/Ghost-CLI | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 4 | 4 | passed | 6.137s |
| backstage/community-plugins | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | timeout | 190.221s |
| appwrite/console | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 8 | 1 | passed | 19.801s |
| goharbor/harbor-operator | Go | Go | Go Service | 8 | 362 | passed | 25.368s |
| RocketChat/Docker.Official.Image | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 5 | passed | 0.56s |
| open-runtimes/open-runtimes | PHP | JavaScript/TypeScript | Next.js | 3 | 102 | passed | 12.688s |
| backstage/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 7 | 48 | passed | 1.15s |
| mattermost/mattermost-operator | Go | Go | Go Service | 4 | 179 | passed | 2.874s |
| drone-runners/drone-runner-kube | Go | Go | Go Service | 0 | 67 | passed | 1.057s |
| drone-runners/drone-runner-docker | Go | Go | Go Service | 0 | 52 | passed | 1.026s |
| TryGhost/ghost-docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 6 | passed | 0.477s |
| chatwoot/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 15 | passed | 0.568s |
| PostHog/charts-clickhouse | Python | Python | Unknown | 15 | 137 | passed | 7.609s |
| PostHog/posthog-python | Python | Python | FastAPI | 12 | 47 | passed | 36.286s |
| owncloud/ocis-charts | Container / Helm / IaC | Go | Unknown | 0 | 184 | passed | 3.967s |
| woodpecker-ci/helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 42 | passed | 0.773s |
| RocketChat/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 4 | 77 | passed | 1.382s |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 109.388s |
| n8n-io/self-hosted-ai-starter-kit | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.634s |
| triggerdotdev/jsonhero-web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 147 | passed | 4.06s |
| bitwarden/android | Java | Java | Unknown | 21 | 1 | passed | 38.745s |
| owncloud/core | PHP | PHP | Symfony | 12 | 250 | passed | 18.992s |
| getsentry/sentry-javascript | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 28 | 1389 | passed | 47.731s |
| supabase/supabase-js | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 17 | 45 | passed | 20.847s |
| owncloud/android | Java | Java | Java Maven/Gradle | 11 | 0 | passed | 21.091s |
| home-assistant/android | Java | Java | Unknown | 12 | 1 | passed | 37.728s |
| grafana/alloy | Go | Go | Go Service | 62 | 349 | passed | 24.322s |
| argoproj/argo-rollouts | Go | Go | Go Service | 13 | 300 | passed | 20.123s |
| apache/parquet-java | Java | Java | Java Maven/Gradle | 8 | 18 | passed | 31.895s |
| supabase/agent-skills | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 1.401s |
| supabase/mcp | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 7 | 37 | passed | 11.8s |
| argoproj/argo-events | Go | Go | Go Service | 8 | 281 | passed | 10.685s |
| supabase/supabase-py | Python | Python | FastAPI | 7 | 262 | passed | 16.868s |
| TryGhost/Casper | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 2.124s |
| apache/activemq | Java | Java | Java Maven/Gradle | 6 | 79 | passed | 45.811s |
| supabase/etl | Rust | Rust | Axum / Actix / Rocket | 17 | 270 | passed | 11.449s |
| mattermost/desktop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 25 | 230 | passed | 34.568s |
| home-assistant/apps | Container / Helm / IaC | Container / Helm / IaC | Container | 5 | 3 | passed | 1.218s |
| grafana/grafana-zabbix | JavaScript/TypeScript | Go | Unknown | 8 | 72 | passed | 4.196s |
| apache/fluss | Java | Java | Java Maven/Gradle | 20 | 440 | passed | 47.232s |
| nextcloud/spreed | JavaScript/TypeScript | PHP | PHP Composer | 40 | 250 | passed | 33.592s |
| getsentry/sentry-python | Python | Python | Django | 24 | 84 | passed | 26.99s |
| argoproj/argocd-example-apps | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 54 | passed | 0.694s |
| grafana/beyla | Go | Go | Go Service | 37 | 247 | passed | 39.215s |
| mastodon/mastodon-android | Java | Java | Spring Boot | 4 | 0 | passed | 16.101s |
| getsentry/sentry-php | PHP | PHP | Symfony | 6 | 251 | passed | 3.001s |
| apache/auron | Rust | Java | Java Maven/Gradle | 18 | 247 | passed | 15.033s |
| getsentry/sentry-react-native | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 25 | 133 | passed | 28.754s |
| supabase/postgres | Container / Helm / IaC | Go | Go Service | 24 | 54 | passed | 7.493s |
| calcom/sans | Python | Python | Unknown | 0 | 0 | passed | 32.219s |
| mastodon/documentation | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 0 | passed | 6.524s |
| RocketChat/Rocket.Chat.Electron | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 179 | passed | 17.5s |
| nextcloud/vm | Container / Helm / IaC | PHP | Unknown | 6 | 1 | passed | 1.961s |
| getsentry/sentry-java | Java | Java | Spring Boot | 23 | 344 | passed | 40.177s |
| getsentry/sentry-laravel | PHP | PHP | Laravel | 4 | 141 | passed | 2.686s |
| n8n-io/n8n-nodes-starter | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 1.577s |
| getsentry/skills | Python | Python | Unknown | 0 | 0 | passed | 1.717s |
| getsentry/sentry-go | Go | Go | Go Gin / Echo / Fiber | 6 | 234 | passed | 3.463s |
| nextcloud/mail | JavaScript/TypeScript | PHP | PHP Composer | 25 | 250 | passed | 14.745s |
| supabase/edge-runtime | Rust | JavaScript/TypeScript | React (Vite) | 6 | 131 | passed | 18.796s |
| keycloak/terraform-provider-keycloak | Go | Go | Go Service | 5 | 250 | passed | 8.218s |
| apache/camel-k | Go | Go | Go Service | 23 | 300 | passed | 18.668s |
| supabase/wrappers | Rust | Rust | Rust Cargo | 8 | 144 | passed | 5.182s |
| zulip/zulip-terminal | Python | Python | Unknown | 2 | 0 | passed | 5.575s |
| supabase/supabase-kt | Java | Java | Java Maven/Gradle | 9 | 0 | passed | 6.114s |
| grafana/gcx | Go | Go | Go Service | 10 | 250 | passed | 16.022s |
| apache/wicket | Java | Java | Spring Boot | 1 | 63 | passed | 33.691s |
| TryGhost/docker-library-ghost | Container / Helm / IaC | Container / Helm / IaC | Container | 3 | 4 | passed | 0.57s |
| getsentry/sentry-dotnet | .NET | .NET | ASP.NET Core | 19 | 157 | passed | 29.467s |
| metabase/dataset-generator | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 12 | passed | 1.82s |
| argoproj/argoproj | Python | Python | Unknown | 0 | 0 | passed | 1.063s |
| keycloak/keycloak-nodejs-connect | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 30 | passed | 2.234s |
| getsentry/sentry-symfony | PHP | PHP | Symfony | 4 | 223 | passed | 2.738s |
| nextcloud/photos | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 26 | 1 | passed | 56.497s |
| supabase/supabase-csharp | .NET | .NET | ASP.NET Core | 5 | 88 | passed | 25.851s |
| grafana/k8s-monitoring-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 8 | 250 | passed | 21.992s |
| nextcloud/documentation | JavaScript/TypeScript | Python | Unknown | 19 | 0 | passed | 21.877s |
| discourse/logster | Ruby | Ruby | Ruby on Rails | 1 | 55 | passed | 5.19s |
| getsentry/spotlight | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 108 | passed | 9.668s |
| n8n-io/skills | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 1.656s |
| getsentry/symbolic | Rust | Rust | Rust Cargo | 6 | 134 | passed | 26.54s |
| discourse/wp-discourse | PHP | PHP | PHP Composer | 4 | 95 | passed | 2.94s |
| langfuse/langfuse-python | Python | Python | Unknown | 9 | 35 | passed | 20.368s |
| bitwarden/sdk-sm | Rust | Rust | Axum / Actix / Rocket | 46 | 80 | passed | 7.763s |
| TryGhost/Starter | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 1.143s |
| grafana/grafana-kiosk | Go | Go | Go Service | 5 | 38 | passed | 1.21s |
| nextcloud/richdocuments | JavaScript/TypeScript | PHP | PHP Composer | 22 | 188 | passed | 6.383s |
| TryGhost/express-hbs | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 20 | passed | 16.484s |
| directus/rstore | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 34 | passed | 28.753s |
| getsentry/symbolicator | Rust | Rust | Axum / Actix / Rocket | 10 | 154 | passed | 4.947s |
| twentyhq/favicon | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 8 | passed | 1.434s |
| supabase/dbdev | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 10 | 26 | passed | 4.445s |
| getsentry/warden | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 10 | 61 | passed | 21.738s |
| home-assistant/home-assistant-js-websocket | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 1.585s |
| getsentry/snuba | Python | Python | Flask | 15 | 179 | passed | 29.562s |
| zulip/python-zulip-api | Python | Python | Unknown | 2 | 10 | passed | 6.168s |
| backstage/mkdocs-monorepo-plugin | Python | Python | Unknown | 2 | 0 | passed | 1.387s |
| grafana/alloy-scenarios | Python | Python | Flask | 4 | 9 | passed | 3.56s |
| TryGhost/action-deploy-theme | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 1.339s |
| supabase/supabase-grafana | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 5 | passed | 0.699s |
| nextcloud/forms | JavaScript/TypeScript | PHP | PHP Composer | 23 | 156 | passed | 6.394s |
| supabase/pg_net | Python | Python | Unknown | 1 | 0 | passed | 0.885s |
| nextcloud/groupfolders | PHP | PHP | PHP Composer | 24 | 243 | passed | 3.626s |
| apache/cayenne | Java | Java | Spring Boot | 4 | 25 | passed | 30.591s |
| backstage/community | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 0 | 1 | passed | 1.617s |
| langfuse/skills | Python | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 1.016s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.884s |
| nextcloud/twofactor_totp | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 18 | 1 | passed | 8.492s |
| bitwarden/directory-connector | JavaScript/TypeScript | JavaScript/TypeScript | Angular | 11 | 72 | passed | 6.97s |
| home-assistant/docker | Container / Helm / IaC | Python | Unknown | 5 | 0 | passed | 1.167s |
| bitwarden/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 1 | passed | 2.552s |
| argoproj/argoproj-deployments | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 93 | passed | 1.144s |
| medusajs/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 72 | passed | 13.225s |
| langfuse/langfuse-k8s | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 5 | 75 | passed | 1.073s |
| mastodon/joinmastodon | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 27 | passed | 7.428s |
| home-assistant/cli | Go | Go | Go Service | 5 | 195 | passed | 1.389s |
| keycloak/keycloak-community | JavaScript/TypeScript | Ruby | Ruby | 0 | 0 | passed | 4.084s |
| grafana/grafana-foundation-sdk | PHP | Java | Java Maven/Gradle | 8 | 17 | passed | 35.739s |
| medusajs/medusa-eats | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 61 | passed | 2.959s |
| grafana/ai-sdk | Go | Go | Go Service | 8 | 256 | passed | 22.034s |
| mattermost/mattermost-plugin-agents | Go | Go | Go Gin / Echo / Fiber | 11 | 449 | passed | 27.63s |
| argoproj/argo-ui | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 102 | passed | 4.439s |
| argoproj/rollouts-demo | Go | Go | Go Service | 0 | 43 | passed | 0.617s |
| medusajs/docker-medusa | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 0.511s |
| grafana/grafana-ansible-collection | Python | Python | Unknown | 8 | 0 | passed | 2.293s |
| TryGhost/ActivityPub | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 8 | 69 | passed | 10.936s |
| medusajs/medusa-agent-skills | JavaScript/TypeScript | Unknown | Unknown | 2 | 0 | passed | 1.543s |
| bitwarden/agent-access | Rust | Rust | Rust Cargo | 4 | 76 | passed | 3.054s |
| medusajs/medusa-starter-default | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 3 | passed | 1.705s |
| PostHog/wizard | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 8 | 366 | passed | 45.848s |
| mattermost/mattermost-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 125 | passed | 1.455s |
| nextcloud/files_mindmap | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 8 | 1 | passed | 11.048s |
| mastodon/chart | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 1 | 35 | passed | 0.842s |
| bitwarden/passkeys-index | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 1 | 2 | passed | 4.699s |
| backstage/demo | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 15 | passed | 2.006s |
| nextcloud/user_oidc | PHP | PHP | Symfony | 16 | 112 | passed | 3.382s |
| PostHog/duckgres | Go | Go | Go Gin / Echo / Fiber | 13 | 322 | passed | 19.532s |
| backstage/software-templates | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 6 | passed | 1.299s |
| mattermost/mattermost-plugin-github | Go | JavaScript/TypeScript | React (Vite) | 5 | 12 | passed | 4.134s |
| keycloak/keycloak-benchmark | Java | Java | Quarkus | 30 | 59 | passed | 6.926s |
| langfuse/langfuse-js | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 163 | passed | 11.175s |
| apache/airflow-site | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 33.611s |
| mastodon/mastodon-api | Ruby | Ruby | Ruby | 1 | 74 | passed | 1.952s |
| langfuse/mcp-server-langfuse | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 1.062s |
| triggerdotdev/apihero | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 232 | passed | 18.972s |
| calcom/sans-ui | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 1 | passed | 28.032s |
| appwrite/templates | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 18 | passed | 3.379s |
| RocketChat/EmbeddedChat | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 139 | passed | 16.034s |
| goharbor/harbor-cli | Go | Go | Go Service | 2 | 254 | passed | 4.026s |
| medusajs/dtc-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 48 | passed | 11.616s |
| bitwarden/ai-plugins | JavaScript/TypeScript | JavaScript/TypeScript | React | 7 | 5 | passed | 5.461s |
| chatwoot/ai-agents | Ruby | Ruby | Ruby | 2 | 79 | passed | 1.561s |
| mattermost/mattermost-plugin-gitlab | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 12 | passed | 22.651s |
| mattermost/mattermost-plugin-starter-template | Go | Go | Go Service | 3 | 17 | passed | 1.357s |
| nextcloud/notifications | JavaScript/TypeScript | PHP | Symfony | 26 | 84 | passed | 6.343s |
| langfuse/oss-llmops-stack | Container / Helm / IaC | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 2.375s |
| goharbor/terraform-provider-harbor | Go | Go | Go Service | 4 | 103 | passed | 1.562s |
| mattermost/mattermost-plugin-calls | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 312 | passed | 17.122s |
| bitwarden/passwordless-server | .NET | .NET | ASP.NET Core | 8 | 83 | passed | 10.844s |
| nextcloud/activity | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | failed | 0.203s |
| RocketChat/Rocket.Chat.js.SDK | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 4 | passed | 2.361s |
| mattermost/mattermost-plugin-boards | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 95 | passed | 19.717s |
| TryGhost/SDK | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 2 | 16 | passed | 5.218s |
| n8n-io/n8n-docker-caddy | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.429s |
| home-assistant/companion.home-assistant | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 1 | passed | 2.613s |
| nextcloud/serverinfo | JavaScript/TypeScript | PHP | PHP Composer | 22 | 167 | passed | 5.598s |
| harness/harness-skills | Python | Python | Unknown | 1 | 0 | passed | 2.779s |
| grafana/agento11y | Go | Go | Go Service | 13 | 281 | passed | 34.166s |
| TryGhost/Source | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 1.598s |
| triggerdotdev/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 56 | passed | 18.391s |
| plausible/ecto_ch | Elixir | Elixir | Elixir Mix | 1 | 54 | passed | 1.789s |
| nextcloud/viewer | Container / Helm / IaC | Unknown | Unknown | 4 | 0 | passed | 0.819s |
| nextcloud/twofactor_gateway | PHP | PHP | Symfony | 19 | 250 | passed | 9.148s |
| owncloud/richdocuments | JavaScript/TypeScript | PHP | Symfony | 6 | 47 | passed | 2.742s |
| bitwarden/sdk-internal | Rust | Rust | Rust Cargo | 25 | 258 | passed | 35.331s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.079s |
| backstage/mkdocs-techdocs-core | Python | Python | Unknown | 6 | 0 | passed | 0.922s |
| mastodon/fediverse_auxiliary_service_provider_specifications | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.824s |
| harness/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 25 | passed | 42.04s |
| mattermost/mattermost-plugin-zoom | Go | JavaScript/TypeScript | React (Vite) | 4 | 6 | passed | 2.208s |
| mattermost/mattermost-plugin-jira | Go | JavaScript/TypeScript | React (Vite) | 3 | 16 | passed | 5.336s |
| nextcloud/user_saml | PHP | PHP | PHP Composer | 15 | 96 | passed | 3.621s |
| grafana/cog | Go | Go | Go Service | 4 | 250 | passed | 5.028s |
| appwrite/sdk-for-cli | Go | Go | Go Service | 1 | 252 | passed | 6.803s |
| keycloak/keycloak-oauth-sig | Container / Helm / IaC | Go | Go Service | 1 | 8 | passed | 14.037s |
| nextcloud/unsplash | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 2.271s |
| mattermost/mattermost-plugin-playbooks | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 275 | passed | 27.758s |
| PostHog/ai-plugin | Python | Python | Unknown | 2 | 0 | passed | 1.083s |
| goharbor/acceleration-service | Go | Go | Go Gin / Echo / Fiber | 6 | 49 | passed | 2.037s |
| keycloak/keycloak-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 3 | passed | 2.734s |
| bitwarden/sm-action | Rust | Rust | Rust Cargo | 3 | 3 | passed | 1.264s |
| TryGhost/knex-migrator | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 1.683s |
| grafana/tempo-operator | Go | Go | Go Service | 10 | 300 | passed | 31.2s |
| zulip/zulip-archive | Python | Python | Unknown | 2 | 0 | passed | 1.151s |
| appwrite/sdk-for-go | Go | Go | Unknown | 1 | 250 | passed | 7.942s |
| mattermost/mattermost-plugin-demo | Go | JavaScript/TypeScript | React (Vite) | 2 | 156 | passed | 2.796s |
| zulip/zulipbot | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 2 | passed | 1.956s |
| PostHog/posthog-android | Java | Java | Spring Boot | 10 | 3 | passed | 14.793s |
| home-assistant/builder | Container / Helm / IaC | Container / Helm / IaC | Container | 4 | 1 | passed | 0.722s |
| triggerdotdev/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 0.556s |
| zulip/zulip-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 1 | passed | 1.852s |
| saleor/saleor-app-template | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 4 | 12 | passed | 9.649s |
| discourse/discourse-activity-pub | Ruby | Ruby | Ruby on Rails | 2 | 250 | passed | 4.618s |
| directus/mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 2.433s |
| immich-app/base-images | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 6 | 2 | passed | 0.725s |
| plausible/ch | Elixir | Elixir | Elixir Mix | 1 | 39 | passed | 1.554s |
| TryGhost/gscan | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 50 | passed | 4.886s |
| TryGhost/Edition | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 1.769s |
| goharbor/community | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 6.824s |
| grafana/grafana-csv-datasource | JavaScript/TypeScript | Go | Go Service | 5 | 11 | passed | 1.447s |
| plausible/wordpress | PHP | PHP | PHP Composer | 3 | 231 | passed | 3.617s |
| medusajs/gatsby-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 5 | passed | 1.775s |
| chatwoot/chatwoot-react-native-widget | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 2 | passed | 1.507s |
| discourse/discourse-mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 2 | passed | 5.508s |
| PostHog/skills | Python | Python | Unknown | 1 | 0 | passed | 1.476s |
| home-assistant/version | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 0.524s |
| keycloak/keycloak-client | Java | Java | Java Maven/Gradle | 7 | 15 | passed | 11.62s |
| directus/vue-split-panel | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 1 | passed | 6.309s |
| langfuse/langfuse-java | Java | Java | Java Maven/Gradle | 3 | 1 | passed | 7.709s |
| PostHog/context-mill | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 8 | 230 | passed | 22.837s |
| appwrite/mcp | Python | Python | Unknown | 5 | 17 | passed | 6.537s |
| appwrite/playground-for-python | Python | Python | Unknown | 0 | 0 | passed | 0.724s |
| appwrite/playground-for-android | Java | Java | Java Maven/Gradle | 1 | 0 | passed | 1.16s |
| medusajs/medusa-express-nextjs | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 1.87s |
| grafana/grafana-plugin-sdk-rust | Rust | Rust | Rust Cargo | 3 | 33 | passed | 1.546s |
| TryGhost/migrate | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 40 | passed | 14.124s |
| n8n-io/n8n-heroku | Container / Helm / IaC | Container / Helm / IaC | Container | 0 | 1 | passed | 0.405s |
| grafana/traces-drilldown | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 13 | 55 | passed | 8.229s |
| saleor/cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 5 | 2 | passed | 5.486s |
| langfuse/langfuse-cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 3.876s |
| mattermost/mattermost-load-test-ng | Go | Go | Go Service | 1 | 220 | passed | 7.493s |
| bitwarden/passwordless-client-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 6 | passed | 1.239s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 98 | passed | 2.417s |
| grafana/unused | Go | Go | Go Service | 2 | 50 | passed | 1.163s |
| RocketChat/rocketchat-compose | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 28 | passed | 0.703s |
| langfuse/langfuse-terraform-aws | Container / Helm / IaC | Container / Helm / IaC | Terraform / IaC | 3 | 24 | passed | 2.129s |
| langfuse/langfuse-workshop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 5 | passed | 3.035s |
| bitwarden/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 12 | 65 | passed | 1.267s |
| PostHog/posthog-rs | Rust | Rust | Axum / Actix / Rocket | 9 | 245 | passed | 4.805s |
| mattermost/mattermost-plugin-wrangler | Go | JavaScript/TypeScript | React (Vite) | 3 | 3 | passed | 4.105s |
| plausible/website | JavaScript/TypeScript | Ruby | Ruby | 1 | 1 | passed | 8.289s |
| keycloak/keycloak-k8s-resources | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.27s |
| umami-software/zen | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 155 | passed | 5.528s |
| medusajs/b2b-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 151 | passed | 11.134s |
| woodpecker-ci/autoscaler | Go | Go | Go Service | 0 | 93 | passed | 2.316s |
| metabase/agent-skills | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.145s |
| n8n-io/task-runner-launcher | Go | Go | Go Service | 3 | 30 | passed | 1.608s |
| PostHog/posthog-go | Go | Go | Go Service | 11 | 247 | passed | 4.602s |
| mattermost/mattermost-plugin-google-calendar | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 3 | 9 | passed | 3.36s |
| saleor/app-sdk | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 7 | passed | 4.452s |
| triggerdotdev/schema-infer | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 1.387s |
| bitwarden/passwordless-dotnet | .NET | .NET | ASP.NET Core | 1 | 17 | passed | 2.228s |
| TryGhost/gctools | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.455s |
| bitwarden/key-connector | .NET | .NET | ASP.NET Core | 6 | 31 | passed | 2.253s |
| goharbor/go-client | Go | Go | Unknown | 2 | 250 | passed | 5.283s |
| PostHog/hoglake | Java | Java | Unknown | 19 | 60 | passed | 28.367s |
| grafana/alloy-modules | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 6 | 1 | passed | 1.548s |
| home-assistant/services.home-assistant.io | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 2.0s |
| TryGhost/nodecmsguide | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 2 | 4 | passed | 1.375s |
