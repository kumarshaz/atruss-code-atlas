# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-18_11-28-49`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-18T11:28:49Z -> 2026-12-18T11:30:13Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 8.262s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.041s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.27s |
| Elixir | 1 | 1 | 1/1 | 4.18s |
| Go | 1 | 1 | 1/1 | 2.225s |
| Java | 2 | 2 | 2/2 | 1.575s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.261s |
| PHP | 1 | 1 | 1/1 | 2.684s |
| Python | 1 | 1 | 1/1 | 71.29s |
| Ruby | 1 | 1 | 1/1 | 1.302s |
| Rust | 1 | 1 | 1/1 | 4.704s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 71.29s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.974s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.108s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.087s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.434s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.943s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.207s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 2.225s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 4.704s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.302s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.684s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 4.18s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.27s |
