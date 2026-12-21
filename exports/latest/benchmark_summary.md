# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-21_13-17-46`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-21T13:17:46Z -> 2026-12-21T13:19:12Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 8.089s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 4.595s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.981s |
| Elixir | 1 | 1 | 1/1 | 2.547s |
| Go | 1 | 1 | 1/1 | 1.588s |
| Java | 2 | 2 | 2/2 | 1.71s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.942s |
| PHP | 1 | 1 | 1/1 | 2.539s |
| Python | 1 | 1 | 1/1 | 73.753s |
| Ruby | 1 | 1 | 1/1 | 1.035s |
| Rust | 1 | 1 | 1/1 | 4.223s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 73.753s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.383s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.808s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.906s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.977s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 2.535s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.885s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.588s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 4.223s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.035s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.539s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 2.547s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.981s |
