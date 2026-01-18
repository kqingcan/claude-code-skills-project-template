---
name: workflow-orchestration
description: 工作流编排指南。定义 Skills 之间的协同关系和使用顺序。
alwaysApply: true
---

# 工作流编排

> 🎯 Skills 协同指南 - 何时使用什么

## 工作流决策树

```
开始任务│
    ├─ 新项目？ ────────→ /init → @project-init
    │                         ↓
    │                    生成 TODO.md
    │                         ↓
    │                    /todo next
    │
    ├─ 复杂任务？──是──→ /plan → @writing-plans
    │                ↓
    │                    @executing-plans
    │
    ├─ 新功能开发？ ────→ @tdd-workflow
    │                         ↓
    │                    @code-review
    │
    ├─ Bug 修复？ ──────→ @systematic-debugging
    │                         ↓
    │                    @tdd-workflow (写测试复现)
    │
    ├─ 代码重构？ ──────→ @refactor-guide
    │                         ↓
    │                    @verification-completion
    │
    └─ 完成任务 ────────→ @finishing-branch↓
                         /commit → /create-pr
```

## 场景化工作流

###🚀 项目初始化 (新增)

```
1. /init              → 启动初始化流程
2. @brainstorming     → 需求探索
3. @tech-stack-evaluator → 技术选型
4. @software-architecture → 架构设计
5. @project-init      → 生成 TODO.md
6. /todo next         → 开始第一个任务
```

###🆕 新功能开发

```
1. /plan→规划实施方案
2. @tdd-workflow      → 先写测试
3. @coding-standards  → 遵循代码规范
4. @code-review       → 自我审查
5. /commit            → 提交代码
```

### 🐛 Bug 修复

```
1. @systematic-debugging  → 定位问题
2. @tdd-workflow          → 写测试复现 Bug
3. 修复代码
4. @verification-completion → 验证修复
5. /commit
```

### 🏗️ 架构设计

```
1. @brainstorming         → 需求探索
2. @tech-stack-evaluator  → 技术选型
3. @software-architecture → 架构设计
4. @mermaid-diagrams      → 绘制架构图
5. /plan  → 输出实施计划
```

###🚀 部署上线

```
1. /deploy            → 部署检查清单
2. @security-audit    → 安全审计
3. @ci-cd             → CI/CD 配置
4. @observability     → 监控配置
```

## Skills 依赖关系

```
┌─────────────────────────────────────────┐
│           Core Rules (始终生效)          │
│coding-standards, git-conventions,│
│  error-patterns, workflow-orchestration │
└─────────────────────────────────────────┘
                ↓
┌─────────────────────────────────────────┐
│Primary Skills (高频使用)        │
│  tdd-workflow, code-review,             │
│  systematic-debugging, writing-plans    │
└─────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────┐
│Specialized Skills (按需加载)     │
│  docker-guide, graphql-design,          │
│  accessibility, ci-cd, etc.             │
└─────────────────────────────────────────┘
```

## 快速参考

| 我想要... | 使用 |
|-----------|------|
| 初始化新项目 | `/init` + `@project-init` |
| 查看/更新 TODO | `/todo status` / `/todo done` |
| 规划复杂任务 | `/plan` + `@writing-plans` |
| 写新功能 | `@tdd-workflow` |
| 修 Bug | `@systematic-debugging` |
| 审查代码 | `/review` + `@code-review` |
| 重构代码 | `@refactor-guide` |
| 写测试 | `/test` + `@test-writer` |
| 提交代码 | `/commit` |
| 创建 PR | `/create-pr` |
| 部署检查 | `/deploy` |

## 协同原则

1. **先初始化后开发**：新项目先用 `/init` 生成 TODO
2. **先规划后执行**：复杂任务先用`/plan`
3. **先测试后编码**：遵循 TDD 工作流
4. **先审查后提交**：使用 `/review` 自检
5. **先验证后完成**：用 `@verification-completion` 确认
6. **完成即更新**：每完成任务立即 `/todo done`