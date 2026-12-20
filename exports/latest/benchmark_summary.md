# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-20_10-57-04`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-20T10:57:04Z -> 2026-12-20T10:58:35Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 8.954s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 6.484s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.194s |
| Elixir | 1 | 1 | 1/1 | 2.676s |
| Go | 1 | 1 | 1/1 | 1.611s |
| Java | 2 | 2 | 2/2 | 1.985s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.336s |
| PHP | 1 | 1 | 1/1 | 3.166s |
| Python | 1 | 1 | 1/1 | 76.729s |
| Ruby | 1 | 1 | 1/1 | 1.276s |
| Rust | 1 | 1 | 1/1 | 6.14s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 76.729s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 9.646s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.322s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.701s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.971s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 2.786s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.183s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.611s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 6.14s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.276s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 3.166s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.676s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.194s |
