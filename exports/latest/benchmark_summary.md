# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-11_22-09-31`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-11T22:09:31Z -> 2026-12-11T22:10:55Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 8.496s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.494s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.541s |
| Elixir | 1 | 1 | 1/1 | 2.793s |
| Go | 1 | 1 | 1/1 | 2.784s |
| Java | 2 | 2 | 2/2 | 1.875s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.332s |
| PHP | 1 | 1 | 1/1 | 3.414s |
| Python | 1 | 1 | 1/1 | 71.063s |
| Ruby | 1 | 1 | 1/1 | 1.444s |
| Rust | 1 | 1 | 1/1 | 6.003s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 71.063s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 7.118s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.869s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.414s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.249s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 2.131s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.62s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 2.784s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 6.003s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.444s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 3.414s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.793s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.541s |
