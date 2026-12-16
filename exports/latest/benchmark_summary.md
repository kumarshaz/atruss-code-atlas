# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-16_16-09-42`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-16T16:09:42Z -> 2026-12-16T16:10:56Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 6.818s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 3.873s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.609s |
| Elixir | 1 | 1 | 1/1 | 1.981s |
| Go | 1 | 1 | 1/1 | 1.291s |
| Java | 2 | 2 | 2/2 | 0.9s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.186s |
| PHP | 1 | 1 | 1/1 | 1.924s |
| Python | 1 | 1 | 1/1 | 63.319s |
| Ruby | 1 | 1 | 1/1 | 1.636s |
| Rust | 1 | 1 | 1/1 | 3.957s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 63.319s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 5.331s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.415s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.251s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.122s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.128s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.673s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.291s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 3.957s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.636s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 1.924s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 1.981s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.609s |
