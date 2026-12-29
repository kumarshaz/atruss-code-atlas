import re
from pathlib import Path
from typing import Any

import yaml

_GITLAB_RESERVED_KEYS = frozenset({
    "stages",
    "variables",
    "default",
    "include",
    "workflow",
    "image",
    "services",
    "before_script",
    "after_script",
    "cache",
    "spec",
})


def _as_str_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value] if value.strip() else []
    if isinstance(value, list):
        return [str(item) for item in value if item is not None and str(item).strip()]
    return []


def _extract_gitlab_triggers(data: dict[str, Any]) -> list[str]:
    triggers: set[str] = set()

    def _scan_rules(rules: Any) -> None:
        if not isinstance(rules, list):
            return
        for rule in rules:
            if not isinstance(rule, dict):
                continue
            if_expr = str(rule.get("if", "")).lower()
            if not if_expr:
                continue
            if "merge_request" in if_expr:
                triggers.add("pull_request")
            if (
                "ci_commit_branch" in if_expr
                or "ci_commit_ref_name" in if_expr
                or "ci_pipeline_source == \"push\"" in if_expr
                or "ci_pipeline_source == 'push'" in if_expr
            ):
                triggers.add("push")
            if "ci_commit_tag" in if_expr:
                triggers.add("tag")
            if "schedule" in if_expr:
                triggers.add("schedule")
            if "web" in if_expr or "trigger" in if_expr:
                triggers.add("workflow_dispatch")

    def _scan_only(only_cfg: Any) -> None:
        refs: list[str] = []
        if isinstance(only_cfg, list):
            refs = [str(item).lower() for item in only_cfg]
        elif isinstance(only_cfg, dict):
            refs = [str(item).lower() for item in _as_str_list(only_cfg.get("refs"))]
        for ref in refs:
            if ref == "merge_requests":
                triggers.add("pull_request")
            elif ref in {"branches", "main", "master", "pushes"}:
                triggers.add("push")
            elif ref == "tags":
                triggers.add("tag")
            elif ref == "schedules":
                triggers.add("schedule")
            elif ref in {"web", "triggers", "api"}:
                triggers.add("workflow_dispatch")

    wf_cfg = data.get("workflow")
    if isinstance(wf_cfg, dict):
        _scan_rules(wf_cfg.get("rules"))

    for key, val in data.items():
        if key in _GITLAB_RESERVED_KEYS or str(key).startswith(".") or not isinstance(val, dict):
            continue
        _scan_rules(val.get("rules"))
        _scan_only(val.get("only"))

    return sorted(triggers) if triggers else ["push"]


def _is_gitlab_ci(data: dict[str, Any], file_path: str | None) -> bool:
    if file_path:
        low_path = file_path.replace("\\", "/").lower()
        name = Path(low_path).name
        if name in {".gitlab-ci.yml", ".gitlab-ci.yaml"}:
            return True
    if "on" in data or True in data:
        return False
    if isinstance(data.get("jobs"), dict):
        return False
    stages = data.get("stages")
    if isinstance(stages, list) and all(isinstance(item, str) for item in stages):
        return True
    if isinstance(data.get("workflow"), dict) and "rules" in data["workflow"]:
        return True
    if isinstance(data.get("default"), dict) and any(
        k in data["default"] for k in ("image", "before_script", "after_script", "tags", "cache")
    ):
        return True
    for key, val in data.items():
        if key in _GITLAB_RESERVED_KEYS or str(key).startswith(".") or not isinstance(val, dict):
            continue
        if any(k in val for k in ("script", "stage", "extends")) and "steps" not in val:
            return True
    return False


def _normalize_gitlab_ci(data: dict[str, Any]) -> dict[str, Any]:
    stages = _as_str_list(data.get("stages"))
    default_cfg = data.get("default") if isinstance(data.get("default"), dict) else {}
    global_before = _as_str_list(data.get("before_script", default_cfg.get("before_script")))
    global_after = _as_str_list(data.get("after_script", default_cfg.get("after_script")))
    global_tags = _as_str_list(default_cfg.get("tags"))

    raw_jobs: list[tuple[str, dict[str, Any]]] = []
    stage_to_jobs: dict[str, list[str]] = {}
    for key, val in data.items():
        key_str = str(key)
        if key_str in _GITLAB_RESERVED_KEYS or key_str.startswith("."):
            continue
        if not isinstance(val, dict):
            continue
        if not any(k in val for k in ("script", "stage", "trigger", "needs", "extends", "image")):
            continue
        raw_jobs.append((key_str, val))
        stage_name = str(val.get("stage") or "test")
        stage_to_jobs.setdefault(stage_name, []).append(key_str)

    normalized_jobs: dict[str, dict[str, Any]] = {}
    for job_id, job_data in raw_jobs:
        stage_name = str(job_data.get("stage") or "test")
        explicit_needs_raw = job_data.get("needs")
        needs: list[str] = []
        if explicit_needs_raw is not None:
            if isinstance(explicit_needs_raw, str):
                needs = [explicit_needs_raw]
            elif isinstance(explicit_needs_raw, list):
                for item in explicit_needs_raw:
                    if isinstance(item, str) and item.strip():
                        needs.append(item.strip())
                    elif isinstance(item, dict) and item.get("job"):
                        needs.append(str(item["job"]).strip())
        elif stages and stage_name in stages:
            stage_idx = stages.index(stage_name)
            for prev_idx in range(stage_idx - 1, -1, -1):
                prev_jobs = stage_to_jobs.get(stages[prev_idx], [])
                if prev_jobs:
                    needs = sorted(prev_jobs)
                    break

        steps: list[dict[str, Any]] = []
        before_cmds = _as_str_list(job_data.get("before_script")) or global_before
        script_cmds = _as_str_list(job_data.get("script"))
        after_cmds = _as_str_list(job_data.get("after_script")) or global_after
        for cmd in (*before_cmds, *script_cmds, *after_cmds):
            steps.append({"run": cmd})

        job_tags = _as_str_list(job_data.get("tags")) or global_tags
        runs_on: str | list[str] = job_tags if job_tags else "gitlab-runner"

        norm_job: dict[str, Any] = {
            "name": job_id,
            "stage": stage_name,
            "runs-on": runs_on,
            "steps": steps,
        }
        if needs:
            norm_job["needs"] = needs
        if job_data.get("environment") is not None:
            norm_job["environment"] = job_data["environment"]
        if isinstance(job_data.get("variables"), dict):
            norm_job["env"] = dict(job_data["variables"])
        normalized_jobs[job_id] = norm_job

    result: dict[str, Any] = {
        "name": str(data.get("name") or "GitLab CI"),
        "provider": "gitlab",
        "on": _extract_gitlab_triggers(data),
        "jobs": normalized_jobs,
    }
    if stages:
        result["stages"] = stages
    if isinstance(data.get("variables"), dict):
        result["env"] = dict(data["variables"])
    return result


def _extract_azure_runner(pool_cfg: Any) -> str:
    if isinstance(pool_cfg, str) and pool_cfg.strip():
        return pool_cfg.strip()
    if isinstance(pool_cfg, dict):
        vm_image = pool_cfg.get("vmImage")
        if vm_image:
            return str(vm_image).strip()
        name = pool_cfg.get("name")
        if name:
            return str(name).strip()
    return "azure-hosted"


def _azure_trigger_enabled(raw_val: Any) -> bool:
    if raw_val is True or isinstance(raw_val, dict):
        return True
    if isinstance(raw_val, list):
        return len(raw_val) > 0
    return isinstance(raw_val, str) and raw_val.strip().lower() not in {"none", "false"}


def _extract_azure_triggers(data: dict[str, Any]) -> list[str]:
    triggers: set[str] = set()
    if _azure_trigger_enabled(data.get("trigger")):
        triggers.add("push")
    if _azure_trigger_enabled(data.get("pr")):
        triggers.add("pull_request")
    if isinstance(data.get("schedules"), list) and data["schedules"]:
        triggers.add("schedule")

    return sorted(triggers) if triggers else ["manual"]


def _normalize_azure_steps(raw_steps: Any) -> list[dict[str, Any]]:
    if not isinstance(raw_steps, list):
        return []
    steps: list[dict[str, Any]] = []
    for step in raw_steps:
        if not isinstance(step, dict):
            continue
        norm: dict[str, Any] = {}
        if step.get("displayName"):
            norm["name"] = str(step["displayName"])
        for shell_key in ("script", "bash", "pwsh", "powershell"):
            if shell_key in step and step[shell_key] is not None:
                norm["run"] = str(step[shell_key])
                break
        if "task" in step and step["task"]:
            norm["uses"] = str(step["task"])
            if isinstance(step.get("inputs"), dict):
                norm["with"] = dict(step["inputs"])
        if isinstance(step.get("env"), dict):
            norm["env"] = dict(step["env"])
        if norm:
            steps.append(norm)
    return steps


def _is_azure_pipelines(data: dict[str, Any], file_path: str | None) -> bool:
    if file_path:
        low_path = file_path.replace("\\", "/").lower()
        name = Path(low_path).name
        if name in {"azure-pipelines.yml", "azure-pipelines.yaml"} or (
            "/.azure-pipelines/" in f"/{low_path}"
        ):
            return True
    if "on" in data or True in data:
        return False
    if isinstance(data.get("stages"), list) and any(
        isinstance(item, dict) and ("stage" in item or "jobs" in item) for item in data["stages"]
    ):
        return True
    if isinstance(data.get("jobs"), list) and any(
        isinstance(item, dict) and any(k in item for k in ("job", "deployment", "template"))
        for item in data["jobs"]
    ):
        return True
    return any(k in data for k in ("trigger", "pr", "pool")) and (
        isinstance(data.get("steps"), list)
        or isinstance(data.get("jobs"), list)
        or isinstance(data.get("stages"), list)
    )


def _normalize_azure_pipelines(data: dict[str, Any]) -> dict[str, Any]:
    top_pool = data.get("pool")
    normalized_jobs: dict[str, dict[str, Any]] = {}
    stage_names: list[str] = []
    stage_terminal_jobs: dict[str, list[str]] = {}

    def _add_azure_job(
        raw_job: dict[str, Any],
        default_id: str,
        stage_name: str | None,
        stage_deps: list[str],
    ) -> str:
        base_id = str(raw_job.get("job") or raw_job.get("deployment") or default_id).strip()
        job_id = base_id
        if job_id in normalized_jobs and stage_name:
            job_id = f"{stage_name}_{base_id}"
        needs = _as_str_list(raw_job.get("dependsOn"))
        if not needs and stage_deps:
            resolved_stage_deps: list[str] = []
            for dep_stage in stage_deps:
                resolved_stage_deps.extend(stage_terminal_jobs.get(dep_stage, []))
            needs = sorted(set(resolved_stage_deps))
        pool = raw_job.get("pool") if raw_job.get("pool") is not None else top_pool
        norm_job: dict[str, Any] = {
            "name": str(raw_job.get("displayName") or job_id),
            "runs-on": _extract_azure_runner(pool),
            "steps": _normalize_azure_steps(raw_job.get("steps")),
        }
        if stage_name:
            norm_job["stage"] = stage_name
        if needs:
            norm_job["needs"] = needs
        if raw_job.get("environment") is not None:
            norm_job["environment"] = raw_job["environment"]
        if raw_job.get("timeoutInMinutes") is not None:
            norm_job["timeout-minutes"] = raw_job["timeoutInMinutes"]
        if isinstance(raw_job.get("variables"), dict):
            norm_job["env"] = dict(raw_job["variables"])
        normalized_jobs[job_id] = norm_job
        return job_id

    raw_stages = data.get("stages")
    if isinstance(raw_stages, list):
        prev_stage: str | None = None
        for s_idx, stage in enumerate(raw_stages):
            if not isinstance(stage, dict):
                continue
            stage_name = str(stage.get("stage") or f"stage_{s_idx + 1}")
            stage_names.append(stage_name)
            if "dependsOn" in stage:
                stage_deps = _as_str_list(stage.get("dependsOn"))
            elif prev_stage is not None:
                stage_deps = [prev_stage]
            else:
                stage_deps = []
            created_ids: list[str] = []
            for j_idx, raw_job in enumerate(
                stage.get("jobs", []) if isinstance(stage.get("jobs"), list) else []
            ):
                if isinstance(raw_job, dict):
                    jid = _add_azure_job(
                        raw_job,
                        f"{stage_name}_job_{j_idx + 1}",
                        stage_name,
                        stage_deps,
                    )
                    created_ids.append(jid)
            if created_ids:
                stage_terminal_jobs[stage_name] = created_ids
            prev_stage = stage_name
    elif isinstance(data.get("jobs"), list):
        for j_idx, raw_job in enumerate(data["jobs"]):
            if isinstance(raw_job, dict):
                _add_azure_job(raw_job, f"job_{j_idx + 1}", None, [])
    elif isinstance(data.get("steps"), list):
        normalized_jobs["default"] = {
            "name": "default",
            "runs-on": _extract_azure_runner(top_pool),
            "steps": _normalize_azure_steps(data["steps"]),
        }

    result: dict[str, Any] = {
        "name": str(data.get("name") or "Azure Pipelines"),
        "provider": "azure-pipelines",
        "on": _extract_azure_triggers(data),
        "jobs": normalized_jobs,
    }
    if stage_names:
        result["stages"] = stage_names
    if isinstance(data.get("variables"), dict):
        result["env"] = dict(data["variables"])
    return result


def parse_workflow_yaml(yaml_content: str, file_path: str | None = None) -> dict[str, Any]:
    """
    Parse a GitHub Actions, GitLab CI (`.gitlab-ci.yml`), or Azure Pipelines
    (`azure-pipelines.yml`) YAML file safely into a normalized workflow dict.
    """
    try:
        data = yaml.safe_load(yaml_content)
        if not isinstance(data, dict):
            return {}
    except yaml.YAMLError:
        return {}

    if _is_azure_pipelines(data, file_path):
        return _normalize_azure_pipelines(data)
    if _is_gitlab_ci(data, file_path):
        return _normalize_gitlab_ci(data)
    return data


def extract_triggers(workflow: dict[str, Any]) -> list[str]:
    """
    Extract GitHub Actions trigger names from the `on:` key.
    Handles PyYAML YAML 1.1 parsing unquoted `on:` as boolean `True`.
    """
    raw_on = workflow.get("on", workflow.get(True))
    if raw_on is None:
        return []
    if isinstance(raw_on, str):
        return [raw_on]
    if isinstance(raw_on, list):
        return [str(item) for item in raw_on]
    if isinstance(raw_on, dict):
        return [str(k) for k in raw_on]
    return []


def extract_jobs_and_dependencies(
    workflow: dict[str, Any],
) -> tuple[dict[str, Any], list[tuple[str, str]]]:
    """Extract jobs and their 'needs:' dependencies to build a DAG."""
    jobs = workflow.get("jobs", {})
    if not isinstance(jobs, dict):
        return {}, []

    dependencies: list[tuple[str, str]] = []
    for job_id, job_data in jobs.items():
        if isinstance(job_data, dict):
            needs = job_data.get("needs", [])
            if isinstance(needs, str):
                needs = [needs]
            elif not isinstance(needs, list):
                needs = []
            for dep in needs:
                dependencies.append((str(dep), str(job_id)))

    return jobs, dependencies


def normalize_runner(runs_on: Any) -> str:
    """Convert GitHub Actions runs-on values into a deterministic display string."""
    if runs_on is None:
        return "unspecified"
    if isinstance(runs_on, str):
        return runs_on
    if isinstance(runs_on, list):
        return ", ".join(str(item) for item in runs_on)
    if isinstance(runs_on, dict):
        group = runs_on.get("group")
        labels = runs_on.get("labels")
        if group:
            return f"group:{group}"
        if labels:
            return f"labels:{labels}"
    return str(runs_on)


def extract_job_environment(job_data: dict[str, Any]) -> str | None:
    """Extract deployment environment name from a job definition if present."""
    env_cfg = job_data.get("environment")
    if isinstance(env_cfg, str) and env_cfg.strip():
        return env_cfg.strip()
    if isinstance(env_cfg, dict):
        name = env_cfg.get("name")
        if isinstance(name, str) and name.strip():
            return name.strip()
    return None


def extract_job_details(job_id: str, job_data: dict[str, Any]) -> dict[str, Any]:
    """Extract normalized job metadata for DAG JSON serialization and Astro rendering."""
    needs = job_data.get("needs", [])
    if isinstance(needs, str):
        needs_list = [needs]
    elif isinstance(needs, list):
        needs_list = [str(n) for n in needs]
    else:
        needs_list = []

    steps = job_data.get("steps", [])
    steps_count = len(steps) if isinstance(steps, list) else 0

    return {
        "id": str(job_id),
        "name": str(job_data.get("name") or job_id),
        "runner": normalize_runner(job_data.get("runs-on")),
        "steps_count": steps_count,
        "needs": needs_list,
        "environment": extract_job_environment(job_data),
    }


def _scalar_key_name(node: yaml.Node) -> str:
    if isinstance(node, yaml.ScalarNode):
        val = str(node.value)
        if node.tag == "tag:yaml.org,2002:bool" and val.lower() in ("on", "true", "yes"):
            return "on" if val.lower() == "on" else val
        return val
    return ""


def _compute_node_end_line(key_node: yaml.Node, val_node: yaml.Node) -> int:
    start = key_node.start_mark.line + 1
    if isinstance(val_node, yaml.MappingNode) and val_node.value:
        last_k, last_v = val_node.value[-1]
        return max(start, _compute_node_end_line(last_k, last_v))
    if isinstance(val_node, yaml.SequenceNode) and val_node.value:
        last_item = val_node.value[-1]
        if isinstance(last_item, yaml.MappingNode) and last_item.value:
            last_k, last_v = last_item.value[-1]
            return max(start, _compute_node_end_line(last_k, last_v))
        end_line = last_item.end_mark.line
        if last_item.end_mark.column > 0:
            end_line += 1
        return max(start, end_line)
    end_line = val_node.end_mark.line
    if val_node.end_mark.column > 0 or end_line == key_node.start_mark.line:
        end_line += 1
    return max(start, end_line)


def _fallback_line_map(yaml_content: str) -> tuple[dict[str, int], dict[str, int]]:
    starts: dict[str, int] = {}
    ends: dict[str, int] = {}
    in_jobs = False
    jobs_indent: int | None = None
    current_job: str | None = None
    step_idx = 0

    for lineno, raw_line in enumerate(yaml_content.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        if indent == 0:
            in_jobs = False
            current_job = None
            m = re.match(r"^['\"]?([A-Za-z0-9_.-]+)['\"]?\s*:", stripped)
            if m:
                key = m.group(1)
                starts[f"top:{key}"] = lineno
                ends[f"top:{key}"] = lineno
                if key == "jobs":
                    in_jobs = True
                    jobs_indent = None
            continue

        if in_jobs:
            if jobs_indent is None and not stripped.startswith("-"):
                m = re.match(r"^['\"]?([A-Za-z0-9_.-]+)['\"]?\s*:", stripped)
                if m:
                    jobs_indent = indent
            if jobs_indent is not None and indent == jobs_indent and not stripped.startswith("-"):
                m = re.match(r"^['\"]?([A-Za-z0-9_.-]+)['\"]?\s*:", stripped)
                if m:
                    current_job = m.group(1)
                    step_idx = 0
                    starts[f"job:{current_job}"] = lineno
                    ends[f"job:{current_job}"] = lineno
                    continue
            if current_job and stripped.startswith("-"):
                key = f"job:{current_job}:step:{step_idx}"
                starts[key] = lineno
                ends[key] = lineno
                step_idx += 1

    return dict(sorted(starts.items())), dict(sorted(ends.items()))


def _extract_workflow_line_spans(yaml_content: str) -> tuple[dict[str, int], dict[str, int]]:
    if not yaml_content or not yaml_content.strip():
        return {}, {}
    try:
        root = next(yaml.compose_all(yaml_content, Loader=yaml.SafeLoader), None)
    except yaml.YAMLError:
        return _fallback_line_map(yaml_content)

    if not isinstance(root, yaml.MappingNode):
        return {}, {}

    starts: dict[str, int] = {}
    ends: dict[str, int] = {}

    def _record(key: str, k_node: yaml.Node, v_node: yaml.Node) -> None:
        s_line = k_node.start_mark.line + 1
        e_line = _compute_node_end_line(k_node, v_node)
        starts[key] = s_line
        ends[key] = e_line

    for top_k, top_v in root.value:
        top_name = _scalar_key_name(top_k)
        if not top_name:
            continue
        _record(f"top:{top_name}", top_k, top_v)

        if top_name in ("on", "env") and isinstance(top_v, yaml.MappingNode):
            for sub_k, sub_v in top_v.value:
                sub_name = _scalar_key_name(sub_k)
                if sub_name:
                    _record(f"top:{top_name}:{sub_name}", sub_k, sub_v)

        elif top_name == "jobs" and isinstance(top_v, yaml.MappingNode):
            for job_k, job_v in top_v.value:
                job_id = _scalar_key_name(job_k)
                if not job_id:
                    continue
                _record(f"job:{job_id}", job_k, job_v)
                if not isinstance(job_v, yaml.MappingNode):
                    continue
                for jk, jv in job_v.value:
                    j_attr = _scalar_key_name(jk)
                    if not j_attr:
                        continue
                    _record(f"job:{job_id}:{j_attr}", jk, jv)
                    if j_attr == "env" and isinstance(jv, yaml.MappingNode):
                        for ek, ev in jv.value:
                            e_name = _scalar_key_name(ek)
                            if e_name:
                                _record(f"job:{job_id}:env:{e_name}", ek, ev)
                    elif j_attr == "steps" and isinstance(jv, yaml.SequenceNode):
                        for idx, step_node in enumerate(jv.value):
                            step_prefix = f"job:{job_id}:step:{idx}"
                            step_start = step_node.start_mark.line + 1
                            if isinstance(step_node, yaml.MappingNode) and step_node.value:
                                last_sk, last_sv = step_node.value[-1]
                                step_end = max(step_start, _compute_node_end_line(last_sk, last_sv))
                            else:
                                step_end = step_start
                            starts[step_prefix] = step_start
                            ends[step_prefix] = step_end
                            if not isinstance(step_node, yaml.MappingNode):
                                continue
                            for sk, sv in step_node.value:
                                s_attr = _scalar_key_name(sk)
                                if not s_attr:
                                    continue
                                _record(f"{step_prefix}:{s_attr}", sk, sv)
                                if s_attr in ("env", "with") and isinstance(sv, yaml.MappingNode):
                                    for mk, mv in sv.value:
                                        m_name = _scalar_key_name(mk)
                                        if m_name:
                                            _record(f"{step_prefix}:{s_attr}:{m_name}", mk, mv)

    return dict(sorted(starts.items())), dict(sorted(ends.items()))


def extract_workflow_line_map(yaml_content: str) -> dict[str, int]:
    """
    Compute 1-indexed YAML line numbers for top-level keys (`top:permissions`, `top:on`),
    jobs (`job:<job_id>`), and step indicators (`job:<job_id>:step:<idx>`, etc.).
    """
    starts, _ = _extract_workflow_line_spans(yaml_content)
    return starts


def extract_cross_workflow_references(
    workflow_id: str, workflow: dict[str, Any]
) -> list[dict[str, str]]:
    """
    Resolve cross-workflow dependencies from:
    - Reusable workflow calls (`jobs.<j>.uses: ./.github/workflows/...` or
      `org/repo/.github/workflows/...`) -> `edge_type: "workflow_call"`
    - `on.workflow_run.workflows` triggers -> `edge_type: "workflow_run"`
    """
    if not isinstance(workflow, dict):
        return []

    seen: set[tuple[str, str, str, str]] = set()
    refs: list[dict[str, str]] = []

    jobs = workflow.get("jobs", {})
    if isinstance(jobs, dict):
        for job_id, job_data in jobs.items():
            if not isinstance(job_data, dict):
                continue
            uses = job_data.get("uses")
            if isinstance(uses, str) and ".github/workflows/" in uses:
                target = uses.split("@", 1)[0].strip().replace("\\", "/").removeprefix("./")
                if target:
                    key = ("workflow_call", str(workflow_id), str(job_id), target)
                    if key not in seen:
                        seen.add(key)
                        refs.append(
                            {
                                "source_workflow": str(workflow_id),
                                "source_job": str(job_id),
                                "target_workflow": target,
                                "edge_type": "workflow_call",
                            }
                        )

    raw_on = workflow.get("on", workflow.get(True))
    if isinstance(raw_on, dict):
        wf_run = raw_on.get("workflow_run")
        if isinstance(wf_run, dict):
            upstream_wfs = wf_run.get("workflows", [])
            if isinstance(upstream_wfs, str):
                upstream_wfs = [upstream_wfs]
            if isinstance(upstream_wfs, list):
                for upstream in upstream_wfs:
                    upstream_name = str(upstream).strip()
                    if upstream_name:
                        key = ("workflow_run", upstream_name, "", str(workflow_id))
                        if key not in seen:
                            seen.add(key)
                            refs.append(
                                {
                                    "source_workflow": upstream_name,
                                    "source_job": "",
                                    "target_workflow": str(workflow_id),
                                    "edge_type": "workflow_run",
                                }
                            )

    refs.sort(
        key=lambda item: (
            item["edge_type"],
            item["source_workflow"],
            item["source_job"],
            item["target_workflow"],
        )
    )
    return refs


def discover_local_workflows(repo_dir: Path) -> list[tuple[str, str]]:
    """
    Recursively discover GitHub Actions (`.github/workflows/*.{yml,yaml}`),
    GitLab CI (`.gitlab-ci.{yml,yaml}`), and Azure Pipelines
    (`azure-pipelines.{yml,yaml}`, `.azure-pipelines/*.{yml,yaml}`) files inside
    a local repository. Returns deterministic sorted pairs of
    `(relative_workflow_id, file_content)`.
    """
    workflow_files: list[Path] = []
    for workflows_dir in repo_dir.rglob("workflows"):
        if (
            workflows_dir.is_dir()
            and workflows_dir.parent.name == ".github"
            and ".git" not in workflows_dir.parts
            and "node_modules" not in workflows_dir.parts
        ):
            for ext in ("*.yml", "*.yaml"):
                workflow_files.extend(workflows_dir.glob(ext))

    for root_name in (
        ".gitlab-ci.yml",
        ".gitlab-ci.yaml",
        "azure-pipelines.yml",
        "azure-pipelines.yaml",
    ):
        candidate = repo_dir / root_name
        if candidate.is_file():
            workflow_files.append(candidate)

    azure_dir = repo_dir / ".azure-pipelines"
    if azure_dir.is_dir():
        for ext in ("*.yml", "*.yaml"):
            workflow_files.extend(azure_dir.glob(ext))

    unique_files = sorted(set(workflow_files), key=lambda p: str(p.relative_to(repo_dir)))
    results: list[tuple[str, str]] = []
    for wf_path in unique_files:
        try:
            content = wf_path.read_text(encoding="utf-8", errors="replace")
            rel_id = str(wf_path.relative_to(repo_dir)).replace("\\", "/")
            results.append((rel_id, content))
        except OSError:
            continue
    return results
