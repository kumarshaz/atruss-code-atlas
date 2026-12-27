---
title: Architecture — zulip/python-zulip-api
description: Arc42 and Pipeline report for zulip/python-zulip-api
---

# Repository Architecture Analysis: zulip/python-zulip-api

## Metadata
- **SHA**: `65705ebaa615d7554498727f8cb4e2650ce6118b`
- **Primary Ecosystem**: Python

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 2.31
- **avg_cyclomatic_complexity**: 2.42
- **component_count**: 10
- **dead_code_count**: 9
- **dead_code_symbols**: 9 entry(ies)
- **duplication_pct**: 70.72
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 209
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 100 entry(ies)
- **loc**: 27307
- **max_cognitive_complexity**: 199
- **max_cyclomatic_complexity**: 84
- **sloc**: 21333
- **test_file_count**: 150

# Architecture: zulip/python-zulip-api

## Context
- **Repository**: `zulip/python-zulip-api`
- **SHA**: `65705ebaa615d7554498727f8cb4e2650ce6118b`
- **Ecosystem**: Python
- **Framework**: Unknown

## Building Block View

```mermaid
graph TD;
    %% title: Building Block View — zulip/python-zulip-api
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
    send_message["send_message : CLI_COMMAND"]:::atlasJob
    upload_file["upload_file : CLI_COMMAND"]:::atlasJob
    update_message["update_message : CLI_COMMAND"]:::atlasJob
    delete_message["delete_message : CLI_COMMAND"]:::atlasJob
    add_reaction["add_reaction : CLI_COMMAND"]:::atlasJob
    remove_reaction["remove_reaction : CLI_COMMAND"]:::atlasJob
    get_message_history["get_message_history : CLI_COMMAND"]:::atlasJob
    mark_all_as_read["mark_all_as_read : CLI_COMMAND"]:::atlasJob
    get_subscriptions["get_subscriptions : CLI_COMMAND"]:::atlasJob
    handle_bot["handle_bot : API_ROUTE"]:::atlasJob
    repo_root(["zulip/python-zulip-api"]):::atlasRoot
    repo_root --> add_reaction
    repo_root --> delete_message
    repo_root --> get_message_history
    repo_root --> get_subscriptions
    repo_root --> handle_bot
    repo_root --> mark_all_as_read
    repo_root --> remove_reaction
    repo_root --> send_message
    repo_root --> update_message
    repo_root --> upload_file
```

## Component Details
- **send_message** (`zulip/zulip/cli.py`): CLI_COMMAND
- **upload_file** (`zulip/zulip/cli.py`): CLI_COMMAND
- **update_message** (`zulip/zulip/cli.py`): CLI_COMMAND
- **delete_message** (`zulip/zulip/cli.py`): CLI_COMMAND
- **add_reaction** (`zulip/zulip/cli.py`): CLI_COMMAND
- **remove_reaction** (`zulip/zulip/cli.py`): CLI_COMMAND
- **get_message_history** (`zulip/zulip/cli.py`): CLI_COMMAND
- **mark_all_as_read** (`zulip/zulip/cli.py`): CLI_COMMAND
- **get_subscriptions** (`zulip/zulip/cli.py`): CLI_COMMAND
- **handle_bot** (`zulip_botserver/zulip_botserver/server.py`): API_ROUTE

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (47.45/100)
- **Technical Debt Score**: 52.55
- **Estimated Remediation Effort**: 175.03h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 32.00 | 0.20 | avg_cc=2.42, max_cc=84, duplication=70.72%, dead_code=9 |
| Dependency Health | `C` | 76.67 | 0.15 | dependencies=36, outdated=0, vulnerable=6, has_lockfile=False |
| Maintainability | `F` | 37.00 | 0.15 | avg_cognitive=2.31, max_cognitive=199, fitness_violations=3, oversized_files=8 |
| Pipeline Health | `A` | 90.00 | 0.15 | workflows=2, operational_antipatterns=4, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=117, secrets=4, pipeline_security_findings=1 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (70.72) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (199.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (84.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 36 | **Vulnerabilities**: 117 | **Secrets**: 4

### Known Vulnerabilities (OSV)
- **[MEDIUM] `GHSA-237m-2qxv-ww7c`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-27x4-j476-jp5f`** `setuptools` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3cv6-jpf6-8222`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-3mjj-mr4f-qxmx`** `mercurial` `4.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3v62-ww8w-758m`** `mercurial` `4.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-3xr8-qfvj-9p9j`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-46cm-pfwv-cgf8`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4g5m-c9r5-49xf`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4jcj-7x88-m979`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-4mr4-7vjv-9hm6`** `mercurial` `4.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-4xpc-pv4p-pm3w`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-53gh-p8jc-7rg8`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-53mr-6c8q-9789`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5jmr-gcrj-2c9q`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5mg7-485q-xm76`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-5rjg-fvgr-3xxf`** `setuptools` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-69x8-hrgq-fjj8`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6qr3-3g89-m4jj`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-6v56-cpg6-3rpx`** `mercurial` `4.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-6w46-j5rx-g56g`** `pytest` `` (fixed: `none`, REACHABLE_FROM_CI)
- **[MEDIUM] `GHSA-6wvf-77m9-58rm`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-72m8-9m7m-h278`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7488-6r32-c95q`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7ggm-4rjg-594w`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-7hp6-4w63-5g45`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-879v-fggm-vxw2`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-8j42-pcfm-3467`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-9xv4-r2hf-26gh`** `mercurial` `4.3.1` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-c693-x898-5g4h`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-cx63-2mw6-8hw5`** `setuptools` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-fh2c-86xm-pm2x`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-fjcf-3j3r-78rp`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g26j-5385-hhw3`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g5ff-637f-6q2m`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-g5pg-73fc-hjwq`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gppg-gqw8-wh9g`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-gw2q-qw9j-rgv7`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-h35f-9h28-mq5c`** `setuptools` `` (fixed: `none`, REACHABLE_FROM_RUNTIME)
- **[MEDIUM] `GHSA-h6m6-jj8v-94jj`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)
- **[MEDIUM] `GHSA-hhww-mrg2-969h`** `litellm` `` (fixed: `none`, UNREACHABLE_DORMANT)

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `zulip_bots/zulip_bots/bots/twitpost/test_twitpost.py:13` (`"consumer_key": "abcd***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `zulip_bots/zulip_bots/bots/twitpost/test_twitpost.py:14` (`"consumer_secret": "aabb***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `zulip_bots/zulip_bots/bots/twitpost/test_twitpost.py:15` (`"access_token": "1234***REDACTED***",`)
- **[HIGH] `ATRUSS-SEC-005`** at `zulip_bots/zulip_bots/bots/twitpost/test_twitpost.py:16` (`"access_token_secret": "yf0S***REDACTED***",`)

### Inventory Sample
- `Trac` `1.2.2` (PyPI, `zulip/integrations/trac/requirements.txt`)
- `apiai` `*` (PyPI, `zulip_bots/zulip_bots/bots/dialogflow/requirements.txt`)
- `chess` `*` (PyPI, `zulip_bots/zulip_bots/bots/chessbot/requirements.txt`)
- `dropbox` `*` (PyPI, `zulip_bots/zulip_bots/bots/dropbox_share/requirements.txt`)
- `feedparser` `6.0.10` (PyPI, `zulip/integrations/rss/requirements.txt`)
- `gitlint` `0.13.0` (PyPI, `requirements.txt`)
- `google-api-python-client` `1.7.9` (PyPI, `zulip/integrations/google/requirements.txt`)
- `google-auth-httplib2` `0.0.3` (PyPI, `zulip/integrations/google/requirements.txt`)
- `google-auth-oauthlib` `0.4.0` (PyPI, `zulip/integrations/google/requirements.txt`)
- `irc` `20.3` (PyPI, `zulip/integrations/bridge_with_irc/requirements.txt`)
- `litellm` `*` (PyPI, `zulip/integrations/litellm/requirements.txt`)
- `matrix-nio` `*` (PyPI, `zulip/integrations/bridge_with_matrix/requirements.txt`)
- `mercurial` `4.3.1` (PyPI, `zulip/integrations/hg/requirements.txt`)
- `mypy` `1.8.0` (PyPI, `requirements.txt`)
- `platformdirs` `*` (PyPI, `zulip/integrations/codebase/requirements.txt`)
- `platformdirs` `*` (PyPI, `zulip/integrations/log2zulip/requirements.txt`)
- `pysvn` `0.1.0` (PyPI, `zulip/integrations/svn/requirements.txt`)
- `pytest` `*` (PyPI, `requirements.txt`)
- `pytest-cov` `*` (PyPI, `requirements.txt`)
- `python-dateutil` `*` (PyPI, `zulip/integrations/google/requirements.txt`)
- `pytz` `*` (PyPI, `zulip/integrations/google/requirements.txt`)
- `ruff` `0.2.2` (PyPI, `requirements.txt`)
- `setuptools` `*` (PyPI, `requirements.txt`)
- `simple_salesforce` `*` (PyPI, `zulip_bots/zulip_bots/bots/salesforce/requirements.txt`)
- `slack-sdk` `3.11.2` (PyPI, `zulip/integrations/bridge_with_slack/requirements.txt`)
- `sleekxmpp` `1.3.2` (PyPI, `zulip/integrations/jabber/requirements.txt`)
- `tweepy` `*` (PyPI, `zulip_bots/zulip_bots/bots/twitpost/requirements.txt`)
- `twine` `*` (PyPI, `requirements.txt`)
- `types-httplib2` `*` (PyPI, `requirements.txt`)
- `types-python-dateutil` `*` (PyPI, `requirements.txt`)
- ... (+6 more dependencies)

## Section 7: Code-to-Cloud Deployment Traceability

```mermaid
flowchart LR
    %% title: Code-to-Cloud Deployment Traceability
    classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
    classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
    classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
    classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
    subgraph code_modules["Code Modules"]
        mod_zulip["zulip"]:::atlasCategory
        mod_zulip_bots["zulip_bots"]:::atlasCategory
    end
    subgraph ci_jobs["CI/CD Jobs"]
        job_zulip_ci_yml_tests["zulip-ci.yml#tests"]:::atlasJob
        job_zulip_tests_yml_static_analysis["zulip-tests.yml#static-analysis"]:::atlasJob
        job_zulip_tests_yml_test["zulip-tests.yml#test"]:::atlasJob
    end
    mod_zulip -->|BUILT_BY| job_zulip_ci_yml_tests
    mod_zulip -->|BUILT_BY| job_zulip_tests_yml_static_analysis
    mod_zulip -->|BUILT_BY| job_zulip_tests_yml_test
    mod_zulip_bots -->|BUILT_BY| job_zulip_ci_yml_tests
```

- `zulip` (code_module) --[BUILT_BY]--> `zulip-ci.yml#tests` (ci_job)
- `zulip` (code_module) --[BUILT_BY]--> `zulip-tests.yml#static-analysis` (ci_job)
- `zulip` (code_module) --[BUILT_BY]--> `zulip-tests.yml#test` (ci_job)
- `zulip_bots` (code_module) --[BUILT_BY]--> `zulip-ci.yml#tests` (ci_job)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — zulip/python-zulip-api
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["zulip/python-zulip-api"]):::atlasRoot
  subgraph Zulip_server_CI_0["Zulip server CI"]
    direction TB
    0_tests["tests"]:::atlasJob
  end
  pipeline_root --> 0_tests
  subgraph build_1["build"]
    direction TB
    1_static_analysis["static-analysis"]:::atlasJob
    1_test["test"]:::atlasJob
  end
  pipeline_root --> 1_static_analysis
```
