# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-03_05-19-33`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-03T05:19:33Z -> 2026-12-03T05:21:08Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 9.475s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 6.02s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.321s |
| Elixir | 1 | 1 | 1/1 | 3.052s |
| Go | 1 | 1 | 1/1 | 1.861s |
| Java | 2 | 2 | 2/2 | 1.673s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.824s |
| PHP | 1 | 1 | 1/1 | 4.415s |
| Python | 1 | 1 | 1/1 | 81.74s |
| Ruby | 1 | 1 | 1/1 | 1.317s |
| Rust | 1 | 1 | 1/1 | 6.429s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 81.74s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 8.199s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.841s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 3.28s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 4.368s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 2.069s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.277s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.861s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 70 | passed | 6.429s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.317s |
| getsentry/sentry-php | PHP | PHP | Symfony | 6 | 251 | passed | 4.415s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 96 | passed | 3.052s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.321s |
