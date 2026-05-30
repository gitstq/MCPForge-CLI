<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue?style=flat-square" alt="Version"/>
  <img src="https://img.shields.io/badge/python-3.10+-green?style=flat-square" alt="Python"/>
  <img src="https://img.shields.io/badge/license-MIT-orange?style=flat-square" alt="License"/>
  <img src="https://img.shields.io/badge/zero_dependencies-core-purple?style=flat-square" alt="Zero Deps"/>
</p>

<h1 align="center">🔥 MCPForge-CLI</h1>

<p align="center">
  <strong>Lightweight Terminal MCP Server Scaffolding Engine</strong><br/>
  <strong>轻量级终端 MCP Server 智能脚手架生成引擎</strong>
</p>

<p align="center">
  <a href="#-简体中文">简体中文</a> ·
  <a href="#-繁體中文">繁體中文</a> ·
  <a href="#-english">English</a>
</p>

---

# 🇨🇳 简体中文

## 🎉 项目介绍

**MCPForge-CLI** 是一款零依赖核心的终端 MCP Server 脚手架生成引擎，帮助开发者一键创建生产就绪的 MCP（Model Context Protocol）Server 项目。

**灵感来源**：随着 MCP 协议在 AI 生态中的快速普及，开发者创建 MCP Server 的门槛仍然较高——需要手动配置项目结构、编写样板代码、处理协议细节。MCPForge-CLI 旨在将这一过程简化为一条命令。

### 🌟 自研差异化亮点

- **🚀 零依赖核心**：仅使用 Python 标准库，无需安装任何第三方包即可运行核心功能
- **🧩 多语言模板**：支持 Python、TypeScript、Go 三种语言的 MCP Server 模板
- **📖 OpenAPI 导入**：从 OpenAPI/Swagger 规范自动导入并转换为 MCP 工具定义
- **🩺 健康检查**：内置项目质量检测引擎，自动评估生成项目的完整性和规范性
- **🎨 交互式 TUI**：美观的终端交互界面，引导式配置体验

## ✨ 核心特性

- **🔧 一键生成**：通过交互式向导或 JSON 配置文件，快速生成完整的 MCP Server 项目
- **📦 多语言支持**：Python（stdio/SSE）、TypeScript（stdio）、Go（stdio）三种模板
- **🌐 OpenAPI 导入**：自动解析 OpenAPI 3.0 规范，将 REST API 端点转换为 MCP 工具
- **🩺 项目验证**：自动检测项目结构完整性、依赖配置、代码质量
- **⚙️ 灵活配置**：支持 stdio 和 SSE 两种传输协议
- **🧪 内置测试**：自动生成测试文件骨架
- **📋 最佳实践**：内置 MCP 协议最佳实践，包括错误处理、日志、类型安全

## 🚀 快速开始

### 环境要求

- Python 3.10 或更高版本
- pip（Python 包管理器）

### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/MCPForge-CLI.git
cd MCPForge-CLI

# 直接运行（零依赖核心）
python mcpforge.py --help
```

### 使用方式

#### 方式一：交互式创建（推荐）

```bash
python mcpforge.py init
```

按照向导提示配置项目名称、描述、语言、工具定义等。

#### 方式二：从 JSON 配置文件创建

```bash
python mcpforge.py init --json examples/config.json
```

#### 方式三：导入 OpenAPI 规范

```bash
# 从本地文件导入
python mcpforge.py import openapi.json

# 从 URL 导入
python mcpforge.py import https://api.example.com/openapi.json

# 导出为 JSON
python mcpforge.py import openapi.json -o tools.json
```

#### 方式四：项目健康检查

```bash
python mcpforge.py check ./my-mcp-server
```

## 📖 详细使用指南

### 交互式向导

运行 `mcpforge init` 后，向导会引导你完成以下步骤：

1. **基础配置**：设置服务器名称和描述
2. **语言选择**：选择 Python / TypeScript / Go
3. **传输协议**：选择 stdio 或 SSE
4. **工具定义**：添加 MCP 工具及其参数
5. **高级选项**：输出目录、测试文件等
6. **OpenAPI 导入**（可选）：从 API 规范导入工具

### JSON 配置文件格式

```json
{
  "name": "my-server",
  "description": "My MCP Server",
  "language": "python",
  "transport": "stdio",
  "tools": [
    {
      "name": "greet",
      "description": "Greet a user",
      "parameters": [
        {
          "name": "name",
          "type": "string",
          "description": "User name",
          "required": true
        }
      ]
    }
  ],
  "output_dir": "./my-server",
  "include_tests": true,
  "include_gitignore": true
}
```

### 生成的项目结构（Python 示例）

```
my-mcp-server/
├── main.py              # MCP Server 入口文件
├── requirements.txt     # Python 依赖
├── pyproject.toml       # 项目配置
├── tests/
│   └── test_server.py   # 测试文件
└── .gitignore           # Git 忽略规则
```

## 💡 设计思路与迭代规划

### 设计理念

MCPForge-CLI 遵循「约定优于配置」的设计哲学，内置 MCP 协议的最佳实践，让开发者专注于业务逻辑而非样板代码。

### 技术选型

- **Python 标准库**：确保核心功能零外部依赖
- **模板引擎**：纯 Python 字符串模板，无额外依赖
- **CLI 框架**：argparse 标准库，轻量可靠

### 后续规划

- [ ] 添加 Rust 语言模板支持
- [ ] 支持从 GraphQL Schema 导入工具
- [ ] 添加 MCP Server 调试工具
- [ ] 支持自定义模板扩展
- [ ] 添加 MCP Client 测试工具

## 📦 打包与部署

### 作为 CLI 工具使用

```bash
# 安装为可执行命令
pip install -e .

# 然后可以直接使用
mcpforge init
mcpforge check ./my-project
```

### 环境兼容性

| 平台 | Python 3.10 | Python 3.11 | Python 3.12 |
|------|:-----------:|:-----------:|:-----------:|
| Linux | ✅ | ✅ | ✅ |
| macOS | ✅ | ✅ | ✅ |
| Windows | ✅ | ✅ | ✅ |

## 🤝 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork 本仓库
2. 创建特性分支：`git checkout -b feat/your-feature`
3. 提交更改：`git commit -m 'feat: add your feature'`
4. 推送分支：`git push origin feat/your-feature`
5. 提交 Pull Request

详见 [CONTRIBUTING.md](CONTRIBUTING.md)

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

# 🇹🇼 繁體中文

## 🎉 專案介紹

**MCPForge-CLI** 是一款零依賴核心的終端 MCP Server 腳手架生成引擎，幫助開發者一鍵創建生產就緒的 MCP（Model Context Protocol）Server 專案。

**靈感來源**：隨著 MCP 協議在 AI 生態中的快速普及，開發者創建 MCP Server 的門檻仍然較高——需要手動配置專案結構、編寫樣板代碼、處理協議細節。MCPForge-CLI 旨在將這一過程簡化為一條命令。

### 🌟 自研差異化亮點

- **🚀 零依賴核心**：僅使用 Python 標準庫，無需安裝任何第三方包即可運行核心功能
- **🧩 多語言模板**：支援 Python、TypeScript、Go 三種語言的 MCP Server 模板
- **📖 OpenAPI 匯入**：從 OpenAPI/Swagger 規範自動匯入並轉換為 MCP 工具定義
- **🩺 健康檢查**：內建專案質量檢測引擎，自動評估生成專案的完整性和規範性
- **🎨 互動式 TUI**：美觀的終端互動介面，引導式配置體驗

## ✨ 核心特性

- **🔧 一鍵生成**：透過互動式嚮導或 JSON 配置檔案，快速生成完整的 MCP Server 專案
- **📦 多語言支援**：Python（stdio/SSE）、TypeScript（stdio）、Go（stdio）三種模板
- **🌐 OpenAPI 匯入**：自動解析 OpenAPI 3.0 規範，將 REST API 端點轉換為 MCP 工具
- **🩺 專案驗證**：自動檢測專案結構完整性、依賴配置、代碼質量
- **⚙️ 靈活配置**：支援 stdio 和 SSE 兩種傳輸協議
- **🧪 內建測試**：自動生成測試檔案骨架
- **📋 最佳實踐**：內建 MCP 協議最佳實踐，包括錯誤處理、日誌、型別安全

## 🚀 快速開始

### 環境要求

- Python 3.10 或更高版本
- pip（Python 套件管理器）

### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/MCPForge-CLI.git
cd MCPForge-CLI

# 直接運行（零依賴核心）
python mcpforge.py --help
```

### 使用方式

#### 方式一：互動式創建（推薦）

```bash
python mcpforge.py init
```

按照嚮導提示配置專案名稱、描述、語言、工具定義等。

#### 方式二：從 JSON 配置檔案創建

```bash
python mcpforge.py init --json examples/config.json
```

#### 方式三：匯入 OpenAPI 規範

```bash
# 從本地檔案匯入
python mcpforge.py import openapi.json

# 從 URL 匯入
python mcpforge.py import https://api.example.com/openapi.json
```

#### 方式四：專案健康檢查

```bash
python mcpforge.py check ./my-mcp-server
```

## 📖 詳細使用指南

### JSON 配置檔案格式

```json
{
  "name": "my-server",
  "description": "My MCP Server",
  "language": "python",
  "transport": "stdio",
  "tools": [
    {
      "name": "greet",
      "description": "Greet a user",
      "parameters": [
        {
          "name": "name",
          "type": "string",
          "description": "User name",
          "required": true
        }
      ]
    }
  ],
  "output_dir": "./my-server"
}
```

## 💡 設計思路與迭代規劃

### 設計理念

MCPForge-CLI 遵循「約定優於配置」的設計哲學，內建 MCP 協議的最佳實踐，讓開發者專注於業務邏輯而非樣板代碼。

### 後續規劃

- [ ] 添加 Rust 語言模板支援
- [ ] 支援從 GraphQL Schema 匯入工具
- [ ] 添加 MCP Server 除錯工具
- [ ] 支援自訂模板擴展

## 🤝 貢獻指南

歡迎貢獻代碼！詳見 [CONTRIBUTING.md](CONTRIBUTING.md)

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

# 🇬🇧 English

## 🎉 Introduction

**MCPForge-CLI** is a zero-dependency terminal MCP Server scaffolding engine that helps developers create production-ready MCP (Model Context Protocol) Server projects with a single command.

**Inspiration**: As the MCP protocol rapidly gains adoption in the AI ecosystem, the barrier to creating MCP Servers remains high — developers need to manually configure project structures, write boilerplate code, and handle protocol details. MCPForge-CLI aims to simplify this entire process into a single command.

### 🌟 Key Differentiators

- **🚀 Zero-Dependency Core**: Runs on Python standard library alone — no third-party packages needed
- **🧩 Multi-Language Templates**: Supports Python, TypeScript, and Go MCP Server templates
- **📖 OpenAPI Import**: Automatically converts OpenAPI/Swagger specs into MCP tool definitions
- **🩺 Health Checker**: Built-in project quality detection engine for completeness and standards compliance
- **🎨 Interactive TUI**: Beautiful terminal interface with guided configuration experience

## ✨ Core Features

- **🔧 One-Click Generation**: Create complete MCP Server projects via interactive wizard or JSON config
- **📦 Multi-Language Support**: Python (stdio/SSE), TypeScript (stdio), Go (stdio) templates
- **🌐 OpenAPI Import**: Parse OpenAPI 3.0 specs and convert REST endpoints to MCP tools
- **🩺 Project Validation**: Auto-check project structure, dependency config, and code quality
- **⚙️ Flexible Config**: Support for both stdio and SSE transport protocols
- **🧪 Built-in Tests**: Auto-generate test file skeletons
- **📋 Best Practices**: Built-in MCP protocol best practices including error handling, logging, type safety

## 🚀 Quick Start

### Requirements

- Python 3.10+
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/MCPForge-CLI.git
cd MCPForge-CLI

# Run directly (zero-dependency core)
python mcpforge.py --help
```

### Usage

#### Option 1: Interactive Creation (Recommended)

```bash
python mcpforge.py init
```

Follow the wizard to configure project name, description, language, tool definitions, etc.

#### Option 2: Create from JSON Config

```bash
python mcpforge.py init --json examples/config.json
```

#### Option 3: Import from OpenAPI Spec

```bash
# From local file
python mcpforge.py import openapi.json

# From URL
python mcpforge.py import https://api.example.com/openapi.json

# Export as JSON
python mcpforge.py import openapi.json -o tools.json
```

#### Option 4: Project Health Check

```bash
python mcpforge.py check ./my-mcp-server
```

## 📖 Detailed Usage Guide

### JSON Config Format

```json
{
  "name": "my-server",
  "description": "My MCP Server",
  "language": "python",
  "transport": "stdio",
  "tools": [
    {
      "name": "greet",
      "description": "Greet a user",
      "parameters": [
        {
          "name": "name",
          "type": "string",
          "description": "User name",
          "required": true
        }
      ]
    }
  ],
  "output_dir": "./my-server",
  "include_tests": true,
  "include_gitignore": true
}
```

### Generated Project Structure (Python Example)

```
my-mcp-server/
├── main.py              # MCP Server entry point
├── requirements.txt     # Python dependencies
├── pyproject.toml       # Project configuration
├── tests/
│   └── test_server.py   # Test files
└── .gitignore           # Git ignore rules
```

## 💡 Design Philosophy & Roadmap

### Design Philosophy

MCPForge-CLI follows the "Convention over Configuration" philosophy, embedding MCP protocol best practices so developers can focus on business logic rather than boilerplate code.

### Technology Choices

- **Python Standard Library**: Ensures zero external dependencies for core functionality
- **Template Engine**: Pure Python string templates, no additional dependencies
- **CLI Framework**: argparse from standard library, lightweight and reliable

### Roadmap

- [ ] Add Rust language template support
- [ ] GraphQL Schema import support
- [ ] MCP Server debugging tools
- [ ] Custom template extensions
- [ ] MCP Client testing tools

## 📦 Packaging & Deployment

### Install as CLI Tool

```bash
pip install -e .

# Then use directly
mcpforge init
mcpforge check ./my-project
```

### Platform Compatibility

| Platform | Python 3.10 | Python 3.11 | Python 3.12 |
|----------|:-----------:|:-----------:|:-----------:|
| Linux    | ✅ | ✅ | ✅ |
| macOS    | ✅ | ✅ | ✅ |
| Windows  | ✅ | ✅ | ✅ |

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork this repository
2. Create a feature branch: `git checkout -b feat/your-feature`
3. Commit changes: `git commit -m 'feat: add your feature'`
4. Push branch: `git push origin feat/your-feature`
5. Submit a Pull Request

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  Built with 🔥 by MCPForge Team · Powered by <a href="https://modelcontextprotocol.io">MCP</a>
</p>
