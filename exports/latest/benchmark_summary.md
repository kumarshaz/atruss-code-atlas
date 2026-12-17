# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-17_11-48-12`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-17T11:48:12Z -> 2026-12-17T11:49:47Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 9.145s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.487s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.198s |
| Elixir | 1 | 1 | 1/1 | 2.693s |
| Go | 1 | 1 | 1/1 | 1.755s |
| Java | 2 | 2 | 2/2 | 1.974s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.286s |
| PHP | 1 | 1 | 1/1 | 3.088s |
| Python | 1 | 1 | 1/1 | 82.124s |
| Ruby | 1 | 1 | 1/1 | 1.346s |
| Rust | 1 | 1 | 1/1 | 5.188s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 82.124s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 7.669s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.306s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.403s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.169s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.896s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 2.051s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.755s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 5.188s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.346s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 3.088s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.693s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.198s |
