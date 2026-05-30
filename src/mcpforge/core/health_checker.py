"""
Project health checker and validator for generated MCP Server projects.
"""

import os
import re
import json
from typing import Dict, List, Tuple, Optional


class HealthChecker:
    """Validate generated MCP Server projects for quality and completeness."""

    def __init__(self, project_path: str, language: str):
        self.project_path = project_path
        self.language = language
        self.issues: List[Dict[str, str]] = []
        self.warnings: List[Dict[str, str]] = []
        self.score = 100

    def check(self) -> Dict[str, any]:
        """Run all health checks and return a report."""
        self._check_structure()
        self._check_dependencies()
        self._check_code_quality()
        self._check_documentation()
        self._check_configuration()

        return {
            "score": max(0, self.score),
            "issues": self.issues,
            "warnings": self.warnings,
            "summary": self._generate_summary(),
        }

    def _check_structure(self):
        """Verify project structure completeness."""
        if self.language == "python":
            required_files = ["main.py", "requirements.txt", ".gitignore"]
        elif self.language == "typescript":
            required_files = ["src/index.ts", "package.json", "tsconfig.json"]
        elif self.language == "go":
            required_files = ["main.go", "go.mod"]
        else:
            required_files = []

        for f in required_files:
            path = os.path.join(self.project_path, f)
            if not os.path.exists(path):
                self.issues.append({
                    "type": "missing_file",
                    "file": f,
                    "message": f"Required file '{f}' is missing",
                })
                self.score -= 15

    def _check_dependencies(self):
        """Check dependency configuration."""
        if self.language == "python":
            req_path = os.path.join(self.project_path, "requirements.txt")
            if os.path.exists(req_path):
                with open(req_path, "r") as f:
                    content = f.read()
                if "mcp" not in content:
                    self.issues.append({
                        "type": "missing_dependency",
                        "message": "MCP SDK dependency not found in requirements.txt",
                    })
                    self.score -= 20

        elif self.language == "typescript":
            pkg_path = os.path.join(self.project_path, "package.json")
            if os.path.exists(pkg_path):
                with open(pkg_path, "r") as f:
                    pkg = json.load(f)
                deps = pkg.get("dependencies", {})
                if "@modelcontextprotocol/sdk" not in deps:
                    self.issues.append({
                        "type": "missing_dependency",
                        "message": "MCP SDK dependency not found in package.json",
                    })
                    self.score -= 20

    def _check_code_quality(self):
        """Check code quality patterns."""
        if self.language == "python":
            main_path = os.path.join(self.project_path, "main.py")
            if os.path.exists(main_path):
                with open(main_path, "r") as f:
                    content = f.read()

                # Check for error handling
                if "try:" not in content and "except" not in content:
                    self.warnings.append({
                        "type": "code_quality",
                        "message": "No error handling found in main.py",
                    })
                    self.score -= 5

                # Check for logging
                if "logging" not in content and "logger" not in content:
                    self.warnings.append({
                        "type": "code_quality",
                        "message": "No logging configuration found",
                    })
                    self.score -= 5

                # Check for type hints
                if "->" not in content and ": " not in content.split("def")[0] if "def" in content else True:
                    self.warnings.append({
                        "type": "code_quality",
                        "message": "Type hints are recommended for better code quality",
                    })
                    self.score -= 3

    def _check_documentation(self):
        """Check documentation completeness."""
        readme_path = os.path.join(self.project_path, "README.md")
        if not os.path.exists(readme_path):
            self.warnings.append({
                "type": "documentation",
                "message": "README.md not found. Consider adding documentation.",
            })
            self.score -= 10

    def _check_configuration(self):
        """Check project configuration files."""
        if self.language == "python":
            pyproject_path = os.path.join(self.project_path, "pyproject.toml")
            if not os.path.exists(pyproject_path):
                self.warnings.append({
                    "type": "configuration",
                    "message": "pyproject.toml not found. Modern Python projects should use it.",
                })
                self.score -= 5

        elif self.language == "typescript":
            # Check for .eslintrc or eslint config
            has_eslint = any(
                f.startswith(".eslintrc") or f == "eslint.config.js"
                for f in os.listdir(self.project_path)
                if os.path.isfile(os.path.join(self.project_path, f))
            )
            if not has_eslint:
                self.warnings.append({
                    "type": "configuration",
                    "message": "ESLint configuration not found.",
                })
                self.score -= 3

    def _generate_summary(self) -> str:
        """Generate a health summary message."""
        if self.score >= 90:
            return "Excellent! Project is well-structured and ready for development."
        elif self.score >= 70:
            return "Good. Project has minor issues that should be addressed."
        elif self.score >= 50:
            return "Fair. Project has several issues that need attention."
        else:
            return "Poor. Project has significant issues that must be fixed."
