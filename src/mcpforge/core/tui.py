"""
Interactive TUI for MCP Server project configuration.
Uses rich library for beautiful terminal UI with zero external dependencies for core logic.
"""

import sys
import os
from typing import Dict, List, Optional, Any


class SimplePrompt:
    """Lightweight interactive prompt that works with or without rich."""

    COLORS = {
        "cyan": "\033[96m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "red": "\033[91m",
        "bold": "\033[1m",
        "dim": "\033[2m",
        "reset": "\033[0m",
        "blue": "\033[94m",
        "magenta": "\033[95m",
    }

    @staticmethod
    def color(text: str, color_name: str) -> str:
        """Apply color to text."""
        c = SimplePrompt.COLORS.get(color_name, "")
        return f"{c}{text}{SimplePrompt.COLORS['reset']}"

    @staticmethod
    def bold(text: str) -> str:
        return SimplePrompt.color(text, "bold")

    @staticmethod
    def cyan(text: str) -> str:
        return SimplePrompt.color(text, "cyan")

    @staticmethod
    def green(text: str) -> str:
        return SimplePrompt.color(text, "green")

    @staticmethod
    def yellow(text: str) -> str:
        return SimplePrompt.color(text, "yellow")

    @staticmethod
    def red(text: str) -> str:
        return SimplePrompt.color(text, "red")

    @staticmethod
    def dim(text: str) -> str:
        return SimplePrompt.color(text, "dim")

    @staticmethod
    def blue(text: str) -> str:
        return SimplePrompt.color(text, "blue")

    @staticmethod
    def magenta(text: str) -> str:
        return SimplePrompt.color(text, "magenta")

    @staticmethod
    def input(prompt: str, default: str = "") -> str:
        """Get user input with a prompt."""
        if default:
            prompt = f"{prompt} [{SimplePrompt.dim(default)}]"
        try:
            value = input(f"  {SimplePrompt.cyan('❯')} {prompt}: ").strip()
            return value if value else default
        except (EOFError, KeyboardInterrupt):
            print()
            sys.exit(0)

    @staticmethod
    def confirm(prompt: str, default: bool = True) -> bool:
        """Get yes/no confirmation."""
        hint = "Y/n" if default else "y/N"
        try:
            value = input(f"  {SimplePrompt.cyan('❯')} {prompt} [{SimplePrompt.dim(hint)}]: ").strip().lower()
            if not value:
                return default
            return value in ("y", "yes")
        except (EOFError, KeyboardInterrupt):
            print()
            sys.exit(0)

    @staticmethod
    def select(prompt: str, options: List[str], default_idx: int = 0) -> str:
        """Select from a list of options."""
        print(f"  {SimplePrompt.bold(prompt)}")
        for i, opt in enumerate(options):
            marker = SimplePrompt.green("●") if i == default_idx else SimplePrompt.dim("○")
            print(f"    {marker} {SimplePrompt.bold(str(i + 1))}. {opt}")
        print()

        try:
            value = input(f"  {SimplePrompt.cyan('❯')} Select [{SimplePrompt.dim(str(default_idx + 1))}]: ").strip()
            if not value:
                return options[default_idx]
            try:
                idx = int(value) - 1
                if 0 <= idx < len(options):
                    return options[idx]
            except ValueError:
                pass
            # Try matching by name
            for opt in options:
                if value.lower() in opt.lower():
                    return opt
            return options[default_idx]
        except (EOFError, KeyboardInterrupt):
            print()
            sys.exit(0)

    @staticmethod
    def print_banner():
        """Print the MCPForge banner."""
        banner = f"""
{SimplePrompt.magenta('╔══════════════════════════════════════════════════════════╗')}
{SimplePrompt.magenta('║')}  {SimplePrompt.bold('🔥 MCPForge-CLI')}  {SimplePrompt.dim('v1.0.0')}                              {SimplePrompt.magenta('║')}
{SimplePrompt.magenta('║')}  {SimplePrompt.dim('Lightweight MCP Server Scaffolding Engine')}           {SimplePrompt.magenta('║')}
{SimplePrompt.magenta('╚══════════════════════════════════════════════════════════╝')}
"""
        print(banner)

    @staticmethod
    def print_success(msg: str):
        print(f"  {SimplePrompt.green('✓')} {msg}")

    @staticmethod
    def print_error(msg: str):
        print(f"  {SimplePrompt.red('✗')} {msg}")

    @staticmethod
    def print_info(msg: str):
        print(f"  {SimplePrompt.blue('ℹ')} {msg}")

    @staticmethod
    def print_warning(msg: str):
        print(f"  {SimplePrompt.yellow('⚠')} {msg}")

    @staticmethod
    def print_step(step: int, total: int, msg: str):
        print(f"\n  {SimplePrompt.bold(SimplePrompt.magenta(f'[{step}/{total}]'))} {SimplePrompt.bold(msg)}")


class InteractiveConfigurator:
    """Interactive TUI configurator for MCP Server project setup."""

    def __init__(self):
        self.prompt = SimplePrompt()

    def configure(self) -> Dict[str, Any]:
        """Run the interactive configuration wizard."""
        self.prompt.print_banner()

        config = {}

        # Step 1: Basic info
        self.prompt.print_step(1, 5, "Basic Configuration")
        config["name"] = self.prompt.input("Server name", "my-mcp-server")
        config["description"] = self.prompt.input("Description", f"A MCP Server named {config['name']}")

        # Step 2: Language selection
        self.prompt.print_step(2, 5, "Language & Transport")
        config["language"] = self.prompt.select(
            "Choose programming language",
            ["Python", "TypeScript", "Go"],
            default_idx=0
        )
        config["transport"] = self.prompt.select(
            "Choose transport protocol",
            ["stdio", "sse"],
            default_idx=0
        )

        # Step 3: Tool definitions
        self.prompt.print_step(3, 5, "Tool Definitions")
        config["tools"] = self._configure_tools()

        # Step 4: Advanced options
        self.prompt.print_step(4, 5, "Advanced Options")
        config["output_dir"] = self.prompt.input("Output directory", f"./{config['name']}")
        config["include_tests"] = self.prompt.confirm("Include test files", default=True)
        config["include_gitignore"] = self.prompt.confirm("Include .gitignore", default=True)

        # Step 5: OpenAPI import
        self.prompt.print_step(5, 5, "OpenAPI Import (Optional)")
        if self.prompt.confirm("Import tools from OpenAPI spec", default=False):
            config["openapi_source"] = self._configure_openapi_import()

        return config

    def _configure_tools(self) -> List[Dict[str, Any]]:
        """Configure MCP tools interactively."""
        tools = []

        while True:
            print(f"\n  {self.prompt.bold('Tool #' + str(len(tools) + 1))}")

            name = self.prompt.input("Tool name", "")
            if not name:
                break

            description = self.prompt.input("Description", f"Execute {name}")

            params = []
            if self.prompt.confirm("Add parameters", default=False):
                params = self._configure_parameters()

            tools.append({
                "name": name.lower().replace(" ", "-").replace("_", "-"),
                "description": description,
                "parameters": params,
            })

            if not self.prompt.confirm("Add another tool", default=False):
                break

        return tools

    def _configure_parameters(self) -> List[Dict[str, Any]]:
        """Configure tool parameters interactively."""
        params = []

        while True:
            name = self.prompt.input("Parameter name", "")
            if not name:
                break

            param_type = self.prompt.select(
                "Parameter type",
                ["string", "integer", "number", "boolean", "array", "object"],
                default_idx=0
            )
            description = self.prompt.input("Description", f"The {name} parameter")
            required = self.prompt.confirm("Required", default=False)

            params.append({
                "name": name,
                "type": param_type,
                "description": description,
                "required": required,
            })

            if not self.prompt.confirm("Add another parameter", default=False):
                break

        return params

    def _configure_openapi_import(self) -> Optional[Dict[str, str]]:
        """Configure OpenAPI spec import source."""
        source_type = self.prompt.select(
            "Import source",
            ["Local file", "URL"],
            default_idx=0
        )

        if source_type == "Local file":
            path = self.prompt.input("File path", "openapi.json")
            return {"type": "file", "path": path}
        else:
            url = self.prompt.input("URL", "")
            return {"type": "url", "url": url}
