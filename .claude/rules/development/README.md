# 开发核心技能 (Development)

>🟢 高频使用的开发核心技能

## 概述

本目录包含软件开发过程中最常用的技能，涵盖从需求分析到代码提交的完整开发流程。

## 技能列表

### 🔥 核心工作流

| 技能 | 文件 | 用途 |
|------|------|------|
| TDD 工作流 | `tdd-workflow.md` | 测试驱动开发，红绿重构循环 |
| 代码审查 | `code-review.md` | 专业代码审查和质量检查 |
| 系统化调试 | `systematic-debugging.md` | 四阶段根因分析 |
| 快速调试 | `debug-helper.md` | 常见问题快速诊断 |

### 📋 计划与执行

| 技能 | 文件 | 用途 |
|------|------|------|
| 编写计划 | `writing-plans.md` | 创建详细实施计划 |
| 执行计划 | `executing-plans.md` | 批量执行任务计划 |
| 需求探索 | `brainstorming.md` | 协作式需求分析 |
| 项目初始化 | `project-init.md` | 新项目完整初始化 |
| TODO管理 | `todo-manager.md` | 任务追踪与管理 |

### 🛠️ 代码质量

| 技能 | 文件 | 用途 |
|------|------|------|
| 重构指南 | `refactor-guide.md` | 代码结构优化 |
| 测试编写 | `test-writer.md` | 编写高质量测试 |
| 错误处理 | `error-handling.md` | 异常处理模式 |
| 完成验证 | `verification-completion.md` | 任务完成检查 |

### 🔀 Git 工作流

| 技能 | 文件 | 用途 |
|------|------|------|
| Git 工作流 | `git-workflow.md` | 分支管理和提交规范 |
| Git Worktrees | `git-worktrees.md` | 多分支并行开发 |
| 分支完成 | `finishing-branch.md` | 分支清理和合并 |

### 📊 其他

| 技能 | 文件 | 用途 |
|------|------|------|
| 日志规范 | `logging.md` | 日志记录最佳实践 |
| 根因追踪 | `root-cause-tracing.md` | 深度问题分析 |

## 典型工作流

```
需求探索 (brainstorming)↓
编写计划 (writing-plans)
    ↓
执行计划 (executing-plans)
    ↓
TDD 开发 (tdd-workflow)
    ↓
代码审查 (code-review)
    ↓
完成验证 (verification-completion)
    ↓
分支完成 (finishing-branch)
```

## 使用方式

```
# 引用单个技能
@development/tdd-workflow

# 新功能开发
@development/writing-plans → @development/executing-plans → @development/tdd-workflow

# Bug修复
@development/systematic-debugging → @development/tdd-workflow
```

## 与核心规则的关系

本目录技能遵循 `core/` 目录中的核心规则：
- `coding-standards.md` - 代码风格
- `git-conventions.md` - Git 规范
- `error-patterns.md` - 错误处理

---

> 💡 **提示**: 大多数开发任务从`@development/brainstorming` 或 `@development/writing-plans` 开始