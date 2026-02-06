# Skills 目录索引

>📚 Claude Skills 完整索引与依赖关系图

---

## 目录结构

```
.claude/rules/
├── core/                    # 🔴 核心规则 (始终生效)
│   ├── coding-standards.md      # 代码风格标准
│   ├── git-conventions.md       # Git 规范
│   ├── error-patterns.md        # 错误处理模式
│   └── workflow-orchestration.md # 工作流编排
│
├── development/             # 🟢 开发核心 (高频使用)
│   ├── tdd-workflow.md          # TDD 红绿重构
│   ├── code-review.md           # 代码审查
│   ├── systematic-debugging.md  # 系统化调试
│   ├── refactor-guide.md        # 代码重构
│   ├── test-writer.md           # 测试编写
│   ├── writing-plans.md         # 编写计划
│   ├── executing-plans.md       # 执行计划
│   ├── brainstorming.md         # 需求探索
│   ├── project-init.md          # 项目初始化
│   ├── todo-manager.md          # TODO 管理
│   └── ...
│
├── architecture/            # 🏗️ 架构设计
│   ├── software-architecture.md # 软件架构
│   ├── api-design.md            # REST API 设计
│   ├── graphql-design.md        # GraphQL 设计
│   ├── tech-stack-evaluator.md  # 技术选型
│   └── ...
│
├── devops/                  # 🐳 DevOps
│   ├── docker-guide.md          # Docker 容器化
│   ├── ci-cd.md                 # CI/CD 流水线
│   ├── observability.md         # 可观测性
│   ├── security-audit.md        # 安全审计
│   └── ...
│
├── frontend/                # 🌐 前端开发
│   ├── frontend-design.md       # UI设计
│   ├── accessibility.md         # 无障碍设计
│   ├── mobile-responsive.md     # 移动端适配
│   ├── seo-optimization.md      # SEO 优化
│   └── ...
│
├── academic/                # 📚 学术写作
│   ├── latex-paper-writer.md    # LaTeX 论文写作
│   ├── fdu-cs-phd-thesis.md     # 复旦计算机博士论文
│   ├── citation-verifier.md     # 引用验证
│   └── research-workflow.md     # 研究工作流
│
├── ai-agent/                # 🤖 AI Agent
│   ├── multi-agent-orchestration.md  # 多Agent编排
│   ├── subagent-development.md       # 子代理开发
│   ├── agent-creator.md              # Agent创建
│   ├── context-engineering.md        # 上下文工程
│   ├── prompt-engineer.md            # Prompt 工程
│   ├── mcp-builder.md                # MCP 开发
│   └── ...
│
├── documentation/           # 📄 文档生成
│   ├── doc-generator.md         # 文档生成
│   ├── changelog-writer.md      # 变更日志
│   ├── mermaid-diagrams.md      # 图表生成
│   └── ...
│
├── templates/               # 📋 模板文件
│   ├── SKILL_TEMPLATE.md        # Skill 模板
│   ├── AGENT_TEMPLATE.md        # Agent 模板
│   └── AGENT_INTERFACE_TEMPLATE.md  # Agent 接口模板
│
├── workflows/               # 🔄 工作流示例
│   ├── feature-development-workflow.md  # 功能开发流程
│   └── ...
│
├── optional/                # ⚡ 可选技能(专业场景)
│   ├── resume-generator.md      # 简历生成
│   ├── meeting-analyzer.md      # 会议分析
│├── invoice-organizer.md     # 发票整理
│   └── ...
│
├── docx/                    # 📝 Word 文档处理
├── pdf/                     # 📕 PDF 处理
├── pptx/                    # 📊 PPT 处理
├── xlsx/                    # 📈 Excel 处理
└── problem-solving/         # 🧩 问题解决
```

---

## Skills 依赖关系图

```mermaid
graph TB
    subgraph Core["🔴 Core Rules (始终生效)"]
        CS[coding-standards]
        GC[git-conventions]
        EP[error-patterns]
        WO[workflow-orchestration]
    end

    subgraph Dev["🟢 Development (高频)"]
        TDD[tdd-workflow]
        CR[code-review]
        SD[systematic-debugging]
        RG[refactor-guide]
        TW[test-writer]
        WP[writing-plans]
        XP[executing-plans]
        BS[brainstorming]
        PI[project-init]
        TM[todo-manager]
    end

    subgraph Arch["🏗️ Architecture"]
        SA[software-architecture]
        API[api-design]
        GQL[graphql-design]
        TSE[tech-stack-evaluator]
    end

    subgraph DevOps["🐳 DevOps"]
        DK[docker-guide]
        CICD[ci-cd]
        OBS[observability]
        SEC[security-audit]
    end

    subgraph Agent["🤖 AI Agent"]
        MAO[multi-agent-orchestration]
        SUB[subagent-development]
        AC[agent-creator]
        CE[context-engineering]
        PE[prompt-engineer]
    end

    subgraph Academic["📚 Academic"]
        LPW[latex-paper-writer]
        CV[citation-verifier]
        RW[research-workflow]
    end

    %% Core依赖
    CS --> TDD
    CS --> CR
    CS --> RG
    GC --> CR
    EP --> SD
    WO --> XP

    %% Development 依赖链
    BS --> SA
    SA --> WP
    WP --> XP
    XP --> TDD
    TDD --> CR
    SD --> TDD
    PI --> TM
    TM --> WP

    %% Architecture 依赖
    TSE --> SA
    SA --> API
    SA --> GQL

    %% DevOps 依赖
    SA --> DK
    DK --> CICD
    CICD --> OBS
    SEC --> CR

    %% AI Agent 依赖
    CE --> MAO
    MAO --> SUB
    AC --> MAO
    PE --> AC

    %% Academic 依赖
    RW --> LPW
    CV --> LPW
    WP --> LPW
```

---

## 工作流决策树

```
开始任务│
    ├─ 新项目？─────────→ @development/project-init
    │↓
    │                      @development/todo-manager
    │
    ├─ 复杂任务？ ────────→ @development/writing-plans
    │                           ↓
    │                      @development/executing-plans
    │
    ├─ 新功能？ ──────────→ @development/tdd-workflow
    │                           ↓
    │                      @development/code-review
    │
    ├─ Bug 修复？ ────────→ @development/systematic-debugging
    │                           ↓
    │                      @development/tdd-workflow
    │
    ├─ 架构设计？ ────────→ @architecture/software-architecture
    │                           ↓
    │                      @architecture/api-design
    │
    ├─ 多Agent？ ─────────→ @ai-agent/multi-agent-orchestration
    │                           ↓
    │                      @ai-agent/subagent-development
    │
    ├─ 学术论文？ ────────→ @academic/latex-paper-writer
    │                           ↓
    │                      @academic/citation-verifier
    │
    └─ 完成任务 ──────────→ @development/finishing-branch↓
                           /commit
```

---

## 分类速查

### 🔥 高频使用 (优先加载)

| Skill | 路径 | 用途 |
|-------|------|------|
| TDD 工作流 | `@development/tdd-workflow` | 测试驱动开发 |
| 代码审查 | `@development/code-review` | PR 审查 |
| 系统调试 | `@development/systematic-debugging` | Bug 定位 |
| 编写计划 | `@development/writing-plans` | 任务规划 |
| 执行计划 | `@development/executing-plans` | 任务执行 |

### 🏗️ 架构设计

| Skill | 路径 | 用途 |
|-------|------|------|
| 软件架构 | `@architecture/software-architecture` | 架构设计 |
| API 设计 | `@architecture/api-design` | REST API |
| GraphQL | `@architecture/graphql-design` | GraphQL |
| 技术选型 | `@architecture/tech-stack-evaluator` | 选型评估 |

### 🤖 AI Agent

| Skill | 路径 | 用途 |
|-------|------|------|
| 多Agent编排 | `@ai-agent/multi-agent-orchestration` | 工作流编排 |
| 子代理开发 | `@ai-agent/subagent-development` | 任务分解 |
| Agent创建 | `@ai-agent/agent-creator` | 创建Agent |
| 上下文工程 | `@ai-agent/context-engineering` | 上下文优化 |

### 🐳 DevOps

| Skill | 路径 | 用途 |
|-------|------|------|
| Docker | `@devops/docker-guide` | 容器化 |
| CI/CD | `@devops/ci-cd` | 流水线 |
| 可观测性 | `@devops/observability` | 监控告警 |
| 安全审计 | `@devops/security-audit` | 安全检查 |

### 📚 学术写作

| Skill | 路径 | 用途 |
|-------|------|------|
| LaTeX论文写作 | `@academic/latex-paper-writer` | arXiv综述论文 |
| 复旦博士论文 | `@academic/fdu-cs-phd-thesis` | 复旦计算机博士学位论文 |
| 引用验证 | `@academic/citation-verifier` | BibTeX验证修复 |
| 研究工作流 | `@academic/research-workflow` | 文献发现筛选 |

---

## 使用指南

### 引用Skill

```
# 直接引用
@development/tdd-workflow

# 引用整个目录
@architecture/

# 引用核心规则
@core/coding-standards
```

### 创建新 Skill

1. 复制 `@templates/SKILL_TEMPLATE.md`
2. 填写 frontmatter (name, description, triggers)
3. 编写技能内容
4. 放入对应目录

### 创建新 Agent

1. 复制 `@templates/AGENT_TEMPLATE.md`
2. 定义 Agent 身份和能力
3. 配置输入输出和路由规则
4. 注册到工作流

---

## 目录说明

| 目录 | 加载策略 | 说明 |
|------|----------|------|
| `core/` | **始终加载** | 核心规则，alwaysApply: true |
| `development/` | **高频加载** | 开发核心技能 |
| `architecture/` | 按需加载 | 架构设计时使用 |
| `devops/` | 按需加载 | DevOps 场景使用 |
| `frontend/` | 按需加载 | 前端开发时使用 |
| `academic/` | 按需加载 | 学术论文写作时使用 |
| `ai-agent/` | 按需加载 | AI Agent 开发时使用 |
| `documentation/` | 按需加载 | 文档生成时使用 |
| `templates/` | 按需加载 | 创建新 Skill/Agent 时使用 |
| `workflows/` | 参考使用 | 工作流示例模板 |
| `optional/` | 可选加载 | 专业场景技能 |

---

> 💡 **提示**: 使用 `/orchestrate` 命令可以快速设计多Agent工作流