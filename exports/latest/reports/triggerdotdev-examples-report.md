---
title: Architecture — triggerdotdev/examples
description: Arc42 and Pipeline report for triggerdotdev/examples
---

# Repository Architecture Analysis: triggerdotdev/examples

## Metadata
- **SHA**: `254ba91017356c126f03fa68fa448e6a016421e9`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 3.48
- **avg_cyclomatic_complexity**: 3.44
- **component_count**: 56
- **dead_code_count**: 2
- **dead_code_symbols**: 2 entry(ies)
- **duplication_pct**: 64.81
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 199
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Next.js
- **import_edges**: 100 entry(ies)
- **loc**: 17560
- **max_cognitive_complexity**: 72
- **max_cyclomatic_complexity**: 43
- **sloc**: 15047

# Architecture: triggerdotdev/examples

## Context
- **Repository**: `triggerdotdev/examples`
- **SHA**: `254ba91017356c126f03fa68fa448e6a016421e9`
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
    repo_root(["triggerdotdev/examples (56 components)"]):::atlasRoot
    subgraph sg_dir_0_clickhouse_chat_agent["clickhouse-chat-agent (11)"]
      direction TB
      dir_0_clickhouse_chat_agent["clickhouse-chat-agent (11)"]:::atlasCategory
      sub_0_0_src["src (10)"]:::atlasWorkflow
      dir_0_clickhouse_chat_agent --> sub_0_0_src
      sub_0_1__module_root_["(module root) (1)"]:::atlasWorkflow
      dir_0_clickhouse_chat_agent --> sub_0_1__module_root_
    end
    repo_root --> dir_0_clickhouse_chat_agent
    dir_1_batch_llm_evaluator["batch-llm-evaluator (8)"]:::atlasCategory
    repo_root --> dir_1_batch_llm_evaluator
    dir_2_claude_thinking_chatbot["claude-thinking-chatbot (8)"]:::atlasCategory
    repo_root --> dir_2_claude_thinking_chatbot
    dir_3_cursor_cli_demo["cursor-cli-demo (8)"]:::atlasCategory
    repo_root --> dir_3_cursor_cli_demo
    dir_4_claude_agent_github_wiki["claude-agent-github-wiki (6)"]:::atlasCategory
    repo_root --> dir_4_claude_agent_github_wiki
    dir_other_modules["+7 more modules (15)"]:::atlasMore
    repo_root --> dir_other_modules
```

## Component Details
- **broadway-deal-hunter** (`anchor-browser-web-scraper/package.json`): MODULE
- **article-summary-workflow** (`article-summary-workflow/package.json`): MODULE
- **RootLayout** (`article-summary-workflow/src/app/layout.tsx`): UI_COMPONENT
- **Flow** (`article-summary-workflow/src/components/Flow.tsx`): UI_COMPONENT
- **llm-evaluator** (`batch-llm-evaluator/package.json`): MODULE
- **RootLayout** (`batch-llm-evaluator/src/app/layout.tsx`): UI_COMPONENT
- **LLMEvaluatorPage** (`batch-llm-evaluator/src/app/page.tsx`): UI_COMPONENT
- **EvalCard** (`batch-llm-evaluator/src/components/EvalCard.tsx`): UI_COMPONENT
- **LLMEvaluator** (`batch-llm-evaluator/src/components/llm-evaluator.tsx`): UI_COMPONENT
- **AnthropicEval** (`batch-llm-evaluator/src/components/evals/Anthropic.tsx`): UI_COMPONENT
- **OpenAIEval** (`batch-llm-evaluator/src/components/evals/OpenAI.tsx`): UI_COMPONENT
- **XAIEval** (`batch-llm-evaluator/src/components/evals/XAI.tsx`): UI_COMPONENT
- **building-effective-agents** (`building-effective-agents/package.json`): MODULE
- **changelog-generator** (`changelog-generator/package.json`): MODULE
- **RootLayout** (`changelog-generator/app/layout.tsx`): UI_COMPONENT
- **Home** (`changelog-generator/app/page.tsx`): UI_COMPONENT
- **API_generate-changelog_route** (`changelog-generator/app/api/generate-changelog/route.ts`): API_ROUTE
- **ResponsePage** (`changelog-generator/app/response/[runId]/page.tsx`): UI_COMPONENT
- **claude-agent-github-wiki** (`claude-agent-github-wiki/package.json`): MODULE
- **RootLayout** (`claude-agent-github-wiki/app/layout.tsx`): UI_COMPONENT
- **Home** (`claude-agent-github-wiki/app/page.tsx`): UI_COMPONENT
- **API_abort_route** (`claude-agent-github-wiki/app/api/abort/route.ts`): API_ROUTE
- **API_analyze-repo_route** (`claude-agent-github-wiki/app/api/analyze-repo/route.ts`): API_ROUTE
- **ResponsePage** (`claude-agent-github-wiki/app/response/[runId]/page.tsx`): UI_COMPONENT
- **claude-agent-sdk-trigger** (`claude-agent-sdk-trigger/package.json`): MODULE
- **my-v0-project** (`claude-thinking-chatbot/package.json`): MODULE
- **RootLayout** (`claude-thinking-chatbot/app/layout.tsx`): UI_COMPONENT
- **ClaudeChatPage** (`claude-thinking-chatbot/app/page.tsx`): UI_COMPONENT (deps: ClaudeChat)
- **API_chat_route** (`claude-thinking-chatbot/app/api/chat/route.ts`): API_ROUTE
- **ClaudeChat** (`claude-thinking-chatbot/app/components/claude-chat.tsx`): UI_COMPONENT
- **ThemeProvider** (`claude-thinking-chatbot/components/theme-provider.tsx`): UI_COMPONENT
- **Toaster** (`claude-thinking-chatbot/components/toaster.tsx`): UI_COMPONENT
- **Toaster** (`claude-thinking-chatbot/components/ui/toaster.tsx`): UI_COMPONENT
- **clickhouse-chat-agent** (`clickhouse-chat-agent/package.json`): MODULE
- **RootLayout** (`clickhouse-chat-agent/src/app/layout.tsx`): UI_COMPONENT
- **Home** (`clickhouse-chat-agent/src/app/page.tsx`): UI_COMPONENT
- **BarChartView** (`clickhouse-chat-agent/src/components/charts.tsx`): UI_COMPONENT
- **LineChartView** (`clickhouse-chat-agent/src/components/charts.tsx`): UI_COMPONENT
- **AreaChartView** (`clickhouse-chat-agent/src/components/charts.tsx`): UI_COMPONENT
- **PieChartView** (`clickhouse-chat-agent/src/components/charts.tsx`): UI_COMPONENT
- **StatView** (`clickhouse-chat-agent/src/components/charts.tsx`): UI_COMPONENT
- **Chat** (`clickhouse-chat-agent/src/components/chat.tsx`): UI_COMPONENT
- **PointMapView** (`clickhouse-chat-agent/src/components/point-map.tsx`): UI_COMPONENT
- **Visualization** (`clickhouse-chat-agent/src/components/visualization.tsx`): UI_COMPONENT
- **cursor-cli-demo** (`cursor-cli-demo/package.json`): MODULE
- **RootLayout** (`cursor-cli-demo/app/layout.tsx`): UI_COMPONENT
- **Home** (`cursor-cli-demo/app/page.tsx`): UI_COMPONENT
- **API_trigger_route** (`cursor-cli-demo/app/api/trigger/route.ts`): API_ROUTE
- **AgentRunner** (`cursor-cli-demo/components/agent-runner.tsx`): UI_COMPONENT
- **ControlBar** (`cursor-cli-demo/components/control-bar.tsx`): UI_COMPONENT
- **CursorEventRow** (`cursor-cli-demo/components/cursor-event.tsx`): UI_COMPONENT
- **Terminal** (`cursor-cli-demo/components/terminal.tsx`): UI_COMPONENT (deps: CursorEventRow)
- **mastra-clothing-advisor-agent** (`mastra-agents/package.json`): MODULE
- **meme-generator** (`meme-generator-human-in-the-loop/package.json`): MODULE
- **RootLayout** (`meme-generator-human-in-the-loop/src/app/layout.tsx`): UI_COMPONENT
- **Home** (`meme-generator-human-in-the-loop/src/app/page.tsx`): UI_COMPONENT

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (42.97/100)
- **Technical Debt Score**: 57.03
- **Estimated Remediation Effort**: 4562.72h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 44.24 | 0.20 | avg_cc=3.44, max_cc=43, duplication=64.81%, dead_code=2 |
| Dependency Health | `A` | 95.50 | 0.15 | dependencies=19151, outdated=0, vulnerable=1722, has_lockfile=True |
| Maintainability | `F` | 52.00 | 0.15 | avg_cognitive=3.48, max_cognitive=72, fitness_violations=3, oversized_files=1 |
| Pipeline Health | `F` | 40.00 | 0.15 | workflows=0 |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=4529, secrets=0, pipeline_security_findings=0 |
| Test Coverage | `F` | 40.00 | 0.15 | coverage=unavailable, ci_test_job=False, test_files_detected=False |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (64.81) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (72.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (43.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 19151 | **Vulnerabilities**: 4529 | **Secrets**: 0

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
- `@ai-sdk/anthropic` `4.0.39` (npm, `voice-agent-demo/package.json`)
- `@ai-sdk/anthropic` `4.0.39` (npm, `voice-agent-demo/pnpm-lock.yaml`)
- `@ai-sdk/mcp` `1.0.66` (npm, `trigger-chat-agent/package.json`)
- `@ai-sdk/mcp` `1.0.66` (npm, `trigger-chat-agent/pnpm-lock.yaml`)
- `@ai-sdk/openai` `1.0.6` (npm, `batch-llm-evaluator/package-lock.json`)
- `@ai-sdk/openai` `1.0.6` (npm, `batch-llm-evaluator/package.json`)
- `@ai-sdk/openai` `1.1.5` (npm, `vercel-ai-sdk-deep-research-agent/package-lock.json`)
- `@ai-sdk/openai` `1.1.5` (npm, `vercel-ai-sdk-deep-research-agent/package.json`)
- ... (+19121 more dependencies)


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
