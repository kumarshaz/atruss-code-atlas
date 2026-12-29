# Atruss Code Atlas — Material Design 3 Web Portal (`web/`)

Static **Material Design 3 (Astro 6 + Starlight + Mermaid v12 + `@mermaid-js/layout-elk`)** architectural intelligence portal for **Atruss Code Atlas**. Builds cleanly from `../exports/latest/` (using memoized build-time caching via `exports-cache.ts` and precomputed `catalog-index.json` / `orgs-summary.json`) with zero runtime backend, delivering:

- **Command Center (`/`)**: Executive KPI strip (Portfolio Mean 6-D Grade, Fitness Compliance %, Critical Posture Alerts, Latest Drift Delta), multi-vector governance watchlist (`RiskFlags.astro`), rich 6-D grade/security/AST cards (`RepoCard.astro`), and sortable/filterable `RepoGrid.astro` with grade filter chips (`A–F`) and URL query-state sync.
- **Organization Benchmarks (`/orgs/`)**: Calibrated `OrgMaturityScore` leaderboard (`60%` pipeline adoption + `40%` mean `pipeline_health` score), sortable/searchable `OrgComparisonTable.astro` with inline org repo drilldown, and repo-scoped `CrossRepoTopology.astro` (preventing bare `Dockerfile` cross-repo collisions) with org and edge-type filters.
- **Temporal Drift Evolution (`/drift/`)**: Longitudinal portfolio trend visualizations and signal-only delta ledger backed by `catalog-history.json` (`41+` snapshots) and `exports/latest/drift/drift_report.json`.
- **Upgraded 4-Tab Repository Detail View (`/reports/<org>/<repo>/`)**:
  - One-click artifact download bar in `RepoTabs.astro` (CycloneDX SBOM, SARIF v2.1.0, Canonical JSON, Arc42 Markdown, per-repo `llms.txt`).
  - **Tab 1 — Discovery Overview**: 27-column metadata & ecosystem signals (`DiscoveryTable.astro`).
  - **Tab 2 — CI/CD Pipeline DAG**: Top-down workflow DAGs, interactive Cross-Workflow DAG view (`workflow_call` / `workflow_run`), severity & PageRank blast-radius job styling, Category/Severity finding filters, and `ATRUSS-PIPE-001`–`018` anti-pattern badges (`PipelineView.astro`).
  - **Tab 3 — Arc42 Code Architecture**: Fixed `scorecard?.overall_grade` badge, interactive **Layer / Complexity / SARIF-Overlay** tree toggles (`architecture-tree.ts`), **API Contracts & External Integrations** table, and interactive **Code-to-Cloud** Mermaid card (`ArchitectureView.astro`).
  - **Tab 4 — Scorecard v2 & Boundary Posture**: **6-Axis SVG Radar**, explicit **Confidence Badges (`MEASURED` / `ESTIMATED` / `UNMEASURED`)**, **Prod/Test secret `context_scope` toggle**, **External SARIF Overlay** table (`--ingest-sarif`), and client-side **search/filter/pagination** on finding tables (`ScorecardHeatmap.astro`).

---

## Directory Structure

```text
web/
├── public/                     # Static favicons (favicon.png, favicon.ico), social card (og-default.png), and copied llms.txt / llms-full.txt / per-repo artifacts
├── src/
│   ├── assets/                 # Portal brand logo (atruss-logo.png)
│   ├── components/             # Material Design 3 Astro components (BaseHead, AtlasSummary, OrgHealthStrip, RiskFlags, RepoCard, RepoGrid, LeaderboardView, OrgComparisonTable, CrossRepoTopology, DriftTimelineView, RepoTabs, DiscoveryTable, PipelineView, ArchitectureView, ScorecardHeatmap, etc.)
│   ├── content/docs/           # Starlight MDX entrypoints (index.mdx, orgs/index.mdx, drift/index.mdx, generated reports/<org>/<repo>.mdx)
│   ├── content.config.ts       # Astro 6 Content Layer collection & frontmatter schema
│   ├── lib/                    # Memoized build cache (exports-cache.ts), client-side Mermaid v12 ELK hydration (mermaid-client.ts), architecture tree & overlay builder (architecture-tree.ts), diagram metadata (diagram-metadata.ts), refresh cadence (refresh-cadence.ts)
│   ├── styles/                 # Material Design 3 Dark/Light adaptive theme tokens & @media print rules (material-theme.css)
│   └── tests/                  # Node.js schema, Mermaid & UI contract regression tests
├── astro.config.mjs            # Astro 6 + Starlight + astro-mermaid configuration (reads ASTRO_SITE & ASTRO_BASE; sidebar includes /, /orgs/, /drift/)
├── package.json                # Scripts & dependencies (astro ^6.0.1, starlight ^0.38.2, mermaid ^12.3.0, @mermaid-js/layout-elk)
└── tsconfig.json               # TypeScript configuration
```

---

## Build Performance & Caching

- **Precomputed Index (`exports/latest/catalog-index.json`)**: Generated alongside `orgs-summary.json` by `../scripts/generate-org-summary.py` during `npm run copy-data` so list/grid views stay compact and deterministic.
- **Memoized Build Loader (`src/lib/exports-cache.ts`)**: Caches `catalog-history.json` (`3.4 MB+`) and `catalog-index.json` once per Astro build rather than re-reading and parsing `catalog-history.json` on every repository page (`320+` times).

---

## Commands

Run from `web/` (using Node.js v22+):

| Command | Description |
| :--- | :--- |
| `npm ci` | Install locked dependencies |
| `npm run copy-data` | Pre-compute `../exports/latest/orgs-summary.json` and `../exports/latest/catalog-index.json` via `../scripts/generate-org-summary.py`, sync `../exports/latest/` into `src/data/latest/`, copy `llms*.txt` into `public/`, and generate 4-tab `.mdx` report stubs via `../scripts/generate-report-stubs.py` |
| `npm test` | Run M3 component, Mermaid, layout, and `exports/latest/` schema contract tests (`src/tests/AtlasSummary.test.ts`, `src/tests/schema.test.ts`, `src/tests/mermaid-client.test.ts`) |
| `npm run dev` | Sync latest discovery/analysis data and launch local dev server (`http://localhost:4321`) |
| `npm run build` | Sync latest data, build static HTML/CSS/JS + Pagefind search index to `dist/` |
| `npm run preview` | Preview production static build locally |

### Dual-Base Builds (Custom Domain & GitHub Pages Subpath)

By default, [`astro.config.mjs`](./astro.config.mjs) (and [`../.github/workflows/deploy-pages.yml`](../.github/workflows/deploy-pages.yml)) builds for `https://atruss.shashinkumar.com` at root base `/`. To build and verify under a subpath (also checked in [`../.github/workflows/tests.yml`](../.github/workflows/tests.yml)):

```bash
# Default custom domain build (/)
npm run build

# Subpath build (/atruss-code-atlas)
ASTRO_SITE="https://kumarshaz.github.io" ASTRO_BASE="/atruss-code-atlas" npm run build
```
