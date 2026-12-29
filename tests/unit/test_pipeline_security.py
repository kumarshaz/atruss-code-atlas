import hashlib
import json
from pathlib import Path

import networkx as nx
import pytest

from src.analyzers.pipeline.dag_builder import (
    build_cross_workflow_dag,
    build_workflow_dag,
    build_workflow_graph_payload,
    compute_blast_radius,
)
from src.analyzers.pipeline.heuristics import (
    analyze_composite_actions,
    analyze_workflow_anti_patterns,
    load_pipeline_rules,
)
from src.analyzers.pipeline.parser import (
    discover_local_workflows,
    extract_cross_workflow_references,
    extract_workflow_line_map,
    parse_workflow_yaml,
)
from src.analyzers.traceability import extract_code_to_cloud_traceability

PINNED_SHA = "a81bbbf8298c0fa03ea29cdc473d45769f953675"


def _analyze_raw(
    raw_yaml: str,
    file_source: str | None = ".github/workflows/security.yml",
    policy_path: Path | None = None,
) -> list[dict]:
    parsed = parse_workflow_yaml(raw_yaml)
    dag = build_workflow_dag(parsed)
    return analyze_workflow_anti_patterns(
        parsed,
        dag,
        file_source=file_source,
        raw_yaml=raw_yaml,
        policy_path=policy_path,
    )


def test_pipeline_rules_manifest_contains_all_18_rules():
    policy = load_pipeline_rules()
    assert policy["trusted_action_owners"] == ["actions"]
    rules = policy["rules"]
    assert len(rules) == 18
    rule_ids = [r["rule_id"] for r in rules]
    assert rule_ids == [f"ATRUSS-PIPE-{i:03d}" for i in range(1, 19)]
    for rule in rules:
        assert rule["enabled"] is True
        assert rule["default_severity"] in {"CRITICAL", "HIGH", "MEDIUM", "LOW"}
        assert rule["description"].strip()
        assert rule["remediation"].strip()


def test_pipe_008_unpinned_action_detection_and_skips():
    pinned_digest = "a" * 64
    raw_yaml = f"""
name: Action Pinning Check
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - uses: ./.github/actions/local-helper
      - uses: $/.github/actions/dollar-local-helper
      - uses: docker://alpine:3.20
      - uses: docker://alpine@sha256:{pinned_digest}
      - uses: third-party/pinned-action@{PINNED_SHA}
      - uses: third-party/floating-tag@v2
      - uses: github/codeql-action/init@v3
"""
    findings = _analyze_raw(raw_yaml)
    unpinned = [f for f in findings if f["type"] == "UNPINNED_ACTION"]
    assert len(unpinned) == 3
    assert all(f["rule_id"] == "ATRUSS-PIPE-008" for f in unpinned)
    assert all(f["severity"] == "HIGH" for f in unpinned)
    assert "docker://alpine:3.20" in unpinned[0]["message"]
    assert "third-party/floating-tag@v2" in unpinned[1]["message"]
    assert "github/codeql-action/init@v3" in unpinned[2]["message"]
    assert unpinned[0]["start_line"] < unpinned[1]["start_line"] < unpinned[2]["start_line"]


def test_pipe_008_custom_policy_trusted_owner_and_disable(tmp_path: Path):
    raw_yaml = """
name: Custom Policy Test
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: my-trusted-org/internal-step@v1
"""
    custom_policy = tmp_path / "custom-rules.yaml"
    custom_policy.write_text(
        """
version: "1.0"
trusted_action_owners:
  - "actions"
  - "my-trusted-org"
rules:
  - rule_id: "ATRUSS-PIPE-008"
    type: "UNPINNED_ACTION"
    default_severity: "HIGH"
    enabled: true
    remediation: "Pin third-party actions."
""",
        encoding="utf-8",
    )
    assert _analyze_raw(raw_yaml, policy_path=custom_policy) == []

    disabled_policy = tmp_path / "disabled-rules.yaml"
    disabled_policy.write_text(
        """
version: "1.0"
rules:
  - rule_id: "ATRUSS-PIPE-008"
    type: "UNPINNED_ACTION"
    default_severity: "HIGH"
    enabled: false
    remediation: "Disabled."
""",
        encoding="utf-8",
    )
    findings = _analyze_raw(raw_yaml, policy_path=disabled_policy)
    assert all(f["type"] != "UNPINNED_ACTION" for f in findings)


@pytest.mark.parametrize(
    "run_snippet",
    [
        'echo "Issue: ${{ github.event.issue.title }}"',
        'echo "PR: ${{ github.event.pull_request.body }}"',
        'echo "Comment: ${{ github.event.comment.body }}"',
        'echo "Review: ${{ github.event.review.body }}"',
        'echo "Discussion: ${{ github.event.discussion.title }}"',
        'echo "Commit: ${{ github.event.commits[0].message }}"',
        'echo "HeadCommit: ${{ github.event.head_commit.message }}"',
        'echo "WfRun: ${{ github.event.workflow_run.head_branch }}"',
        'echo "Input: ${{ inputs.target_branch }}"',
        'echo "Head: ${{ github.head_ref }}"',
        'echo "VAR=$(curl -s https://example.com)" >> $GITHUB_ENV',
        'echo "${{ inputs.custom_path }}" >> "$GITHUB_PATH"',
    ],
)
def test_pipe_009_template_injection_contexts_and_env_writes(run_snippet: str):
    raw_yaml = f"""
name: Injection Test
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  lint:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: |
          {run_snippet}
"""
    findings = _analyze_raw(raw_yaml)
    inj = [f for f in findings if f["type"] == "TEMPLATE_INJECTION"]
    assert len(inj) == 1
    assert inj[0]["rule_id"] == "ATRUSS-PIPE-009"
    assert inj[0]["severity"] == "CRITICAL"


def test_pipe_009_allows_safe_env_indirection_and_static_github_env():
    raw_yaml = """
name: Safe Context Handling
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  safe:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Safe indirection
        env:
          PR_TITLE: ${{ github.event.pull_request.title }}
        run: |
          echo "PR Title: $PR_TITLE"
          echo "NODE_ENV=production" >> "$GITHUB_ENV"
          echo "$HOME/.cargo/bin" >> $GITHUB_PATH
          echo "VERSION=$TAG" >> $GITHUB_ENV
"""
    findings = _analyze_raw(raw_yaml)
    assert findings == []


def test_pipe_010_pwn_request_risk():
    risky_yaml = """
name: Pwn Request
on:
  pull_request_target:
    types: [opened, synchronize]
permissions:
  contents: read
jobs:
  pr_check:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
        with:
          ref: ${{ github.event.pull_request.head.sha }}
          persist-credentials: false
"""
    findings = _analyze_raw(risky_yaml)
    pwn = [f for f in findings if f["type"] == "PWN_REQUEST_RISK"]
    assert len(pwn) == 1
    assert pwn[0]["rule_id"] == "ATRUSS-PIPE-010"
    assert pwn[0]["severity"] == "CRITICAL"

    safe_yaml = """
name: Safe PR Target
on:
  pull_request_target:
    types: [opened]
permissions:
  contents: read
jobs:
  label:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
"""
    assert _analyze_raw(safe_yaml) == []


def test_pipe_011_excessive_permissions():
    omitted_yaml = """
name: Omitted Perms
on:
  pull_request:
    branches: [main]
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo ok
"""
    findings_omitted = _analyze_raw(omitted_yaml)
    assert any(
        f["rule_id"] == "ATRUSS-PIPE-011"
        and f["type"] == "EXCESSIVE_PERMISSIONS"
        and f["severity"] == "HIGH"
        for f in findings_omitted
    )

    write_all_yaml = """
name: Write All Perms
on:
  pull_request:
    branches: [main]
permissions: write-all
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo ok
"""
    findings_write_all = _analyze_raw(write_all_yaml)
    assert any(f["type"] == "EXCESSIVE_PERMISSIONS" for f in findings_write_all)

    read_all_yaml = """
name: Read All Perms
on:
  pull_request:
    branches: [main]
permissions: read-all
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo ok
"""
    assert _analyze_raw(read_all_yaml) == []


def test_pipe_012_no_timeout():
    no_timeout_yaml = """
name: Missing Timeout
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  hang:
    runs-on: ubuntu-latest
    steps:
      - run: echo waiting
"""
    findings = _analyze_raw(no_timeout_yaml)
    assert len(findings) == 1
    assert findings[0]["rule_id"] == "ATRUSS-PIPE-012"
    assert findings[0]["type"] == "NO_TIMEOUT"
    assert findings[0]["severity"] == "LOW"

    reusable_caller_yaml = """
name: Reusable Caller Does Not Trigger NO_TIMEOUT
on:
  workflow_dispatch:
permissions:
  contents: read
jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/upload-artifact@v4
  deploy:
    needs: build
    uses: ./.github/workflows/deploy-pages.yml
"""
    caller_types = [f["type"] for f in _analyze_raw(reusable_caller_yaml)]
    assert "NO_TIMEOUT" not in caller_types


def test_pipe_013_artifact_credential_persistence():
    unsafe_yaml = """
name: Credential Persistence
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - run: echo build > dist.txt
      - uses: actions/upload-artifact@v4
        with:
          name: dist
          path: dist.txt
"""
    findings = _analyze_raw(unsafe_yaml)
    assert len(findings) == 1
    assert findings[0]["rule_id"] == "ATRUSS-PIPE-013"
    assert findings[0]["type"] == "ARTIFACT_CREDENTIAL_PERSISTENCE"
    assert findings[0]["severity"] == "MEDIUM"


def test_pipe_014_static_cloud_credentials_and_clean_oidc_immunity():
    missing_oidc_yaml = f"""
name: Cloud Without OIDC
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  cloud_test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: aws-actions/configure-aws-credentials@{PINNED_SHA}
        with:
          aws-region: us-east-1
      - uses: azure/login@{PINNED_SHA}
      - uses: google-github-actions/auth@{PINNED_SHA}
"""
    findings = _analyze_raw(missing_oidc_yaml)
    cloud_findings = [f for f in findings if f["type"] == "STATIC_CLOUD_CREDENTIALS"]
    assert len(cloud_findings) == 3
    assert all(f["rule_id"] == "ATRUSS-PIPE-014" for f in cloud_findings)
    assert all(f["severity"] == "HIGH" for f in cloud_findings)

    static_key_with_oidc_yaml = f"""
name: Static Secret Keys
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
  id-token: write
jobs:
  cloud_test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: aws-actions/configure-aws-credentials@{PINNED_SHA}
        with:
          aws-access-key-id: ${{{{ secrets.AWS_ACCESS_KEY_ID }}}}
          aws-secret-access-key: ${{{{ secrets.AWS_SECRET_ACCESS_KEY }}}}
          aws-region: us-east-1
"""
    static_findings = _analyze_raw(static_key_with_oidc_yaml)
    assert any(f["type"] == "STATIC_CLOUD_CREDENTIALS" for f in static_findings)

    clean_oidc_yaml = f"""
name: Clean SHA-Pinned OIDC Pipeline
on:
  push:
    branches: [main]
permissions:
  contents: read
  id-token: write
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - uses: actions/setup-python@v5
        with:
          cache: pip
      - run: pytest
      - uses: actions/upload-artifact@v4
  deploy:
    needs: test
    runs-on: ubuntu-latest
    timeout-minutes: 15
    environment: production
    steps:
      - uses: actions/download-artifact@v4
      - uses: aws-actions/configure-aws-credentials@{PINNED_SHA}
        with:
          role-to-assume: ${{{{ secrets.AWS_ROLE_ARN }}}}
          aws-region: us-east-1
      - uses: third-party/oidc-deploy@{PINNED_SHA}
"""
    assert _analyze_raw(clean_oidc_yaml) == []


def test_finding_metadata_line_mapping_and_json_serializability():
    raw_yaml = """name: Metadata Check
on: push
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: third-party/unpinned@main
      - run: echo "${{ github.event.issue.title }}"
"""
    line_map = extract_workflow_line_map(raw_yaml)
    assert line_map["top:on"] == 2
    assert line_map["job:build"] == 4
    assert line_map["job:build:step:1:uses"] == 8
    assert line_map["job:build:step:2:run"] == 9

    parsed = parse_workflow_yaml(raw_yaml)
    dag = build_workflow_dag(parsed)
    findings = analyze_workflow_anti_patterns(parsed, dag, raw_yaml=raw_yaml)
    assert findings
    for item in findings:
        assert item["rule_id"].startswith("ATRUSS-PIPE-")
        assert item["entity_type"] == "PIPELINE"
        assert item["file_source"] == ".github/workflows/workflow.yml"
        assert isinstance(item["start_line"], int) and item["start_line"] >= 1
        assert isinstance(item["end_line"], int) and item["end_line"] >= item["start_line"]
        assert isinstance(item["remediation"], str) and item["remediation"]

    unpinned = next(f for f in findings if f["type"] == "UNPINNED_ACTION")
    assert unpinned["start_line"] == 8
    injection = next(f for f in findings if f["type"] == "TEMPLATE_INJECTION")
    assert injection["start_line"] == 9

    # Malformed YAML line-map fallback should not raise
    broken_map = extract_workflow_line_map("jobs:\n  build:\n    bad: [unclosed\n")
    assert broken_map["job:build"] == 2

    # Clean JSON serialization
    serialized = json.dumps(findings)
    assert json.loads(serialized) == findings


def test_extract_cross_workflow_references_and_cross_workflow_dag():
    ci_yaml = """
name: CI
on:
  push:
    branches: [main]
jobs:
  call-build:
    uses: ./.github/workflows/reusable-build.yml
  call-scan:
    uses: acme-org/shared-sec/.github/workflows/codeql.yml@v2
"""
    reusable_yaml = """
name: Reusable Build
on:
  workflow_call:
jobs:
  compile:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo compile
"""
    deploy_yaml = """
name: Deploy
on:
  workflow_run:
    workflows: ["CI"]
    types: [completed]
jobs:
  ship:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo ship
"""
    ci_parsed = parse_workflow_yaml(ci_yaml)
    reusable_parsed = parse_workflow_yaml(reusable_yaml)
    deploy_parsed = parse_workflow_yaml(deploy_yaml)

    ci_refs = extract_cross_workflow_references(".github/workflows/ci.yml", ci_parsed)
    assert ci_refs == [
        {
            "source_workflow": ".github/workflows/ci.yml",
            "source_job": "call-build",
            "target_workflow": ".github/workflows/reusable-build.yml",
            "edge_type": "workflow_call",
        },
        {
            "source_workflow": ".github/workflows/ci.yml",
            "source_job": "call-scan",
            "target_workflow": "acme-org/shared-sec/.github/workflows/codeql.yml",
            "edge_type": "workflow_call",
        },
    ]

    deploy_refs = extract_cross_workflow_references(".github/workflows/deploy.yml", deploy_parsed)
    assert deploy_refs == [
        {
            "source_workflow": "CI",
            "source_job": "",
            "target_workflow": ".github/workflows/deploy.yml",
            "edge_type": "workflow_run",
        }
    ]

    ci_payload, _ = build_workflow_graph_payload(".github/workflows/ci.yml", ci_parsed)
    reusable_payload, _ = build_workflow_graph_payload(
        ".github/workflows/reusable-build.yml", reusable_parsed
    )
    deploy_payload, _ = build_workflow_graph_payload(".github/workflows/deploy.yml", deploy_parsed)

    assert "cross_workflow_edges" in ci_payload
    assert "blast_radius" in ci_payload

    cross_dag, edges = build_cross_workflow_dag([deploy_payload, ci_payload, reusable_payload])
    assert (".github/workflows/ci.yml", ".github/workflows/reusable-build.yml") in cross_dag.edges
    assert (".github/workflows/ci.yml", ".github/workflows/deploy.yml") in cross_dag.edges
    assert (
        ".github/workflows/ci.yml",
        "acme-org/shared-sec/.github/workflows/codeql.yml",
    ) in cross_dag.edges
    assert len(edges) == 3


def test_compute_blast_radius_pure_python_and_determinism():
    empty_res = compute_blast_radius(nx.DiGraph(), target_node="missing")
    assert empty_res["pagerank"] == {}
    assert empty_res["betweenness_centrality"] == {}
    assert empty_res["blast_radius_count"] == 0
    assert empty_res["blast_radius_pct"] == 0.0

    G = nx.DiGraph()
    G.add_edges_from(
        [
            ("build", "test"),
            ("build", "lint"),
            ("test", "package"),
            ("lint", "package"),
            ("package", "deploy"),
        ]
    )

    full = compute_blast_radius(G)
    assert set(full["pagerank"].keys()) == {"build", "test", "lint", "package", "deploy"}
    assert abs(sum(full["pagerank"].values()) - 1.0) < 1e-4
    assert full["betweenness_centrality"]["package"] > 0.0
    assert full["max_blast_radius"] == 4
    assert full["downstream_impact"]["build"] == ["deploy", "lint", "package", "test"]

    targeted = compute_blast_radius(G, target_node="build")
    assert targeted["target_node"] == "build"
    assert targeted["downstream_nodes"] == ["deploy", "lint", "package", "test"]
    assert targeted["upstream_nodes"] == []
    assert targeted["blast_radius_count"] == 4
    assert targeted["blast_radius_pct"] == 100.0

    missing = compute_blast_radius(G, target_node="nonexistent")
    assert missing["downstream_nodes"] == []
    assert missing["blast_radius_count"] == 0

    # Deterministic SHA-256 across repeated runs
    digest_a = hashlib.sha256(json.dumps(full, sort_keys=True).encode("utf-8")).hexdigest()
    digest_b = hashlib.sha256(
        json.dumps(compute_blast_radius(G), sort_keys=True).encode("utf-8")
    ).hexdigest()
    assert digest_a == digest_b

    # Cyclic graph resilience in pure-Python PageRank + betweenness
    cyclic = nx.DiGraph()
    cyclic.add_edges_from([("a", "b"), ("b", "c"), ("c", "a")])
    cyclic_res = compute_blast_radius(cyclic, target_node="a")
    assert cyclic_res["downstream_nodes"] == ["b", "c"]
    assert abs(sum(cyclic_res["pagerank"].values()) - 1.0) < 1e-4


def test_permissions_dict_and_multi_cloud_oidc_and_finding_determinism():
    dict_write_yaml = f"""
name: Dict Permissions And Multi-Cloud OIDC
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
  id-token: write
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - run: pytest
      - uses: actions/upload-artifact@v4
  deploy_multi:
    needs: test
    permissions:
      contents: write
      id-token: write
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/download-artifact@v4
      - uses: azure/login@{PINNED_SHA}
        with:
          client-id: ${{{{ secrets.AZURE_CLIENT_ID }}}}
          tenant-id: ${{{{ secrets.AZURE_TENANT_ID }}}}
          subscription-id: ${{{{ secrets.AZURE_SUBSCRIPTION_ID }}}}
      - uses: google-github-actions/auth@{PINNED_SHA}
        with:
          workload_identity_provider: projects/123/locations/global/workloadIdentityPools/gh
          service_account: deploy@proj.iam.gserviceaccount.com
"""
    assert _analyze_raw(dict_write_yaml) == []

    job_write_all_and_static_cloud = f"""
name: Job Write-All And Static Multi-Cloud
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
  id-token: write
jobs:
  risky_cloud:
    permissions: write-all
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: azure/login@{PINNED_SHA}
        with:
          creds: ${{{{ secrets.AZURE_CREDENTIALS }}}}
      - uses: google-github-actions/auth@{PINNED_SHA}
        with:
          credentials_json: ${{{{ secrets.GCP_SA_KEY }}}}
"""
    findings_a = _analyze_raw(job_write_all_and_static_cloud)
    findings_b = _analyze_raw(job_write_all_and_static_cloud)
    types = [f["type"] for f in findings_a]
    assert types.count("EXCESSIVE_PERMISSIONS") == 1
    assert types.count("STATIC_CLOUD_CREDENTIALS") == 2

    hash_a = hashlib.sha256(json.dumps(findings_a, sort_keys=True).encode("utf-8")).hexdigest()
    hash_b = hashlib.sha256(json.dumps(findings_b, sort_keys=True).encode("utf-8")).hexdigest()
    assert hash_a == hash_b


def test_pipe_004_line_by_line_run_scan_ignores_only_expr_and_placeholder_lines():
    fake_ghp = "ghp_" + "1234567890abcdefghijklmnop"
    raw_yaml = f"""
name: Line-By-Line Secret Scan
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: |
          echo "Commit: ${{{{ github.sha }}}}"
          echo "token={fake_ghp}"
      - run: |
          echo "api_key=placeholder_secret_value"
          echo "Commit: ${{{{ github.sha }}}}"
"""
    findings = _analyze_raw(raw_yaml)
    secrets = [f for f in findings if f["type"] == "HARDCODED_SECRET"]
    assert len(secrets) == 1
    assert secrets[0]["rule_id"] == "ATRUSS-PIPE-004"


def test_pipe_008_job_level_reusable_uses_and_same_org_low_severity():
    raw_yaml = """
name: Reusable And Same-Org Check
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  call-external:
    uses: other-org/shared/.github/workflows/ci.yml@v2
  call-same-org:
    uses: my-org/shared/.github/workflows/lint.yml@main
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: my-org/custom-action@v1
"""
    parsed = parse_workflow_yaml(raw_yaml)
    dag = build_workflow_dag(parsed)
    findings = analyze_workflow_anti_patterns(parsed, dag, raw_yaml=raw_yaml, repo_owner="my-org")
    unpinned = [f for f in findings if f["type"] == "UNPINNED_ACTION"]
    assert len(unpinned) == 3
    by_msg = {f["message"]: f for f in unpinned}
    ext_finding = next(v for k, v in by_msg.items() if "other-org/shared" in k)
    org_wf_finding = next(v for k, v in by_msg.items() if "my-org/shared" in k)
    org_step_finding = next(v for k, v in by_msg.items() if "my-org/custom-action" in k)
    assert ext_finding["severity"] == "HIGH"
    assert org_wf_finding["severity"] == "LOW"
    assert org_step_finding["severity"] == "LOW"


def test_pipe_009_github_script_with_script_interpolation():
    raw_yaml = f"""
name: GitHub Script Injection
on:
  issues:
    types: [opened]
permissions:
  contents: read
jobs:
  comment:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/github-script@{PINNED_SHA}
        with:
          script: |
            const title = "${{{{ github.event.issue.title }}}}";
            console.log(title);
      - uses: actions/github-script@{PINNED_SHA}
        env:
          ISSUE_TITLE: ${{{{ github.event.issue.title }}}}
        with:
          script: |
            console.log(process.env.ISSUE_TITLE);
"""
    findings = _analyze_raw(raw_yaml)
    inj = [f for f in findings if f["type"] == "TEMPLATE_INJECTION"]
    assert len(inj) == 1
    assert inj[0]["rule_id"] == "ATRUSS-PIPE-009"
    assert "github-script" in inj[0]["message"]


def test_pipe_011_top_level_write_scopes_multi_job_vs_single_job():
    multi_job_contents_write = """
name: Broad Top-Level Contents Write
on:
  pull_request:
    branches: [main]
permissions:
  contents: write
jobs:
  lint:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo lint
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo test
"""
    findings_multi = _analyze_raw(multi_job_contents_write)
    assert any(f["rule_id"] == "ATRUSS-PIPE-011" for f in findings_multi)

    two_writes_single_job = """
name: Multiple Top-Level Write Scopes
on:
  pull_request:
    branches: [main]
permissions:
  contents: write
  pull-requests: write
jobs:
  only_job:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo ok
"""
    findings_two = _analyze_raw(two_writes_single_job)
    assert any(f["rule_id"] == "ATRUSS-PIPE-011" for f in findings_two)

    single_job_oidc = """
name: Single Job OIDC
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
  id-token: write
jobs:
  only_job:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - run: echo ok
"""
    assert _analyze_raw(single_job_oidc) == []


def test_pipe_015_workflow_run_artifact_trust():
    risky_yaml = """
name: Unsafe Workflow Run
on:
  workflow_run:
    workflows: ["CI"]
    types: [completed]
permissions:
  contents: read
  pull-requests: write
jobs:
  consume:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/download-artifact@v4
      - run: ./scripts/process-artifact.sh
"""
    findings = _analyze_raw(risky_yaml)
    hits = [f for f in findings if f["type"] == "WORKFLOW_RUN_ARTIFACT_TRUST"]
    assert len(hits) == 1
    assert hits[0]["rule_id"] == "ATRUSS-PIPE-015"
    assert hits[0]["severity"] == "CRITICAL"

    readonly_no_exec = """
name: Safe Workflow Run Read-Only
on:
  workflow_run:
    workflows: ["CI"]
    types: [completed]
permissions:
  contents: read
jobs:
  inspect:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/download-artifact@v4
"""
    assert _analyze_raw(readonly_no_exec) == []


def test_pipe_016_secrets_inherit_external_reusable_workflow():
    risky_yaml = f"""
name: Inherit External Secrets
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  ext_call:
    uses: external-org/reusable/.github/workflows/build.yml@{PINNED_SHA}
    secrets: inherit
  local_call:
    uses: ./.github/workflows/local-build.yml
    secrets: inherit
"""
    findings = _analyze_raw(risky_yaml)
    hits = [f for f in findings if f["type"] == "SECRETS_INHERIT_EXPOSURE"]
    assert len(hits) == 1
    assert hits[0]["rule_id"] == "ATRUSS-PIPE-016"
    assert hits[0]["severity"] == "HIGH"
    assert "external-org/reusable" in hits[0]["message"]


def test_pipe_017_self_hosted_untrusted_trigger():
    risky_yaml = """
name: Self-Hosted On PR
on:
  pull_request:
    branches: [main]
  issue_comment:
    types: [created]
permissions:
  contents: read
jobs:
  labeled_runner:
    runs-on: [self-hosted, linux, x64, ci]
    timeout-minutes: 10
    steps:
      - run: echo hello
"""
    findings = _analyze_raw(risky_yaml)
    hits = [f for f in findings if f["type"] == "SELF_HOSTED_UNTRUSTED_TRIGGER"]
    assert len(hits) == 1
    assert hits[0]["rule_id"] == "ATRUSS-PIPE-017"
    assert hits[0]["severity"] == "CRITICAL"

    trusted_push_yaml = """
name: Self-Hosted On Push Only
on:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  labeled_runner:
    runs-on: [self-hosted, linux, x64, prod]
    timeout-minutes: 10
    steps:
      - run: echo deploy
"""
    trusted_types = [f["type"] for f in _analyze_raw(trusted_push_yaml)]
    assert "SELF_HOSTED_UNTRUSTED_TRIGGER" not in trusted_types


def test_pipe_018_analyze_composite_actions(tmp_path: Path):
    risky_action = tmp_path / ".github" / "actions" / "helper"
    risky_action.mkdir(parents=True)
    (risky_action / "action.yml").write_text(
        f"""
name: Helper
runs:
  using: composite
  steps:
    - uses: third-party/tool@v2
    - uses: third-party/pinned@{PINNED_SHA}
    - shell: bash
      run: echo "${{{{ inputs.user_value }}}}"
""",
        encoding="utf-8",
    )

    clean_js = tmp_path / ".github" / "actions" / "js-action"
    clean_js.mkdir(parents=True)
    (clean_js / "action.yaml").write_text(
        """
name: JS Action
runs:
  using: node20
  main: dist/index.js
""",
        encoding="utf-8",
    )

    findings = analyze_composite_actions(tmp_path)
    assert len(findings) == 2
    assert all(f["rule_id"] == "ATRUSS-PIPE-018" for f in findings)
    assert all(f["type"] == "COMPOSITE_ACTION_UNPINNED_OR_INJECTION" for f in findings)
    assert all(f["file_source"] == ".github/actions/helper/action.yml" for f in findings)
    assert any("third-party/tool@v2" in f["message"] for f in findings)
    assert any("untrusted inputs/event context" in f["message"] for f in findings)


def test_multi_ci_discovery_and_normalization_gitlab_and_azure(tmp_path: Path):
    gitlab_content = """
stages:
  - build
  - test
  - deploy

workflow:
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
    - if: '$CI_COMMIT_BRANCH == "main"'

compile:
  stage: build
  script:
    - echo build

unit_test:
  stage: test
  needs:
    - job: compile
  script:
    - pytest

ship_prod:
  stage: deploy
  environment: production
  script:
    - echo deploy
  only:
    - tags
"""
    azure_content = """
trigger:
  branches:
    include: [main]
pr:
  branches:
    include: [main]
pool:
  vmImage: ubuntu-latest
stages:
  - stage: Build
    jobs:
      - job: Compile
        steps:
          - script: dotnet build
  - stage: Deploy
    dependsOn: Build
    jobs:
      - deployment: ProdDeploy
        environment: production
        steps:
          - task: AzureWebApp@1
            inputs:
              appName: demo
"""
    (tmp_path / ".gitlab-ci.yml").write_text(gitlab_content, encoding="utf-8")
    (tmp_path / "azure-pipelines.yml").write_text(azure_content, encoding="utf-8")

    discovered = discover_local_workflows(tmp_path)
    paths = [p for p, _ in discovered]
    assert ".gitlab-ci.yml" in paths
    assert "azure-pipelines.yml" in paths

    by_path = dict(discovered)
    gl_parsed = parse_workflow_yaml(by_path[".gitlab-ci.yml"], file_path=".gitlab-ci.yml")
    gl_payload, gl_dag = build_workflow_graph_payload(".gitlab-ci.yml", gl_parsed)
    assert gl_payload["provider"] == "gitlab"
    assert set(gl_payload["triggers"]) == {"pull_request", "push", "tag"}
    assert set(gl_dag.edges) == {("compile", "unit_test"), ("unit_test", "ship_prod")}

    az_parsed = parse_workflow_yaml(by_path["azure-pipelines.yml"], file_path="azure-pipelines.yml")
    az_payload, az_dag = build_workflow_graph_payload("azure-pipelines.yml", az_parsed)
    assert az_payload["provider"] == "azure-pipelines"
    assert set(az_payload["triggers"]) == {"pull_request", "push"}
    assert ("Compile", "ProdDeploy") in set(az_dag.edges)


def test_traceability_populates_repo_scoped_target(tmp_path: Path):
    repo_dir = tmp_path / "orders-service"
    repo_dir.mkdir()
    (repo_dir / "pyproject.toml").write_text('[project]\nname = "orders"\n', encoding="utf-8")
    (repo_dir / "Dockerfile").write_text("FROM python:3.12-slim\n", encoding="utf-8")

    edges_default = extract_code_to_cloud_traceability(repo_dir)
    assert edges_default
    assert all(e.repo_scoped_target.startswith("orders-service:") for e in edges_default)
    assert any(
        e.target == "Dockerfile" and e.repo_scoped_target == "orders-service:Dockerfile"
        for e in edges_default
    )

    edges_labeled = extract_code_to_cloud_traceability(repo_dir, repo_label="acme/orders-service")
    assert all(e.repo_scoped_target.startswith("acme/orders-service:") for e in edges_labeled)
    assert any(
        e.target == "Dockerfile" and e.repo_scoped_target == "acme/orders-service:Dockerfile"
        for e in edges_labeled
    )

