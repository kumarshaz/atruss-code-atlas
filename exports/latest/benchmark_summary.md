# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-30_12-58-34`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-30T12:58:34Z -> 2026-12-30T13:00:05Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 8.343s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 4.899s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.895s |
| Elixir | 1 | 1 | 1/1 | 2.157s |
| Go | 1 | 1 | 1/1 | 1.546s |
| Java | 2 | 2 | 2/2 | 1.167s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.189s |
| PHP | 1 | 1 | 1/1 | 2.367s |
| Python | 1 | 1 | 1/1 | 77.441s |
| Ruby | 1 | 1 | 1/1 | 0.941s |
| Rust | 1 | 1 | 1/1 | 4.607s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 77.441s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.834s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.963s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.546s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.831s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.497s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.838s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.546s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 4.607s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 0.941s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.367s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.157s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.895s |
