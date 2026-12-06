---
title: Architecture — nextcloud/desktop
description: Arc42 and Pipeline report for nextcloud/desktop
---

# Repository Architecture Analysis: nextcloud/desktop

## Metadata
- **SHA**: `76a95f68ba501060645dbf22ac5e57cb2d632446`
- **Primary Ecosystem**: JavaScript/TypeScript

## Quality Metrics
- **ast_engine**: tree-sitter
- **avg_cognitive_complexity**: 74.59
- **avg_cyclomatic_complexity**: 19.09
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
- **loc**: 540063
- **max_cognitive_complexity**: 154
- **max_cyclomatic_complexity**: 31
- **sloc**: 538642
- **test_file_count**: 329

## 6-Dimension Repository Scorecard

- **Overall Grade**: `F` (35.90/100)
- **Technical Debt Score**: 64.10
- **Estimated Remediation Effort**: 126.77h

| Dimension | Grade | Score | Weight | Details |
| :--- | :---: | :---: | :---: | :--- |
| Code Quality | `F` | 19.00 | 0.20 | avg_cc=19.09, max_cc=31, duplication=99.96%, dead_code=1 |
| Dependency Health | `A` | 90.00 | 0.15 | dependencies=0 (no manifests parsed) |
| Maintainability | `F` | 12.00 | 0.15 | avg_cognitive=74.59, max_cognitive=154, fitness_violations=3, oversized_files=25 |
| Pipeline Health | `F` | 42.00 | 0.15 | workflows=22, operational_antipatterns=21, parallel_branches=True |
| Security | `F` | 0.00 | 0.20 | vulnerabilities=0, secrets=5, pipeline_security_findings=19 |
| Test Coverage | `C` | 70.00 | 0.15 | coverage=unavailable, ci_test_job=True, test_files_detected=True |

## Architecture Fitness & Workspace Boundaries

- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository duplication_pct (99.96) exceeds policy threshold (15.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cognitive_complexity (154.0) exceeds policy threshold (25.0).
- **[MEDIUM] `ATRUSS-ARCH-005` (COMPLEXITY_THRESHOLD)**: Repository max_cyclomatic_complexity (31.0) exceeds policy threshold (20.0).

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
  pipeline_root(["nextcloud/desktop (22 workflows)"]):::atlasRoot
  subgraph sg_grp_0_CI___Verification["CI & Verification (16 workflows · 21 jobs)"]
    direction TB
    subgraph sg_wf_2_Commits["Commits (2 jobs)"]
      direction TB
      wf_2_Commits(["Trigger: Commits"]):::atlasWorkflow
      job_2_commit_message_check["commit-message-check"]:::atlasJob
      job_2_block_unconventional_commits["block-unconventional-commits"]:::atlasJob
      wf_2_Commits --> job_2_commit_message_check
      wf_2_Commits --> job_2_block_unconventional_commits
    end
    pipeline_root --> wf_2_Commits
    subgraph sg_wf_11_macOS["macOS (2 jobs)"]
      direction TB
      wf_11_macOS(["Trigger: macOS"]):::atlasWorkflow
      job_11_setup_craft["setup_craft"]:::atlasJob
      job_11_build["build"]:::atlasJob
      wf_11_macOS --> job_11_setup_craft
      job_11_setup_craft --> job_11_build
    end
    pipeline_root --> wf_11_macOS
    subgraph sg_wf_14_Nextcloud_File_Provider_Kit["Nextcloud File Provider Kit (2 jobs)"]
      direction TB
      wf_14_Nextcloud_File_Provider_Kit(["Trigger: Nextcloud File Provider Kit"]):::atlasWorkflow
      job_14_Lint["Lint"]:::atlasJob
      job_14_Tests["Tests"]:::atlasJob
      wf_14_Nextcloud_File_Provider_Kit --> job_14_Lint
      wf_14_Nextcloud_File_Provider_Kit --> job_14_Tests
    end
    pipeline_root --> wf_14_Nextcloud_File_Provider_Kit
    subgraph sg_wf_20_Translations["Translations (2 jobs)"]
      direction TB
      wf_20_Translations(["Trigger: Translations"]):::atlasWorkflow
      job_20_check_german["check-german"]:::atlasJob
      job_20_check_ellipsis["check-ellipsis"]:::atlasJob
      wf_20_Translations --> job_20_check_german
      wf_20_Translations --> job_20_check_ellipsis
    end
    pipeline_root --> wf_20_Translations
  end
  subgraph sg_grp_1_Automation___Other["Automation & Other (4 workflows · 4 jobs)"]
    direction TB
    subgraph sg_wf_0_Auto_label_bug_reports["Auto-label bug reports (1 jobs)"]
      direction TB
      wf_0_Auto_label_bug_reports(["Trigger: Auto-label bug reports"]):::atlasWorkflow
      job_0_add_os_label["add-os-label"]:::atlasJob
      wf_0_Auto_label_bug_reports --> job_0_add_os_label
    end
    pipeline_root --> wf_0_Auto_label_bug_reports
    subgraph sg_wf_3_Linux_Appimage_Comment["Linux Appimage Comment (1 jobs)"]
      direction TB
      wf_3_Linux_Appimage_Comment(["Trigger: Linux Appimage Comment"]):::atlasWorkflow
      job_3_comment_appimage["comment-appimage"]:::atlasJob
      wf_3_Linux_Appimage_Comment --> job_3_comment_appimage
    end
    pipeline_root --> wf_3_Linux_Appimage_Comment
    subgraph sg_wf_6_Linux_Flatpak_Comment["Linux Flatpak Comment (1 jobs)"]
      direction TB
      wf_6_Linux_Flatpak_Comment(["Trigger: Linux Flatpak Comment"]):::atlasWorkflow
      job_6_comment_flatpak["comment-flatpak"]:::atlasJob
      wf_6_Linux_Flatpak_Comment --> job_6_comment_flatpak
    end
    pipeline_root --> wf_6_Linux_Flatpak_Comment
    subgraph sg_wf_12_Remove_needsinfo_labels["Remove needsinfo labels (1 jobs)"]
      direction TB
      wf_12_Remove_needsinfo_labels(["Trigger: Remove needsinfo labels"]):::atlasWorkflow
      job_12_remove_labels["remove_labels"]:::atlasJob
      wf_12_Remove_needsinfo_labels --> job_12_remove_labels
    end
    pipeline_root --> wf_12_Remove_needsinfo_labels
  end
  subgraph sg_grp_2_Scheduled___Manual["Scheduled & Manual (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_15_Ask_for_feedback_on_PRs["Ask for feedback on PRs (1 jobs)"]
      direction TB
      wf_15_Ask_for_feedback_on_PRs(["Trigger: Ask for feedback on PRs"]):::atlasWorkflow
      job_15_pr_feedback["pr-feedback"]:::atlasJob
      wf_15_Ask_for_feedback_on_PRs --> job_15_pr_feedback
    end
    pipeline_root --> wf_15_Ask_for_feedback_on_PRs
  end
  subgraph sg_grp_3_Security___Governance["Security & Governance (1 workflows · 1 jobs)"]
    direction TB
    subgraph sg_wf_19_Close_stale_issues["Close stale issues (1 jobs)"]
      direction TB
      wf_19_Close_stale_issues(["Trigger: Close stale issues"]):::atlasWorkflow
      job_19_stale["stale"]:::atlasJob
      wf_19_Close_stale_issues --> job_19_stale
    end
    pipeline_root --> wf_19_Close_stale_issues
  end
  wf_more["+12 more workflows"]:::atlasMore
  pipeline_root --> wf_more
```
