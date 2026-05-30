"""
Project generator - orchestrates template rendering and file output.
"""

import os
import json
from typing import Dict, List, Optional, Any

from .openapi_parser import parse_openapi_spec, load_openapi_from_file, load_openapi_from_url
from .health_checker import HealthChecker


class ProjectGenerator:
    """Generate MCP Server projects from configuration."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.output_dir = config.get("output_dir", "./output")

    def generate(self) -> str:
        """Generate the project and return the output path."""
        # Import template generator
        lang = self.config["language"].lower()

        if lang == "python":
            from ..templates.generator import get_python_template
            template_fn = get_python_template
        elif lang == "typescript":
            from ..templates.generator import get_typescript_template
            template_fn = get_typescript_template
        elif lang == "go":
            from ..templates.generator import get_go_template
            template_fn = get_go_template
        else:
            raise ValueError(f"Unsupported language: {lang}")

        # Merge OpenAPI tools if provided
        tools = list(self.config.get("tools", []))
        openapi_source = self.config.get("openapi_source")
        if openapi_source:
            api_tools = self._import_openapi_tools(openapi_source)
            tools.extend(api_tools)

        # Generate template files
        template_files = template_fn(
            server_name=self.config["name"],
            description=self.config["description"],
            tools=tools,
            transport=self.config.get("transport", "stdio"),
        )

        # Remove test files if not requested
        if not self.config.get("include_tests", True):
            template_files = {
                k: v for k, v in template_files.items()
                if "test" not in k.lower()
            }

        # Remove .gitignore if not requested
        if not self.config.get("include_gitignore", True):
            template_files.pop(".gitignore", None)

        # Write files
        self._write_files(template_files)

        # Run health check
        checker = HealthChecker(self.output_dir, lang)
        report = checker.check()

        return self.output_dir, report

    def _import_openapi_tools(self, source: Dict[str, str]) -> List[Dict[str, Any]]:
        """Import tools from an OpenAPI specification."""
        if source["type"] == "file":
            spec = load_openapi_from_file(source["path"])
        elif source["type"] == "url":
            spec = load_openapi_from_url(source["url"])
        else:
            return []

        return parse_openapi_spec(spec)

    def _write_files(self, files: Dict[str, str]):
        """Write generated files to the output directory."""
        # Create output directory
        os.makedirs(self.output_dir, exist_ok=True)

        for rel_path, content in files.items():
            full_path = os.path.join(self.output_dir, rel_path)
            dir_path = os.path.dirname(full_path)

            if dir_path and not os.path.exists(dir_path):
                os.makedirs(dir_path, exist_ok=True)

            with open(full_path, "w", encoding="utf-8") as f:
                f.write(content)
