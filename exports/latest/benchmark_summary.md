# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-28_14-36-08`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-28T14:36:08Z -> 2026-12-28T14:37:20Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 6.738s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 4.053s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.916s |
| Elixir | 1 | 1 | 1/1 | 1.569s |
| Go | 1 | 1 | 1/1 | 1.263s |
| Java | 2 | 2 | 2/2 | 1.074s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.926s |
| PHP | 1 | 1 | 1/1 | 1.683s |
| Python | 1 | 1 | 1/1 | 61.253s |
| Ruby | 1 | 1 | 1/1 | 0.835s |
| Rust | 1 | 1 | 1/1 | 3.97s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 61.253s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 5.185s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.921s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.322s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.53s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.371s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.776s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.263s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 3.97s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 0.835s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 1.683s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 1.569s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.916s |
