# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-25_12-25-30`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-25T12:25:30Z -> 2026-12-25T12:26:43Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 6.929s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 3.833s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.929s |
| Elixir | 1 | 1 | 1/1 | 2.534s |
| Go | 1 | 1 | 1/1 | 1.413s |
| Java | 2 | 2 | 2/2 | 1.264s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.444s |
| PHP | 1 | 1 | 1/1 | 2.757s |
| Python | 1 | 1 | 1/1 | 62.225s |
| Ruby | 1 | 1 | 1/1 | 1.281s |
| Rust | 1 | 1 | 1/1 | 3.854s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 62.225s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 5.273s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.393s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.726s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.163s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.562s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.967s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.413s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 3.854s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.281s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.757s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.534s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.929s |
