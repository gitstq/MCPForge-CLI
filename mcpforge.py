#!/usr/bin/env python3
"""
MCPForge-CLI - Main CLI entry point
轻量级终端MCP Server智能脚手架生成引擎

Usage:
    mcpforge init              Interactive project creation wizard
    mcpforge init --json        Create from JSON config file
    mcpforge check <path>       Health check an existing MCP project
    mcpforge import <spec>      Import tools from OpenAPI spec
    mcpforge list-templates     List available project templates
    mcpforge version            Show version info
"""

import sys
import os
import json
import argparse
from typing import Optional

# Add src to path for development
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from mcpforge import __version__
from mcpforge.core.tui import SimplePrompt, InteractiveConfigurator
from mcpforge.core.generator import ProjectGenerator
from mcpforge.core.health_checker import HealthChecker
from mcpforge.core.openapi_parser import (
    parse_openapi_spec,
    load_openapi_from_file,
    load_openapi_from_url,
)


def cmd_init(args):
    """Initialize a new MCP Server project."""
    config = {}

    if args.json:
        # Load config from JSON file
        with open(args.json, "r", encoding="utf-8") as f:
            config = json.load(f)
        SimplePrompt.print_info(f"Loaded configuration from {args.json}")
    elif args.config:
        # Parse inline JSON config
        config = json.loads(args.config)
    else:
        # Interactive mode
        configurator = InteractiveConfigurator()
        config = configurator.configure()

    # Validate required fields
    if not config.get("name"):
        SimplePrompt.print_error("Server name is required")
        sys.exit(1)

    # Generate project
    try:
        SimplePrompt.print_info(f"Generating {config['language']} MCP Server project...")
        generator = ProjectGenerator(config)
        output_path, report = generator.generate()

        SimplePrompt.print_success(f"Project generated at: {output_path}")
        SimplePrompt.print_info(f"Health score: {report['score']}/100")

        if report["issues"]:
            SimplePrompt.print_warning(f"Found {len(report['issues'])} issue(s):")
            for issue in report["issues"]:
                SimplePrompt.print_warning(f"  - {issue['message']}")

        if report["warnings"]:
            SimplePrompt.print_info(f"Found {len(report['warnings'])} warning(s):")
            for warning in report["warnings"]:
                SimplePrompt.print_info(f"  - {warning['message']}")

        # Print next steps
        lang = config.get("language", "python").lower()
        print()
        SimplePrompt.print_bold("Next steps:")
        if lang == "python":
            print(f"  cd {output_path}")
            print(f"  pip install -r requirements.txt")
            print(f"  python main.py")
        elif lang == "typescript":
            print(f"  cd {output_path}")
            print(f"  npm install")
            print(f"  npm run build")
            print(f"  npm start")
        elif lang == "go":
            print(f"  cd {output_path}")
            print(f"  go mod tidy")
            print(f"  go run main.go")

    except Exception as e:
        SimplePrompt.print_error(f"Generation failed: {e}")
        sys.exit(1)


def cmd_check(args):
    """Health check an existing MCP project."""
    path = args.path
    if not os.path.isdir(path):
        SimplePrompt.print_error(f"Directory not found: {path}")
        sys.exit(1)

    # Detect language
    lang = args.language or _detect_language(path)
    if not lang:
        SimplePrompt.print_error("Could not detect project language. Use --language flag.")
        sys.exit(1)

    SimplePrompt.print_info(f"Checking {lang} MCP project at {path}...")

    checker = HealthChecker(path, lang)
    report = checker.check()

    print()
    SimplePrompt.print_bold(f"Health Score: {report['score']}/100")
    print(f"  {report['summary']}")

    if report["issues"]:
        print(f"\n  {SimplePrompt.red('Issues:')}")
        for issue in report["issues"]:
            print(f"    {SimplePrompt.red('✗')} {issue['message']}")

    if report["warnings"]:
        print(f"\n  {SimplePrompt.yellow('Warnings:')}")
        for warning in report["warnings"]:
            print(f"    {SimplePrompt.yellow('⚠')} {warning['message']}")

    if not report["issues"] and not report["warnings"]:
        SimplePrompt.print_success("No issues found!")


def cmd_import(args):
    """Import tools from an OpenAPI specification."""
    source = args.spec

    try:
        if source.startswith("http://") or source.startswith("https://"):
            SimplePrompt.print_info(f"Fetching OpenAPI spec from {source}...")
            spec = load_openapi_from_url(source)
        else:
            SimplePrompt.print_info(f"Loading OpenAPI spec from {source}...")
            spec = load_openapi_from_file(source)

        tools = parse_openapi_spec(spec)

        SimplePrompt.print_success(f"Found {len(tools)} tool(s):")
        for tool in tools:
            print(f"    {SimplePrompt.green('●')} {tool['name']}: {tool['description'][:60]}")
            if tool.get("parameters"):
                for p in tool["parameters"]:
                    req = SimplePrompt.red("*") if p.get("required") else ""
                    print(f"      {req} {p['name']}: {p['type']}")

        # Export as JSON
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                json.dump(tools, f, indent=2, ensure_ascii=False)
            SimplePrompt.print_success(f"Exported to {args.output}")

    except Exception as e:
        SimplePrompt.print_error(f"Import failed: {e}")
        sys.exit(1)


def cmd_list_templates(args):
    """List available project templates."""
    SimplePrompt.print_bold("Available Templates:")
    print()
    templates = [
        {
            "name": "Python (stdio)",
            "description": "Python MCP Server with stdio transport",
            "runtime": "Python 3.10+",
            "deps": "mcp",
        },
        {
            "name": "Python (SSE)",
            "description": "Python MCP Server with SSE/HTTP transport",
            "runtime": "Python 3.10+",
            "deps": "mcp, uvicorn, starlette",
        },
        {
            "name": "TypeScript (stdio)",
            "description": "TypeScript MCP Server with stdio transport",
            "runtime": "Node.js 18+",
            "deps": "@modelcontextprotocol/sdk",
        },
        {
            "name": "Go (stdio)",
            "description": "Go MCP Server with stdio transport",
            "runtime": "Go 1.21+",
            "deps": "github.com/mark3labs/mcp-go",
        },
    ]

    for t in templates:
        print(f"  {SimplePrompt.green('●')} {SimplePrompt.bold(t['name'])}")
        print(f"    {SimplePrompt.dim(t['description'])}")
        print(f"    Runtime: {t['runtime']} | Deps: {t['deps']}")
        print()


def cmd_version(args):
    """Show version information."""
    print(f"MCPForge-CLI v{__version__}")
    print("Lightweight MCP Server Scaffolding Engine")


def _detect_language(path: str) -> Optional[str]:
    """Detect project language from files."""
    if os.path.exists(os.path.join(path, "main.py")) or os.path.exists(os.path.join(path, "pyproject.toml")):
        return "python"
    if os.path.exists(os.path.join(path, "package.json")) or os.path.exists(os.path.join(path, "tsconfig.json")):
        return "typescript"
    if os.path.exists(os.path.join(path, "main.go")) or os.path.exists(os.path.join(path, "go.mod")):
        return "go"
    return None


# Add print_bold to SimplePrompt
def _print_bold(msg: str):
    print(f"\n  {SimplePrompt.bold(msg)}")

SimplePrompt.print_bold = staticmethod(_print_bold)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="mcpforge",
        description="MCPForge-CLI - Lightweight MCP Server Scaffolding Engine",
    )
    parser.add_argument("--version", action="store_true", help="Show version")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # init command
    init_parser = subparsers.add_parser("init", help="Initialize a new MCP Server project")
    init_parser.add_argument("--json", help="Load config from JSON file")
    init_parser.add_argument("--config", help="Inline JSON config string")

    # check command
    check_parser = subparsers.add_parser("check", help="Health check an MCP project")
    check_parser.add_argument("path", help="Path to the project directory")
    check_parser.add_argument("--language", choices=["python", "typescript", "go"], help="Project language")

    # import command
    import_parser = subparsers.add_parser("import", help="Import tools from OpenAPI spec")
    import_parser.add_argument("spec", help="Path or URL to OpenAPI spec")
    import_parser.add_argument("--output", "-o", help="Output JSON file path")

    # list-templates command
    subparsers.add_parser("list-templates", help="List available project templates")

    # version command
    subparsers.add_parser("version", help="Show version info")

    args = parser.parse_args()

    if args.version:
        cmd_version(args)
    elif args.command == "init":
        cmd_init(args)
    elif args.command == "check":
        cmd_check(args)
    elif args.command == "import":
        cmd_import(args)
    elif args.command == "list-templates":
        cmd_list_templates(args)
    else:
        parser.print_help()
        print()
        SimplePrompt.print_info("Quick start: mcpforge init")


if __name__ == "__main__":
    main()
