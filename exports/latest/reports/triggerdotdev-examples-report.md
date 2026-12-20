---
title: Architecture — triggerdotdev/examples
description: Arc42 and Pipeline report for triggerdotdev/examples
---

# Repository Architecture Analysis: triggerdotdev/examples

## Metadata
- **SHA**: `4a38def2870628e3e6fb7f05cb741a2ab813ec2f`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.78
- **avg_cyclomatic_complexity**: 3.18
- **component_count**: 87
- **dead_code_count**: 9
- **dead_code_symbols**: 9 entry(ies)
- **duplication_pct**: 70.4
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 327
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 28246
- **max_cognitive_complexity**: 72
- **max_cyclomatic_complexity**: 43
- **sloc**: 24429
- **test_file_count**: 30

# Architecture: triggerdotdev/examples

## Context
- **Repository**: `triggerdotdev/examples`
- **SHA**: `4a38def2870628e3e6fb7f05cb741a2ab813ec2f`
- **Ecosystem**: JavaScript/TypeScript
- **Framework**: Next.js

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — triggerdotdev/examples
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    repo_root(["triggerdotdev/examples (87 components)"]):::atlasRoot
    subgraph sg_dir_0_composio_email_assistant["composio-email-assistant (22)"]
      direction TB
      dir_0_composio_email_assistant["composio-email-assistant (22)"]:::atlasCategory
      sub_0_0_src["src (21)"]:::atlasWorkflow
      dir_0_composio_email_assistant --> sub_0_0_src
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_composio_email_assistant --> sub_0_1__module_root_
    end
    repo_root --> dir_0_composio_email_assistant
    subgraph sg_dir_1_clerk_onboarding_agent["clerk-onboarding-agent (20)"]
      direction TB
      dir_1_clerk_onboarding_agent["clerk-onboarding-agent (20)"]:::atlasCategory
      sub_1_0_starter["starter (10)"]:::atlasWorkflow
      dir_1_clerk_onboarding_agent --> sub_1_0_starter
      sub_1_1_src["src (9)"]:::atlasWorkflow
      dir_1_clerk_onboarding_agent --> sub_1_1_src
      sub_1_2__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_1_clerk_onboarding_agent --> sub_1_2__module_root_
    end
    repo_root --> dir_1_clerk_onboarding_agent
    subgraph sg_dir_2_clickhouse_chat_agent["clickhouse-chat-agent (11)"]
      direction TB
      dir_2_clickhouse_chat_agent["clickhouse-chat-agent (11)"]:::atlasCategory
      sub_2_0_src["src (10)"]:::atlasWorkflow
      dir_2_clickhouse_chat_agent --> sub_2_0_src
      sub_2_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_2_clickhouse_chat_agent --> sub_2_1__module_root_
    end
    repo_root --> dir_2_clickhouse_chat_agent
    dir_3_batch_llm_evaluator["batch-llm-evaluator (8)"]:::atlasCategory
    repo_root --> dir_3_batch_llm_evaluator
    dir_4_claude_thinking_chatbot["claude-thinking-chatbot (8)"]:::atlasCategory
    repo_root --> dir_4_claude_thinking_chatbot
    dir_other_modules["+7 more modules (18)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details

Showing top 60 representative components out of 87 across 12 module group(s):

- **Module `composio-email-assistant`** (22 components — UI_COMPONENT: 19, API_ROUTE: 2, MODULE: 1)
- **Module `clerk-onboarding-agent`** (20 components — UI_COMPONENT: 18, MODULE: 2)
- **Module `clickhouse-chat-agent`** (11 components — UI_COMPONENT: 10, MODULE: 1)
- **Module `batch-llm-evaluator`** (8 components — UI_COMPONENT: 7, MODULE: 1)
- **Module `claude-thinking-chatbot`** (8 components — UI_COMPONENT: 6, MODULE: 1, API_ROUTE: 1)
- **Module `claude-agent-github-wiki`** (6 components — UI_COMPONENT: 3, API_ROUTE: 2, MODULE: 1)
- **Module `changelog-generator`** (5 components — UI_COMPONENT: 3, MODULE: 1, API_ROUTE: 1)
- **Module `article-summary-workflow`** (3 components — UI_COMPONENT: 2, MODULE: 1)
- **Module `anchor-browser-web-scraper`** (1 components — MODULE: 1)
- **Module `api-change-notifier`** (1 components — MODULE: 1)
- **Module `building-effective-agents`** (1 components — MODULE: 1)
- **Module `claude-agent-sdk-trigger`** (1 components — MODULE: 1)

- **ApprovalPage** (`composio-email-assistant/src/app/(dashboard)/approvals/[id]/page.tsx`): UI_COMPONENT (deps: DecisionPanel, EditReply, RunWatcher)
- **ClaudeChatPage** (`claude-thinking-chatbot/app/page.tsx`): UI_COMPONENT (deps: ClaudeChat)
- **LoginPage** (`composio-email-assistant/src/app/(auth)/login/page.tsx`): UI_COMPONENT (deps: LoginForm)
- **SettingsPage** (`composio-email-assistant/src/app/(dashboard)/settings/page.tsx`): UI_COMPONENT (deps: SchedulingForm)
- **API_[...all]_route** (`composio-email-assistant/src/app/api/auth/[...all]/route.ts`): API_ROUTE
- **API_abort_route** (`claude-agent-github-wiki/app/api/abort/route.ts`): API_ROUTE
- **API_analyze-repo_route** (`claude-agent-github-wiki/app/api/analyze-repo/route.ts`): API_ROUTE
- **API_callback_route** (`composio-email-assistant/src/app/api/composio/callback/route.ts`): API_ROUTE
- **API_chat_route** (`claude-thinking-chatbot/app/api/chat/route.ts`): API_ROUTE
- **API_generate-changelog_route** (`changelog-generator/app/api/generate-changelog/route.ts`): API_ROUTE
- **ActivityList** (`composio-email-assistant/src/components/activity-list.tsx`): UI_COMPONENT
- **ActivityPage** (`composio-email-assistant/src/app/(dashboard)/activity/page.tsx`): UI_COMPONENT
- **AdminPage** (`clerk-onboarding-agent/src/app/admin/page.tsx`): UI_COMPONENT
- **AdminPage** (`clerk-onboarding-agent/starter/src/app/admin/page.tsx`): UI_COMPONENT
- **AnthropicEval** (`batch-llm-evaluator/src/components/evals/Anthropic.tsx`): UI_COMPONENT
- **AppSidebar** (`composio-email-assistant/src/components/app-sidebar.tsx`): UI_COMPONENT
- **ApprovalsPage** (`composio-email-assistant/src/app/(dashboard)/approvals/page.tsx`): UI_COMPONENT
- **AreaChartView** (`clickhouse-chat-agent/src/components/charts.tsx`): UI_COMPONENT
- **BarChartView** (`clickhouse-chat-agent/src/components/charts.tsx`): UI_COMPONENT
- **Chat** (`clickhouse-chat-agent/src/components/chat.tsx`): UI_COMPONENT
- **ClaudeChat** (`claude-thinking-chatbot/app/components/claude-chat.tsx`): UI_COMPONENT
- **DashboardLayout** (`composio-email-assistant/src/app/(dashboard)/layout.tsx`): UI_COMPONENT
- **DecisionPanel** (`composio-email-assistant/src/app/(dashboard)/approvals/[id]/decision-panel.tsx`): UI_COMPONENT
- **EditReply** (`composio-email-assistant/src/app/(dashboard)/approvals/[id]/edit-reply.tsx`): UI_COMPONENT
- **EmptyState** (`composio-email-assistant/src/components/empty-state.tsx`): UI_COMPONENT
- **EvalCard** (`batch-llm-evaluator/src/components/EvalCard.tsx`): UI_COMPONENT
- **Flow** (`article-summary-workflow/src/components/Flow.tsx`): UI_COMPONENT
- **Home** (`changelog-generator/app/page.tsx`): UI_COMPONENT
- **Home** (`claude-agent-github-wiki/app/page.tsx`): UI_COMPONENT
- **Home** (`clickhouse-chat-agent/src/app/page.tsx`): UI_COMPONENT
- **HomePage** (`clerk-onboarding-agent/src/app/page.tsx`): UI_COMPONENT
- **HomePage** (`clerk-onboarding-agent/starter/src/app/page.tsx`): UI_COMPONENT
- **LLMEvaluator** (`batch-llm-evaluator/src/components/llm-evaluator.tsx`): UI_COMPONENT
- **LLMEvaluatorPage** (`batch-llm-evaluator/src/app/page.tsx`): UI_COMPONENT
- **LineChartView** (`clickhouse-chat-agent/src/components/charts.tsx`): UI_COMPONENT
- **LoginForm** (`composio-email-assistant/src/app/(auth)/login/login-form.tsx`): UI_COMPONENT
- **OpenAIEval** (`batch-llm-evaluator/src/components/evals/OpenAI.tsx`): UI_COMPONENT
- **OverviewPage** (`composio-email-assistant/src/app/(dashboard)/page.tsx`): UI_COMPONENT
- **PageHeader** (`composio-email-assistant/src/components/page-header.tsx`): UI_COMPONENT
- **PieChartView** (`clickhouse-chat-agent/src/components/charts.tsx`): UI_COMPONENT
- **PointMapView** (`clickhouse-chat-agent/src/components/point-map.tsx`): UI_COMPONENT
- **RefreshWhilePending** (`clerk-onboarding-agent/src/components/refresh-while-pending.tsx`): UI_COMPONENT
- **RefreshWhilePending** (`clerk-onboarding-agent/starter/src/components/refresh-while-pending.tsx`): UI_COMPONENT
- **ResponsePage** (`changelog-generator/app/response/[runId]/page.tsx`): UI_COMPONENT
- **ResponsePage** (`claude-agent-github-wiki/app/response/[runId]/page.tsx`): UI_COMPONENT
- **RootLayout** (`article-summary-workflow/src/app/layout.tsx`): UI_COMPONENT
- **RootLayout** (`batch-llm-evaluator/src/app/layout.tsx`): UI_COMPONENT
- **RootLayout** (`changelog-generator/app/layout.tsx`): UI_COMPONENT
- **RootLayout** (`claude-agent-github-wiki/app/layout.tsx`): UI_COMPONENT
- **RootLayout** (`claude-thinking-chatbot/app/layout.tsx`): UI_COMPONENT
- **RootLayout** (`clerk-onboarding-agent/src/app/layout.tsx`): UI_COMPONENT
- **RootLayout** (`clerk-onboarding-agent/starter/src/app/layout.tsx`): UI_COMPONENT
- **RootLayout** (`clickhouse-chat-agent/src/app/layout.tsx`): UI_COMPONENT
- **RootLayout** (`composio-email-assistant/src/app/layout.tsx`): UI_COMPONENT
- **RunWatcher** (`composio-email-assistant/src/app/(dashboard)/approvals/[id]/run-watcher.tsx`): UI_COMPONENT
- **SchedulingForm** (`composio-email-assistant/src/app/(dashboard)/settings/scheduling-form.tsx`): UI_COMPONENT
- **SignInPage** (`clerk-onboarding-agent/src/app/sign-in/[[...sign-in]]/page.tsx`): UI_COMPONENT
- **SignInPage** (`clerk-onboarding-agent/starter/src/app/sign-in/[[...sign-in]]/page.tsx`): UI_COMPONENT
- **SignUpFlow** (`clerk-onboarding-agent/src/components/sign-up-flow.tsx`): UI_COMPONENT
- **SignUpFlow** (`clerk-onboarding-agent/starter/src/components/sign-up-flow.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (44.14/100)
- **Technical Debt Score**: 55.86
- **Estimated Remediation Effort**: 5070.80h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 31.28 | 0.20 | avg_cc=3.18, max_cc=43, duplication=70.40%, dead_code=9 |
| Dependency Health | `A` | 95.53 | 0.15 | dependencies=23534, outdated=0, vulnerable=2102, has_lockfile=True |
| Maintainability | `F` | 47.00 | 0.15 | avg_cognitive=2.78, max_cognitive=72, fitness_violations=3, oversized_files=2 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=5031, secrets=1, pipeline_security_findings=0 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (70.4) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (72.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (43.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 23534 | **Vulnerabilities**: 5031 | **Secrets**: 1

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.24.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.24.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.24.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.29.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.24.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.24.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.30.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jm-h49p-29qw`** `@modelcontextprotocol/sdk` `1.30.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-22jq-vg5j-6vgg`** `ip-address` `10.2.0` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-238p-pmpm-9mq7`** `katex` `0.16.27` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-238p-pmpm-9mq7`** `katex` `0.16.27` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.0.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.1.1` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.1.2` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `3.0.3` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `9.0.5` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-23c5-xmqv-rm74`** `minimatch` `10.0.1` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[CRITICAL] `ATRUSS-SEC-002`** at `api-change-notifier/.env.example:5` (`GITHUB_TOKEN=gith***REDACTED***`)

### Inventory Sample
- `Pillow` `13.0.0` (PyPI, `python-image-processing/requirements.txt`)
- `PyMuPDF` `1.23.8` (PyPI, `python-pdf-form-extractor/requirements.txt`)
- `crawl4ai` `*` (PyPI, `python-crawl4ai/requirements.txt`)
- `markitdown` `*` (PyPI, `python-doc-to-markdown-converter/requirements.txt`)
- `numpy` `1.26.3` (PyPI, `python-image-processing/requirements.txt`)
- `openai-agents` `*` (PyPI, `openai-agent-sdk-guardrails-examples/requirements.txt`)
- `opencv-python` `4.8.1.78` (PyPI, `python-image-processing/requirements.txt`)
- `playwright` `*` (PyPI, `python-crawl4ai/requirements.txt`)
- `python-dotenv` `1.0.0` (PyPI, `python-image-processing/requirements.txt`)
- `requests` `2.32.4` (PyPI, `python-image-processing/requirements.txt`)
- `requests` `2.32.4` (PyPI, `python-pdf-form-extractor/requirements.txt`)
- `urllib3` `2.0.0` (PyPI, `python-crawl4ai/requirements.txt`)
- `@ai-sdk/anthropic` `1.0.2` (npm, `batch-llm-evaluator/package-lock.json`)
- `@ai-sdk/anthropic` `1.0.2` (npm, `batch-llm-evaluator/package.json`)
- `@ai-sdk/anthropic` `1.1.11` (npm, `claude-thinking-chatbot/package-lock.json`)
- `@ai-sdk/anthropic` `1.1.11` (npm, `claude-thinking-chatbot/package.json`)
- `@ai-sdk/anthropic` `2.0.57` (npm, `smart-spreadsheet/package-lock.json`)
- `@ai-sdk/anthropic` `2.0.57` (npm, `smart-spreadsheet/package.json`)
- `@ai-sdk/anthropic` `3.0.0` (npm, `clickhouse-chat-agent/package.json`)
- `@ai-sdk/anthropic` `3.0.0` (npm, `trigger-chat-agent/package.json`)
- `@ai-sdk/anthropic` `3.0.105` (npm, `trigger-chat-agent/pnpm-lock.yaml`)
- `@ai-sdk/anthropic` `3.0.92` (npm, `clickhouse-chat-agent/pnpm-lock.yaml`)
- `@ai-sdk/anthropic` `4.0.106` (npm, `composio-email-assistant/package.json`)
- `@ai-sdk/anthropic` `4.0.106` (npm, `composio-email-assistant/pnpm-lock.yaml`)
- `@ai-sdk/anthropic` `4.0.110` (npm, `api-change-notifier/package-lock.json`)
- `@ai-sdk/anthropic` `4.0.110` (npm, `api-change-notifier/package.json`)
- `@ai-sdk/anthropic` `4.0.113` (npm, `vapi-screening-agent/package-lock.json`)
- `@ai-sdk/anthropic` `4.0.113` (npm, `vapi-screening-agent/package.json`)
- `@ai-sdk/anthropic` `4.0.39` (npm, `voice-agent-demo/package.json`)
- `@ai-sdk/anthropic` `4.0.39` (npm, `voice-agent-demo/pnpm-lock.yaml`)
- ... (+23504 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_composio_email_assistant["composio-email-assistant"]:::atlasCategory
    end
    subgraph build_artifacts["Build Artifacts / Containers"]
        art_composio_email_assistant_docker_compose_yml["composio-email-assistant/docker-compose.yml"]:::atlasWorkflow
    end
    mod_composio_email_assistant -->|PACKAGED_BY| art_composio_email_assistant_docker_compose_yml
```

- `composio-email-assistant` (code_module) --[PACKAGED_BY]--> `composio-email-assistant/docker-compose.yml` (container)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — triggerdotdev/examples
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  NoWorkflows[No Workflows Detected]:::atlasMore
```
