# Contributing to MCPForge-CLI

Thank you for your interest in contributing to MCPForge-CLI! 🎉

## Development Setup

1. Fork the repository
2. Clone your fork locally
3. Install development dependencies:
   ```bash
   pip install -e ".[dev]"
   ```

## Development Workflow

1. Create a feature branch: `git checkout -b feat/your-feature`
2. Make your changes
3. Run tests: `pytest`
4. Run linter: `ruff check src/`
5. Commit with conventional commits: `feat: add new template`
6. Push and create a Pull Request

## Commit Convention

We follow the Angular commit convention:

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation updates
- `refactor:` Code refactoring
- `test:` Test additions/changes
- `chore:` Maintenance tasks

## Issue Reporting

When reporting issues, please include:

- Python version
- Operating system
- Steps to reproduce
- Expected vs actual behavior
- Error messages/stack traces

## Pull Request Guidelines

- Keep PRs focused on a single concern
- Include tests for new features
- Update documentation as needed
- Ensure all CI checks pass

## Code Style

- Follow PEP 8
- Use type hints
- Add docstrings to public functions
- Keep functions focused and small

Thank you for your contributions! 🙏
