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

>按需加载，使用 `@` 引用

###🔥 高频使用（优先加载）

| Skill | 用途 | 使用频率 |
|-------|------|----------|
| `@tdd-workflow` | TDD 红绿重构 | ⭐⭐⭐⭐⭐ |
| `@code-review` | 代码审查 | ⭐⭐⭐⭐⭐ |
| `@api-design` | API 设计 | ⭐⭐⭐⭐ |
| `@debug-helper` | 调试助手 | ⭐⭐⭐⭐ |
| `@systematic-debugging` | 系统化调试 | ⭐⭐⭐⭐ |
| `@writing-plans` | 编写计划 | ⭐⭐⭐⭐ |
| `@executing-plans` | 执行计划 | ⭐⭐⭐⭐ |

---

###🚀 项目管理
| Skill | 用途 |
|-------|------|
| `@project-init` | 🆕 项目初始化流程 |
| `@todo-manager` | 🆕 TODO 管理 |
| `@writing-plans` | 编写计划 |
| `@executing-plans` | 执行计划 |
| `@brainstorming` | 需求探索 |

### 🛠️ 开发核心
| Skill | 用途 |
|-------|------|
| `@tdd-workflow` | TDD 红绿重构 |
| `@code-review` | 代码审查 |
| `@systematic-debugging` | 系统化调试 |
| `@refactor-guide` | 代码重构 |
| `@test-writer` | 测试编写 |

### 🏗️ 架构设计
| Skill | 用途 |
|-------|------|
| `@software-architecture` | 架构设计 |
| `@tech-stack-evaluator` | 技术选型 |
| `@api-design` | API 设计 |
| `@graphql-design` | GraphQL 设计 |

### 🐳 DevOps
| Skill | 用途 |
|-------|------|
| `@ci-cd` | CI/CD 流水线 |
| `@docker-guide` | Docker 容器化 |
| `@observability` | 可观测性 |
| `@caching-strategy` | 缓存策略 |

###🌐 前端
| Skill | 用途 |
|-------|------|
| `@accessibility` | 无障碍设计 |
| `@seo-optimization` | SEO 优化 |
| `@mobile-responsive` | 移动端适配 |
| `@frontend-design` | UI设计 |

### 📄 文档
| Skill | 用途 |
|-------|------|
| `@doc-generator` | 文档生成 |
| `@pdf` / `@docx` / `@xlsx` | 文档处理 |

### 🔒 安全
| Skill | 用途 |
|-------|------|
| `@security-audit` | 安全审计 |
| `@skill-creator` | 创建 Skill |

>📚 完整列表: `.claude/rules/` 目录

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