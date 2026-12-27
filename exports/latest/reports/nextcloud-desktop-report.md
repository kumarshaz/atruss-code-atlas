---
title: Architecture — nextcloud/desktop
description: Arc42 and Pipeline report for nextcloud/desktop
---

# Repository Architecture Analysis: nextcloud/desktop

## Metadata
- **SHA**: `1017f59d379a38758f14cdeb85c3d2a2499f1535`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 59.33
- **avg_cyclomatic_complexity**: 18.18
- **component_count**: 0
- **dead_code_count**: 1
- **dead_code_symbols**: 1 entry(ies)
- **duplication_pct**: 99.96
- **file_complexities**: 25 entry(ies)
- **files_analyzed**: 65
- **fitness_passed**: False
- **fitness_violation_count**: 3
- **framework**: Unknown
- **import_edges**: 0 entry(ies)
- **loc**: 535899
- **max_cognitive_complexity**: 103
- **max_cyclomatic_complexity**: 27
- **sloc**: 534330
- **test_file_count**: 347

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (36.65/100)
- **Technical Debt Score**: 63.35
- **Estimated Remediation Effort**: 128.08h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 25.00 | 0.20 | avg_cc=18.18, max_cc=27, duplication=99.96%, dead_code=1 |
| Dependency Health | `A` | 90.00 | 0.15 | dependencies=0 (no manifests parsed) |
| Maintainability | `F` | 12.00 | 0.15 | avg_cognitive=59.33, max_cognitive=103, fitness_violations=3, oversized_files=25 |
| Pipeline Health | `F` | 39.00 | 0.15 | workflows=23, operational_antipatterns=22, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=0, secrets=5, pipeline_security_findings=20 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (99.96) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (103.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (27.0) exceeds policy threshold (20.0).

## Supply Chain Dependencies, Vulnerabilities & Secrets

- **Dependencies Parsed**: 0 | **Vulnerabilities**: 0 | **Secrets**: 5

### Secret Findings (Redacted)
- **[HIGH] `ATRUSS-SEC-005`** at `admin/win/msi/RegistryCleanup.vbs.in:37` (`strSyncRootManagerKeyPath = "SOFT***REDACTED***"`)
- **[HIGH] `ATRUSS-SEC-005`** at `shell_integration/windows/WinShellExt.wxs.in:17` (`<?define ContextMenuRegKeyName  = "@APP***REDACTED***" ?>`)
- **[HIGH] `ATRUSS-SEC-005`** at `shell_integration/windows/WinShellExt.wxs.in:73` (`<RegistryKey Root="HKLM" Key="SOFT***REDACTED***">`)
- **[CRITICAL] `ATRUSS-SEC-004`** at `test/e2etestsfakecertprivatekey.pem:1` (`-----BEGIN ... PRIVATE KEY----- [REDACTED]`)
- **[HIGH] `ATRUSS-SEC-005`** at `test/fake2eelocksucceeded.json:3` (`"data": { "e2e-token": "U1SH***REDACTED***" },`)


## CI/CD Pipeline Topology

```mermaid
graph TD;
  %% title: CI/CD Pipeline Topology — nextcloud/desktop
  classDef atlasRoot fill:#004882,stroke:#a3c9ff,stroke-width:2px,color:#d3e4ff
  classDef atlasCategory fill:#212428,stroke:#E87A48,stroke-width:1.5px,color:#dfe3eb
  classDef atlasWorkflow fill:#1b2026,stroke:#a3c9ff,stroke-width:1.5px,color:#dfe3eb
  classDef atlasJob fill:#171c22,stroke:#8d9199,stroke-width:1px,color:#dfe3eb
  classDef atlasTarget fill:#005227,stroke:#8bd99b,stroke-width:1.5px,color:#a7f6b6
  classDef atlasAlert fill:#93000a,stroke:#ffb4ab,stroke-width:1.5px,color:#ffdad6
  classDef atlasMore fill:#252a31,stroke:#8d9199,stroke-dasharray:4 4,color:#c3c6cf
  pipeline_root(["nextcloud/desktop (23 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (17 workflows · 22 jobs)"]
    direction TB
    subgraph sg_wf_1_Commits["Commits (2 jobs)"]
      direction TB
      wf_1_Commits(["Trigger: Commits"]):::atlasWorkflow
      job_1_commit_message_check["commit-message-check"]:::atlasJob
      job_1_block_unconventional_commits["block-unconventional-commits"]:::atlasJob
      wf_1_Commits --> job_1_commit_message_check
      wf_1_Commits --> job_1_block_unconventional_commits
    end
    pipeline_root --> wf_1_Commits
    subgraph sg_wf_12_macOS["macOS (2 jobs)"]
      direction TB
      wf_12_macOS(["Trigger: macOS"]):::atlasWorkflow
      job_12_setup_craft["setup_craft"]:::atlasJob
      job_12_build["build"]:::atlasJob
      wf_12_macOS --> job_12_setup_craft
      job_12_setup_craft --> job_12_build
    end
    pipeline_root --> wf_12_macOS
    subgraph sg_wf_15_Nextcloud_File_Provider_Kit["Nextcloud File Provider Kit (2 jobs)"]
      direction TB
      wf_15_Nextcloud_File_Provider_Kit(["Trigger: Nextcloud File Provider Kit"]):::atlasWorkflow
      job_15_Lint["Lint"]:::atlasJob
      job_15_Tests["Tests"]:::atlasJob
      wf_15_Nextcloud_File_Provider_Kit --> job_15_Lint
      wf_15_Nextcloud_File_Provider_Kit --> job_15_Tests
    end
    pipeline_root --> wf_15_Nextcloud_File_Provider_Kit
    subgraph sg_wf_21_Translations["Translations (2 jobs)"]
      direction TB
      wf_21_Translations(["Trigger: Translations"]):::atlasWorkflow
      job_21_check_german["check-german"]:::atlasJob
      job_21_check_ellipsis["check-ellipsis"]:::atlasJob
      wf_21_Translations --> job_21_check_german
      wf_21_Translations --> job_21_check_ellipsis
    end
    pipeline_root --> wf_21_Translations
  end
  subgraph sg_grp_1_Automation___Other["Automation & Other (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_2_Label_issues["Label issues (1 jobs)"]
      direction TB
      wf_2_Label_issues(["Trigger: Label issues"]):::atlasWorkflow
      job_2_add_os_label["add-os-label"]:::atlasJob
      wf_2_Label_issues --> job_2_add_os_label
    end
    pipeline_root --> wf_2_Label_issues
    subgraph sg_wf_4_Linux_Appimage_Comment["Linux Appimage Comment (1 jobs)"]
      direction TB
      wf_4_Linux_Appimage_Comment(["Trigger: Linux Appimage Comment"]):::atlasWorkflow
      job_4_comment_appimage["comment-appimage"]:::atlasJob
      wf_4_Linux_Appimage_Comment --> job_4_comment_appimage
    end
    pipeline_root --> wf_4_Linux_Appimage_Comment
    subgraph sg_wf_7_Linux_Flatpak_Comment["Linux Flatpak Comment (1 jobs)"]
      direction TB
      wf_7_Linux_Flatpak_Comment(["Trigger: Linux Flatpak Comment"]):::atlasWorkflow
      job_7_comment_flatpak["comment-flatpak"]:::atlasJob
      wf_7_Linux_Flatpak_Comment --> job_7_comment_flatpak
    end
    pipeline_root --> wf_7_Linux_Flatpak_Comment
    subgraph sg_wf_13_Remove_needsinfo_labels["Remove needsinfo labels (1 jobs)"]
      direction TB
      wf_13_Remove_needsinfo_labels(["Trigger: Remove needsinfo labels"]):::atlasWorkflow
      job_13_remove_labels["remove_labels"]:::atlasJob
      wf_13_Remove_needsinfo_labels --> job_13_remove_labels
    end
    pipeline_root --> wf_13_Remove_needsinfo_labels
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_16_Ask_for_feedback_on_PRs["Ask for feedback on PRs (1 jobs)"]
      direction TB
      wf_16_Ask_for_feedback_on_PRs(["Trigger: Ask for feedback on PRs"]):::atlasWorkflow
      job_16_pr_feedback["pr-feedback"]:::atlasJob
      wf_16_Ask_for_feedback_on_PRs --> job_16_pr_feedback
    end
    pipeline_root --> wf_16_Ask_for_feedback_on_PRs
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_20_Close_stale_issues["Close stale issues (1 jobs)"]
      direction TB
      wf_20_Close_stale_issues(["Trigger: Close stale issues"]):::atlasWorkflow
      job_20_stale["stale"]:::atlasJob
      wf_20_Close_stale_issues --> job_20_stale
    end
    pipeline_root --> wf_20_Close_stale_issues
  end
  wf_more["+13 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
