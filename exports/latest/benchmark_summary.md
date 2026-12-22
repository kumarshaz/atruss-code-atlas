# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-22_12-50-58`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-22T12:50:58Z -> 2026-12-22T12:52:12Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 7.107s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 4.357s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.869s |
| Elixir | 1 | 1 | 1/1 | 2.212s |
| Go | 1 | 1 | 1/1 | 1.857s |
| Java | 2 | 2 | 2/2 | 1.468s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.813s |
| PHP | 1 | 1 | 1/1 | 2.083s |
| Python | 1 | 1 | 1/1 | 63.373s |
| Ruby | 1 | 1 | 1/1 | 1.209s |
| Rust | 1 | 1 | 1/1 | 3.505s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 63.373s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 5.649s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.065s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.154s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.473s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.61s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.326s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.857s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 3.505s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.209s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.083s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.212s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.869s |
