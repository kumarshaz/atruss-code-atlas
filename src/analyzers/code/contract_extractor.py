from __future__ import annotations

import os
import re
from pathlib import Path

from src.analyzers.code.base import SKIP_DIRS
from src.models.artifacts import ApiContractRecord

# Inbound HTTP route patterns
_PY_FASTAPI_ROUTE_RE = re.compile(
    r"^\s*@\w+\.(get|post|put|delete|patch|options|head|api_route)\(\s*['\"]([^'\"]*)['\"]",
    re.MULTILINE,
)
_PY_FLASK_ROUTE_RE = re.compile(
    r"^\s*@\w+\.route\(\s*['\"]([^'\"]*)['\"]([^)]*)\)",
    re.MULTILINE,
)
_PY_FLASK_METHODS_RE = re.compile(r"methods\s*=\s*\[([^\]]+)\]")
_PY_DJANGO_PATH_RE = re.compile(
    r"\b(?:path|re_path)\(\s*r?['\"]([^'\"]+)['\"]\s*,\s*([A-Za-z0-9_.\(\)]+)"
)
_PY_AUTH_RE = re.compile(
    r"(?:Depends\(\s*[\w.]*(?:auth|user|token|jwt|perm|role|scope|security)\w*|"
    r"Security\(|@(?:login_required|permission_required|requires_auth|jwt_required))",
    re.IGNORECASE,
)

_CS_ROUTE_ATTR_RE = re.compile(
    r"\[(Http(Get|Post|Put|Delete|Patch))(?:\(\s*\"([^\"]*)\"\s*\))?\]",
    re.IGNORECASE,
)
_CS_ROUTE_PREFIX_RE = re.compile(r"\[Route\(\s*\"([^\"]+)\"\s*\)\]")
_CS_AUTH_RE = re.compile(r"\[Authorize(?:\([^)]*\))?\]")
_CS_ALLOW_ANON_RE = re.compile(r"\[AllowAnonymous\]")

_TS_EXPRESS_ROUTE_RE = re.compile(
    r"\b(?:app|router|server|fastify)\.(get|post|put|delete|patch|all)\(\s*['\"`]([^'\"`]+)['\"`]([^\n]*)",
    re.IGNORECASE,
)
_TS_NEXT_METHOD_RE = re.compile(
    r"\bexport\s+(?:async\s+)?(?:function|const)\s+(GET|POST|PUT|DELETE|PATCH|OPTIONS|HEAD)\b"
)
_TS_AUTH_RE = re.compile(
    r"\b(?:requireAuth|verifyToken|verifyJwt|authMiddleware|withAuth|getServerSession|"
    r"passport\.authenticate|authenticate|isAuthenticated|jwtVerify|authGuard)\b",
    re.IGNORECASE,
)

_JAVA_MAPPING_RE = re.compile(
    r"@(Get|Post|Put|Delete|Patch|Request)Mapping(?:\(\s*(?:(?:value|path)\s*=\s*)?\"([^\"]*)\"[^)]*\)|\s*\([^)]*\)|\b)"
)
_JAVA_AUTH_RE = re.compile(r"@(PreAuthorize|Secured|RolesAllowed|Authenticated)\b")

_GO_GIN_ECHO_RE = re.compile(
    r"\b\w+\.(GET|POST|PUT|DELETE|PATCH)\(\s*\"([^\"]+)\"([^\n]*)"
)
_GO_HTTP_HANDLE_RE = re.compile(
    r"\b(?:http|mux)\.(?:HandleFunc|Handle)\(\s*\"([^\"]+)\"([^\n]*)"
)
_GO_AUTH_RE = re.compile(r"\b(?:Auth|JWT|RequireAuth|VerifyToken|Middleware)\w*", re.IGNORECASE)

# Outbound integration patterns (kind, name, regex, framework label)
_INTEGRATION_PATTERNS: tuple[tuple[str, str, re.Pattern[str], str], ...] = (
    # Databases & ORMs
    (
        "database",
        "PostgreSQL",
        re.compile(r"\b(?:psycopg2?|asyncpg|npgsql|lib/pq|pgx|postgres(?:ql)?)\b", re.IGNORECASE),
        "postgresql",
    ),
    (
        "database",
        "MongoDB",
        re.compile(r"\b(?:pymongo|motor|mongoose|mongodb)\b", re.IGNORECASE),
        "mongodb",
    ),
    (
        "database",
        "Redis",
        re.compile(r"\b(?:redis|ioredis|go-redis|StackExchange\.Redis)\b", re.IGNORECASE),
        "redis",
    ),
    ("database", "SQLAlchemy", re.compile(r"\bsqlalchemy\b", re.IGNORECASE), "sqlalchemy"),
    (
        "database",
        "Entity Framework Core",
        re.compile(r"\b(?:Microsoft\.EntityFrameworkCore|DbContext)\b"),
        "ef-core",
    ),
    (
        "database",
        "Prisma",
        re.compile(r"(?:@prisma/client|\bprisma\b)", re.IGNORECASE),
        "prisma",
    ),
    (
        "database",
        "MySQL",
        re.compile(r"\b(?:pymysql|mysql2?|MySqlConnector)\b", re.IGNORECASE),
        "mysql",
    ),
    (
        "database",
        "JPA / Hibernate",
        re.compile(r"\b(?:jakarta\.persistence|javax\.persistence|hibernate)\b", re.IGNORECASE),
        "jpa",
    ),
    (
        "database",
        "SQLite",
        re.compile(r"\b(?:sqlite3|better-sqlite3|aiosqlite)\b", re.IGNORECASE),
        "sqlite",
    ),
    # Message brokers
    (
        "broker",
        "Kafka",
        re.compile(
            r"\b(?:confluent_kafka|kafkajs|sarama|KafkaTemplate|aiokafka|kafka-python)\b",
            re.IGNORECASE,
        ),
        "kafka",
    ),
    (
        "broker",
        "RabbitMQ",
        re.compile(
            r"\b(?:pika|aio_pika|amqplib|RabbitTemplate|RabbitMQ\.Client)\b",
            re.IGNORECASE,
        ),
        "rabbitmq",
    ),
    (
        "broker",
        "AWS SQS",
        re.compile(r"\b(?:SendMessageCommand|ReceiveMessageCommand|sqs\.Client)\b"),
        "sqs",
    ),
    (
        "broker",
        "NATS",
        re.compile(r"\b(?:nats-py|nats\.go|nats\.connect)\b", re.IGNORECASE),
        "nats",
    ),
    # LLM / MCP SDKs
    (
        "external_sdk",
        "OpenAI SDK",
        re.compile(r"(?:from\s+openai\b|import\s+openai\b|['\"]openai['\"])"),
        "openai",
    ),
    (
        "external_sdk",
        "Anthropic SDK",
        re.compile(r"(?:from\s+anthropic\b|import\s+anthropic\b|@anthropic-ai/sdk)"),
        "anthropic",
    ),
    (
        "external_sdk",
        "Google GenAI SDK",
        re.compile(r"(?:google[-.]genai|google\.generativeai|@google/genai)"),
        "google-genai",
    ),
    (
        "external_sdk",
        "LangChain",
        re.compile(r"\b(?:langchain|langchain_core|langchain_openai)\b"),
        "langchain",
    ),
    (
        "external_sdk",
        "MCP SDK",
        re.compile(
            r"(?:from\s+(?:fastmcp|mcp)\b|import\s+(?:fastmcp|mcp)\b|@modelcontextprotocol/sdk)"
        ),
        "mcp",
    ),
)

_SCHEMA_OPENAPI_RE = re.compile(r"^(?:openapi|swagger)[^/]*\.(?:ya?ml|json)$", re.IGNORECASE)
_CODE_EXTS = frozenset({".py", ".cs", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".java", ".go"})
_PROTO_SERVICE_RE = re.compile(r"^\s*service\s+([A-Za-z_]\w*)", re.MULTILINE)
_PROTO_RPC_RE = re.compile(r"^\s*rpc\s+([A-Za-z_]\w*)\s*\(", re.MULTILINE)
_GRAPHQL_ROOT_RE = re.compile(r"^\s*type\s+(Query|Mutation|Subscription)\b", re.MULTILINE)


def _line_at(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _detect_py_auth(window_text: str) -> tuple[bool, str]:
    m = _PY_AUTH_RE.search(window_text)
    if m:
        return True, m.group(0).strip()
    return False, ""


def _python_handler_snippet(lines: list[str], dec_line_1idx: int) -> str:
    """Capture decorators and signature lines belonging strictly to one Python handler."""
    start = dec_line_1idx - 1
    while start > 0 and lines[start - 1].lstrip().startswith("@"):
        start -= 1
    end = dec_line_1idx
    seen_def = False
    while end < len(lines) and end < dec_line_1idx + 12:
        stripped = lines[end].strip()
        if not seen_def:
            if stripped.startswith(("def ", "async def ")):
                seen_def = True
                if stripped.endswith(":"):
                    end += 1
                    break
            elif stripped == "" or (
                not stripped.startswith("@") and not stripped.startswith("#")
            ):
                break
        else:
            if stripped.endswith(":"):
                end += 1
                break
        end += 1
    return "\n".join(lines[start:end])


def _extract_python_routes(rel_path: str, text: str) -> list[ApiContractRecord]:
    records: list[ApiContractRecord] = []
    lines = text.splitlines()

    for m in _PY_FASTAPI_ROUTE_RE.finditer(text):
        method = m.group(1).upper()
        if method == "API_ROUTE":
            method = "ANY"
        route_path = m.group(2) or "/"
        line_no = _line_at(text, m.start())
        snippet = _python_handler_snippet(lines, line_no)
        guarded, mech = _detect_py_auth(snippet)
        records.append(
            ApiContractRecord(
                kind="http_route",
                name=f"{method} {route_path}",
                method=method,
                path=route_path,
                file_source=rel_path,
                line=line_no,
                auth_guarded=guarded,
                auth_mechanism=mech,
                framework="fastapi",
            )
        )

    for m in _PY_FLASK_ROUTE_RE.finditer(text):
        route_path = m.group(1) or "/"
        args = m.group(2) or ""
        methods_m = _PY_FLASK_METHODS_RE.search(args)
        methods = (
            [
                tok.strip().strip("'\"").upper()
                for tok in methods_m.group(1).split(",")
                if tok.strip()
            ]
            if methods_m
            else ["GET"]
        )
        line_no = _line_at(text, m.start())
        snippet = _python_handler_snippet(lines, line_no)
        guarded, mech = _detect_py_auth(snippet)
        for method in sorted(set(methods)):
            records.append(
                ApiContractRecord(
                    kind="http_route",
                    name=f"{method} {route_path}",
                    method=method,
                    path=route_path,
                    file_source=rel_path,
                    line=line_no,
                    auth_guarded=guarded,
                    auth_mechanism=mech,
                    framework="flask",
                )
            )

    if Path(rel_path).name == "urls.py" or "django.urls" in text:
        for m in _PY_DJANGO_PATH_RE.finditer(text):
            route_path = "/" + m.group(1).lstrip("/")
            view_ref = m.group(2).strip()
            line_no = _line_at(text, m.start())
            guarded = "login_required" in view_ref.lower() or "permission" in view_ref.lower()
            records.append(
                ApiContractRecord(
                    kind="http_route",
                    name=f"ANY {route_path}",
                    method="ANY",
                    path=route_path,
                    file_source=rel_path,
                    line=line_no,
                    auth_guarded=guarded,
                    auth_mechanism="django_decorator" if guarded else "",
                    framework="django",
                )
            )

    return records


def _contiguous_attr_window(lines: list[str], line_1idx: int, prefix_char: str) -> str:
    """Capture contiguous attribute/annotation lines directly belonging to one method."""
    start = line_1idx - 1
    while start > 0:
        prev = lines[start - 1].strip()
        if prev.startswith(prefix_char) or (prefix_char == "[" and prev.endswith("]")):
            start -= 1
        else:
            break
    end = line_1idx
    while end < len(lines):
        nxt = lines[end].strip()
        if nxt.startswith(prefix_char):
            end += 1
        else:
            break
    return "\n".join(lines[start : min(len(lines), end + 1)])


def _extract_csharp_routes(rel_path: str, text: str) -> list[ApiContractRecord]:
    records: list[ApiContractRecord] = []
    lines = text.splitlines()
    class_auth = bool(_CS_AUTH_RE.search(text.split("public ", 1)[0] if "class " in text else ""))
    if not class_auth:
        cls_m = re.search(r"((?:\[[^\]]+\]\s*)*)(?:public\s+)?class\s+\w+", text)
        if cls_m and _CS_AUTH_RE.search(cls_m.group(1)):
            class_auth = True
    prefix_m = _CS_ROUTE_PREFIX_RE.search(text)
    prefix = "/" + prefix_m.group(1).strip("/") if prefix_m else ""

    for m in _CS_ROUTE_ATTR_RE.finditer(text):
        method = m.group(2).upper()
        sub_path = (m.group(3) or "").strip("/")
        full_path = f"{prefix}/{sub_path}" if sub_path else (prefix or "/")
        if not full_path.startswith("/"):
            full_path = "/" + full_path
        line_no = _line_at(text, m.start())
        window = _contiguous_attr_window(lines, line_no, "[")
        allow_anon = bool(_CS_ALLOW_ANON_RE.search(window))
        has_auth_attr = bool(_CS_AUTH_RE.search(window))
        guarded = (has_auth_attr or class_auth) and not allow_anon
        mech = "[Authorize]" if guarded else ("[AllowAnonymous]" if allow_anon else "")
        records.append(
            ApiContractRecord(
                kind="http_route",
                name=f"{method} {full_path}",
                method=method,
                path=full_path,
                file_source=rel_path,
                line=line_no,
                auth_guarded=guarded,
                auth_mechanism=mech,
                framework="aspnet-core",
            )
        )
    return records


def _extract_ts_js_routes(rel_path: str, text: str) -> list[ApiContractRecord]:
    records: list[ApiContractRecord] = []
    lines = text.splitlines()
    fw_guess = "fastify" if "fastify" in text.lower() else "express"

    for m in _TS_EXPRESS_ROUTE_RE.finditer(text):
        method = m.group(1).upper()
        route_path = m.group(2) or "/"
        tail = m.group(3) or ""
        line_no = _line_at(text, m.start())
        # Include continuation lines only if the route call hasn't closed on the current line
        snippet = tail
        if ");" not in tail and not tail.rstrip().endswith(")"):
            for nxt in lines[line_no : min(len(lines), line_no + 4)]:
                if _TS_EXPRESS_ROUTE_RE.search(nxt):
                    break
                snippet += "\n" + nxt
                if ");" in nxt:
                    break
        auth_m = _TS_AUTH_RE.search(snippet)
        guarded = bool(auth_m)
        records.append(
            ApiContractRecord(
                kind="http_route",
                name=f"{method} {route_path}",
                method=method,
                path=route_path,
                file_source=rel_path,
                line=line_no,
                auth_guarded=guarded,
                auth_mechanism=auth_m.group(0) if auth_m else "",
                framework=fw_guess,
            )
        )

    # Next.js App Router API routes: app/api/**/route.ts(x)
    norm_low = rel_path.lower()
    if re.search(r"(^|/)app/api/.*/route\.[tj]sx?$", norm_low) or re.search(
        r"(^|/)app/api/route\.[tj]sx?$", norm_low
    ):
        route_part = re.sub(
            r"^.*?app(/api.*?)/route\.[tj]sx?$", r"\1", rel_path, flags=re.IGNORECASE
        )
        route_matches = list(_TS_NEXT_METHOD_RE.finditer(text))
        for idx, m in enumerate(route_matches):
            method = m.group(1).upper()
            line_no = _line_at(text, m.start())
            next_line = (
                _line_at(text, route_matches[idx + 1].start()) - 1
                if idx + 1 < len(route_matches)
                else min(len(lines), line_no + 25)
            )
            window = "\n".join(lines[max(0, line_no - 1) : next_line])
            auth_m = _TS_AUTH_RE.search(window)
            records.append(
                ApiContractRecord(
                    kind="http_route",
                    name=f"{method} {route_part}",
                    method=method,
                    path=route_part,
                    file_source=rel_path,
                    line=line_no,
                    auth_guarded=bool(auth_m),
                    auth_mechanism=auth_m.group(0) if auth_m else "",
                    framework="nextjs",
                )
            )
    elif re.search(r"(^|/)pages/api/.*\.[tj]sx?$", norm_low):
        route_part = re.sub(r"^.*?pages(/api.*?)\.[tj]sx?$", r"\1", rel_path, flags=re.IGNORECASE)
        route_part = re.sub(r"/index$", "", route_part) or "/api"
        auth_m = _TS_AUTH_RE.search(text)
        records.append(
            ApiContractRecord(
                kind="http_route",
                name=f"ANY {route_part}",
                method="ANY",
                path=route_part,
                file_source=rel_path,
                line=1,
                auth_guarded=bool(auth_m),
                auth_mechanism=auth_m.group(0) if auth_m else "",
                framework="nextjs",
            )
        )

    return records


def _extract_java_routes(rel_path: str, text: str) -> list[ApiContractRecord]:
    records: list[ApiContractRecord] = []
    lines = text.splitlines()

    class_prefix = ""
    class_m = re.search(
        r"@RequestMapping\(\s*(?:(?:value|path)\s*=\s*)?\"([^\"]*)\"[^)]*\)\s*"
        r"(?:@[\w().\"=,\s]*)*\s*(?:public\s+)?class\s+\w+",
        text,
    )
    if class_m:
        class_prefix = "/" + class_m.group(1).strip("/")

    for m in _JAVA_MAPPING_RE.finditer(text):
        line_no = _line_at(text, m.start())
        # Skip class-level @RequestMapping when it's directly on the class declaration
        after = "\n".join(lines[line_no : min(len(lines), line_no + 4)])
        if m.group(1) == "Request" and re.search(r"\bclass\s+\w+", after):
            continue
        method = "ANY" if m.group(1) == "Request" else m.group(1).upper()
        sub_path = (m.group(2) or "").strip("/")
        full_path = f"{class_prefix}/{sub_path}" if sub_path else (class_prefix or "/")
        if not full_path.startswith("/"):
            full_path = "/" + full_path
        window = _contiguous_attr_window(lines, line_no, "@")
        auth_m = _JAVA_AUTH_RE.search(window)
        records.append(
            ApiContractRecord(
                kind="http_route",
                name=f"{method} {full_path}",
                method=method,
                path=full_path,
                file_source=rel_path,
                line=line_no,
                auth_guarded=bool(auth_m),
                auth_mechanism=f"@{auth_m.group(1)}" if auth_m else "",
                framework="spring-boot",
            )
        )
    return records


def _extract_go_routes(rel_path: str, text: str) -> list[ApiContractRecord]:
    records: list[ApiContractRecord] = []
    fw_guess = (
        "echo"
        if "labstack/echo" in text
        else ("gin" if "gin-gonic/gin" in text else "go-http")
    )

    for m in _GO_GIN_ECHO_RE.finditer(text):
        method = m.group(1).upper()
        route_path = m.group(2) or "/"
        tail = m.group(3) or ""
        line_no = _line_at(text, m.start())
        auth_m = _GO_AUTH_RE.search(tail)
        records.append(
            ApiContractRecord(
                kind="http_route",
                name=f"{method} {route_path}",
                method=method,
                path=route_path,
                file_source=rel_path,
                line=line_no,
                auth_guarded=bool(auth_m),
                auth_mechanism=auth_m.group(0) if auth_m else "",
                framework=fw_guess,
            )
        )

    for m in _GO_HTTP_HANDLE_RE.finditer(text):
        route_path = m.group(1) or "/"
        tail = m.group(2) or ""
        line_no = _line_at(text, m.start())
        auth_m = _GO_AUTH_RE.search(tail)
        records.append(
            ApiContractRecord(
                kind="http_route",
                name=f"ANY {route_path}",
                method="ANY",
                path=route_path,
                file_source=rel_path,
                line=line_no,
                auth_guarded=bool(auth_m),
                auth_mechanism=auth_m.group(0) if auth_m else "",
                framework="net/http",
            )
        )
    return records


def _extract_schema_contracts(rel_path: str, fname: str, text: str) -> list[ApiContractRecord]:
    records: list[ApiContractRecord] = []
    low = fname.lower()
    if _SCHEMA_OPENAPI_RE.match(fname):
        records.append(
            ApiContractRecord(
                kind="schema",
                name=fname,
                path=rel_path,
                file_source=rel_path,
                line=1,
                framework="openapi",
            )
        )
    elif low.endswith((".graphql", ".gql")):
        roots = sorted(set(_GRAPHQL_ROOT_RE.findall(text)))
        label = f"{fname} ({', '.join(roots)})" if roots else fname
        records.append(
            ApiContractRecord(
                kind="schema",
                name=label,
                path=rel_path,
                file_source=rel_path,
                line=1,
                framework="graphql",
            )
        )
    elif low.endswith(".proto"):
        services = list(_PROTO_SERVICE_RE.finditer(text))
        if services:
            for svc_m in services:
                svc_name = svc_m.group(1)
                records.append(
                    ApiContractRecord(
                        kind="schema",
                        name=f"gRPC service {svc_name}",
                        path=rel_path,
                        file_source=rel_path,
                        line=_line_at(text, svc_m.start()),
                        framework="protobuf",
                    )
                )
            for rpc_m in _PROTO_RPC_RE.finditer(text):
                records.append(
                    ApiContractRecord(
                        kind="schema",
                        name=f"rpc {rpc_m.group(1)}",
                        path=rel_path,
                        file_source=rel_path,
                        line=_line_at(text, rpc_m.start()),
                        framework="protobuf",
                    )
                )
        else:
            records.append(
                ApiContractRecord(
                    kind="schema",
                    name=fname,
                    path=rel_path,
                    file_source=rel_path,
                    line=1,
                    framework="protobuf",
                )
            )
    return records


def _extract_integrations(rel_path: str, text: str) -> list[ApiContractRecord]:
    records: list[ApiContractRecord] = []
    for kind, label, pattern, framework in _INTEGRATION_PATTERNS:
        m = pattern.search(text)
        if m:
            records.append(
                ApiContractRecord(
                    kind=kind,
                    name=label,
                    file_source=rel_path,
                    line=_line_at(text, m.start()),
                    framework=framework,
                )
            )
    return records


def extract_contracts(repo_dir: Path) -> list[ApiContractRecord]:
    """
    Extract inbound HTTP routes (with auth guard detection across Python, C#,
    TS/JS, Java Spring Boot, and Go), schema contracts (OpenAPI, GraphQL, Protobuf),
    and outbound database, message broker, and LLM/MCP SDK integrations.
    """
    deduped: dict[tuple[str, str, int, str, str, str], ApiContractRecord] = {}
    integration_files = frozenset({
        "package.json",
        "pyproject.toml",
        "requirements.txt",
        "go.mod",
        "pom.xml",
        "build.gradle",
        "schema.prisma",
    })

    for root, dirnames, filenames in os.walk(repo_dir):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        root_path = Path(root)
        for fname in sorted(filenames):
            fpath = root_path / fname
            rel_path = str(fpath.relative_to(repo_dir)).replace("\\", "/")
            suffix = fpath.suffix.lower()
            is_schema = (
                bool(_SCHEMA_OPENAPI_RE.match(fname))
                or suffix in (".graphql", ".gql", ".proto")
            )
            is_code = suffix in _CODE_EXTS
            is_manifest = fname in integration_files or suffix == ".csproj"

            if not (is_schema or is_code or is_manifest):
                continue

            try:
                text = fpath.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue

            found: list[ApiContractRecord] = []
            if is_schema:
                found.extend(_extract_schema_contracts(rel_path, fname, text))
            if is_code:
                if suffix == ".py":
                    found.extend(_extract_python_routes(rel_path, text))
                elif suffix == ".cs":
                    found.extend(_extract_csharp_routes(rel_path, text))
                elif suffix in (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"):
                    found.extend(_extract_ts_js_routes(rel_path, text))
                elif suffix == ".java":
                    found.extend(_extract_java_routes(rel_path, text))
                elif suffix == ".go":
                    found.extend(_extract_go_routes(rel_path, text))
            if is_code or is_manifest:
                found.extend(_extract_integrations(rel_path, text))

            for rec in found:
                key = (rec.kind, rec.file_source, rec.line, rec.method, rec.path, rec.name)
                if key not in deduped:
                    deduped[key] = rec

    return sorted(
        deduped.values(),
        key=lambda r: (r.kind, r.file_source, r.line, r.method, r.path, r.name),
    )
