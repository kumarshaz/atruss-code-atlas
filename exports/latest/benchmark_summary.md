# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-11-29_14-25-32`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-11-29T14:25:32Z -> 2026-11-29T14:26:28Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 6.042s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.231s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.903s |
| Elixir | 1 | 1 | 1/1 | 2.217s |
| Go | 1 | 1 | 1/1 | 1.674s |
| Java | 2 | 2 | 2/2 | 1.427s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.017s |
| PHP | 1 | 1 | 1/1 | 3.061s |
| Python | 1 | 1 | 1/1 | 45.612s |
| Ruby | 1 | 1 | 1/1 | 1.21s |
| Rust | 1 | 1 | 1/1 | 4.526s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 4 | 44 | passed | 45.612s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 7.775s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.686s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.778s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.256s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.87s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.983s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.674s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 68 | passed | 4.526s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.21s |
| getsentry/sentry-php | PHP | PHP | Symfony | 5 | 251 | passed | 3.061s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 96 | passed | 2.217s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.903s |
