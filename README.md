# Vibe Coding项目模板

>🚀 一个集成了 Claude 最佳实践的 AI辅助开发项目模板

## 特性

- ✅ **三层架构** - 核心配置 → 核心规则 → 专业技能
- ✅ **职责分离** - AGENT.md (项目级) + CLAUDE.md (用户级)
- ✅ **60+ Skills** - 覆盖开发全流程
- ✅ **16Commands** - 预置常用命令
- ✅ **智能 Hooks** - 自动化工作流

## 快速开始

### 1. 复制模板

```bash
cp -r template your-project-name
cd your-project-name
npm install
```

### 2. 配置项目

编辑 `AGENT.md`，更新项目信息：

```markdown
**项目名称**: My Awesome Project
**项目类型**: Web App
**技术栈**: TypeScript / React / Node.js
```

### 3. 开始开发

```bash
npm run dev
```

## 架构设计

### 三层配置架构

```
┌─────────────────────────────────────────────────────────┐
│  Layer 1: AGENT.md (项目配置 - 始终加载)               │
│  - 项目身份、技术栈                │
│  - 核心约束(FORBIDDEN)                                │
│  - 命令/Skills 索引                                    │
│  目标:< 150 行                                        │
└─────────────────────────────────────────────────────────┘
                ↓
┌─────────────────────────────────────────────────────────┐
│  Layer 2: .claude/rules/core/ (核心规则 - 高频加载)    │
│  - coding-standards.md (代码风格)                      │
│  - git-conventions.md (Git 规范)                       │
│  - error-patterns.md (错误处理)                        │
│  - workflow-orchestration.md (工作流编排)              │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  Layer 3: .claude/rules/ (专业技能 - 按需加载)         │
│  - tdd-workflow.md, docker-guide.md, etc.              │
└─────────────────────────────────────────────────────────┘
```

### 配置文件职责

| 文件 | 作用域 | 职责 |
|------|--------|------|
| `AGENT.md` | 项目级 | 项目规范，团队共享 |
| `CLAUDE.md` | 用户级 | 个人偏好，跨项目生效 |
| `.claude/rules/core/` | 核心 | 始终生效的基础规则 |
| `.claude/rules/` | 扩展 | 按需加载的专业技能 |

## 目录结构

```
project/
├── .claude/
│   ├── commands/           # 自定义命令
│   ├── hooks/              # 自动化钩子
│   ├── rules/
│   │   ├── core/           # 核心规则 (始终生效)
│   │   │   ├── coding-standards.md
│   │   │   ├── git-conventions.md
│   │   │   ├── error-patterns.md
│   │   │   └── workflow-orchestration.md
│   │   └── *.md            # 专业技能 (按需加载)
│   ├── mcp.json# MCP 服务配置
│   └── settings.json       # Claude 设置
├── src/                    # 源代码
├── tests/                  # 测试文件
├── docs/                   # 项目文档
├── AGENT.md                # 项目级配置
├── CLAUDE.md               # 用户级配置
└── README.md
```

## 常用命令

| 命令 | 说明 |
|------|------|
| `/plan` | 复杂任务规划 |
| `/review` | 代码审查 |
| `/test` | 编写测试 |
| `/commit` | 生成提交信息 |
| `/scaffold` | 项目骨架生成 |
| `/deploy` | 部署检查 |
| `/security` | 安全扫描 |

## 工作流建议

### 新功能开发

```
1. /plan        → 规划实施方案
2. @tdd-workflow → 先写测试
3. 编写代码
4. /review      → 自我审查
5. /commit      → 提交代码
```

### Bug 修复

```
1. @systematic-debugging → 定位问题
2. @tdd-workflow         → 写测试复现
3. 修复代码
4. /commit
```

## Skills 分类

### 🛠️ 开发核心
- `tdd-workflow` - TDD 红绿重构
- `code-review` - 代码审查
- `systematic-debugging` - 系统化调试
- `refactor-guide` - 代码重构

### 🐳 DevOps
- `ci-cd` - CI/CD 流水线
- `docker-guide` - Docker 容器化
- `observability` - 可观测性

### 🌐 前端
- `accessibility` - 无障碍设计
- `seo-optimization` - SEO 优化
- `mobile-responsive` - 移动端适配

### 📄 文档
- `doc-generator` - 文档生成
- `pdf` / `docx` / `xlsx` - 文档处理

>📚 完整列表请查看 `.claude/rules/` 目录

## 自定义扩展

### 添加新 Skill

1. 在 `.claude/rules/` 创建 `.md` 文件
2. 添加 frontmatter 描述
3. 使用 `@skill-creator` 技能辅助创建

### 添加新命令

1. 在 `.claude/commands/` 创建 `.md` 文件
2. 定义命令参数和执行步骤

## 参考资源

- [Claude Code Documentation](https://docs.anthropic.com)
- [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)
- [superpowers](https://github.com/obra/superpowers)

## License

MIT