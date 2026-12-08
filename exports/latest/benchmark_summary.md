# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-08_16-55-23`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-08T16:55:23Z -> 2026-12-08T16:57:05Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 9.361s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.862s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.879s |
| Elixir | 1 | 1 | 1/1 | 1.902s |
| Go | 1 | 1 | 1/1 | 1.591s |
| Java | 2 | 2 | 2/2 | 1.577s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.737s |
| PHP | 1 | 1 | 1/1 | 2.536s |
| Python | 1 | 1 | 1/1 | 86.923s |
| Ruby | 1 | 1 | 1/1 | 0.972s |
| Rust | 1 | 1 | 1/1 | 6.544s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 86.923s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 8.38s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.344s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.754s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.72s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 2.273s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.88s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.591s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 69 | passed | 6.544s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 0.972s |
| getsentry/sentry-php | PHP | PHP | Symfony | 6 | 251 | passed | 2.536s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 98 | passed | 1.902s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.879s |
