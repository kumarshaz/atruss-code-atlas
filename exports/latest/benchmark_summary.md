# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2027-01-01_13-48-57`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2027-01-01T13:48:57Z -> 2027-01-01T13:50:04Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 6.183s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 3.482s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.619s |
| Elixir | 1 | 1 | 1/1 | 1.615s |
| Go | 1 | 1 | 1/1 | 2.117s |
| Java | 2 | 2 | 2/2 | 0.961s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 1.88s |
| PHP | 1 | 1 | 1/1 | 1.88s |
| Python | 1 | 1 | 1/1 | 56.318s |
| Ruby | 1 | 1 | 1/1 | 0.955s |
| Rust | 1 | 1 | 1/1 | 4.231s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 56.318s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 4.977s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 1.987s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.247s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 2.512s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.216s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.706s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 2.117s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 4.231s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 0.955s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 1.88s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 1.615s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.619s |
