# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-27_11-55-30`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-27T11:55:30Z -> 2026-12-27T11:57:01Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 8.424s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.061s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.879s |
| Elixir | 1 | 1 | 1/1 | 1.926s |
| Go | 1 | 1 | 1/1 | 1.931s |
| Java | 2 | 2 | 2/2 | 1.614s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.766s |
| PHP | 1 | 1 | 1/1 | 2.333s |
| Python | 1 | 1 | 1/1 | 77.17s |
| Ruby | 1 | 1 | 1/1 | 0.945s |
| Rust | 1 | 1 | 1/1 | 5.451s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 77.17s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 7.41s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.712s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 2.323s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.21s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.58s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.647s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.931s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 5.451s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 0.945s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.333s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 1.926s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.879s |
