---
name: workflow-orchestration
description: 工作流编排指南。定义 Skills 之间的协同关系和使用顺序，支持多Agent协作编排。
alwaysApply: true
---

# 工作流编排

> 🎯 Skills 协同指南 - 何时使用什么，如何多Agent协作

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

---

## 🤖 多Agent协作编排

> 复杂任务可使用多Agent协作模式，每个Agent专注单一职责

### Agent 角色速查

| Agent | 阶段 | 职责 | 输入 | 输出 |
|-------|------|------|------|------|
| **Explorer** | planning | 信息收集 | task_desc | context_report |
| **Planner** | planning | 任务规划 | context | implementation_plan |
| **Coder** | execution | 代码实现 | task, plan | code_changes |
| **Tester** | execution | 测试验证 | code_changes | test_report |
| **Reviewer** | validation | 代码审查 | changes, tests | review_result |
| **Documenter** | output | 文档生成 | changes | documentation |
| **Committer** | output | 代码提交 | all_changes | commit_result |
| **Debugger** | (按需) | 问题诊断 | error_context | diagnosis |

### 协作模式

```
顺序模式:A → B → C → D
并行模式:     A → [B, C] → D
条件模式:     A → {条件1: B, 条件2: C} → D
循环模式:     A → B → (失败? → A) → C
```

### 标准开发流程

```
┌──────────┐    ┌──────────┐    ┌──────────┐
│ Explorer │───→│ Planner│───→│  Coder   │
└──────────┘    └──────────┘    └────┬─────┘
                │
                    ┌────────────────┴────────────────┐↓                                 ↓
              ┌──────────┐                      ┌──────────┐
              │  Tester  │←─────────────────────│ Debugger │
              └────┬─────┘(失败时)             └──────────┘
                   │
                   ↓
              ┌──────────┐    ┌───────────┐    ┌───────────┐
              │ Reviewer │───→│Documenter │───→│ Committer │
              └──────────┘    └───────────┘    └───────────┘
```

### 路由规则示例

```yaml
routing:
  on_success: "tester"
  on_failure: "debugger"
  conditions:
    - when: "changes.length == 0"
      goto: "reviewer"
    - when: "test_report.failed > 0"
      goto: "coder"
    - when: "review.score< 7"
      goto: "coder"
```

### 使用多Agent协作

|我想要... | 使用 |
|-----------|------|
| 设计多Agent工作流 | `/orchestrate` |
| 查看完整框架 | `@multi-agent-orchestration` |
| 创建新Agent | `@AGENT_INTERFACE_TEMPLATE` |
| 使用子代理模式 | `@subagent-development` |

>📚 详细规范: `@multi-agent-orchestration`