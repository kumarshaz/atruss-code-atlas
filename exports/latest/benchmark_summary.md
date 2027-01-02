# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2027-01-02_12-27-03`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2027-01-02T12:27:03Z -> 2027-01-02T12:28:18Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 7.221s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 4.447s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.948s |
| Elixir | 1 | 1 | 1/1 | 1.96s |
| Go | 1 | 1 | 1/1 | 1.802s |
| Java | 2 | 2 | 2/2 | 1.746s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.366s |
| PHP | 1 | 1 | 1/1 | 2.152s |
| Python | 1 | 1 | 1/1 | 64.609s |
| Ruby | 1 | 1 | 1/1 | 1.557s |
| Rust | 1 | 1 | 1/1 | 3.73s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 64.609s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 6.505s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.388s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.547s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.185s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 2.214s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 1.278s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.802s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 10 | 70 | passed | 3.73s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 1.557s |
| getsentry/sentry-php | PHP | PHP | PHP Composer | 6 | 251 | passed | 2.152s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 99 | passed | 1.96s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.948s |
