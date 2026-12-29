# Atruss Code Atlas — Documentation & Specification Index

Welcome to the canonical documentation hub for **Atruss Code Atlas**—the passive, zero-agent **Architectural Backbone & Boundary Posture Observatory**. This directory houses the authoritative product requirements, unified SpecKit specifications, metrics methodology, and agentic engineering governance guides for the platform.

---

## Document Lineage & Architecture Map

```mermaid
flowchart LR
    accTitle: Atruss Code Atlas Documentation and Specification Lineage
    accDescr: Diagram connecting Baseline PRD v1.0, Master PRD v2.0, Unified Spec 009, Parity Draft 010, 2026 Year-End Plan & Spec 011, Metrics Methodology, Agentic SDLC Playbook, and the Astro 6 M3 Observatory.
    Baseline["Baseline PRD v1.0<br/>(atruss-code-atlas-prd-baseline.md)<br/>Iterations 001 - 008 Foundation"]
    MasterPRD["Consolidated Master PRD v2.0<br/>(atruss-code-atlas-prd.md)<br/>001-008 + Rec #1..10 + Spec 011"]
    UnifiedSpec["Unified SpecKit Specification<br/>(atruss-code-atlas-unified-spec.md &<br/>specs/009-unified-atlas-spec/)<br/>US1-US13 | FR-001..FR-030"]
    Spec010["Parity & Hardening Draft<br/>(specs/010-parity-and-hardening/)<br/>Post-Release Gaps Tracker"]
    YearEndPlan["2026 Year-End Enhancement Plan<br/>(2026-year-end-enhancement-plan.md)<br/>Architectural Backbone + Non-Goals"]
    Spec011["Spec 011 Execution Package<br/>(specs/011-2026-year-end-architecture/)<br/>9-Lang CST · Scorecard v2 · SARIF Overlay<br/>PIPE-015..018 · AI-001..003 · /drift/ · 14 MCP"]
    Metrics["Metrics & Scoring Methodology<br/>(metrics-methodology.md)<br/>Scorecard v2 Math · Maturity · Rules"]
    SDLCGuide["Agentic SDLC Playbook<br/>(agentic-sdlc-guide.md)<br/>QRSPI · SDD · Harness · Swarm"]
    Portal["Astro 6 M3 Observatory<br/>(/, /orgs/, /drift/, 4-Tab Repo<br/>exports-cache.ts · catalog-index.json)"]

    Baseline --> MasterPRD
    MasterPRD --> UnifiedSpec
    MasterPRD --> YearEndPlan
    YearEndPlan --> Spec011
    Spec010 -.->|"CST & Hardening Inputs"| Spec011
    MasterPRD --> Metrics
    Spec011 -->|"Verified Implementation"| Metrics
    SDLCGuide -.->|"Governs & Validates"| Spec011
    Spec011 --> Portal
```

---

## 1. Core Product & Specification Documents (`docs/`)

| Document | Objective & Scope | Target Audience |
| :--- | :--- | :--- |
| **[`atruss-code-atlas-prd-baseline.md`](./atruss-code-atlas-prd-baseline.md)**<br/>*(Baseline PRD v1.0)* | Preserves the clean **v1.0 Baseline Product Requirements Document** delivered across Iterations `001` through `008` (27-column discovery, structural code analysis, pipeline DAG extraction, `AP-001`–`AP-007` heuristics, Material Design 3 Astro Starlight portal, and 100-repo benchmark). | Product Managers, Architects, Auditors establishing baseline vs. v2.x delta |
| **[`atruss-code-atlas-prd.md`](./atruss-code-atlas-prd.md)**<br/>*(Consolidated Master PRD v2.x — Spec 011 Synced)* | The **authoritative single-source-of-truth Master PRD**. Consolidates executive vision, explicit **Non-Goals** vs. vulnerability scanners, Constitution v2.1.0, `001`–`008` forensic lineage, Top 10 Roadmap (`REC-01`–`REC-10`), and **Spec `011` baseline updates** (9-language CST, API contracts, `ATRUSS-PIPE-015..018`, `ATRUSS-AI-001..003`, multi-CI, Scorecard v2, passive `--ingest-sarif`, `/drift/`, per-repo `llms.txt`, and 14 MCP tools). | Executives, Product Owners, Principal Architects, Tech Leads, DevOps & AppSec Leads |
| **[`atruss-code-atlas-unified-spec.md`](./atruss-code-atlas-unified-spec.md)**<br/>*(Unified SpecKit Specification — `009`)* | Collates `001`–`008` and Horizon 2 (`REC-01`–`REC-10`) into an executable SpecKit specification (`US1`–`US13`, `FR-001`–`FR-030`, `SC-001`–`SC-010`). | Software Engineers, QA/SDETs, AI Coding Agents, Compliance Reviewers |
| **[`2026-year-end-enhancement-plan.md`](./2026-year-end-enhancement-plan.md)**<br/>*(2026 Year-End Audit & Enhancement Plan)* | Empirical forensic audit of the live 320-repository corpus (`exports/latest/`), defining the **Architectural Backbone + Non-Goals** thesis, Waves 1–4 execution plan, and **Spec `011` implementation status tracker**. | CTOs, Principal Architects, Staff Engineers, Platform & AppSec Leads |
| **[`metrics-methodology.md`](./metrics-methodology.md)**<br/>*(Metrics & Scoring Methodology — Scorecard v2)* | Exact code-verified reference for **Calibrated Scorecard v2** (`scorecard_schema_version: "2.0"`, `confidence` tiers, `log2` decay, critical floor caps, passive test maturity `40–85`, `remediation_hours`), calibrated **`OrgMaturityScore`**, 9-language CST metrics, `ATRUSS-ARCH-001..005`, `ATRUSS-PIPE-001..018`, `ATRUSS-AI-001..003`, secret `context_scope`, `--ingest-sarif` overlay, and `architectural_risk_hotspots` convergence. | Engineering Leaders, Architects, Auditors, Platform Teams |
| **[`agentic-sdlc-guide.md`](./agentic-sdlc-guide.md)**<br/>*(Agentic SDLC Playbook)* | Educational engineering playbook and empirical case study detailing **SpecKit SDD**, **Antigravity Parallel Swarms**, **`RPI -> QRSPI`**, **Harness Engineering** (*Guides + Sensors*), and the **3-Layer Hybrid 5-Gate Governance Model**. | VP of Engineering, Engineering Managers, Staff Engineers, AI Platform Teams |
| **[`agentic-sdlc-research-and-update-plan.md`](./agentic-sdlc-research-and-update-plan.md)**<br/>*(Agentic SDLC Research & Update Plan)* | Industry research synthesis (`QRSPI`, Harness Engineering, SpecKit, Multi-Agent Swarm Governance) mapped to concrete documentation and harness tracks across the repo. | AI Platform Engineers, Technical Writers, Governance & DevEx Leads |

---

## 2. Spec `011` Active Execution Package (`specs/011-2026-year-end-architecture/`)

Executes the 2026 Year-End Architectural Backbone, Observatory Display & Boundary Security Posture plan across Coordinator Foundation + Wave A (4 parallel workers, merged) + Coordinator Integration Bridge + Wave B (display portal & docs sync):

| Artifact | Objective & Scope | Verification Gate |
| :--- | :--- | :--- |
| **[`../specs/011-2026-year-end-architecture/spec.md`](../specs/011-2026-year-end-architecture/spec.md)** | Authoritative Spec `011` feature specification (`US1`–`US5`, `FR-001`–`FR-020`, `SC-001`–`SC-008`), explicitly separating Architectural Backbone ownership from scanner Non-Goals. | **Gate 1**: 100% `FR` and `SC` coverage in `tasks.md`. |
| **[`../specs/011-2026-year-end-architecture/plan.md`](../specs/011-2026-year-end-architecture/plan.md)** | Implementation plan mapping disjoint worker lanes (`signal-supply-chain`, `polyglot-architecture`, `pipeline-boundaries`, `scorecard-drift-mcp`, `web-command-drift`, `web-repo-tabs`, `docs-spec-sync`) and concrete repo paths. | **Gate 1**: `missing_targets = 0`. |
| **[`../specs/011-2026-year-end-architecture/tasks.md`](../specs/011-2026-year-end-architecture/tasks.md)** | Task traceability matrix (`T001`–`T028`): Phase 1–3 (`T001`–`T019` `[x]`) complete; Phase 4 (`T020`–`T027`) executing Wave B; Phase 5 (`T028`) final merge & 5-Gate validation. | **Gate 1–5**: Target **Grade `A`**, `0` skips. |
| **[`../specs/011-2026-year-end-architecture/checklists/requirements.md`](../specs/011-2026-year-end-architecture/checklists/requirements.md)** | SpecKit specification quality and readiness checklist. | SpecKit Readiness Gate |

---

## 3. Prior SpecKit Execution Packages (`specs/009` & `specs/010`)

### `specs/009-unified-atlas-spec/` (Delivered Baseline + Horizon 2)
- [`../specs/009-unified-atlas-spec/spec.md`](../specs/009-unified-atlas-spec/spec.md) (`US1`–`US13`, `FR-001`–`FR-030`, `SC-001`–`SC-010`)
- [`../specs/009-unified-atlas-spec/plan.md`](../specs/009-unified-atlas-spec/plan.md) · [`../specs/009-unified-atlas-spec/tasks.md`](../specs/009-unified-atlas-spec/tasks.md) (`T001`–`T030` `[x]`) · [`../specs/009-unified-atlas-spec/checklists/requirements.md`](../specs/009-unified-atlas-spec/checklists/requirements.md)

### `specs/010-parity-and-hardening/` (Draft — Partially Delivered by Spec `011`)
Tracks post-release parity gaps; Go/Rust/Ruby/PHP/Elixir Tree-sitter CST depth (`FR-004`/`FR-005`) and `atruss check` OSV parity are now delivered in **Spec `011`**, while remaining items (e.g., `is_outdated` registry lookup, `scripts/curate_corpus.py` 372-repo sync, expanded `--random-sample`) stay tracked here:
- [`../specs/010-parity-and-hardening/spec.md`](../specs/010-parity-and-hardening/spec.md) (`US1`–`US4`, `FR-001`–`FR-010`, `SC-001`–`SC-008`)
- [`../specs/010-parity-and-hardening/plan.md`](../specs/010-parity-and-hardening/plan.md) · [`../specs/010-parity-and-hardening/tasks.md`](../specs/010-parity-and-hardening/tasks.md) · [`../specs/010-parity-and-hardening/checklists/requirements.md`](../specs/010-parity-and-hardening/checklists/requirements.md)

---

## 4. Recommended Reading Order by Role

1. **New Stakeholders & Engineering Leaders**: Start with [`../README.md`](../README.md) (positioning, Non-Goals & persona value), then [`2026-year-end-enhancement-plan.md`](./2026-year-end-enhancement-plan.md) and [`metrics-methodology.md`](./metrics-methodology.md).
2. **Product Managers & System Architects**: Read [`atruss-code-atlas-prd-baseline.md`](./atruss-code-atlas-prd-baseline.md) for the v1.0 foundation, followed by [`atruss-code-atlas-prd.md`](./atruss-code-atlas-prd.md) and [`../specs/011-2026-year-end-architecture/spec.md`](../specs/011-2026-year-end-architecture/spec.md).
3. **Contributors, Web Developers & AI Coding Agents**: Read [`../web/README.md`](../web/README.md), [`../specs/011-2026-year-end-architecture/plan.md`](../specs/011-2026-year-end-architecture/plan.md), and [`../specs/011-2026-year-end-architecture/tasks.md`](../specs/011-2026-year-end-architecture/tasks.md), and validate changes with:
   ```bash
   python scripts/validate_agent_workflow.py --spec specs/011-2026-year-end-architecture
   ```

---

## 5. Multi-Lane Delivery via Antigravity Swarms & GitHub-Native CI/CD

Atruss Code Atlas combines parallel specialized subagent lanes with deterministic GitHub-native verification:
- **Wave A (Merged Core Engine & Posture)**: `signal-supply-chain` (OSV hydration, secret `context_scope`, CycloneDX v1.6 edges), `polyglot-architecture` (9-language Tree-sitter CST, `iac_structural.py`, `ATRUSS-ARCH-003`, `contract_extractor.py`), `pipeline-boundaries` (`ATRUSS-PIPE-004/008/009/011` fixes + `015..018`, GitLab/ADO/composite action adapters, `agentic_boundaries.py`, `sarif_overlay.py`, repo-scoped C2C edges), and `scorecard-drift-mcp` (Scorecard v2, signal-only drift, per-repo `llms/{org}-{repo}.txt`, calibrated `OrgMaturityScore`, `catalog-index.json`, 14 MCP tools).
- **Wave B (Observatory Display & Docs Sync)**: `web-command-drift` (`exports-cache.ts`, `/`, `/orgs/`, `/drift/`), `web-repo-tabs` (4-Tab Repo upgrades & web tests), and `docs-spec-sync` (documentation synchronization).
- **GitHub-Native Verification**:
  - **CI Gate ([`../.github/workflows/tests.yml`](../.github/workflows/tests.yml))**: `ruff check`, `pytest`, Astro portal tests & dual builds (`/` and `ASTRO_BASE=/atruss-code-atlas`), and the 5-Gate Validator (`validate_agent_workflow.py`).
  - **Scheduled Refresh ([`../.github/workflows/daily-export.yml`](../.github/workflows/daily-export.yml))** & **Portal Publishing ([`../.github/workflows/deploy-pages.yml`](../.github/workflows/deploy-pages.yml))**: Daily/weekly corpus updates merged into `exports/latest/` and published statically to GitHub Pages.
