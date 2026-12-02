# Atruss Code Atlas Benchmark Scorecard

- **Run ID**: `2026-12-02_00-03-12`
- **Mode**: `corpus` (seed `42`)
- **Window**: 2026-12-02T00:03:12Z -> 2026-12-02T00:04:22Z
- **Repositories Evaluated**: 13
- **Crash-Free Completion**: 13/13 (100.0%)
- **Classification Accuracy**: 13/13 (100.0%)
- **Pipeline Parse Rate**: 11/13 (84.62%)
- **Average Runtime / Repo**: 6.437s
- **SLA Compliance (<=180s)**: 13/13 (100.0%)
- **Anomalies Recorded**: 0

## Ecosystem Breakdown

| Ecosystem | Evaluated | Passed | Classification Match | Avg Runtime (s) |
| --- | ---: | ---: | ---: | ---: |
| .NET | 2 | 2 | 2/2 | 3.631s |
| Container / Helm / IaC | 1 | 1 | 1/1 | 0.945s |
| Elixir | 1 | 1 | 1/1 | 1.482s |
| Go | 1 | 1 | 1/1 | 1.061s |
| Java | 2 | 2 | 2/2 | 0.916s |
| JavaScript/TypeScript | 2 | 2 | 2/2 | 2.276s |
| PHP | 1 | 1 | 1/1 | 2.191s |
| Python | 1 | 1 | 1/1 | 59.644s |
| Ruby | 1 | 1 | 1/1 | 0.822s |
| Rust | 1 | 1 | 1/1 | 3.883s |

## Repository Results

| Repository | Expected | Detected | Framework | Workflows | Components | Status | Duration |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| kumarshaz/atruss-code-atlas | Python | Python | Unknown | 5 | 44 | passed | 59.644s |
| dotnet/eShop | .NET | .NET | ASP.NET Core | 5 | 124 | passed | 5.175s |
| dotnet-architecture/eShopOnWeb | .NET | .NET | ASP.NET Core | 2 | 38 | passed | 2.088s |
| github-samples/pets-workshop | JavaScript/TypeScript | JavaScript/TypeScript | Astro | 0 | 6 | passed | 1.424s |
| Azure-Samples/todo-nodejs-mongo-terraform | JavaScript/TypeScript | JavaScript/TypeScript | React (Vite) | 1 | 23 | passed | 3.128s |
| spring-projects/spring-petclinic | Java | Java | Spring Boot | 3 | 17 | passed | 1.194s |
| hamvocke/spring-testing | Java | Java | Spring Boot | 0 | 3 | passed | 0.639s |
| argoproj/notifications-engine | Go | Go | Go Service | 1 | 82 | passed | 1.061s |
| dani-garcia/vaultwarden | Rust | Rust | Axum / Actix / Rocket | 9 | 70 | passed | 3.883s |
| discourse/rails_failover | Ruby | Ruby | Ruby on Rails | 1 | 51 | passed | 0.822s |
| getsentry/sentry-php | PHP | PHP | Symfony | 6 | 251 | passed | 2.191s |
| PostHog/posthog-elixir | Elixir | Elixir | Elixir Mix | 8 | 96 | passed | 1.482s |
| nextcloud/docker | Container / Helm / IaC | Container / Helm / IaC | Docker Compose | 2 | 8 | passed | 0.945s |
