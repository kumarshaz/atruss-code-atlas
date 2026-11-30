# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-11-30_17-10-29`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-11-30T17:10:29Z -> 2026-11-30T17:12:11Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 9.703s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 6.069s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.292s |
| Elixir | 1 | 1 | 1/1 | 2.205s |
| Go | 1 | 1 | 1/1 | 1.658s |
| Java | 2 | 2 | 2/2 | 2.373s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.155s |
| PHP | 1 | 1 | 1/1 | 3.535s |
| Python | 1 | 1 | 1/1 | 87.546s |
| Ruby | 1 | 1 | 1/1 | 1.3s |
| Rust | 1 | 1 | 1/1 | 5.41s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 87.546s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 8.658s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.479s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.189s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.121s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 3.457s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.29s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.658s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 70 | passed | 5.41s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.3s |
| getsentry/sentry-php | PHP | PHP | Symfony | 6 | 251 | passed | 3.535s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 96 | passed | 2.205s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.292s |
