---
name: git-worktrees
description: Git Worktrees 技能。当开始需要与当前工作区隔离的功能开发，或在执行实施计划之前使用此技能。创建隔离的 Git 工作树，支持智能目录选择和安全验证。
---

# Git Worktrees

## 概述

Git worktrees 创建隔离的工作空间，共享同一仓库，允许同时在多个分支上工作而无需切换。

> **核心原则**: 系统化目录选择 + 安全验证 = 可靠的隔离

## 目录选择流程

按优先级顺序：

### 1. 检查现有目录

```bash
# 按优先级检查
ls -d .worktrees 2>/dev/null     # 首选（隐藏）
ls -d worktrees 2>/dev/null# 备选
```

**如果找到**: 使用该目录。如果两者都存在，`.worktrees` 优先。

### 2. 检查 CLAUDE.md

```bash
grep -i "worktree.*director" CLAUDE.md 2>/dev/null
```

**如果指定了偏好**: 直接使用，不询问。

### 3. 询问用户

如果没有目录存在且CLAUDE.md 没有偏好：

```
未找到 worktree 目录。应该在哪里创建？

1. .worktrees/ (项目本地，隐藏)
2. ~/worktrees/<project-name>/ (全局位置)

你倾向哪个？
```

## 安全验证

### 项目本地目录

**创建 worktree 前必须验证目录被忽略**：

```bash
git check-ignore -q .worktrees 2>/dev/null
```

**如果未被忽略**：
1. 添加到 .gitignore
2. 提交更改
3. 继续创建 worktree

### 全局目录

无需 .gitignore 验证 - 完全在项目外部。

## 创建步骤

### 1. 检测项目名称

```bash
project=$(basename "$(git rev-parse --show-toplevel)")
```

### 2. 创建 Worktree

```bash
# 确定完整路径
path=".worktrees/$BRANCH_NAME"

# 创建带新分支的 worktree
git worktree add "$path" -b "$BRANCH_NAME"
cd "$path"
```

### 3. 运行项目设置

自动检测并运行适当的设置：

```bash
# Node.js
[ -f package.json ] && npm install

# Rust
[ -f Cargo.toml ] && cargo build

# Python
[ -f requirements.txt ] && pip install -r requirements.txt
[ -f pyproject.toml ] && poetry install

# Go
[ -f go.mod ] && go mod download
```

### 4. 验证干净基线

运行测试确保 worktree 从干净状态开始：

```bash
npm test / cargo test / pytest / go test ./...
```

**如果测试失败**: 报告失败，询问是否继续或调查。

**如果测试通过**: 报告就绪。

### 5. 报告位置

```
Worktree 就绪于 <完整路径>
测试通过 (<N>个测试,0 失败)
准备实现<功能名称>
```

## 快速参考

| 情况 | 操作 |
|------|------|
| `.worktrees/` 存在 | 使用它（验证被忽略） |
| `worktrees/` 存在 | 使用它（验证被忽略） |
| 两者都存在 | 使用 `.worktrees/` |
| 都不存在 | 检查 CLAUDE.md → 询问用户 |
| 目录未被忽略 | 添加到 .gitignore + 提交 |
| 基线测试失败 | 报告失败 + 询问 |

## 常见命令

```bash
# 列出所有 worktrees
git worktree list

# 删除 worktree
git worktree remove <path>

# 清理过时的 worktrees
git worktree prune
```

## 与其他技能集成

- **调用者**: `@.claude/rules/brainstorming.md` - 设计批准后
- **配对**: `@.claude/rules/finishing-branch.md` - 工作完成后清理

## 危险信号

**不要**:
- 创建 worktree 而不验证它被忽略（项目本地）
- 跳过基线测试验证
- 在测试失败时继续而不询问
- 在模糊时假设目录位置

**要**:
-遵循目录优先级：现有 > CLAUDE.md > 询问
- 验证项目本地目录被忽略
- 自动检测并运行项目设置
- 验证干净的测试基线