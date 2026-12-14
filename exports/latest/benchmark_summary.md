# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-14_22-58-52`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-14T22:58:52Z -> 2026-12-14T23:00:33Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 9.39s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.65s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.045s |
| Elixir | 1 | 1 | 1/1 | 2.098s |
| Go | 1 | 1 | 1/1 | 1.493s |
| Java | 2 | 2 | 2/2 | 1.49s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.083s |
| PHP | 1 | 1 | 1/1 | 2.723s |
| Python | 1 | 1 | 1/1 | 86.461s |
| Ruby | 1 | 1 | 1/1 | 1.046s |
| Rust | 1 | 1 | 1/1 | 6.759s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 86.461s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 8.126s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.174s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.87s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.296s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 2.011s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.97s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.493s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 6.759s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.046s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.723s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.098s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.045s |
