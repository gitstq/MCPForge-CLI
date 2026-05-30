"""Tests for MCPForge-CLI core modules."""

import os
import sys
import json
import tempfile
import pytest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from mcpforge.core.openapi_parser import (
    parse_openapi_spec,
    _sanitize_name,
    _openapi_type_to_json_type,
)
from mcpforge.core.health_checker import HealthChecker
from mcpforge.templates.generator import (
    get_python_template,
    get_typescript_template,
    get_go_template,
)


class TestOpenAPIParser:
    """Test OpenAPI specification parser."""

    def test_parse_simple_spec(self):
        """Test parsing a simple OpenAPI spec."""
        spec = {
            "openapi": "3.0.0",
            "info": {"title": "Test API", "version": "1.0.0"},
            "paths": {
                "/users": {
                    "get": {
                        "operationId": "getUsers",
                        "summary": "Get all users",
                        "parameters": [
                            {
                                "name": "limit",
                                "in": "query",
                                "schema": {"type": "integer"},
                                "required": True,
                            }
                        ],
                    }
                }
            },
        }
        tools = parse_openapi_spec(spec)
        assert len(tools) == 1
        assert tools[0]["name"] == "getusers"
        assert len(tools[0]["parameters"]) == 1
        assert tools[0]["parameters"][0]["name"] == "limit"
        assert tools[0]["parameters"][0]["type"] == "integer"

    def test_parse_multiple_endpoints(self):
        """Test parsing multiple endpoints."""
        spec = {
            "openapi": "3.0.0",
            "info": {"title": "Test API", "version": "1.0.0"},
            "paths": {
                "/users": {
                    "get": {"operationId": "listUsers", "summary": "List users"},
                    "post": {
                        "operationId": "createUser",
                        "summary": "Create user",
                        "requestBody": {
                            "content": {
                                "application/json": {
                                    "schema": {
                                        "type": "object",
                                        "properties": {
                                            "name": {"type": "string"},
                                            "email": {"type": "string"},
                                        },
                                        "required": ["name", "email"],
                                    }
                                }
                            }
                        },
                    },
                },
                "/users/{id}": {"get": {"operationId": "getUser", "summary": "Get user"}},
            },
        }
        tools = parse_openapi_spec(spec)
        assert len(tools) == 3

    def test_sanitize_name(self):
        """Test name sanitization."""
        assert _sanitize_name("getUsers") == "getusers"
        assert _sanitize_name("get_user_list") == "get_user_list"
        assert _sanitize_name("GET /api/users") == "get_api_users"
        assert _sanitize_name("123abc") == "tool_123abc"
        assert _sanitize_name("") == ""

    def test_openapi_type_conversion(self):
        """Test OpenAPI type to JSON type conversion."""
        assert _openapi_type_to_json_type("string") == "string"
        assert _openapi_type_to_json_type("integer") == "integer"
        assert _openapi_type_to_json_type("number") == "number"
        assert _openapi_type_to_json_type("boolean") == "boolean"
        assert _openapi_type_to_json_type("array") == "array"
        assert _openapi_type_to_json_type("object") == "object"
        assert _openapi_type_to_json_type("unknown") == "string"


class TestTemplateGenerator:
    """Test template generators."""

    def test_python_template_basic(self):
        """Test Python template generation with basic config."""
        tools = [
            {
                "name": "hello",
                "description": "Say hello",
                "parameters": [
                    {"name": "name", "type": "string", "description": "Name to greet", "required": True}
                ],
            }
        ]
        files = get_python_template("test-server", "A test server", tools)
        assert "main.py" in files
        assert "requirements.txt" in files
        assert "pyproject.toml" in files
        assert "mcp" in files["requirements.txt"]
        assert "hello" in files["main.py"]
        assert "test-server" in files["main.py"]

    def test_python_template_empty_tools(self):
        """Test Python template with no tools."""
        files = get_python_template("empty-server", "Empty server", [])
        assert "main.py" in files
        assert "empty-server" in files["main.py"]

    def test_typescript_template(self):
        """Test TypeScript template generation."""
        tools = [{"name": "greet", "description": "Greet user", "parameters": []}]
        files = get_typescript_template("ts-server", "TS server", tools)
        assert "src/index.ts" in files
        assert "package.json" in files
        assert "tsconfig.json" in files
        assert "@modelcontextprotocol/sdk" in files["package.json"]

    def test_go_template(self):
        """Test Go template generation."""
        tools = [{"name": "ping", "description": "Ping server", "parameters": []}]
        files = get_go_template("go-server", "Go server", tools)
        assert "main.go" in files
        assert "go.mod" in files
        assert "mark3labs/mcp-go" in files["go.mod"]

    def test_python_sse_transport(self):
        """Test Python template with SSE transport."""
        files = get_python_template("sse-server", "SSE server", [], transport="sse")
        assert "uvicorn" in files["requirements.txt"]


class TestHealthChecker:
    """Test project health checker."""

    def test_check_missing_files(self):
        """Test detection of missing required files."""
        with tempfile.TemporaryDirectory() as tmpdir:
            checker = HealthChecker(tmpdir, "python")
            report = checker.check()
            assert report["score"] < 100
            assert len(report["issues"]) > 0

    def test_check_valid_python_project(self):
        """Test health check on a valid Python project."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create required files
            with open(os.path.join(tmpdir, "main.py"), "w") as f:
                f.write("# test\nimport logging\ntry:\n    pass\nexcept:\n    pass\n")
            with open(os.path.join(tmpdir, "requirements.txt"), "w") as f:
                f.write("mcp>=1.0.0\n")
            with open(os.path.join(tmpdir, ".gitignore"), "w") as f:
                f.write("__pycache__/\n")

            checker = HealthChecker(tmpdir, "python")
            report = checker.check()
            assert report["score"] >= 70

    def test_check_missing_mcp_dependency(self):
        """Test detection of missing MCP dependency."""
        with tempfile.TemporaryDirectory() as tmpdir:
            with open(os.path.join(tmpdir, "main.py"), "w") as f:
                f.write("# test\n")
            with open(os.path.join(tmpdir, "requirements.txt"), "w") as f:
                f.write("flask>=2.0.0\n")
            with open(os.path.join(tmpdir, ".gitignore"), "w") as f:
                f.write("__pycache__/\n")

            checker = HealthChecker(tmpdir, "python")
            report = checker.check()
            assert any(
                "mcp" in issue.get("message", "").lower()
                for issue in report["issues"]
            )


class TestProjectGenerator:
    """Test end-to-end project generation."""

    def test_generate_python_project(self):
        """Test full Python project generation."""
        from mcpforge.core.generator import ProjectGenerator

        config = {
            "name": "test-mcp-server",
            "description": "A test MCP server",
            "language": "python",
            "transport": "stdio",
            "tools": [
                {
                    "name": "echo",
                    "description": "Echo a message",
                    "parameters": [
                        {"name": "message", "type": "string", "description": "Message to echo", "required": True}
                    ],
                }
            ],
            "output_dir": tempfile.mkdtemp(),
            "include_tests": True,
            "include_gitignore": True,
        }

        generator = ProjectGenerator(config)
        output_path, report = generator.generate()

        assert os.path.exists(os.path.join(output_path, "main.py"))
        assert os.path.exists(os.path.join(output_path, "requirements.txt"))
        assert os.path.exists(os.path.join(output_path, "tests", "test_server.py"))
        assert report["score"] >= 60


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
