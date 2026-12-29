from pathlib import Path

from src.analyzers.code.contract_extractor import extract_contracts


def test_extract_inbound_http_routes_and_auth_guards(tmp_path: Path):
    # Python FastAPI
    (tmp_path / "api.py").write_text(
        "from fastapi import APIRouter, Depends\n"
        "router = APIRouter()\n\n"
        "@router.get('/public')\n"
        "def public_items():\n"
        "    return []\n\n"
        "@router.delete('/orders/{order_id}')\n"
        "def delete_order(order_id: str, user=Depends(get_current_user)):\n"
        "    return {'deleted': order_id}\n",
        encoding="utf-8",
    )
    # Python Flask & Django
    (tmp_path / "flask_app.py").write_text(
        "@app.route('/health', methods=['GET', 'HEAD'])\n"
        "def health():\n"
        "    return 'ok'\n",
        encoding="utf-8",
    )
    (tmp_path / "urls.py").write_text(
        "from django.urls import path\n"
        "urlpatterns = [path('admin/stats/', login_required(stats_view))]\n",
        encoding="utf-8",
    )
    # C# ASP.NET Core
    (tmp_path / "OrdersController.cs").write_text(
        '[Route("api/orders")]\n'
        "[Authorize]\n"
        "public class OrdersController : ControllerBase {\n"
        '    [HttpGet("{id}")]\n'
        "    public IActionResult Get(string id) => Ok();\n"
        "    [AllowAnonymous]\n"
        '    [HttpPost("webhook")]\n'
        "    public IActionResult Webhook() => Ok();\n"
        "}\n",
        encoding="utf-8",
    )
    # TypeScript Express & Next.js App Router
    (tmp_path / "server.ts").write_text(
        "app.get('/items', listItems);\n"
        "app.post('/items', requireAuth, createItem);\n",
        encoding="utf-8",
    )
    next_api = tmp_path / "app" / "api" / "users"
    next_api.mkdir(parents=True)
    (next_api / "route.ts").write_text(
        "export async function GET(req: Request) {\n"
        "  const session = await getServerSession();\n"
        "  return Response.json(session);\n"
        "}\n"
        "export async function POST(req: Request) {\n"
        "  return Response.json({ ok: true });\n"
        "}\n",
        encoding="utf-8",
    )
    # Java Spring Boot
    (tmp_path / "PetController.java").write_text(
        '@RestController\n@RequestMapping("/pets")\n'
        "public class PetController {\n"
        '    @PreAuthorize("hasRole(\'ADMIN\')")\n'
        '    @DeleteMapping("/{id}")\n'
        "    public void remove(String id) {}\n"
        '    @GetMapping("/list")\n'
        "    public void list() {}\n"
        "}\n",
        encoding="utf-8",
    )
    # Go Gin & net/http
    (tmp_path / "routes.go").write_text(
        'package routes\n'
        'import "github.com/gin-gonic/gin"\n'
        "func Register(r *gin.Engine) {\n"
        '    r.GET("/ping", pingHandler)\n'
        '    r.POST("/secure", AuthMiddleware(), secureHandler)\n'
        '    http.HandleFunc("/metrics", metricsHandler)\n'
        "}\n",
        encoding="utf-8",
    )

    contracts = extract_contracts(tmp_path)
    routes = {(c.framework, c.method, c.path): c for c in contracts if c.kind == "http_route"}

    # Python FastAPI
    assert routes[("fastapi", "GET", "/public")].auth_guarded is False
    assert routes[("fastapi", "DELETE", "/orders/{order_id}")].auth_guarded is True
    # Python Flask & Django
    assert ("flask", "GET", "/health") in routes
    assert ("flask", "HEAD", "/health") in routes
    assert routes[("django", "ANY", "/admin/stats/")].auth_guarded is True
    # C#
    assert routes[("aspnet-core", "GET", "/api/orders/{id}")].auth_guarded is True
    assert routes[("aspnet-core", "POST", "/api/orders/webhook")].auth_guarded is False
    # TS/JS Express & Next.js
    assert routes[("express", "GET", "/items")].auth_guarded is False
    assert routes[("express", "POST", "/items")].auth_guarded is True
    assert routes[("nextjs", "GET", "/api/users")].auth_guarded is True
    assert routes[("nextjs", "POST", "/api/users")].auth_guarded is False
    # Java Spring Boot
    assert routes[("spring-boot", "DELETE", "/pets/{id}")].auth_guarded is True
    assert routes[("spring-boot", "GET", "/pets/list")].auth_guarded is False
    # Go
    assert routes[("gin", "GET", "/ping")].auth_guarded is False
    assert routes[("gin", "POST", "/secure")].auth_guarded is True
    assert routes[("net/http", "ANY", "/metrics")].auth_guarded is False


def test_extract_schema_contracts_and_outbound_integrations(tmp_path: Path):
    (tmp_path / "openapi.yaml").write_text("openapi: 3.1.0\npaths: {}\n", encoding="utf-8")
    (tmp_path / "schema.graphql").write_text(
        "type Query { orders: [String] }\ntype Mutation { createOrder: String }\n",
        encoding="utf-8",
    )
    (tmp_path / "orders.proto").write_text(
        'syntax = "proto3";\nservice OrderService {\n  rpc GetOrder (Req) returns (Resp);\n}\n',
        encoding="utf-8",
    )
    (tmp_path / "worker.py").write_text(
        "import psycopg2\n"
        "import redis\n"
        "import pika\n"
        "from confluent_kafka import Producer\n"
        "from openai import OpenAI\n"
        "from mcp.server.fastmcp import FastMCP\n",
        encoding="utf-8",
    )
    (tmp_path / "package.json").write_text(
        '{"dependencies": {"@prisma/client": "^5", "@anthropic-ai/sdk": "^0.24", "ioredis": "^5"}}',
        encoding="utf-8",
    )

    # Ignored dir must not leak contracts
    (tmp_path / "exports").mkdir()
    (tmp_path / "exports" / "swagger.json").write_text("{}", encoding="utf-8")

    c1 = extract_contracts(tmp_path)
    c2 = extract_contracts(tmp_path)
    assert c1 == c2

    schemas = {(c.framework, c.name) for c in c1 if c.kind == "schema"}
    assert ("openapi", "openapi.yaml") in schemas
    assert ("graphql", "schema.graphql (Mutation, Query)") in schemas
    assert ("protobuf", "gRPC service OrderService") in schemas
    assert ("protobuf", "rpc GetOrder") in schemas
    assert not any(c.file_source.startswith("exports/") for c in c1)

    dbs = {c.name for c in c1 if c.kind == "database"}
    assert {"PostgreSQL", "Redis", "Prisma"}.issubset(dbs)

    brokers = {c.name for c in c1 if c.kind == "broker"}
    assert {"Kafka", "RabbitMQ"}.issubset(brokers)

    sdks = {c.name for c in c1 if c.kind == "external_sdk"}
    assert {"OpenAI SDK", "Anthropic SDK", "MCP SDK"}.issubset(sdks)
