# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-09_19-09-07`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-09T19:09:07Z -> 2026-12-09T19:10:40Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 8.862s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 4.875s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.223s |
| Elixir | 1 | 1 | 1/1 | 3.221s |
| Go | 1 | 1 | 1/1 | 2.375s |
| Java | 2 | 2 | 2/2 | 1.444s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.823s |
| PHP | 1 | 1 | 1/1 | 3.316s |
| Python | 1 | 1 | 1/1 | 80.345s |
| Ruby | 1 | 1 | 1/1 | 1.874s |
| Rust | 1 | 1 | 1/1 | 4.568s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 80.345s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.932s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.817s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.953s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.693s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.828s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.059s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 2.375s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 70 | passed | 4.568s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.874s |
| getsentry/sentry-php | PHP | PHP | Symfony | 6 | 251 | passed | 3.316s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 3.221s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.223s |
