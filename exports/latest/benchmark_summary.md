# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-31_13-18-04`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-31T13:18:04Z -> 2026-12-31T13:19:35Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 8.539s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 5.522s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 1.341s |
| Elixir | 1 | 1 | 1/1 | 2.714s |
| Go | 1 | 1 | 1/1 | 1.415s |
| Java | 2 | 2 | 2/2 | 1.485s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.485s |
| PHP | 1 | 1 | 1/1 | 2.579s |
| Python | 1 | 1 | 1/1 | 77.998s |
| Ruby | 1 | 1 | 1/1 | 1.541s |
| Rust | 1 | 1 | 1/1 | 4.43s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 77.998s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 7.168s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 3.876s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.864s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.105s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.989s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.981s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.415s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 4.43s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.541s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.579s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.714s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 1.341s |
