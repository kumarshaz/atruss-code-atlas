# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-11-29_15-51-45`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-11-29T15:51:45Z -> 2026-11-29T16:13:29Z
- **Repositories Evaluated**: 320
- **Crash-Free Completion**: 316/320 (98.75%)
- **Classification Accuracy**: 271/316 (85.76%)
- **Pipeline Parse Rate**: 272/320 (85.0%)
- **Average Runtime / Repo**: 22.504s
- **SLA Compliance (<=180s)**: 316/320 (98.75%)
- **Anomalies Recorded**: 49

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 7 | 7 | 7/7 | 18.276s |
| Container / Helm / IaC | 54 | 53 | 32/54 | 7.093s |
| Elixir | 6 | 6 | 6/6 | 11.648s |
| Go | 49 | 49 | 44/49 | 24.162s |
| Java | 20 | 20 | 20/20 | 37.252s |
| JavaScript/TypeScript | 123 | 120 | 106/123 | 26.663s |
| PHP | 13 | 13 | 11/13 | 13.98s |
| Python | 28 | 28 | 27/28 | 30.378s |
| Ruby | 7 | 7 | 7/7 | 19.959s |
| Rust | 13 | 13 | 11/13 | 18.452s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 12.367s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 4.983s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.536s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 6.075s |
| jeffrafter/example-github-action-typescript | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 2.499s |
| benchmark-action/github-action-benchmark | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 16 | 10 | passed | 4.092s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.598s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 3.312s |
| immich-app/immich | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 252 | passed | 88.333s |
| grafana/grafana | JavaScript/TypeScript | Go | Go Service | 104 | 261 | passed | 128.442s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 68 | passed | 7.439s |
| pocketbase/pocketbase | Go | Go | Go Service | 1 | 251 | passed | 32.945s |
| go-gitea/gitea | Go | Go | Go Service | 18 | 250 | passed | 31.334s |
| laurent22/joplin | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 11 | 476 | passed | 139.176s |
| TryGhost/Ghost | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 25 | 2085 | passed | 144.108s |
| mastodon/mastodon | Ruby | Ruby | Ruby on Rails | 22 | 255 | passed | 61.632s |
| calcom/cal.diy | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 50 | 1685 | passed | 92.646s |
| umami-software/umami | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 595 | passed | 53.47s |
| chatwoot/chatwoot | Ruby | Ruby | Ruby on Rails | 17 | 253 | passed | 54.0s |
| mattermost/mattermost | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | timeout | 186.597s |
| directus/directus | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 18 | 437 | passed | 77.618s |
| plausible/analytics | Elixir | Elixir | Phoenix | 15 | 459 | passed | 37.427s |
| goharbor/harbor | Go | Go | Go Service | 11 | 5 | passed | 25.85s |
| grafana/loki | Go | Go | Go Service | 26 | 270 | passed | 75.814s |
| zulip/zulip | Python | Python | Django | 8 | 108 | passed | 125.44s |
| argoproj/argo-cd | Go | Go | Go Service | 17 | 280 | passed | 73.039s |
| saleor/saleor | Python | Python | Django | 22 | 97 | passed | 108.734s |
| argoproj/argo-workflows | Go | Go | Go Service | 18 | 290 | passed | 36.413s |
| nextcloud/all-in-one | PHP | PHP | PHP Composer | 31 | 69 | passed | 5.75s |
| getsentry/self-hosted | Container / Helm / IaC | Python | Unknown | 7 | 3 | passed | 3.039s |
| woodpecker-ci/woodpecker | Go | Go | Go Gin / Echo / Fiber | 0 | 266 | passed | 22.331s |
| supabase/realtime | Elixir | Elixir | Phoenix | 22 | 253 | passed | 16.765s |
| home-assistant/operating-system | Python | Python | Unknown | 10 | 0 | passed | 6.816s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 2.51s |
| home-assistant/frontend | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 23 | 96 | passed | 69.99s |
| grafana/mimir | Go | Go | Go Service | 19 | 306 | passed | 144.068s |
| nextcloud/desktop | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | timeout | 190.073s |
| plausible/community-edition | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.728s |
| pocketbase/js-sdk | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 19 | passed | 2.969s |
| medusajs/nextjs-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 23 | passed | 4.695s |
| supabase/auth | Go | Go | Go Service | 5 | 250 | passed | 10.633s |
| argoproj/argo-helm | Container / Helm / IaC | Python | Unknown | 10 | 303 | passed | 10.216s |
| keycloak/keycloak-quickstarts | Java | Java | Spring Boot | 6 | 60 | passed | 9.498s |
| supabase/supavisor | Elixir | Elixir | Phoenix | 7 | 254 | passed | 6.599s |
| home-assistant/supervisor | Python | Python | Django | 9 | 27 | passed | 78.707s |
| owncloud/ocis | Go | Go | Go Service | 14 | 317 | passed | 63.289s |
| grafana/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 9 | 253 | passed | 4.83s |
| discourse/discourse_docker | Container / Helm / IaC | Ruby | Ruby | 3 | 12 | passed | 2.098s |
| n8n-io/n8n-hosting | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 6 | 190 | passed | 5.087s |
| saleor/storefront | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 6 | 313 | passed | 29.318s |
| goharbor/harbor-helm | Container / Helm / IaC | Go | Unknown | 5 | 4 | passed | 2.798s |
| keycloak/keycloak-containers | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.704s |
| supabase/storage | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 8 | 138 | passed | 51.293s |
| saleor/saleor-dashboard | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 27 | 3273 | passed | 180.844s |
| zulip/zulip-desktop | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 4.652s |
| bitwarden/self-host | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 5 | 2 | passed | 1.77s |
| saleor/saleor-platform | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 2 | passed | 0.818s |
| zulip/docker-zulip | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 7 | 19 | passed | 2.539s |
| pocketbase/dart-sdk | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.245s |
| owncloud/web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 10 | 54 | passed | 52.648s |
| mattermost/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 5 | passed | 1.014s |
| TryGhost/Ghost-CLI | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 4 | 4 | passed | 11.705s |
| backstage/community-plugins | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | timeout | 190.374s |
| appwrite/console | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 8 | 1 | passed | 37.302s |
| goharbor/harbor-operator | Go | Go | Go Service | 8 | 362 | passed | 47.862s |
| RocketChat/Docker.Official.Image | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 5 | passed | 1.288s |
| open-runtimes/open-runtimes | PHP | JavaScript/TypeScript | Next.js | 3 | 102 | passed | 16.917s |
| backstage/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 7 | 48 | passed | 1.87s |
| mattermost/mattermost-operator | Go | Go | Go Service | 4 | 179 | passed | 5.878s |
| drone-runners/drone-runner-kube | Go | Go | Go Service | 0 | 67 | passed | 1.902s |
| drone-runners/drone-runner-docker | Go | Go | Go Service | 0 | 52 | passed | 1.949s |
| TryGhost/ghost-docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 3 | 6 | passed | 0.721s |
| chatwoot/charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 15 | passed | 0.929s |
| PostHog/charts-clickhouse | Python | Python | Unknown | 15 | 137 | passed | 7.69s |
| PostHog/posthog-python | Python | Python | FastAPI | 12 | 45 | passed | 61.566s |
| owncloud/ocis-charts | Container / Helm / IaC | Go | Unknown | 0 | 184 | passed | 7.059s |
| woodpecker-ci/helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 42 | passed | 1.588s |
| RocketChat/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 4 | 77 | passed | 2.663s |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 4 | 44 | passed | 146.151s |
| n8n-io/self-hosted-ai-starter-kit | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.923s |
| triggerdotdev/jsonhero-web | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 147 | passed | 6.796s |
| bitwarden/android | Java | Java | Unknown | 21 | 1 | passed | 74.082s |
| owncloud/core | PHP | PHP | Symfony | 12 | 250 | passed | 34.089s |
| getsentry/sentry-javascript | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 28 | 1380 | passed | 83.592s |
| supabase/supabase-js | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 17 | 44 | passed | 30.929s |
| owncloud/android | Java | Java | Java Maven/Gradle | 11 | 0 | passed | 41.598s |
| home-assistant/android | Java | Java | Unknown | 12 | 1 | passed | 60.549s |
| grafana/alloy | Go | Go | Go Service | 61 | 349 | passed | 39.112s |
| argoproj/argo-rollouts | Go | Go | Go Service | 13 | 299 | passed | 34.182s |
| apache/parquet-java | Java | Java | Java Maven/Gradle | 8 | 18 | passed | 51.677s |
| supabase/agent-skills | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 2.365s |
| supabase/mcp | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 7 | 25 | passed | 14.927s |
| argoproj/argo-events | Go | Go | Go Service | 8 | 281 | passed | 17.836s |
| supabase/supabase-py | Python | Python | Unknown | 7 | 182 | passed | 21.289s |
| TryGhost/Casper | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.453s |
| apache/activemq | Java | Java | Java Maven/Gradle | 6 | 79 | passed | 78.762s |
| supabase/etl | Rust | Rust | Axum / Actix / Rocket | 17 | 270 | passed | 18.013s |
| mattermost/desktop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 25 | 230 | passed | 57.693s |
| home-assistant/apps | Container / Helm / IaC | Container / Helm / IaC | Container | 5 | 3 | passed | 1.964s |
| grafana/grafana-zabbix | JavaScript/TypeScript | Go | Unknown | 8 | 72 | passed | 7.831s |
| apache/fluss | Java | Java | Java Maven/Gradle | 20 | 440 | passed | 82.013s |
| nextcloud/spreed | JavaScript/TypeScript | PHP | PHP Composer | 40 | 250 | passed | 61.059s |
| getsentry/sentry-python | Python | Python | Django | 24 | 84 | passed | 42.456s |
| argoproj/argocd-example-apps | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 54 | passed | 1.16s |
| grafana/beyla | Go | Go | Go Service | 37 | 232 | passed | 71.407s |
| mastodon/mastodon-android | Java | Java | Spring Boot | 4 | 0 | passed | 27.936s |
| getsentry/sentry-php | PHP | PHP | Symfony | 5 | 251 | passed | 6.501s |
| apache/auron | Rust | Java | Java Maven/Gradle | 18 | 239 | passed | 27.973s |
| getsentry/sentry-react-native | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 24 | 133 | passed | 49.795s |
| supabase/postgres | Container / Helm / IaC | Go | Go Service | 25 | 54 | passed | 11.959s |
| calcom/sans | Python | Python | Unknown | 0 | 0 | passed | 50.173s |
| mastodon/documentation | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 0 | passed | 13.309s |
| RocketChat/Rocket.Chat.Electron | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 178 | passed | 31.67s |
| nextcloud/vm | Container / Helm / IaC | PHP | Unknown | 6 | 1 | passed | 2.857s |
| getsentry/sentry-java | Java | Java | Spring Boot | 23 | 344 | passed | 73.195s |
| getsentry/sentry-laravel | PHP | PHP | Laravel | 3 | 141 | passed | 3.851s |
| n8n-io/n8n-nodes-starter | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 2.113s |
| getsentry/skills | Python | Python | Unknown | 0 | 0 | passed | 2.856s |
| getsentry/sentry-go | Go | Go | Go Gin / Echo / Fiber | 6 | 235 | passed | 5.091s |
| nextcloud/mail | JavaScript/TypeScript | PHP | PHP Composer | 25 | 250 | passed | 25.328s |
| supabase/edge-runtime | Rust | JavaScript/TypeScript | React (Vite) | 6 | 131 | passed | 31.886s |
| keycloak/terraform-provider-keycloak | Go | Go | Go Service | 5 | 250 | passed | 13.751s |
| apache/camel-k | Go | Go | Go Service | 23 | 300 | passed | 37.581s |
| supabase/wrappers | Rust | Rust | Rust Cargo | 8 | 144 | passed | 8.759s |
| zulip/zulip-terminal | Python | Python | Unknown | 2 | 0 | passed | 9.486s |
| supabase/supabase-kt | Java | Java | Java Maven/Gradle | 9 | 0 | passed | 9.452s |
| grafana/gcx | Go | Go | Go Service | 9 | 250 | passed | 30.517s |
| apache/wicket | Java | Java | Spring Boot | 1 | 42 | passed | 63.011s |
| TryGhost/docker-library-ghost | Container / Helm / IaC | Container / Helm / IaC | Container | 3 | 4 | passed | 0.938s |
| getsentry/sentry-dotnet | .NET | .NET | ASP.NET Core | 19 | 157 | passed | 50.18s |
| metabase/dataset-generator | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 12 | passed | 3.369s |
| argoproj/argoproj | Python | Python | Unknown | 0 | 0 | passed | 1.55s |
| keycloak/keycloak-nodejs-connect | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 30 | passed | 3.637s |
| getsentry/sentry-symfony | PHP | PHP | Symfony | 3 | 223 | passed | 4.259s |
| nextcloud/photos | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 26 | 1 | passed | 97.529s |
| supabase/supabase-csharp | .NET | .NET | ASP.NET Core | 5 | 44 | passed | 34.951s |
| grafana/k8s-monitoring-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 8 | 250 | passed | 42.55s |
| nextcloud/documentation | JavaScript/TypeScript | Python | Unknown | 19 | 0 | passed | 36.385s |
| discourse/logster | Ruby | Ruby | Ruby on Rails | 1 | 55 | passed | 9.312s |
| getsentry/spotlight | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 108 | passed | 19.272s |
| n8n-io/skills | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.103s |
| getsentry/symbolic | Rust | Rust | Rust Cargo | 6 | 134 | passed | 45.704s |
| discourse/wp-discourse | PHP | PHP | PHP Composer | 4 | 95 | passed | 3.793s |
| langfuse/langfuse-python | Python | Python | Unknown | 9 | 35 | passed | 32.568s |
| bitwarden/sdk-sm | Rust | Rust | Axum / Actix / Rocket | 46 | 80 | passed | 8.078s |
| TryGhost/Starter | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 1.923s |
| grafana/grafana-kiosk | Go | Go | Go Service | 5 | 38 | passed | 2.66s |
| nextcloud/richdocuments | JavaScript/TypeScript | PHP | PHP Composer | 22 | 183 | passed | 10.917s |
| TryGhost/express-hbs | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 20 | passed | 32.769s |
| directus/rstore | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 34 | passed | 45.196s |
| getsentry/symbolicator | Rust | Rust | Axum / Actix / Rocket | 10 | 154 | passed | 9.44s |
| twentyhq/favicon | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 8 | passed | 2.08s |
| supabase/dbdev | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 10 | 26 | passed | 7.669s |
| getsentry/warden | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 8 | 61 | passed | 38.026s |
| home-assistant/home-assistant-js-websocket | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 2.599s |
| getsentry/snuba | Python | Python | Flask | 15 | 179 | passed | 55.37s |
| zulip/python-zulip-api | Python | Python | Unknown | 2 | 10 | passed | 10.258s |
| backstage/mkdocs-monorepo-plugin | Python | Python | Unknown | 2 | 0 | passed | 2.714s |
| grafana/alloy-scenarios | Python | Python | Flask | 4 | 9 | passed | 7.884s |
| TryGhost/action-deploy-theme | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 2.075s |
| supabase/supabase-grafana | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 5 | passed | 1.924s |
| nextcloud/forms | JavaScript/TypeScript | PHP | PHP Composer | 23 | 152 | passed | 9.132s |
| supabase/pg_net | Python | Python | Unknown | 1 | 0 | passed | 1.628s |
| nextcloud/groupfolders | PHP | PHP | PHP Composer | 24 | 243 | passed | 7.026s |
| apache/cayenne | Java | Java | Spring Boot | 4 | 25 | passed | 57.71s |
| backstage/community | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 0 | 1 | passed | 1.439s |
| langfuse/skills | Python | JavaScript/TypeScript | Unknown | 2 | 1 | passed | 2.194s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 2.521s |
| nextcloud/twofactor_totp | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 18 | 1 | passed | 12.586s |
| bitwarden/directory-connector | JavaScript/TypeScript | JavaScript/TypeScript | Angular | 11 | 72 | passed | 11.904s |
| home-assistant/docker | Container / Helm / IaC | Python | Unknown | 5 | 0 | passed | 1.69s |
| bitwarden/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 1 | passed | 4.971s |
| argoproj/argoproj-deployments | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 0 | 93 | passed | 1.603s |
| medusajs/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 72 | passed | 27.465s |
| langfuse/langfuse-k8s | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 5 | 73 | passed | 2.167s |
| mastodon/joinmastodon | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 5 | 27 | passed | 11.56s |
| home-assistant/cli | Go | Go | Go Service | 5 | 193 | passed | 1.92s |
| keycloak/keycloak-community | JavaScript/TypeScript | Ruby | Ruby | 0 | 0 | passed | 5.924s |
| grafana/grafana-foundation-sdk | PHP | Java | Java Maven/Gradle | 8 | 17 | passed | 73.071s |
| medusajs/medusa-eats | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 61 | passed | 4.201s |
| grafana/ai-sdk | Go | Go | Go Service | 8 | 256 | passed | 35.09s |
| mattermost/mattermost-plugin-agents | Go | Go | Go Gin / Echo / Fiber | 11 | 446 | passed | 45.164s |
| argoproj/argo-ui | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 102 | passed | 10.835s |
| argoproj/rollouts-demo | Go | Go | Go Service | 0 | 43 | passed | 1.028s |
| medusajs/docker-medusa | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 0.844s |
| grafana/grafana-ansible-collection | Python | Python | Unknown | 9 | 0 | passed | 4.219s |
| TryGhost/ActivityPub | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 8 | 69 | passed | 18.268s |
| medusajs/medusa-agent-skills | JavaScript/TypeScript | Unknown | Unknown | 2 | 0 | passed | 2.77s |
| bitwarden/agent-access | Rust | Rust | Rust Cargo | 4 | 76 | passed | 4.564s |
| medusajs/medusa-starter-default | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 3 | passed | 2.326s |
| PostHog/wizard | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 8 | 362 | passed | 79.253s |
| mattermost/mattermost-helm | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 2 | 125 | passed | 2.426s |
| nextcloud/files_mindmap | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 7 | 1 | passed | 17.893s |
| mastodon/chart | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 1 | 35 | passed | 1.212s |
| bitwarden/passkeys-index | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 1 | 2 | passed | 7.039s |
| backstage/demo | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 15 | passed | 4.491s |
| nextcloud/user_oidc | PHP | PHP | Symfony | 16 | 112 | passed | 6.009s |
| PostHog/duckgres | Go | Go | Go Gin / Echo / Fiber | 13 | 322 | passed | 31.903s |
| backstage/software-templates | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 6 | passed | 2.178s |
| mattermost/mattermost-plugin-github | Go | JavaScript/TypeScript | React (Vite) | 5 | 12 | passed | 8.126s |
| keycloak/keycloak-benchmark | Java | Java | Quarkus | 30 | 73 | passed | 11.947s |
| langfuse/langfuse-js | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 7 | 163 | passed | 20.825s |
| apache/airflow-site | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 59.111s |
| mastodon/mastodon-api | Ruby | Ruby | Ruby | 1 | 74 | passed | 3.115s |
| langfuse/mcp-server-langfuse | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 1.852s |
| triggerdotdev/apihero | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 232 | passed | 31.258s |
| calcom/sans-ui | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 1 | passed | 55.603s |
| appwrite/templates | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 18 | passed | 6.541s |
| RocketChat/EmbeddedChat | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 139 | passed | 28.659s |
| goharbor/harbor-cli | Go | Go | Go Service | 2 | 254 | passed | 7.105s |
| medusajs/dtc-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 48 | passed | 19.028s |
| bitwarden/ai-plugins | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 6 | 5 | passed | 11.114s |
| chatwoot/ai-agents | Ruby | Ruby | Ruby | 2 | 79 | passed | 3.146s |
| mattermost/mattermost-plugin-gitlab | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 3 | 12 | passed | 45.675s |
| mattermost/mattermost-plugin-starter-template | Go | Go | Go Service | 3 | 17 | passed | 2.103s |
| nextcloud/notifications | JavaScript/TypeScript | PHP | Symfony | 26 | 79 | passed | 11.162s |
| langfuse/oss-llmops-stack | Container / Helm / IaC | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 4.011s |
| goharbor/terraform-provider-harbor | Go | Go | Go Service | 4 | 103 | passed | 2.842s |
| mattermost/mattermost-plugin-calls | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 5 | 312 | passed | 29.845s |
| bitwarden/passwordless-server | .NET | .NET | ASP.NET Core | 8 | 83 | passed | 18.561s |
| nextcloud/activity | JavaScript/TypeScript | Unknown | Unknown | 0 | 0 | failed | 0.317s |
| RocketChat/Rocket.Chat.js.SDK | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 4 | passed | 3.519s |
| mattermost/mattermost-plugin-boards | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 6 | 95 | passed | 33.574s |
| TryGhost/SDK | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 2 | 16 | passed | 7.645s |
| n8n-io/n8n-docker-caddy | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 1 | passed | 0.565s |
| home-assistant/companion.home-assistant | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 1 | passed | 3.771s |
| nextcloud/serverinfo | JavaScript/TypeScript | PHP | PHP Composer | 22 | 167 | passed | 9.525s |
| harness/harness-skills | Python | Python | Unknown | 1 | 0 | passed | 4.974s |
| grafana/agento11y | Go | Go | Go Service | 13 | 281 | passed | 60.769s |
| TryGhost/Source | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.343s |
| triggerdotdev/examples | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 56 | passed | 30.263s |
| plausible/ecto_ch | Elixir | Elixir | Elixir Mix | 1 | 54 | passed | 2.491s |
| nextcloud/viewer | Container / Helm / IaC | Unknown | Unknown | 4 | 0 | passed | 1.442s |
| nextcloud/twofactor_gateway | PHP | PHP | Symfony | 19 | 237 | passed | 8.659s |
| owncloud/richdocuments | JavaScript/TypeScript | PHP | Symfony | 6 | 47 | passed | 6.094s |
| bitwarden/sdk-internal | Rust | Rust | Rust Cargo | 25 | 257 | passed | 66.625s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.62s |
| backstage/mkdocs-techdocs-core | Python | Python | Unknown | 6 | 0 | passed | 2.032s |
| mastodon/fediverse_auxiliary_service_provider_specifications | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 1.954s |
| harness/mcp-server | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 25 | passed | 71.221s |
| mattermost/mattermost-plugin-zoom | Go | JavaScript/TypeScript | React (Vite) | 4 | 6 | passed | 3.565s |
| mattermost/mattermost-plugin-jira | Go | JavaScript/TypeScript | React (Vite) | 3 | 16 | passed | 8.44s |
| nextcloud/user_saml | PHP | PHP | PHP Composer | 15 | 93 | passed | 6.172s |
| grafana/cog | Go | Go | Go Service | 4 | 250 | passed | 10.492s |
| appwrite/sdk-for-cli | Go | Go | Go Service | 1 | 252 | passed | 12.114s |
| keycloak/keycloak-oauth-sig | Container / Helm / IaC | Go | Go Service | 1 | 8 | passed | 23.139s |
| nextcloud/unsplash | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 3 | 1 | passed | 3.646s |
| mattermost/mattermost-plugin-playbooks | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 275 | passed | 45.647s |
| PostHog/ai-plugin | Python | Python | Unknown | 2 | 0 | passed | 2.088s |
| goharbor/acceleration-service | Go | Go | Go Gin / Echo / Fiber | 6 | 49 | passed | 2.923s |
| keycloak/keycloak-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 3 | passed | 3.368s |
| bitwarden/sm-action | Rust | Rust | Rust Cargo | 3 | 3 | passed | 2.3s |
| TryGhost/knex-migrator | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 3.674s |
| grafana/tempo-operator | Go | Go | Go Service | 10 | 300 | passed | 62.544s |
| zulip/zulip-archive | Python | Python | Unknown | 2 | 0 | passed | 2.301s |
| appwrite/sdk-for-go | Go | Go | Unknown | 1 | 250 | passed | 15.702s |
| mattermost/mattermost-plugin-demo | Go | JavaScript/TypeScript | React (Vite) | 2 | 156 | passed | 4.229s |
| zulip/zulipbot | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 2 | 2 | passed | 2.574s |
| PostHog/posthog-android | Java | Java | Spring Boot | 10 | 3 | passed | 22.605s |
| home-assistant/builder | Container / Helm / IaC | Container / Helm / IaC | Container | 4 | 1 | passed | 0.872s |
| triggerdotdev/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 0 | 3 | passed | 0.75s |
| zulip/zulip-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 1 | passed | 2.491s |
| saleor/saleor-app-template | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 4 | 12 | passed | 17.191s |
| discourse/discourse-activity-pub | Ruby | Ruby | Ruby on Rails | 2 | 250 | passed | 6.889s |
| directus/mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 0 | 1 | passed | 3.101s |
| immich-app/base-images | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 6 | 2 | passed | 1.169s |
| plausible/ch | Elixir | Elixir | Elixir Mix | 1 | 38 | passed | 2.225s |
| TryGhost/gscan | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 4 | 50 | passed | 7.827s |
| TryGhost/Edition | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 3.155s |
| goharbor/community | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 10.385s |
| grafana/grafana-csv-datasource | JavaScript/TypeScript | Go | Go Service | 5 | 11 | passed | 2.261s |
| plausible/wordpress | PHP | PHP | PHP Composer | 3 | 228 | passed | 5.642s |
| medusajs/gatsby-starter-medusa | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 5 | passed | 3.288s |
| chatwoot/chatwoot-react-native-widget | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 2 | passed | 2.24s |
| discourse/discourse-mcp | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 1 | 2 | passed | 8.045s |
| PostHog/skills | Python | Python | Unknown | 2 | 1 | passed | 45.828s |
| home-assistant/version | Container / Helm / IaC | Unknown | Unknown | 1 | 0 | passed | 0.859s |
| keycloak/keycloak-client | Java | Java | Java Maven/Gradle | 7 | 15 | passed | 21.13s |
| directus/vue-split-panel | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 4 | 1 | passed | 11.01s |
| langfuse/langfuse-java | Java | Java | Java Maven/Gradle | 3 | 1 | passed | 13.079s |
| PostHog/context-mill | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 9 | 230 | passed | 42.574s |
| appwrite/mcp | Python | Python | Unknown | 5 | 17 | passed | 11.904s |
| appwrite/playground-for-python | Python | Python | Unknown | 0 | 0 | passed | 1.705s |
| appwrite/playground-for-android | Java | Java | Java Maven/Gradle | 1 | 0 | passed | 1.95s |
| medusajs/medusa-express-nextjs | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 0 | 4 | passed | 2.5s |
| grafana/grafana-plugin-sdk-rust | Rust | Rust | Rust Cargo | 3 | 33 | passed | 2.756s |
| TryGhost/migrate | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 40 | passed | 25.074s |
| n8n-io/n8n-heroku | Container / Helm / IaC | Container / Helm / IaC | Container | 0 | 1 | passed | 0.691s |
| grafana/traces-drilldown | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 13 | 54 | passed | 14.038s |
| saleor/cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 5 | 2 | passed | 10.558s |
| langfuse/langfuse-cli | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 4 | 1 | passed | 8.324s |
| mattermost/mattermost-load-test-ng | Go | Go | Go Service | 1 | 220 | passed | 12.708s |
| bitwarden/passwordless-client-js | JavaScript/TypeScript | JavaScript/TypeScript | Express / Node API | 1 | 6 | passed | 1.938s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 96 | passed | 4.382s |
| grafana/unused | Go | Go | Go Service | 2 | 50 | passed | 2.077s |
| RocketChat/rocketchat-compose | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 1 | 28 | passed | 1.763s |
| langfuse/langfuse-terraform-aws | Container / Helm / IaC | Container / Helm / IaC | Terraform / IaC | 3 | 24 | passed | 3.997s |
| langfuse/langfuse-workshop | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 5 | passed | 4.043s |
| bitwarden/helm-charts | Container / Helm / IaC | Container / Helm / IaC | Helm Chart | 13 | 65 | passed | 2.578s |
| PostHog/posthog-rs | Rust | Rust | Axum / Actix / Rocket | 9 | 168 | passed | 6.341s |
| mattermost/mattermost-plugin-wrangler | Go | JavaScript/TypeScript | React (Vite) | 3 | 3 | passed | 3.441s |
| plausible/website | JavaScript/TypeScript | Ruby | Ruby | 1 | 1 | passed | 12.1s |
| keycloak/keycloak-k8s-resources | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 0.523s |
| umami-software/zen | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 0 | 154 | passed | 10.733s |
| medusajs/b2b-starter | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 1 | 151 | passed | 20.677s |
| woodpecker-ci/autoscaler | Go | Go | Go Service | 0 | 93 | passed | 3.647s |
| metabase/agent-skills | Container / Helm / IaC | Unknown | Unknown | 0 | 0 | passed | 2.03s |
| n8n-io/task-runner-launcher | Go | Go | Go Service | 3 | 30 | passed | 1.911s |
| PostHog/posthog-go | Go | Go | Go Service | 11 | 235 | passed | 8.269s |
| mattermost/mattermost-plugin-google-calendar | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 3 | 9 | passed | 5.361s |
| saleor/app-sdk | JavaScript/TypeScript | JavaScript/TypeScript | Next.js | 3 | 7 | passed | 8.706s |
| triggerdotdev/schema-infer | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 2 | 1 | passed | 2.199s |
| bitwarden/passwordless-dotnet | .NET | .NET | ASP.NET Core | 1 | 17 | passed | 3.457s |
| TryGhost/gctools | JavaScript/TypeScript | JavaScript/TypeScript | Unknown | 1 | 1 | passed | 7.044s |
| bitwarden/key-connector | .NET | .NET | ASP.NET Core | 6 | 31 | passed | 3.433s |
| goharbor/go-client | Go | Go | Unknown | 2 | 250 | passed | 7.844s |
| PostHog/hoglake | Java | Java | Unknown | 19 | 59 | passed | 39.94s |
| grafana/alloy-modules | Container / Helm / IaC | JavaScript/TypeScript | Unknown | 6 | 1 | passed | 3.412s |
| home-assistant/services.home-assistant.io | JavaScript/TypeScript | JavaScript/TypeScript | TypeScript | 3 | 1 | passed | 1.979s |
| TryGhost/nodecmsguide | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 2 | 4 | passed | 2.321s |
