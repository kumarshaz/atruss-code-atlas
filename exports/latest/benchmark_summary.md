# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-05_14-31-34`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-05T14:31:34Z -> 2026-12-05T14:33:11Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 9.172s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.878s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.122s |
| Elixir | 1 | 1 | 1/1 | 2.553s |
| Go | 1 | 1 | 1/1 | 1.605s |
| Java | 2 | 2 | 2/2 | 1.389s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.281s |
| PHP | 1 | 1 | 1/1 | 2.526s |
| Python | 1 | 1 | 1/1 | 82.936s |
| Ruby | 1 | 1 | 1/1 | 1.037s |
| Rust | 1 | 1 | 1/1 | 6.364s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 82.936s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 8.338s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.418s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.118s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.444s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.911s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.867s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.605s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 69 | passed | 6.364s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.037s |
| getsentry/sentry-php | PHP | PHP | Symfony | 6 | 251 | passed | 2.526s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 98 | passed | 2.553s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.122s |
