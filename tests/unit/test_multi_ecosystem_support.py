from pathlib import Path

from src.analyzers.classification import Ecosystem, classify_repository
from src.analyzers.code.orchestrator import orchestrate_full_analysis
from src.analyzers.dependencies.manifest_parser import build_purl, parse_repository_dependencies


def test_classify_go_rust_ruby_php_elixir_and_infra_repos():
    go_res = classify_repository(["go.mod", "cmd/server/main.go", "internal/api/routes.go"])
    assert go_res.ecosystem == Ecosystem.GO
    assert go_res.display_language == "Go"

    rust_res = classify_repository(["Cargo.toml", "src/main.rs", "Dockerfile"])
    assert rust_res.ecosystem == Ecosystem.RUST
    assert rust_res.display_language == "Rust"
    assert rust_res.signals["HasDockerfile"] is True

    ruby_res = classify_repository(
        ["Gemfile", "config/routes.rb", "app/controllers/home_controller.rb"]
    )
    assert ruby_res.ecosystem == Ecosystem.RUBY
    assert ruby_res.display_language == "Ruby"
    assert ruby_res.framework == "Ruby on Rails"

    php_res = classify_repository(["composer.json", "artisan", "app/Http/Kernel.php"])
    assert php_res.ecosystem == Ecosystem.PHP
    assert php_res.display_language == "PHP"

    elixir_res = classify_repository(["mix.exs", "lib/app_web/router.ex"])
    assert elixir_res.ecosystem == Ecosystem.ELIXIR
    assert elixir_res.display_language == "Elixir"

    infra_res = classify_repository(["charts/app/Chart.yaml", "docker-compose.yml", "main.tf"])
    assert infra_res.ecosystem == Ecosystem.INFRA_DEVOPS
    assert infra_res.display_language == "Container / Helm / IaC"


def test_parse_multi_ecosystem_manifests_and_purls(tmp_path: Path):
    (tmp_path / "go.mod").write_text(
        "module example.com/app\n\ngo 1.22\n\nrequire (\n"
        "\tgithub.com/gin-gonic/gin v1.9.1\n"
        "\tgolang.org/x/sys v0.18.0 // indirect\n)\n",
        encoding="utf-8",
    )
    (tmp_path / "Cargo.toml").write_text(
        '[package]\nname = "demo"\nversion = "0.1.0"\n\n'
        '[dependencies]\naxum = "0.7.5"\ntokio = { version = "^1.37.0" }\n',
        encoding="utf-8",
    )
    (tmp_path / "Gemfile").write_text(
        "source 'https://rubygems.org'\ngem 'rails', '~> 7.1.3'\n",
        encoding="utf-8",
    )
    (tmp_path / "composer.json").write_text(
        '{"require": {"php": "^8.2", "laravel/framework": "^11.0"}}\n',
        encoding="utf-8",
    )
    (tmp_path / "mix.exs").write_text(
        'defp deps do\n  [{:phoenix, "~> 1.7.11"}]\nend\n',
        encoding="utf-8",
    )

    deps = parse_repository_dependencies(tmp_path)
    purls = {d.purl for d in deps}

    assert build_purl("golang", "github.com/gin-gonic/gin", "1.9.1") in purls
    assert build_purl("cargo", "axum", "0.7.5") in purls
    assert build_purl("gem", "rails", "7.1.3") in purls
    assert build_purl("composer", "laravel/framework", "11.0") in purls
    assert build_purl("hex", "phoenix", "1.7.11") in purls


def test_orchestrate_full_analysis_on_go_service(tmp_path: Path):
    (tmp_path / "go.mod").write_text(
        "module example.com/svc\nrequire github.com/gin-gonic/gin v1.9.1\n",
        encoding="utf-8",
    )
    (tmp_path / "main.go").write_text(
        "package main\nfunc main() {\n\tprintln(\"hello\")\n}\n",
        encoding="utf-8",
    )
    (tmp_path / "Dockerfile").write_text("FROM golang:1.22\n", encoding="utf-8")

    result = orchestrate_full_analysis(tmp_path)
    assert result.ecosystem == "Go"
    assert result.metrics["files_analyzed"] == 1
    assert result.metrics["loc"] == 4
    assert len(result.dependencies) == 1
    assert result.scorecard is not None


def test_analyze_iac_structural_all_formats(tmp_path: Path):
    from src.analyzers.code.iac_structural import analyze_iac_structural

    # Multi-stage Dockerfile
    (tmp_path / "Dockerfile").write_text(
        "FROM python:3.12-slim AS builder\n"
        "RUN pip install build\n"
        "FROM builder AS runtime\n"
        "CMD ['python', 'app.py']\n",
        encoding="utf-8",
    )
    # Docker Compose
    (tmp_path / "docker-compose.yml").write_text(
        "services:\n"
        "  api:\n"
        "    build: .\n"
        "    depends_on:\n"
        "      - db\n"
        "  db:\n"
        "    image: postgres:16\n",
        encoding="utf-8",
    )
    # Helm chart
    chart_dir = tmp_path / "charts" / "atlas"
    chart_dir.mkdir(parents=True)
    (chart_dir / "Chart.yaml").write_text(
        "apiVersion: v2\nname: atlas-chart\nversion: 1.2.0\nappVersion: '2.0.0'\n",
        encoding="utf-8",
    )
    # Kubernetes multi-document YAML
    k8s_dir = tmp_path / "k8s"
    k8s_dir.mkdir()
    (k8s_dir / "app.yaml").write_text(
        "apiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: web-api\n"
        "---\n"
        "apiVersion: v1\nkind: Service\nmetadata:\n  name: web-svc\n",
        encoding="utf-8",
    )
    # Terraform
    tf_dir = tmp_path / "terraform"
    tf_dir.mkdir()
    (tf_dir / "main.tf").write_text(
        'module "vpc" {\n  source = "./modules/vpc"\n}\n\n'
        'data "aws_ami" "ubuntu" {\n  most_recent = true\n}\n\n'
        'resource "aws_instance" "app" {\n  ami = data.aws_ami.ubuntu.id\n'
        '  subnet_id = module.vpc.subnet_id\n}\n',
        encoding="utf-8",
    )
    # Workflow YAML should be ignored by IaC structural parser
    wf_dir = tmp_path / ".github" / "workflows"
    wf_dir.mkdir(parents=True)
    (wf_dir / "ci.yml").write_text("name: CI\non: push\njobs: {}\n", encoding="utf-8")

    # Ignored directory
    (tmp_path / ".terraform").mkdir()
    (tmp_path / ".terraform" / "cached.tf").write_text(
        'resource "null_resource" "skip" {}\n', encoding="utf-8"
    )

    comps, metrics = analyze_iac_structural(tmp_path)
    by_name = {c["name"]: c for c in comps}

    assert by_name["builder"]["type"] == "CONTAINER_IMAGE"
    assert by_name["runtime"]["type"] == "CONTAINER_IMAGE"
    assert by_name["runtime"]["dependencies"] == ["builder"]
    assert by_name["api"]["type"] == "IAC_SERVICE"
    assert by_name["api"]["dependencies"] == ["db"]
    assert by_name["atlas-chart"]["type"] == "HELM_CHART"
    assert by_name["Deployment/web-api"]["type"] == "IAC_RESOURCE"
    assert by_name["Service/web-svc"]["type"] == "IAC_RESOURCE"
    assert by_name["aws_instance.app"]["type"] == "IAC_RESOURCE"
    assert set(by_name["aws_instance.app"]["dependencies"]) == {
        "data.aws_ami.ubuntu",
        "module.vpc",
    }
    assert "null_resource.skip" not in by_name
    assert metrics["files_analyzed"] == 5
    assert metrics["component_count"] == len(comps)


def test_classify_python_cli_dart_flutter_and_agent_skills():
    # Python CLI via typer/click
    py_cli = classify_repository(
        ["pyproject.toml", "src/cli.py"],
        file_contents={"pyproject.toml": '[project]\ndependencies = ["typer>=0.12"]\n'},
    )
    assert py_cli.ecosystem == Ecosystem.PYTHON
    assert py_cli.framework == "Python CLI"

    # Dart / Flutter
    flutter_res = classify_repository(
        ["pubspec.yaml", "lib/main.dart"],
        file_contents={
            "pubspec.yaml": "name: my_app\ndependencies:\n  flutter:\n    sdk: flutter\n"
        },
    )
    assert flutter_res.display_language == "Dart/Flutter"
    assert flutter_res.framework == "Flutter"

    # Pure agent skills / MCP repo no longer falls to Unknown display_language
    skills_res = classify_repository(["skills/deploy/SKILL.md", "AGENTS.md", ".mcp.json"])
    assert skills_res.display_language == "AI Agent Skills / MCP Toolkit"
    assert "MCP Toolkit" in skills_res.all_frameworks

    # Code repo containing AGENTS.md + .mcp.json stays classified by primary language
    code_with_agents = classify_repository(
        ["package.json", "src/index.ts", "AGENTS.md", ".mcp.json"],
        file_contents={"package.json": '{"name": "web-app", "dependencies": {"express": "^4"}}'},
    )
    assert code_with_agents.ecosystem == Ecosystem.REACT_TS_JS
    assert code_with_agents.display_language == "JavaScript/TypeScript"

