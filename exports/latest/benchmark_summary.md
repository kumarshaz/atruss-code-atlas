# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-04_06-08-25`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-04T06:08:25Z -> 2026-12-04T06:09:43Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 7.411s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 4.308s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.758s |
| Elixir | 1 | 1 | 1/1 | 1.833s |
| Go | 1 | 1 | 1/1 | 1.739s |
| Java | 2 | 2 | 2/2 | 1.328s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.947s |
| PHP | 1 | 1 | 1/1 | 2.675s |
| Python | 1 | 1 | 1/1 | 66.073s |
| Ruby | 1 | 1 | 1/1 | 1.029s |
| Rust | 1 | 1 | 1/1 | 5.07s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 66.073s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.206s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.409s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.533s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.362s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.441s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.215s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.739s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 70 | passed | 5.07s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.029s |
| getsentry/sentry-php | PHP | PHP | Symfony | 6 | 251 | passed | 2.675s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 96 | passed | 1.833s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.758s |
