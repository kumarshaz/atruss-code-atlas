# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-10_21-02-40`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-10T21:02:40Z -> 2026-12-10T21:03:47Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 6.939s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.15s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.272s |
| Elixir | 1 | 1 | 1/1 | 2.264s |
| Go | 1 | 1 | 1/1 | 1.57s |
| Java | 2 | 2 | 2/2 | 1.431s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 3.242s |
| PHP | 1 | 1 | 1/1 | 2.46s |
| Python | 1 | 1 | 1/1 | 56.78s |
| Ruby | 1 | 1 | 1/1 | 1.53s |
| Rust | 1 | 1 | 1/1 | 4.679s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 56.78s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.481s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.819s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 3.161s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.324s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.739s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.122s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.57s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 70 | passed | 4.679s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.53s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.46s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.264s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.272s |
