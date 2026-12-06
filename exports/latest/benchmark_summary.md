# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-06_14-33-01`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-06T14:33:01Z -> 2026-12-06T14:34:21Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 7.803s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 4.84s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.199s |
| Elixir | 1 | 1 | 1/1 | 2.563s |
| Go | 1 | 1 | 1/1 | 1.976s |
| Java | 2 | 2 | 2/2 | 1.851s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.07s |
| PHP | 1 | 1 | 1/1 | 2.644s |
| Python | 1 | 1 | 1/1 | 67.246s |
| Ruby | 1 | 1 | 1/1 | 1.2s |
| Rust | 1 | 1 | 1/1 | 5.086s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 67.246s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.727s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.953s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.008s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.131s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 2.655s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.047s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.976s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 69 | passed | 5.086s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.2s |
| getsentry/sentry-php | PHP | PHP | Symfony | 6 | 251 | passed | 2.644s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 98 | passed | 2.563s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.199s |
