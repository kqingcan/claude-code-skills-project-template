#🎯 Project Configuration

> **Single Source of Truth** - AI助手统一配置入口
> 
> 兼容: Claude Code, Cursor, Windsurf, GitHub Copilot

---

## Project Identity

**项目名称**: [Your Project Name]  
**项目类型**: [Web App / API / CLI / Library]  
**技术栈**: [TypeScript / React / Node.js /...]

---

## Quick Commands

```bash
dev:npm run dev        # 开发服务器
build:     npm run build      # 生产构建
test:      npm test# 运行测试 ⚠️ 提交前必须运行
lint:      npm run lint       # 代码检查
typecheck: npm run typecheck  # 类型检查
```

---

## 🛑FORBIDDEN (绝对禁止)

-❌ 修改 `src/generated/` 目录
- ❌ 直接提交到 `main/master` 分支
- ❌ 硬编码敏感信息 (API Keys, 密码)
- ❌ 绕过认证/授权逻辑
- ❌ 删除现有测试用例

---

## Core Rules (始终生效)

|规则 | 说明 |
|------|------|
| `@.claude/rules/core/coding-standards.md` | 代码风格标准 |
| `@.claude/rules/core/git-conventions.md` | Git 规范 |
| `@.claude/rules/core/error-patterns.md` | 错误处理模式 |
| `@.claude/rules/core/workflow-orchestration.md` | 工作流编排 |

---

## Slash Commands

| 命令 | 说明 |
|------|------|
| `/init` | 🆕 项目初始化（需求→设计→任务） |
| `/todo` | 🆕 TODO 管理（查看/完成/新增） |
| `/plan` | 复杂任务规划 |
| `/orchestrate` | 🆕 多Agent工作流编排 |
| `/review` | 代码审查 |
| `/test` | 编写测试 |
| `/commit` | 生成提交信息 |
| `/scaffold` | 项目骨架生成 |
| `/deploy` | 部署检查 |
| `/security` | 安全扫描 |
| `/deps` | 依赖管理 |
| `/perf` | 性能分析 |
| `/migrate` | 数据库迁移 |

---

## Skills Index

> 按需加载，使用 `@` 引用。Skills 已按功能分类到子目录。

###📂 目录结构

| 目录 | 说明 | 加载策略 |
|------|------|----------|
| `core/` | 核心规则 | 始终生效 |
| `development/` | 开发核心 | 高频使用 |
| `architecture/` | 架构设计 | 按需加载 |
| `devops/` | DevOps | 按需加载 |
| `frontend/` | 前端开发 | 按需加载 |
| `ai-agent/` | AI Agent | 按需加载 |
| `documentation/` | 文档生成 | 按需加载 |
| `templates/` | 模板文件 | 创建时使用 |
| `optional/` | 可选技能 | 专业场景 |

### 🔥 高频使用（优先加载）

| Skill | 路径 | 用途 |
|-------|------|------|
| TDD 工作流 | `@development/tdd-workflow` | 测试驱动开发 |
| 代码审查 | `@development/code-review` | PR 审查 |
| 系统调试 | `@development/systematic-debugging` | 根因分析 |
| 编写计划 | `@development/writing-plans` | 任务规划 |
| 执行计划 | `@development/executing-plans` | 任务执行 |
| 项目初始化 | `@development/project-init` | 新项目初始化 |

---

### 🟢 开发核心 (development/)

| Skill | 路径 | 用途 |
|-------|------|------|
| TDD 工作流 | `@development/tdd-workflow` | 红绿重构循环 |
| 代码审查 | `@development/code-review` | 专业代码审查 |
| 系统调试 | `@development/systematic-debugging` | 四阶段根因分析 |
| 重构指南 | `@development/refactor-guide` | 代码结构优化 |
| 测试编写 | `@development/test-writer` | 编写高质量测试 |
| 编写计划 | `@development/writing-plans` | 创建实施计划 |
| 执行计划 | `@development/executing-plans` | 批量执行任务 |
| 需求探索 | `@development/brainstorming` | 协作式需求分析 |
| 项目初始化 | `@development/project-init` | 新项目初始化 |
| TODO管理 | `@development/todo-manager` | 任务追踪管理 |

### 🏗️ 架构设计 (architecture/)

| Skill | 路径 | 用途 |
|-------|------|------|
| 软件架构 | `@architecture/software-architecture` | SOLID/Clean架构 |
| API设计 | `@architecture/api-design` | RESTful API |
| GraphQL | `@architecture/graphql-design` | GraphQL Schema |
| 技术选型 | `@architecture/tech-stack-evaluator` | 选型评估 |
| 缓存策略 | `@architecture/caching-strategy` | 缓存设计 |

### 🐳 DevOps (devops/)

| Skill | 路径 | 用途 |
|-------|------|------|
| Docker | `@devops/docker-guide` | 容器化 |
| CI/CD | `@devops/ci-cd` | 流水线配置 |
| 可观测性 | `@devops/observability` | 监控告警 |
| 安全审计 | `@devops/security-audit` | 安全检查 |
| 数据库| `@devops/postgres` | PostgreSQL |

### 🌐 前端 (frontend/)

| Skill | 路径 | 用途 |
|-------|------|------|
| 前端设计 | `@frontend/frontend-design` | UI设计 |
| 无障碍| `@frontend/accessibility` | a11y |
| 移动适配 | `@frontend/mobile-responsive` | 响应式 |
| SEO | `@frontend/seo-optimization` | 搜索优化 |
| 国际化 | `@frontend/i18n` | 多语言|

### 🤖 AI Agent (ai-agent/)

| Skill | 路径 | 用途 |
|-------|------|------|
| 多Agent编排 | `@ai-agent/multi-agent-orchestration` | 工作流编排 |
| 子代理开发 | `@ai-agent/subagent-development` | 任务分解 |
| Agent创建 | `@ai-agent/agent-creator` | 创建Agent |
| 上下文工程 | `@ai-agent/context-engineering` | 上下文优化 |
| Prompt工程 | `@ai-agent/prompt-engineer` | 提示词设计 |
| MCP开发 | `@ai-agent/mcp-builder` | MCP服务器|
| RAG构建 | `@ai-agent/rag-builder` | 检索增强 |

### 📄 文档 (documentation/)

| Skill | 路径 | 用途 |
|-------|------|------|
| 文档生成 | `@documentation/doc-generator` | 自动文档 |
| 变更日志 | `@documentation/changelog-writer` | CHANGELOG |
| 图表生成 | `@documentation/mermaid-diagrams` | Mermaid图|

### 📋 模板 (templates/)

| Template | 路径 | 用途 |
|----------|------|------|
| Skill模板 | `@templates/SKILL_TEMPLATE` | 创建新Skill |
| Agent模板 | `@templates/AGENT_TEMPLATE` | 创建新Agent |
| 接口模板 | `@templates/AGENT_INTERFACE_TEMPLATE` | Agent接口定义 |

### 🔄 工作流示例 (workflows/)

| Workflow | 路径 | 用途 |
|----------|------|------|
| 功能开发 | `@workflows/feature-development-workflow` | 完整开发流程 |

### ⚡ 可选技能 (optional/)

| Skill | 路径 | 用途 |
|-------|------|------|
| 简历生成 | `@optional/resume-generator` | 定制简历 |
| 会议分析 | `@optional/meeting-analyzer` | 会议纪要 |
| 发票整理 | `@optional/invoice-organizer` | 财务整理 |
| 更多... | `@optional/` | 专业场景 |

>📚 完整列表: `.claude/rules/README.md` |各子目录均有README

---

## Documentation

| 文档 | 路径 |
|------|------|
| 架构设计 | `@docs/architecture.md` |
| API 规范 | `@docs/api-schema.md` |
| 贡献指南 | `@docs/contributing.md` |

---

## Context Tips

- `/clear` - 清除上下文
- `/compact` - 压缩对话
- 使用 `@` 引用而非粘贴

---

> 💡 详细规范请参考 `@.claude/rules/core/` 目录