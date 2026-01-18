---
name: git-conventions
description: 核心 Git 规范。此规则始终生效，定义项目的版本控制标准。
alwaysApply: true
---

# Git 规范

> 🎯 核心版本控制规范 - 始终生效

## 分支命名

```
feature/[issue-id]-简短描述    # 新功能
bugfix/[issue-id]-简短描述     # Bug修复
hotfix/[issue-id]-简短描述     # 紧急修复
refactor/简短描述              # 重构
docs/简短描述                  # 文档
```

**示例**：
- `feature/123-user-auth`
- `bugfix/456-login-error`

## Commit 规范

### 格式

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type类型

| Type | 说明 |
|------|------|
| feat | 新功能 |
| fix | Bug 修复 |
| docs | 文档更新 |
| style | 格式调整 |
| refactor | 重构 |
| perf | 性能优化 |
| test | 测试 |
| chore | 构建/工具 |

### 示例

```
feat(auth):添加 OAuth 登录

- 集成 Google OAuth
- 添加 token刷新机制

Closes #123
```

## 核心原则

### ✅ DO

- 小步提交，保持原子性
- 提交前运行测试
- 写清晰的提交信息
- 及时同步远程分支

### ❌ DON'T

- 不要直接提交到 main/master
- 不要提交未测试的代码
- 不要提交敏感信息
- 不要使用 `git push --force` (除非必要)

## 快速命令

```bash
# 开始新功能
git checkout -b feature/xxx

# 提交变更
git add .
git commit -m "feat(scope): description"

# 同步远程
git fetch origin
git rebase origin/develop
```

> 📚 详细指南：`@.claude/rules/git-workflow.md`
