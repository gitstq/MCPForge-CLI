"""
OpenAPI/Swagger specification parser and converter to MCP tool definitions.
"""

import json
import re
from typing import Dict, List, Optional, Any


def parse_openapi_spec(spec: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Parse an OpenAPI/Swagger specification and convert endpoints to MCP tool definitions.

    Args:
        spec: OpenAPI specification as a dictionary

    Returns:
        List of MCP tool definitions
    """
    tools = []
    paths = spec.get("paths", {})

    for path, methods in paths.items():
        for method, details in methods.items():
            if method in ("get", "post", "put", "patch", "delete", "options", "head"):
                tool = _convert_endpoint_to_tool(path, method, details, spec)
                if tool:
                    tools.append(tool)

    return tools


def _convert_endpoint_to_tool(
    path: str, method: str, details: Dict[str, Any], spec: Dict[str, Any]
) -> Optional[Dict[str, Any]]:
    """Convert a single OpenAPI endpoint to an MCP tool definition."""
    operation_id = details.get("operationId", "")
    summary = details.get("summary", "")
    description = details.get("description", summary)

    # Generate tool name from operationId or path+method
    if operation_id:
        tool_name = _sanitize_name(operation_id)
    else:
        # Convert path to camelCase name
        parts = path.strip("/").split("/")
        tool_name = method + "_" + "_".join(parts)
        tool_name = _sanitize_name(tool_name)

    if not tool_name:
        return None

    # Extract parameters
    parameters = _extract_parameters(details, spec)

    # Build description
    if not description:
        description = f"{method.upper()} {path}"

    return {
        "name": tool_name,
        "description": description,
        "parameters": parameters,
        "metadata": {
            "method": method.upper(),
            "path": path,
            "operationId": operation_id,
        }
    }


def _extract_parameters(
    details: Dict[str, Any], spec: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """Extract and normalize parameters from an OpenAPI endpoint."""
    params = []

    # Path/query/header parameters
    for param in details.get("parameters", []):
        p = {
            "name": param.get("name", ""),
            "type": _openapi_type_to_json_type(param.get("schema", {}).get("type", "string")),
            "description": param.get("description", ""),
            "required": param.get("required", False),
        }
        params.append(p)

    # Request body parameters
    request_body = details.get("requestBody", {})
    if request_body:
        content = request_body.get("content", {})
        for content_type, schema_info in content.items():
            schema = schema_info.get("schema", {})
            properties = _resolve_schema_properties(schema, spec)
            required_fields = schema.get("required", [])

            for prop_name, prop_schema in properties.items():
                p = {
                    "name": prop_name,
                    "type": _openapi_type_to_json_type(prop_schema.get("type", "string")),
                    "description": prop_schema.get("description", ""),
                    "required": prop_name in required_fields,
                }
                params.append(p)

    return params


def _resolve_schema_properties(
    schema: Dict[str, Any], spec: Dict[str, Any]
) -> Dict[str, Any]:
    """Resolve schema properties, handling $ref references."""
    if "$ref" in schema:
        ref_path = schema["$ref"]
        return _follow_ref(ref_path, spec)

    return schema.get("properties", {})


def _follow_ref(ref_path: str, spec: Dict[str, Any]) -> Dict[str, Any]:
    """Follow a JSON Schema $ref pointer."""
    parts = ref_path.lstrip("#/").split("/")
    current = spec

    for part in parts:
        if isinstance(current, dict) and part in current:
            current = current[part]
        else:
            return {}

    if isinstance(current, dict):
        return current.get("properties", {})

    return {}


def _openapi_type_to_json_type(openapi_type: str) -> str:
    """Convert OpenAPI type to JSON Schema type."""
    mapping = {
        "string": "string",
        "integer": "integer",
        "number": "number",
        "boolean": "boolean",
        "array": "array",
        "object": "object",
    }
    return mapping.get(openapi_type, "string")


def _sanitize_name(name: str) -> str:
    """Sanitize a string to be a valid tool name."""
    # Replace non-alphanumeric chars with underscores
    name = re.sub(r"[^a-zA-Z0-9]", "_", name)
    # Remove consecutive underscores
    name = re.sub(r"_+", "_", name)
    # Remove leading/trailing underscores
    name = name.strip("_")
    # Ensure it starts with a letter
    if name and name[0].isdigit():
        name = "tool_" + name
    return name.lower()


def load_openapi_from_file(file_path: str) -> Dict[str, Any]:
    """Load an OpenAPI specification from a JSON or YAML file."""
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    if file_path.endswith((".yaml", ".yml")):
        try:
            import yaml
            return yaml.safe_load(content)
        except ImportError:
            raise RuntimeError(
                "YAML support requires PyYAML. Install with: pip install pyyaml"
            )
    else:
        return json.loads(content)


def load_openapi_from_url(url: str) -> Dict[str, Any]:
    """Load an OpenAPI specification from a URL."""
    try:
        import urllib.request
        import urllib.error

        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception as e:
        raise RuntimeError(f"Failed to fetch OpenAPI spec from {url}: {e}")
